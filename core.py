"""Preliminary engineering calculations, not approved design outputs."""
from math import sqrt, isfinite
from decimal import Decimal

def positive(x):
    x=float(x)
    if not isfinite(x) or x<=0: raise ValueError('Positive finite value required')
    return x

def load_current(kw, voltage, pf=1, phases=3):
    kw,voltage,pf=map(positive,(kw,voltage,pf))
    if pf>1 or phases not in (1,3): raise ValueError('Invalid power factor or phases')
    return kw*1000/(voltage*pf*(sqrt(3) if phases==3 else 1))

def voltage_drop(current,length,r,x,pf,phases=3):
    current,length=map(positive,(current,length))
    r,x,pf=map(float,(r,x,pf))
    if not all(map(isfinite,(r,x,pf))) or min(r,x)<0 or not 0<pf<=1 or phases not in (1,3): raise ValueError('Invalid parameters')
    return (sqrt(3) if phases==3 else 2)*current*length/1000*(r*pf+x*sqrt(1-pf**2))

def progress_payment(quantity,previous,unit_price):
    q,p,u=map(lambda v:Decimal(str(v)),(quantity,previous,unit_price))
    if not all(v.is_finite() for v in (q,p,u)) or min(q,p,u)<0 or p>q: raise ValueError('Invalid quantities or price')
    return (q-p)*u

def parabolic_sag(span, distributed_load, horizontal_tension):
    """Equal-level supports; preliminary small-sag approximation only."""
    l,w,h=map(positive,(span,distributed_load,horizontal_tension))
    f=w*l*l/(8*h)
    if not isfinite(f) or f/l>0.1: raise ValueError('Small-sag approximation exceeded')
    return f
