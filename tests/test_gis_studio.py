import unittest
from xml.etree import ElementTree as ET
from gis_studio import export_kml
class TestKML(unittest.TestCase):
    def test_coordinates(self):
        root=ET.fromstring(export_kml([[39.7,40.9],[39.701,40.9]]))
        self.assertEqual(root.find(".//{http://www.opengis.net/kml/2.2}coordinates").text,"39.7,40.9,0 39.701,40.9,0")
    def test_invalid(self):
        with self.assertRaises(ValueError): export_kml([[181,0],[0,0]])
