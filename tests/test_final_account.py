import unittest
from final_account import reconcile
class FinalAccountTests(unittest.TestCase):
    def test_balance(self):
        result=reconcile([dict(code="A",planned=100,actual=90,unit_price=10)],800)
        self.assertEqual(result["balance"],100)
    def test_overpayment(self):
        self.assertEqual(reconcile([],100)["balance"],-100)
    def test_overrun(self):
        with self.assertRaises(ValueError):
            reconcile([dict(code="A",planned=1,actual=2,unit_price=10)],0)
