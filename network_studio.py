"""Guided radial network workspace."""
import json
from io import StringIO
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
from design import analyze_network
from single_line import single_line
from dxf_export import export_dxf
def render_network():
    st.header("AG/OG Network Designer")
    st.caption("Koordinatlar metre cinsindedir. Ön tasarım; resmi proje onayı değildir.")
    nodes=st.data_editor(pd.DataFrame([dict(id="TR1",x=0.,y=0.,kind="transformer"),dict(id="D1",x=50.,y=0.,kind="pole"),dict(id="A1",x=50.,y=30.,kind="subscriber")]),num_rows="dynamic",key="pro_nodes",column_config={"kind":st.column_config.SelectboxColumn("Eleman",options=["transformer","pole","subscriber","panel"],required=True)})
    edges=st.data_editor(pd.DataFrame([dict(id="L1",start="TR1",end="D1",cable="DEMO-AG",layer="AG"),dict(id="L2",start="D1",end="A1",cable="DEMO-ABONE",layer="AG")]),num_rows="dynamic",key="pro_edges")
    n,e=nodes.to_dict("records"),edges.to_dict("records")
    source=st.selectbox("Kaynak",list(nodes["id"]))
    try:
        report=analyze_network(n,e)
        svg=single_line(n,e,source)
        st.metric("Toplam hat (m)",round(sum(report["quantities"].values()),2))
        fig,ax=plt.subplots()
        points={v["id"]:(v["x"],v["y"]) for v in n}
        for seg in report["segments"]:
            a,b=points[seg["start"]],points[seg["end"]]
            ax.plot([a[0],b[0]],[a[1],b[1]],marker="o")
        for key,(x,y) in points.items(): ax.annotate(key,(x,y))
        ax.set_aspect("equal"); ax.grid(True); ax.set_xlabel("X (m)"); ax.set_ylabel("Y (m)")
        st.pyplot(fig); plt.close(fig)
        st.image(svg)
        st.dataframe(pd.DataFrame(report["segments"]))
        st.dataframe(pd.DataFrame(list(report["quantities"].items()),columns=["Kablo","Metre"]))
        st.download_button("Tek hat SVG",svg,"single-line.svg","image/svg+xml")
        st.download_button("Proje JSON",json.dumps(dict(nodes=n,edges=e),ensure_ascii=False,allow_nan=False),"network.json","application/json")
        out=StringIO()
        export_dxf(out,n,e)
        st.download_button("DXF indir",out.getvalue(),"network.dxf","application/dxf")
    except (ValueError,KeyError,TypeError,ArithmeticError) as exc:
        st.error(str(exc))
