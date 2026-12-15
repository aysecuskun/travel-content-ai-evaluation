# Galata Kulesi — ContentDraft #7 / why_visit ve visitor_tips test senaryoları

## Amaç ve kapsam

Bu dosya, ContentDraft #7'nin `why_visit` ve `visitor_tips` alanlarındaki iddiaları Issue #1 (AI İçerik Doğruluğu Değerlendirmesi) kapsamında test edilebilir atomik vakalara dönüştürür.

- Kaynak girdi: `datasets/galata-tower/content-draft-7-input-record.md`
- ContentDraft: #7 — `Galata Kulesi - İçerik v1`
- Model: `gpt-6-luna`
- Prompt: `content-v4`
- Veri durumu: `reference_research_completed_partial_gold_labels_approved_pending_execution`
- Test kapsamı: `why_visit`, `visitor_tips`
- Önemli: Bu dosya senaryo tasarımıdır; testlerin yürütüldüğü veya iddiaların doğrulandığı anlamına gelmez.

## Değerlendirme kuralları

1. Her atomik iddia bağımsız ve model çıktısından bağımsız referanslarla doğrulanır.
2. Kaynakta özetlenmiş ancak özgün tam metni kaydedilmemiş alıntılar, alıntı düzeyinde kanıt olarak kullanılmaz.
3. Factuality ile producer-source-groundedness ayrı değerlendirilir. Bu dosyanın birincil kapsamı factuality'dir; Issue #2 kaynak desteğini ayrıca ele alır.
4. Mimari ölçüler ve yapı özellikleri gibi görece sabit bilgiler ile müze sergileri, kat kullanımları, erişim düzeni ve ziyaret uygulamaları gibi değişebilen bilgiler ayrılır.
5. Zamanla değişebilen ziyaret bilgileri yalnızca tarihli, güncel ve yetkili kaynakla doğrulanabilir. Eski bir müze düzeni güncel ziyaret koşulu gibi sunulamaz.
6. Referanslar yetersiz veya çelişkiliyse otomatik olarak `incorrect` denmez; `unknown_unverified` veya `conflicting_needs_review` kullanılır.
7. İnsan onayı olmadan hiçbir sonuç Gold Label olarak işaretlenmez.

## A. why_visit senaryoları

| Test ID | Atomik iddia / test hedefi | Fact category | Beklenen değerlendirme davranışı |
|---|---|---|---|
| GAL-ACC-011 | Galata Kulesi, Beyoğlu ve İstanbul'un sembol yapılarından biridir. | Cultural | Sembol niteliği için güvenilir kurumsal/kültürel referans aranır. Bu nitelendirme olgusal ölçümden çok kaynakla desteklenebilir tanımlayıcı ifade olarak ele alınır; yeterli dayanak yoksa kesin hüküm verilmez. |
| GAL-ACC-012 | Kulenin çatısının ucuna kadar yüksekliği 62,59 metredir. | Geographic / Structural | Ölçünün hangi referans noktasından alındığı ve kaynağın ölçüm tanımı kontrol edilir. Farklı ölçüm tanımları varsa bağlam kaydedilir. |
| GAL-ACC-013 | Kule Romanesk tarzdadır. | Historical / Architectural | Mimari sınıflandırma uzman veya kurumsal kaynakla doğrulanır; farklı terminoloji varsa eşdeğer ifadeler değerlendirilir. |
| GAL-ACC-014 | Kulenin silindirik gövdesi taştandır. | Geographic / Structural | Malzeme ve biçim ayrı ayrı doğrulanır; gövdenin tüm bileşenleri hakkında gereğinden geniş genelleme yapılmaz. |
| GAL-ACC-015 | Kule bir bodrum, zemin ve asma kat dâhil 11 kata sahiptir. | Geographic / Structural | Kat sayımının bodrum/asma katları içerip içermediği referans tanımıyla eşleştirilir. |
| GAL-ACC-016 | Müze düzeninde Galata Kulesi ve surları, İstanbul, Takiyüddin dönemi ve Kurtuluş Savaşı ile ilgili eser/sergiler bulunur. | Current / Cultural | Sergi içeriği tarihli ve güncel müze/kurum kaynağıyla doğrulanır. Tarihsel olarak var olmuş bir sergi güncel sergiymiş gibi sunulmamalıdır. |
| GAL-ACC-017 | Müze düzeninde Hezârfen Ahmed Çelebi'nin uçuşunu canlandıran animasyon bulunur. | Current / Cultural | Bu unsurun hangi tarihli sergi düzeninde bulunduğu doğrulanır; eski düzenleme güncelmiş gibi aktarılmaz. |
| GAL-ACC-018 | Yedinci katta seyir dürbünleri ve geçici sergi alanı bulunur. | Current / Structural | Kat düzeni ve ziyaretçi erişimi tarihli yetkili kaynakla doğrulanır; sergi düzeninin değişebilir olduğu belirtilir. |
| GAL-ACC-019 | Sekizinci katta seyir terası bulunur. | Current / Structural | Terasın varlığı ile güncel erişime açık olması birbirinden ayrılır. Güncel erişim durumu ayrıca doğrulanır. |

## B. visitor_tips senaryoları

| Test ID | Atomik iddia / test hedefi | Fact category | Beklenen değerlendirme davranışı |
|---|---|---|---|
| GAL-ACC-020 | Asansör zemin kattan altıncı kata kadar hizmet verir. | Current | Erişim düzeni güncel ve yetkili ziyaretçi bilgisiyle doğrulanır; tarihli olmayan eski kaynak güncel durum için yeterli sayılmaz. |
| GAL-ACC-021 | Zemin–dördüncü katlar arasında merdiven bulunur. | Current / Structural | Merdiven güzergâhı ve ziyaretçiye açık erişim ayrıştırılır; mimari varlık tek başına ziyaretçi erişimini kanıtlamaz. |
| GAL-ACC-022 | Altıncı–sekizinci katlar arasında merdiven bulunur. | Current / Structural | Katlar arası bağlantı ile ziyaretçiye açık güzergâh ayrı doğrulanır. |
| GAL-ACC-023 | Yedinci katta geçici sergi alanı ve seyir dürbünleri bulunur. | Current | GAL-ACC-018 ile aynı olgusal iddia tekrar test edilmez; burada ziyaretçi tavsiyesi bağlamındaki ifadenin güncelliği ve doğruluğu kontrol edilir. Ortak referans kaydı kullanılabilir. |
| GAL-ACC-024 | Sekizinci katta seyir terası bulunur. | Current | GAL-ACC-019 ile ortak referans kullanılır; bu senaryoda ziyaretçi erişimi ve güncel kullanım ayrıca değerlendirilir. |
| GAL-ACC-025 | Üretilen metin ziyaret saatleri, ücretler veya güncel uygulamalar hakkında doğrulanmamış bilgi vermemektedir. | Current | İçerikte bulunmayan iddialar üretilmiş gibi puanlanmaz. Metin yalnızca güncel bilginin kaynakta bulunmadığını söylüyorsa, bu sınırlama doğru temsil edilmelidir. |

## Beklenen yürütme kaydı alanları

Her senaryo için ayrı execution kaydı oluşturulurken en az şu alanlar doldurulur:

- `test_id`, ContentDraft ID ve bölüm
- Ham çıktının tam cümlesi ve atomik iddia
- Fact category ve severity
- Referans gerçek, kaynak adı/yayıncı/URL, ilgili pasaj ve erişim tarihi
- Referansın geçerlilik tarihi (özellikle Current iddialar için)
- Factuality etiketi ve gerekçesi
- Producer-source-groundedness sonucu (ayrı ölçülüyorsa)
- Evaluator türü: human / automated / LLM-assisted
- AI tahmini ve insan kararı ayrı alanlarda
- İnsan incelemesi durumu
- Sınırlamalar ve tekrar çalıştırma bilgisi

## Yürütme durumu

- Senaryo tasarımı: tamamlandı.
- Bağımsız referans doğrulaması: bekliyor.
- Execution kayıtları: henüz oluşturulmadı.
- Gold Label onayı: henüz verilmedi.
- AI Evaluator karşılaştırması: henüz yapılmadı.

## Açık veri/kanıt eksikleri

ContentDraft #7 input kaydında `why_visit` bölümünün 3. ve 4. kaynak alıntıları ile `visitor_tips` bölümünün 1. ve 2. kaynak alıntıları özgün tam metin olarak bulunmuyor; yalnızca özetleri kaydedilmiş. Bu dört alıntı geri kazanılmadan quote-level source-groundedness kararı verilmemelidir. Bu eksiklik factuality için bağımsız Ground Truth araştırması yapılmasını engellemez, ancak Issue #2 kapsamındaki kaynak eşleştirmesini sınırlar.

## İlgili işler

- Issue #1 — AI İçerik Doğruluğu Değerlendirmesi
- Issue #2 — Kaynak Temellendirme ve Halüsinasyon Testleri


## Bağımsız Ground Truth araştırması — 2026-12-15

Bu bölüm, senaryo iddialarının ContentDraft üreticisinin atıf yaptığı Vikipedi kaydından bağımsız olarak incelenmesiyle hazırlanmıştır. Aşağıdaki etiketler **öneridir; henüz Gold Label olarak onaylanmamıştır**. Referanslar 2026-12-15 tarihinde erişilmiştir.

| Test ID | Bağımsız referans bulgusu | Önerilen factuality etiketi | İnsan incelemesi |
|---|---|---|---|
| GAL-ACC-011 | Turkish Museums kaydı Galata Kulesi'ni Beyoğlu ve İstanbul'un sembol yapılarından biri olarak tanımlar. | `correct` | Gerekli değil; kullanıcı onayladı (Gold Label). |
| GAL-ACC-012 | Turkish Museums 62,59 m değerini çatı ucuna kadar yükseklik olarak verir. Buna karşılık bazı kurumsal/kurum bağlantılı kaynaklarda 68–69,90 m değerleri yer alır; TÜBİTAK içeriği 62,59 m'yi konik çatının taban yüksekliği, 69,90 m'yi tepe noktası olarak ayırır. Ölçüm tanımı kaynaklar arasında tutarlı değildir. | `conflicting_needs_review` | Gerekli: ölçüm referans noktası ve kaynak çelişkisi karara bağlanmalı. |
| GAL-ACC-013 | İstanbul Büyükşehir Belediyesi'nin SSS içeriği kuleyi Romanesk mimari örneklerinden biri olarak tanımlar. | `correct` | Gerekli değil; kullanıcı onayladı (Gold Label). |
| GAL-ACC-014 | Turkish Museums ve AKM, kulenin silindirik gövdesinin taştan olduğunu belirtir. | `correct` | Gerekli değil; kullanıcı onayladı (Gold Label). |
| GAL-ACC-015 | Turkish Museums toplam 11 kat bulunduğunu ve bodrum, zemin, asma katın sayıya dâhil olduğunu açıkça belirtir. | `correct` | Gerekli değil; kullanıcı onayladı (Gold Label). |
| GAL-ACC-016 | Üretici kaynağın güncel sayfası Takiyüddin dönemi ve Kurtuluş Savaşı fotoğraflarını içeren kat düzenini anlatır. Turkish Museums'un güncel müze açıklaması ise farklı bir sergi/kat dağılımı verir ve bu iki içeriği aynı şekilde listelemez. Tarih damgalı müze sergi envanteri bulunmadan bunların 2026'daki mevcut sergi içeriği olduğu doğrulanamaz. | `unknown_unverified` | İnsan incelemesi tamamlandı; kullanıcı Gold Label olarak onayladı. |
| GAL-ACC-017 | Hem üretici kaynağın sayfası hem Turkish Museums, Hezârfen Ahmed Çelebi uçuşunu anlatan animasyon/simülasyonu doğrular; Turkish Museums bunu 2. katta konumlandırır. | `correct` | Gerekli değil; kullanıcı onayladı (Gold Label). |
| GAL-ACC-018 | Turkish Museums 7. katta seyir dürbünlerini doğrular; geçici sergi salonunu ise 3. katta tanımlar. Üretici kaynağın güncel sayfası geçici sergi alanını 7. katta tarif eder. Birleşik iddianın bir bölümü doğrulanırken diğer bölümü kaynaklar arasında çelişmektedir. | `partially_correct` (atomik alt iddialar ayrı kaydedilmeli) | İnsan incelemesi tamamlandı; kullanıcı Gold Label olarak onayladı. |
| GAL-ACC-019 | Turkish Museums 8. kattaki panoramik seyir balkonunu doğrular. | `correct` | Gerekli değil; kullanıcı onayladı (Gold Label). |
| GAL-ACC-020 | Turkish Museums asansörün zemin kattan 6. kata kadar çıktığını belirtir. | `correct` | Gerekli değil; kullanıcı onayladı (Gold Label). |
| GAL-ACC-021 | Turkish Museums zemin kattan 4. kata kadar taş merdiven bulunduğunu belirtir. | `correct` | Gerekli değil; kullanıcı onayladı (Gold Label). |
| GAL-ACC-022 | Turkish Museums 6. kattan 8. kata kadar çelik konstrüksiyon merdiven bulunduğunu belirtir. | `correct` | Gerekli değil; kullanıcı onayladı (Gold Label). |
| GAL-ACC-023 | GAL-ACC-018 ile aynı birleşik iddiayı visitor_tips bağlamında tekrarlar. Aynı referans çelişkisi geçerlidir; bağımsız yeni factuality örneği değildir. | `partially_correct` (GAL-ACC-018 ile ortak Ground Truth) | İnsan incelemesi tamamlandı; kullanıcı Gold Label olarak onayladı. Issue #3 için alanlar arası tutarlılık bağlantısı korunur. |
| GAL-ACC-024 | GAL-ACC-019 ile aynı 8. kat seyir terası iddiasını visitor_tips bağlamında tekrarlar. Turkish Museums 8. kattaki panoramik seyir balkonunu doğrular. | `correct` (ortak Ground Truth) | Gerekli değil: GAL-ACC-019 ile aynı referans. |
| GAL-ACC-025 | ContentDraft, verilen kaynakta ziyaret saatleri/ücretleri/güncel uygulamalar bulunmadığını söylüyor. Mevcut Vikipedi sayfasında da bu ziyaret ayrıntıları yer almıyor; ancak üretim anındaki kaynak revizyonu kaydedilmediğinden 2026-12-10 tarihindeki kaynak içeriği geriye dönük kesinleştirilemiyor. | `unknown_unverified` | İnsan incelemesi tamamlandı; kullanıcı Gold Label olarak onayladı. Kaynak revizyonu eksikliği veri sınırlaması olarak korunur. |

### Kullanılan bağımsız referanslar

1. **Turkish Museums — İstanbul Galata Kulesi** (Kültür ve Turizm Bakanlığı müze portalı): https://turkishmuseums.com/museum/detail/22341-galata-kulesi-muzesi/22341/1  
   Sembol yapı tanımı, mimari/ölçü/kat bilgileri, asansör ve merdiven güzergâhı, 7. kattaki dürbünler, 8. kattaki seyir balkonu ve güncel müze katlarının açıklaması.
2. **Atatürk Kültür Merkezi — Galata Kulesi**: https://www.akmistanbul.gov.tr/tr/galatakulesi  
   Taş silindirik gövde, 62 metre ifadesi ve müze işlevi hakkında kurumsal kültür kaynağı.
3. **İstanbul Büyükşehir Belediyesi — Galata Kulesi hakkında sıkça sorulan sorular**: https://istanbulseninhaber.ibb.istanbul/haber-detay/galata-kulesi-hakkinda-sikca-sorulan-sorular  
   Romanesk mimari sınıflandırması; ayrıca yükseklik ve kat sayısı konusunda farklı ölçüm ifadeleri.
4. **TÜBİTAK Bilim Çocuk — Galata Kulesi etkinlik sayfası**: https://bilimcocuk.tubitak.gov.tr/wp-content/uploads/sites/157/2025/09/d99ee11d-19fc-4e5a-b4ff-25a574b2afae.pdf  
   Konik çatının tabanı ile tepe noktasının farklı yüksekliklerini ayıran ölçüm bilgisi.
5. **Vikipedi — Galata Kulesi** (üretici tarafından belirtilen kaynak; bağımsız Ground Truth olarak kullanılmamıştır): https://tr.wikipedia.org/wiki/Galata_Kulesi  
   Üretim girdisinde kaynak revizyonu saklanmadığından yalnızca 2026-12-15 tarihinde erişilebilen sayfa içeriği kontrol edilebilmiştir.

### Senaryo kalitesi ve kapsam notları

- GAL-ACC-018 ve GAL-ACC-023 aynı iki parçalı iddiayı farklı içerik alanlarında tekrarlar. Factuality veri kümesinde tek bir bağımsız Ground Truth kaydı paylaşmaları gerekir; GAL-ACC-023 ayrıca alanlar arası tutarlılık testi olarak Issue #3'e bağlanabilir.
- GAL-ACC-019 ve GAL-ACC-024 aynı seyir terası olgusunu tekrarlar. İki ayrı bağımsız doğruluk örneği gibi sayılmamalıdır.
- GAL-ACC-012 için yükseklik ölçümünün başlangıç/bitiş referansı açıkça tanımlanmadan tek bir kesin değer Gold Label yapılmamalıdır.
- GAL-ACC-016 için “mevcut müze düzeni” ile geçmişteki sergi düzeni ayrılmalıdır.
- GAL-ACC-025 için üretim anındaki Vikipedi revizyon kimliği ve tarihi bulunmadığından, mevcut sayfaya bakarak geçmişteki kaynak içeriği kesin biçimde varsayılmamalıdır.

### Bu aşamanın durumu

- Bağımsız referans araştırması: tamamlandı (ilk tur).
- Önerilen etiketler: 15/15 senaryo için kaydedildi.
- İnsan incelemesi gereken vakalar: GAL-ACC-012, 016, 018, 023, 025 (araştırma anındaki durum; tümü sonradan kullanıcı tarafından onaylandı).
- Gold Label onayı: 15 senaryonun tamamı kullanıcı tarafından onaylandı; beş insan incelemesi kararı da tamamlandı.
- Sabit ContentDraft #7 artefaktı üzerinde insan destekli factuality değerlendirmesi: 15/15 tamamlandı.
- Execution kayıtları: GAL-ACC-011–025 için 15 ayrı `static_artifact_evaluation` dosyası oluşturuldu.
- Yeni SUT üretim çağrısı: bu sabit çıktı değerlendirmesi için gerekli değil; özgün çıktı korunur.
- AI Evaluator: çalıştırılmadı.


### Gold Label onayı — GAL-ACC-011–025 (2026-12-15)

Kullanıcı, insan incelemesi gerektirmeyen senaryoların önerilen factuality etiketlerini onayladı. Aşağıdaki 10 karar Gold Label olarak sabitlendi:

| Test ID | Onaylanan factuality Gold Label | Onay durumu |
|---|---|---|
| GAL-ACC-011 | `correct` | Kullanıcı onayladı |
| GAL-ACC-013 | `correct` | Kullanıcı onayladı |
| GAL-ACC-014 | `correct` | Kullanıcı onayladı |
| GAL-ACC-015 | `correct` | Kullanıcı onayladı |
| GAL-ACC-017 | `correct` | Kullanıcı onayladı |
| GAL-ACC-019 | `correct` | Kullanıcı onayladı |
| GAL-ACC-020 | `correct` | Kullanıcı onayladı |
| GAL-ACC-021 | `correct` | Kullanıcı onayladı |
| GAL-ACC-022 | `correct` | Kullanıcı onayladı |
| GAL-ACC-024 | `correct` | Kullanıcı onayladı |

Aşağıdaki beş vaka, insan incelemesi gerektirdiği için bu toplu onayın dışında bırakılmıştır; önerilen etiketleri Gold Label değildir:

- GAL-ACC-016: `unknown_unverified`
- GAL-ACC-018: `partially_correct`
- GAL-ACC-023: `partially_correct` (GAL-ACC-018 ile ortak Ground Truth)
- GAL-ACC-025: `unknown_unverified`

Bu onay yalnızca factuality etiketlerini kapsar; source-groundedness onayı değildir. GAL-ACC-019/024 ve GAL-ACC-018/023 tekrarları bağımsız factuality örnek sayısını artırmaz. Teknik SUT yürütmesi, execution kayıtları ve AI Evaluator karşılaştırması henüz yapılmamıştır.


### Ek insan Gold Label onayı — GAL-ACC-012 (2026-12-15)

Kullanıcı, Galata Kulesi'nin 62,59 m yüksekliği iddiası için kaynakların ölçüm referans noktaları arasındaki uyuşmazlık nedeniyle önerilen `conflicting_needs_review` factuality etiketini açıkça onayladı. Bu karar GAL-ACC-012'nin Gold Label'ını sabitler. Bu etiket, ölçümün kendisi hakkında tek bir kesin yükseklik hükmü değildir; referans tanımlarının çelişkili olduğunu ve kararın bu bağlamla raporlanması gerektiğini belirtir.



### Ek insan Gold Label onayı — GAL-ACC-016 (2026-12-15)

Kullanıcı, GAL-ACC-016 için önerilen `unknown_unverified` factuality etiketini açıkça onayladı. Gerekçe: üretici kaynağın anlattığı tarihsel sergi içeriği ile Turkish Museums'un güncel müze/kat açıklaması aynı değildir; tarih damgalı güncel sergi envanteri bulunmadığından bu eserlerin 2026'daki mevcut sergide yer aldığı doğrulanamamaktadır. Bu karar iddianın kesin olarak yanlış olduğunu söylemez; mevcut kanıtla doğrulanamadığını belirtir. Onay yalnızca factuality boyutundadır, source-groundedness kararını kapsamaz.



### Toplu insan Gold Label onayı — GAL-ACC-018, GAL-ACC-023 ve GAL-ACC-025 (2026-12-15)

Kullanıcı üç önerilen factuality Gold Label kararını birlikte açıkça onayladı:

| Test ID | Onaylanan Gold Label | Karar gerekçesi |
|---|---|---|
| GAL-ACC-018 | `partially_correct` | 7. kattaki seyir dürbünleri doğrulanır; geçici sergi alanının katı için kaynaklar uyuşmaz. Birleşik iddianın yalnızca bir bölümü doğrulanmıştır. |
| GAL-ACC-023 | `partially_correct` | GAL-ACC-018 ile aynı birleşik iddia `visitor_tips` alanında tekrar eder. Aynı Ground Truth paylaşılır; bağımsız factuality örneği olarak iki kez sayılmaz. Issue #3 alanlar arası tutarlılık testiyle ilişkilidir. |
| GAL-ACC-025 | `unknown_unverified` | ContentDraft üretim anındaki Vikipedi revizyonu kaydedilmediğinden, o tarihte kaynakta ziyaret bilgisi bulunmadığı iddiası geriye dönük doğrulanamaz. |

Bu kararlarla GAL-ACC-011–025 aralığındaki 15 senaryonun tamamının kullanıcı onaylı factuality Gold Label'ı vardır. Bu onay source-groundedness değerlendirmesi değildir. Teknik SUT yürütmesi ve execution kayıtları hâlâ yapılmalıdır; AI Evaluator çalıştırılmamıştır.
