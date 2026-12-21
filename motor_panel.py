"""Preliminary balanced three-phase motor load schedule."""
from core import positive, load_current
def motor_schedule(motors, voltage=400):
    voltage=positive(voltage)
    rows=[]; seen=set()
    for m in motors:
        key=str(m["id"]).strip()
        if not key or key in seen: raise ValueError("Invalid motor ID")
        seen.add(key)
        output,eff,pf=map(positive,(m["output_kw"],m["efficiency"],m["pf"]))
        if eff>1 or pf>1: raise ValueError("Invalid efficiency or power factor")
        input_kw=output/eff
        current=load_current(input_kw,voltage,pf,3)
        rows.append(dict(id=key,output_kw=output,input_kw=input_kw,current_a=current))
    return dict(motors=rows,total_output_kw=sum(r["output_kw"] for r in rows),total_input_kw=sum(r["input_kw"] for r in rows),sum_current_a=sum(r["current_a"] for r in rows))
