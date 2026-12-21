"""Linearized balanced radial feeder screening, neglecting losses in upstream demand."""
from math import hypot,sqrt,isfinite
from core import positive
def radial_flow(root, voltage, buses, branches):
    v=positive(voltage)
    loads={}
    for b in buses:
        k=b["id"]; p,q=map(float,(b["kw"],b["kvar"]))
        if not k or k in loads or not all(map(isfinite,(p,q))) or p<0: raise ValueError("Invalid bus")
        loads[k]=(p,q)
    if root not in loads: raise ValueError("Missing root")
    children={k:[] for k in loads}; parents={}
    for e in branches:
        a,b=e["start"],e["end"]; r,x=map(float,(e["r_ohm"],e["x_ohm"]))
        if a not in loads or b not in loads or b==root or b in parents or a==b or not all(map(isfinite,(r,x))) or min(r,x)<0: raise ValueError("Invalid radial branch")
        parents[b]=a; children[a].append((b,r,x))
    order=[root]; seen={root}
    for a in order:
        for b,r,x in children[a]:
            if b in seen: raise ValueError("Cycle")
            seen.add(b); order.append(b)
    if seen!=set(loads): raise ValueError("Disconnected network")
    totals=dict(loads)
    for b in reversed(order[1:]):
        a=parents[b]; p,q=totals[a]; u,w=totals[b]; totals[a]=(p+u,q+w)
    volts={root:v}; rows=[]
    for a in order:
        for b,r,x in children[a]:
            p,q=totals[b]; current=1000*hypot(p,q)/(sqrt(3)*v)
            drop=1000*(r*p+x*q)/v
            volts[b]=volts[a]-drop
            if volts[b]<=0: raise ValueError("Linear approximation invalid")
            rows.append(dict(start=a,end=b,kw=p,kvar=q,current_a=current,drop_v=drop,loss_kw=3*current**2*r/1000))
    return dict(bus_voltage_v=volts,branches=rows,total_loss_kw=sum(e["loss_kw"] for e in rows),load_kw=totals[root][0],load_kvar=totals[root][1])
