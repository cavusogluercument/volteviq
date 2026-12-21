import unittest
from decimal import Decimal
from field_payment import field_payment
class FieldTests(unittest.TestCase):
    def test_approved_only(self):
        estimate={"items":[dict(code="C",quantity=100,unit="m",unit_price=100)]}
        rows=[dict(id="1",code="C",quantity=20,unit="m",period=1,status="approved",attachment_ref="A1",reviewer="demo"),dict(id="2",code="C",quantity=30,unit="m",period=2,status="approved",attachment_ref="A2",reviewer="demo"),dict(id="3",code="C",quantity=10,unit="m",period=2,status="draft")]
        self.assertEqual(field_payment(estimate,rows,2)["gross"],Decimal("3000.00"))
        rows[1]["quantity"]=90
        with self.assertRaises(ValueError): field_payment(estimate,rows,2)
