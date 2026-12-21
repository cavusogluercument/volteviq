import unittest
from core import parabolic_sag
class MechanicalTests(unittest.TestCase):
    def test_reference(self): self.assertAlmostEqual(parabolic_sag(50,10,2500),1.25)
    def test_zero(self):
        with self.assertRaises(ValueError): parabolic_sag(50,10,0)
    def test_limit(self):
        with self.assertRaises(ValueError): parabolic_sag(50,10,10)
