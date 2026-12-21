import unittest
from xml.etree import ElementTree
from electrical_symbols import SYMBOL_PATHS, symbol_svg, gallery_svg
class SymbolTests(unittest.TestCase):
    def test_gallery(self):
        self.assertEqual(len(SYMBOL_PATHS),12)
        ElementTree.fromstring(gallery_svg())
    def test_invalid(self):
        with self.assertRaises(ValueError): symbol_svg("unknown")
        with self.assertRaises(ValueError): symbol_svg("motor",float("nan"))
