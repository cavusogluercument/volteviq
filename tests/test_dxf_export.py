import unittest
from io import StringIO
from dxf_export import export_dxf
class DXFTests(unittest.TestCase):
    def test_export(self):
        s=StringIO()
        r=export_dxf(s,[dict(id="A",x=0,y=0),dict(id="B",x=3,y=4)],[dict(id="L",start="A",end="B",cable="C",layer="AG")])
        self.assertEqual(r["quantities"]["C"],5)
        self.assertIn("\nLINE\n8\nLV\n",s.getvalue())
        self.assertTrue(s.getvalue().endswith("0\nEOF\n"))
