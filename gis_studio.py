"""Geographic route preview and interchange exports."""
import json
from pathlib import Path
from xml.etree.ElementTree import Element,SubElement,tostring
import pandas as pd
import streamlit as st
from gis_route import route_report

def export_kml(points):
    report=route_report(points)
    root=Element("kml",xmlns="http://www.opengis.net/kml/2.2")
    doc=SubElement(root,"Document")
    mark=SubElement(doc,"Placemark")
    SubElement(mark,"name").text="Volteviq route"
    line=SubElement(mark,"LineString")
    SubElement(line,"tessellate").text="1"
    SubElement(line,"coordinates").text=" ".join(f"{lon},{lat},0" for lon,lat in report["geojson"]["geometry"]["coordinates"])
    return tostring(root,encoding="utf-8",xml_declaration=True)

def render_gis():
    st.header("Volteviq GIS")
    st.caption("WGS84 • Sentetik güzergah • Yatay küresel mesafe, haritacılık ölçümü değildir.")
    example=json.loads((Path(__file__).resolve().parent/"examples/field_gis_route.json").read_text(encoding="utf-8"))
    frame=pd.DataFrame(example["points"],columns=["longitude","latitude"])
    frame["kind"]=["Trafo","Direk","Abone"]
    edited=st.data_editor(frame,num_rows="dynamic",key="gis_points")
    try:
        points=edited[["longitude","latitude"]].values.tolist()
        report=route_report(points)
        st.metric("Yaklaşık hat uzunluğu (m)",round(report["length_m"],2))
        st.map(edited,latitude="latitude",longitude="longitude")
        st.line_chart(edited.set_index("longitude")["latitude"]) if edited["longitude"].is_unique and edited["longitude"].is_monotonic_increasing else None
        st.dataframe(pd.DataFrame({"Etap":range(1,len(points)),"Mesafe (m)":report["segments_m"]}))
        st.write("Noktalar girilen sırayla bağlanır. Harita işaretçileri konumları gösterir; hat geometrisi dışa aktarılan dosyalarda bulunur.")
        st.download_button("GeoJSON",json.dumps(report["geojson"],ensure_ascii=False),"route.geojson","application/geo+json")
        st.download_button("KML",export_kml(points),"route.kml","application/vnd.google-earth.kml+xml")
    except (ValueError,TypeError,KeyError,ArithmeticError) as exc: st.error(str(exc))
