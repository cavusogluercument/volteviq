"""Preliminary final account reconciliation, excluding statutory adjustments."""
from decimal import Decimal
from cost import number, money

def reconcile(items, paid_gross):
    paid = number(paid_gross)
    rows = []
    for item in items:
        planned, actual, price = map(number, (item["planned"], item["actual"], item["unit_price"]))
        if actual > planned:
            raise ValueError("Approved quantity revision required")
        contract, completed = money(planned * price), money(actual * price)
        rows.append(dict(code=item["code"], contract=contract, completed=completed, unused=contract-completed))
    total = sum((r["completed"] for r in rows), Decimal(0))
    return dict(items=rows, completed=total, paid=paid, balance=total-paid)
