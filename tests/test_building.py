import unittest
from building import circuit_schedule
class BuildingTests(unittest.TestCase):
    def test_schedule(self):
        c=dict(id="L1",points=8,watts_per_point=12,route_m=30,cable="DEMO-L")
        r=circuit_schedule([c])
        self.assertAlmostEqual(r["installed_kw"],.096)
        self.assertEqual(r["cable_m"]["DEMO-L"],30)
    def test_duplicate(self):
        c=dict(id="L1",points=8,watts_per_point=12,route_m=30,cable="DEMO-L")
        with self.assertRaises(ValueError): circuit_schedule([c,c])
