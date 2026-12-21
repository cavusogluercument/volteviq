import unittest
from lighting import lumen_method
class LightingTests(unittest.TestCase):
    def test_office(self):
        r=lumen_method(60,500,4000,.6,.8,36)
        self.assertEqual(r["count"],16)
        self.assertAlmostEqual(r["maintained_lux"],512)
        self.assertAlmostEqual(r["annual_kwh"],1681.92)
    def test_invalid(self):
        with self.assertRaises(ValueError): lumen_method(60,500,4000,1.2,.8,36)
