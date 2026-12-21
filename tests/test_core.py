import unittest
from core import load_current, voltage_drop, progress_payment
class CoreTests(unittest.TestCase):
    def test_single(self): self.assertAlmostEqual(load_current(2.3,230,1,1),10)
    def test_three(self): self.assertAlmostEqual(load_current(15,400,.9),24.05626,places=4)
    def test_drop(self): self.assertAlmostEqual(voltage_drop(10,100,2,0,1,1),4)
    def test_payment(self): self.assertEqual(progress_payment(100,60,45),1800)
    def test_invalid(self):
        with self.assertRaises(ValueError): load_current(1,0)
        with self.assertRaises(ValueError): progress_payment(10,20,1)
if __name__=='__main__': unittest.main()
