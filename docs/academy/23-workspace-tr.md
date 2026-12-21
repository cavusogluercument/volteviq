# Proje sürümleri ve veri yönetimi
Her kayıt yeni bir sürüm oluşturur. Önceki sürüm korunur. Beklenen sürüm numarası eşleşmezse kayıt reddedilir; böylece eski verinin yeni değişikliği ezmesi önlenir.
## Örnek
AG-001 projesinde ilk metraj 50 m, ikinci metraj 60 m. Okuyucu her iki sürümü görebilir ancak değiştiremez.
## Roller
Owner proje üyelerini yönetir, editor kayıt yapar, viewer okur. Kimlik doğrulaması çağıran uygulamanın sorumluluğudur.
## Yedekleme
SQLite backup API ile yerel kopya oluşturulur. Yedek erişimi, şifreleme, saklama politikası ve geri yükleme prosedürü ayrıca yönetilmelidir.
## Sınırlar
Yerel prototiptir; bulut sunucusu, oturum açma, gerçek kimlik doğrulama, ağ API'si ve modüller arası veri şeması henüz yoktur.
