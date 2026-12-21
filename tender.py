"""Illustrative unit cost analysis and bid preparation, not statutory tender rules."""
from decimal import Decimal
from cost import number,money
def prepare_bid(items,overhead_percent=0,profit_percent=0,vat_percent=0):
    overhead,profit,vat=map(number,(overhead_percent,profit_percent,vat_percent))
    if max(overhead,profit,vat)>100: raise ValueError("Invalid percentage")
    rows=[]; seen=set()
    for item in items:
        code=item["code"]
        if not code or code in seen: raise ValueError("Invalid or duplicate code")
        seen.add(code)
        qty=number(item["quantity"])
        direct=sum((number(item.get(k,0)) for k in ("material","labor","equipment","transport")),Decimal(0))
        indirect=direct*overhead/100
        unit=money((direct+indirect)*(1+profit/100))
        rows.append(dict(code=code,quantity=qty,direct_unit_cost=direct,bid_unit_price=unit,amount=money(qty*unit)))
    subtotal=sum((r["amount"] for r in rows),Decimal(0))
    tax=money(subtotal*vat/100)
    return dict(items=rows,subtotal=subtotal,vat=tax,total=subtotal+tax)
