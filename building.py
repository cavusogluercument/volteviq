"""Preliminary residential circuit schedule and route quantities."""
from core import positive, load_current
from collections import defaultdict
def circuit_schedule(circuits, voltage=230):
    voltage=positive(voltage)
    rows=[]; quantities=defaultdict(float); seen=set()
    for c in circuits:
        key=str(c["id"]).strip()
        if not key or key in seen: raise ValueError("Invalid circuit ID")
        seen.add(key)
        count=c["points"]
        if type(count) is not int or count<1: raise ValueError("Invalid point count")
        watts=positive(c["watts_per_point"])
        length=positive(c["route_m"])
        cable=str(c["cable"]).strip()
        if not cable: raise ValueError("Missing cable")
        kw=count*watts/1000
        current=load_current(kw,voltage,c.get("pf",1),1)
        quantities[cable]+=length
        rows.append(dict(id=key,points=count,installed_kw=kw,current_a=current,route_m=length,cable=cable))
    return dict(circuits=rows,installed_kw=sum(r["installed_kw"] for r in rows),cable_m=dict(quantities),points=sum(r["points"] for r in rows))
