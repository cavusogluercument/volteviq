# Malzeme ve stok planlaması
Metraj ihtiyaç miktarını, stok fiziksel mevcut miktarı gösterir. Rezerve stok başka işlere ayrılmıştır. Beklenen sipariş henüz teslim alınmamıştır.
## Hesap
Kullanılabilir stok = mevcut - rezerve. Satın alma ihtiyacı = max(0, ihtiyaç + emniyet stoku - kullanılabilir stok - beklenen teslimat).
## Örnek
500 m ihtiyaç, 200 m mevcut, 50 m rezerve, 100 m beklenen teslimat, 20 m emniyet stoku: 270 m satın alma ihtiyacı. 100 TL/m sentetik fiyatla 27000 TL.
## Saha
Onaylı metrajı doğrula, depo sayımı ve rezervasyonları kontrol et, teslim tarihlerini doğrula, teknik şartnameye uygun teklif al, teslimat ve kalite kontrolü yap, sarf kayıtlarını tut.
## Sınırlar
Bu anlık planlama hesabıdır; kalıcı stok hareketleri, sipariş onayı, tedarik süreleri, lot takibi ve muhasebe entegrasyonu henüz yoktur. Beklenen teslimatın ihtiyaç tarihinden önce geleceği varsayılır.
