import unittest
from decimal import Decimal
from tender import prepare_bid
class TenderTests(unittest.TestCase):
    def test_bid(self):
        r=prepare_bid([dict(code="C",quantity=100,material=80,labor=15,transport=5)],10,20,20)
        self.assertEqual(r["subtotal"],Decimal("13200.00"))
        self.assertEqual(r["total"],Decimal("15840.00"))
    def test_invalid(self):
        with self.assertRaises(ValueError): prepare_bid([dict(code="C",quantity=-1)])
