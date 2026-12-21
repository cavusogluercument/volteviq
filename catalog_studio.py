"""Versioned local catalogue workspace."""
import streamlit as st
import pandas as pd
from datetime import date
from official_catalog import CatalogStore, SOURCES, FIELDS, headers, sheet_names, parse_catalog, make_metadata
from projects import project_db_path

def render_catalog():
    st.header("Poz kütüphanesi / Birim fiyat kataloğu")
    st.caption("TEDAŞ/YFK verileri dağıtılmaz. Yetkili dosyanızı yerelde yükleyin; kaynak ve dönem kayıt altında tutulur.")
    for label,url in SOURCES.items():
        if url:
            st.markdown(f"[{label} — resmî kaynak]({url})")
    store = CatalogStore(project_db_path().with_name("catalogs.db"))
    uploaded = st.file_uploader("CSV veya XLSX fiyat listesi", type=["csv","xlsx"])
    if uploaded:
        try:
            data=uploaded.getvalue()
            source=st.selectbox("Katalog kaynağı",list(SOURCES),index=2)
            effective=st.date_input("Geçerlilik başlangıcı",date.today())
            ref=st.text_input("Belge / sözleşme referansı",max_chars=300)
            permitted=st.checkbox("Bu veriyi kullanma yetkim var (resmî kaynaklar için gerekli).")
            delimiter=st.selectbox("CSV ayırıcı",[",",";","\t"]) if uploaded.name.lower().endswith(".csv") else ","
            style=st.selectbox("Ondalık biçimi",["dot","tr"],format_func=lambda s: "1,234.56" if s=="dot" else "1.234,56")
            sheet=st.selectbox("Sayfa",sheet_names(data,uploaded.name))
            row=st.number_input("Başlık satırı",1,100,1)
            labels=headers(data,uploaded.name,sheet,int(row),delimiter)
            defaults=[x.split(": ",1)[1].casefold() for x in labels]
            cols=st.columns(4)
            mapping={k:cols[i].selectbox(k,range(len(labels)),index=defaults.index(k) if k in defaults else min(i,len(labels)-1),format_func=lambda j:labels[j],key="map_"+k) for i,k in enumerate(FIELDS)}
            if st.button("Doğrula ve kataloğu kaydet"):
                cat=parse_catalog(data,uploaded.name,sheet=sheet,header_row=int(row),delimiter=delimiter,columns=mapping,decimal_style=style)
                meta=make_metadata(data,uploaded.name,source,effective,ref,permitted)
                key=store.save(meta,cat)
                st.session_state["catalog"]=cat
                st.session_state["catalog_meta"]={**meta,"snapshot_id":key}
                st.success(f"{len(cat)} poz yerel kataloğa kaydedildi.")
        except (ValueError, KeyError, TypeError, OSError) as e:
            st.error(str(e))
    snapshots=store.list()
    if snapshots:
        ids=[x[0] for x in snapshots]; meta_by_id=dict(snapshots)
        key=st.selectbox("Kayıtlı sürümler",ids,format_func=lambda i:f"{meta_by_id[i]['source']} | {meta_by_id[i]['effective']} | {i[:10]}")
        if st.button("Keşif ve hakedişte kullan"):
            meta,cat=store.load(key)
            st.session_state["catalog"]=cat
            st.session_state["catalog_meta"]={**meta,"snapshot_id":key}
        meta,cat=store.load(key)
        st.caption(f"Dosya SHA-256: {meta['sha256']} • Kaynak, kullanıcı beyanıdır.")
        query=st.text_input("Poz kodunda veya açıklamada ara").casefold()
        matches=[dict(code=k,**v) for k,v in cat.items() if query in (k+" "+v["description"]).casefold()]
        st.dataframe(pd.DataFrame(matches[:500]))
        st.caption(f"{len(matches)} eşleşme, en çok 500 satır görüntüleniyor.")
    if "catalog_meta" in st.session_state:
        meta=st.session_state["catalog_meta"]
        st.info(f"Aktif katalog: {meta['source']} / {meta['effective']} • {meta['snapshot_id'][:10]}")
