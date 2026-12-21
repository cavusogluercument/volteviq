import unittest
from street_lighting import street_layout
class StreetLightingTests(unittest.TestCase):
    def test_route(self):
        r=street_layout(300,30,100)
        self.assertEqual(r["pole_count"],11)
        self.assertAlmostEqual(r["annual_kwh"],4818)
        self.assertEqual(r["positions_m"][-1],300)
    def test_spacing(self):
        self.assertLessEqual(street_layout(100,30,100)["spacing_m"],30)
    def test_invalid(self):
        with self.assertRaises(ValueError): street_layout(100,0,100)
