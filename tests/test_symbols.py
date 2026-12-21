import unittest
from symbols import symbol_for
class SymbolTests(unittest.TestCase):
    def test_transformer(self):
        self.assertEqual(symbol_for("Trafo")[1],"TR")
    def test_unknown(self):
        with self.assertRaises(ValueError):
            symbol_for("unknown")
