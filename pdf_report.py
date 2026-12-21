"""PDF payment summary; not an official statutory form."""
from xml.sax.saxutils import escape
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

def export_pdf(destination, report, font_path=None):
    font = "Helvetica"
    if font_path:
        font = "VoltrivexReport"
        pdfmetrics.registerFont(TTFont(font, font_path))
    styles = getSampleStyleSheet()
    for style in styles.byName.values():
        style.fontName = font
    rows = [["Code", "Estimate", "Previous", "Cumulative", "Period"]]
    for item in report["items"]:
        rows.append([Paragraph(escape(str(item["code"])), styles["BodyText"])] + [format(item[k], ",.2f") for k in ("estimate","previous","cumulative","period")])
    table = Table(rows, repeatRows=1, colWidths=[105,90,90,90,90])
    table.setStyle(TableStyle([("FONTNAME",(0,0),(-1,-1),font),("BACKGROUND",(0,0),(-1,0),colors.HexColor("#164e63")),("TEXTCOLOR",(0,0),(-1,0),colors.white),("ALIGN",(1,1),(-1,-1),"RIGHT"),("GRID",(0,0),(-1,-1),0.25,colors.grey)]))
    story = [Paragraph("Voltrivex - Progress Payment", styles["Title"]),Paragraph("Preliminary report - not an official payment certificate.",styles["Normal"]),Spacer(1,12),table,Spacer(1,12)]
    for key in ("gross","vat","deduction","net"):
        story.append(Paragraph(f"{key.upper()}: {report[key]:,.2f}",styles["Normal"]))
    SimpleDocTemplate(destination,pagesize=A4,leftMargin=36,rightMargin=36).build(story)
