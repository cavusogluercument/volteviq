import unittest
from io import StringIO
from reports import export_payment
from cost import summarize
class ReportTests(unittest.TestCase):
    def test_csv(self):
        out=StringIO()
        export_payment(out,summarize([dict(code="=1+1",planned=2,previous=0,cumulative=1,unit_price=10)]))
        self.assertIn("'=1+1",out.getvalue())
        self.assertIn("net,10.00",out.getvalue())
