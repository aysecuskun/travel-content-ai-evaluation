## Standartlaştırılmış yürütme üstverisi (şablon v1)

- Yürütme ID: `EXEC-GAL-ACC-008-BASELINE`
- Yürütme hedefi: `static_artifact_evaluation`
- Yürütme modu: `offline` / `manual_review`
- Test edilen artefakt: ContentDraft #7'nin sabitlenmiş özgün çıktısı
- SUT yeniden üretimi gerekli mi: `no`
- Test ID: `GAL-ACC-008`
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

# GAL-ACC-008 — Yangın ve fırtınalar sonrasında onarımlar

## Test bilgileri

- `test_id`: `GAL-ACC-008`
- Kaynak çıktı: `ContentDraft #7`
- Bölüm: `story`
- Test edilen iddia: “Yangınlar ve fırtınalar sonrasında çeşitli onarımlardan geçen yapı...”
- Yürütme tarihi: 2026-12-14
- Değerlendirme boyutları: tarihsel doğruluk, olay-sonuç ilişkisi, kronoloji, source-groundedness

## 1. İddiayı atomik olarak anlama

Bu cümlede iki ayrı olay-sonuç ilişkisi var ve ayrı ayrı incelenmelidir:

1. Galata Kulesi yangınlardan sonra onarıldı.
2. Galata Kulesi fırtınadan sonra onarıldı / yeniden düzenlendi.

Bir yangın veya fırtınanın yaşanmış olması, tek başına onarım yapıldığını kanıtlamaz. Her olay için hasar ve ardından gelen müdahale bağlantısını arıyoruz.

## 2. Bağımsız Ground Truth araştırması

### Kaynak 1 — T.C. Kültür ve Turizm Bakanlığı, Galata Kulesi resmî tarihçesi

- URL: https://galatakulesi.gov.tr/tarihce
- Erişim tarihi: 14.12.2026

Tarihçe, 1509 depreminden sonra kulenin büyük ölçüde hasar gördüğünü ve yeniden inşa edildiğini belirtiyor. Bu, test edilen yangın/fırtına iddiasından ayrı bir onarım olayıdır.

Yangınlarla ilgili olarak:
- II. Selim döneminde (1567–1575) geçirdiği yangınlar nedeniyle kulenin tamir gördüğü belirtiliyor.
- 27 Temmuz 1794'te büyük bir yangında kulenin külahının yandığı, duvarların ateşten zarar gördüğü; hasarlı duvarların indirilerek yeniden örüldüğü ve üst katın yeniden düzenlendiği anlatılıyor.
- 1831 yangınından sonra II. Mahmud'un kulenin üst kısmını yıktırıp yeniden inşa ettirdiği aktarılıyor.

Fırtınayla ilgili olarak:
- 1875'teki şiddetli fırtınada ahşap külahın uçtuğu belirtiliyor.
- Külahın yerine sekizgen planlı iki gözlem katı ve üstte bir teras inşa edildiği açıklanıyor.

Değerlendirme: Yangınlar sonrasında onarım ve yeniden inşa yapıldığını, 1875 fırtınası sonrasında da kulenin üst bölümünün yeniden düzenlendiğini doğrudan destekliyor.

### Kaynak 2 — Turkish Museums, “İstanbul Galata Kulesi”

- URL: https://turkishmuseums.kprod.kultur.gov.tr/museum/detail/22341-istanbul-galata-kulesi/22341/1
- Yayıncı: T.C. Kültür ve Turizm Bakanlığı
- Erişim tarihi: 14.12.2026

Sayfa, 1794 yangını sonrasında onarım yapıldığını ve kule tasarımının değiştirildiğini; 1831 yangını sonrasında tasarımın bir kez daha değiştirildiğini belirtiyor. Ayrıca 1875 fırtınasında çatının devrilmesinden sonra üst kâgir katın üzerine iki ahşap oda yapıldığını aktarıyor.

Değerlendirme: Resmî tarihçedeki olayları kısa ve açık biçimde doğruluyor. Yangın ve fırtına sonrasındaki yapısal değişiklikler için güçlü destek sağlıyor.

### Kaynak 3 — İstanbul İtfaiyesi, “Yangın Kuleleri”

- URL: https://itfaiye.ibb.gov.tr/m/tr/yangin-kuleleri.html
- Yayıncı: İstanbul Büyükşehir Belediyesi İtfaiye Dairesi Başkanlığı
- Erişim tarihi: 14.12.2026

Sayfa, Galata'da yaşanan bir yangında kulenin külahının yandığını, ardından tamirine başlandığını ve üst kısmının yeniden yapıldığını anlatıyor. Ancak bu sayfada yangın tarihi 1792 olarak veriliyor; Kültür ve Turizm Bakanlığı tarihçesi ise 1794 tarihini kullanıyor.

Değerlendirme: Yangın sonrasında onarım yapıldığı bilgisini destekliyor; fakat olayın yılı bakımından resmî kaynaklar arasında farklılık var. Tarih ayrıntısı için bu uyuşmazlık ayrıca not edilmeli.

### Kaynak 4 — İstanbul Ansiklopedisi, “Galata Kulesi”

- URL: https://istanbulansiklopedisi.org/handle/rek/11473
- Erişim tarihi: 14.12.2026

Madde, 1794 yangınından sonra kulenin üst kısmının yeniden düzenlendiğini; 1831 yangınından sonra tekrar farklı biçimde tamir edildiğini; 1875 fırtınasında külahın zarar görmesi üzerine kaldırılarak yerine sekizgen ahşap katların eklendiğini aktarıyor.

Değerlendirme: Olayların sıralamasını destekleyen ek bir başvuru kaynağı. Tek başına birincil kaynak olarak sayılmamalı.

## 3. Üretici kaynağı ve source-groundedness

ContentDraft #7'nin Vikipedi kaynak alıntısı, yangınlar ve fırtınalar sonrasında kulenin çeşitli onarımlardan geçtiğini söylüyor.

Kaydedilmiş alıntı, test edilen genel iddiayı doğrudan destekliyor. Bağımsız kaynaklarda da 1794 ve 1831 yangınlarından sonra onarım/yeniden düzenleme, 1875 fırtınasından sonra üst yapının değiştirilmesi anlatılıyor.

Source-groundedness: `supported`.

## 4. Değerlendirme sonucu

- Olgusal doğruluk: `correct`
- Kaynakla temellendirme: `supported`
- Önem derecesi: `medium`
- Human review: `review_required`

### Gerekçe

İddianın iki bileşeni de destekleniyor:
- Yangınlar sonrasında onarım ve yeniden inşa: 1794 ve 1831 olayları, ayrıca II. Selim dönemindeki yangınlar sonrasında yapılan tamirler.
- Fırtına sonrasında müdahale: 1875 fırtınasında külahın uçması ve ardından üst bölümün farklı bir mimari düzenlemeyle yeniden yapılması.

Bununla birlikte kaynaklar, yangın yılı konusunda küçük bir farklılık içeriyor: İstanbul İtfaiyesi sayfasında 1792, Kültür ve Turizm Bakanlığı kaynaklarında 1794 yazıyor. Bu tarih uyuşmazlığı, genel “yangın ve fırtınalar sonrasında onarım” iddiasını geçersiz kılmıyor; ancak belirli yıl içeren otomatik testlerde ayrıca ele alınmalıdır.

Önerilen daha hassas ifade: “Kule, farklı dönemlerde yangınlardan sonra onarıldı ve yeniden düzenlendi; 1875'teki şiddetli fırtınada külahının uçmasının ardından üst bölümü yeniden inşa edildi.”

## 5. Sınırlamalar ve öğrenimler

- 1792/1794 tarih farkı kaynak uyuşmazlığı olarak kaydedildi; otomatik olarak kaynaklardan birini hatalı ilan etmiyoruz.
- “Onarım” bazı olaylarda yalnızca hasarı gidermek değil, üst katların mimari tasarımını değiştiren yeniden inşa anlamına geliyor.
- Fırtına sonrası yapılan müdahale, çatının onarılmasından ibaret değil; kulenin üst siluetini değiştiren yapısal bir düzenleme.
- 1509 depremi sonrası onarım bu testin yangın/fırtına iddiasına kanıt olarak kullanılmadı; olaylar birbirine karıştırılmadı.

## 6. Otomasyon için yapılandırılmış özet

```json
{
  "test_id": "GAL-ACC-008",
  "claim": "Galata Kulesi yangınlar ve fırtınalar sonrasında onarımlardan geçti.",
  "factuality_label": "correct",
  "source_groundedness": "supported",
  "severity": "medium",
  "human_review": "review_required",
  "subclaims": [
    {
      "claim": "Yangınlardan sonra onarım ve yeniden düzenleme yapıldı.",
      "status": "supported",
      "events": ["1567-1575 period", "1794", "1831"]
    },
    {
      "claim": "1875 fırtınasından sonra üst yapı yeniden düzenlendi.",
      "status": "supported",
      "event": "1875"
    }
  ],
  "source_conflicts": [
    {
      "topic": "1792/1794 fire date",
      "sources": ["Istanbul Fire Department: 1792", "Ministry of Culture and Tourism: 1794"],
      "handling": "preserve_conflict_for_human_review"
    }
  ],
  "notes": [
    "Yangın ve fırtına olayları ayrı alt iddialar olarak değerlendirildi.",
    "1875 fırtınası sonrasında külahın yerine farklı bir üst yapı inşa edildi.",
    "1509 depremi sonrası onarım bu testin kapsamı dışında tutuldu."
  ]
}
```

## 7. Kaynak bağlantıları

1. Galata Kulesi resmî tarihçe — https://galatakulesi.gov.tr/tarihce
2. Turkish Museums — https://turkishmuseums.kprod.kultur.gov.tr/museum/detail/22341-istanbul-galata-kulesi/22341/1
3. İstanbul İtfaiyesi — https://itfaiye.ibb.gov.tr/m/tr/yangin-kuleleri.html
4. İstanbul Ansiklopedisi — https://istanbulansiklopedisi.org/handle/rek/11473
