"""Offline telemetry screening; no live SCADA or control."""
from math import isfinite
from core import positive
def analyze_telemetry(samples, nominal_v, tolerance_percent, max_current_a, max_gap_seconds=300):
    v,limit,gap=map(positive,(nominal_v,max_current_a,max_gap_seconds))
    tol=float(tolerance_percent)
    if not 0<tol<100: raise ValueError("Invalid tolerance")
    alarms=[]; energy=0.; previous=None; missing=0; covered=0.
    for s in samples:
        t,u,i,p=map(float,(s["timestamp_s"],s["voltage_v"],s["current_a"],s["power_kw"]))
        if not all(map(isfinite,(t,u,i,p))) or min(u,i,p)<0: raise ValueError("Invalid sample")
        if previous is not None:
            dt=t-previous[0]
            if dt<=0: raise ValueError("Timestamps must increase")
            if dt>gap:
                missing+=1
                alarms.append(dict(timestamp_s=t,code="DATA_GAP"))
            else:
                energy+=(p+previous[1])*dt/7200
                covered+=dt
        if abs(u-v)>v*tol/100: alarms.append(dict(timestamp_s=t,code="VOLTAGE_LIMIT"))
        if i>limit: alarms.append(dict(timestamp_s=t,code="CURRENT_LIMIT"))
        previous=(t,p)
    return dict(energy_kwh=energy,covered_seconds=covered,gap_count=missing,alarms=alarms,sample_count=len(samples))
