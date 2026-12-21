import unittest
from io import BytesIO
from openpyxl import load_workbook
from cost import summarize
from xlsx_report import export_xlsx
class WorkbookTests(unittest.TestCase):
    def test_export(self):
        out=BytesIO()
        export_xlsx(out,summarize([dict(code="=1+1",planned=2,previous=0,cumulative=1,unit_price=10)]))
        out.seek(0)
        ws=load_workbook(out).active
        self.assertEqual(ws["A2"].data_type,"s")
        self.assertEqual(ws["E2"].value,10)
        self.assertEqual(ws["E6"].value,10)
