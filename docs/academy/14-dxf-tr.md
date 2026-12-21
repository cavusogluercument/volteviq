# DXF ve elektrik CAD çizimleri
DXF çizim geometrisini aktarır. LINE hat, CIRCLE düğüm işareti, TEXT açıklama, LAYER katman tanımıdır. Bu modül ASCII R12 üretir; düğümler genel işaretlerdir, standart elektrik sembolleri değildir.
## Örnek
(0,0) ve (30,40) noktaları arasındaki hat 50 m. Aynı geometri metraj ve DXF için kullanılır. Koordinatların metre olduğu varsayılır; alıcı CAD yazılımında birim ayarı doğrulanmalıdır.
## İş akışı
Koordinatları doğrula, hat ve katmanları tanımla, DXF dışa aktar, CAD yazılımında açarak geometriyi ve ölçeği kontrol et, metrajı saha verileriyle karşılaştır.
## Sınırlar
DWG, DXF içe aktarma, blok sembolleri, pafta, ölçülendirme ve CAD yazılımlarında uyumluluk testi henüz yoktur. ASCII dışı etiketler değiştirilir.
