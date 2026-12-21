import unittest
from single_line import single_line
class SingleLineTests(unittest.TestCase):
    def test_tree(self):
        svg=single_line([{"id":"TR","kind":"transformer"},{"id":"A&B","kind":"subscriber"}],[{"start":"TR","end":"A&B","cable":"AG"}],"TR")
        self.assertIn("A&amp;B",svg)
        self.assertIn("<path",svg)
    def test_disconnected(self):
        with self.assertRaises(ValueError):
            single_line([{"id":"A"},{"id":"B"}],[],"A")
