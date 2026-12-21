import unittest
from bim_route import route_quantities_3d
class BIMTests(unittest.TestCase):
    def test_route(self):
        n=[dict(id="A",x=0,y=0,z=0),dict(id="B",x=3,y=4,z=0),dict(id="C",x=3,y=4,z=3)]
        e=[dict(id="1",start="A",end="B",material="tray"),dict(id="2",start="B",end="C",material="tray")]
        self.assertEqual(route_quantities_3d(n,e)["total_m"],8)
    def test_zero(self):
        with self.assertRaises(ValueError): route_quantities_3d([dict(id="A",x=0,y=0,z=0)],[dict(id="1",start="A",end="A",material="tray")])
