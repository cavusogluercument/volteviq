import unittest
from decimal import Decimal
from takeoff import estimate_drawing
class TakeoffTests(unittest.TestCase):
    def test_estimate(self):
        nodes=[dict(id="A",x=0,y=0,kind="pole"),dict(id="B",x=3,y=4,kind="pole")]
        edges=[dict(id="L",start="A",end="B",cable="C")]
        cat={"C1":dict(unit="m",description="Cable",unit_price=100),"P1":dict(unit="adet",description="Pole",unit_price=5000)}
        result=estimate_drawing(nodes,edges,cat,{"pole":"P1"},{"C":"C1"},10)
        self.assertEqual(result["total"],Decimal("10550.00"))
        with self.assertRaises(ValueError): estimate_drawing(nodes,edges,cat,{"pole":"C1"},{"C":"C1"})
