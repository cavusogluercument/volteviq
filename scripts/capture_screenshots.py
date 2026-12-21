"""Capture and exercise the real Studio workspaces and CAD editor."""
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "screenshots"
PAGES = ["Proje merkezi", "Şebeke çizimi", "Elektrik hesapları", "Mekanik",
         "Poz kütüphanesi", "Yeşil defter", "Kesin hesap", "Hakediş",
         "Saha proje dosyası", "Bütünleşik proje", "Proje kontrolü", "Telemetri",
         "3D metraj", "İhale", "Proje rehberi", "Academy", "AG/OG Designer",
         "Abone bağlantısı", "Bina tasarımı", "Pano tasarımı", "GIS güzergahı",
         "Otomatik metraj", "Poz ve keşif", "Saha hakedişi", "Academy sınavı",
         "Mühendislik kontrolü", "CAD aktarımı", "Doğrulama merkezi"]
CALCULATE = set(PAGES[8:14])

def capture_cad(page):
    page.goto((ROOT / "cad" / "index.html").as_uri())
    expect(page.get_by_role("heading", name="Volteviq CAD")).to_be_visible()
    canvas = page.locator("#canvas")
    bounds = canvas.bounding_box()
    for i, (x, y) in enumerate([(0.30, 0.28), (0.56, 0.28), (0.56, 0.62)]):
        page.locator("#kind").select_option(["transformer", "pole", "subscriber"][i])
        canvas.click(position={"x": bounds["width"] * x, "y": bounds["height"] * y})
    circles = page.locator("#drawing circle")
    expect(circles).to_have_count(3)
    page.locator("#mode").select_option("edge")
    circles.nth(0).click()
    circles.nth(1).click()
    circles.nth(1).click()
    circles.nth(2).click()
    lines = page.locator("#drawing line")
    expect(lines).to_have_count(2)
    page.locator("#undo").click()
    expect(lines).to_have_count(1)
    page.locator("#redo").click()
    expect(lines).to_have_count(2)
    with TemporaryDirectory() as tmp:
        with page.expect_download() as download:
            page.locator("#save").click()
        path = Path(tmp) / "network.json"
        download.value.save_as(path)
        data = json.loads(path.read_text())
        assert len(data["nodes"]) == 3 and len(data["edges"]) == 2
        # Nonsequential IDs must remain unique after import and further editing.
        data["nodes"][2]["id"] = "N5"
        data["edges"][1]["end"] = "N5"
        path.write_text(json.dumps(data))
        page.locator("#open").set_input_files(path)
        expect(page.locator("#drawing circle[data-id=N5]")).to_have_count(1)
        page.locator("#mode").select_option("node")
        canvas.click(position={"x": bounds["width"] * .68, "y": bounds["height"] * .62})
        expect(circles).to_have_count(4)
        canvas.click(position={"x": bounds["width"] * .68, "y": bounds["height"] * .40})
        expect(circles).to_have_count(5)
        ids = circles.evaluate_all("(els) => els.map(e => e.dataset.id)")
        assert len(ids) == len(set(ids))
        page.locator("#undo").click()
        page.locator("#undo").click()
        expect(circles).to_have_count(3)
        expect(lines).to_have_count(2)
    page.screenshot(path=str(OUT / "27-cad.png"), full_page=True)

def main():
    OUT.mkdir(exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH") or None)
        page = browser.new_page(viewport={"width": 1440, "height": 1200}, device_scale_factor=1)
        page.goto("http://127.0.0.1:8501", wait_until="domcontentloaded")
        for i, name in enumerate(PAGES, 1):
            page.get_by_text(name, exact=True).first.click(timeout=30000)
            page.wait_for_timeout(1000)
            if name in CALCULATE:
                page.get_by_role("button", name="Hesapla", exact=True).click()
                expect(page.get_by_text("Sonuç JSON indir", exact=True)).to_be_visible(timeout=30000)
            elif name == "Poz kütüphanesi":
                page.locator('input[type=file]').set_input_files(str(ROOT / "examples/unit_prices.csv"))
                page.wait_for_timeout(1000)
                page.get_by_role("button",name="Doğrula ve kataloğu kaydet").click()
                expect(page.get_by_text("2 poz yerel kataloğa kaydedildi.",exact=True)).to_be_visible(timeout=30000)
            elif name == "CAD aktarımı":
                import ezdxf
                with TemporaryDirectory() as tmp:
                    f=Path(tmp)/"example.dxf"
                    doc=ezdxf.new("R2013");doc.units=6
                    doc.layers.new("CABLE")
                    doc.modelspace().add_line((0,0),(50,0),dxfattribs={"layer":"CABLE"})
                    doc.modelspace().add_line((50,0),(50,40),dxfattribs={"layer":"CABLE"})
                    doc.saveas(f)
                    page.locator('input[type=file]').set_input_files(str(f))
                    page.get_by_role("button",name="Geometriyi incele").click()
                    expect(page.get_by_text("Desteklenen çizgiler",exact=True)).to_be_visible(timeout=30000)
            elif name == "Doğrulama merkezi":
                expect(page.get_by_text("13/13",exact=True)).to_be_visible(timeout=30000)
            elif name == "Academy sınavı":
                page.get_by_role("button", name="Değerlendir / Grade").click()
                expect(page.get_by_text("Puan / Score", exact=True)).to_be_visible(timeout=30000)
            page.wait_for_timeout(450)
            if page.get_by_test_id("stException").count() or page.get_by_test_id("stAlert").filter(has_text="Traceback").count():
                raise RuntimeError("Application exception: " + name)
            # Streamlit uses an internal scrolling container; return to its top.
            main = page.get_by_test_id("stMain")
            if main.count():
                main.evaluate("(e) => {e.scrollTop = 0}")
            page.screenshot(path=str(OUT / f"{(i if i<=26 else i+1):02d}-studio.png"), full_page=True)
            print(f"Captured {i:02d}: {name}", flush=True)
        capture_cad(page)
        print("Captured 27: CAD (drawing, undo/redo and import/export passed)", flush=True)
        browser.close()

if __name__ == "__main__":
    main()
