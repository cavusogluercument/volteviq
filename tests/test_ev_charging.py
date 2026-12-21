import unittest
from ev_charging import charging_site
class EVTests(unittest.TestCase):
    def test_site(self):
        r=charging_site([dict(kind="AC",count=4,output_kw=11,efficiency=1,simultaneity=.5,equivalent_full_load_hours=3)],base_kw=10)
        self.assertAlmostEqual(r["site_demand_kw"],32)
        self.assertAlmostEqual(r["design_kw"],38.4)
        self.assertAlmostEqual(r["daily_charging_kwh"],132)
    def test_invalid(self):
        with self.assertRaises(ValueError): charging_site([dict(kind="DC",count=2,output_kw=60,efficiency=1.1,simultaneity=1,equivalent_full_load_hours=3)])
