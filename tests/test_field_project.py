import json
import unittest
from pathlib import Path
from decimal import Decimal
from field_project import field_project
class TestFieldProject(unittest.TestCase):
    def test_example(self):
        data=json.loads((Path(__file__).resolve().parents[1]/"examples/field_integrated_project.json").read_text())
        keys=("nodes","edges","catalog","node_codes","cable_codes","stock","measurements","period")
        result=field_project(**{k:data[k] for k in keys},paid_gross=1000)
        self.assertEqual(result["estimate"]["total"],Decimal("20000"))
        self.assertEqual(result["payment"]["gross"],Decimal("3000"))
        self.assertEqual(result["reconciliation"]["balance"],Decimal("2000"))
