import unittest
from fault import three_phase_fault
class FaultTests(unittest.TestCase):
    def test_fault(self):
        r=three_phase_fault(400,.006,.008,25)
        self.assertAlmostEqual(r["fault_ka"],23.09401077)
        self.assertTrue(r["capacity_screen_pass"])
    def test_insufficient(self):
        self.assertFalse(three_phase_fault(400,.006,.008,10)["capacity_screen_pass"])
    def test_zero(self):
        with self.assertRaises(ValueError): three_phase_fault(400,0,0,25)
