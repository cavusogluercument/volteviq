import unittest
from solar import pv_design
class SolarTests(unittest.TestCase):
    def test_roof(self):
        r=pv_design(10,2,550,49.5,41.5,-.0028,-.0035,-10,70,10,600,200,550,1500,.8)
        self.assertEqual(r["modules"],20)
        self.assertAlmostEqual(r["annual_kwh"],13200)
        self.assertTrue(r["voltage_screen_pass"])
    def test_voltage_fail(self):
        r=pv_design(15,2,550,49.5,41.5,-.0028,-.0035,-10,70,10,600,200,550,1500,.8)
        self.assertFalse(r["voltage_screen_pass"])
