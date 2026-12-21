import unittest
from backup_power import backup_size
class BackupTests(unittest.TestCase):
    def test_size(self):
        r=backup_size(10,.8,20,1,.9,.8,240)
        self.assertAlmostEqual(r["minimum_kva"],15)
        self.assertAlmostEqual(r["battery_nominal_kwh"],16.6666666667)
    def test_invalid(self):
        with self.assertRaises(ValueError): backup_size(10,.8,20,1,1.1,.8,240)
