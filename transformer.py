"""Preliminary transformer demand and rated current calculations."""
from math import sqrt, isfinite
from core import positive

def size_transformer(loads, primary_v, secondary_v, reserve_percent, ratings_kva):
    primary,secondary=map(positive,(primary_v,secondary_v))
    reserve=float(reserve_percent)
    if not isfinite(reserve) or reserve<0:
        raise ValueError("Invalid reserve")
    p=q=0.0
    for load in loads:
        kw=positive(load["kw"])
        pf=positive(load["pf"])
        demand=float(load["demand"])
        if pf>1 or not 0<=demand<=1:
            raise ValueError("Invalid demand or power factor")
        p+=kw*demand
        q+=kw*demand*sqrt(1-pf**2)/pf
    if p<=0:
        raise ValueError("Positive demand required")
    kva=sqrt(p*p+q*q)
    required=kva*(1+reserve/100)
    rating=next((x for x in sorted(map(positive,ratings_kva)) if x>=required),None)
    return dict(demand_kw=p,demand_kvar=q,demand_kva=kva,required_kva=required,selected_kva=rating,primary_current_a=None if rating is None else rating*1000/(sqrt(3)*primary),secondary_current_a=None if rating is None else rating*1000/(sqrt(3)*secondary))
