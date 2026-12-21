import unittest
from motor_panel import motor_schedule
class MotorPanelTests(unittest.TestCase):
    def test_motor(self):
        r=motor_schedule([dict(id="M1",output_kw=15,efficiency=.9,pf=.85)])
        self.assertAlmostEqual(r["total_input_kw"],15/.9)
        self.assertAlmostEqual(r["sum_current_a"],15000/(3**.5*400*.9*.85))
    def test_invalid(self):
        with self.assertRaises(ValueError): motor_schedule([dict(id="M1",output_kw=15,efficiency=1.1,pf=.85)])
