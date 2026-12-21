"""Reproducible benchmark evidence, NOT an independent engineering sign-off."""
from __future__ import annotations
from dataclasses import dataclass
from datetime import datetime, timezone
from hashlib import sha256
from math import isfinite
from pathlib import Path

from core import load_current, voltage_drop, parabolic_sag, progress_payment
from compensation import compensate
from fault import three_phase_fault
from transformer import size_transformer
from lighting import lumen_method
from design import analyze_network
from motor_panel import motor_schedule

VOLTAGE_REF="https://www.electrical-installation.org/enwiki/Calculation_of_voltage_drop_in_steady_load_conditions"
COMP_REF="https://www.electrical-installation.org/enwiki/Theoretical_principles_to_improve_power_factor"
FAULT_REF="https://www.electrical-installation.org/?title=3-phase_short-circuit_current_%28Isc%29_at_any_point_within_a_LV_installation"

@dataclass(frozen=True)
class Case:
    name: str
    units: str
    source: str
    inputs: str
    run: object
    expected: float
    tolerance: float

def cases():
    """Fixed expected values, not calculated with implementation under test."""
    return (
        Case("SCH-V01","V",VOLTAGE_REF+"#Example_1","35 mm² Cu; 50m; 100A; PF .8; R=23.7/35; X=.08",
             lambda:voltage_drop(100,50,23.7/35,.08,.8,3),5.,.30),
        Case("SCH-V02","V",VOLTAGE_REF+"#Example_1","35 mm² Cu; 50m; 500A; PF .35; R=23.7/35; X=.08",
             lambda:voltage_drop(500,50,23.7/35,.08,.35,3),13.5,.50),
        Case("SCH-V03","V",VOLTAGE_REF+"#Example_2","2.5 mm² Cu; 20m; 20A; PF 1; R=23.7/2.5",
             lambda:voltage_drop(20,20,23.7/2.5,0,1,1),7.6,.10),
        Case("SCH-C01","kvar",COMP_REF,"100kW; PF .75→.93; reference uses rounded tangent",
             lambda:compensate(100,.75,.93)["capacitor_kvar"],48.,1.0),
        Case("AN-I01","A","Analytical fixture: 2300 W / 230 V","2.3kW; 230V; PF1; 1 phase",
             lambda:load_current(2.3,230,1,1),10.,1e-9),
        Case("AN-I02","A","Analytical fixture: balanced three-phase power","12kW; 400V; PF .8",
             lambda:load_current(12,400,.8,3),21.6506350946,1e-8),
        Case("AN-F01","kA",FAULT_REF+" (analytical fixture with supplied impedance)","400V; R=.03Ω; X=.04Ω; c=1",
             lambda:three_phase_fault(400,.03,.04,10)["fault_ka"],4.6188021535,1e-8),
        Case("AN-S01","m","Analytical fixture: equal supports, small sag","50m; 10N/m; 2500N",
             lambda:parabolic_sag(50,10,2500),1.25,1e-9),
        Case("AN-T01","kVA","Analytical fixture: 80 kW / PF 0.8 × 1.25","100 kW; demand=.8; PF=.8; reserve25%",
             lambda:size_transformer([{"kw":100,"pf":.8,"demand":.8}],33000,400,25,[100,125,160])["required_kva"],125.,1e-8),
        Case("AN-L01","count","Analytical fixture: lumen method, rounded up","100 m²; 300 lx; 3000lm; UF=.6; MF=.8",
             lambda:lumen_method(100,300,3000,.6,.8,30)["count"],21.,0),
        Case("AN-M01","kW","Analytical fixture: output/efficiency","9kW; efficiency .9; PF .8",
             lambda:motor_schedule([{"id":"M1","output_kw":9,"efficiency":.9,"pf":.8}])["total_input_kw"],10.,1e-8),
        Case("AN-G01","m","Analytical fixture: 3-4-5 right triangle","(0,0)→(3,4)",
             lambda:analyze_network([{"id":"A","x":0,"y":0},{"id":"B","x":3,"y":4}],[{"id":"L","start":"A","end":"B","cable":"C"}])["quantities"]["C"],5.,1e-9),
        Case("AN-P01","TRY","Analytical fixture: approved quantity difference × price","100−60 at 45",
             lambda:progress_payment(100,60,45),1800.,0),
    )

def run_validation():
    rows=[]
    for c in cases():
        try:
            actual=float(c.run())
            error=abs(actual-c.expected)
            ok=isfinite(actual) and error<=c.tolerance
        except Exception as e:
            actual=None;error=None;ok=False
        rows.append({"case":c.name,"units":c.units,"reference":c.source,"input":c.inputs,
                     "expected":c.expected,"actual":actual,"absolute_error":error,"tolerance":c.tolerance,"pass":ok})
    root=Path(__file__).resolve().parent
    hashes={p.name:sha256(p.read_bytes()).hexdigest() for name in ("core.py","compensation.py","fault.py","transformer.py","lighting.py","design.py","motor_panel.py","validation_suite.py") if (p:=root/name).is_file()}
    return {"version":(root/"VERSION").read_text().strip(),"generated_utc":datetime.now(timezone.utc).isoformat(),
            "passed":sum(r["pass"] for r in rows),"total":len(rows),"cases":rows,"source_sha256":hashes,
            "independent_engineer_approved":False,"status":"software_benchmark_only"}

def render_validation():
    import json
    import streamlit as st
    import pandas as pd
    st.header("Doğrulama merkezi / Benchmark")
    st.warning("Bağımsız yetkili mühendis onayı değildir. Referans örnekler ve analitik testler yalnızca belirtilen varsayımları kapsar.")
    result=run_validation()
    st.metric("Başarılı örnekler",f"{result['passed']}/{result['total']}")
    st.dataframe(pd.DataFrame(result["cases"]))
    st.download_button("Doğrulama kanıtı JSON",json.dumps(result,ensure_ascii=False,indent=2,allow_nan=False),"validation-evidence.json","application/json")
    st.caption("Mühendislik incelemesi: GitHub docs/INDEPENDENT_ACCEPTANCE.md.")
