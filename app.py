import streamlit as st
import json
from pathlib import Path
from projects import ProjectStore, project_db_path
from design import analyze_network
from symbols import SYMBOLS, symbol_for
from layers import LAYERS, visible_segments
import matplotlib.pyplot as plt
import pandas as pd
from io import StringIO, BytesIO
from core import load_current, voltage_drop, parabolic_sag
from cost import summarize
from catalog_studio import render_catalog
from ledger import build_payment
from final_account import reconcile
from reports import export_payment
from xlsx_report import export_xlsx
from pdf_report import export_pdf
from studio_modules import MODULES, render_module
from smart_ui import render_guide, render_academy
from network_studio import render_network
from connection_studio import render_connection
from building_studio import render_building
from panel_studio import render_panel
from gis_studio import render_gis
from takeoff_studio import render_takeoff
from estimate_studio import render_estimate
from payment_studio import render_payment
from academy_quiz import render_quiz
from engineering_review import render_review
from cad_exchange_studio import render_exchange
from validation_suite import render_validation

st.set_page_config(page_title="Volteviq Studio", layout="wide")
st.title("Volteviq Studio")
st.caption("v" + Path(__file__).with_name("VERSION").read_text(encoding="utf-8").strip() + " • Ön tasarım ve hesaplama prototipi")
mode=st.sidebar.radio("Kullanıcı seviyesi",["Başlangıç","Mühendis","Uzman"])
page=st.sidebar.radio("Modüller",["Proje merkezi","Şebeke çizimi","Elektrik hesapları","Mekanik","Poz kütüphanesi","Yeşil defter","Kesin hesap","Hakediş"]+list(MODULES)+["Proje rehberi","Academy","AG/OG Designer","Abone bağlantısı","Bina tasarımı","Pano tasarımı","GIS güzergahı","Otomatik metraj","Poz ve keşif","Saha hakedişi","Academy sınavı","Mühendislik kontrolü","CAD aktarımı","Doğrulama merkezi"])
try:
    if page=="Doğrulama merkezi":
        render_validation()
    elif page=="CAD aktarımı":
        render_exchange()
    elif page=="Academy sınavı":
        render_quiz()
    elif page=="Mühendislik kontrolü":
        render_review()
    elif page=="Saha hakedişi":
        render_payment()
    elif page=="Poz ve keşif":
        render_estimate()
    elif page=="Otomatik metraj":
        render_takeoff()
    elif page=="GIS güzergahı":
        render_gis()
    elif page=="Pano tasarımı":
        render_panel()
    elif page=="Bina tasarımı":
        render_building()
    elif page=="Abone bağlantısı":
        render_connection()
    elif page=="AG/OG Designer":
        render_network()
    elif page=="Proje rehberi":
        render_guide(mode)
    elif page=="Academy":
        render_academy(mode)
    elif page in MODULES:
        render_module(page)
    elif page=="Proje merkezi":
        st.header("Elektrik mühendisliği çalışma alanı")
        store=ProjectStore(project_db_path())
        with st.form("new_project",clear_on_submit=True):
            name=st.text_input("Proje adı")
            kind=st.selectbox("Proje türü",["Bina","AG şebeke","OG şebeke","Abone bağlantısı","Hakediş"])
            if st.form_submit_button("Proje oluştur"):
                store.create(name,kind)
                st.success("Proje kaydedildi")
        st.dataframe(pd.DataFrame(store.list()))
        st.info("CAD ve GIS çizim motorları bu arayüze henüz entegre edilmedi.")
    elif page=="Şebeke çizimi":
        st.header("Koordinat tabanlı AG/OG şebeke taslağı")
        nodes=st.data_editor(pd.DataFrame([dict(id="TR",x=0.0,y=0.0,kind="Trafo"),dict(id="D1",x=50.0,y=0.0,kind="AG direği"),dict(id="D2",x=50.0,y=40.0,kind="Abone")]),num_rows="dynamic",key="network_nodes",column_config={"kind":st.column_config.SelectboxColumn("Sembol",options=list(SYMBOLS),required=True)})
        edges=st.data_editor(pd.DataFrame([dict(id="L1",start="TR",end="D1",cable="DEMO-01",layer="AG"),dict(id="L2",start="D1",end="D2",cable="DEMO-01",layer="AG")]),num_rows="dynamic",key="network_edges",column_config={"layer":st.column_config.SelectboxColumn("Katman",options=list(LAYERS),required=True)})
        visible=st.multiselect("Görünür katmanlar",list(LAYERS),default=list(LAYERS))
        result=analyze_network(nodes.to_dict("records"),edges.to_dict("records"))
        points={str(n["id"]).strip():(float(n["x"]),float(n["y"])) for n in nodes.to_dict("records")}
        fig,ax=plt.subplots()
        for seg in visible_segments(result["segments"],edges.to_dict("records"),visible):
            a,b=points[seg["start"]],points[seg["end"]]
            ax.plot([a[0],b[0]],[a[1],b[1]],color=LAYERS[seg["layer"]])
            ax.annotate(f'{seg["length_m"]:.1f} m',((a[0]+b[0])/2,(a[1]+b[1])/2))
        for node in nodes.to_dict("records"):
            name=str(node["id"]).strip()
            x,y=points[name]
            marker,label=symbol_for(node["kind"])
            ax.scatter(x,y,color="#164e63",marker=marker,s=65)
            ax.annotate(f"{name} ({label})",(x,y),xytext=(5,5),textcoords="offset points")
        ax.set_aspect("equal",adjustable="datalim")
        ax.set_xlabel("X (m)")
        ax.set_ylabel("Y (m)")
        ax.grid(True,alpha=.25)
        st.pyplot(fig)
        plt.close(fig)
        st.subheader("Otomatik kablo metrajı")
        st.caption("Gizlenen katmanlar toplam metraja dahildir.")
        quantities=pd.DataFrame([dict(code=k,length_m=v) for k,v in result["quantities"].items()])
        st.dataframe(quantities)
        st.download_button("Metraj CSV indir",quantities.to_csv(index=False),"metraj.csv","text/csv")
    elif page=="Elektrik hesapları":
        kw=st.number_input("Güç (kW)",min_value=0.01,value=15.0)
        v=st.number_input("Gerilim (V)",min_value=1.0,value=400.0)
        pf=st.number_input("Güç faktörü",min_value=0.01,max_value=1.0,value=0.9)
        phases=st.radio("Faz",[1,3],index=1)
        current=load_current(kw,v,pf,phases)
        st.metric("Akım (A)",f"{current:.2f}")
        length=st.number_input("Hat uzunluğu (m)",min_value=0.01,value=100.0)
        r=st.number_input("Direnç (ohm/km)",min_value=0.0,value=0.5)
        x=st.number_input("Reaktans (ohm/km)",min_value=0.0,value=0.08)
        st.metric("Gerilim düşümü (V)",f"{voltage_drop(current,length,r,x,pf,phases):.2f}")
    elif page=="Mekanik":
        l=st.number_input("Açıklık (m)",min_value=0.01,value=50.0)
        w=st.number_input("Yayılı yük (N/m)",min_value=0.01,value=10.0)
        h=st.number_input("Yatay çekme (N)",min_value=0.01,value=2500.0)
        st.metric("Yaklaşık sehim (m)",f"{parabolic_sag(l,w,h):.3f}")
        st.warning("Eş seviyeli mesnetler için ön hesap; buz, rüzgar ve sıcaklık dahil değildir.")
    elif page=="Poz kütüphanesi":
        render_catalog()
    elif page=="Yeşil defter":
        st.header("Dönemsel imalat kayıtları")
        planned=st.number_input("Onaylı miktar",min_value=0.0,value=100.0)
        price=st.number_input("Birim fiyat",min_value=0.0,value=10.0)
        period=st.number_input("Hakediş dönemi",min_value=1,value=2)
        entries=st.data_editor(pd.DataFrame([dict(id="1",code="A",period=1,quantity=20.0),dict(id="2",code="A",period=2,quantity=30.0)]),num_rows="dynamic",key="ledger")
        result=build_payment({"A":{"unit_price":price}},{"A":planned},entries.to_dict("records"),int(period))
        st.dataframe(pd.DataFrame(result["items"]))
        st.metric("Dönem tutarı",str(result["gross"]))
    elif page=="Kesin hesap":
        st.header("Kesin hesap mutabakatı")
        items=st.data_editor(pd.DataFrame([dict(code="A",planned=100.0,actual=90.0,unit_price=10.0)]),num_rows="dynamic",key="final_account")
        paid=st.number_input("Ödenen brüt tutar",min_value=0.0,value=800.0)
        result=reconcile(items.to_dict("records"),paid)
        st.dataframe(pd.DataFrame(result["items"]))
        st.metric("Kalan brüt tutar",str(result["balance"]))
    else:
        catalog=st.session_state.get("catalog",{})
        provenance=st.session_state.get("catalog_meta")
        if provenance:
            st.caption(f"Katalog: {provenance['source']} / {provenance['effective']} • kullanıcı beyanı")
            st.download_button("Katalog kaynak kaydı",json.dumps(provenance,ensure_ascii=False),"catalog-provenance.json","application/json")
        default=[dict(code=k,planned=0.0,previous=0.0,cumulative=0.0,unit_price=float(v["unit_price"])) for k,v in list(catalog.items())[:10]] or [dict(code="DEMO-01",planned=100.0,previous=20.0,cumulative=50.0,unit_price=10.0)]
        rows=st.data_editor(pd.DataFrame(default),num_rows="dynamic",key="payment_rows")
        vat=st.number_input("KDV (%)",0.0,100.0,0.0)
        deduction=st.number_input("Kesinti (%)",0.0,100.0,0.0)
        report=summarize(rows.to_dict("records"),vat,deduction)
        st.dataframe(pd.DataFrame(report["items"]))
        a,b,c=st.columns(3)
        a.metric("Brüt",str(report["gross"]))
        b.metric("KDV",str(report["vat"]))
        c.metric("Net",str(report["net"]))
        csv=StringIO()
        export_payment(csv,report)
        st.download_button("CSV indir",csv.getvalue(),"hakedis.csv","text/csv")
        xlsx=BytesIO()
        export_xlsx(xlsx,report)
        st.download_button("Excel indir",xlsx.getvalue(),"hakedis.xlsx")
        pdf=BytesIO()
        export_pdf(pdf,report)
        st.download_button("PDF indir",pdf.getvalue(),"hakedis.pdf","application/pdf")
except (ValueError,KeyError,ArithmeticError) as exc:
    st.error(str(exc))
