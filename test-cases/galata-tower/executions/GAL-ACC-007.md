## Standartlaştırılmış yürütme üstverisi (şablon v1)

- Yürütme ID: `EXEC-GAL-ACC-007-BASELINE`
- Yürütme hedefi: `static_artifact_evaluation`
- Yürütme modu: `offline` / `manual_review`
- Test edilen artefakt: ContentDraft #7'nin sabitlenmiş özgün çıktısı
- SUT yeniden üretimi gerekli mi: `no`
- Test ID: `GAL-ACC-007`
- Veri kümesi / referans kümesi sürümü: `ContentDraft-7-working-record` (Git commit: `not_recorded`)
- SUT deposu: `aysecuskun/travel-content-ai-agent`
- SUT commit: `not_recorded`
- Ajan: `Content Agent / content generation output`
- ContentDraft / workflow ID: `ContentDraft-7 / DiscoveryRun-8`
- Model: `gpt-6-luna`
- Prompt sürümü: `content-v4`
- Çalıştırma tarihi: `2026-12-14`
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

# GAL-ACC-007 — Yangınları gözlemleme işlevi

## Test bilgileri

- `test_id`: `GAL-ACC-007`
- Kaynak çıktı: `ContentDraft #7`
- Bölüm: `story`
- Test edilen iddia: “Galata Kulesi, yangınları gözlemleme amacıyla kullanılmıştır.”
- Yürütme tarihi: 2026-12-14
- Değerlendirme boyutları: tarihsel doğruluk, dönem/kronoloji, işlev doğruluğu, source-groundedness

## 1. İddiayı atomik olarak anlama

İddia, Galata Kulesi'nin İstanbul'daki yangınları uzaktan gözlemlemek ve yangın haberlerini şehrin diğer bölgelerine iletmek amacıyla kullanıldığını söylüyor.

Bu iki işlevi birbirinden ayırıyoruz:
1. Yangınları gözetlemek / tespit etmek.
2. Yangın haberini kös veya davul gibi araçlarla duyurmak.

Bir haberleşme aracının bulunması tek başına gözlem yapıldığını kanıtlamaz; ancak kaynaklar kulede hem gözcü teşkilâtı hem de yangın haberleşme düzeni bulunduğunu belirtiyor.

## 2. Bağımsız Ground Truth araştırması

### Kaynak 1 — TDV İslâm Ansiklopedisi, Semavi Eyice, “Galata Kulesi”

- URL: https://islamansiklopedisi.org.tr/galata-kulesi
- Yayın: TDV İslâm Araştırmaları Merkezi, 1996
- Erişim tarihi: 14.12.2026

Makale, XVIII. yüzyıl başlarından itibaren Galata Kulesi'nde yangınları gözetleyen ve bunları şehrin başka mahallelerine kös vurarak duyuran bir gözcü teşkilâtı bulunduğunu aktarıyor. Bu bilgiyi Ermeni coğrafya yazarı P. G. İnciciyan'a dayandırıyor.

Aynı maddede, 1717'den beri gece yarısını duyurmak üzere kulede kös vurulduğuna ilişkin İnciciyan kaydına da yer veriliyor. Bu kös faaliyeti tek başına yangın ihbarı olarak yorumlanmamalı; yangın gözcülüğüyle ilişkili haberleşme işlevi ayrıca açıklanıyor.

Değerlendirme: Yangınları gözlemleme ve haber verme işlevini doğrudan destekliyor. Tarihsel dönem XVIII. yüzyıl başları olarak belirlenebiliyor.

### Kaynak 2 — Galata Kulesi resmî tarihçe sayfası

- Yayıncı: Galata Kulesi resmî sitesi / T.C. Kültür ve Turizm Bakanlığı
- URL: https://galatakulesi.gov.tr/tarihce
- Erişim tarihi: 14.12.2026

Tarihçe, 1717'de giderek sıklaşan yangınları haber vermek üzere kulede kös çalacak bir haberleşme örgütü kurulduğunu belirtiyor. Ayrıca kulenin 1964'e kadar yangın ve Deniz Kuvvetleri haberleşme postası olarak kullanıldığını ifade ediyor.

Değerlendirme: Yangın haberleşme sisteminin tarihsel varlığını ve kulenin daha sonraki dönemlerde de yangınla ilgili işlevini destekleyen resmî kaynak.

### Kaynak 3 — İstanbul İtfaiyesi, “Yangın Kuleleri”

- Yayıncı: İstanbul Büyükşehir Belediyesi İtfaiye Dairesi Başkanlığı
- URL: https://itfaiye.ibb.gov.tr/tr/yangin-kuleleri.html
- Erişim tarihi: 14.12.2026

İstanbul İtfaiyesi, Galata Kulesi'ni İstanbul'un tarihî yangın gözetleme kulelerinden biri olarak tanımlıyor. Sayfada, yangın haberlerinin davul ve kösle halka duyurulması, farklı bölgelerdeki yangınların işaretlerle bildirilmesi ve kulede nöbet tutulması hakkında tarihsel açıklamalar yer alıyor.

Değerlendirme: Yangın gözetleme işlevini kurumsal ve tarihsel bağlamda destekliyor. Sayfanın bazı tarihsel ayrıntıları ikincil anlatı niteliğinde olduğundan, tek başına birincil kanıt olarak değerlendirilmedi.

## 3. Üretici kaynağı ve source-groundedness

ContentDraft #7'nin Vikipedi kaynak alıntısı, kulenin XVIII. yüzyıl itibarıyla yangın gözleyicileri tarafından yangın kulesi olarak kullanıldığını söylüyor.

Bu alıntı test edilen işlevi doğrudan destekliyor. Bağımsız kontrol için TDV maddesi, Galata Kulesi resmî tarihçesi ve İstanbul İtfaiyesi sayfası kullanıldı.

Source-groundedness ile factuality ayrı değerlendirildi: üretici alıntısı iddiayı destekliyor; tarihsel doğruluk ise bağımsız kurumsal ve ansiklopedik kaynaklarla kontrol edildi.

## 4. Değerlendirme sonucu

- Olgusal doğruluk: `correct`
- Kaynakla temellendirme: `supported`
- Önem derecesi: `low`
- Human review: `review_required`

### Gerekçe

TDV İslâm Ansiklopedisi, XVIII. yüzyıl başlarından itibaren kulede yangınları gözlemleyen ve haber veren bir gözcü teşkilâtı bulunduğunu açıkça belirtiyor. Galata Kulesi'nin resmî tarihçesi 1717'de yangınları haber vermek üzere kös çalacak bir haberleşme örgütü kurulduğunu bildiriyor. İstanbul İtfaiyesi de kuleyi tarihî yangın gözetleme kuleleri arasında sayıyor.

Bu nedenle iddianın temel anlamı doğrudur. Daha hassas bir anlatımda hem gözetleme hem de haber verme işlevleri belirtilmeli ve XVIII. yüzyıl başları tarihsel bağlamı eklenmelidir.

Önerilen ifade: “XVIII. yüzyılın başlarından itibaren Galata Kulesi'nde yangınları gözetleyen ve kös vurarak diğer mahallelere haber veren bir teşkilât bulunuyordu.”

## 5. Sınırlamalar ve öğrenimler

- 1717, yangın haberleşme örgütü için kaynaklarda verilen önemli bir tarihtir; bu tarih bütün yangın gözcülüğü faaliyetlerinin kesin başlangıç tarihi olarak sunulmamalı.
- Yangını gözlemlemek ile yangın haberini duyurmak farklı işlevlerdir; değerlendirme ikisini tek bir belirsiz faaliyet gibi ele almamalı.
- Kuledeki yangın gözcülüğünün tüm dönemlerde aynı personel, yöntem ve kurumsal yapıyla sürdüğü varsayılmamalı.
- “Yangın kulesi” ifadesi tarihsel işlevi anlatır; kulenin ilk inşa amacının mutlaka yangın gözetleme olduğu anlamına gelmez.

## 6. Otomasyon için yapılandırılmış özet

```json
{
  "test_id": "GAL-ACC-007",
  "claim": "Galata Kulesi yangınları gözlemleme amacıyla kullanıldı.",
  "factuality_label": "correct",
  "source_groundedness": "supported",
  "severity": "low",
  "human_review": "review_required",
  "period": "18th_century_onward",
  "specific_date_reported": "1717",
  "evidence_status": "historical_watch_organization_and_fire_alert_system_supported",
  "notes": [
    "TDV, XVIII. yüzyıl başlarından itibaren yangın gözcü teşkilâtı bulunduğunu aktarıyor.",
    "Resmî tarihçe, 1717'de yangınları haber vermek üzere kös çalacak haberleşme örgütü kurulduğunu belirtiyor.",
    "Gözetleme ve yangın haberini duyurma işlevleri ayrı kavramlar olarak tutulmalı.",
    "1717 bütün yangın gözcülüğü faaliyetlerinin kesin başlangıç tarihi olarak yorumlanmamalı."
  ]
}
```

## 7. Kaynak bağlantıları

1. TDV İslâm Ansiklopedisi — https://islamansiklopedisi.org.tr/galata-kulesi
2. Galata Kulesi resmî tarihçe — https://galatakulesi.gov.tr/tarihce
3. İstanbul İtfaiyesi, Yangın Kuleleri — https://itfaiye.ibb.gov.tr/tr/yangin-kuleleri.html
