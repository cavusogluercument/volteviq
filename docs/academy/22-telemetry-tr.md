# Telemetri ve enerji izleme
SCADA izleme ve kontrol sistemidir. Dijital ikiz fiziksel varlığın verilerle güncellenen modelidir. Bu modül yalnızca çevrimdışı örnek analizi yapar.
## Hesap
Ardışık güç örnekleri trapez yöntemiyle bütünleştirilir: E = (P1+P2)/2 × süre(saat). 10 ve 20 kW arasında 60 saniye için 0,25 kWh.
## Kontroller
400 V nominal ve kullanıcı tanımlı %10 toleransta 350 V uyarı üretir. 50 A sınırında 60 A uyarı üretir. Uzun veri boşlukları enerjiye eklenmez ve ayrıca bildirilir.
## Saha
Ölçüm birimlerini, zaman damgalarını, cihaz kalibrasyonunu ve veri kalitesini doğrula. Alarm sınırlarını yetkili mühendis belirlemelidir.
## Sınırlar
Canlı MQTT, Modbus, OPC UA, cihaz kumandası, koruma rölesi, çift yönlü enerji ve gerçek dijital ikiz henüz yoktur. Enerji tahmini sayaç veya faturalama ölçümü değildir.
