"""Editable drawing takeoff and preliminary estimate."""
import json
from pathlib import Path
import pandas as pd
import streamlit as st
from design import analyze_network
from takeoff import estimate_drawing
from reports import safe_cell

def render_takeoff():
    st.header("Volteviq Quantity Takeoff")
    st.caption("Metre cinsinden düzlemsel koordinatlar; örnek fiyatlar resmî poz değildir.")
    data=json.loads((Path(__file__).resolve().parent/"examples/field_drawing_estimate.json").read_text(encoding="utf-8"))
    upload=st.file_uploader("CAD JSON çizimi",type=["json"],key="takeoff_upload")
    try:
        if upload is not None:
            from project_validation import import_network
            imported=import_network(upload.getvalue())
            data.update(nodes=imported["nodes"],edges=imported["edges"])
        nodes=st.data_editor(pd.DataFrame(data["nodes"]),num_rows="dynamic",key="takeoff_nodes")
        edges=st.data_editor(pd.DataFrame(data["edges"]),num_rows="dynamic",key="takeoff_edges")
        catalog=st.data_editor(pd.DataFrame([dict(code=k,**v) for k,v in data["catalog"].items()]),num_rows="dynamic",key="takeoff_catalog")
        node_map=json.loads(st.text_area("Nokta türü / poz eşleştirmesi",json.dumps(data["node_codes"],ensure_ascii=False)))
        cable_map=json.loads(st.text_area("Kablo türü / poz eşleştirmesi",json.dumps(data["cable_codes"],ensure_ascii=False)))
        allowance=st.number_input("Kablo ilave payı (%)",min_value=0.,max_value=100.,value=5.)
        n,e=nodes.to_dict("records"),edges.to_dict("records")
        geometry=analyze_network(n,e)
        st.metric("Net hat uzunluğu (m)",round(sum(geometry["quantities"].values()),2))
        st.dataframe(pd.DataFrame(geometry["segments"]))
        rows=catalog.to_dict("records")
        if len({x["code"] for x in rows})!=len(rows): raise ValueError("Tekrarlanan poz kodu")
        prices={x["code"]:x for x in rows}
        result=estimate_drawing(n,e,prices,node_map,cable_map,allowance)
        table=pd.DataFrame(result["items"])
        st.dataframe(table)
        st.metric("Ön keşif (TL)",str(result["total"]))
        st.write("Net uzunluk koordinatlardan hesaplanır; ilave pay yalnızca kabloya uygulanır. Nokta türleri adet olarak sayılır.")
        st.download_button("Metraj CSV",table.map(safe_cell).to_csv(index=False),"takeoff.csv","text/csv")
        st.download_button("Metraj JSON",json.dumps(result,default=str,ensure_ascii=False,allow_nan=False),"takeoff.json","application/json")
    except (ValueError,KeyError,TypeError,ArithmeticError,AttributeError) as exc: st.error(str(exc))
