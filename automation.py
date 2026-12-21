"""Preliminary PLC I/O inventory and capacity planning."""
from math import ceil,isfinite
KINDS=("DI","DO","AI","AO")
def io_schedule(signals,channels_per_module,reserve_percent=20):
    reserve=float(reserve_percent)
    if not isfinite(reserve) or not 0<=reserve<=100: raise ValueError("Invalid reserve")
    counts=dict.fromkeys(KINDS,0)
    seen=set()
    for signal in signals:
        tag=str(signal["tag"]).strip()
        kind=signal["kind"]
        if not tag or tag in seen or kind not in counts: raise ValueError("Invalid or duplicate signal")
        seen.add(tag)
        counts[kind]+=1
    rows=[]
    for kind in KINDS:
        capacity=channels_per_module[kind]
        if type(capacity) is not int or capacity<1: raise ValueError("Invalid module capacity")
        required=ceil(counts[kind]*(1+reserve/100))
        modules=ceil(required/capacity)
        rows.append(dict(kind=kind,used=counts[kind],required=required,modules=modules,installed=modules*capacity,spare=modules*capacity-counts[kind]))
    return dict(rows=rows,total_signals=len(seen),total_modules=sum(r["modules"] for r in rows))
