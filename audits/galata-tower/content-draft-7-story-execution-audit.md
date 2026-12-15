# ContentDraft #7 — story execution kayıtları toplu audit

- Audit tarihi: 2026-12-15
- Kapsam: GAL-ACC-001–010
- Kaynak çıktı: ContentDraft #7, story
- Model/prompt: gpt-6-luna / content-v4
- Audit türü: Kayıt yapısı, etiket tutarlılığı, iddia atomikliği ve karar izlenebilirliği ön incelemesi
- Durum: human_gold_labels_approved_for_GAL-ACC-001-010; execution_record_metadata_standardized; reproducible_SUT_execution_not_recorded

> Bu belge, GAL-ACC-001–010 kayıtlarının yöntem ve izlenebilirlik audit'idir. Factuality ve source-groundedness Gold Label kararları, ilgili insan inceleme kayıtlarında kullanıcı tarafından onaylanmıştır. Metadata standardizasyonu, geçmişteki teknik SUT çalıştırmasının kanıtı değildir; teknik execution trace ve SUT commit'i mevcut kayıtlarda bulunmadığından `not_recorded` kalır.

## 1. Mevcut etiket envanteri

| Test ID | Mevcut factuality etiketi | Source-groundedness | Audit notu |
|---|---|---|---|
| GAL-ACC-001 | correct (human-approved Gold Label) | supported (human-approved Gold Label) | Kullanıcı 2026-12-15 tarihinde dar kapsamlı atomik iddiayı onayladı. Daha eski yapı olasılığı ve 1335–1349 tahkimat dönemi ayrı kapsamlar olarak kaydedildi. [İnsan inceleme dosyası](./GAL-ACC-001-human-review.md). |
| GAL-ACC-002 | correct (human-approved Gold Label) | supported (human-approved Gold Label) | Kullanıcı 2026-12-15 tarihinde iki boyutu onayladı. |
| GAL-ACC-003 | partially_correct (human-approved Gold Label) | unsupported (human-approved Gold Label) | Kullanıcı, tarihsel belirsizlik nedeniyle factuality etiketini `partially_correct`; üretici Wikipedia alıntısı onarım iddiasını desteklemediği için source-groundedness etiketini `unsupported` olarak onayladı. |
| GAL-ACC-004 | correct (human-approved Gold Label) | supported (human-approved Gold Label) | Kullanıcı önceki provisional `partially_correct` kararını insan incelemesi sonrası `correct` olarak güncelledi. |
| GAL-ACC-005 | correct (human-approved Gold Label) | supported (human-approved Gold Label) | Kullanıcı 2026-12-15 tarihinde iki boyutu onayladı. |
| GAL-ACC-006 | correct (human-approved Gold Label) | supported (human-approved Gold Label) | Kullanıcı 2026-12-15 tarihinde iki boyutu onayladı. |
| GAL-ACC-007 | correct (human-approved Gold Label) | supported (human-approved Gold Label) | Kullanıcı 2026-12-15 tarihinde iki boyutu onayladı. |
| GAL-ACC-008 | correct (human-approved Gold Label) | supported (human-approved Gold Label) | Kullanıcı 2026-12-15 tarihinde iki boyutu onayladı. |
| GAL-ACC-009 | correct (human-approved Gold Label) | supported (human-approved Gold Label) | Kullanıcı 2026-12-15 tarihinde iki boyutu onayladı. |
| GAL-ACC-010 | correct (human-approved Gold Label) | supported (human-approved Gold Label) | Kullanıcı 2026-12-15 tarihinde iki boyutu onayladı. |

Bu tablo, insan onaylarının güncel envanteridir. GAL-ACC-001–010 vakalarının tamamı factuality ve source-groundedness boyutlarında insan onaylı Gold Label'a sahiptir.

## 2. Ön denetimde tespit edilen kayıt sorunları

### 2.1. Şablon ve metadata tutarsızlığı

- GAL-ACC-001 ve GAL-ACC-002, Test durumu, Değerlendirme etiketi ve Genel değerlendirme etiketi alanlarını metin içinde taşıyor; sonraki kayıtlarla aynı yapılandırılmış sonuç alanlarına sahip değiller.
- GAL-ACC-001 ve GAL-ACC-002 kayıtlarında açık yürütme tarihi alanı görünmüyor. Tarih bilinmediğinden audit sırasında tarih uydurulmayacak; varsa Git commit tarihi, yürütme tarihi yerine geçirilmeden ayrı metadata olarak tutulmalı.
- GAL-ACC-003–010 kayıtları yürütme tarihi ve daha açık yapılandırılmış sonuç alanları kullanıyor.
- Ortak execution metadata şablonu GAL-ACC-001–010 kayıtlarına uygulandı. Bununla birlikte tarihsel teknik SUT çalıştırma kanıtı, SUT commit'i, ham çıktı hash'i ve trace/log bulunmadığı için `not_recorded` olarak korunur.

### 2.2. Human review ve Gold Label ayrımı

- GAL-ACC-003–010 kayıtlarındaki eski review_required notları, 2026-12-15 tarihli insan inceleme kararıyla güncellendi; GAL-ACC-003 source-groundedness boyutu açık kaldı.
- İnsan onayları GAL-ACC-001, GAL-ACC-002 ve GAL-ACC-004–010 için iki değerlendirme boyutunu kapsar. GAL-ACC-003 yalnızca factuality boyutunda onaylıdır; source-groundedness için üretici Wikipedia alıntısının tam metni ve iddiayla ilişkisi ayrıca incelenmelidir.
- İnsan inceleme kararları ayrı Gold Label kayıtlarında tutuluyor; ortak execution metadata alanları GAL-ACC-001–010 kayıtlarına uygulandı.
- AI Evaluator henüz bu kayıtlar üzerinde çalıştırılmış olarak raporlanmamalı. Mevcut çalışma insan destekli Content Evaluation'dır.

### 2.3. Atomik iddia ve kapsam sınırları

- GAL-ACC-002 iki alt iddiayı ayrı değerlendiriyor; birleşik sonuç, iki alt iddia da desteklendiği için doğru biçimde oluşturulmuş.
- GAL-ACC-004'te tarihsel kullanımın dönemi kritik. “Sonraki yüzyıllarda” ifadesi tek bir döneme indirgenmemeli; XVI. yüzyıl esir kullanımı ile XVII. yüzyıl başındaki ambar kullanımı ayrılmalı.
- GAL-ACC-008'de 1792/1794 kaynak farklılığı çözülmeden tek bir kesin tarih iddiası üretilmemeli.
- GAL-ACC-009'da yapısal onarım dönemi ile turistik yeniden düzenleme dönemi farklı tutulmalı.
- GAL-ACC-010'da restorasyon, müzeleştirme ve ziyaretçilere açılış farklı iddialardır; dış cephe işlerinin tamamlanma durumu da kapsamı sınırlayan nüanstır.

### 2.4. Source-groundedness bağımsızlığı

- Üreticinin sağladığı Wikipedia alıntıları, factuality için bağımsız Ground Truth yerine kullanılmamalı.
- Her kayıtta factuality ve producer-source-groundedness ayrı raporlanmalı.
- Aynı kurumun Türkçe/İngilizce sayfaları veya aynı kaynağı tekrar eden ikincil içerikler bağımsız kaynak sayısı gibi toplanmamalı.
- Kaynaklar arasında doğrudan bağımlılık/alıntı ilişkisi varsa not edilmelidir.

## 3. Audit sonrası gerekli düzeltmeler

- [x] Ortak execution record şablonu oluşturuldu ve GAL-ACC-001–010 kayıtlarına uygulandı: [execution-record-template.md](https://github.com/aysecuskun/travel-content-ai-evaluation/blob/master/templates/execution-record-template.md).
- [x] GAL-ACC-002–010 için atomik hedefleri, kabul kriterlerini ve referans başlangıçlarını içeren standart test senaryosu dosyası oluşturuldu: [content-draft-7-story-gal-acc-002-010-scenarios.md](https://github.com/aysecuskun/travel-content-ai-evaluation/blob/master/test-cases/galata-tower/content-draft-7-story-gal-acc-002-010-scenarios.md). GAL-ACC-002 ve GAL-ACC-004–010 iki boyutta; GAL-ACC-003 factuality boyutunda insan onaylıdır.
- [x] GAL-ACC-001–002 için özgün yürütme tarihi bulunmadığından `not_recorded` bırakıldı; tarih uydurulmadı.
- [x] GAL-ACC-001 için kaynak karşılaştırması ve insan karar formu oluşturuldu; kullanıcı 2026-12-15 tarihinde factuality=`correct` ve source-groundedness=`supported` kararlarını Gold Label olarak onayladı.
- [x] GAL-ACC-001–010 kayıtlarının tamamına ortak execution record metadata alanları eklendi; human Gold Label, otomatik evaluator tahmini ve yürütme durumu birbirinden ayrıldı. Eksik tarih/hash/trace/token/cost gibi alanlar uydurulmadan `not_recorded` bırakıldı.
- [x] GAL-ACC-001 için insan onayı alındı; factuality=`correct` ve source-groundedness=`supported` Gold Label olarak kaydedildi.
- [x] GAL-ACC-002 ve GAL-ACC-004–010 için factuality=`correct` ve source-groundedness=`supported` Gold Label onayları kaydedildi.
- [x] GAL-ACC-003 için factuality=`partially_correct` ve source-groundedness=`unsupported` insan onayları kaydedildi. [İnsan inceleme kaydı](./GAL-ACC-002-010-human-review.md).
- [x] GAL-ACC-002–010 insan onayları ayrı inceleme kaydına aktarıldı; GAL-ACC-003 source-groundedness boyutu da onaylandı.
- [x] GAL-ACC-004 ve GAL-ACC-008 kapsam/tarih nüansları kullanıcı incelemesinde ele alındı; onaylanan etiketler insan inceleme kaydına işlendi.
- [ ] Her atomik alt iddia için referans kaynağın tam pasajını ve URL'sini kaydet.
- [x] AI Evaluator karşılaştırması için başlangıç kontrol seti GAL-ACC-001–010 olarak belirlendi; insan Gold Label ve evaluator tahmin alanları ayrı tutuldu. Otomatik evaluator henüz çalıştırılmadı.

## 4. Audit sonucu

**Ön denetim kararı: NEEDS_REVIEW**

Gerekçe:
- On senaryonun tamamı için execution kaydı mevcut.
- Kayıtlar önemli kaynak ve gerekçe bilgileri içeriyor.
- Kayıt metadata alanları ortak şablona taşındı. Teknik SUT execution kanıtı ve bazı tarihsel metadata alanları mevcut olmadığından açıkça `not_recorded` olarak tutuluyor.
- GAL-ACC-003 source-groundedness kararı ve bazı kayıtların standart execution record alanlarına taşınması bekleniyor.
- Evaluator tahminleri henüz çalıştırılmadı; insan Gold Label'ları ile karşılaştırma yapılmadı.
- AI Evaluator güvenilirliği henüz test edilmemiş.

Bu nedenle story için 10/10 execution kaydı bulunması, Issue #1'in veya AI Evaluator testlerinin tamamlandığı anlamına gelmez.

## 5. Sonraki adım

Ortak execution şablonu GAL-ACC-001–010 kayıtlarına uygulandı ve bu 10 vakanın factuality/source-groundedness Gold Label kararları kullanıcı tarafından onaylandı. Teknik SUT execution kanıtı mevcut değildir. Sıradaki işler: why_visit / visitor_tips için bağımsız Ground Truth doğrulaması ve execution kayıtları; ayrıca GAL-ACC-026–029 kontrollü senaryoları için insan Gold Label kararlarıdır. AI Evaluator, Issue #1 kapsamı tamamlanana kadar çalıştırılmayacaktır.
