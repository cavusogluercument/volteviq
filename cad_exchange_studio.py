"""User-controlled interchange and explicit geometry limitations."""
import json, os, hashlib
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
from cad_exchange import read_dxf, export_geometry, convert_dwg

def render_exchange():
    st.header("CAD Exchange / DWG–DXF aktarımı")
    st.caption("Geometriden elektriksel bağlantı çıkarılmaz. Yalnızca desteklenen düz, düzlemsel çizgiler ölçülür.")
    fmt=st.radio("Kaynak dosya",["DXF","DWG (yetkili dönüştürücü)","TPRO (nötr DXF aktarımı)"])
    if fmt.startswith("TPRO"):
        st.warning("TPRO yerel proje biçimi doğrulanmadı. Yetkili üretici yazılımından DXF dışa aktarabiliyorsanız bu dosyayı yükleyin.")
    dwg=fmt.startswith("DWG")
    license_ok=False
    if dwg:
        st.markdown("[ODA ticari kullanım koşulları](https://www.opendesign.com/faq/question/what-are-oda-viewer-and-oda-file-converter)")
        license_ok=st.checkbox("Kurulu dönüştürücüyü ticari kullanmak için geçerli yetkim var.")
        st.caption("VOLTEVIQ_DWG_CONVERTER ortam değişkeniyle yetkili yerel dönüştürücü seçilir. Paket içinde verilmez.")
    f=st.file_uploader("CAD dosyası",type=["dwg"] if dwg else ["dxf"])
    units=st.selectbox("Çizim birimi",["auto","m","mm","cm","km","in","ft"],format_func=lambda x:"DXF biriminden oku" if x=="auto" else x)
    if f and st.button("Geometriyi incele"):
        try:
            raw=f.getvalue()
            original_sha=hashlib.sha256(raw).hexdigest()
            if dwg:
                raw=convert_dwg(raw,os.environ.get("VOLTEVIQ_DWG_CONVERTER",""),licensed=license_ok)
            result=read_dxf(raw,units)
            result["original_sha256"]=original_sha
            result["source_format"]="DWG via local converter" if dwg else "DXF"
            st.session_state["exchange_result"]=result
        except (ValueError,KeyError,TypeError,OSError) as e:
            st.error(str(e))
            st.session_state.pop("exchange_result",None)
    report=st.session_state.get("exchange_result")
    if report:
        st.metric("Desteklenen çizgiler",len(report["segments"]))
        st.metric("İncelenen toplam metraj (m)",f"{sum(report['layer_lengths_m'].values()):.3f}")
        if report["skipped"]:
            st.warning(f"Atlanan çizim öğeleri: {report['skipped']}. Toplam tam proje metrajı değildir.")
        st.dataframe(pd.DataFrame([{"layer":k,"length_m":v} for k,v in report["layer_lengths_m"].items()]))
        fig,ax=plt.subplots()
        for s in report["segments"][:5000]:
            a,b=s["start_m"],s["end_m"]
            ax.plot([a[0],b[0]],[a[1],b[1]],color="#087f8c",linewidth=1)
        ax.set_aspect("equal"); ax.set_xlabel("X (m)"); ax.set_ylabel("Y (m)")
        st.pyplot(fig);plt.close(fig)
        st.caption("Önizleme en çok 5.000 çizgi; dışa aktarma tüm kabul edilen çizgiler.")
        st.download_button("Geometri JSON",json.dumps(report,ensure_ascii=False,allow_nan=False),"geometry.json","application/json")
        st.download_button("Metre birimli DXF",export_geometry(report),"geometry.dxf","application/dxf")
