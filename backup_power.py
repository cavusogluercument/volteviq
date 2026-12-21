"""Preliminary steady-state backup power and battery energy sizing."""
from core import positive
def backup_size(kw,pf,reserve_percent,hours,efficiency,usable_fraction,battery_voltage):
    p,f,t,e,u,v=map(positive,(kw,pf,hours,efficiency,usable_fraction,battery_voltage))
    reserve=float(reserve_percent)
    if not 0<=reserve<=100 or max(f,e,u)>1: raise ValueError("Invalid sizing inputs")
    design=p*(1+reserve/100)
    energy=design*t/(e*u)
    return dict(design_kw=design,minimum_kva=design/f,battery_nominal_kwh=energy,battery_nominal_ah=energy*1000/v)
