"""Portable CSV exports for preliminary payment reports."""
import csv

def safe_cell(value):
    if isinstance(value, str) and value.lstrip().startswith(("=", "+", "-", "@")):
        return "'" + value
    return value

def export_payment(stream, report):
    writer = csv.writer(stream)
    writer.writerow(["Poz", "Kesif", "Onceki", "Kumulatif", "Donem"])
    for row in report["items"]:
        writer.writerow([safe_cell(row[k]) for k in ("code","estimate","previous","cumulative","period")])
    for key in ("gross","vat","deduction","net"):
        writer.writerow([key, report[key]])
