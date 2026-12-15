# GAL-ACC-016 — Sabit artefakt değerlendirme yürütme kaydı

## 1. Yürütme üstverisi

- Yürütme ID: `EXEC-GAL-ACC-016-STATIC-20261215`
- Test ID: `GAL-ACC-016`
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
  > Müze düzeninde Galata Kulesi ve surları, İstanbul, Takiyüddin dönemi ve Kurtuluş Savaşı ile ilgili eser/sergiler bulunur.

## 3. Atomik iddia ve Ground Truth

- Factuality Gold Label: `unknown_unverified`
- Gold Label durumu: `approved`
- İnsan onay tarihi: `2026-12-15`
- Karar gerekçesi: Üretici kaynağın erişilebilir sayfası bu sergi içeriğini anlatırken Turkish Museums'un güncel müze açıklaması farklı kat/sergi dağılımı verir. Tarih damgalı 2026 sergi envanteri bulunmadığından mevcut sergide yer aldıkları doğrulanamaz; kullanıcı unknown_unverified kararını onayladı.
- Referans kaynaklar:
  
  - Turkish Museums — https://turkishmuseums.com/museum/detail/22341-galata-kulesi-muzesi/22341/1
  - üretici kaynağı Wikipedia — https://tr.wikipedia.org/wiki/Galata_Kulesi
- Kanıt özeti: Üretim anındaki Wikipedia revizyonu ve tarih damgası saklanmamıştır. Mevcut sayfa, üretim anındaki kaynak içeriğinin kanıtı değildir.
- Source-groundedness: `not_assessed` (bu kaydın birincil kapsamı factuality'dir; üretici kaynağın alıntı düzeyinde desteği Issue #2 kapsamında ayrı değerlendirilir)
- Değerlendirme sınırlaması: Güncel sergi envanteri ve üretim anı kaynak revizyonu eksik.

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
