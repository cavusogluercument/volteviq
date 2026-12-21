"""Export a preliminary progress-payment workbook."""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from reports import safe_cell

def export_xlsx(destination, report):
    wb = Workbook()
    ws = wb.active
    ws.title = "Hakedis"
    ws.append(["Poz", "Kesif", "Onceki", "Kumulatif", "Donem"])
    for cell in ws[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="164E63")
    for row in report["items"]:
        ws.append([safe_cell(row["code"])] + [float(row[k]) for k in ("estimate","previous","cumulative","period")])
    for key in ("gross","vat","deduction","net"):
        ws.append([key,None,None,None,float(report[key])])
    for row in ws.iter_rows(min_row=2,min_col=2,max_col=5):
        for cell in row:
            cell.number_format = '#,##0.00'
    for col in "ABCDE":
        ws.column_dimensions[col].width = 22
    ws.freeze_panes = "B2"
    wb.save(destination)
