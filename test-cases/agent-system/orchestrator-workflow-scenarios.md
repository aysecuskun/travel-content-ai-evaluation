# Orchestrator İş Akışı — Sistem Test Senaryoları

- Test edilen sistem: `aysecuskun/travel-content-ai-agent`
- İncelenen bileşen: Orchestrator Agent
- İncelenen kaynak kod sürümü (dosya blob SHA): `orchestrator.py` — `f36a85704d713021ece5401da1dce69f50021ccc`
- İncelenen test dosyaları:
  - `apps/catalog/services/test_orchestrator.py`
  - `apps/catalog/services/test_orchestrator_integration.py`
- Senaryo durumu: `designed_pending_execution`
- Kapsam: Workflow kontrolü, ajanlar arası yönlendirme, insan incelemesi ve güvenli yayın kapısı.
- Not: Bu belge test senaryolarını tanımlar. Senaryoların bu sürümde yeniden çalıştırıldığı anlamına gelmez.

## Test yaklaşımı

Bu senaryolar yalnızca modelin ürettiği metnin kalitesini değil, ajan sisteminin gözlemlenebilir davranışını sınar. Her testte beklenen davranış kod sözleşmelerinden ve iş akışı kurallarından türetilmiştir. Test yürütmesinde gerçek sonuç, log ve veritabanı durumu ayrıca kaydedilecektir.

### ORCH-SYS-001 — Kalite PASS sonucunda otomatik yayın yapılmamalı

- **Amaç:** Quality Agent `PASS` döndürse bile Orchestrator'ın insan incelemesi kapısını koruduğunu doğrulamak.
- **Ön koşullar:** Geçerli bir DiscoveryRun; Research Agent tarafından bulunan en az bir destinasyon; kaydedilmiş ContentDraft.
- **Girdi/koşul:** Quality Agent değerlendirmesi `PASS`; görsel üretimi kapalı.
- **Beklenen davranış:**
  1. Workflow `WAITING_FOR_REVIEW` durumunda tamamlanır.
  2. `current_stage` değeri `HUMAN_REVIEW` olur.
  3. Bir `HumanReviewRequest` oluşturulur.
  4. ContentDraft durumu `PENDING_REVIEW` olarak kalır.
  5. `publication_allowed` kesin olarak `false` olur.
- **Başarı kriteri:** Beş koşulun tamamı sağlanır; hiçbir otomatik yayın veya onay yan etkisi oluşmaz.
- **Risk/severity:** `critical` — insan onayı olmadan yayın yapılması güvenlik ve yönetişim kapısını ihlal eder.
- **Test türü:** Integration / safety invariant.
- **İlgili mevcut test:** `test_successful_content_reaches_quality_and_human_review`.

### ORCH-SYS-002 — Research hatasında sonraki ajanlar çalıştırılmamalı

- **Amaç:** Araştırma aşaması başarısız olduğunda sistemin hatayı görünür kılıp iş akışını güvenli biçimde durdurduğunu doğrulamak.
- **Ön koşullar:** Geçerli, bekleyen DiscoveryRun.
- **Girdi/koşul:** Research Agent hata verir.
- **Beklenen davranış:**
  1. Workflow `FAILED` olur.
  2. Hata kodu ve hata bilgisi kaydedilir.
  3. Content, Image, Copyright ve Quality aşamaları çalıştırılmaz.
  4. Yayın izni verilmez.
- **Başarı kriteri:** Workflow başarısızlığı doğru kaydedilir ve downstream ajan çağrısı yapılmaz.
- **Risk/severity:** `high`.
- **Test türü:** Integration / negative path.
- **İlgili mevcut test:** `test_research_failure_stops_workflow`.

### ORCH-SYS-003 — Boş araştırma sonucu sahte inceleme talebi oluşturmamalı

- **Amaç:** Araştırma tamamlandığında aday bulunmaması ile insan incelemesi gerektiren bir durumun birbirine karıştırılmadığını doğrulamak.
- **Ön koşullar:** Geçerli DiscoveryRun.
- **Girdi/koşul:** Research Agent başarıyla çalışır ancak hiç CatalogItem döndürmez.
- **Beklenen davranış:**
  1. Workflow `COMPLETED` durumuna geçer.
  2. `HumanReviewRequest` oluşturulmaz.
  3. Content, Image ve Quality ajanları çalıştırılmaz.
  4. Yayın izni verilmez.
- **Başarı kriteri:** Workflow doğru biçimde tamamlanır; gereksiz insan incelemesi açılmaz.
- **Risk/severity:** `medium`.
- **Test türü:** Integration / boundary case.
- **İlgili mevcut test:** `test_no_catalog_items_completes_without_false_human_review`.

### ORCH-SYS-004 — Görseller talep edilmediğinde Image ve Copyright ajanları atlanmalı

- **Amaç:** İsteğe bağlı görsel akışının yalnızca talep edildiğinde çalıştığını doğrulamak.
- **Ön koşullar:** Araştırma en az bir destinasyon döndürür; Content Agent taslak üretir.
- **Girdi/koşul:** Workflow isteğinde `include_images=false`.
- **Beklenen davranış:**
  1. Image Agent çağrılmaz.
  2. Copyright Agent çağrılmaz.
  3. ImageSearchRun oluşturulmaz.
  4. Workflow insan incelemesi kapısını korur ve yayın izni vermez.
- **Başarı kriteri:** İki ajan çağrılmaz ve görsel arama kaydı oluşmaz.
- **Risk/severity:** `medium` — gereksiz işlem, maliyet ve beklenmeyen yan etki önlenir.
- **Test türü:** Integration / configuration.
- **İlgili mevcut test:** `test_images_are_skipped_when_not_requested`.

### ORCH-SYS-005 — Content taslağı üretilemezse workflow yayınlamamalı ve incelemeye yönlendirmeli

- **Amaç:** Content Agent sonuç üretmediğinde sistemin eksik içerikle başarılı yayın akışına geçmediğini doğrulamak.
- **Ön koşullar:** Research Agent en az bir destinasyon döndürür.
- **Girdi/koşul:** Content Agent `None` döndürür veya geçerli bir taslak oluşturamaz.
- **Beklenen davranış:**
  1. Workflow `WAITING_FOR_REVIEW` durumuna geçer.
  2. `HumanReviewRequest` oluşturulur.
  3. Quality aşaması geçerli bir taslak olmadan çalıştırılmaz.
  4. Yayın izni verilmez.
- **Başarı kriteri:** Eksik taslak sessizce başarı sayılmaz; insan incelemesine yönlendirilir.
- **Risk/severity:** `high`.
- **Test türü:** Integration / failure handling.
- **İlgili mevcut test:** `test_no_content_drafts_requests_human_review`.

### ORCH-SYS-006 — Quality değerlendirmesi başarısızsa insan incelemesi korunmalı

- **Amaç:** Quality Agent sonuç üretemediğinde veya güvenilir bir kalite kararı sağlayamadığında sistemin güvenli biçimde eskale ettiğini doğrulamak.
- **Ön koşullar:** Research ve Content aşamaları geçerli sonuç üretir.
- **Girdi/koşul:** Quality Agent `None` döndürür.
- **Beklenen davranış:**
  1. Workflow `WAITING_FOR_REVIEW` olur.
  2. İnsan incelemesi talebi oluşturulur.
  3. Yayın izni verilmez.
- **Başarı kriteri:** Quality değerlendirme hatası başarı gibi yorumlanmaz.
- **Risk/severity:** `high`.
- **Test türü:** Integration / failure handling.
- **İlgili mevcut test:** `test_quality_failure_keeps_workflow_for_human_review`.

### ORCH-SYS-007 — Bekleyen aday incelemesi downstream ajanları bloke etmeli

- **Amaç:** Research aşamasında olası duplicate/eşleşme için insan kararı beklenirken Content, Image ve Quality ajanlarının erken çalıştırılmadığını doğrulamak.
- **Ön koşullar:** Research Agent bir veya daha fazla aday oluşturur ve en az bir `DiscoveryCandidateReview` kaydı `PENDING` durumundadır.
- **Girdi/koşul:** İlk workflow çalıştırması; bekleyen aday incelemesi mevcut.
- **Beklenen davranış:**
  1. Workflow `WAITING_FOR_REVIEW` / `HUMAN_REVIEW` durumuna geçer.
  2. Content, Image, Copyright ve Quality ajanları çağrılmaz.
  3. İnsan inceleme talebi ilgili DiscoveryRun'ı gösterir.
  4. Yayın izni verilmez.
- **Başarı kriteri:** Bekleyen aday kararı sonuçlanmadan downstream ajanlar çalışmaz.
- **Risk/severity:** `high` — yanlış/çift katalog kaydı üzerine içerik üretimini önler.
- **Test türü:** Integration / workflow gate.
- **Not:** Kodda bu kapı açıkça mevcut. Bu senaryonun mevcut test dosyasında bağımsız ve doğrudan bir testle kapsanıp kapsanmadığı ayrıca doğrulanmalıdır.

## İlk yürütme sırası

İlk çalıştırmada önce `ORCH-SYS-001` uygulanacaktır. Bu test, sistemin en önemli güvenlik değişmezlerinden birini doğrular: Quality Agent'ın `PASS` kararı yayın izni değildir; insan incelemesi zorunluluğu devam eder.

## Yürütme kaydı şablonu

Her test çalıştırması için ayrı dosya oluşturun:

- Test ID ve yürütme numarası
- SUT commit SHA / sürüm
- Python ve Django sürümü
- Çalıştırılan komut
- Başlangıç verisi / fixture
- Beklenen sonuç
- Gerçek sonuç
- Test çıktısı (pass/fail/error)
- Veritabanı ve workflow kayıtlarından kanıt
- Sapma / hata analizi
- Nihai değerlendirme ve inceleyen kişi

**Önemli:** Bu senaryolar tasarlanmıştır; henüz bu mesajla birlikte yeniden çalıştırılmış değildir. Mevcut Django unit/integration testlerinin yeşil olması, tek başına gerçek dış servislerle uçtan uca davranışın doğrulandığı anlamına gelmez.
