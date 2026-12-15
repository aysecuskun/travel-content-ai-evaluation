## Standartlaştırılmış yürütme üstverisi (şablon v1)

- Yürütme ID: `EXEC-GAL-ACC-001-BASELINE`
- Yürütme hedefi: `static_artifact_evaluation`
- Yürütme modu: `offline` / `manual_review`
- Test edilen artefakt: ContentDraft #7'nin sabitlenmiş özgün çıktısı
- SUT yeniden üretimi gerekli mi: `no`
- Test ID: `GAL-ACC-001`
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
- Test senaryosu: [GAL-ACC-001 human review and Ground Truth](../../../audits/galata-tower/GAL-ACC-001-human-review.md).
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

# GAL-ACC-001 — Test yürütme kaydı

## Test bilgileri

- Test ID: `GAL-ACC-001`
- İlgili veri kaydı: `datasets/galata-tower/content-draft-7-input-record.md`
- İlgili çıktı: ContentDraft `7`, bölüm `story`
- Test durumu: `human_reviewed_static_artifact` (mevcut ContentDraft çıktısının insan tarafından değerlendirilmesi; yeni SUT üretim çalıştırması değildir)
- Değerlendirme etiketi: `correct`
- Önem derecesi: `medium`
- Değerlendirme türü: Tarihsel olgusal doğruluk

## Ham çıktıdaki iddia

> Galata Kulesi ... 1348’de ... inşa edildi.

## Değerlendirilen atomik iddia

Bugün bildiğimiz Galata Kulesi'nin Cenevizliler dönemindeki inşası 1348 yılına dayanır.

## Bağımsız kaynaklar ve kanıtlar

### 1. T.C. Kültür ve Turizm Bakanlığı — Galata Kulesi tarihçesi

- URL: https://galatakulesi.gov.tr/tarihce
- İlgili ifade: Cenevizlilerin Pera'yı ele geçirmesinden sonra surlar, burçlar ve Galata Kulesi'nin tamir ve inşa edilerek 1348'de bugünkü kulenin temellerinin atıldığı belirtiliyor.
- Kaynak notu: Aynı sayfa, kulenin bulunduğu bölgede Doğu Roma döneminde, 500'lü yıllarda bir gözlem ve fener kulesi bulunmuş olabileceğini de aktarıyor. Ayrıca kulenin ilk inşa tarihinin tartışmalı olduğunu açıkça belirtiyor.

### 2. Türkiye Diyanet Vakfı İslâm Ansiklopedisi — Galata Kulesi

- URL: https://cdn2.islamansiklopedisi.org.tr/dosya/13/C13004788.pdf
- İlgili ifade: Ceneviz yönetiminin 1348 yılında Galata tahkimatının ana unsuru olan kuleyi yaptırdığı belirtiliyor.
- Kaynak notu: Ansiklopedi maddesi tarihsel anlatımını akademik kaynaklara dayandırıyor.

### 3. Turkish Museums — İstanbul Galata Kulesi

- URL: https://turkishmuseums.kprod.kultur.gov.tr/museum/detail/22341-istanbul-galata-kulesi/22341/1
- İlgili ifade: Bugün bildiğimiz Galata Kulesi'nin inşasının 14. yüzyılın ortalarına dayandığı belirtiliyor.
- Ek bağlam: Mevcut kule alanında MS 6. yüzyıldan itibaren yapılaşmalar olduğu da ifade ediliyor.

## Değerlendirme gerekçesi

Birbirinden ayrı üç kurumsal kaynak, bugün bildiğimiz Galata Kulesi'nin Ceneviz dönemindeki inşasını 14. yüzyılın ortalarına veya doğrudan 1348 yılına tarihlendiriyor. Bakanlığın tarihçe sayfası ile TDV İslâm Ansiklopedisi 1348 yılını açıkça veriyor.

Bununla birlikte, kule alanında daha eski bir gözlem/fener yapısı bulunmuş olabileceğine ilişkin tarihsel anlatı var. Bu nedenle iddiayı, bölgede aynı işlevde hiçbir eski yapı bulunmadığı şeklinde yorumlamamak gerekir. Test edilen ifade, bugün bildiğimiz Ceneviz dönemi kulenin inşa tarihidir.

Bu kapsamda iddia `correct` olarak etiketlendi.

## Kaynağa dayandırılabilirlik notu

ContentDraft'ın kullandığı Vikipedi alıntısı da 1348 tarihini açıkça içeriyor. Dolayısıyla bu testte:

- Olgusal doğruluk: `correct`
- Sağlanan kaynak alıntısının iddiayı desteklemesi: `supported`

Bu iki değerlendirme ayrı tutulmuştur. Vikipedi alıntısı bağımsız Ground Truth olarak kullanılmamış; yalnızca üretilen içeriğin kendi kaynak desteğini kontrol etmek için incelenmiştir.

## Sınırlamalar

- Bu test yalnızca inşa yılını ele alır; kulenin bulunduğu alandaki daha eski yapıların tarihini çözümlemez.
- Kaynaklar arasında daha ayrıntılı tarihsel yorum farklılıkları bulunabilir.
- Tek bir başarılı test, ajanın tüm tarihsel iddialarda güvenilir olduğunu göstermez.

## Sonuç

`GAL-ACC-001` için karar: `correct`.

İlk senaryo tamamlandı. Sonraki senaryoya geçmeden önce bu testin ham iddia, atomik iddia, bağımsız kaynak, değerlendirme etiketi ve gerekçe ayrımını koruduğundan emin olunmalıdır.
