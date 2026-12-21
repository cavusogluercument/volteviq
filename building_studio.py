"""Educational building circuit schedule workspace."""
import json
from pathlib import Path
import pandas as pd
import streamlit as st
from building import circuit_schedule
def render_building():
    st.header("Volteviq Building Designer")
    st.caption("Ön tasarım • Örnek yükler ve güzergahlar; onaylı tesisat projesi değildir.")
    example=json.loads((Path(__file__).resolve().parent/"examples/field_apartment.json").read_text(encoding="utf-8"))
    voltage=st.number_input("Faz-nötr gerilimi (V)",min_value=1.,value=230.)
    circuits=st.data_editor(pd.DataFrame(example["circuits"]),num_rows="dynamic",key="building_circuits")
    try:
        records=circuits.to_dict("records")
        for row in records:
            count=row["points"]
            if isinstance(count,bool) or not float(count).is_integer(): raise ValueError("Sorti sayısı tam sayı olmalıdır.")
            row["points"]=int(count)
        report=circuit_schedule(records,voltage)
        cols=st.columns(3)
        cols[0].metric("Kurulu güç (kW)",round(report["installed_kw"],3))
        cols[1].metric("Sorti / nokta",report["points"])
        cols[2].metric("Kablo güzergahı (m)",round(sum(report["cable_m"].values()),2))
        st.subheader("Linye yük cetveli")
        st.dataframe(pd.DataFrame(report["circuits"]))
        st.subheader("Kablo metrajı")
        st.dataframe(pd.DataFrame(list(report["cable_m"].items()),columns=["Kablo","Metre"]))
        st.latex(r"P=n P_{nokta}")
        st.latex(r"I=P/(U\cos\varphi)")
        st.write("Güç watt cinsindedir. Her linye için nokta sayısı ile birim güç çarpılır. Güzergah uzunlukları kablo türüne göre toplanır.")
        st.download_button("Yük cetveli CSV",pd.DataFrame(report["circuits"]).to_csv(index=False),"circuits.csv","text/csv")
        st.download_button("Proje raporu JSON",json.dumps(dict(voltage=voltage,inputs=records,result=report),ensure_ascii=False,allow_nan=False),"building.json","application/json")
    except (ValueError,KeyError,TypeError,ArithmeticError) as exc: st.error(str(exc))
