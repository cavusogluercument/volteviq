"""Preliminary overhead route quantities, not a mechanical design."""
from math import hypot, isfinite
from core import positive, parabolic_sag

def route_quantities(poles, distributed_load, horizontal_tension, conductors=3):
    if len(poles)<2 or type(conductors) is not int or conductors<1:
        raise ValueError("Invalid route")
    points=[]
    seen=set()
    for pole in poles:
        key=str(pole["id"]).strip()
        x,y=map(float,(pole["x"],pole["y"]))
        if not key or key in seen or not all(map(isfinite,(x,y))):
            raise ValueError("Invalid pole")
        seen.add(key)
        points.append((key,x,y))
    spans=[]
    for a,b in zip(points,points[1:]):
        length=positive(hypot(b[1]-a[1],b[2]-a[2]))
        sag=parabolic_sag(length,distributed_load,horizontal_tension)
        spans.append(dict(start=a[0],end=b[0],span_m=length,sag_m=sag))
    length=sum(s["span_m"] for s in spans)
    return dict(pole_count=len(points),spans=spans,route_m=length,straight_conductor_m=length*conductors)
