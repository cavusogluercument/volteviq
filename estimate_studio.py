"""User supplied price catalogue and quantity estimate workspace."""
import json
from io import StringIO, BytesIO
from decimal import Decimal
import pandas as pd
import streamlit as st
from catalog import import_catalog
from cost import number,money
from reports import safe_cell
from tender import prepare_bid

def estimate_rows(items,catalog,vat=0):
    tax=number(vat)
    if tax>100: raise ValueError("Invalid VAT")
    rows=[]; seen=set()
    for item in items:
        code=item["code"]
        if code in seen: raise ValueError("Duplicate code")
        seen.add(code)
        entry=catalog[code]
        if item["unit"]!=entry["unit"]: raise ValueError("Unit mismatch: "+code)
        qty=number(item["quantity"]); price=number(entry["unit_price"])
        rows.append(dict(code=code,description=entry["description"],unit=entry["unit"],quantity=qty,unit_price=price,amount=money(qty*price)))
    subtotal=sum((x["amount"] for x in rows),Decimal(0))
    vat_amount=money(subtotal*tax/100)
    return dict(items=rows,subtotal=subtotal,vat=vat_amount,total=subtotal+vat_amount)

def render_estimate():
    st.header("Volteviq Cost & Estimation")
    st.caption("Kullanıcı fiyatları; resmi tarife veya ihale onayı değildir.")
    try:
        active=st.session_state.get("catalog")
        active_meta=st.session_state.get("catalog_meta")
        use_active=st.checkbox("Aktif yerel kataloğu kullan",value=bool(active and active_meta),disabled=not (active and active_meta))
        source=st.text_input("Fiyat kaynağı / yıl",value="DEMO",disabled=use_active)
        file=st.file_uploader("Poz CSV (code,description,unit,unit_price)",type=["csv"],disabled=use_active)
        raw=file.getvalue() if file else b"code,description,unit,unit_price\nDEMO-C,Cable,m,100\nDEMO-P,Pole,adet,5000\n"
        if len(raw)>2_000_000: raise ValueError("CSV too large")
        catalog=active if use_active else import_catalog(StringIO(raw.decode("utf-8-sig")))
        provenance=active_meta if use_active else {"source":source,"verification":"unverified"}
        if use_active:
            st.caption(f"Aktif kaynak: {provenance['source']} / {provenance['effective']}")
        takeoff=st.file_uploader("Metraj JSON",type=["json"])
        if takeoff:
            raw=takeoff.getvalue()
            if len(raw)>2_000_000: raise ValueError("JSON too large")
            items=[{k:x[k] for k in ("code","unit","quantity")} for x in json.loads(raw)["items"]]
        else: items=[dict(code=k,unit=v["unit"],quantity=1.) for k,v in list(catalog.items())[:10]]
        edited=st.data_editor(pd.DataFrame(items),num_rows="dynamic",key="estimate_items")
        vat=st.number_input("KDV (%)",min_value=0.,max_value=100.,value=0.)
        result=estimate_rows(edited.to_dict("records"),catalog,vat)
        table=pd.DataFrame(result["items"])
        st.dataframe(table)
        st.metric("KDV hariç keşif",str(result["subtotal"]))
        st.metric("KDV dahil toplam",str(result["total"]))
        clean=table.map(safe_cell)
        st.download_button("Keşif CSV",clean.to_csv(index=False),"estimate.csv","text/csv")
        out=BytesIO()
        with pd.ExcelWriter(out,engine="openpyxl") as writer:
            clean.to_excel(writer,index=False,sheet_name="Kesif")
            pd.DataFrame([{"source":safe_cell(provenance["source"]),"catalog_snapshot":safe_cell(provenance.get("snapshot_id","")),"effective":safe_cell(provenance.get("effective","")),"subtotal":str(result["subtotal"]),"vat":str(result["vat"]),"total":str(result["total"])}]).to_excel(writer,index=False,sheet_name="Ozet")
        st.download_button("Keşif Excel",out.getvalue(),"estimate.xlsx","application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
        st.download_button("Keşif JSON",json.dumps(dict(source=provenance["source"],catalog_provenance=provenance,**result),default=str,ensure_ascii=False),"estimate.json","application/json")
    except (ValueError,KeyError,TypeError,ArithmeticError,AttributeError) as exc: st.error(str(exc))
    st.subheader("Birim fiyat analizi")
    fields={k:st.number_input(k,min_value=0.,value=0.,key="analysis_"+k) for k in ("material","labor","equipment","transport")}
    overhead=st.number_input("Genel gider (%)",min_value=0.,max_value=100.,value=0.)
    profit=st.number_input("Kar (%)",min_value=0.,max_value=100.,value=0.)
    st.json(json.loads(json.dumps(prepare_bid([dict(code="ANALYSIS",quantity=1,**fields)],overhead,profit),default=str)))
