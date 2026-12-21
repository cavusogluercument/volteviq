"""Preliminary subscriber connection screening; not cable/protection approval."""
from core import positive, load_current, voltage_drop
from math import isfinite

def assess_connection(kw, demand, voltage, pf, phases, length, candidates, drop_limit_percent):
    demand=float(demand)
    if not 0<demand<=1:
        raise ValueError("Invalid demand factor")
    limit=positive(drop_limit_percent)
    current=load_current(positive(kw)*demand,voltage,pf,phases)
    rows=[]
    for c in candidates:
        section=positive(c["section_mm2"])
        ampacity=positive(c["derated_ampacity_a"])
        drop=voltage_drop(current,length,c["r_ohm_km"],c["x_ohm_km"],pf,phases)
        percent=100*drop/positive(voltage)
        rows.append(dict(section_mm2=section,drop_v=drop,drop_percent=percent,ampacity_a=ampacity,passes=current<=ampacity and percent<=limit))
    rows.sort(key=lambda c:c["section_mm2"])
    return dict(current_a=current,candidates=rows,selected=next((c for c in rows if c["passes"]),None),route_m=positive(length))
