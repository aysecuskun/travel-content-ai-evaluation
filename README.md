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

## Değerlendirme yaklaşımı

Projede deterministik kontroller, kanıta dayalı inceleme, LLM destekli değerlendirme, insan değerlendirmesi ve AI Evaluator'ın bağımsız ölçümü birlikte kullanılacaktır. Deterministik kontroller önceden tanımlanmış kuralları uygular; tek başına olgusal doğruluk veya kaynak desteği kararı vermez.

## İki değerlendirme katmanı

- **System Under Test (SUT):** Test edilen yapay zekâ uygulaması. İçerik üretimi, araştırma, görsel, telif, kalite ve orkestrasyon davranışları bu katmanda değerlendirilir.
- **Evaluator Under Test (EUT):** SUT çıktısını değerlendiren otomatik değerlendirici. EUT'nin doğruluğu, insan onaylı referans kararlarla ölçülür.

SUT'nin başarılı çalışması, EUT'nin doğru karar verdiğini kanıtlamaz. Bu iki sonuç ayrı raporlanır.

## Test iş akışı

Her değerlendirme Issue'sunda senaryo kapsamı tamamlanır, gerekli Gold Label kararları insan tarafından onaylanır, Ground Truth ve kanıtlar doğrulanır, testler yürütülüp kaydedilir. AI Evaluator ancak bu aşamalardan sonra çalıştırılır ve performansı ayrıca ölçülür.

## İlk çalışan otomasyon bileşenleri

- **JSON Package Loader:** Evaluation paketini yükler ve kontrollü dosya/JSON hataları üretir.
- **Readiness Validator:** Paket ve senaryoların çalıştırma ön koşullarını kontrol eder.
- **Deterministic Validator:** Etkinleştirildiğinde her senaryonun artefakt metnini açıkça tanımlanmış kurallara göre kontrol eder.
- **Package Workflow:** Bu aşamaları sırayla çalıştırır; readiness ve deterministik sonuçları ayrı tutar.
- **Evaluator Contracts:** Evaluator girdisini Gold Label'dan ayrı tutar ve model çıktısını etiket, güven skoru ve kanıt referansları açısından doğrular.
- **Mock Evaluator:** Gerçek model çağrısı yapmadan Evaluator arayüzünü test etmeyi sağlar.
- **OpenAI Responses Adapter:** İsteğe bağlı OpenAI entegrasyonunu strict JSON Schema çıktısıyla sağlar. API çağrısı varsayılan olarak yapılmaz.

Deterministik kurallar `contains`, `not_contains` ve `matches_regex` seçeneklerini destekler. Bu kontroller metin eşleşmesini değerlendirir; bilginin doğru olduğunu veya kanıtın iddiayı desteklediğini kanıtlamaz.

Kurulum ve test:

```bash
python -m pip install -e ".[dev,openai]"
python -m pytest
```

İlk uygulama ve veri sözleşmeleri:
- [Proje klasör yapısı](docs/project-structure.md)
- [Readiness Validator](docs/readiness-validator.md)
- [Deterministic Validator](docs/deterministic-validator.md)
- [Package Workflow](docs/package-readiness-workflow.md)
- [Command-Line Interface](docs/command-line-interface.md)
- [Bulk Scenario Preparation](docs/bulk-scenario-preparation.md)
- [OpenAI Evaluator Adapter](docs/openai-evaluator.md)
- [Örnek evaluation paketi](examples/minimal-evaluation-package.json)

OpenAI Evaluator adaptörü ve Mock Evaluator arayüzü eklenmiştir. Ancak paket üzerinden canlı Evaluator çalıştırma, sonuçların denetim kaydına yazılması, Gold Label karşılaştırması ve dashboard henüz tamamlanmamıştır. Mevcut GAL-ACC-001 paketi canlı model çalıştırmasını özellikle etkinleştirmez.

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

Travel Content AI Evaluation is an independent framework for evaluating the factual accuracy, reliability, consistency, and operational behavior of AI applications, LLM-based systems, and agent workflows.

It combines deterministic checks, evidence-based review, LLM-assisted evaluation, human review, and independent measurement of the AI Evaluator. Deterministic checks enforce explicit rules; they do not establish factual accuracy or evidence support.

## Evaluation layers

- **System Under Test (SUT):** The AI application being tested, including research, content, image, copyright, quality, and orchestration behavior.
- **Evaluator Under Test (EUT):** The automated evaluator assessing the SUT. Its predictions are measured against human-approved reference decisions.

Successful SUT execution does not prove that the EUT is accurate. These outcomes are reported separately.

## Current automation components

- **JSON Package Loader** loads evaluation packages and reports controlled file/JSON errors.
- **Readiness Validator** checks package and scenario prerequisites.
- **Deterministic Validator** applies explicit text rules to each scenario when enabled.
- **Package Workflow** runs these stages in order and keeps readiness and deterministic outcomes separate.

Supported deterministic rules are `contains`, `not_contains`, and `matches_regex`. A passing text check does not prove that a claim is true or supported by evidence.

Install and test:

```bash
python -m pip install -e ".[dev]"
python -m pytest
```

See [Package Workflow](docs/package-readiness-workflow.md), [Command-Line Interface](docs/command-line-interface.md), and the [example evaluation package](examples/minimal-evaluation-package.json).

The OpenAI Evaluator adapter and Mock Evaluator interface are implemented. However, package-level live execution, auditable result persistence, Gold Label comparison, and the dashboard are not yet implemented. The current GAL-ACC-001 package intentionally does not enable live model execution.

## Related project

[Travel Content AI Agent](https://github.com/aysecuskun/travel-content-ai-agent) produces content and orchestrates agent workflows. This repository independently evaluates that system's outputs and behavior.

## Project status

The project is under active development. The first pilot focuses on Galata Tower / ContentDraft #7. Issue #1 remains in progress; scenario design, reference validation, technical execution, and AI Evaluator measurement are tracked as separate stages.

## Principles

Evidence over assumptions; separate factuality from source support; keep human Gold Labels separate from AI predictions; do not treat uncertainty as an error; preserve reproducible records; report failures and limitations transparently.

## License

The license has not yet been selected.
