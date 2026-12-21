"""Educational integrated project snapshot and provisional reconciliation."""
from collections import defaultdict
from decimal import Decimal
from integrated import run_project
from final_account import reconcile
from cost import number
from design import analyze_network

def field_project(nodes,edges,catalog,node_codes,cable_codes,stock,measurements,period,paid_gross=0,allowance_percent=0,vat=0,deduction=0):
    result=run_project(nodes,edges,catalog,node_codes,cable_codes,stock,measurements,period,allowance_percent,vat,deduction)
    actual=defaultdict(Decimal)
    for m in measurements:
        if m["status"]=="approved" and m["period"]<=period:
            actual[m["code"]]+=number(m["quantity"])
    rows=[dict(code=x["code"],planned=x["quantity"],actual=actual[x["code"]],unit_price=x["unit_price"]) for x in result["estimate"]["items"]]
    result["reconciliation"]=reconcile(rows,paid_gross)
    result["geometry"]=analyze_network(nodes,edges)
    result["limitations"]="Provisional reconciliation through selected period; paid gross is user supplied. Not a final certificate."
    return result
