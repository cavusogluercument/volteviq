"""Map drawing quantities to user-supplied price catalog; no official prices."""
from collections import defaultdict
from decimal import Decimal
from design import analyze_network
from cost import number,money
def estimate_drawing(nodes,edges,catalog,node_codes,cable_codes,allowance_percent=0):
    allowance=number(allowance_percent)
    if allowance>100: raise ValueError("Invalid allowance")
    report=analyze_network(nodes,edges)
    quantities=defaultdict(Decimal)
    def add(code,qty,unit):
        item=catalog[code]
        if item["unit"].strip().lower()!=unit: raise ValueError("Unit mismatch: "+code)
        quantities[code]+=qty
    for cable,length in report["quantities"].items():
        add(cable_codes[cable],number(length)*(1+allowance/100),"m")
    for node in nodes:
        kind=node["kind"]
        if kind not in node_codes: raise ValueError("Unmapped node type: "+kind)
        code=node_codes[kind]
        if code is not None: add(code,Decimal(1),"adet")
    rows=[]
    for code,qty in sorted(quantities.items()):
        item=catalog[code]; price=number(item["unit_price"])
        rows.append(dict(code=code,description=item["description"],unit=item["unit"],quantity=qty,unit_price=price,estimate=money(qty*price)))
    return dict(items=rows,total= sum((r["estimate"] for r in rows),Decimal(0)))
