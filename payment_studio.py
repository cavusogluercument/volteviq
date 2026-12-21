"""Preliminary field payment workspace with estimate import."""
import json
from pathlib import Path
from io import StringIO,BytesIO
import pandas as pd
import streamlit as st
from field_payment import field_payment
from reports import export_payment
from xlsx_report import export_xlsx
from pdf_report import export_pdf

def render_payment():
    st.header("Volteviq Progress Payment")
    st.caption("Ön hakediş; belge referansı ve kontrol eden kişi beyanı doğrulanmaz.")
    example=json.loads((Path(__file__).resolve().parent/"examples/field_payment_workflow.json").read_text(encoding="utf-8"))
    uploaded=st.file_uploader("Keşif JSON",type=["json"],key="payment_estimate")
    try:
        estimate=example["estimate"]
        if uploaded:
            raw=uploaded.getvalue()
            if len(raw)>2_000_000: raise ValueError("Dosya çok büyük")
            estimate=json.loads(raw)
        st.dataframe(pd.DataFrame(estimate["items"]))
        initial=example["measurements"] if not uploaded else []
        columns=["id","code","quantity","unit","period","status","attachment_ref","reviewer"]
        measurements=st.data_editor(pd.DataFrame(initial,columns=columns),num_rows="dynamic",key="payment_measurements",column_config={"period":st.column_config.NumberColumn("Dönem",min_value=1,step=1),"quantity":st.column_config.NumberColumn("Miktar",min_value=0.),"status":st.column_config.SelectboxColumn("Durum",options=["draft","approved","rejected"])})
        period=st.number_input("Hakediş dönemi",min_value=1,value=2,step=1)
        vat=st.number_input("KDV (%)",min_value=0.,max_value=100.,value=0.)
        deduction=st.number_input("Kesinti (%)",min_value=0.,max_value=100.,value=0.)
        rows=measurements.fillna("").to_dict("records")
        for row in rows:
            n=float(row["period"])
            if not n.is_integer(): raise ValueError("Dönem tam sayı olmalıdır")
            row["period"]=int(n)
        report=field_payment(estimate,rows,period,vat,deduction)
        st.dataframe(pd.DataFrame(report["items"]))
        cols=st.columns(2)
        cols[0].metric("Dönem brüt",str(report["gross"]))
        cols[1].metric("Net ödeme",str(report["net"]))
        st.write("KDV:",str(report["vat"]),"Kesinti:",str(report["deduction"]))
        csv=StringIO(); export_payment(csv,report)
        xlsx=BytesIO(); export_xlsx(xlsx,report)
        pdf=BytesIO(); export_pdf(pdf,report)
        st.download_button("Hakediş CSV",csv.getvalue(),"payment.csv","text/csv")
        st.download_button("Hakediş Excel",xlsx.getvalue(),"payment.xlsx","application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
        st.download_button("Hakediş PDF",pdf.getvalue(),"payment.pdf","application/pdf")
        st.download_button("Hakediş JSON",json.dumps(dict(period=period,estimate=estimate,measurements=rows,report=report),default=str,ensure_ascii=False,allow_nan=False),"payment.json","application/json")
    except (ValueError,KeyError,TypeError,ArithmeticError,AttributeError) as exc: st.error(str(exc))
