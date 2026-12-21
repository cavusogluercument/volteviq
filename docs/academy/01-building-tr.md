# Bina elektrik tesisatı — uygulamalı eğitim

## Amaç
Mimari planı okuyarak yükleri, devreleri, güzergahları ve ön metrajı belirlemek. Bu eğitim onaylı uygulama projesi yerine geçmez.

## Temel kavramlar
Linye: panodan beslenen son devre. Sorti: tesisat terminolojisinde alıcıya ulaşan bağlantı bölümü; kapsamı ilgili şartnameye göre kontrol edilir. Kurulu güç: bağlı cihazların anma aktif güçleri toplamı. Talep gücü: eşzamanlı kullanım ve geçerli hesap kuralları dikkate alınarak belirlenen güç.

## İş sırası
1. Mimari planın ölçeğini, kullanım alanlarını ve ıslak hacimleri incele.
2. Besleme gerilimi, şebeke ve topraklama sistemini belirle.
3. Priz, armatür ve özel cihazların yerlerini belirle.
4. Devreleri yük ve kullanım koşullarına göre ayır.
5. Kurulu güç ve talep gücünü ayrı hesapla.
6. Akımı, kablo akım taşıma kapasitesini, gerilim düşümünü ve koruma koşullarını kontrol et.
7. Gerçek güzergahı ölç; düşey geçişleri ve proje kapsamındaki ek uzunlukları ayrı kaydet.
8. Tek hat şeması, yük cetveli, malzeme listesi ve keşif hazırla.
9. Güncel mevzuat ve dağıtım şirketi şartlarını doğrula; yetkili mühendis kontrolü al.

## Formüller
P = n × P_nokta. Bir fazlı sinüzoidal yük için I = P/(U × cosφ). P watt, U volt, I amper. Örnek: 8 adet 12 W armatür 96 W; 230 V ve cosφ=1 varsayımıyla 0,417 A. Gerçek LED sürücülerinin güç faktörü, harmonikleri ve ilk akımı ayrıca değerlendirilir.

## Örnek
examples/field_apartment.json: 4296 W kurulu güç, 105 m örnek kablo güzergahı. Bu değerler talep gücü veya kesin sipariş miktarı değildir.

## Sık hatalar
Kurulu güç ile talep gücünü karıştırmak; kuş uçuşu mesafeyi gerçek kablo güzergahı saymak; yalnız akıma bakarak kablo seçmek; koruma ve topraklama kontrollerini atlamak.

## Alıştırma
10 adet 12 W armatürün toplam gücü nedir? Cevap: 120 W. 230 V ve birim güç faktöründe yaklaşık 0,522 A.

## Kaynak doğrulaması
Elektrik İç Tesisleri Yönetmeliği, Elektrik Tesislerinde Topraklamalar Yönetmeliği, uygulanabilir TS HD 60364 bölümleri ve ilgili dağıtım şirketinin güncel şartları proje özelinde kontrol edilmelidir. Bu ders güncel mevzuata uygunluk sertifikası değildir.
