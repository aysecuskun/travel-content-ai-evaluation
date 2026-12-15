# GAL-ACC-025 — Sabit artefakt değerlendirme yürütme kaydı

## 1. Yürütme üstverisi

- Yürütme ID: `EXEC-GAL-ACC-025-STATIC-20261215`
- Test ID: `GAL-ACC-025`
- Yürütme hedefi: `static_artifact_evaluation`
- Yürütme modu: `offline` / `manual_review`
- Test edilen artefakt: ContentDraft #7'nin sabitlenmiş `visitor_tips` çıktısı
- Veri kümesi / referans kümesi sürümü: `ContentDraft-7-working-record` / referans araştırması 2026-12-15
- SUT deposu: `aysecuskun/travel-content-ai-agent`
- SUT commit: `not_recorded`
- ContentDraft / iş akışı: `ContentDraft-7 / DiscoveryRun-8`
- Model / prompt: `gpt-6-luna / content-v4`
- Özgün üretim zamanı: `2026-12-10 15:18` (girdi kaydında belirtilen)
- Bu değerlendirme yürütme tarihi: `2026-12-15`
- Değerlendirici türü: `hybrid` (bağımsız kaynak araştırması + kullanıcı tarafından insan Gold Label onayı)
- İnsan değerlendirici: `user_project_owner`
- Yürütme durumu: `executed` (sabit artefaktın factuality incelemesi)
- SUT yeniden üretimi gerekli mi: `no`
- AI Evaluator durumu: `not_run`

## 2. Test girdisi ve sabit çıktı

- Girdi/ham çıktı kaynağı: [ContentDraft #7 input record](../../../datasets/galata-tower/content-draft-7-input-record.md)
- Özgün alan: `visitor_tips`
- Değerlendirilen tam cümle:  
  > Verilen kaynak ziyaret saatleri, ücretler veya güncel ziyaret uygulamaları hakkında bilgi vermediğinden bu konularda doğrulanmamış bilgi paylaşılmamıştır.

## 3. Atomik iddia ve Ground Truth

- Factuality Gold Label: `unknown_unverified`
- Gold Label durumu: `approved`
- İnsan onay tarihi: `2026-12-15`
- Karar gerekçesi: Mevcut Wikipedia sayfasında ziyaret saatleri/ücretleri yer almamaktadır; ancak ContentDraft üretim anındaki sayfa revizyonu ve kaynak snapshot'ı saklanmadığından 2026-12-10 tarihinde kaynakta bu bilgilerin bulunmadığı iddiası geriye dönük kesinleştirilemez. Kullanıcı unknown_unverified kararını onayladı.
- Referans kaynaklar:
  
  - Üretici kaynağı Wikipedia — https://tr.wikipedia.org/wiki/Galata_Kulesi
  - güncel ziyaret bilgisi karşılaştırması: Turkish Museums — https://turkishmuseums.com/museum/detail/22341-galata-kulesi-muzesi/22341/1
  - Galata Kulesi resmî ziyaret sayfası — https://galatakulesi.gov.tr/ziyaret
- Kanıt özeti: Bu kayıt, metnin doğrulanmamış ziyaret bilgisi üretmemesini ve kaynakta bilgi bulunmadığı iddiasının tarihsel doğrulanabilirliğini ayrı tutar.
- Source-groundedness: `not_assessed` (bu kaydın birincil kapsamı factuality'dir; üretici kaynağın alıntı düzeyinde desteği Issue #2 kapsamında ayrı değerlendirilir)
- Değerlendirme sınırlaması: Üretim anındaki kaynak revizyonu saklanmamıştır.

## 4. Sonuç

- İnsan factuality kararı: `unknown_unverified`
- Otomatik evaluator tahmini: `not_run`
- Evaluator–insan uyumu: `not_compared`
- EUT değerlendirme sonucu: `NOT_EVALUATED`
- PASS/FAIL: `not_assigned` (bu kayıt evaluator başarısını değil, sabit artefaktın insan destekli factuality değerlendirmesini belgeler)

## 5. Tekrarlanabilirlik

- Özgün SUT commit / trace / API log: `not_recorded`
- Ham model çıktısı: sabit girdi kaydında korunmuştur.
- Girdi/çıktı hash: `not_recorded`
- Token, gecikme ve maliyet: `not_recorded`
- Bu kayıt yeni bir model üretim çağrısı değildir.

## 6. Veri kümesi kalite notu

Bu vaka için duplicate ilişki tanımlanmamıştır.
