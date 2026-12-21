# PLC ve SCADA — uygulamalı eğitim
## Kontrol zinciri
Sensör fiziksel büyüklüğü ölçer; PLC girişleri sinyali alır, program kontrol kararını üretir, çıkışlar uygun arayüz üzerinden aktüatörleri yönetir. SCADA izleme, alarm, trend ve operatör komutları sağlar.
## I/O türleri
DI: dijital giriş (durum, limit anahtarı). DO: dijital çıkış (kumanda talebi). AI: analog giriş (basınç, seviye). AO: analog çıkış (hız referansı). 4–20 mA ve 0–10 V sinyallerin elektriksel uyumluluğu ayrıca doğrulanır.
## Kapasite hesabı
Gerekli kanal=ceil(kullanılan×(1+yedek oranı)); modül=ceil(gerekli kanal/modül kapasitesi). 14 DI, %20 yedek, 16 kanallı modül: 17 gerekli kanal, 2 modül, 32 kurulu kanal.
## Örnek saha
Üç pompa için çalışma ve arıza geri bildirimi (6 DI), üç komut (3 DO), seviye ve basınç (2 AI), ortak örnek hız referansı (1 AO). Toplam 12 sinyal. Örnek ayrı modül kapasiteleri 16/16/8/4 ile dört modül gerekir. CPU üzerindeki I/O hesaba dahil değildir.
## İş akışı
Proses ve P&ID incelemesi; tag listesi; I/O türleri ve elektriksel özellikler; kontrol anlatımı; PLC ve ağ kapasitesi; pano ve kablo metrajı; simülasyon, FAT ve SAT; dokümantasyon. Emniyet fonksiyonları bağımsız risk değerlendirmesi ve uygun güvenlik mimarisi gerektirir.
## Hatalar
Analog sinyal tiplerini karıştırmak; yedek kanal bırakmamak; haberleşme kesintisi davranışını tanımlamamak; standart PLC'yi tek başına güvenlik sistemi kabul etmek.
## Alıştırma
20 DI ve %20 yedek için 24 kanal, 16 kanallı iki modül gerekir.
## Sınırlar
Motor koruması, emniyet mantığı, PLC kodu, SCADA haberleşmesi ve gerçek donanım uyumluluğu bu motor tarafından doğrulanmaz.
