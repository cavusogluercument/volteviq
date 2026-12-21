from pathlib import Path
import streamlit as st
ROOT=Path(__file__).resolve().parent
GUIDES={
"AG şebeke":["Saha koordinatlarını ve kaynak noktasını belirle","Şebeke çizimi","Elektrik hesapları","Mekanik","Bütünleşik proje","Hakediş"],
"OG şebeke":["Gerilim seviyesini ve güzergahı doğrula","Şebeke çizimi","Elektrik hesapları","Mekanik","Proje kontrolü"],
"Abone bağlantısı":["Abone gücünü ve bağlantı şartlarını belirle","Şebeke çizimi","Elektrik hesapları","Proje kontrolü"],
"Bina":["Mimari planı ve yük listesini hazırla","Elektrik hesapları","3D metraj","Bütünleşik proje"],
"Hakediş":["Sözleşme ve onaylı miktarları doğrula","Poz kütüphanesi","Yeşil defter","Hakediş","Kesin hesap"]}
def render_guide(mode):
    st.header("Proje hazırlama rehberi")
    kind=st.selectbox("Proje türü",list(GUIDES))
    steps=GUIDES[kind]
    checked=[st.checkbox(step,key=f"guide_{kind}_{i}") for i,step in enumerate(steps)]
    st.progress(sum(checked)/len(steps))
    st.caption("Bu liste kullanıcı tarafından işaretlenir; otomatik mühendislik onayı değildir.")
    if mode=="Başlangıç":
        st.info("Önce verileri toplayın, ardından çizim ve hesapları hazırlayın. Her adım için ilgili modülü sol menüden açın.")
    elif mode=="Mühendis":
        st.info("Varsayımları, birimleri ve hesap sonuçlarını proje dokümanına kaydedin.")
    else:
        st.info("Bağımsız hesap doğrulaması, standart kontrolü ve revizyon kaydı gereklidir.")
def render_academy(mode):
    st.header("Voltrivex Academy")
    lessons=sorted((ROOT/"docs"/"academy").glob("[0-9]*-tr.md"))
    if not lessons:
        st.warning("Eğitim dosyası bulunamadı"); return
    lesson=st.selectbox("Ders",lessons,format_func=lambda p:p.stem)
    content=lesson.read_text(encoding="utf-8")
    if mode=="Başlangıç": st.info("Örneği okuyun, birimleri not edin ve ilgili modülde yeniden hesaplayın.")
    st.markdown(content)
    st.download_button("Dersi indir",content,lesson.name,"text/markdown")
