import unittest
from ledger import build_payment
class LedgerTests(unittest.TestCase):
    def test_period(self):
        result=build_payment({"A":{"unit_price":10}},{"A":100},[{"id":"1","code":"A","period":1,"quantity":20},{"id":"2","code":"A","period":2,"quantity":30}],2)
        self.assertEqual(result["gross"],300)
    def test_duplicate(self):
        row={"id":"1","code":"A","period":1,"quantity":20}
        with self.assertRaises(ValueError):
            build_payment({"A":{"unit_price":10}},{"A":100},[row,row],1)
