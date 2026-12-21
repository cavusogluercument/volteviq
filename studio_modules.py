"""Editable example-driven interface for integrated engineering."""
import json
from pathlib import Path
import streamlit as st
from integrated import run_project
from field_project import field_project
from advisor import review_network
from telemetry import analyze_telemetry
from bim_route import route_quantities_3d
from tender import prepare_bid
from project_validation import import_network
EXAMPLES=Path(__file__).resolve().parent/"examples"
MODULES={
"Saha proje dosyası":("field_integrated_project.json",field_project,("nodes","edges","catalog","node_codes","cable_codes","stock","measurements","period"),("paid_gross","allowance_percent","vat","deduction")),
"Bütünleşik proje":("field_integrated_project.json",run_project,("nodes","edges","catalog","node_codes","cable_codes","stock","measurements","period"),("allowance_percent","vat","deduction")),
"Proje kontrolü":("field_network_review.json",review_network,("nodes","edges","source_ids","max_span_m"),()),
"Telemetri":("field_telemetry.json",analyze_telemetry,("samples","nominal_v","tolerance_percent","max_current_a"),("max_gap_seconds",)),
"3D metraj":("field_bim_factory.json",route_quantities_3d,("nodes","segments"),()),
"İhale":("field_tender.json",prepare_bid,("items",),("overhead_percent","profit_percent","vat_percent")),
}
def render_module(page):
    filename,fn,required,optional=MODULES[page]
    st.header(page)
    st.caption("Örnek verileri düzenleyip hesaplayın. Sonuçlar ön tasarım amaçlıdır.")
    raw=st.text_area("Proje verisi (JSON)",(EXAMPLES/filename).read_text(encoding="utf-8"),height=420,key="example_"+page)
    if st.button("Hesapla",key="run_"+page):
        try:
            if len(raw.encode("utf-8"))>2_000_000: raise ValueError("Dosya çok büyük")
            data=json.loads(raw)
            if not isinstance(data,dict): raise ValueError("JSON nesnesi gerekli")
            args={k:data[k] for k in required}
            args.update({k:data[k] for k in optional if k in data})
            result=fn(**args)
            output=json.dumps(result,ensure_ascii=False,indent=2,default=str,allow_nan=False)
            st.json(output)
            st.download_button("Sonuç JSON indir",output,"result.json","application/json")
        except (ValueError,KeyError,TypeError,ArithmeticError,RecursionError) as exc:
            st.error(str(exc))
