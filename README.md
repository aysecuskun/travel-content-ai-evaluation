# Travel Content AI Evaluation

**Bağımsız bir yapay zekâ değerlendirme çerçevesi | An independent AI evaluation framework**

---

# Türkçe

## Proje hakkında

Travel Content AI Evaluation; yapay zekâ uygulamalarının, LLM tabanlı sistemlerin ve ajan iş akışlarının doğruluğunu, güvenilirliğini, tutarlılığını ve operasyonel davranışını ölçmek için geliştirilen bağımsız bir değerlendirme projesidir.

Amaç yalnızca yapay zekâ çıktısı üretmek değil; bu çıktının hangi kanıtlara dayandığını, belirsizliği nasıl yönettiğini, talimatlara uyup uymadığını ve tüm sistemin beklenen şekilde çalışıp çalışmadığını ölçülebilir ve tekrarlanabilir biçimde değerlendirmektir.

## Temel hedefler

- Üretilen iddiaların olgusal doğruluğunu değerlendirmek.
- Desteklenmeyen iddiaları ve olası halüsinasyonları belirlemek.
- Kaynakların iddiaları gerçekten destekleyip desteklemediğini incelemek.
- Tekrarlanan çıktılar arasındaki tutarlılığı ölçmek.
- Prompt ve talimatlara uyumu test etmek.
- Çok dilli içerik kalitesini değerlendirmek.
- Adversarial ve uç durum senaryoları tasarlamak.
- Model ve prompt değişikliklerinden kaynaklanan regresyonları tespit etmek.
- Token kullanımı, API maliyeti ve yanıt süresini izlemek.
- Ajan davranışlarını ve uçtan uca iş akışlarını doğrulamak.
- AI Evaluator'ın kendi kararlarının doğruluğunu insan onaylı referanslarla ölçmek.

## Değerlendirme alanları

| Alan | Değerlendirilen konu |
|---|---|
| İçerik doğruluğu | İddiaların olgusal doğruluğu ve kapsamı |
| Kaynak temellendirme | Kaynakların iddiaları doğrudan desteklemesi |
| Halüsinasyon | Kanıtsız veya uydurulmuş bilgi üretimi |
| Çıktı tutarlılığı | Tekrarlanan üretimlerdeki farklılıklar |
| Çok dilli kalite | Farklı dillerde doğruluk ve anlatım kalitesi |
| Talimat uyumluluğu | Sistem ve kullanıcı talimatlarına uyum |
| Adversarial testler | Çelişkili, yanıltıcı ve uç girdilere dayanıklılık |
| Ajan sistemi | Ajan yönlendirmesi, aşamalar ve insan inceleme kapıları |
| Regresyon | Model/prompt değişikliklerinin kaliteye etkisi |
| Maliyet ve performans | Token, API maliyeti ve gecikme |

## Değerlendirme yaklaşımı

Projede birden fazla yöntem birlikte kullanılır:

1. **Deterministik kontroller:** Şema, format, zorunlu alan ve önceden tanımlanmış kurallar.
2. **Kanıta dayalı değerlendirme:** İddiaların bağımsız referanslar ve kaynaklarla karşılaştırılması.
3. **LLM destekli değerlendirme:** Anlam ve bağlam gerektiren kararlar.
4. **İnsan değerlendirmesi:** Belirsiz, çelişkili, öznel veya yüksek etkili kararların incelenmesi.
5. **AI Evaluator değerlendirmesi:** Otomatik değerlendiricinin tahminlerinin insan onaylı Gold Label kayıtlarıyla karşılaştırılması.

AI Evaluator'ın tahmini Gold Label yerine geçmez. Değerlendiricinin kendisi de ayrıca test edilir.

## İki değerlendirme katmanı

- **System Under Test (SUT):** Test edilen yapay zekâ uygulaması. İçerik üretimi, araştırma, görsel, telif, kalite ve orkestrasyon davranışları bu katmanda değerlendirilir.
- **Evaluator Under Test (EUT):** SUT çıktısını değerlendiren otomatik değerlendirici. EUT'nin doğruluğu, insan onaylı referans kararlarla ölçülür.

SUT'nin başarılı çalışması, EUT'nin doğru karar verdiğini kanıtlamaz. Bu iki sonuç ayrı raporlanır.

## Test iş akışı

Her değerlendirme Issue'sunda aşağıdaki sıra izlenir:

1. Tüm etiketler ve kapsam için test senaryoları tamamlanır.
2. Senaryo kapsamı, tekrarlar ve eksikler gözden geçirilir.
3. İnsan incelemesi gerektiren durumlar belirlenir.
4. Gerekli Gold Label kararları insan tarafından onaylanır.
5. Bağımsız Ground Truth ve referans kanıtlar doğrulanır.
6. Testler yürütülür ve kayıt altına alınır.
7. Issue kapsamındaki test seti tamamlandıktan sonra AI Evaluator çalıştırılır.
8. Evaluator performansı ölçülür ve Issue raporu hazırlanır.

## İlk çalışan bileşen

Framework'ün ilk Python bileşeni Readiness Validator'dır. Değerlendirme paketinin çalıştırmaya hazır olup olmadığını; senaryo kimlikleri, artefakt/kanıt referansları, insan onayı, Gold Label izolasyonu ve runtime ayarları üzerinden kontrol eder.

Geliştirme kurulumu ve test komutları:

```bash
python -m pip install -e ".[dev]"
python -m pytest
```

İlk uygulama ve veri sözleşmeleri:
- [Proje klasör yapısı](docs/project-structure.md)
- [Readiness Validator](docs/readiness-validator.md)
- [Deterministic Validator](docs/deterministic-validator.md)
- [Deterministic Validator](docs/deterministic-validator.md)
- [Orchestrator durum makinesi ve veri sözleşmeleri](docs/orchestrator-state-machine-and-data-contracts.md)
- [Örnek evaluation paketi](examples/minimal-evaluation-package.json)

Bu ilk sürüm henüz Evaluator çalıştırmaz, Gold Label doğruluğunu değerlendirmez veya dashboard sunmaz. Yalnızca çalıştırma öncesi readiness kontrollerini yapar.

## Depo yapısı

- **datasets/** — Değerlendirme girdileri ve referans veri kayıtları.
- **test-cases/** — Test senaryoları ve yürütme kayıtları.
- **audits/** — İnsan incelemeleri ve denetim raporları.
- **templates/** — Standart kayıt şablonları.
- **EVALUATION_STANDARD.md** — Etiketleri, karar kurallarını ve metrikleri tanımlayan temel standart.

## İlgili proje

[Travel Content AI Agent](https://github.com/aysecuskun/travel-content-ai-agent) içerik ve ajan iş akışlarını üretir/yürütür. Bu depo ise söz konusu sistemin çıktılarını ve davranışlarını bağımsız olarak değerlendirir.

## Geliştirme durumu

Proje aktif geliştirme ve değerlendirme tasarımı aşamasındadır. İlk pilot çalışma Galata Kulesi / ContentDraft #7 üzerinden yürütülmektedir. Issue #1 henüz tamamlanmamıştır; senaryo tasarımı, referans doğrulama, teknik yürütme ve AI Evaluator ölçümü ayrı aşamalar olarak takip edilir.

## Temel ilkeler

- Varsayım yerine kanıt.
- Olgusal doğruluk ile kaynak desteğini ayrı değerlendirme.
- İnsan Gold Label'ı ile AI tahminini birbirine karıştırmama.
- Belirsizliği yanlışlık olarak etiketlememe.
- Tekrarlanabilir ve izlenebilir kayıtlar.
- Başarısız ve belirsiz sonuçları da raporlama.
- Sınırlılıkları açıkça belirtme.

## Lisans

Lisans seçimi henüz kesinleştirilmemiştir.

---

# English

## About the project

Travel Content AI Evaluation is an independent project for evaluating the factual accuracy, reliability, consistency, and operational behavior of AI applications, LLM-based systems, and agent workflows.

The goal is not merely to generate AI output. It is to assess, in a measurable and reproducible way, what evidence supports that output, how uncertainty is handled, whether instructions are followed, and whether the overall system behaves as expected.

## Objectives

- Evaluate the factual accuracy and scope of generated claims.
- Identify unsupported claims and potential hallucinations.
- Check whether cited sources actually support the claims.
- Measure consistency across repeated outputs.
- Test prompt and instruction compliance.
- Evaluate multilingual content quality.
- Design adversarial and edge-case scenarios.
- Detect regressions caused by model or prompt changes.
- Track token usage, API cost, and latency.
- Validate agent behavior and end-to-end workflows.
- Measure the AI Evaluator itself against human-approved reference labels.

## Evaluation areas

| Area | What is evaluated |
|---|---|
| Factuality | Factual accuracy and scope of claims |
| Source grounding | Whether sources directly support claims |
| Hallucination | Unsupported or fabricated information |
| Output consistency | Differences across repeated generations |
| Multilingual quality | Accuracy and language quality across languages |
| Instruction compliance | Adherence to system and user instructions |
| Adversarial testing | Robustness to misleading, conflicting, and edge-case inputs |
| Agent system | Agent routing, workflow stages, and human-review gates |
| Regression | Quality impact of model and prompt changes |
| Cost and performance | Token usage, API cost, and latency |

## Evaluation approach

The project combines deterministic checks, evidence-based review, LLM-assisted evaluation, human review, and independent evaluation of the AI Evaluator. An evaluator prediction never replaces a human-approved Gold Label.

## Two evaluation layers

- **System Under Test (SUT):** The AI application being tested, including its research, content, image, copyright, quality, and orchestration behavior.
- **Evaluator Under Test (EUT):** The automated evaluator assessing the SUT. Its predictions are measured against human-approved reference decisions.

Successful SUT execution does not prove that the EUT is accurate. These outcomes are reported separately.

## Evaluation workflow

For each evaluation issue, the project completes scenario coverage across labels, reviews coverage gaps, obtains required human Gold Label approvals, validates independent ground truth, executes and records the tests, and only then runs the AI Evaluator. Evaluator performance is measured and reported at the end of the issue.

## Repository structure

- **datasets/** — Evaluation inputs and reference records.
- **test-cases/** — Test scenarios and execution records.
- **audits/** — Human reviews and audit reports.
- **templates/** — Standard record templates.
- **EVALUATION_STANDARD.md** — Core definitions, decision rules, and metrics.

## Related project

[Travel Content AI Agent](https://github.com/aysecuskun/travel-content-ai-agent) produces content and orchestrates agent workflows. This repository independently evaluates that system's outputs and behavior.

## Project status

The project is under active development. The first pilot focuses on Galata Tower / ContentDraft #7. Issue #1 is still in progress; scenario design, reference validation, technical execution, and AI Evaluator measurement are tracked as separate stages.

## Principles

Evidence over assumptions; separate factuality from source support; keep human Gold Labels separate from AI predictions; do not treat uncertainty as an error; preserve reproducible records; report failures and limitations transparently.

## License

The license has not yet been selected.
