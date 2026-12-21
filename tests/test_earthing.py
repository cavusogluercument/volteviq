import unittest
from earthing import rod_resistance
class EarthingTests(unittest.TestCase):
    def test_scaling(self):
        self.assertAlmostEqual(rod_resistance(200,3,.016),2*rod_resistance(100,3,.016))
    def test_invalid(self):
        with self.assertRaises(ValueError): rod_resistance(100,1,.1)
