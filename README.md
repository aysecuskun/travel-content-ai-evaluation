# Travel Content AI Evaluation

**Bağımsız AI Evaluation çalışma laboratuvarı | Independent AI Evaluation practice lab**

[![Python](https://img.shields.io/badge/Python-3.15-blue)](https://www.python.org/)
[![Tests](https://img.shields.io/badge/tests-pytest-informational)](https://docs.pytest.org/)
[![License: PolyForm Noncommercial](https://img.shields.io/badge/License-PolyForm_Noncommercial_1.0.0-lightgrey)](LICENSE)

## Türkçe

### Proje hakkında

Travel Content AI Evaluation; LLM tabanlı uygulamaların ve AI agent sistemlerinin çıktısını, değerlendirme yöntemlerini ve otomatik evaluator kararlarını incelemek için geliştirilmiş bağımsız bir çalışma ve deney deposudur.

Bu depo, [Travel Content AI Agent](https://github.com/aysecuskun/travel-content-ai-agent) projesinden ayrı tutulur. Agent deposu gerçek uygulamanın geliştirilmesi ve canlı uçtan uca (E2E) sistem testleri içindir. Bu depo ise AI Evaluation pratiği, test verisi, Gold Label yönetimi, evaluator deneyleri, maliyet ölçümü ve sonuçların raporlanmasına odaklanır.

### Bu depoda neler var?

- **Manuel AI değerlendirmesi:** Galata Kulesi ContentDraft #7 üzerinde iddia incelemesi, Ground Truth, kaynak kontrolü ve insan onaylı Gold Label çalışmaları.
- **Evaluation veri kümeleri:** Test senaryoları, değerlendirme paketleri, referans kararlar ve kanıt kayıtları.
- **Evaluator otomasyonu:** Mock ve canlı evaluator adaptörleri; senaryo bazında çalıştırma kayıtları.
- **Evaluator ölçümü:** Otomatik kararların insan onaylı Gold Label kararlarıyla karşılaştırılması.
- **Maliyet ve token takibi:** Canlı değerlendirme çağrılarının token kullanımı ve tahmini API maliyeti.
- **Evaluation Studio:** Sonuçları incelemek için Streamlit tabanlı dashboard.
- **Raporlama:** JSON raporları ve tekrar incelenebilir execution kayıtları.

### Galata Kulesi factuality çalışması

**GitHub Issue #1 – AI İçerik Doğruluğu Değerlendirmesi** tamamlandı.

| Çalışma | Sonuç |
|---|---:|
| Ayrı pilot | GAL-ACC-001 |
| Toplu canlı değerlendirme | 28 senaryo |
| Başarılı / başarısız çağrı | 28 / 0 |
| Gold Label ile uyum | 17 |
| Gold Label ile uyuşmazlık | 11 |
| Uyum oranı | %60,71 |
| Toplam token | 28.176 |
| Tahmini toplu API maliyeti | $0.00547920 |

**Önemli yorum:** %60,71 modelin factuality doğruluk oranı değildir. Bu oran, otomatik evaluator kararlarının insan tarafından onaylanmış Gold Label kararlarıyla uyuşma oranıdır. Uyuşmazlıklar insan incelemesi olmadan Gold Label'ları değiştirmek için kullanılmaz.

Raporlar:
- [GAL-ACC-001 canlı pilot raporu](datasets/galata-tower/reports/GAL-ACC-001-live-pilot-report.json)
- [28 senaryoluk toplu canlı rapor](datasets/galata-tower/reports/GALATA-ISSUE-1-bulk-live-report.json)

### Kapsam ve repo ayrımı

Bu repo, tamamlanan Issue #1 çalışmasının yöntemlerini, kodunu ve kanıtlarını koruyan AI Evaluation laboratuvarıdır. Issue #2–#9, mevcut proje kapsamı dışında bırakılarak `not_planned` gerekçesiyle kapatılmıştır; bu başlıkların tamamlandığı iddia edilmez.

Gerçek uygulamanın canlı E2E sistem testleri, workflow çalışma kayıtları ve operasyonel test raporları **[travel-content-ai-agent](https://github.com/aysecuskun/travel-content-ai-agent)** reposunda tutulacaktır. Bu repo yeni bir E2E test yürütme alanı değildir.

### Kurulum

Python ortamında geliştirme bağımlılıklarını kur:

```bash
python -m pip install -e ".[dev,openai]"
```

Testleri çalıştır:

```bash
python -m pytest -q
```

Dashboard'u başlat:

```bash
streamlit run dashboard/app.py
```

Canlı OpenAI evaluator çağrıları için `.env` içinde gerekli API anahtarı ve model yapılandırması bulunmalıdır. Gerçek API çağrıları ücret oluşturabilir. Birim testleri ve mock evaluator çalıştırmaları gerçek API çağrısı yapmaz.

Toplu factuality değerlendirmesini yeniden çalıştırmak için:

```bash
python -m ai_eval_automation.bulk_live_runner \
  --package datasets/galata-tower/automated/GALATA-ISSUE-1-bulk-package.json \
  --gold-labels datasets/galata-tower/gold-labels/gold-labels-v2.json
```

### Proje yapısı

- `datasets/` — Evaluation girdileri, senaryolar, Gold Label'lar ve raporlar.
- `evaluation_runs/` — Senaryo bazında çalıştırma kayıtları.
- `src/ai_eval_automation/` — Paket yükleme, doğrulama, evaluator adaptörleri ve workflow otomasyonu.
- `dashboard/` — Streamlit Evaluation Studio.
- `tests/` — Otomasyon bileşenlerinin testleri.
- `docs/`, `audits/`, `templates/` — Dokümantasyon, inceleme ve kayıt şablonları.

### Temel ilkeler

- Kanıt, varsayımdan önce gelir.
- Factuality ile source-groundedness ayrı değerlendirilir.
- İnsan onaylı Gold Label ile AI tahmini birbirine karıştırılmaz.
- Evaluator'ın çalışması, kararının doğru olduğunu kanıtlamaz.
- Belirsizlik ve kaynak çelişkisi açıkça raporlanır.
- Maliyet, token kullanımı, hatalar ve sınırlamalar görünür tutulur.
- Yalnızca gerçekten elde edilmiş sonuçlar raporlanır.

### Lisans ve kullanım

Bu deponun özgün yazılım kodu **PolyForm Noncommercial License 1.0.0** ile sunulur. Lisans, ticari olmayan amaçlarla kullanıma, değiştirmeye ve dağıtıma izin verir; ticari kullanım bu lisans kapsamında değildir. Dağıtılan kopyalarda lisans ve telif bildirimi korunmalıdır.

- [LICENSE](LICENSE)
- [PolyForm Noncommercial 1.0.0 – resmi lisans metni](https://polyformproject.org/licenses/noncommercial/1.0.0)

Lisans, telif hakkıyla korunabilen yazılım kodu ve ilgili özgün ifadeler içindir; tek başına soyut fikirleri, yöntemleri, proje konseptini veya üçüncü taraf içeriklerinin haklarını sahiplenmez. Veri kümeleri, raporlar, kaynak alıntıları, görseller ve üçüncü taraf materyaller kendi kaynaklarına ve geçerli haklarına tabi olabilir. Ticari kullanım veya farklı lisanslama ihtiyacı için hak sahibiyle ayrıca iletişime geçilmelidir.

---

## English

### About

Travel Content AI Evaluation is an independent practice and experimentation repository for evaluating LLM-based applications, AI agent outputs, and automated evaluator decisions.

It is intentionally separate from [Travel Content AI Agent](https://github.com/aysecuskun/travel-content-ai-agent). The agent repository owns application development and live end-to-end system testing. This repository focuses on AI Evaluation practice: datasets, human-approved Gold Labels, evaluator experiments, token and cost measurements, dashboards, and auditable reports.

### What this repository contains

- Manual claim review and evidence-based evaluation using the Galata Tower ContentDraft #7 pilot.
- Evaluation datasets, scenarios, reference decisions, and evidence records.
- Mock and live evaluator adapters with per-scenario execution records.
- Comparison of automated evaluator decisions against human-approved Gold Labels.
- Token usage and estimated API cost reporting.
- A Streamlit-based Evaluation Studio dashboard.
- Reproducible JSON reports and execution artifacts.

### Galata Tower factuality evaluation

**GitHub Issue #1 – AI Content Factuality Evaluation** is completed.

- Separate pilot: GAL-ACC-001.
- Bulk live evaluation: 28 scenarios; 28 successful calls and 0 failed calls.
- Evaluator agreement with human Gold Labels: 17/28 (60.71%).
- Total usage: 28,176 tokens.
- Estimated bulk API cost: $0.00547920.

The 60.71% figure is **evaluator-to-Gold-Label agreement**, not the model's factual accuracy. Disagreements require human review; automated predictions do not overwrite Gold Labels.

Reports: [GAL-ACC-001 pilot](datasets/galata-tower/reports/GAL-ACC-001-live-pilot-report.json) · [28-scenario bulk run](datasets/galata-tower/reports/GALATA-ISSUE-1-bulk-live-report.json)

### Scope

Issues #2–#9 were closed as `not_planned` because they are outside the current scope; they are not claimed as completed. Live end-to-end tests of the actual application and their operational records belong in the [Travel Content AI Agent](https://github.com/aysecuskun/travel-content-ai-agent) repository.

### Setup

```bash
python -m pip install -e ".[dev,openai]"
python -m pytest -q
streamlit run dashboard/app.py
```

Live OpenAI evaluator calls require API credentials and may incur costs. Unit tests and mock evaluator runs do not make real API calls.

### License

The original software code in this repository is licensed under the **PolyForm Noncommercial License 1.0.0**. Noncommercial use, modification, and redistribution are permitted under its terms; commercial use is not. Preserve the license and copyright notice when redistributing copies.

See [LICENSE](LICENSE) and the [official license text](https://polyformproject.org/licenses/noncommercial/1.0.0). The license does not grant rights to third-party datasets, images, quotations, or other materials, and copyright does not by itself protect abstract ideas or methods.
