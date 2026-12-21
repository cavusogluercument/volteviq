import unittest
from design import analyze_network
class DesignTests(unittest.TestCase):
    def test_length(self):
        nodes=[dict(id="A",x=0,y=0),dict(id="B",x=3,y=4)]
        edges=[dict(id="L1",start="A",end="B",cable="C")]
        self.assertEqual(analyze_network(nodes,edges)["quantities"]["C"],5)
    def test_missing_node(self):
        with self.assertRaises(ValueError):
            analyze_network([], [dict(id="L",start="A",end="B",cable="C")])
