import unittest
from compensation import compensate
class CompensationTests(unittest.TestCase):
    def test_correction(self):
        r=compensate(100,.8,.95)
        self.assertAlmostEqual(r["initial_kvar"],75)
        self.assertAlmostEqual(r["capacitor_kvar"],42.13158948,places=5)
        self.assertLess(r["target_a"],r["initial_a"])
    def test_equal(self):
        self.assertEqual(compensate(100,.9,.9)["capacitor_kvar"],0)
    def test_invalid(self):
        with self.assertRaises(ValueError): compensate(100,.95,.8)
