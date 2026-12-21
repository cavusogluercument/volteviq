"""Metric CAD geometry exchange; never infer electrical connectivity."""
from __future__ import annotations
from collections import Counter, defaultdict
import hashlib
import io
import math
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import ezdxf

MAX_BYTES = 30_000_000
MAX_SEGMENTS = 100_000
UNIT_CODES = {1: "in", 2: "ft", 4: "mm", 5: "cm", 6: "m", 7: "km"}
UNIT_SCALE = {"in": .0254, "ft": .3048, "mm": .001, "cm": .01, "m": 1., "km": 1000.}

def _check(data):
    if not isinstance(data,bytes) or not data or len(data)>MAX_BYTES:
        raise ValueError("CAD dosyası 30 MB sınırını aşıyor veya boş.")

def read_dxf(data, units="auto"):
    _check(data)
    with TemporaryDirectory() as tmp:
        p=Path(tmp)/"input.dxf"
        p.write_bytes(data)
        try:
            doc=ezdxf.readfile(p)
        except (ezdxf.DXFError, OSError, UnicodeError, ValueError) as e:
            raise ValueError("DXF okunamadı.") from e
        if doc.audit().has_errors:
            raise ValueError("DXF denetiminde onarılamayan hata bulundu.")
        declared=UNIT_CODES.get(doc.header.get("$INSUNITS",0))
        chosen=declared if units=="auto" else units
        if chosen not in UNIT_SCALE:
            raise ValueError("Çizimin birimi belirsiz; gerçek uzunluk birimini seçin.")
        scale=UNIT_SCALE[chosen]
        skipped=Counter(); segments=[]; totals=defaultdict(float)
        def add(a,b,layer,kind):
            if len(segments)>=MAX_SEGMENTS:
                raise ValueError("Çok fazla çizgi.")
            a,b=tuple(a),tuple(b)
            if not all(math.isfinite(float(v)) for v in (*a,*b)):
                raise ValueError("Geçersiz koordinat.")
            if abs(a[2]*scale)>1e-8 or abs(b[2]*scale)>1e-8:
                skipped["NONPLANAR_"+kind]+=1
                return
            start=[float(a[0])*scale,float(a[1])*scale]; end=[float(b[0])*scale,float(b[1])*scale]
            length=math.dist(start,end)
            if not math.isfinite(length):
                raise ValueError("Geometri taşması.")
            if length<=1e-9:
                skipped["ZERO_LENGTH"]+=1
                return
            segments.append({"layer":layer,"start_m":start,"end_m":end,"length_m":length,"entity":kind})
            totals[layer]+=length
        for entity in doc.modelspace():
            kind=entity.dxftype()
            layer=entity.dxf.layer
            if kind=="LINE":
                add(entity.dxf.start,entity.dxf.end,layer,kind)
            elif kind=="LWPOLYLINE":
                pts=list(entity.get_points("xyb"))
                if any(abs(p[2])>1e-12 for p in pts) or tuple(entity.dxf.extrusion)!=(0.,0.,1.):
                    skipped["CURVED_OR_OCS_LWPOLYLINE"]+=1
                    continue
                coords=[(x,y,float(entity.dxf.elevation)) for x,y,_ in pts]
                if entity.closed and coords: coords.append(coords[0])
                for a,b in zip(coords,coords[1:]): add(a,b,layer,kind)
            elif kind=="POLYLINE" and entity.is_2d_polyline:
                if tuple(entity.dxf.extrusion)!=(0.,0.,1.) or any(abs(v.dxf.get("bulge",0))>1e-12 for v in entity.vertices):
                    skipped["CURVED_OR_OCS_POLYLINE"]+=1
                    continue
                coords=list(entity.points_in_wcs())
                if entity.is_closed and coords: coords.append(coords[0])
                for a,b in zip(coords,coords[1:]): add(a,b,layer,kind)
            else:
                skipped[kind]+=1
        return {"schema":"volteviq.geometry.v1","sha256":hashlib.sha256(data).hexdigest(),
                "declared_units":declared,"input_units":chosen,"units":"m","segments":segments,
                "layer_lengths_m":dict(totals),"skipped":dict(skipped),
                "complete":not skipped,"electrical_topology_verified":False}

def export_geometry(report):
    """Normalized metric DXF output of accepted line segments only."""
    doc=ezdxf.new("R2013")
    doc.units=6
    ms=doc.modelspace()
    for s in report["segments"]:
        layer=s["layer"]
        if layer not in doc.layers:
            doc.layers.new(layer)
        ms.add_line((*s["start_m"],0),(*s["end_m"],0),dxfattribs={"layer":layer})
    stream=io.StringIO()
    doc.write(stream)
    return stream.getvalue().encode("utf-8")

def convert_dwg(data, converter, *, licensed=False):
    """Optional locally-installed ODA converter. Do not distribute it or bypass its licence."""
    _check(data)
    if not licensed:
        raise ValueError("Ticari kullanım için geçerli ODA yetkisi gerekli.")
    if not data.startswith(b"AC10"):
        raise ValueError("Geçersiz DWG başlığı.")
    exe=Path(converter).expanduser()
    if not exe.is_absolute() or not exe.is_file():
        raise ValueError("Yetkili dönüştürücünün mutlak yolu yapılandırılmalı.")
    with TemporaryDirectory() as tmp:
        root=Path(tmp)
        src=root/"input"; dst=root/"output"
        src.mkdir(); dst.mkdir()
        (src/"drawing.dwg").write_bytes(data)
        try:
            subprocess.run([str(exe),str(src),str(dst),"ACAD2013","DXF","0","0","*.dwg"],
                           timeout=120, check=True, stdin=subprocess.DEVNULL,
                           stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,shell=False)
        except (OSError, subprocess.SubprocessError) as e:
            raise ValueError("Haricî DWG dönüştürme başarısız.") from e
        output=dst/"drawing.dxf"
        if not output.is_file() or output.is_symlink() or output.stat().st_size>MAX_BYTES:
            raise ValueError("Geçerli DXF sonucu üretilmedi.")
        return output.read_bytes()
