import unittest
from transformer import size_transformer
class TransformerTests(unittest.TestCase):
    def test_selection(self):
        r=size_transformer([dict(kw=180,pf=.9,demand=1)],34500,400,20,[160,250,400])
        self.assertAlmostEqual(r["required_kva"],240)
        self.assertEqual(r["selected_kva"],250)
    def test_no_rating(self):
        self.assertIsNone(size_transformer([dict(kw=180,pf=.9,demand=1)],34500,400,20,[160])["selected_kva"])
