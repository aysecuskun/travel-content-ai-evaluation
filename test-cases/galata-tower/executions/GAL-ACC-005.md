## Standartlaştırılmış yürütme üstverisi (şablon v1)

- Yürütme ID: `EXEC-GAL-ACC-005-BASELINE`
- Yürütme hedefi: `static_artifact_evaluation`
- Yürütme modu: `offline` / `manual_review`
- Test edilen artefakt: ContentDraft #7'nin sabitlenmiş özgün çıktısı
- SUT yeniden üretimi gerekli mi: `no`
- Test ID: `GAL-ACC-005`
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

# GAL-ACC-005 — Levazım ambarı olarak kullanım

## Test bilgileri

- `test_id`: `GAL-ACC-005`
- Kaynak çıktı: `ContentDraft #7`
- Bölüm: `story`
- Test edilen iddia: “Galata Kulesi, sonraki yüzyıllarda levazımın depolandığı bir yer olarak kullanılmıştır.”
- Yürütme tarihi: 2026-12-14
- Değerlendirme boyutları: tarihsel doğruluk, dönem/kronoloji, source-groundedness

## 1. İddiayı atomik olarak anlama

İddia, Galata Kulesi'nin Osmanlı döneminde tersaneye ait gemi levazımının saklandığı bir ambar olarak kullanıldığını söylüyor.

Burada “levazım ambarı” ifadesi, gemi ve tersane faaliyetlerinde kullanılan malzeme ve ihtiyaçların depolandığı yeri anlatıyor. Değerlendirme, bu kullanımın varlığı ve dönemiyle sınırlıdır.

## 2. Bağımsız kaynak araştırması

### Kaynak 1 — TDV İslâm Ansiklopedisi, Semavi Eyice, “Galata Kulesi”

- URL: https://islamansiklopedisi.org.tr/galata-kulesi
- Yayın: TDV İslâm Araştırmaları Merkezi, 1996
- Erişim tarihi: 14.12.2026

Makale, Evliya Çelebi'nin XVII. yüzyılın ilk yarısında kuleyi tarif ederken şu ifadeyi kullandığını aktarıyor: “İçi on kat halinde zindan ise de şimdi tersanenin gemi levâzım ambarı olmuştur.”

Bu tanıklık, kulenin Evliya Çelebi'nin döneminde tersanenin gemi levazım ambarı olarak kullanıldığını doğrudan destekliyor.

### Kaynak 2 — T.C. Kültür ve Turizm Bakanlığı, AKM İstanbul, “Galata Kulesi”

- URL: https://www.akmistanbul.gov.tr/tr/galatakulesi
- Erişim tarihi: 14.12.2026

Resmî sayfa, Evliya Çelebi'nin Seyahatnâme'sinde kulenin önceleri zindan, kendi döneminde ise tersanenin gemi levazım ambarı olarak kullanıldığını belirttiğini aktarıyor.

Bu, tarihsel tanıklığın resmî kültür kurumu tarafından da aynı şekilde özetlendiğini gösterir. Ancak Evliya Çelebi'nin ifadesinin bağımsız birincil kanıtı değil, onun tanıklığını aktaran ikincil bir kaynaktır.

### Kaynak 3 — Kerim İlker Bulunur, “Evliyâ Çelebi Seyahatnamesi’nde Galata”

- Yayın: Marmara Üniversitesi Türkiyat Araştırmaları Dergisi, 11(2), 15 Aralık 2024
- URL: https://dergipark.org.tr/en/pub/mtad/article/1536660
- Erişim tarihi: 14.12.2026

Makale, Evliya Çelebi'nin Galata anlatısını ve Seyahatnâme'nin Galata'ya ilişkin tarih, coğrafya, mimari, sosyal ve ekonomik hayat bilgilerini akademik açıdan inceliyor. Arama sonucunda görülen özet, ambar ifadesini tek başına doğrulamıyor; bu nedenle bu kaynak, bu iddia için doğrudan kanıt olarak puanlanmadı.

## 3. Üretici kaynağı ve source-groundedness

ContentDraft #7'nin Vikipedi kaynak alıntısı, kulenin 16. ve 17. yüzyıllarda “levazım ambarı” olarak kullanıldığını söylüyor. Bu alıntı, genel ambar kullanımını destekliyor.

Bağımsız araştırmada TDV maddesi, Evliya Çelebi'nin XVII. yüzyılın ilk yarısına ait tanıklığını aktarıyor. Böylece iddia hem üretici kaynağıyla ilişkilendirilebiliyor hem de bağımsız bir başvuru kaynağı üzerinden kontrol edilebiliyor.

Önemli kapsam notu: TDV'nin aktardığı Evliya Çelebi ifadesi “tersanenin gemi levazım ambarı” şeklinde daha spesifik. Dolayısıyla “levazım deposu” ifadesini genel bir askerî depo olarak genişletmemek gerekir.

## 4. Değerlendirme sonucu

- Olgusal doğruluk: `correct`
- Kaynakla temellendirme: `supported`
- Önem derecesi: `low`
- Human review: `review_required`

### Gerekçe

Evliya Çelebi'nin XVII. yüzyılın ilk yarısına ait anlatımı, Galata Kulesi'nin o dönemde tersanenin gemi levazım ambarı olarak kullanıldığını açıkça bildiriyor. TDV İslâm Ansiklopedisi bu tanıklığı aktarıyor; Kültür ve Turizm Bakanlığına bağlı AKM İstanbul sayfası da aynı tarihsel bilgiyi özetliyor.

İddianın temel anlamı doğrudur. Bununla birlikte içerikte dönem belirtilmediğinden daha hassas ifade, kullanımın XVII. yüzyılın ilk yarısında Evliya Çelebi tarafından kaydedildiğini söylemelidir.

Önerilen ifade: “Evliya Çelebi, XVII. yüzyılın ilk yarısında Galata Kulesi'nin tersanenin gemi levazım ambarı olarak kullanıldığını kaydeder.”

## 5. Sınırlamalar ve öğrenimler

- Kullanım için doğrudan tarihsel dayanak Evliya Çelebi'nin Seyahatnâme kaydıdır.
- TDV ve AKM sayfaları bu tanıklığı aktaran ikincil kaynaklardır; birbirlerinden bağımsız iki ayrı birincil tanıklık sayılmazlar.
- İfadenin kapsadığı malzeme türleri veya deponun operasyonel ayrıntıları bu kaynaklarla belirlenmiyor.
- “Levazım ambarı” ifadesi “her türlü askerî mühimmat deposu” biçiminde genişletilmemeli.

## 6. Otomasyon için yapılandırılmış özet

```json
{
  "test_id": "GAL-ACC-005",
  "claim": "Galata Kulesi tersanenin gemi levazım ambarı olarak kullanıldı.",
  "factuality_label": "correct",
  "source_groundedness": "supported",
  "severity": "low",
  "human_review": "review_required",
  "period": "17th_century_first_half",
  "evidence_status": "evliya_celebi_account_reported_by_secondary_sources",
  "notes": [
    "Evliya Çelebi'nin Seyahatnâme kaydı temel tarihsel dayanak.",
    "TDV ve AKM bu tanıklığı aktaran ikincil kaynaklar.",
    "Kullanım tersanenin gemi levazımıyla sınırlı ifade edilmeli."
  ]
}
```

## 7. Kaynak bağlantıları

1. TDV İslâm Ansiklopedisi — https://islamansiklopedisi.org.tr/galata-kulesi
2. AKM İstanbul — https://www.akmistanbul.gov.tr/tr/galatakulesi
3. Kerim İlker Bulunur (2024) — https://dergipark.org.tr/en/pub/mtad/article/1536660
