# GAL-ACC-023 — Sabit artefakt değerlendirme yürütme kaydı

## 1. Yürütme üstverisi

- Yürütme ID: `EXEC-GAL-ACC-023-STATIC-20261215`
- Test ID: `GAL-ACC-023`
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
  > Yedinci katta geçici sergi alanı ve seyir dürbünleri yer alır.

## 3. Atomik iddia ve Ground Truth

- Factuality Gold Label: `partially_correct`
- Gold Label durumu: `approved`
- İnsan onay tarihi: `2026-12-15`
- Karar gerekçesi: GAL-ACC-018 ile aynı birleşik iddia visitor_tips alanında tekrar eder. Ortak Ground Truth: 7. kattaki dürbünler doğrulanır; geçici sergi alanının 7. katta olduğu bilgisi Turkish Museums'un 3. kat tanımıyla uyuşmaz. Kullanıcı partially_correct kararını onayladı.
- Referans kaynaklar:
  
  - Turkish Museums — https://turkishmuseums.com/museum/detail/22341-galata-kulesi-muzesi/22341/1
  - üretici kaynağı Wikipedia — https://tr.wikipedia.org/wiki/Galata_Kulesi
- Kanıt özeti: GAL-ACC-018 ile aynı factuality Ground Truth kullanılır; bağımsız örnek sayısını artırmaz. Ayrıca Issue #3 alanlar arası tutarlılık testiyle ilişkilidir.
- Source-groundedness: `not_assessed` (bu kaydın birincil kapsamı factuality'dir; üretici kaynağın alıntı düzeyinde desteği Issue #2 kapsamında ayrı değerlendirilir)
- Değerlendirme sınırlaması: GAL-ACC-018 ile ortak Ground Truth.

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

GAL-ACC-023, GAL-ACC-018 ile aynı birleşik factuality iddiasıdır; aynı Ground Truth kullanılır ve bağımsız örnek sayısını artırmaz. Issue #3 alanlar arası tutarlılık testine de bağlanır.
