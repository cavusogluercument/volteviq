import unittest
from telemetry import analyze_telemetry
class TelemetryTests(unittest.TestCase):
    def test_energy_and_alarm(self):
        s=[dict(timestamp_s=0,voltage_v=400,current_a=20,power_kw=10),dict(timestamp_s=60,voltage_v=350,current_a=60,power_kw=20)]
        r=analyze_telemetry(s,400,10,50)
        self.assertAlmostEqual(r["energy_kwh"],.25)
        self.assertEqual({a["code"] for a in r["alarms"]},{"VOLTAGE_LIMIT","CURRENT_LIMIT"})
    def test_gap(self):
        s=[dict(timestamp_s=t,voltage_v=400,current_a=20,power_kw=10) for t in (0,600)]
        self.assertEqual(analyze_telemetry(s,400,10,50)["energy_kwh"],0)
    def test_order(self):
        s=[dict(timestamp_s=0,voltage_v=400,current_a=20,power_kw=10)]*2
        with self.assertRaises(ValueError): analyze_telemetry(s,400,10,50)
