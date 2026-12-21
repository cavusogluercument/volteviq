import unittest
from decimal import Decimal
from inventory import material_plan
class InventoryTests(unittest.TestCase):
    def test_purchase(self):
        e={"items":[dict(code="C",unit="m",quantity=500,unit_price=100)]}
        s={"C":dict(unit="m",on_hand=200,reserved=50,incoming=100,safety_stock=20)}
        r=material_plan(e,s)
        self.assertEqual(r["items"][0]["purchase_quantity"],Decimal(270))
        self.assertEqual(r["total_purchase_estimate"],Decimal("27000.00"))
    def test_invalid(self):
        e={"items":[dict(code="C",unit="m",quantity=1,unit_price=100)]}
        with self.assertRaises(ValueError): material_plan(e,{"C":dict(unit="adet",on_hand=1)})
