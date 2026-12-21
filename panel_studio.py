"""Preliminary balanced MCC and compensation workspace."""
import json
from pathlib import Path
from math import sqrt,hypot
import pandas as pd
import streamlit as st
from motor_panel import motor_schedule
from compensation import compensate
def render_panel():
    st.header("Volteviq Panel Designer")
    st.caption("Dengeli, sinüzoidal, endüktif yük varsayımı. Koruma ve pano onayı değildir.")
    example=json.loads((Path(__file__).resolve().parent/"examples/field_motor_panel.json").read_text(encoding="utf-8"))
    voltage=st.number_input("Hat gerilimi (V)",min_value=1.,value=400.)
    motors=st.data_editor(pd.DataFrame(example["motors"]),num_rows="dynamic",key="panel_motors")
    target=st.number_input("Hedef güç faktörü",min_value=0.01,max_value=1.,value=.95)
    try:
        records=motors.to_dict("records")
        if not records: raise ValueError("En az bir motor gerekli")
        report=motor_schedule(records,voltage)
        p=report["total_input_kw"]
        q=sum(row["input_kw"]*sqrt(max(0,1-float(m["pf"])**2))/float(m["pf"]) for row,m in zip(report["motors"],records))
        s=hypot(p,q)
        pf=p/s
        cols=st.columns(3)
        cols[0].metric("Aktif güç (kW)",round(p,3))
        cols[1].metric("Görünür güç (kVA)",round(s,3))
        cols[2].metric("Dengeli hat akımı (A)",round(s*1000/(sqrt(3)*voltage),3))
        st.dataframe(pd.DataFrame(report["motors"]))
        st.write("Toplam güç faktörü:",round(pf,4)," • Reaktif güç (kVAr):",round(q,3))
        st.latex(r"P_{in}=P_{out}/\eta")
        st.latex(r"S=\sqrt{P^2+Q^2}")
        comp=compensate(p,pf,target,voltage) if target>=pf else None
        if comp is None: st.info("Mevcut güç faktörü hedefi zaten karşılıyor.")
        else: st.metric("Teorik kondansatör gücü (kVAr)",round(comp["capacitor_kvar"],3))
        st.warning("Motor kalkışı, harmonikler, rezonans, kısa devre, bara termik dayanımı ve koruma koordinasyonu ayrıca incelenmelidir.")
        st.download_button("Motor cetveli CSV",pd.DataFrame(report["motors"]).to_csv(index=False),"motors.csv","text/csv")
        st.download_button("Pano raporu JSON",json.dumps(dict(voltage=voltage,inputs=records,target_pf=target,report=report,total_kvar=q,total_kva=s,aggregate_pf=pf,compensation=comp),ensure_ascii=False,allow_nan=False),"panel.json","application/json")
    except (ValueError,KeyError,TypeError,ArithmeticError) as exc: st.error(str(exc))
