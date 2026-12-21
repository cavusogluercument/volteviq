# Yol aydınlatması — uygulamalı ön proje
## Amaç
Yol geometrisinden direk yerleşimi, güzergah metrajı ve enerji tüketimi için ön tahmin üretmek.
## Kavramlar
Aydınlık düzeyi (lx), yol yüzeyi parıltısı (cd/m²), düzgünlük, kamaşma, direk yüksekliği, konsol ve armatür fotometrisi farklı tasarım girdileridir.
## Hesap
Tek taraflı ve iki uçta direk varsayımıyla açıklık sayısı ceil(L/S), direk sayısı açıklık+1, gerçek açıklık L/açıklık sayısı. 300 m ve örnek 30 m üst açıklık için 11 direk. 100 W ile 1.1 kW, 12 saat/gün ve 365 gün ile 4818 kWh/yıl.
## Saha sırası
Yol sınıfını ve geometrisini belirle; engelleri ve altyapıyı araştır; güncel TS EN 13201 ve ilgili kurum şartlarını doğrula; IES/LDT verileriyle fotometrik analiz yap; direk yerlerini, besleme ve korumayı tasarla; kazı, temel, kablo ve armatür metrajını çıkar; saha ölçümleriyle doğrula.
## Hatalar
30 m açıklığı evrensel standart kabul etmek; güzergah uzunluğunu kesin kablo miktarı saymak; yalnız ortalama lükse bakmak; faz dağılımı, gerilim düşümü ve korumayı ihmal etmek.
## Alıştırma
100 m yol ve 30 m örnek üst açıklık: 4 açıklık, 5 direk, 25 m gerçek açıklık.
## Sınırlar
Motor fotometrik uygunluk, temel dayanımı, faz dağılımı veya elektriksel koruma doğrulamaz. Tek faz eşdeğer akımı gerçek fider tasarımı değildir.
