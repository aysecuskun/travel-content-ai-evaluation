# Travel Content AI Evaluation

**Galata Kulesi AI ajan sisteminin uçtan uca doğrulanması için manuel değerlendirme, otomasyon ve canlı test kanıt deposu.**

Bu depo, [Travel Content AI Agent](https://github.com/aysecuskun/travel-content-ai-agent) projesinin ürettiği içerikleri ve ajan iş akışını bağımsız biçimde incelemek için oluşturuldu. Proje boyunca iki temel çıktı elde edildi: manuel AI değerlendirmesi ve bu değerlendirmelerin otomasyonu/raporlanması. Bundan sonraki ana hedef, her ajanı veya her GitHub Issue'sunu tek tek LLM testlerine tabi tutmak değil; ajanların birlikte çalıştığı gerçek iş akışını Galata Kulesi üzerinde uçtan uca canlı olarak doğrulamaktır.

## Tamamlanan iki temel çıktı

### 1. Manuel değerlendirme

- Galata Kulesi ContentDraft #7 için iddialar ve senaryolar incelendi.
- Ground Truth, kaynaklar ve insan onaylı Gold Label kararları oluşturuldu.
- correct, partially_correct, incorrect, unknown_unverified, outdated ve conflicting_needs_review sonuçları birbirinden ayrıldı.
- Belirsiz veya kaynaklar arasında çelişki bulunan vakalarda otomatik kesin hüküm verilmedi.

### 2. Otomasyon ve raporlama

Manuel değerlendirme süreci tekrar çalıştırılabilir otomasyona taşındı:

- Evaluation paketlerinin yüklenmesi ve doğrulanması.
- Mock ve canlı evaluator çalıştırmaları.
- İnsan tarafından onaylanan Gold Label'larla otomatik kararların karşılaştırılması.
- Senaryo bazında execution kayıtları ve JSON raporları.
- Token kullanımı ve tahmini API maliyetinin kaydı.
- Sonuçların Streamlit Evaluation Studio dashboard'unda sunulması.

**Issue #1 – AI İçerik Doğruluğu Değerlendirmesi** tamamlandı ve kapatıldı.

Galata factuality canlı değerlendirmesi:
- Ayrı pilot: GAL-ACC-001.
- Toplu canlı çalışma: kalan 28 senaryo.
- Toplu çalıştırma: 28 başarılı, 0 başarısız.
- Gold Label karşılaştırması: 17 uyum, 11 uyuşmazlık.
- Uyuşma oranı: %60,71.
- Toplu çalıştırma tahmini maliyeti: 0,00547920 USD.
- Toplam kullanım: 28.176 token.

%60,71 değeri model doğruluğu değildir; otomatik evaluator kararlarının insan Gold Label kararlarıyla uyuşma oranıdır. Uyuşmazlıklar insan incelemesi olmadan Gold Label'ları değiştirmek için kullanılmaz.

Raporlar:
- [GAL-ACC-001 canlı pilot raporu](datasets/galata-tower/reports/GAL-ACC-001-live-pilot-report.json)
- [28 senaryoluk toplu canlı rapor](datasets/galata-tower/reports/GALATA-ISSUE-1-bulk-live-report.json)

## Yeni ana hedef: Galata Kulesi uçtan uca canlı ajan testi

Yeni odak, Travel Content AI Agent sisteminin Galata Kulesi için gerçek bir canlı çalıştırmada baştan sona beklenen işi yapıp yapmadığını doğrulamaktır.

Bu çalışma her ajanın LLM karar kalitesini ayrı ayrı ölçen yeni bir değerlendirme paketi değildir. Esas test nesnesi **ajanların birlikte oluşturduğu sistem davranışı ve iş akışıdır**.

Gerçek uygulama yapılandırmasında etkin olan aşamalar, aşağıdaki sırayla ve aralarındaki veri aktarımıyla izlenir:

1. **Araştırma ve keşif:** Galata Kulesi hakkında ilgili, güvenilir ve izlenebilir kaynakların bulunması.
2. **Aday inceleme kapısı:** Araştırma adaylarının yinelenen kayıt ve uygunluk kontrollerinden geçmesi; gerekli insan onayının korunması.
3. **İçerik üretimi:** Onaylanmış araştırma verisinden içerik taslağının oluşturulması.
4. **Görsel ve haklar:** Görsel adayının bulunması, indirme ve hak/atıf kontrollerinin kaydedilmesi.
5. **Kalite ve insan incelemesi:** Kalite sonuçlarının, hata/yeniden çalışma davranışının ve yayın öncesi insan kontrolünün doğrulanması.

Her aşamada yalnızca gerçekten üretilmiş kanıt kaydedilir. Bir aşamanın tamamlanması, sonraki aşamanın da başarılı olduğu anlamına gelmez. İnsan onayı gerektiren kapılar atlanmaz ve AI ajanının çıktısı otomatik olarak yayın izni sayılmaz.

### Uçtan uca testte aranacak kanıtlar

- Çalıştırma kimliği, tarih/saat, yapılandırma ve kullanılan sürümler.
- Aşamaların başlangıç/bitiş durumları ve ilişkili kayıt kimlikleri.
- Araştırma kaynakları ve içerik iddiaları arasındaki izlenebilirlik.
- İçerik taslağı ve varsa görsel adayının indirme/hak kontrol sonuçları.
- Hata, tekrar deneme, karantina ve insan onayı davranışları.
- Token, API maliyeti ve mümkünse aşama bazında süreler.
- Sonuç, sınırlamalar ve insan müdahalesi gereken noktalar.

### Kapsam dışında

- Açık GitHub Issue'larının tamamını sırayla ayrıntılı biçimde yeniden test etmek.
- Her ajan için ayrı ayrı geniş LLM test paketi oluşturmak.
- Gold Label uyuşmazlıklarını otomatik olarak düzeltmek.
- İnsan incelemesi veya yayın onayı gerektiren adımları otomatik geçmek.
- Kanıtlanmamış bir aşamayı başarılı olarak raporlamak.

Mevcut Issue'lar ve değerlendirme senaryoları geçmiş çalışmanın izlenebilirliği için korunur; yeni canlı sistem testi bunları tek tek kapatma çalışması değildir.

## Proje bileşenleri

- **datasets/** — Galata Kulesi girdileri, evaluation paketleri, Gold Label'lar ve raporlar.
- **evaluation_runs/** — Senaryo bazında çalıştırma kayıtları.
- **test-cases/** — Test senaryoları ve yürütme kayıtları.
- **audits/** — İnsan incelemeleri ve karar kayıtları.
- **templates/** — Standart kayıt şablonları.
- **src/ai_eval_automation/** — Evaluation paketleri, evaluator adaptörleri, workflow ve canlı çalıştırma otomasyonu.
- **dashboard/** — Evaluation Studio Streamlit dashboard'u.

## Kurulum ve çalıştırma

Geliştirme bağımlılıklarıyla kurulum:

```bash
python -m pip install -e ".[dev,openai]"
python -m pytest
```

Canlı OpenAI değerlendirmesi için API anahtarı ve ilgili ortam değişkenleri gerekir. Gerçek API çağrıları maliyet oluşturabilir; mock testler API çağrısı yapmaz.

Toplu Galata factuality çalıştırmasının örnek komutu:

```bash
python -m ai_eval_automation.bulk_live_runner \
  --package datasets/galata-tower/automated/GALATA-ISSUE-1-bulk-package.json \
  --gold-labels datasets/galata-tower/gold-labels/gold-labels-v2.json
```

Dashboard:

```bash
streamlit run dashboard/app.py
```

## İlişkili sistem

[Travel Content AI Agent](https://github.com/aysecuskun/travel-content-ai-agent) araştırma, içerik ve görsel ajanlarını orkestre eden uygulamadır. Bu depo ise bu sistemin çıktıları, iş akışı ve canlı çalıştırma kanıtları için bağımsız test/değerlendirme alanıdır.

## Temel ilkeler

- Kanıt, varsayımdan önce gelir.
- Manuel kararlar, otomatik tahminlerden ayrı tutulur.
- Factuality ile source-groundedness aynı ölçüm değildir.
- Belirsizlik ve kaynak çelişkisi açıkça raporlanır.
- Başarısızlıklar ve insan müdahalesi gereken adımlar gizlenmez.
- Uçtan uca başarı, yalnızca kayıtlı kanıtla doğrulanır.
- Maliyet ve çalıştırma verileri sonuçların parçasıdır.

## English summary

This repository documents two completed outcomes: **manual AI output evaluation** and its **automation with auditable reports**. The next focus is an end-to-end live validation of the Travel Content AI Agent workflow on Galata Tower. The system workflow—not isolated LLM judgments for every agent or a ticket-by-ticket exercise—is the primary test target. Evidence, human approval gates, source traceability, image-rights checks, failures, token usage, and cost are recorded separately. A successful stage does not imply that the entire workflow succeeded.
