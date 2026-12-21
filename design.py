"""Metric network geometry and preliminary cable takeoff."""
from math import hypot, isfinite
from collections import defaultdict

def analyze_network(nodes, edges):
    points = {}
    for node in nodes:
        key = str(node["id"]).strip()
        x,y = float(node["x"]),float(node["y"])
        if not key or key in points or not all(map(isfinite,(x,y))):
            raise ValueError("Invalid or duplicate node")
        points[key]=(x,y)
    totals=defaultdict(float)
    segments=[]
    seen=set()
    for edge in edges:
        a,b=str(edge["start"]).strip(),str(edge["end"]).strip()
        key=str(edge["id"]).strip()
        cable=str(edge["cable"]).strip()
        if not key or key in seen or a==b or a not in points or b not in points or not cable:
            raise ValueError("Invalid network segment")
        seen.add(key)
        length=hypot(points[a][0]-points[b][0],points[a][1]-points[b][1])
        if not isfinite(length) or length<=0:
            raise ValueError("Invalid segment length")
        totals[cable]+=length
        segments.append(dict(id=key,start=a,end=b,cable=cable,length_m=length))
    return dict(segments=segments, quantities=dict(totals))
