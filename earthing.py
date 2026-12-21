"""Approximate isolated vertical rod resistance in homogeneous soil."""
from math import log, pi
from core import positive
def rod_resistance(resistivity, length, diameter):
    rho,l,d=map(positive,(resistivity,length,diameter))
    if l/d<20: raise ValueError("Slender rod approximation requires L/d >= 20")
    return rho/(2*pi*l)*(log(8*l/d)-1)
