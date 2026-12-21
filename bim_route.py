"""Preliminary 3D route quantity calculation in metres."""
from math import dist,isfinite,hypot
from collections import defaultdict
from core import positive
def route_quantities_3d(nodes,segments):
    points={}
    for n in nodes:
        key=str(n["id"]).strip()
        p=tuple(float(n[k]) for k in ("x","y","z"))
        if not key or key in points or not all(map(isfinite,p)): raise ValueError("Invalid node")
        points[key]=p
    totals=defaultdict(float); rows=[]; seen=set()
    for s in segments:
        key=str(s["id"]).strip(); a=s["start"]; b=s["end"]; material=str(s["material"]).strip()
        if not key or key in seen or a not in points or b not in points or not material: raise ValueError("Invalid segment")
        seen.add(key)
        p,q=points[a],points[b]
        length=positive(dist(p,q))
        totals[material]+=length
        rows.append(dict(id=key,start=a,end=b,length_m=length,horizontal_m=hypot(q[0]-p[0],q[1]-p[1]),vertical_change_m=q[2]-p[2],material=material))
    return dict(segments=rows,quantities_m=dict(totals),total_m=sum(totals.values()))
