# GAL-ACC-018 — Sabit artefakt değerlendirme yürütme kaydı

## 1. Yürütme üstverisi

- Yürütme ID: `EXEC-GAL-ACC-018-STATIC-20261215`
- Test ID: `GAL-ACC-018`
- Yürütme hedefi: `static_artifact_evaluation`
- Yürütme modu: `offline` / `manual_review`
- Test edilen artefakt: ContentDraft #7'nin sabitlenmiş `why_visit` çıktısı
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
- Özgün alan: `why_visit`
- Değerlendirilen tam cümle:  
  > Yedinci katta seyir dürbünleri ve geçici sergi alanı bulunur.

## 3. Atomik iddia ve Ground Truth

- Factuality Gold Label: `partially_correct`
- Gold Label durumu: `approved`
- İnsan onay tarihi: `2026-12-15`
- Karar gerekçesi: Turkish Museums 7. kattaki seyir dürbünlerini doğrular ancak geçici sergi salonını 3. katta tanımlar. Üretici kaynağın erişilebilir sayfası geçici sergi alanını 7. katta tarif eder. Birleşik iddianın dürbün bölümü doğrulanır; geçici sergi katı konusunda kaynaklar ayrışır.
- Referans kaynaklar:
  
  - Turkish Museums — https://turkishmuseums.com/museum/detail/22341-galata-kulesi-muzesi/22341/1
  - üretici kaynağı Wikipedia — https://tr.wikipedia.org/wiki/Galata_Kulesi
- Kanıt özeti: İki alt iddia ayrıdır: 7. kattaki dürbünler; geçici sergi alanının katı. Kullanıcı birleşik iddia için partially_correct etiketini onayladı.
- Source-groundedness: `not_assessed` (bu kaydın birincil kapsamı factuality'dir; üretici kaynağın alıntı düzeyinde desteği Issue #2 kapsamında ayrı değerlendirilir)
- Değerlendirme sınırlaması: Üretim anındaki kaynak revizyonu saklanmamıştır.

## 4. Sonuç

- İnsan factuality kararı: `partially_correct`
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
