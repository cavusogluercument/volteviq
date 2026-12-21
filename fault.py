"""Balanced three-phase bolted fault screening using supplied Thevenin impedance."""
from math import hypot,sqrt,isfinite
from core import positive
def three_phase_fault(voltage,r_ohm,x_ohm,breaking_ka,voltage_factor=1):
    v,c,b=map(positive,(voltage,voltage_factor,breaking_ka))
    r,x=map(float,(r_ohm,x_ohm))
    if not all(map(isfinite,(r,x))) or min(r,x)<0: raise ValueError("Invalid impedance")
    z=positive(hypot(r,x))
    ik=c*v/(sqrt(3)*z)/1000
    return dict(impedance_ohm=z,fault_ka=ik,breaking_ka=b,capacity_screen_pass=b>=ik)
