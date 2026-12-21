import unittest
from trench import trench_quantities
class TrenchTests(unittest.TestCase):
    def test_quantities(self):
        r=trench_quantities(100,.6,1,.2,2)
        self.assertAlmostEqual(r["excavation_m3"],60)
        self.assertAlmostEqual(r["bedding_m3"],12)
        self.assertEqual(r["cable_m"],200)
    def test_invalid(self):
        with self.assertRaises(ValueError):
            trench_quantities(100,.6,1,1)
