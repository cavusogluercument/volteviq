import unittest
from academy_quiz import grade
from engineering_review import review
class TestAcademyReview(unittest.TestCase):
    def test_grade(self):
        self.assertEqual(grade([0,1,2,0,1]),100)
    def test_invalid(self):
        with self.assertRaises(ValueError): grade([0])
    def test_review(self):
        result=review(30,400,.9,55,63,8,6,4,3)
        self.assertEqual(result["checks"],dict(LOAD=True,CABLE=False,FAULT=False,DROP=False))
    def test_invalid_pf(self):
        with self.assertRaises(ValueError): review(30,400,0,55,63,8,6,4,3)
