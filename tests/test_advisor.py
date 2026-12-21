import unittest
from advisor import review_network
class AdvisorTests(unittest.TestCase):
    def test_issues(self):
        nodes=[dict(id="A",x=0,y=0),dict(id="B",x=100,y=0),dict(id="C",x=0,y=20)]
        edges=[dict(id="L",start="A",end="B",cable="C")]
        r=review_network(nodes,edges,["A"],50)
        self.assertEqual({i["code"] for i in r["issues"]},{"SPAN_LIMIT","DISCONNECTED"})
    def test_invalid_source(self):
        with self.assertRaises(ValueError): review_network([dict(id="A",x=0,y=0)],[],["B"],50)
