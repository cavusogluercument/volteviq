from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"screenshots"
PAGES=["Proje merkezi","Şebeke çizimi","Elektrik hesapları","Mekanik","Poz kütüphanesi","Yeşil defter","Kesin hesap","Hakediş","Saha proje dosyası","Bütünleşik proje","Proje kontrolü","Telemetri","3D metraj","İhale","Proje rehberi","Academy","AG/OG Designer","Abone bağlantısı","Bina tasarımı","Pano tasarımı","GIS güzergahı","Otomatik metraj","Poz ve keşif","Saha hakedişi","Academy sınavı","Mühendislik kontrolü"]
def main():
    OUT.mkdir(exist_ok=True)
    with sync_playwright() as p:
        browser=p.chromium.launch()
        page=browser.new_page(viewport={"width":1440,"height":1000},device_scale_factor=1)
        page.goto("http://127.0.0.1:8501",wait_until="domcontentloaded")
        for i,name in enumerate(PAGES,1):
            page.get_by_text(name,exact=True).first.click(timeout=30000)
            page.wait_for_timeout(1500)
            if page.get_by_test_id("stException").count() or page.get_by_test_id("stAlert").filter(has_text="Traceback").count(): raise RuntimeError("Application exception: "+name)
            page.screenshot(path=str(OUT/f"{i:02d}-studio.png"),full_page=True)
        page.goto((ROOT/"cad"/"index.html").as_uri())
        canvas=page.locator("#canvas")
        bounds=canvas.bounding_box()
        for x,y in [(0.25,0.25),(0.5,0.25),(0.5,0.5)]:
            canvas.click(position={"x":bounds["width"]*x,"y":bounds["height"]*y})
        page.screenshot(path=str(OUT/"27-cad.png"),full_page=True)
        browser.close()
if __name__=="__main__": main()
