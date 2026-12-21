"""Preliminary inductive sinusoidal load compensation."""
from math import sqrt
from core import positive, load_current
def compensate(kw, initial_pf, target_pf, voltage=400):
    p,a,b,v=map(positive,(kw,initial_pf,target_pf,voltage))
    if not a<=b<=1: raise ValueError("Expected initial PF <= target PF <= 1")
    q1=p*sqrt(1-a*a)/a
    q2=p*sqrt(1-b*b)/b
    i1=load_current(p,v,a,3)
    i2=load_current(p,v,b,3)
    return dict(initial_kvar=q1,target_kvar=q2,capacitor_kvar=q1-q2,initial_kva=p/a,target_kva=p/b,initial_a=i1,target_a=i2,current_reduction_percent=100*(1-i2/i1))
