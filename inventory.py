"""Material requirements planning from an estimate and inventory snapshot."""
from decimal import Decimal
from cost import number,money
def material_plan(estimate, stock):
    rows=[]; seen=set()
    for item in estimate["items"]:
        code=item["code"]
        if not code or code in seen: raise ValueError("Invalid or duplicate code")
        seen.add(code)
        s=stock.get(code,{})
        if s and s["unit"]!=item["unit"]: raise ValueError("Unit mismatch")
        required=number(item["quantity"])
        on_hand=number(s.get("on_hand",0))
        reserved=number(s.get("reserved",0))
        incoming=number(s.get("incoming",0))
        safety=number(s.get("safety_stock",0))
        if reserved>on_hand: raise ValueError("Reservations exceed stock")
        available=on_hand-reserved
        purchase=max(Decimal(0),required+safety-available-incoming)
        rows.append(dict(code=code,unit=item["unit"],required=required,available=available,incoming=incoming,safety_stock=safety,purchase_quantity=purchase,purchase_estimate=money(purchase*number(item["unit_price"]))))
    return dict(items=rows,total_purchase_estimate=sum((r["purchase_estimate"] for r in rows),Decimal(0)))
