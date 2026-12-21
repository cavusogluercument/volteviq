import unittest
from decimal import Decimal
from integrated import run_project
class IntegratedTests(unittest.TestCase):
    def test_workflow(self):
        nodes=[dict(id="A",x=0,y=0,kind="pole"),dict(id="B",x=100,y=0,kind="pole")]
        edges=[dict(id="L",start="A",end="B",cable="C")]
        catalog={"C":dict(description="Cable",unit="m",unit_price=100),"P":dict(description="Pole",unit="adet",unit_price=5000)}
        stock={"C":dict(unit="m",on_hand=40),"P":dict(unit="adet",on_hand=1)}
        measurements=[dict(id="M1",code="C",unit="m",quantity=30,period=1,status="approved",attachment_ref="A1",reviewer="demo")]
        r=run_project(nodes,edges,catalog,{"pole":"P"},{"C":"C"},stock,measurements,1)
        self.assertEqual(r["estimate"]["total"],Decimal("20000.00"))
        self.assertEqual(r["procurement"]["total_purchase_estimate"],Decimal("11000.00"))
        self.assertEqual(r["payment"]["gross"],Decimal("3000.00"))
