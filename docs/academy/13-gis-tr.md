# GIS ve elektrik şebekesi güzergahı
## Kavramlar
WGS84 coğrafi koordinatları derece cinsindendir. GeoJSON sırası boylam, enlemdir. UTM gibi projeksiyonlarda metre tabanlı düzlem koordinatları kullanılabilir; doğru zon ve datum seçilmelidir.
## Hesap
Haversine formülü küresel yüzey üzerindeki yaklaşık mesafeyi verir. Ekvator üzerinde .001 derece boylam farkı yaklaşık 111.195 m'dir. Güzergah metrajı ardışık segmentlerin toplamıdır.
## Saha iş akışı
Yetkili harita ve ölçüm verilerini al; koordinat sistemini doğrula; direk ve kablo güzergahlarını tanımla; geçiş izinlerini ve mevcut altyapıyı kontrol et; segmentleri ölç; arazi eğimi, kablo payları ve sehim gibi ekleri ayrı değerlendir; metrajı keşif kalemleriyle eşleştir.
## Hatalar
Enlem ve boylamı karıştırmak, dereceyi metre kabul etmek, kuş uçuşu mesafeyi gerçek kablo miktarı saymak, doğrulanmamış koordinatlarla uygulama yapmak.
## Alıştırma
Ekvator üzerinde iki ardışık .001 derecelik segment yaklaşık 222.39 m'dir.
## Sınırlar
Küresel yaklaşım kadastro veya hassas jeodezik ölçüm yerine geçmez. UTM dönüşümü, KML, yükseklik, harita arayüzü ve resmi veri entegrasyonu henüz yoktur.
