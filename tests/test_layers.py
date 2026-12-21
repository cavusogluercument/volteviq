import unittest
from layers import visible_segments
class LayerTests(unittest.TestCase):
    def test_hidden(self):
        segments=[dict(id="L1",length_m=10),dict(id="L2",length_m=20)]
        edges=[dict(id="L1",layer="AG"),dict(id="L2",layer="OG")]
        self.assertEqual([s["id"] for s in visible_segments(segments,edges,["AG"])],["L1"])
        self.assertEqual(len(segments),2)
    def test_invalid(self):
        with self.assertRaises(ValueError):
            visible_segments([dict(id="L1")],[dict(id="L1",layer="invalid")],[])
