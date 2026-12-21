import unittest
from schedule import critical_path
class ScheduleTests(unittest.TestCase):
    def test_parallel(self):
        r=critical_path([dict(id="A",duration=3),dict(id="B",duration=5,depends_on=["A"]),dict(id="C",duration=2,depends_on=["A"]),dict(id="D",duration=1,depends_on=["B","C"])])
        self.assertEqual(r["duration_days"],9)
        self.assertEqual(r["critical_activities"],["A","B","D"])
        self.assertEqual(next(x for x in r["activities"] if x["id"]=="C")["float_days"],3)
    def test_cycle(self):
        with self.assertRaises(ValueError): critical_path([dict(id="A",duration=1,depends_on=["A"])])
