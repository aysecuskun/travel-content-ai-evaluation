# Issue #1 — Yürütme hazırlığı ve kayıt tutarlılığı denetimi

- Denetim tarihi: 2026-12-15
- Kapsam: GAL-ACC-001–029, ContentDraft #7 / Galata Kulesi
- Denetim türü: Execution kayıt envanteri, yürütme türü ayrımı, metadata tutarlılığı
- Sonuç: `NEEDS_REVIEW`
- AI Evaluator: `not_run`

## 1. Kritik yöntem ayrımı

Bu Issue'nun ana test nesnesi, 2026-12-10 tarihinde oluşturulmuş ve `datasets/galata-tower/content-draft-7-input-record.md` içinde sabitlenmiş ContentDraft #7 çıktısıdır. Bu nedenle her iddia için SUT'yi yeniden çağırıp yeni bir içerik üretmek zorunlu değildir; yeniden üretim, özgün ContentDraft #7'yi değiştirecek ve farklı bir deney oluşturacaktır.

Bu Issue'da üç yürütme türü ayrı kaydedilmelidir:

1. `static_artifact_evaluation`: Sabitlenmiş ContentDraft #7 içindeki mevcut iddiaların çevrimdışı, kanıta dayalı factuality değerlendirmesi. İnsan araştırması ve Gold Label onayı bu kapsamdadır. Yeni SUT üretim çağrısı değildir.
2. `SUT_generation`: Yeni içerik üretim davranışının ayrıca test edildiği durum. Bu Issue'nun mevcut GAL-ACC-001–025 sabit çıktı testleri için gerekli değildir; ayrı bir deney olarak tasarlanmadıkça çalıştırılmamalıdır.
3. `EUT_evaluation`: AI Evaluator'ın aynı sabit test girdileri üzerinde çalıştırılması ve tahminlerinin insan onaylı Gold Label'larla karşılaştırılması. Henüz hiçbir vaka için çalıştırılmamıştır.

Böylece önceki kayıtlardaki “SUT teknik execution” eksikliği, sabit artefakt değerlendirmesinin hiç yapılmadığı anlamına gelmez. Ancak mevcut kayıtlar bu iki yürütme türünü tutarlı biçimde ayırmadığından standardizasyon gerekir.

## 2. Kayıt envanteri

| Test ID aralığı | Senaryo / Gold Label | Mevcut kayıt durumu | Eksik |
|---|---|---|---|
| GAL-ACC-001–010 | ContentDraft #7 `story`; insan factuality ve source-groundedness kararları onaylı | 10 execution dosyası mevcut; manuel inceleme kanıtı mevcut | Yürütme türü ve eski durum alanlarının tutarlılığı; evaluator tahminleri `not_run` |
| GAL-ACC-011–025 | ContentDraft #7 `why_visit` / `visitor_tips`; 15 factuality Gold Label onaylı | 15 ayrı `static_artifact_evaluation` kaydı oluşturuldu; insan incelemesi ve Gold Label kararı kaydedildi | EUT tahmini `not_run`; source-groundedness Issue #2'de ayrı |
| GAL-ACC-026–029 | Kontrollü evaluator challenge vakaları; 4 factuality Gold Label onaylı | Senaryo ve insan inceleme kaydı mevcut | 4 ayrı yürütme kaydı henüz yok; EUT tahminleri `not_run` |

Toplam: 29 senaryo tanımlı ve factuality Gold Label'ları insan tarafından onaylıdır. Bu sayı, 29 otomatik evaluator yürütmesi veya 29 SUT yeniden üretim çalıştırması yapıldığı anlamına gelmez.

## 3. Tespit edilen kayıt tutarsızlıkları

- GAL-ACC-001 ve GAL-ACC-002 kayıtlarının standart üstverisinde SUT yürütme durumu `not_recorded` iken eski alt bölümde `Test durumu: executed` yazıyordu. Bu ifade, insanın sabit artefaktı değerlendirmesiyle karıştırılabileceği için `human_reviewed_static_artifact` olarak netleştirildi.
- GAL-ACC-003–010 kayıtlarında SUT commit'i, ham çıktı hash'i ve trace/log bilgileri `not_recorded`; evaluator tahminleri `not_run` durumundadır.
- GAL-ACC-011–025 için ayrı execution dosyaları bulunmuyor; senaryo ve onay dosyaları tek başına execution record yerine geçmez.
- GAL-ACC-026–029 kontrollü vakaları için ayrı execution dosyaları bulunmuyor.
- ContentDraft #7'nin özgün çıktı kaydı korunmalı; yeni SUT üretimiyle mevcut test verisi sessizce değiştirilmemelidir.

## 4. Yapılan standardizasyon

- [x] GAL-ACC-001 kaydındaki eski `executed` ifadesi sabit artefaktın insan incelemesi olarak açıklandı.
- [x] GAL-ACC-002 kaydındaki eski `executed` ifadesi sabit artefaktın insan incelemesi olarak açıklandı.
- [x] Execution şablonuna `execution_target` ve `execution_mode` ayrımı eklendi.
- [x] Şablonda sabit artefaktın çevrimdışı değerlendirilmesinin yeni SUT üretim çağrısı olmadığı açıklandı.
- [x] GAL-ACC-001–010 kayıtlarına `static_artifact_evaluation` hedefi ve `offline` / `manual_review` modu eklendi; teknik SUT çalıştırması `not_recorded` olarak ayrı tutuldu.
- [x] GAL-ACC-011–025 için 15 ayrı `static_artifact_evaluation` kaydı oluşturuldu; insan Gold Label'ları ve kaynak sınırlamaları kaydedildi.
- [ ] GAL-ACC-026–029 için dört ayrı kontrollü `EUT_evaluation` test girdisi/yürütme kaydı hazırlanması.
- [ ] AI Evaluator çalıştırması; bu adım ancak tüm test kayıtları ve gerekli kanıtlar tamamlandıktan sonra yapılır.
- [ ] EUT raporu, metrikler ve Issue kapanış kontrolü.

## 5. Yürütme için önerilen sıra

1. GAL-ACC-001–010 dosyalarında eski alanların yeni şablonla tutarlı olduğunun doğrulanması.
2. GAL-ACC-011–025 için her test ID'ye özgün ContentDraft iddiası, atomik alt iddia, referans, insan onaylı Gold Label, gerekçe ve sınırlama bağlanarak ayrı execution kaydı oluşturulması.
3. GAL-ACC-026–029 için kontrollü test girdilerinin sabitlenmesi; bunların özgün ContentDraft çıktısı olmadığı açıkça belirtilmesi.
4. Tüm kayıtlar tamamlanınca AI Evaluator'ın sabit veri kümesi üzerinde tek kontrollü baseline çalıştırması.
5. Tahminlerin Gold Label'larla karşılaştırılması; accuracy, macro/per-class precision-recall-F1, confusion matrix ve NEEDS_REVIEW yönlendirmesinin raporlanması.
6. Sonuç raporu ve veri kümesi sınırlılıkları tamamlandıktan sonra Issue #1'in kapanış değerlendirmesi.

## 6. Sınırlamalar

- Dört özgün kaynak alıntısının tam metni eksik olduğundan quote-level source-groundedness bu Issue'da tamamlanmış sayılmaz; ilgili çalışma Issue #2 ile ilişkilidir.
- GAL-ACC-018 ve GAL-ACC-023 aynı birleşik iddiayı içerir. Factuality metriklerinde bağımsız örnek sayısı şişirilmemeli; ortak Ground Truth ve tekrar ilişkisi korunmalıdır.
- GAL-ACC-019 ve GAL-ACC-024 de aynı teras olgusunu paylaşır; bağlam farkı ayrıca raporlanmalı, bağımsız olgu gibi çift sayılmamalıdır.
- GAL-ACC-025'in üretim anındaki kaynak revizyonu kaydedilmediğinden `unknown_unverified` kararı bu sınırlamayla birlikte tutulmalıdır.
- AI Evaluator henüz çalıştırılmadı; bu aşamada evaluator başarısı veya SUT pass oranı raporlanamaz.

## 7. Güncel ilerleme ve sonuç

- GAL-ACC-001–010: 10 mevcut kayıt, sabit artefakt insan değerlendirmesi olarak standardize edildi.
- GAL-ACC-011–025: 15 ayrı `static_artifact_evaluation` kaydı oluşturuldu.
- GAL-ACC-026–029: Kontrollü evaluator challenge senaryoları ve Gold Label'lar mevcut; EUT yürütme kaydı/çıktısı henüz yok.
- AI Evaluator: tüm vakalarda `not_run`.

Böylece ContentDraft #7'nin özgün 25 iddiası için insan destekli factuality değerlendirmesi ve ayrı kayıtlar mevcuttur. Bu, AI Evaluator performansının ölçüldüğü anlamına gelmez. Kontrollü challenge seti, evaluator uygulaması/yürütmesi ve raporu tamamlanmadan Issue açık kalmalıdır.
