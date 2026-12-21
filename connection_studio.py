"""Subscriber connection preliminary design UI."""
import json
from pathlib import Path
import pandas as pd
import streamlit as st
from connection import assess_connection
from single_line import single_line
def render_connection():
    st.header("Abone bağlantı projesi")
    st.caption("Ön tasarım: koruma koordinasyonu ve dağıtım şirketi onayı ayrıca gereklidir.")
    kind=st.selectbox("Abone türü",["Mesken","Ticarethane","Sanayi"])
    kw=st.number_input("Kurulu güç (kW)",min_value=0.01,value=10.)
    demand=st.number_input("Talep faktörü",min_value=0.01,max_value=1.,value=1.)
    phases=st.radio("Faz sayısı",[1,3],horizontal=True)
    voltage=st.number_input("Gerilim (V)",min_value=1.,value=230. if phases==1 else 400.,key=f"connection_voltage_{phases}")
    pf=st.number_input("Güç faktörü",min_value=0.01,max_value=1.,value=1.)
    length=st.number_input("Tek yön güzergah (m)",min_value=0.1,value=30.)
    limit=st.number_input("Proje gerilim düşümü sınırı (%)",min_value=0.01,value=3.)
    example=json.loads((Path(__file__).resolve().parent/"examples/field_subscriber.json").read_text(encoding="utf-8"))
    st.warning("Kablo tablosu sentetik örnektir. Üretici verileri ve tesis koşullarına göre düzenleyin.")
    candidates=st.data_editor(pd.DataFrame(example["candidates"]),num_rows="dynamic",key="connection_candidates")
    try:
        result=assess_connection(kw,demand,voltage,pf,phases,length,candidates.to_dict("records"),limit)
        st.metric("Talep gücü (kW)",round(kw*demand,3))
        st.metric("Hesap akımı (A)",round(result["current_a"],3))
        st.latex(r"I=1000 P/(U cos\varphi)" if phases==1 else r"I=1000 P/(\sqrt{3}U cos\varphi)")
        st.write("Akım taşıma kapasitesi ve gerilim düşümü sınırını birlikte sağlayan en küçük aday kesit seçilir.")
        st.dataframe(pd.DataFrame(result["candidates"]))
        selected=result["selected"]
        if selected:
            st.metric("Ön seçilen kesit (mm²)",selected["section_mm2"])
        else: st.warning("Uygun aday bulunamadı.")
        nodes=[dict(id="Kaynak",kind="panel"),dict(id="Sayaç"),dict(id="Abone",kind="subscriber")]
        edges=[dict(start="Kaynak",end="Sayaç",cable="Bağlantı"),dict(start="Sayaç",end="Abone",cable="Tesisat")]
        svg=single_line(nodes,edges,"Kaynak")
        st.image(svg)
        st.download_button("Şema SVG",svg,"connection.svg","image/svg+xml")
        st.download_button("Hesap raporu JSON",json.dumps(dict(subscriber=kind,inputs=dict(kw=kw,demand=demand,voltage=voltage,pf=pf,phases=phases,length=length,drop_limit_percent=limit),result=result),ensure_ascii=False,allow_nan=False),"connection.json","application/json")
    except (ValueError,KeyError,TypeError,ArithmeticError) as exc: st.error(str(exc))
