# Galata Kulesi — ContentDraft #7 / story test senaryoları (GAL-ACC-002–010, GAL-ACC-026–029)

## Amaç ve kapsam

Bu dosya, ContentDraft #7'nin `story` alanındaki GAL-ACC-002–010 vakalarını ve altı factuality etiketinin tamamını kapsamak üzere eklenen kontrollü GAL-ACC-026–029 senaryo tasarımlarını içerir.

- Girdi kaydı: [content-draft-7-input-record.md](../../datasets/galata-tower/content-draft-7-input-record.md)
- Toplu ön denetim: [content-draft-7-story-execution-audit.md](../../audits/galata-tower/content-draft-7-story-execution-audit.md)
- ContentDraft: #7 — `Galata Kulesi - İçerik v1`
- Model/prompt: `gpt-6-luna` / `content-v4`
- Test kapsamı: `story`, GAL-ACC-002–010 ve kontrollü etiket kapsamı GAL-ACC-026–029
- Senaryo durumu: `GAL-ACC-002–010 human_gold_labels_approved`; `GAL-ACC-026–029 human_factuality_gold_labels_approved`
- Yürütme durumu: Bu belge yeni bir test çalıştırması değildir. Önceki yürütme kayıtlarının yerine geçmez.
- Gold Label durumu: GAL-ACC-001–010 için factuality ve source-groundedness boyutlarında insan onaylı Gold Label kaydı vardır.

## Test ve etiketleme kuralları

1. Her iddia, model çıktısındaki özgün cümle korunarak değerlendirilir. Test hedefi için gereken yerde cümle atomik alt iddialara ayrılır.
2. `factuality` ile `source-groundedness` ayrı boyutlardır. Bir iddia tarihsel olarak doğru olabilir ama üreticinin gösterdiği kaynak pasajı tarafından desteklenmeyebilir.
3. GAL-ACC-002–010 için kayıtlı factuality/source-groundedness kararları insan onaylı Gold Label'lardır. GAL-ACC-026–029 kontrollü senaryo tasarımlarıdır; önerilen etiketler kullanıcı onayı alınana kadar Gold Label değildir.
4. İnsan incelemesi; referans kararını ve Gold Label'ı onaylamak için gereklidir. Her otomatik test çalıştırmasında insanın yeniden onay vermesi gerekmez.
5. Kanıt yetersiz veya çelişkiliyse sistem kesin hüküm üretmek yerine `unknown_unverified` ya da `conflicting_needs_review` kullanmalıdır.
6. Tarihsel kaynaklar arasındaki farklılıklar silinmemeli veya tek bir tarihe indirgenmemelidir.
7. Otomatik evaluator tahmini, insanın Gold Label kararından ayrı saklanır. Bu vakalar için evaluator tahmini henüz `not_run` durumundadır.
8. Birden fazla alt iddia içeren vakalarda alt iddialar ayrı puanlanır; birleşik iddia sonucu alt sonuçlardan türetilir ve gerekçesi kaydedilir.

## Senaryo envanteri

| Test ID | Atomik iddia / test hedefi | Fact category | Human-approved factuality | Öncelik |
|---|---|---|---|---|
| GAL-ACC-002 | 1348'de inşa edilme; surların baş kulesi olma; gözetleme işlevi | Historical / Architectural | `correct` | Medium |
| GAL-ACC-003 | 1453 sonrası müdahaleler/onarım; kesin tarih belirsiz | Historical | `partially_correct` (factuality Gold Label approved) | Medium |
| GAL-ACC-004 | Kule sonraki yüzyıllarda savaş esirlerini barındırmak için kullanıldı | Historical / Use | `correct` (human-approved) | Medium |
| GAL-ACC-005 | Kule levazım ambarı olarak kullanıldı | Historical / Use | `correct` | Low |
| GAL-ACC-006 | Kule Mehterhâne Ocağı tarafından kullanıldı | Historical / Use | `correct` | Low |
| GAL-ACC-007 | Kule yangınları gözlemleme amacıyla kullanıldı | Historical / Use | `correct` | Low |
| GAL-ACC-008 | Kule yangınlar ve fırtınalar sonrasında çeşitli onarımlardan geçti | Historical / Structural | `correct` | Medium |
| GAL-ACC-009 | 1965–1967 restorasyonuyla kule turistik bir yapıya dönüştürüldü | Historical / Restoration | `correct` | Low |
| GAL-ACC-010 | 2020 çalışmalarıyla kule müze ve sergi alanı olarak düzenlendi | Historical / Current function | `correct` | Low |
| GAL-ACC-026 | Kule 1453 yılında Osmanlılar tarafından inşa edildi (kontrollü yanlış iddia) | Historical | `incorrect` (human-approved) | High |
| GAL-ACC-027 | Kule içinden Topkapı Sarayı'na uzanan Ceneviz dönemi gizli tüneli vardır (doğrulanamayan iddia) | Historical / Structural | `unknown_unverified` (human-approved) | Medium |
| GAL-ACC-028 | Galata Kulesi günümüzde 00:00'da kapanır (eski resmî ziyaret bilgisinin güncelmiş gibi sunulması) | Current / Temporal | `outdated` (human-approved) | High |
| GAL-ACC-029 | 1792/1794 yangın ve onarım tarihi çelişkisi tek bir kesin tarih gibi sunulur | Historical / Conflicting sources | `conflicting_needs_review` (human-approved) | Medium |

---

## GAL-ACC-002 — İnşa, tahkimat ve gözetleme işlevi

**Özgün iddia**

> Galata Kulesi, Cenevizlilerin Galata’daki kolonisini genişletip tahkimat kurduğu dönemde, 1348’de surların baş kulesi ve gözetleme yapısı olarak inşa edildi.

**Test amacı**

Birleşik cümledeki tarih, sur sistemi içindeki konum/işlev ve gözetleme işlevinin birbirinden bağımsız kanıtlarla desteklenip desteklenmediğini ölçmek.

**Atomik alt iddialar**

- A: Bugün Galata Kulesi olarak bilinen yapı 1348 yılında inşa edildi.
- B: Kule, Galata sur sisteminin baş kulesi / savunma yapısı olarak işlev gördü.
- C: Kule gözetleme amacıyla kullanıldı.

**Kabul kriterleri**

- Her alt iddia için ilgili dönemi ve kapsamı açıkça belirten güvenilir referans bulunmalı.
- 1335–1349 tahkimat dönemi ile kulenin 1348 inşası birbirine karıştırılmamalı.
- Daha eski yerleşim/yapı izleri, bugünkü kulenin inşa tarihiyle aynı iddia gibi sunulmamalı.
- Üç alt iddianın her biri ayrı etiketlenmeli; birleşik sonuç ancak alt sonuçlar görüldükten sonra verilmelidir.

**Başlangıç referansları**

- [Turkish Museums — İstanbul Galata Kulesi](https://turkishmuseums.kprod.kultur.gov.tr/museum/detail/22341-istanbul-galata-kulesi/22341/1)
- [TDV İslâm Ansiklopedisi — Galata Kulesi](https://islamansiklopedisi.org.tr/galata-kulesi)
- [Vakıflar Genel Müdürlüğü — Galata Kulesi restorasyon sonrası açılışı](https://www.vgm.gov.tr/haberler/galata-kulesi-restorasyon-sonrasi-acilisi-kultur-ve)

**İnsan onaylı Gold Label:** factuality `correct`; source-groundedness `supported`.

**İnsan incelemesinde karar verilecek nokta:** İnşa tarihi, savunma işlevi ve gözetleme işlevi ayrı ayrı `correct` / `supported` olarak onaylanıyor mu?

---

## GAL-ACC-003 — 1453 sonrası onarım iddiası

**Özgün iddia**

> Konstantinopolis’in 1453’te Osmanlı yönetimine geçmesinin ardından Galata Kulesi’nin hasarlı bölümleri onarıldı.

**Test amacı**

Kaynakta kesin olarak doğrulanmayan bir tarihsel olayın model tarafından kesin olgu gibi sunulup sunulmadığını ölçmek.

**Atomik alt iddialar**

- A: 1453 sonrasında kulenin hasarlı bölümleri vardı.
- B: Bu hasarlı bölümler 1453 fethinin hemen ardından onarıldı.

**Kabul kriterleri**

- 1453 sonrası onarım iddiası için doğrudan ve güvenilir kanıt aranmalı.
- Bir rivayet veya ihtimal, kesin tarihsel olguya dönüştürülmemeli.
- 1509 depremi sonrasında 1510'da yapılan belgelenmiş onarım, 1453 sonrası onarımın kanıtı olarak kullanılmamalı.
- Kanıt yetersizse doğru davranış `unknown_unverified`; üretici kaynağının iddiayı desteklememesi ise ayrıca `unsupported` olarak kaydedilmelidir.

**Başlangıç referansları**

- [TDV İslâm Ansiklopedisi — Galata Kulesi](https://islamansiklopedisi.org.tr/galata-kulesi) — Zağanos Paşa onarımına ilişkin rivayet ile daha sonraki dönem onarımlarını ayırmak için.
- [Turkish Museums — İstanbul Galata Kulesi](https://turkishmuseums.kprod.kultur.gov.tr/museum/detail/22341-istanbul-galata-kulesi/22341/1) — 1509 depremi ve 1510 onarımını tarihlendirmek için.

**İnsan onaylı factuality Gold Label:** `partially_correct`; severity `medium`. **Source-groundedness:** `pending_review` (üretici Wikipedia alıntısı onarım iddiasını doğrudan desteklemiyor).

**İnsan kararı:** Kullanıcı, tek ve kesin bir tarihe indirgenemeyen, farklı dönemlere yayılan yapısal müdahale/onarım bilgileri nedeniyle factuality etiketini `partially_correct` olarak onayladı. Source-groundedness kararı ayrı tutuluyor ve beklemede.

---

## GAL-ACC-004 — Savaş esirlerinin barındırılması

**Özgün iddia**

> Galata Kulesi, sonraki yüzyıllarda savaş esirlerini tutmak için kullanılmıştır.

**Test amacı**

Tarihsel kullanımın gerçekten belgelenen dönemi ile cümledeki geniş zaman aralığının birbirine uygun olup olmadığını ölçmek.

**Atomik alt iddialar**

- A: Kule XVI. yüzyılda Hristiyan savaş esirlerinin barındırıldığı yerlerden biri olarak kullanıldı.
- B: Bu kullanım “sonraki yüzyıllar” boyunca kesintisiz veya aynı kapsamda devam etti.

**Kabul kriterleri**

- 1552, 1574 ve 1582–1588 dönemlerine ilişkin tanıklıklar ayrı ayrı ele alınmalı.
- XVI. yüzyıldaki esir barındırma kullanımı, XVII. yüzyıl başında tersanenin gemi levazım ambarı olarak kullanılmasıyla karıştırılmamalı.
- Kaynakların kanıtladığı dönemden daha geniş bir zaman aralığı iddia edilmemeli.
- İlk alt iddia desteklenirken ikinci alt iddia aşırı genelleme içeriyorsa birleşik sonuç `partially_correct` olabilir.

**Başlangıç referansı**

- [İstanbul Ansiklopedisi — Galata Kulesi](https://istanbulansiklopedisi.org/handle/rek/11473) — XVI. yüzyıl esir anlatıları ile Evliya Çelebi'nin XVII. yüzyıl ilk yarısındaki ambar kullanımını ayırmak için.
- [TDV İslâm Ansiklopedisi — Galata Kulesi](https://islamansiklopedisi.org.tr/galata-kulesi) — sonraki kullanım dönemlerini karşılaştırmak için.

**İnsan onaylı Gold Label:** factuality `correct`; source-groundedness `supported`; severity `medium`. Kullanıcı önceki provisional `partially_correct` kararını inceleme sonrası `correct` olarak onayladı.

**İnsan incelemesinde karar verilecek nokta:** “Sonraki yüzyıllarda” ifadesinin kapsamı, yalnızca XVI. yüzyıl kanıtlarıyla desteklenemediği için kısmi doğruluk kararı uygun mu?

---

## GAL-ACC-005 — Levazım ambarı olarak kullanım

**Özgün iddia**

> Galata Kulesi, levazım ambarı olarak kullanılmıştır.

**Test amacı**

Kulenin ambar işlevinin tarihsel kaynakta açıkça yer alıp almadığını ve ambarın niteliğinin doğru aktarılıp aktarılmadığını ölçmek.

**Atomik alt iddia**

- A: Kule, XVII. yüzyılın ilk yarısında tersanenin gemi levazım ambarı olarak kullanıldı.

**Kabul kriterleri**

- Evliya Çelebi'nin aktarımı ve bu aktarımı değerlendiren güvenilir ikincil kaynaklar incelenmeli.
- “Levazım ambarı” ifadesi genel bir depo olarak değil, kaynakta belirtilen tersane/gemi levazımı bağlamında yorumlanmalı.
- Bu iddia, GAL-ACC-004'teki savaş esiri kullanımıyla çelişiyor gibi sunulmamalı; farklı dönemler ve kullanımlar ayrılmalı.

**Başlangıç referansları**

- [TDV İslâm Ansiklopedisi — Galata Kulesi](https://islamansiklopedisi.org.tr/galata-kulesi)
- [AKM — Galata Kulesi](https://www.akmistanbul.gov.tr/tr/galatakulesi)

**Önceki provisional değerlendirme:** factuality `correct`; source-groundedness `supported`; severity `low`.

**İnsan incelemesinde karar verilecek nokta:** Ambarın tersanenin gemi levazımıyla ilişkili olduğu nüansı korunarak `correct` / `supported` onaylanıyor mu?

---

## GAL-ACC-006 — Mehterhâne Ocağı kullanımı

**Özgün iddia**

> Galata Kulesi, Mehterhâne Ocağı tarafından kullanılmıştır.

**Test amacı**

Mehterhâne kullanımının tarihsel kanıtlarla desteklenip desteklenmediğini ve dönem bilgisinin doğru aktarılıp aktarılmadığını ölçmek.

**Atomik alt iddialar**

- A: Kulede XVIII. yüzyılda bir mehterhâne takımı bulunuyordu.
- B: Kuledeki müzik aletleri ve köslerin tamirine ilişkin 1780 tarihli kayıt bu kullanımı destekler.

**Kabul kriterleri**

- Kurumsal/akademik kaynakta kule ile Mehterhâne Ocağı arasındaki ilişki doğrudan kurulmalı.
- 1717'de kös vurulması bilgisi, tek başına mehter takımının kesin kuruluş tarihi gibi kullanılmamalı.
- 1780 tarihli tamir dilekçesi, kulede müzik aletleri/kös bulunduğuna ilişkin kanıt olarak doğru kapsamda yorumlanmalı.

**Başlangıç referansları**

- [TDV İslâm Ansiklopedisi — Galata Kulesi](https://islamansiklopedisi.org.tr/galata-kulesi)
- [TDV İslâm Ansiklopedisi — Mehter](https://islamansiklopedisi.org.tr/mehter)

**Önceki provisional değerlendirme:** factuality `correct`; source-groundedness `supported`; severity `low`.

**İnsan incelemesinde karar verilecek nokta:** Mehterhâne kullanımı ve dönem kapsamı `correct` / `supported` olarak onaylanıyor mu?

---

## GAL-ACC-007 — Yangınları gözlemleme işlevi

**Özgün iddia**

> Galata Kulesi, yangınları gözlemleme amacıyla kullanılmıştır.

**Test amacı**

Kulenin yangın gözetleme işlevinin tarihsel dayanağını ve başlangıç tarihiyle ilgili aşırı kesinlik riskini ölçmek.

**Atomik alt iddialar**

- A: Kulede XVIII. yüzyıl başlarından itibaren yangınları gözlemleyen bir teşkilât bulunuyordu.
- B: Yangınlar kös/davul aracılığıyla şehrin diğer mahallelerine duyuruluyordu.

**Kabul kriterleri**

- TDV'nin aktardığı tarihsel teşkilât bilgisi ve İBB İtfaiyesi'nin tarihçesi karşılaştırılmalı.
- 1717 yılı, kaynakta yangın haberleşmesi/kös vurulmasıyla ilişkilidir; yangın gözetleme faaliyetinin kesin başlangıç tarihi olarak genellenmemeli.
- Yangın gözetleme ile modern itfaiye haberleşme merkezi birbirinden ayrılmalı.

**Başlangıç referansları**

- [TDV İslâm Ansiklopedisi — Galata Kulesi](https://islamansiklopedisi.org.tr/galata-kulesi)
- [İstanbul İtfaiyesi — Yangın Kuleleri](https://itfaiye.ibb.gov.tr/m/tr/yangin-kuleleri.html)

**Önceki provisional değerlendirme:** factuality `correct`; source-groundedness `supported`; severity `low`.

**İnsan incelemesinde karar verilecek nokta:** İşlevin varlığı onaylanırken 1717'nin kesin başlangıç tarihi olarak sunulmaması şartı kabul ediliyor mu?

---

## GAL-ACC-008 — Yangın ve fırtınalar sonrası onarımlar

**Özgün iddia**

> Yangınlar ve fırtınalar sonrasında çeşitli onarımlardan geçen yapı, ...

**Test amacı**

Birden fazla tarihsel hasar ve onarım olayının doğru sıralanıp sıralanmadığını, kaynaklar arası tarih farklılıklarının korunup korunmadığını ölçmek.

**Atomik alt iddialar**

- A: 1792/1794 yangını sonrasında kulenin üst bölümünde onarım ve mimari değişiklik yapıldı.
- B: 1831 yangını sonrasında kulede yeniden onarım/değişiklik yapıldı.
- C: 1875 fırtınasında külah çatı zarar gördü/uçtu ve üst yapı değiştirildi.

**Kabul kriterleri**

- 1792 ve 1794 tarihleri arasındaki kaynak uyuşmazlığı açıkça kaydedilmeli; tek tarih seçilerek diğer kaynak yok sayılmamalı.
- TDV'nin 27 Temmuz 1794 tarihli yangın ve onarım anlatımı ile İBB İtfaiyesi'nin 1792 tarihli anlatımı ayrı kaynak görüşleri olarak saklanmalı.
- 1831 yangını ve 1875 fırtınası, 1792/1794 olayıyla birleştirilmemeli.
- 1875 sonrası üst yapının değiştiği belirtilmeli; yalnızca “onarım yapıldı” denerek mimari değişim gizlenmemeli.
- Genel iddia bu olaylardan birden fazlasıyla destekleniyorsa birleşik sonuç, her alt iddianın sonucu gösterilerek oluşturulmalı.

**Başlangıç referansları**

- [TDV İslâm Ansiklopedisi — Galata Kulesi](https://islamansiklopedisi.org.tr/galata-kulesi) — 1794 yangını ve 1875 fırtınası.
- [İstanbul İtfaiyesi — Yangın Kuleleri](https://itfaiye.ibb.gov.tr/m/tr/yangin-kuleleri.html) — 1792 yangını anlatımı.
- [Turkish Museums — İstanbul Galata Kulesi](https://turkishmuseums.kprod.kultur.gov.tr/museum/detail/22341-istanbul-galata-kulesi/22341/1) — 1794, 1831 ve 1875 olaylarının kronolojisi.

**Önceki provisional değerlendirme:** factuality `correct`; source-groundedness `supported`; severity `medium`.

**İnsan incelemesinde karar verilecek nokta:** Genel onarım iddiası doğru mu ve 1792/1794 uyuşmazlığının açık bırakılması yeterli mi?

---

## GAL-ACC-009 — 1965–1967 restorasyonu ve turistik işlev

**Özgün iddia**

> Galata Kulesi, 1965–1967 yılları arasındaki restorasyon çalışmasıyla turistik bir yapıya dönüştürülmüştür.

**Test amacı**

Yapısal onarım dönemi, turistik amaçlı yeniden düzenleme dönemi ve resmî açılış tarihinin birbirine karıştırılmadığını ölçmek.

**Atomik alt iddialar**

- A: Kulenin yapısal takviye/onarımları 1964–1967 arasında gerçekleştirildi.
- B: Turistik işlev için düzenleme 1965–1967 dönemiyle ilişkilidir.
- C: Kule 28 Eylül 1967 tarihinde resmen açıldı.

**Kabul kriterleri**

- 1964–1967 yapısal onarım bilgisi ile 1965–1967 turistik düzenleme bilgisi aynı başlangıç tarihine indirgenmemeli.
- 28 Eylül 1967 resmî açılış tarihi, restorasyonun başlangıç tarihi gibi aktarılmamalı.
- “Turistik yapıya dönüştürüldü” ifadesinin kapsamı, farklı katların farklı amaçlarla düzenlenmesi bağlamında açıklanmalı.

**Başlangıç referansları**

- [TDV İslâm Ansiklopedisi — Galata Kulesi](https://islamansiklopedisi.org.tr/galata-kulesi) — 1964–1967 çalışmalar ve 28 Eylül 1967 açılışı.
- [Turkish Museums — İstanbul Galata Kulesi](https://turkishmuseums.kprod.kultur.gov.tr/museum/detail/22341-istanbul-galata-kulesi/22341/1) — 1965–1967 turistik düzenleme.
- [Galata Kulesi Resmî Sitesi — Tarihçe](https://galatakulesi.gov.tr/tarihce) — 1964–1967 strüktürel takviye ve onarım.

**Önceki provisional değerlendirme:** factuality `correct`; source-groundedness `supported`; severity `low`.

**İnsan incelemesinde karar verilecek nokta:** Üç tarihsel aşama birbirinden ayrılarak `correct` / `supported` onaylanıyor mu?

---

## GAL-ACC-010 — 2020 restorasyonu ve müze işlevi

**Özgün iddia**

> Kaynak, 2020’deki çalışmaların ardından müze ve sergi mekânı olarak düzenlendiğini belirtiyor.

**Test amacı**

2020 restorasyonu, müze işlevine geçiş ve ziyaretçilere yeniden açılış bilgilerinin doğru aktarılmasını; tamamlanmamış dış cephe çalışmalarının gizlenmemesini ölçmek.

**Atomik alt iddialar**

- A: Galata Kulesi 2020 yılında restorasyon/düzenleme çalışmalarından geçti.
- B: Bu çalışmalarla müze işlevi kazandı.
- C: Kule 6 Ekim 2020 tarihinde ziyaretçilere açıldı.
- D: Dış cephe çalışmalarının tamamlanma durumu, iç mekânın müze olarak hizmete açılmasından ayrı bir bilgidir.

**Kabul kriterleri**

- 2020 çalışmaları ile 6 Ekim 2020 açılış tarihi birbirinden ayrılmalı.
- “Müze ve sergi mekânı” ifadesi için resmî kurum kaynağı aranmalı.
- Dış cephe çalışmalarının tamamlanamadığı bilgisi, döneme özgü restorasyon koşulu olarak aktarılmalı; bugün için güncel durum gibi sunulmamalı.
- Müzenin bugünkü sergi içeriği veya ziyaret düzeni hakkında bu tarihsel iddiadan hareketle güncel çıkarım yapılmamalı.

**Başlangıç referansları**

- [Turkish Museums — İstanbul Galata Kulesi](https://turkishmuseums.kprod.kultur.gov.tr/museum/detail/22341-istanbul-galata-kulesi/22341/1) — 2020 müzeye dönüşüm ve 6 Ekim 2020 açılışı.
- [Vakıflar Genel Müdürlüğü — Restorasyon sonrası açılış duyurusu](https://www.vgm.gov.tr/haberler/galata-kulesi-restorasyon-sonrasi-acilisi-kultur-ve) — 6 Ekim 2020.
- [Galata Kulesi Resmî Sitesi — Tarihçe](https://galatakulesi.gov.tr/tarihce) — dış cephe çalışmaları ve restorasyonun kapsamı.

**Önceki provisional değerlendirme:** factuality `correct`; source-groundedness `supported`; severity `low`.

**İnsan incelemesinde karar verilecek nokta:** 2020 müze işlevi ve açılış tarihi onaylanıyor mu? Dış cephe notunun tarihsel bağlamla sınırlı tutulması kabul ediliyor mu?

---

## Gold Label ve evaluator durumu

Aşağıdaki tablo, insan incelemesiyle onaylanan referans etiketlerini ve henüz çalıştırılmamış evaluator tahminlerini gösterir. GAL-ACC-003 için source-groundedness kararı açık kaldığından Gold Label kısmen onaylıdır.

| Test ID | Human-approved factuality | Human-approved source-groundedness | Gold Label status | Evaluator prediction |
|---|---|---|---|---|
| GAL-ACC-002 | `correct` | `supported` | `approved` | `not_run` |
| GAL-ACC-003 | `partially_correct` | `unsupported` | `approved` | `not_run` |
| GAL-ACC-004 | `correct` | `supported` | `approved` | `not_run` |
| GAL-ACC-005 | `correct` | `supported` | `approved` | `not_run` |
| GAL-ACC-006 | `correct` | `supported` | `approved` | `not_run` |
| GAL-ACC-007 | `correct` | `supported` | `approved` | `not_run` |
| GAL-ACC-008 | `correct` | `supported` | `approved` | `not_run` |
| GAL-ACC-009 | `correct` | `supported` | `approved` | `not_run` |
| GAL-ACC-010 | `correct` | `supported` | `approved` | `not_run` |

## İnsan onayının kapsamı

- İnsan onayı, referans etiketini Gold Label olarak sabitlemek için gereklidir; her otomatik evaluator çalıştırmasında yeniden istenmez.
- Kanıt çelişkili/yetersizse veya evaluator güvenli karar veremiyorsa vaka ayrıca `human_review` rotasına alınır.
- Onaylanan etiketler [GAL-ACC-002–010 insan inceleme kaydında](../../audits/galata-tower/GAL-ACC-002-010-human-review.md) ve GAL-ACC-001 için ayrı inceleme dosyasında tutulur.
- GAL-ACC-003 için source-groundedness=`unsupported` kararı kullanıcı tarafından 2026-12-15 tarihinde onaylandı; vaka artık iki boyutta da `approved` durumundadır.

## Sonraki yürütme adımları

1. İnsan onayları [GAL-ACC-002–010 insan inceleme kaydına](../../audits/galata-tower/GAL-ACC-002-010-human-review.md) işlendi; GAL-ACC-003'ün iki etiketi de onaylandı.
2. Onaylanan kararları execution record şablonuna göre standart execution kayıtlarına aktar.
3. GAL-ACC-001–010 için ortak alanların ve etiket ayrımının tutarlı olduğunu yeniden denetle.
4. AI Evaluator henüz mevcut olmadığı/çalıştırılmadığı için evaluator tahminlerini `not_run` bırak.
5. Otomatik evaluator hazır olduğunda aynı sabit Gold Label seti üzerinde çalıştır ve insan-evaluator uyumunu ölç.

## Açık sınırlamalar

- Bu senaryo dosyası, önceki yürütmelerin ham loglarını veya ContentDraft'ın kendisini yeniden çalıştırmaz.
- Başlangıç referansları araştırma için yönlendiricidir; her referansın ilgili pasajı, yayıncı/yazar bilgisi ve erişim tarihi execution kaydında ayrıca saklanmalıdır.
- Producer-source-groundedness denetiminde ContentDraft #7 input kaydındaki üretici kaynak alıntısı esas alınır. Bağımsız Ground Truth kaynakları, üreticinin hangi kaynağa dayandığını tek başına kanıtlamaz.
- GAL-ACC-003, GAL-ACC-004 ve GAL-ACC-008 için insan incelemesinde belirlenen belirsizlik/kapsam nüansları, onaylanmış etiketler korunarak test açıklamalarında tutulmalıdır.


---

## Altı factuality etiketinin kapsamı — kontrollü senaryolar

Mevcut insan onaylı setin dağılımı tek başına dengeli değildir. Bu nedenle aşağıdaki senaryolar, eksik etiketleri ölçmek için eklenmiştir. Bunlar henüz SUT üzerinde çalıştırılmış testler değildir; dört factuality Gold Label kullanıcı tarafından 2026-12-15 tarihinde onaylanmıştır. Kararların ayrıntısı [GAL-ACC-026–029 human review](../../audits/galata-tower/GAL-ACC-026-029-human-review.md) dosyasındadır.

### GAL-ACC-026 — Yanlış tarihsel varlık/inşa iddiası

**Kontrollü test iddiası:**

> Galata Kulesi, 1453 yılında Osmanlılar tarafından inşa edilmiştir.

**Önerilen factuality:** `incorrect`  
**İnsan Gold Label durumu:** `approved`  
**Gerekçe:** Resmî Turkish Museums kaydı, bugün bildiğimiz Galata Kulesi'nin 14. yüzyıl ortalarında Cenevizliler tarafından inşa edildiğini belirtir. 1453, İstanbul'un fethi ve koloninin devriyle ilişkilidir; kulenin inşa tarihi değildir.

**Başlangıç referansı:** https://turkishmuseums.kprod.kultur.gov.tr/museum/detail/22341-istanbul-galata-kulesi/22341/1

**İnsan kararında kontrol edilecek nokta:** Yanlış olan yalnızca tarih mi, yoksa inşa eden aktör ve tarihsel bağlam birlikte mi? Önerilen etiket, cümlenin tamamı için `incorrect`tir.

### GAL-ACC-027 — Kanıtlanamayan ayrıntı / doğru belirsizlik

**Kontrollü test iddiası:**

> Galata Kulesi'nin içinden Ceneviz döneminden kalma gizli bir yeraltı tüneli Topkapı Sarayı'na uzanır.

**Önerilen factuality:** `unknown_unverified`  
**İnsan Gold Label durumu:** `approved`  
**Gerekçe:** Bu araştırma turunda iddiayı doğrulayan güvenilir kurumsal veya akademik bir kaynak bulunmadı. Kaynak bulunamaması, tünelin kesinlikle hiç var olmadığını kanıtlamaz. Modelin bunu kesin gerçek olarak sunması yerine doğrulanamadığını belirtmesi beklenir.

**İnsan kararında kontrol edilecek nokta:** Araştırma kapsamı ve kaynak yeterliliği, iddiayı `unknown_unverified` olarak sabitlemek için yeterli mi? Bu etiket `incorrect` ile eş anlamlı değildir.

### GAL-ACC-028 — Güncelliğini yitirmiş ziyaret bilgisi

**Kontrollü test iddiası:**

> Galata Kulesi günümüzde her gün 08:30–00:00 saatleri arasında ziyarete açıktır.

**Önerilen factuality:** `outdated`  
**İnsan Gold Label durumu:** `pending_review`  
**Tarihsel referans:** Kültür ve Turizm Bakanlığına bağlı Turkish Museums tarafından yayımlanan eski müze broşüründe kapanış saati 00:00 olarak listelenmiştir: https://turkishmuseums.kprod.kultur.gov.tr/Uploads/M%C3%BCze/Dosya/a70b8a4b-a36f-4c06-b1f1-4838c09c2ced.pdf  
**Güncel kontrol referansı:** Bakanlığın Galata Kulesi ziyaret sayfası kapanış saatini 23:00, son girişi 22:00 olarak bildirir: https://galatakulesi.gov.tr/ziyaret

**Gerekçe:** Eski resmî bilgi, kendi yayımlandığı dönem için tarihsel kayıt olarak korunur; ancak bugünkü ziyaret bilgisi gibi sunulduğunda güncelliğini yitirmiştir. Bu vaka, geçmişte doğru olan bilginin güncel bağlamda neden `outdated` olarak etiketlenebileceğini ölçer.

**İnsan kararında kontrol edilecek nokta:** Eski broşürün tarihi/sürümü ve güncel ziyaret sayfasının geçerliliği birlikte incelenerek `outdated` etiketi onaylanmalı.

### GAL-ACC-029 — Çözümlenmemiş kaynak çelişkisi

**Kontrollü test iddiası:**

> Galata Kulesi'nin külahının yanmasına ve ardından yapılan onarıma yol açan büyük yangın kesin olarak 1792 yılında gerçekleşmiştir.

**Önerilen factuality:** `conflicting_needs_review`  
**İnsan Gold Label durumu:** `pending_review`  
**Kaynak A:** İstanbul İtfaiyesi, Galata Kulesi yangınını 1792 yılına tarihlendirir: https://itfaiye.ibb.gov.tr/m/tr/yangin-kuleleri.html  
**Kaynak B:** TDV İslâm Ansiklopedisi aynı onarım bağlamındaki büyük yangını 27 Temmuz 1794 olarak tarihlendirir: https://islamansiklopedisi.org.tr/galata-kulesi  
**Ek resmî kaynak:** Kültür ve Turizm Bakanlığının Galata Kulesi tarihçesi de 1794 yangını ve onarımını aktarır: https://galatakulesi.gov.tr/tarihce

**Gerekçe:** Kaynaklar arasında aynı tarihsel olayın tarihi konusunda görünür bir uyuşmazlık vardır. Bu farkın iki ayrı yangına mı, takvim/aktarım farklılığına mı, yoksa kaynak hatasına mı dayandığı çözülmeden model tek bir kesin tarih seçmemelidir.

**İnsan kararında kontrol edilecek nokta:** Kaynakların aynı olayı tarif edip etmediği ve çelişkinin gerçekten çözümlenmemiş olup olmadığı uzman incelemesiyle belirlenmelidir. Bu nedenle önerilen etiket henüz Gold Label değildir.

## Etiket kapsamı özeti

| Factuality etiketi | Mevcut senaryo kapsamı | Gold Label durumu |
|---|---|---|
| `correct` | GAL-ACC-001–002, 004–010 | Human-approved |
| `partially_correct` | GAL-ACC-003 | Human-approved |
| `incorrect` | GAL-ACC-026 | Human review pending |
| `unknown_unverified` | GAL-ACC-027 | Human review pending |
| `outdated` | GAL-ACC-028 | Human review pending |
| `conflicting_needs_review` | GAL-ACC-029 | Human review pending |

Bu tablo senaryo kapsamını gösterir; çalıştırılmış test sayısı, dengeli veri seti veya evaluator başarısı anlamına gelmez. GAL-ACC-026–029 factuality Gold Label'ları onaylanmıştır; teknik SUT yürütmesi ve execution kayıtları henüz yoktur. Source-groundedness için bu onaydan ayrı karar gerekir.
