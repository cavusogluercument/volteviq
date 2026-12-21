import unittest
from grid_flow import radial_flow
class GridTests(unittest.TestCase):
    def test_feeder(self):
        r=radial_flow("S",400,[dict(id="S",kw=0,kvar=0),dict(id="A",kw=20,kvar=10)],[dict(start="S",end="A",r_ohm=.1,x_ohm=.04)])
        self.assertAlmostEqual(r["bus_voltage_v"]["A"],394)
        self.assertAlmostEqual(r["total_loss_kw"],.3125)
    def test_disconnected(self):
        with self.assertRaises(ValueError): radial_flow("S",400,[dict(id="S",kw=0,kvar=0),dict(id="A",kw=20,kvar=10)],[])
