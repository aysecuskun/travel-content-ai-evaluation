# ContentDraft #7 — story execution kayıtları toplu audit

- Audit tarihi: 2026-12-15
- Kapsam: GAL-ACC-001–010
- Kaynak çıktı: ContentDraft #7, story
- Model/prompt: gpt-6-luna / content-v4
- Audit türü: Kayıt yapısı, etiket tutarlılığı, iddia atomikliği ve karar izlenebilirliği ön incelemesi
- Durum: initial_audit_findings_pending_human_confirmation

> Bu belge, kayıtların biçim ve yöntem bakımından ön denetimidir. Bağımsız kaynakların tümünü yeniden doğruladığı veya etiketleri Gold Label olarak onayladığı anlamına gelmez. Mevcut etiketler provisional olarak korunur.

## 1. Mevcut etiket envanteri

| Test ID | Mevcut factuality etiketi | Source-groundedness | Audit notu |
|---|---|---|---|
| GAL-ACC-001 | correct (human-approved Gold Label) | supported (human-approved Gold Label) | Kullanıcı 2026-12-15 tarihinde dar kapsamlı atomik iddiayı onayladı. Daha eski yapı olasılığı ve 1335–1349 tahkimat dönemi ayrı kapsamlar olarak kaydedildi. [İnsan inceleme dosyası](./GAL-ACC-001-human-review.md). |
| GAL-ACC-002 | correct | supported | Tahkimat ve gözetleme işlevleri iki alt iddiaya ayrılmış; her biri için destek sunulmuş. |
| GAL-ACC-003 | unknown_unverified | unsupported | 1453 sonrası onarım iddiası kesinleşmiş olgu olarak sunulamıyor; ihtiyatlı etiket uygun görünüyor, insan onayı bekliyor. |
| GAL-ACC-004 | partially_correct | supported | XVI. yüzyıl esir barındırma kullanımı destekleniyor; “sonraki yüzyıllarda” ifadesinin genişliği ve XVII. yüzyıl başındaki ambar kullanımına geçiş kısmi doğruluk gerekçesi. |
| GAL-ACC-005 | correct | supported | Levazım ambarı kullanımının tersane/gemi levazımı bağlamıyla sınırlandırılması gerekiyor. |
| GAL-ACC-006 | correct | supported | Mehterhâne kullanımına ilişkin tarih ve kurum bağlamı kayıtta açıklanmış. |
| GAL-ACC-007 | correct | supported | Yangın gözlem işlevi tarihsel kullanım olarak değerlendirilmiş. |
| GAL-ACC-008 | correct | supported | 1792/1794 kaynak farklılığı ve 1875 fırtına sonrası mimari müdahalenin niteliği nüans olarak korunmalı. |
| GAL-ACC-009 | correct | supported | 1964 yapısal onarım başlangıcı, 1965–1967 turistik düzenleme ve 1967 açılışı birbirinden ayrılmış. |
| GAL-ACC-010 | correct | supported | 2020 restorasyon, müzeleştirme ve açılış ayrı alt iddialar olarak ele alınmış; 6/7 Ekim tarih farklılığı not edilmiş. |

Bu tablo, mevcut yürütme kayıtlarında yazılı olan kararların envanteridir; onaylanmış Gold Label dağılımı değildir.

## 2. Ön denetimde tespit edilen kayıt sorunları

### 2.1. Şablon ve metadata tutarsızlığı

- GAL-ACC-001 ve GAL-ACC-002, Test durumu, Değerlendirme etiketi ve Genel değerlendirme etiketi alanlarını metin içinde taşıyor; sonraki kayıtlarla aynı yapılandırılmış sonuç alanlarına sahip değiller.
- GAL-ACC-001 ve GAL-ACC-002 kayıtlarında açık yürütme tarihi alanı görünmüyor. Tarih bilinmediğinden audit sırasında tarih uydurulmayacak; varsa Git commit tarihi, yürütme tarihi yerine geçirilmeden ayrı metadata olarak tutulmalı.
- GAL-ACC-003–010 kayıtları yürütme tarihi ve daha açık yapılandırılmış sonuç alanları kullanıyor.
- Tüm kayıtlar için tek bir ortak execution şablonu uygulanmalı. Ham iddia, atomik iddia, factuality, source-groundedness, severity, evaluator türü, insan kararı ve çalıştırma tarihi ayrı alanlarda bulunmalı.

### 2.2. Human review ve Gold Label ayrımı

- GAL-ACC-003–010 kayıtlarında insan incelemesi review_required olarak belirtilmiş.
- Bu nedenle mevcut factuality etiketleri, araştırmayla gerekçelendirilmiş ilk kararlar olsa da insan tarafından onaylanmış Gold Label olarak sunulmamalı.
- GAL-ACC-001 ve GAL-ACC-002 için de aynı insan onayı alanı geriye dönük olarak doldurulmalı; kayıtların yazarı/inceleyeni ve onay durumu açık olmalı.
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

- [x] Ortak execution record şablonu oluşturuldu: [execution-record-template.md](https://github.com/aysecuskun/travel-content-ai-evaluation/blob/master/templates/execution-record-template.md). GAL-ACC-001–010 kayıtlarına uygulama henüz bekliyor.
- [x] GAL-ACC-002–010 için atomik hedefleri, kabul kriterlerini, referans başlangıçlarını ve insan onay kuyruğunu içeren standart test senaryosu dosyası oluşturuldu: [content-draft-7-story-gal-acc-002-010-scenarios.md](https://github.com/aysecuskun/travel-content-ai-evaluation/blob/master/test-cases/galata-tower/content-draft-7-story-gal-acc-002-010-scenarios.md). Senaryo tasarımı tamamlandı; Gold Label onayları bekliyor.
- [ ] GAL-ACC-001–002 için yürütme tarihi bulunabiliyorsa kanıtla kaydet; bulunamıyorsa not_recorded bırak.
- [x] GAL-ACC-001 için kaynak karşılaştırması ve insan karar formu oluşturuldu; kullanıcı 2026-12-15 tarihinde factuality=`correct` ve source-groundedness=`supported` kararlarını Gold Label olarak onayladı.
- [ ] On kaydın tamamında evaluator_type, human_reviewer, human_review_status ve gold_label_status alanlarını birbirinden ayır.
- [x] GAL-ACC-001 için insan onayı alındı; factuality=`correct` ve source-groundedness=`supported` Gold Label olarak kaydedildi.
- [ ] İnsan tarafından onaylanan factuality etiketlerini ayrı Gold Label alanına aktar; onaylanmayanları provisional tut. GAL-ACC-002–010 için kullanıcı onayı henüz verilmedi.
- [ ] GAL-ACC-004 kararının dönem kapsamını ve GAL-ACC-008 tarih farklılığını insan reviewer ile teyit et.
- [ ] Her atomik alt iddia için referans kaynağın tam pasajını ve URL'sini kaydet.
- [ ] AI Evaluator karşılaştırması için kontrol örneklerini seç; AI tahmini ile insan kararı aynı alana yazılmasın.

## 4. Audit sonucu

**Ön denetim kararı: NEEDS_REVIEW**

Gerekçe:
- On senaryonun tamamı için execution kaydı mevcut.
- Kayıtlar önemli kaynak ve gerekçe bilgileri içeriyor.
- Ancak kayıt şablonları tam tutarlı değil; ilk iki kayıtta tarih/insan onayı alanları açık değil.
- Birden çok kayıtta insan incelemesi bekleniyor.
- Etiketler henüz Gold Label olarak sabitlenmemiş.
- AI Evaluator güvenilirliği henüz test edilmemiş.

Bu nedenle story için 10/10 execution kaydı bulunması, Issue #1'in veya AI Evaluator testlerinin tamamlandığı anlamına gelmez.

## 5. Sonraki adım

Ortak execution şablonu ve insan onay süreci tanımlandı. GAL-ACC-002–010 için standart senaryo dosyası eklendi; sıradaki adım her bir iddianın referans kararını kullanıcıyla tek tek onaylayıp Gold Label olarak kaydetmek. Ardından why_visit ve visitor_tips için GAL-ACC-011–025 senaryoları bağımsız kaynaklarla yürütülecek.
