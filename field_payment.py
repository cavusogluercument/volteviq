"""Connect approved estimate quantities to reviewed field measurements."""
from ledger import build_payment
from cost import number
def field_payment(estimate, measurements, period, vat=0, deduction=0):
    catalog={}; planned={}
    for row in estimate["items"]:
        code=row["code"]
        if code in planned: raise ValueError("Duplicate estimate code")
        planned[code]=number(row["quantity"])
        catalog[code]={"unit_price":number(row["unit_price"]),"unit":row["unit"]}
    entries=[]; seen=set()
    for m in measurements:
        key=m["id"]; code=m["code"]
        if not key or key in seen or code not in planned: raise ValueError("Invalid measurement")
        seen.add(key)
        if m["unit"]!=catalog[code]["unit"]: raise ValueError("Measurement unit mismatch")
        if m["status"] not in ("draft","approved","rejected"): raise ValueError("Invalid status")
        if type(m["period"]) is not int or m["period"]<1: raise ValueError("Invalid period")
        qty=number(m["quantity"])
        if m["status"]=="approved":
            if not str(m.get("attachment_ref","")).strip() or not str(m.get("reviewer","")).strip(): raise ValueError("Approval evidence required")
            entries.append(dict(id=key,code=code,period=m["period"],quantity=qty))
    return build_payment(catalog,planned,entries,period,vat,deduction)
