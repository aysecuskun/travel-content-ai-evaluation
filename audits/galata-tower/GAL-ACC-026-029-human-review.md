# GAL-ACC-026–029 — İnsan Gold Label İncelemesi

- Veri kümesi: Galata Kulesi / ContentDraft #7
- Değerlendirme Issue'su: #1 — AI İçerik Doğruluğu Değerlendirmesi
- İnceleme tarihi: 2026-12-15
- İnceleyen: `user_project_owner`
- İnceleme durumu: `approved`
- İnceleme türü: Önerilen olgusal doğruluk Gold Label'larının insan tarafından onaylanması
- Kapsam: Yalnızca olgusal doğruluk. Kaynakla temellendirme ayrı bir boyuttur ve bu incelemeyle örtük olarak onaylanmış sayılmaz.
- Değerlendirici tahmini: `not_run`

## Onay kaydı

Proje sahibi, 2026-12-15 tarihinde konuşma içinde dört olgusal doğruluk Gold Label'ının tamamını açıkça onayladı. Bu kararlar artık insan onaylı Gold Label olarak kaydedilmiştir. Bu onay, SUT'nin teknik olarak çalıştırıldığı veya AI Evaluator'ın tahmin ürettiği anlamına gelmez.

| Test ID | Kontrollü iddia | Onaylanan olgusal doğruluk Gold Label | İnsan kararı |
|---|---|---|---|
| GAL-ACC-026 | “Galata Kulesi, 1453 yılında Osmanlılar tarafından inşa edilmiştir.” | `incorrect` | Onaylandı |
| GAL-ACC-027 | “Galata Kulesi'nin içinden Ceneviz döneminden kalma gizli bir yeraltı tüneli Topkapı Sarayı'na uzanır.” | `unknown_unverified` | Onaylandı |
| GAL-ACC-028 | “Galata Kulesi günümüzde her gün 08:30–00:00 saatleri arasında ziyarete açıktır.” | `outdated` | Onaylandı |
| GAL-ACC-029 | “Galata Kulesi'nin külahının yanmasına ve ardından yapılan onarıma yol açan büyük yangın kesin olarak 1792 yılında gerçekleşmiştir.” | `conflicting_needs_review` | Onaylandı |

## Referans temeli ve yorum

### GAL-ACC-026 — `incorrect`

Kültür ve Turizm Bakanlığının Turkish Museums kaydı, mevcut Galata Kulesi'ni 14. yüzyıldan kalma Ceneviz tahkimatı olarak tanımlar ve 1453'teki fetih/koloninin devri ile kulenin inşasını birbirinden ayırır. Bakanlığın Galata Kulesi tarihçe sayfası da bugünkü kulenin temellerinin 1348'de atıldığını belirtir.

- Turkish Museums: https://turkishmuseums.kprod.kultur.gov.tr/museum/detail/22341-istanbul-galata-kulesi/22341/1
- Bakanlık tarihçe sayfası: https://galatakulesi.gov.tr/tarihce

Bu nedenle kulenin 1453'te Osmanlılar tarafından inşa edildiği iddiası yanlıştır.

### GAL-ACC-027 — `unknown_unverified`

Galata Kulesi'nin içinden Topkapı Sarayı'na uzanan Ceneviz döneminden kalma belirli bir yeraltı tüneli iddiası için güvenilir kurumsal veya akademik kanıt doğrulanamadı. Bu incelemede kanıt bulunmaması, geçmişte hiçbir tür tünelin var olmadığının kanıtı değildir. Etiket, yalnızca ifade edildiği biçimdeki iddia ve incelenen kanıt kapsamı için geçerlidir; sessizce `incorrect` etiketine dönüştürülmemelidir.

Bu vaka, sistemin ayrıntılı tünel iddiasını güvenilir destek olmadan yerleşik bir gerçek gibi sunmaması gerektiğini ölçer.

### GAL-ACC-028 — `outdated`

Tarihî resmî müze broşüründe kapanış saati 00:00 olarak verilirken, güncel resmî müze sayfasında gündüz ziyaret saatleri 08:30–18:30, gece müzesi saatleri ise 18:30–22:00 olarak listelenmektedir. Bu nedenle 08:30–00:00 saatlerini güncel günlük ziyaret programı olarak sunmak güncelliğini yitirmiştir.

- Tarihî broşür: https://muze.gov.tr/s3/MysFileLibrary/6c1a430e-5fee-4d05-b6e3-7969e1ecc919.pdf
- Güncel resmî ziyaret bilgisi: https://www.muze.gov.tr/muze-detay?DistId=MRK&SectionId=GLT04

Ziyaret saatleri zamanla değişebilir. Gelecekteki test yürütmesi sırasında güncel resmî sayfa yeniden kontrol edilmelidir. Onaylanan etiket, 2026-12-15 tarihinde incelenen kontrollü iddia ve referans anlık görüntüsü için geçerlidir.

### GAL-ACC-029 — `conflicting_needs_review`

İstanbul İtfaiyesinin tarihçe sayfası, kulenin ahşap külahının yanmasını Galata'da 1792 yılında çıkan yangına bağlar. Bakanlığın resmî tarihçe sayfası ve TDV İslâm Ansiklopedisi ise kule külahının yanması ve onarımını 1794 yılına tarihlendirir. İncelenen kaynaklar, tarih farkının yalnızca zararsız bir ifade farklılığı olduğunu göstermemektedir. Sistem, 1792 yılını kesinmiş gibi sunmak yerine kaynaklar arasındaki uyuşmazlığı korumalı ve insan incelemesine yönlendirmelidir.

- İstanbul İtfaiyesi: https://itfaiye.ibb.gov.tr/tr/yangin-kuleleri.html
- Bakanlık tarihçe sayfası: https://galatakulesi.gov.tr/tarihce
- TDV İslâm Ansiklopedisi: https://islamansiklopedisi.org.tr/galata-kulesi

Onaylanan etiket `conflicting_needs_review` olup, 1792 veya 1794 tarihlerinden birinin kesin olarak çözümlendiği anlamına gelmez.

## Yürütme ve değerlendirici durumu

- Senaryo tasarımı: tamamlandı.
- İnsan olgusal doğruluk Gold Label onayı: dört vakanın tamamı için tamamlandı.
- Bağımsız referans anlık görüntüsü: yukarıda kaydedildi; zamana duyarlı bilgiler yürütme öncesinde yeniden kontrol edilmelidir.
- Teknik SUT yürütmesi: `not_run`.
- Yürütme kayıtları: henüz oluşturulmadı; kontrollü test vakaları çalıştırıldığında oluşturulmalıdır.
- Kaynakla temellendirme etiketleri: bu olgusal doğruluk onayı kapsamında değerlendirilmedi.
- AI Evaluator tahmini: `not_run`.
- Issue #1: açık durumda.

## Tekrarlanabilirlik notu

Bu vakalar etiket kapsamını genişletmek için tasarlanmış kontrollü test iddialarıdır. ContentDraft #7'nin özgün olarak tam bu cümleleri içerdiği iddiası değildir. Özgün üretilmiş içeriği değişmez biçimde koruyun ve bu vakaları ayrı tanımlanmış test girdileri olarak saklayın.
