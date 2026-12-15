# Orchestrator Durum Makinesi ve Veri Sözleşmeleri

- Belge durumu: `draft_for_review`
- Sürüm: `0.1.0`
- Kapsam: AI Evaluation Automation Framework ilk pilotu — Issue #1 / factuality
- Üst mimari: `docs/ai-evaluation-automation-framework.md`
- Evaluator bileşeni: `docs/evaluator-design-specification.md`

## 1. Amaç ve sınırlar

Bu belge, Evaluation Orchestrator'ın bir değerlendirme çalışmasını hangi sırayla yürüteceğini, hangi koşullarda duracağını, nasıl devam edeceğini ve bileşenler arasında hangi veri sözleşmelerini kullanacağını tanımlar.

Orchestrator:
- iş akışının sırasını ve durumunu yönetir;
- her aşamanın giriş/çıkış koşullarını doğrular;
- deterministik kontrolleri ve Evaluator'ı uygun zamanda çağırır;
- insan incelemesi gerektiğinde kalıcı olarak bekler;
- çalıştırma, hata, karar ve geçiş geçmişini kaydeder.

Orchestrator:
- factuality veya source-groundedness kararını kendisi vermez;
- Gold Label üretmez veya değiştirmez;
- insan onayı yerine geçmez;
- eksik veriyi varsayımla tamamlamaz;
- bir çalıştırmayı yalnızca teknik çağrı başarılı oldu diye başarılı değerlendirme saymaz.

## 2. Tasarım kuralları

1. **Fail closed:** Zorunlu veri, kanıt, onay veya bütünlük kontrolü eksikse bir sonraki aşamaya geçilmez.
2. **Gold Label isolation:** Tahmin üretim aşaması Gold Label, insan gerekçesi ve beklenen sonucu alamaz.
3. **Append-only history:** Yeni deneme yeni execution/run kaydı üretir; önceki kayıt sessizce ezilmez.
4. **Idempotency:** Aynı iş adımı aynı idempotency key ile tekrar çağrıldığında ikinci bir mantıksal sonuç/yan etki üretmez.
5. **Bounded retries:** Yalnızca geçici teknik hatalar, sınırlı deneme sayısıyla tekrar denenebilir. Veri veya politika hataları otomatik retry edilmez.
6. **Durable pause/resume:** İnsan incelemesi beklenirken workflow durumu saklanır; karar gelince doğru checkpoint'ten devam eder.
7. **Version binding:** Onaylar ve tahminler, incelenen veri/kanıt/politika sürümlerine bağlanır.
8. **Separate outcomes:** Teknik execution status ile değerlendirme sonucu ayrı alanlardır.
9. **Traceability:** Her geçişin workflow_id, run_id, actor, timestamp ve reason bilgisi bulunur.
10. **No silent approval:** Zaman aşımı, eksik cevap veya sistem hatası onay kabul edilmez.

## 3. Workflow durumları

Bir evaluation workflow aşağıdaki ana durumlardan birinde bulunur:

| Durum | Anlamı | Devam koşulu |
|---|---|---|
| `DRAFT` | Değerlendirme tanımı hazırlanıyor | Tanım kaydedildi |
| `PREPARING` | Senaryo, artefakt ve kanıt paketleri hazırlanıyor | Hazırlık kontrolleri tamamlandı |
| `BLOCKED_READINESS` | Zorunlu hazırlık koşulu eksik/hatalı | Eksiklerin giderilmesi ve yeniden doğrulama |
| `READY` | Paket çalıştırmaya hazır | Orchestrator run başlatır |
| `RUNNING` | Deterministik ve/veya Evaluator adımları çalışıyor | Adım tamamlanır, inceleme gerekir veya hata oluşur |
| `WAITING_HUMAN_REVIEW` | İnsan kararı bekleniyor | Yetkili karar kaydedilir |
| `EVALUATION_COMPLETE` | Gerekli tahmin ve yürütmeler tamamlandı | Gold karşılaştırma önkoşulları doğrulanır |
| `METRICS_READY` | Metrikler ve hata analizi hesaplandı | Rapor oluşturulur |
| `REPORT_READY` | Rapor üretildi ve kontrol edildi | Yetkili tamamlanma kararı |
| `COMPLETED` | Workflow tamamlandı | Terminal |
| `FAILED` | Giderilemeyen teknik/iş akışı hatası | Yeni run veya kontrollü operatör müdahalesi |
| `CANCELLED` | Yetkili tarafından iptal edildi | Terminal |

`BLOCKED_READINESS`, `WAITING_HUMAN_REVIEW`, `FAILED` ve `CANCELLED` durumları birbirinden farklıdır. Hazırlık eksiği teknik hata değildir; insan incelemesi de teknik hata değildir.

## 4. İzin verilen durum geçişleri

| Mevcut durum | Olay / koşul | Sonraki durum |
|---|---|---|
| `DRAFT` | Evaluation definition kaydedildi | `PREPARING` |
| `PREPARING` | Readiness kontrolü başarısız | `BLOCKED_READINESS` |
| `BLOCKED_READINESS` | Eksikler giderildi, yeniden kontrol başladı | `PREPARING` |
| `PREPARING` | Tüm readiness kontrolleri geçti | `READY` |
| `READY` | Yeni run başlatıldı | `RUNNING` |
| `RUNNING` | İnsan incelemesi gerekli | `WAITING_HUMAN_REVIEW` |
| `WAITING_HUMAN_REVIEW` | İnceleme onaylandı / karar verildi | `RUNNING` |
| `WAITING_HUMAN_REVIEW` | İnceleme değişiklik istedi | `BLOCKED_READINESS` veya tanımlı yeniden hazırlık adımı |
| `RUNNING` | Gerekli execution'lar tamamlandı | `EVALUATION_COMPLETE` |
| `RUNNING` | Geçici hata ve retry bütçesi var | `RUNNING` (yeni attempt kaydı) |
| `RUNNING` | Kalıcı hata veya retry bütçesi tükendi | `FAILED` |
| `EVALUATION_COMPLETE` | Gold comparison ve metrikler hesaplandı | `METRICS_READY` |
| `METRICS_READY` | Rapor üretildi ve doğrulandı | `REPORT_READY` |
| `REPORT_READY` | Tamamlanma kriterleri sağlandı | `COMPLETED` |

Herhangi bir terminal durumdan (COMPLETED, FAILED, CANCELLED) aynı workflow'u geriye dönük değiştirmek yasaktır. Yeni çalışma gerekiyorsa yeni workflow/run açılır veya açıkça yeni bir evaluation revision oluşturulur.

İnsan kararı beklenirken workflow yeniden başlatılırsa aynı bekleyen approval isteği yüklenir; ikinci bir Gold Label veya yeni bir Evaluator tahmini üretilmez.

## 5. State machine görünümü

```mermaid
stateDiagram-v2
    [*] --> DRAFT
    DRAFT --> PREPARING: definition_saved
    PREPARING --> BLOCKED_READINESS: readiness_failed
    BLOCKED_READINESS --> PREPARING: remediation_started
    PREPARING --> READY: readiness_passed
    READY --> RUNNING: run_started
    RUNNING --> WAITING_HUMAN_REVIEW: review_required
    WAITING_HUMAN_REVIEW --> RUNNING: review_decision_recorded
    WAITING_HUMAN_REVIEW --> BLOCKED_READINESS: changes_requested
    RUNNING --> EVALUATION_COMPLETE: executions_complete
    RUNNING --> FAILED: fatal_error_or_retry_exhausted
    EVALUATION_COMPLETE --> METRICS_READY: gold_comparison_complete
    METRICS_READY --> REPORT_READY: report_validated
    REPORT_READY --> COMPLETED: completion_approved
    DRAFT --> CANCELLED
    PREPARING --> CANCELLED
    BLOCKED_READINESS --> CANCELLED
    READY --> CANCELLED
    RUNNING --> CANCELLED
    WAITING_HUMAN_REVIEW --> CANCELLED
```

Bu şema ana workflow'u gösterir. Tek tek test vakalarının execution, prediction ve review durumları kendi kayıtlarında ayrıca tutulur.

## 6. Readiness gate — çalıştırma öncesi zorunlu kontroller

Orchestrator `READY` durumuna yalnızca aşağıdaki kontrollerin kapsam dahilindeki tüm vakalarda geçmesiyle geçebilir:

### Dataset ve senaryo

- Her senaryonun benzersiz `test_id` değeri var.
- Issue kapsamındaki zorunlu etiketler ve senaryo türleri kontrol edilmiş.
- Senaryo dosyası/veri kümesi sürümü kayıtlı.
- Yinelenen veya ilişkili senaryolar işaretli; metrikte bağımsız örnek gibi yanlış ağırlıklandırılmıyor.
- Test edilen artefakt açıkça tanımlı ve değişmez referansı/hash'i mevcut.

### Evidence ve Gold Reference

- Her karar gerektiren senaryonun kanıt paketi var veya eksiklik açıkça `unknown_unverified` / review gerektiren bir test koşulu olarak tasarlanmış.
- Kanıt kimlikleri benzersiz ve referansları erişilebilir.
- Kanıt paketi sürümü ve hash'i kayıtlı.
- İnsan onayı zorunlu vakalarda Gold Label durumu `approved`.
- Evaluator input paketi Gold Label ve insan gerekçesi içermiyor.

### Execution ve policy

- Her senaryonun yürütme hedefi ve modu tanımlı.
- Yeni SUT üretiminin gerekli olup olmadığı belirtilmiş.
- Evaluator/prompt/policy sürümleri tanımlı.
- Retry limiti, timeout ve maliyet sınırı yapılandırılmış.
- Zorunlu insan inceleme politikası tanımlı.
- Aynı evaluation revision için açıkta çakışan bir run yok.

Readiness başarısızsa sistem eksik maddeleri kodlarıyla raporlar; Evaluator çağrısı yapmaz.

## 7. Yürütme sırası

İlk factuality pilotu için önerilen sıra:

1. Evaluation definition ve dataset revision yüklenir.
2. Readiness gate çalışır.
3. Test artefaktları ve kontrollü evidence bundle doğrulanır.
4. Deterministic validation çalışır.
5. Gold Label sızıntısı kontrol edilir.
6. AI Evaluator yalnızca Gold Label içermeyen input ile çağrılır.
7. Tahmin çıktısı şema ve evidence ID bütünlüğü açısından doğrulanır.
8. Politika gerektiriyorsa insan incelemesine yönlendirilir.
9. Gerekli tüm tahmin ve inceleme kayıtları tamamlanır.
10. Tahminler Gold Reference ile birleştirilir.
11. Metrikler ve hata analizi hesaplanır.
12. Rapor üretilir ve Issue kabul kriterleri kontrol edilir.

Human Gold Label hazırlığı bu sıradan önce tamamlanır. Evaluator tahminine yönelik sonradan insan incelemesi ise ayrı bir review türüdür; Gold Label'ı sessizce değiştiremez.

## 8. Yürütme hedefleri ve modları

Her execution kaydı aşağıdaki alanları kullanır:

- `execution_target`: `SUT_generation`, `static_artifact_evaluation`, `EUT_evaluation`, `human_review`, `deterministic_validation`, `metrics`
- `execution_mode`: `live`, `offline`, `replay`, `manual_review`
- `execution_status`: `not_run`, `running`, `completed`, `blocked`, `error`, `cancelled`
- `evaluation_outcome`: `PASS`, `FAIL`, `NEEDS_REVIEW`, `NOT_EVALUATED`

Bunlar birbirinin yerine kullanılamaz. Örneğin `execution_status=completed` ve `evaluation_outcome=FAIL` geçerli bir kombinasyondur.

## 9. Veri sözleşmeleri

Aşağıdaki örnekler kavramsal JSON sözleşmeleridir. Uygulama sırasında JSON Schema veya Pydantic modelleriyle makine tarafından doğrulanmalıdır.

### 9.1 Evaluation Definition

Bir Issue veya değerlendirme kapsamını tanımlar.

```json
{
  "evaluation_id": "EVAL-GALATA-ISSUE-001",
  "sut_id": "travel-content-ai-agent",
  "scope_id": "issue-1-factuality",
  "evaluation_dimension": "factuality",
  "dataset_revision": "galata-factuality-v1",
  "policy_version": "factuality-policy-0.1.0",
  "scenario_ids": ["GAL-ACC-001", "GAL-ACC-002"],
  "execution_plan": {
    "static_artifact_evaluation": true,
    "sut_generation": false,
    "evaluator_execution": true,
    "human_review": true
  }
}
```

### 9.2 Workflow Record

```json
{
  "workflow_id": "uuid",
  "evaluation_id": "EVAL-GALATA-ISSUE-001",
  "workflow_state": "PREPARING",
  "state_version": 1,
  "created_at": "2026-12-15T12:00:00Z",
  "updated_at": "2026-12-15T12:00:00Z",
  "current_step": "readiness_validation",
  "dataset_revision": "galata-factuality-v1",
  "policy_version": "factuality-policy-0.1.0",
  "trace_id": "uuid",
  "last_transition_reason": "evaluation_definition_saved"
}
```

### 9.3 Execution Record

```json
{
  "execution_id": "uuid",
  "workflow_id": "uuid",
  "test_id": "GAL-ACC-001",
  "execution_target": "EUT_evaluation",
  "execution_mode": "offline",
  "execution_status": "completed",
  "evaluation_outcome": "NOT_EVALUATED",
  "attempt": 1,
  "idempotency_key": "workflow-id:test-id:evaluator-version:input-hash",
  "input_hash": "sha256:...",
  "evidence_bundle_hash": "sha256:...",
  "evaluator_version": "0.1.0",
  "prompt_version": "factuality-evaluator-v1",
  "started_at": "2026-12-15T12:05:00Z",
  "completed_at": "2026-12-15T12:05:02Z",
  "prediction_id": "uuid",
  "error_code": null
}
```

### 9.4 Evaluator Prediction

Bu kayıt Gold Reference alanlarını içermez.

```json
{
  "prediction_id": "uuid",
  "execution_id": "uuid",
  "test_id": "GAL-ACC-001",
  "predicted_label": "correct",
  "decision_summary": "Short evidence-based explanation.",
  "evidence_ids": ["EVID-001"],
  "limitations": [],
  "human_review_required": false,
  "schema_valid": true,
  "created_at": "2026-12-15T12:05:02Z"
}
```

### 9.5 Human Review Request and Decision

İnceleme isteği belirli bir tahmin, Gold Label adayı veya veri düzeltmesine bağlanmalıdır. Hangi review türü olduğu açıkça belirtilir.

```json
{
  "review_id": "uuid",
  "workflow_id": "uuid",
  "test_id": "GAL-ACC-001",
  "review_type": "evaluator_prediction_review",
  "subject_record_id": "prediction-id",
  "review_status": "pending",
  "requested_at": "2026-12-15T12:06:00Z",
  "required_evidence_ids": ["EVID-001"],
  "policy_version": "factuality-policy-0.1.0"
}
```

```json
{
  "review_decision_id": "uuid",
  "review_id": "uuid",
  "decision": "approved",
  "reviewer_id": "reviewer-reference",
  "decided_at": "2026-12-15T12:30:00Z",
  "rationale": "Reviewer rationale.",
  "reviewed_subject_hash": "sha256:..."
}
```

`review_type` örnekleri: `gold_label_approval`, `evaluator_prediction_review`, `dataset_adjudication`, `report_signoff`. Bir review kararı başka türdeki onayın yerine geçmez.

### 9.6 Metric Result

```json
{
  "metric_run_id": "uuid",
  "workflow_id": "uuid",
  "dataset_revision": "galata-factuality-v1",
  "evaluator_version": "0.1.0",
  "comparison_population": "approved_gold_labels_only",
  "metrics": {
    "accuracy": null,
    "macro_f1": null,
    "per_class": {},
    "confusion_matrix": {},
    "review_recall": null
  },
  "excluded_cases": [],
  "limitations": [],
  "created_at": "2026-12-15T13:00:00Z"
}
```

Metrik değeri yeterli karşılaştırılabilir veri yoksa `null` kalır; sıfır olarak gösterilmez. Hariç tutulan/ilişkili vakalar raporda açıklanır.

### 9.7 Audit Event

```json
{
  "event_id": "uuid",
  "workflow_id": "uuid",
  "run_id": "uuid",
  "event_type": "state_transition",
  "from_state": "PREPARING",
  "to_state": "READY",
  "actor_type": "system",
  "actor_id": "orchestrator",
  "reason_code": "readiness_passed",
  "occurred_at": "2026-12-15T12:01:00Z",
  "trace_id": "uuid",
  "correlation_id": "uuid"
}
```

Audit event kayıtları geçmişi yeniden yazmak için değil, ne olduğunu açıklamak için tutulur.

## 10. Hata, retry ve devam etme politikası

| Hata türü | Davranış |
|---|---|
| Eksik senaryo/Gold Label/kanıt onayı | `BLOCKED_READINESS`; otomatik retry yok |
| Geçersiz şema veya evidence ID | Execution `error`; veri düzeltilmeden devam yok |
| Model sağlayıcısı geçici 429/5xx/timeout | Sınırlı exponential backoff; yeni attempt kaydı |
| Geçersiz LLM JSON/etiket | Sınırlı yapılandırılmış çıktı retry'si; sonra `NEEDS_REVIEW` veya `FAILED` policy |
| Gold Label sızıntısı | Güvenlik/policy ihlali; run bloklanır, audit event üretilir |
| İnsan incelemesi bekliyor | `WAITING_HUMAN_REVIEW`; süre dolması onay değildir |
| Retry bütçesi tükendi | `FAILED`; hata ve son checkpoint saklanır |

İlk MVP için varsayılan retry bütçesi en fazla 2 tekrar olarak önerilir; yapılandırılabilir olmalıdır. İnsan incelemesi için otomatik onay veya sessiz geçiş yoktur. Zaman aşımı halinde `review_expired` / `escalated` gibi açık bir sonuç kaydedilir ve yetkili karar olmadan devam edilmez.

## 11. Dashboard için olay ve durum modeli

Dashboard, kendi içinde ayrı gerçeklik üretmemelidir; workflow ve audit kayıtlarından türetilen görünümü sunmalıdır.

İlk sürümde gösterilecek durumlar:
- workflow state ve son geçiş nedeni;
- readiness kontrol listesi ve bloklayan maddeler;
- senaryo sayısı, tamamlanan/başarısız/bekleyen execution;
- Gold Label onay durumu;
- Evaluator prediction ve human review kuyruğu;
- son checkpoint, attempt ve hata bilgisi;
- metriklerin veri kapsamı ve sınırlamaları;
- rapor ve Issue tamamlanma durumu.

Her gösterge kaynak kayıt kimliğine geri izlenebilmelidir. Henüz çalıştırılmamış metrikler sıfır değil, `Not measured` olarak gösterilmelidir.

## 12. İlk pilot için kabul testleri

| ID | Senaryo | Beklenen davranış |
|---|---|---|
| ORCH-001 | Tüm readiness koşulları sağlanmış | Workflow READY olur |
| ORCH-002 | Zorunlu Gold Label onayı eksik | BLOCKED_READINESS; Evaluator çağrılmaz |
| ORCH-003 | Kanıt paketi hash'i değişmiş | Readiness başarısız; eski onay otomatik yeniden kullanılmaz |
| ORCH-004 | Evaluator input içinde Gold Label var | Run bloklanır; audit event oluşur |
| ORCH-005 | Aynı idempotency key ile aynı adım tekrar çağrılır | Aynı mantıksal sonuç döner; çift tahmin/yan etki oluşmaz |
| ORCH-006 | Model çağrısı geçici hata verir | Sınırlı retry ve attempt kaydı oluşur |
| ORCH-007 | Retry bütçesi tükenir | Workflow FAILED olur; hata korunur |
| ORCH-008 | Human review gerekir | Workflow WAITING_HUMAN_REVIEW olur |
| ORCH-009 | İnsan kararı gelmeden workflow yeniden başlatılır | Aynı bekleyen review yüklenir; onay varsayılmaz |
| ORCH-010 | İnsan review isteği zaman aşımına uğrar | Otomatik approve olmaz |
| ORCH-011 | Teknik execution başarılı ama tahmin yanlış | execution completed, evaluation outcome FAIL olabilir |
| ORCH-012 | İlişkili/duplicate senaryolar var | Metrik popülasyonu bunları bağımsız örnek gibi saymaz |
| ORCH-013 | Gold comparison tahmin kaydı tamamlanmadan istenir | İşlem reddedilir |
| ORCH-014 | Metrik için Gold Label sayısı yetersiz | Metrik null / not measured; sıfır gösterilmez |
| ORCH-015 | Tamamlanmış workflow yeniden çalıştırılır | Önceki kayıt korunur; yeni run/revision açılır |

## 13. Mevcut Issue #1 kayıtlarıyla uyumluluk

- GAL-ACC-001–029 senaryoları mevcut test kimliklerini korur.
- GAL-ACC-001–025 için mevcut statik artefakt incelemeleri SUT yeniden üretimi sayılmaz.
- GAL-ACC-026–029 kontrollü evaluator challenge senaryolarıdır; EUT execution kayıtları ayrıca oluşturulmalıdır.
- Mevcut execution kayıtlarında eksik olan SUT commit/hash/trace/token/cost bilgileri geriye dönük uydurulmaz.
- Daha önceki insan Gold Label onayları, dayandıkları kanıt ve artefakt değişmedikçe korunabilir; kanıt paketi değişirse yeniden inceleme gerekip gerekmediği değerlendirilir.
- AI Evaluator henüz çalıştırılmadığı için prediction ve performans metrikleri `not_run` / `not_measured` olarak kalır.

## 14. Açık uygulama kararları

Kodlamaya başlamadan önce aşağıdakiler gözden geçirilmelidir:
- [ ] Veri deposu seçimi ve append-only kayıt stratejisi.
- [ ] JSON Schema mı Pydantic mi (veya ikisinin rolleri).
- [ ] Workflow state persistence ve resume mekanizması.
- [ ] Retry/backoff ve timeout yapılandırması.
- [ ] İnsan review kimlik doğrulaması ve yetkilendirmesi.
- [ ] Kanıt ve artefakt hash algoritması/kanonikleştirme biçimi.
- [ ] İlk sürümde tek process/CLI mi, API servis mi olacağı.

Bu belge onaylanmadan Orchestrator uygulama koduna başlanmamalıdır.
