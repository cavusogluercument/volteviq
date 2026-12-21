"""Preliminary balanced three-phase rule checks, not approval."""
import math
def review(kw,voltage,pf,ampacity,breaker_a,fault_ka,breaking_ka,drop_percent,drop_limit):
    values=(kw,voltage,pf,ampacity,breaker_a,fault_ka,breaking_ka,drop_percent,drop_limit)
    if not all(type(x) in (int,float) and math.isfinite(x) and x>=0 for x in values): raise ValueError("Invalid numeric input")
    if voltage<=0 or not 0<pf<=1 or min(ampacity,breaker_a,breaking_ka,drop_limit)<=0: raise ValueError("Invalid rating")
    current=kw*1000/(math.sqrt(3)*voltage*pf)
    if not math.isfinite(current): raise ValueError("Current overflow")
    return {"current_a":current,"checks":{"LOAD":current<=breaker_a,"CABLE":breaker_a<=ampacity,"FAULT":fault_ka<=breaking_ka,"DROP":drop_percent<=drop_limit},"requires_engineer":True}
def render_review():
    import streamlit as st
    st.header("Engineering Review / Mühendislik kontrolü")
    labels=("Güç kW","Gerilim V","cosφ","Kablo A","Kesici A","Arıza kA","Kesme kA","Gerilim düşümü %","Sınır %")
    defaults=(30.,400.,.9,55.,63.,8.,6.,4.,3.)
    cols=st.columns(3)
    values=[cols[i%3].number_input(label,min_value=0.,value=value,key="review_"+str(i)) for i,(label,value) in enumerate(zip(labels,defaults))]
    result=review(*values)
    st.metric("Akım / Current (A)",round(result["current_a"],2))
    explanations={"LOAD":"Yük akımı ≤ kesici anma akımı","CABLE":"Kesici anma akımı ≤ düzeltilmiş kablo kapasitesi","FAULT":"Beklenen arıza ≤ kesme kapasitesi","DROP":"Gerilim düşümü ≤ proje sınırı"}
    for code,ok in result["checks"].items():
        (st.success if ok else st.warning)(explanations[code])
    st.caption("Kural tabanlı ön kontrol; LLM, açma eğrileri, seçicilik ve mevzuat doğrulaması yoktur.")
