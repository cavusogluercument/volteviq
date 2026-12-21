import unittest,json
from project_validation import import_network
class ValidationTests(unittest.TestCase):
    def test_valid(self):
        data={"nodes":[{"id":"A","x":0,"y":0},{"id":"B","x":3,"y":4}],"edges":[{"id":"L","start":"A","end":"B","cable":"C"}]}
        self.assertEqual(import_network(json.dumps(data).encode())["report"]["quantities"]["C"],5)
    def test_invalid(self):
        for raw in (b'{"nodes":[],"nodes":[]}',b'{"x":NaN}',b'[]',b'{"nodes":[{}],"edges":[]}',b'x'*2000001):
            with self.subTest(raw=raw[:30]):
                with self.assertRaises(ValueError): import_network(raw)
