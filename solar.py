"""Preliminary PV string and annual yield screening."""
from math import isfinite
from core import positive
def pv_design(series, strings, module_w, voc, vmp, voc_coeff, vmp_coeff, cold_c, hot_c, inverter_kw, max_dc_v, mppt_min, mppt_max, irradiation, performance_ratio):
    if any(type(n) is not int or n<1 for n in (series,strings)): raise ValueError("Invalid string counts")
    w,oc,mp,ac,limit,lo,hi,irr,pr=map(positive,(module_w,voc,vmp,inverter_kw,max_dc_v,mppt_min,mppt_max,irradiation,performance_ratio))
    a,b,c,h=map(float,(voc_coeff,vmp_coeff,cold_c,hot_c))
    if not all(map(isfinite,(a,b,c,h))) or not -0.02<a<=0 or not -0.02<b<=0 or c>25 or h<25 or mp>=oc or lo>=hi or hi>limit or pr>1: raise ValueError("Invalid PV inputs")
    cold_voc=series*oc*(1+a*(c-25))
    hot_vmp=series*mp*(1+b*(h-25))
    cold_vmp=series*mp*(1+b*(c-25))
    if hot_vmp<=0: raise ValueError("Invalid temperature model")
    dc=series*strings*w/1000
    return dict(modules=series*strings,dc_kwp=dc,dc_ac_ratio=dc/ac,cold_voc_v=cold_voc,hot_vmp_v=hot_vmp,cold_vmp_v=cold_vmp,voltage_screen_pass=cold_voc<=limit and hot_vmp>=lo and cold_vmp<=hi,annual_kwh=dc*irr*pr)
