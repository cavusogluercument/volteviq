import unittest
from overhead import route_quantities
class OverheadTests(unittest.TestCase):
    def test_route(self):
        r=route_quantities([dict(id="P1",x=0,y=0),dict(id="P2",x=50,y=0),dict(id="P3",x=100,y=0)],10,2500)
        self.assertEqual(r["straight_conductor_m"],300)
        self.assertAlmostEqual(r["spans"][0]["sag_m"],1.25)
    def test_duplicate(self):
        with self.assertRaises(ValueError):
            route_quantities([dict(id="P",x=0,y=0),dict(id="P",x=50,y=0)],10,2500)
