import unittest
from automation import io_schedule
class AutomationTests(unittest.TestCase):
    def test_capacity(self):
        r=io_schedule([dict(tag=f"S{i}",kind="DI") for i in range(14)],dict(DI=16,DO=16,AI=8,AO=4))
        self.assertEqual(r["rows"][0]["required"],17)
        self.assertEqual(r["rows"][0]["modules"],2)
    def test_duplicate(self):
        with self.assertRaises(ValueError): io_schedule([dict(tag="S",kind="DI")]*2,dict(DI=16,DO=16,AI=8,AO=4))
    def test_empty(self):
        self.assertEqual(io_schedule([],dict(DI=16,DO=16,AI=8,AO=4))["total_modules"],0)
