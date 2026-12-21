"""Preliminary single-sided road lighting layout and quantities."""
from math import ceil
from core import positive, load_current
def street_layout(length_m,max_spacing_m,watts,hours_per_day=12,voltage=230,pf=.95):
    length,spacing,power=map(positive,(length_m,max_spacing_m,watts))
    hours=float(hours_per_day)
    if not 0<=hours<=24: raise ValueError("Invalid operating hours")
    spans=ceil(length/spacing)
    if spans>100000: raise ValueError("Route too large")
    actual=length/spans
    count=spans+1
    kw=count*power/1000
    return dict(pole_count=count,positions_m=[i*actual for i in range(count)],spacing_m=actual,route_m=length,installed_kw=kw,annual_kwh=kw*hours*365,single_phase_equivalent_a=load_current(kw,voltage,pf,1))
