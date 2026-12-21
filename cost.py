from decimal import Decimal, ROUND_HALF_UP

def number(value):
    d = Decimal(str(value))
    if not d.is_finite() or d < 0:
        raise ValueError("Expected finite nonnegative value")
    return d

def money(value):
    return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

def summarize(items, vat_percent=0, deduction_percent=0):
    vat, deduction = map(number, (vat_percent, deduction_percent))
    if vat > 100 or deduction > 100:
        raise ValueError("Invalid percentage")
    rows = []
    for item in items:
        planned, previous, cumulative, price = map(number, (item["planned"], item["previous"], item["cumulative"], item["unit_price"]))
        if previous > cumulative or cumulative > planned:
            raise ValueError("Quantity exceeds approved limits")
        rows.append({"code": item["code"], "estimate": money(planned * price), "previous": money(previous * price), "cumulative": money(cumulative * price), "period": money(cumulative * price)-money(previous * price)})
    gross = sum((r["period"] for r in rows), Decimal(0))
    tax = money(gross * vat / 100)
    withheld = money(gross * deduction / 100)
    return {"items": rows, "gross": gross, "vat": tax, "deduction": withheld, "net": gross + tax - withheld}
