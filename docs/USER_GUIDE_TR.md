# Voltrivex Studio — Kullanım kılavuzu
## Kurulum
Python 3.12 ile proje dizininde `python -m pip install -r requirements.txt` ve `python -m streamlit run app.py` çalıştırın.
## İlk proje
Proje merkezinden proje adı ve türünü kaydedin. Proje rehberinde türü seçin. Şebeke çiziminde metre cinsinden koordinatları ve hatları girin. Metrajı CSV olarak indirin.
## Hesaplar
Elektrik hesapları sayfasında kW, V, güç faktörü ve faz sayısını girin. Mekanik sayfasında açıklık, yayılı yük ve yatay çekme kullanılır.
## Maliyet
Poz kütüphanesine code,description,unit,unit_price başlıklı CSV yükleyin. Yeşil defterde dönemsel imalatları girin. Hakediş sayfasında önceki ve kümülatif miktarları, birim fiyatı, KDV ve kesintiyi kontrol edin. CSV, XLSX veya PDF indirin.
## Örnek tabanlı modüller
Bütünleşik proje, proje kontrolü, telemetri, 3D metraj ve ihale sayfalarında JSON örneğini düzenleyip Hesapla düğmesini kullanın.
## CAD
cad/index.html dosyasını tarayıcıda açın. Nokta ekleyin, iki noktayı bağlayın, katman seçin, JSON kaydedin veya açın. CAD ile Studio arasında otomatik senkronizasyon yoktur.
## Academy
Kullanıcı seviyesini ve ders seçimini yapın. Örnekleri yeniden hesaplayın.
## Uyarılar
Sentetik fiyatlar resmî değildir. TPRO/DWG uyumluluğu, canlı SCADA ve bulut kimlik doğrulaması mevcut değildir. Sonuçlar ön tasarım içindir; yetkili mühendis incelemesi gerekir.
