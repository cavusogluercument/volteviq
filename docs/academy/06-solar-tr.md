# Çatı GES — uygulamalı eğitim
## Kavramlar
kWp panel dizisinin STC nominal DC gücüdür. kWh enerjidir. String seri bağlı panel grubudur. Voc açık devre gerilimi, Vmp maksimum güç noktası gerilimidir. MPPT inverterin çalışma noktası izleme sistemidir.
## Hesap adımları
20 adet 550 W panel = 11 kWp. 10 kW AC inverter ile DC/AC oranı 1.1. İki adet 10 panelli string varsayılır. Soğuk hücre sıcaklığında Voc artar: 10×49.5×(1-0.0028×(-10-25))=543.51 V. Sıcak hücrede Vmp=10×41.5×(1-0.0035×(70-25))=349.6375 V. Soğuk Vmp=465.8375 V. Örnek 600 V DC sınırı ve 200–550 V MPPT aralığı için ön gerilim kontrolü geçer. Bu, inverter uyumluluğunun tamamı değildir.
## Enerji
E≈Pdc×H/1 kW/m²×PR. Panel düzlemindeki yıllık ışınım 1500 kWh/m² ve PR=.8 varsayımıyla 13200 kWh/yıl. Yerel ölçüm veya meteorolojik model değildir.
## Saha sırası
Tüketim ve bağlantı koşullarını incele; çatı taşıyıcılığı, yangın erişimi ve gölgeyi değerlendir; gerçek panel ve inverter veri sayfalarını edin; sıcaklık, MPPT gerilimi, giriş akımı ve kısa devre akımını doğrula; DC/AC koruma, kablo, topraklama ve ayırma düzenini tasarla; metraj ve keşif hazırla; yetkili ekip ile test ve devreye alma yap.
## Sık hatalar
kWp ile kWh karıştırmak, ortam sıcaklığını hücre sıcaklığı sanmak, sıcaklık katsayısını yüzde yerine kesir olarak dönüştürmemek, paralel string akımlarını ihmal etmek. DC devreler ışık altında gerilim üretebilir.
## Alıştırma
10 adet 550 W panelin nominal gücü 5.5 kWp'dir.
## Sınırlar
Güncel IEC 62548, IEC 62446-1 ve ilgili bağlantı şartları doğrulanmalıdır. Ön hesap, yapısal veya elektriksel uygunluk onayı değildir.
