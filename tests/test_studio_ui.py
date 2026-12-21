import unittest
from pathlib import Path
from streamlit.testing.v1 import AppTest
ROOT=Path(__file__).resolve().parents[1]
class StudioUITests(unittest.TestCase):
    def test_guided_pages(self):
        app=AppTest.from_file(str(ROOT/"app.py"),default_timeout=30)
        app.run()
        self.assertFalse(app.exception)
        menu=next(w for w in app.radio if w.label=="Modüller")
        menu.set_value("Proje rehberi").run()
        self.assertFalse(app.exception)
        self.assertTrue(any("Proje hazırlama" in h.value for h in app.header))
        next(w for w in app.radio if w.label=="Modüller").set_value("Academy").run()
        self.assertFalse(app.exception)
        self.assertTrue(any("Academy" in h.value for h in app.header))
    def test_integrated_page(self):
        app=AppTest.from_file(str(ROOT/"app.py"),default_timeout=30).run()
        next(w for w in app.radio if w.label=="Modüller").set_value("Bütünleşik proje").run()
        self.assertFalse(app.exception)
        next(w for w in app.button if w.label=="Hesapla").click().run()
        self.assertFalse(app.exception)
        self.assertFalse(app.error)

    def test_recent_workspaces(self):
        app=AppTest.from_file(str(ROOT/"app.py"),default_timeout=60).run()
        for page in ("AG/OG Designer","Abone bağlantısı","Bina tasarımı","Pano tasarımı","GIS güzergahı","Otomatik metraj","Poz ve keşif","Saha hakedişi","Saha proje dosyası"):
            with self.subTest(page=page):
                next(w for w in app.radio if w.label=="Modüller").set_value(page).run()
                self.assertFalse(app.exception)
                self.assertFalse(app.error)
                if page=="Saha proje dosyası":
                    next(w for w in app.button if w.label=="Hesapla").click().run()
                    self.assertFalse(app.exception)
                    self.assertFalse(app.error)

    def test_rc3_pages(self):
        app=AppTest.from_file(str(ROOT/"app.py"),default_timeout=30).run()
        for page in ("Academy sınavı","Mühendislik kontrolü"):
            with self.subTest(page=page):
                next(w for w in app.radio if w.label=="Modüller").set_value(page).run()
                self.assertFalse(app.exception)
                self.assertFalse(app.error)
                if page=="Academy sınavı":
                    next(w for w in app.button if w.label=="Değerlendir / Grade").click().run()
                    self.assertFalse(app.exception)
                    self.assertTrue(any(m.label=="Puan / Score" for m in app.metric))

    def test_commercial_pages(self):
        app=AppTest.from_file(str(ROOT/"app.py"),default_timeout=30).run()
        for page in ("Poz kütüphanesi","CAD aktarımı","Doğrulama merkezi"):
            with self.subTest(page=page):
                next(w for w in app.radio if w.label=="Modüller").set_value(page).run()
                self.assertFalse(app.exception)
                self.assertFalse(app.error)
