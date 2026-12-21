"""Preliminary EV charging site demand; not an installation approval."""
from core import positive, load_current
def charging_site(groups, voltage=400, base_kw=0, reserve_percent=20, pf=.95):
    v,f=map(positive,(voltage,pf))
    base,reserve=map(float,(base_kw,reserve_percent))
    if not 0<=base<float("inf") or not 0<=reserve<=100 or f>1: raise ValueError("Invalid site inputs")
    rows=[]
    for g in groups:
        count=g["count"]
        p,e=map(positive,(g["output_kw"],g["efficiency"]))
        simultaneous,hours=map(float,(g["simultaneity"],g["equivalent_full_load_hours"]))
        if type(count) is not int or count<1 or e>1 or not 0<=simultaneous<=1 or not 0<=hours<=24: raise ValueError("Invalid charger group")
        installed=count*p/e
        rows.append(dict(kind=g["kind"],count=count,installed_input_kw=installed,demand_kw=installed*simultaneous,daily_kwh=installed*hours))
    demand=base+sum(r["demand_kw"] for r in rows)
    design=demand*(1+reserve/100)
    return dict(groups=rows,installed_input_kw=sum(r["installed_input_kw"] for r in rows),site_demand_kw=demand,design_kw=design,minimum_kva=design/f,balanced_current_a=load_current(design,v,f,3) if design else 0,daily_charging_kwh=sum(r["daily_kwh"] for r in rows))
