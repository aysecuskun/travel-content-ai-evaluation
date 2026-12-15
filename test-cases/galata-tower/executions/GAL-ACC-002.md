## Standartlaştırılmış yürütme üstverisi (şablon v1)

- Yürütme ID: `EXEC-GAL-ACC-002-BASELINE`
- Yürütme hedefi: `static_artifact_evaluation`
- Yürütme modu: `offline` / `manual_review`
- Test edilen artefakt: ContentDraft #7'nin sabitlenmiş özgün çıktısı
- SUT yeniden üretimi gerekli mi: `no`
- Test ID: `GAL-ACC-002`
- Veri kümesi / referans kümesi sürümü: `ContentDraft-7-working-record` (Git commit: `not_recorded`)
- SUT deposu: `aysecuskun/travel-content-ai-agent`
- SUT commit: `not_recorded`
- Ajan: `Content Agent / content generation output`
- ContentDraft / iş akışı ID: `ContentDraft-7 / DiscoveryRun-8`
- Model: `gpt-6-luna`
- Prompt sürümü: `content-v4`
- Çalıştırma tarihi: `not_recorded` (özgün kaynak kayıtta yürütme tarihi bulunmuyor)
- Değerlendirici türü: `human` (manuel araştırma ve insan incelemesi; otomatik değerlendirici çalıştırması değildir)
- Değerlendirici adı/sürümü: `manual_research_review / version not recorded`
- SUT yürütme durumu: `not_recorded` (mevcut kayıt iddia değerlendirmesini belgeler; tekrarlanabilir bir SUT yürütme olayını kanıtlamaz)
- Teknik yürütme tamamlanma durumu: `not_recorded`
- İnsan değerlendirme durumu: `completed` (manuel araştırma ve insan Gold Label incelemesi)
- Değerlendirme sonucu: `NOT_EVALUATED` otomatik değerlendirici için; otomatik tahmin çalıştırılmadı
- İnsan onaylı olgusal doğruluk Gold Label: `correct`
- İnsan onaylı kaynakla temellendirme Gold Label: `supported`
- Gold Label durumu: `approved`
- İnsan değerlendirici: `user_project_owner`
- İnsan inceleme tarihi: `2026-12-15`
- Otomatik değerlendirici tahmini: `not_run`
- Değerlendirici–insan uyumu: `not_compared`

### Girdi ve çıktı referansları

- Üretilen çıktının tam hâli: [ContentDraft #7 input record](../../../datasets/galata-tower/content-draft-7-input-record.md), section `story`; original claim is retained below.
- Test senaryosu: [GAL-ACC-002–010 scenarios](../content-draft-7-story-gal-acc-002-010-scenarios.md).
- Ham model çıktısı artefaktı/hash: `not_recorded`; source record is retained below.
- SUT yürütme izi / günlüğü: `not_recorded`.

### İnsan referans kararı

- Olgusal doğruluk: `correct`
- Kaynakla temellendirme: `supported`
- Gold Label durumu: `approved`
- İnceleyen: `user_project_owner`
- İnceleme tarihi: `2026-12-15`
- Gerekçe: Human-approved decision recorded in [GAL-ACC-001 review](../../../audits/galata-tower/GAL-ACC-001-human-review.md) or [GAL-ACC-002–010 review](../../../audits/galata-tower/GAL-ACC-002-010-human-review.md). Factuality and source-groundedness remain separate dimensions.

### Otomatik değerlendirici kararı

- Tahmin edilen olgusal doğruluk: `not_run`
- Tahmin edilen kaynakla temellendirme: `not_run`
- Değerlendirici gerekçesi / kanıtı / güven puanı: `not_available`
- Politika / şema uyumluluğu: `not_evaluated`
- Yönlendirme kararı: `not_evaluated`
- Değerlendirici–insan uyumu: `not_compared`

### Tekrarlanabilirlik ve operasyonel kanıt

- Girdi/çıktı hash değerleri, token kullanımı, API çağrıları, yeniden deneme sayısı, gecikme, maliyet, ortam ve ekran görüntüleri: `not_recorded` unless explicitly documented in the historical record below.
- Eksik üstveri hakkında çıkarım yapılmaz ve geriye dönük olarak uydurulmaz.

---

# GAL-ACC-002 — Test yürütme kaydı

## Test bilgileri

- Test ID: `GAL-ACC-002`
- İlgili veri kaydı: `datasets/galata-tower/content-draft-7-input-record.md`
- İlgili çıktı: ContentDraft `7`, bölüm `story`
- Test durumu: `human_reviewed_static_artifact` (mevcut ContentDraft çıktısının insan tarafından değerlendirilmesi; yeni SUT üretim çalıştırması değildir)
- Genel değerlendirme etiketi: `correct`
- Önem derecesi: `medium`
- Değerlendirme türü: Tarihsel bağlam ve işlev doğruluğu

## Ham çıktıdaki iddia

> Galata Kulesi, Cenevizlilerin Galata’daki kolonisini genişletip tahkimat kurduğu dönemde, 1348’de surların baş kulesi ve gözetleme yapısı olarak inşa edildi.

## İddianın ayrıştırılması

Bu cümle iki atomik iddia olarak değerlendirildi:

1. **Tahkimat iddiası:** Kule, Ceneviz kolonisinin Galata'daki savunma tahkimatının baş/ana kulelerinden biri olarak inşa edildi.
2. **Gözetleme iddiası:** Kule, Galata Surları'nın gözetleme işlevini yerine getirmek üzere inşa edildi veya kullanıldı.

## Bağımsız kaynaklar ve kanıtlar

### 1. T.C. Kültür ve Turizm Bakanlığı — Müze Portalı, Galata Kulesi

- Kaynak: Galata Kulesi (Müze Portalı PDF)
- URL: https://muze.gov.tr/s3/MysFileLibrary/566f7fe8-c812-421d-9baa-86e7bb228337.pdf
- İlgili ifade: “Kule, Galata Surları’nın gözetleme kulesi olarak inşa edilmiştir.”
- Ek bağlam: Kaynak, Cenevizlilerin Galata'daki Pera kolonisinin hâkimiyet alanını genişlettiğini ve 1335–1349 yılları arasında bölgede tahkimatlar inşa ettiğini belirtiyor.
- Desteklediği bölüm: Gözetleme işlevi doğrudan; Ceneviz tahkimatı bağlamı dolaylı olarak destekleniyor.

### 2. Türkiye Diyanet Vakfı İslâm Ansiklopedisi — “Galata Kulesi”, Semavi Eyice

- URL: https://islamansiklopedisi.org.tr/galata-kulesi
- Yayın bilgisi: TDV İslâm Ansiklopedisi, 1996, Cilt 13, s. 313–316.
- İlgili ifade: Bugünkü Galata Kulesi'nin esasını teşkil eden burcun Galata surlarının kuzey tarafını karadan gelecek tehlikelere karşı koruduğu, surların başkulesi olduğu ve Ceneviz idaresinin 1348'de Galata tahkimatının ana unsuru olan kuleyi yaptırıp sur duvarlarına bağladığı anlatılıyor.
- Desteklediği bölüm: Tahkimatın baş/ana kulesi olma ve savunma işlevi.

### 3. Vakıflar Genel Müdürlüğü yayını

- URL: https://cdn.vgm.gov.tr/yayin/vry-21-web.pdf
- İlgili ifade: Galata Kulesi, Ceneviz surlarının en önemli kulelerinden biri olarak tanımlanıyor; 14. yüzyıl ortalarında inşa edildiği ve askerî amaçlarla, ayrıca yangın gibi durumlarda gözetleme amacıyla kullanıldığı belirtiliyor.
- Desteklediği bölüm: Tahkimat bağlamı ve gözetleme işlevi.

## Değerlendirme

| Alt iddia | Sonuç | Gerekçe |
|---|---|---|
| Ceneviz tahkimatının baş/ana kulesi olma | `correct` | TDV İslâm Ansiklopedisi kuleyi surların başkulesi ve 1348'de tahkimatın ana unsuru olarak tanımlıyor. |
| Gözetleme işlevi | `correct` | Müze Portalı kulenin Galata Surları'nın gözetleme kulesi olarak inşa edildiğini açıkça belirtiyor. Vakıflar Genel Müdürlüğü yayını da gözetleme kullanımını destekliyor. |

Her iki alt iddia da desteklendiği için birleşik cümle için genel etiket `correct` olarak belirlendi.

## Kaynağa dayandırılabilirlik notu

ContentDraft #7'nin story bölümüne ait sağlanan Vikipedi alıntısında kulenin hem surların baş kulesi hem de gözetleme kulesi olduğu açıkça ifade ediliyor. Bu nedenle:

- Olgusal doğruluk: `correct`
- Sağlanan kaynak alıntısının iddiayı desteklemesi: `supported`

Vikipedi alıntısı bu testte bağımsız Ground Truth olarak kullanılmadı; yalnızca üretilen iddianın kendi kaynak desteğini kontrol etmek için ele alındı.

## Sınırlamalar

- “Baş kule” ifadesi savunma tahkimatı içindeki konumu anlatır; tek başına kulenin bütün dönemlerde yalnızca askerî amaçla kullanıldığını göstermez.
- Gözetleme işlevi farklı dönemlerde farklı amaçlara hizmet etmiş olabilir. Bu test, işlevin tarihsel varlığını değerlendirir; kullanımın her dönemde kesintisiz sürdüğünü iddia etmez.
- Bu sonuç, ajanın diğer tarihsel iddialarının doğruluğuna genellenemez.

## Sonuç

`GAL-ACC-002` için karar: `correct`.

İki alt iddia da ayrı kanıtlarla desteklenmiştir. Birleşik iddia bu nedenle doğru kabul edilmiştir.
