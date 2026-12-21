"""Preliminary rectangular trench quantities; dimensions are project inputs."""
from core import positive
def trench_quantities(length,width,depth,bedding_depth,cable_count=1):
    l,w,d,b=map(positive,(length,width,depth,bedding_depth))
    if b>=d or type(cable_count) is not int or cable_count<1:
        raise ValueError("Invalid bedding or cable count")
    return {"excavation_m3":l*w*d,"bedding_m3":l*w*b,"remaining_volume_m3":l*w*(d-b),"surface_m2":l*w,"cable_m":l*cable_count}
