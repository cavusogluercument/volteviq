import unittest
from gis_route import distance_m,route_report
class GISRouteTests(unittest.TestCase):
    def test_equator(self):
        self.assertAlmostEqual(distance_m((0,0),(.001,0)),111.19508,places=4)
    def test_route(self):
        r=route_report([(0,0),(.001,0),(.002,0)])
        self.assertAlmostEqual(r["length_m"],222.39016,places=4)
        self.assertEqual(r["geojson"]["geometry"]["type"],"LineString")
    def test_invalid(self):
        with self.assertRaises(ValueError): route_report([(0,91),(0,0)])
    def test_duplicate(self):
        with self.assertRaises(ValueError): route_report([(0,0),(0,0)])
