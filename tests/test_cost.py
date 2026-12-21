import unittest
from decimal import Decimal
from cost import summarize

class CostTests(unittest.TestCase):
    def item(self, **changes):
        return dict(code="DEMO-01", planned=100, previous=20, cumulative=50, unit_price=10, **{}) | changes

    def test_period(self):
        result = summarize([self.item()], 20, 5)
        self.assertEqual(result["gross"], Decimal("300.00"))
        self.assertEqual(result["net"], Decimal("345.00"))

    def test_multiple(self):
        result = summarize([self.item(), self.item(code="DEMO-02", unit_price=5)])
        self.assertEqual(result["gross"], Decimal("450.00"))

    def test_overrun(self):
        with self.assertRaises(ValueError):
            summarize([self.item(cumulative=101)])

    def test_reversal(self):
        with self.assertRaises(ValueError):
            summarize([self.item(previous=60)])

    def test_invalid_tax(self):
        with self.assertRaises(ValueError):
            summarize([], 101)

    def test_empty(self):
        self.assertEqual(summarize([])["net"], 0)

    def test_rounding(self):
        self.assertEqual(summarize([self.item(planned=1, previous=0, cumulative=1, unit_price="0.005")])["gross"], Decimal("0.01"))
