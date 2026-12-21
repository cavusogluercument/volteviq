# Motor kontrol panosu (MCC)
## Amaç
Motorları beslemek, kumanda etmek ve uygun koruma düzeniyle işletmek.
## Elemanlar
Kesici: devreyi açar ve uygun özellikleri varsa aşırı akım koruması sağlar. Kontaktör: sık anahtarlama için kullanılır. Termik/aşırı yük rölesi: motorun aşırı yük korumasına katkı sağlar; kısa devre korumasının yerine geçmez. Bara: enerjiyi fiderlere dağıtır. PE: koruma iletkenidir. PLC: kontrol mantığını yürütür; tek başına emniyet sistemi değildir.
## Formül
Dengeli sinüzoidal üç fazlı motor için I = P_out/(sqrt(3) U eta cos(phi)). 15 kW, 400 V, eta=0.9, pf=0.85 için yaklaşık 28.3 A. Gerçek seçimde etiket akımı ve üretici verisi esastır.
## İş sırası
Motor listesini ve çalışma rejimini çıkar; besleme ve arıza seviyesini belirle; yol verme yöntemini değerlendir; kablo ve koruma koordinasyonunu doğrula; güç/kumanda şeması, pano yerleşimi ve malzeme listesi hazırla; termik ve kısa devre dayanımını doğrula; yetkili kişilerce enerjisiz çalışma ve uygun test prosedürleriyle devreye alma yap.
## Sık hatalar
Mekanik çıkış gücünü elektrik giriş gücü sanmak; kalkış akımını ihmal etmek; kontaktörü yalnız amper değerine göre seçmek; termik röleyi kısa devre koruması saymak.
## Alıştırma
7.5 kW, 400 V, eta=.88, pf=.82 için yaklaşık 15 A.
## Sınırlar
TS EN IEC 61439 ve ilgili IEC 60947, IEC 60204-1 hükümlerinin uygulanabilir güncel sürümleri doğrulanmalıdır. Motor akımları toplamı kesin bara akımı veya koruma seçimi değildir.
