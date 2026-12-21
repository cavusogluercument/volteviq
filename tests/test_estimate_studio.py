import unittest
from decimal import Decimal
from estimate_studio import estimate_rows
class TestEstimate(unittest.TestCase):
    def test_total(self):
        cat={"C":{"unit":"m","description":"Cable","unit_price":"100"}}
        result=estimate_rows([{"code":"C","unit":"m","quantity":"105"}],cat,20)
        self.assertEqual(result["total"],Decimal("12600.00"))
    def test_unit_mismatch(self):
        with self.assertRaises(ValueError):
            estimate_rows([{"code":"C","unit":"adet","quantity":1}],{"C":{"unit":"m"}})
