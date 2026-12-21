"""Spherical WGS84-coordinate route screening, not survey-grade measurement."""
from math import radians,sin,cos,asin,sqrt,isfinite
def coordinate(point):
    lon,lat=map(float,point)
    if not all(map(isfinite,(lon,lat))) or not -180<=lon<=180 or not -90<=lat<=90: raise ValueError("Invalid longitude/latitude")
    return lon,lat
def distance_m(a,b):
    lon1,lat1=map(radians,coordinate(a)); lon2,lat2=map(radians,coordinate(b))
    h=sin((lat2-lat1)/2)**2+cos(lat1)*cos(lat2)*sin((lon2-lon1)/2)**2
    return 2*6371008.8*asin(sqrt(min(1,max(0,h))))
def route_report(points):
    coords=[coordinate(p) for p in points]
    if len(coords)<2: raise ValueError("At least two points required")
    segments=[distance_m(a,b) for a,b in zip(coords,coords[1:])]
    if any(s<=0 for s in segments): raise ValueError("Repeated route point")
    total=sum(segments)
    return dict(length_m=total,segments_m=segments,geojson={"type":"Feature","geometry":{"type":"LineString","coordinates":[list(p) for p in coords]},"properties":{"approximate_length_m":total}})
