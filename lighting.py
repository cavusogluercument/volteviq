"""Preliminary indoor lumen method, not a photometric simulation."""
from math import ceil
from core import positive
def lumen_method(area_m2,target_lux,luminaire_lm,utilization,maintenance,watts,hours_per_day=8):
    a,e,f,u,m,w=map(positive,(area_m2,target_lux,luminaire_lm,utilization,maintenance,watts))
    h=float(hours_per_day)
    if u>1 or m>1 or not 0<=h<=24: raise ValueError("Invalid factors or operating hours")
    count=ceil(a*e/(f*u*m))
    return dict(count=count,maintained_lux=count*f*u*m/a,power_w=count*w,annual_kwh=count*w*h*365/1000)
