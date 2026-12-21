import io, tempfile, unittest
from pathlib import Path
from decimal import Decimal
from unittest.mock import patch
import ezdxf
from openpyxl import Workbook
from official_catalog import parse_catalog, make_metadata, CatalogStore, parse_price
from cad_exchange import read_dxf, export_geometry, convert_dwg
from validation_suite import run_validation

class CatalogTests(unittest.TestCase):
    def test_turkish_csv(self):
        data="code;description;unit;unit_price\n001.02;Kablo;m;1.234,56\n".encode()
        c=parse_catalog(data,"source.csv",delimiter=";")
        self.assertEqual(c["001.02"]["unit_price"],Decimal("1234.56"))
    def test_ambiguous_and_invalid_price(self):
        for x in ["NaN","12.34","-1","1,2,3","=5"]:
            with self.subTest(x=x),self.assertRaises(ValueError): parse_price(x,"tr")
        self.assertEqual(parse_price("1,234.56","dot"),Decimal("1234.56"))
    def test_excel_mapping(self):
        wb=Workbook();ws=wb.active;ws.title="Fiyatlar"
        ws.append(["TARİFE"]);ws.append(["Poz","Tanım","Birim","Fiyat"]);ws.append(["01.002","Kablo","m",1234.56])
        b=io.BytesIO();wb.save(b)
        result=parse_catalog(b.getvalue(),"x.xlsx",sheet="Fiyatlar",header_row=2,columns={"code":0,"description":1,"unit":2,"unit_price":3})
        self.assertEqual(result["01.002"]["unit_price"],Decimal("1234.56"))
    def test_formula_rejected(self):
        wb=Workbook();ws=wb.active
        ws.append(["code","description","unit","unit_price"]);ws.append(["01","item","m","=10+5"])
        b=io.BytesIO();wb.save(b)
        with self.assertRaises(ValueError):parse_catalog(b.getvalue(),"x.xlsx",sheet=ws.title)
    def test_duplicate_rejected(self):
        b=b"code,description,unit,unit_price\nX,C,m,10\nX,C,m,20"
        with self.assertRaises(ValueError):parse_catalog(b,"x.csv",decimal_style="dot")
    def test_source_confirmation_and_persistence(self):
        b=b"code,description,unit,unit_price\nA,Item,m,100"
        with self.assertRaises(ValueError):make_metadata(b,"x.csv","TEDAŞ","2026-01-01","ref",False)
        meta=make_metadata(b,"x.csv","TEDAŞ","2026-01-01","fixture-reference",True)
        cat=parse_catalog(b,"x.csv",decimal_style="dot")
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/"catalogs.db";s=CatalogStore(path);key=s.save(meta,cat)
            self.assertEqual(CatalogStore(path).load(key),(meta,cat))
            self.assertEqual(meta["verification"],"user_asserted_not_independently_verified")
            self.assertEqual(s.save(meta,cat),key)
            self.assertEqual(len(s.list()),1)

class CADTests(unittest.TestCase):
    def fixture(self, units=4):
        doc=ezdxf.new("R2013");doc.units=units;doc.layers.new("CABLE")
        m=doc.modelspace();m.add_line((0,0),(3000,4000),dxfattribs={"layer":"CABLE"})
        m.add_lwpolyline([(0,0),(1000,0),(1000,1000)],dxfattribs={"layer":"CABLE"})
        m.add_circle((0,0),100)
        buf=io.StringIO();doc.write(buf);return buf.getvalue().encode()
    def test_metric_roundtrip(self):
        r=read_dxf(self.fixture())
        self.assertAlmostEqual(r["layer_lengths_m"]["CABLE"],7)
        self.assertFalse(r["complete"]);self.assertEqual(r["skipped"]["CIRCLE"],1)
        self.assertFalse(r["electrical_topology_verified"])
        again=read_dxf(export_geometry(r))
        self.assertAlmostEqual(again["layer_lengths_m"]["CABLE"],7)
        self.assertEqual(again["input_units"],"m")
    def test_unknown_units(self):
        with self.assertRaises(ValueError):read_dxf(self.fixture(0))
        self.assertAlmostEqual(read_dxf(self.fixture(0),"mm")["layer_lengths_m"]["CABLE"],7)
    def test_dwg_without_license(self):
        with self.assertRaises(ValueError):convert_dwg(b"AC1027fixture","missing",licensed=False)
    def test_converter_contract_only_not_real_dwg(self):
        with tempfile.TemporaryDirectory() as tmp:
            exe=Path(tmp)/"converter.exe";exe.touch()
            fixture=self.fixture()
            def fake(args,**kwargs):
                self.assertFalse(kwargs["shell"])
                self.assertEqual(args[3:7],["ACAD2013","DXF","0","0"])
                self.assertEqual((Path(args[1])/"drawing.dwg").read_bytes(),b"AC1027fixture")
                (Path(args[2])/"drawing.dxf").write_bytes(fixture)
            with patch("cad_exchange.subprocess.run",side_effect=fake):
                self.assertEqual(convert_dwg(b"AC1027fixture",exe,licensed=True),fixture)

class BenchmarkTests(unittest.TestCase):
    def test_benchmark(self):
        result=run_validation()
        self.assertEqual(result["total"],13)
        self.assertEqual(result["passed"],13)
        self.assertFalse(result["independent_engineer_approved"])
