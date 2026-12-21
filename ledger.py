"""Preliminary measured-work ledger and payment summary."""
from collections import defaultdict
from decimal import Decimal
from cost import number, summarize

def build_payment(catalog, planned, entries, period, vat=0, deduction=0):
    if not isinstance(period, int) or period < 1:
        raise ValueError("Invalid period")
    previous, current = defaultdict(Decimal), defaultdict(Decimal)
    seen = set()
    for entry in entries:
        code, key, p = entry["code"], entry["id"], entry["period"]
        if not key or key in seen or code not in planned or not isinstance(p,int) or p<1:
            raise ValueError("Invalid ledger entry")
        seen.add(key)
        q = number(entry["quantity"])
        if p < period: previous[code] += q
        elif p == period: current[code] += q
    items = [dict(code=code, planned=qty, previous=previous[code], cumulative=previous[code]+current[code], unit_price=catalog[code]["unit_price"]) for code,qty in planned.items()]
    return summarize(items, vat, deduction)
