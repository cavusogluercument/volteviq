import unittest
from connection import assess_connection
class ConnectionTests(unittest.TestCase):
    def test_selection(self):
        cables=[dict(section_mm2=4,derated_ampacity_a=20,r_ohm_km=5,x_ohm_km=.08),dict(section_mm2=10,derated_ampacity_a=50,r_ohm_km=2,x_ohm_km=.08)]
        r=assess_connection(10,1,230,1,1,30,cables,3)
        self.assertEqual(r["selected"]["section_mm2"],10)
    def test_no_match(self):
        self.assertIsNone(assess_connection(10,1,230,1,1,30,[],3)["selected"])
    def test_invalid_demand(self):
        with self.assertRaises(ValueError):
            assess_connection(10,1.2,230,1,1,30,[],3)
