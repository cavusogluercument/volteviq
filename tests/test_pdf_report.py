import unittest
from io import BytesIO
from cost import summarize
from pdf_report import export_pdf
class PDFTests(unittest.TestCase):
    def test_export(self):
        out=BytesIO()
        export_pdf(out,summarize([dict(code="A<&",planned=2,previous=0,cumulative=1,unit_price=10)]))
        self.assertTrue(out.getvalue().startswith(b"%PDF-"))
