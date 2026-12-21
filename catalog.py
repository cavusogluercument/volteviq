import csv
from decimal import Decimal
from cost import number

def import_catalog(stream):
    """Import user-supplied prices; no official tariff is bundled."""
    reader = csv.DictReader(stream)
    required = {"code", "description", "unit", "unit_price"}
    if not required.issubset(reader.fieldnames or []):
        raise ValueError("Missing required CSV columns")
    catalog = {}
    for row in reader:
        code = (row["code"] or "").strip()
        description = (row["description"] or "").strip()
        unit = (row["unit"] or "").strip()
        if not code or not description or not unit or code in catalog:
            raise ValueError("Missing fields or duplicate code")
        catalog[code] = {"description": description, "unit": unit, "unit_price": number(row["unit_price"])}
    return catalog
