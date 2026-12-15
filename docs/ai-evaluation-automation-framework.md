# AI Evaluation Automation Framework — Mimari Tasarım

- Belge durumu: `draft_for_review`
- Sürüm: `0.1.0`
- İlk pilot: Galata Kulesi / Travel Content AI Agent / Issue #1
- İlgili belgeler:
  - `docs/evaluator-design-specification.md` — AI Evaluator bileşeninin teknik şartnamesi
  - `docs/orchestrator-state-machine-and-data-contracts.md` — Orchestrator durum makinesi, geçiş kuralları ve veri sözleşmeleri
  - `EVALUATION_STANDARD.md` — değerlendirme ilkeleri ve ortak terminoloji
- Temel ilke: Framework, Evaluator'dan daha geniştir. Evaluator bu sistemin yalnızca bir karar bileşenidir.

## 1. Ürün tanımı

AI Evaluation Automation Framework; farklı yapay zekâ uygulamalarının (System Under Test — SUT) çıktılarını ve davranışlarını sistematik biçimde değerlendirmek, değerlendirme sürecini yürütmek, insan kararını gerekli noktalarda sürece dahil etmek, sonuçları ölçmek ve denetlenebilir raporlar üretmek için tasarlanan bağımsız bir çerçevedir.

Framework'ün amacı yalnızca bir LLM'e "bu çıktı doğru mu?" diye sormak değildir. Test senaryolarından ve kanıtlardan başlayarak çalıştırma, karar, insan incelemesi, karşılaştırma, metrik ve raporlama adımlarının tamamını yönetmektir.

Framework, test edilen uygulamadan bağımsız kalmalıdır. İlk entegrasyon Travel Content AI Agent olsa da ileride farklı LLM tabanlı uygulamalara bağlanabilmelidir.

## 2. Kavramsal ayrım

| Kavram | Sorumluluk |
|---|---|
| SUT | Değerlendirilen yapay zekâ uygulaması |
| Test Dataset | Test senaryoları, girdiler ve sabitlenmiş test artefaktları |
| Evidence / Ground Truth | Değerlendirme için incelenmiş referans ve kanıtlar |
| Human Evaluation | Gold Label onayı, uyuşmazlık çözümü ve adjudication |
| AI Evaluator | Kanıt ve politika üzerinden bağımsız tahmin üretir |
| Evaluation Automation | Bütün değerlendirme yaşam döngüsünü orkestre eder |
| Metrics & Reporting | Tahminleri Gold Label ile karşılaştırır ve performansı raporlar |
| Dashboard | Çalıştırma, inceleme, metrik ve raporların kullanıcı arayüzü |

**Önemli:** SUT içindeki Quality Agent, bu framework'ün AI Evaluator'ı değildir. SUT kendi kalite kararını üretebilir; bağımsız değerlendirme sistemi bu kararı kanıt veya Gold Label olarak kabul etmez.

## 3. Tasarım hedefleri

1. SUT'den bağımsız ve farklı sistemlere uyarlanabilir olmak.
2. Sabitlenmiş test girdileri ve kanıtlarla tekrarlanabilir değerlendirme sağlamak.
3. Deterministik kontrolleri LLM tabanlı değerlendirmeden ayırmak.
4. Gold Label'ları tahmin aşamasında izole etmek.
5. Belirsiz ve çelişkili durumları gerektiğinde insana yönlendirmek.
6. Her çalıştırmanın sürüm, girdi, kanıt, çıktı ve maliyet izini tutmak.
7. SUT performansı ile Evaluator performansını ayrı ölçmek.
8. Hataları, sınırlamaları ve insan kararlarını denetlenebilir biçimde raporlamak.
9. İlk sürümü küçük ve ölçülebilir tutarken sonraki değerlendirme türlerine genişleyebilmek.

## 4. Uçtan uca yaşam döngüsü

1. **Project & SUT Registration:** Değerlendirilecek sistem ve entegrasyon bilgileri kaydedilir.
2. **Evaluation Definition:** Issue/kapsam, değerlendirme boyutu, etiketler ve kabul koşulları tanımlanır.
3. **Test Dataset Preparation:** Senaryolar, girdiler ve sabit test artefaktları hazırlanır.
4. **Evidence & Ground Truth Preparation:** Kaynaklar ve kanıtlar incelenir; gerekli Gold Label'lar insan tarafından onaylanır.
5. **Readiness Validation:** Eksik senaryo, kanıt, onay, şema veya sürüm bilgisi kontrol edilir. Hazır olmayan paket çalıştırmaya alınmaz.
6. **Execution Orchestration:** Uygun deterministik kontroller ve AI Evaluator çalıştırılır; her adım kayıt altına alınır.
7. **Human Review Routing:** Politika gerektiren tahminler ve uyuşmazlıklar insan incelemesine gönderilir.
8. **Gold Comparison:** Tahminler ancak tahmin kaydı tamamlandıktan sonra Gold Reference ile karşılaştırılır.
9. **Metrics & Error Analysis:** Metrikler, hata örnekleri ve veri seti sınırlamaları hesaplanır.
10. **Reporting & Issue Decision:** Sonuç raporu oluşturulur; tamamlanma koşulları karşılanıyorsa Issue kapatma değerlendirmesine geçilir.

Bu adımların tümü her test türünde aynı biçimde çalışmak zorunda değildir. Örneğin sabit bir ContentDraft'ın çevrimdışı değerlendirilmesi yeni SUT üretim çağrısı gerektirmez. SUT davranış testi ise ayrı bir SUT execution gerektirebilir.

## 5. Mantıksal mimari

### 5.1 Evaluation Orchestrator

Ana iş akışını yönetir:
- değerlendirme paketinin hazır olup olmadığını kontrol eder,
- hangi testlerin hangi yürütme modunda çalışacağını belirler,
- bileşenleri doğru sırada çağırır,
- durdurma, hata, yeniden deneme ve devam etme kurallarını uygular,
- her aşamanın durumunu ve ilişkili kayıt kimliklerini saklar.

Orchestrator kendi başına factuality kararı vermez.

### 5.2 SUT Adapter

Farklı SUT'lerle standart bir arayüz üzerinden iletişim kurar. İlk pilotta sabitlenmiş Travel Content AI Agent artefaktlarını okuyabilir. Daha sonraki entegrasyonlarda API veya batch adapter eklenebilir.

SUT Adapter, yalnızca ilgili test açıkça yeni üretim davranışını ölçüyorsa SUT'yi yeniden çalıştırır.

### 5.3 Dataset & Scenario Manager

Senaryo kimliklerini, etiketleri, kapsamları, ilişkili/tekrarlı vaka gruplarını ve veri kümesi sürümlerini yönetir. Test senaryosu ile execution kaydını birbirinden ayırır.

### 5.4 Evidence & Gold Reference Manager

Kanıt paketlerini, kaynak pasajlarını, sürümlerini ve hash'lerini yönetir. Gold Label, insan gerekçesi ve onay bilgilerini Evaluator girdisinden ayrı tutar.

### 5.5 Deterministic Validation Engine

Kesin olarak kontrol edilebilen kuralları yürütür:
- şema ve zorunlu alanlar,
- test ve kanıt kimliklerinin geçerliliği,
- kanıt paketi bütünlüğü ve hash,
- Gold Label sızıntısı,
- yinelenen veya eksik execution,
- izin verilen durum geçişleri,
- zorunlu insan onaylarının tamamlanması.

Bu motor tek başına anlamsal doğruluk kararı vermez.

### 5.6 AI Evaluator

Kontrollü girdiyi, kanıtları ve değerlendirme politikasını kullanarak tahmin üretir. İlk pilot için ayrıntılı bileşen şartnamesi `evaluator-design-specification.md` belgesindedir.

### 5.7 Human Review Manager

İnsan incelemesi gerektiren vakaları kuyruğa alır; önerilen karar, kanıtlar, gerekçe ve inceleme geçmişini gösterir. Onay, ret veya adjudication kararını kim/ne zaman verdiğiyle saklar.

### 5.8 Result & Audit Store

Test, execution, tahmin, insan kararı, metrik ve rapor kayıtlarını birbirine bağlar. Yeni çalıştırmalar eski sonuçları ezmez; değişiklikler sürümlenir ve izlenir.

### 5.9 Metrics & Reporting Engine

SUT ve Evaluator sonuçlarını ayrı hesaplar. Accuracy, sınıf bazında precision/recall/F1, macro-F1, confusion matrix, FP/FN, review-routing performansı, şema geçerliliği, gecikme ve maliyet gibi ölçümleri destekler.

### 5.10 Dashboard / API

İleriki aşamada framework'ün verisini sunar:
- genel değerlendirme durumu,
- test senaryoları ve kapsam,
- kanıtlar ve Gold Label onayları,
- çalıştırma geçmişi,
- Evaluator tahminleri,
- insan inceleme kuyruğu,
- metrikler ve hata analizi,
- Issue ve değerlendirme raporları.

Dashboard ilk geliştirme adımı değildir. Önce arkasındaki kayıtlar, durum geçişleri ve ölçümler güvenilir olmalıdır.

## 6. Çalıştırma modları

Her execution açıkça bir mod belirtmelidir:

- `static_artifact_evaluation`: Önceden üretilmiş, sabitlenmiş bir SUT artefaktının çevrimdışı değerlendirilmesi.
- `sut_generation`: Test senaryosu için SUT'nin yeniden çalıştırılması; yalnızca üretim davranışı test ediliyorsa.
- `evaluator_execution`: Bağımsız AI Evaluator'ın test girdisi üzerinde tahmin üretmesi.
- `human_review`: İnsan tarafından Gold Label onayı veya uyuşmazlık çözümü.

Bir testin insan tarafından incelenmiş olması, SUT'nin yeniden çalıştırıldığı veya AI Evaluator'ın çalıştığı anlamına gelmez. Bu modlar kayıtlarda birbirine karıştırılmamalıdır.

## 7. Veri ve güven sınırları

- Evaluator, Gold Label ve insan gerekçesini tahmin öncesinde göremez.
- Gold Reference yalnızca tahmin tamamlandıktan sonra karşılaştırma katmanında açılır.
- Kanıtlar kontrollü, sürümlenmiş ve mümkün olduğunda hash'lenmiş olmalıdır.
- Kanıt paketi dışındaki web araması ilk MVP'de kapalıdır.
- SUT'nin kendi kalite puanı bağımsız doğrulama yerine geçmez.
- LLM güven beyanı kalibre edilmedikçe doğrulanmış olasılık değildir.
- Teknik hata, yanlış factuality etiketi gibi kaydedilmez.
- Otomatik kararın sınırları ve insan inceleme politikası açıkça tanımlanır.
- API anahtarları, hassas veriler ve gereksiz kişisel veriler test kayıtlarına yazılmaz.

## 8. İki değerlendirme katmanı

Framework iki farklı değerlendirme katmanını desteklemelidir:

### Katman 1 — Çıktı / içerik değerlendirmesi

Üretilen metin, iddialar, kaynak ilişkileri, tutarlılık, dil kalitesi ve talimat uyumu gibi özellikler değerlendirilir. Issue #1 factuality bunun ilk pilotudur; Issue #2 source-groundedness gibi farklı boyutları ele alır.

### Katman 2 — Sistem / workflow değerlendirmesi

SUT'nin genel işleyişi ve nihai davranışı değerlendirilir:
- doğru aşamalar çalıştı mı?
- ajan yönlendirmeleri ve geçişleri beklenen şekilde miydi?
- insan onayı gereken yerde durdu mu?
- hata ve tekrar deneme davranışı doğru muydu?
- nihai workflow sonucu ve publication gate kurallara uydu mu?

Katman 2, yalnızca metnin kalitesini ölçmez; sistemin uçtan uca davranışını inceler. Bu kapsam ilgili test senaryoları ve Issue'larla kademeli olarak açılır.

## 9. Issue planıyla ilişki

Mevcut GitHub Issue planı korunur; paralel bir plan oluşturulmaz.

| Issue | Değerlendirme kapsamı |
|---|---|
| #1 | Factuality |
| #2 | Source Grounding and Hallucination |
| #3 | Output Consistency |
| #4 | Multilingual Content Quality |
| #5 | Adversarial and Edge Cases |
| #6 | Prompt and Instruction Compliance |
| #7 | Model Regression |
| #8 | API Cost and Performance |
| #9 | Üst plan / genel takip |

Her Issue için kararlaştırılmış çalışma yöntemi uygulanır: tüm senaryolar ve etiketler, kapsam kontrolü, insan incelemesi gerekliliği, gerekli Gold Label onayları, execution kayıtları ve en son Evaluator performans ölçümü. Issue, rapor ve kabul koşulları tamamlanmadan kapatılmaz.

## 10. Aşamalı uygulama planı

### Aşama 1 — Mimari ve veri sözleşmeleri
- [ ] Framework ve Evaluator sorumluluklarını ayır.
- [ ] Orchestrator yaşam döngüsünü ve durum geçişlerini tanımla.
- [ ] Test, execution, evidence, prediction, human review ve report kayıt sözleşmelerini tanımla.
- [ ] Mevcut Issue #1 kayıtlarıyla uyumluluğu kontrol et.

### Aşama 2 — İlk pilot için yürütme temeli
- [ ] Dataset readiness kontrollerini uygula.
- [ ] Sabit ContentDraft artefaktını yükleyen adapter oluştur.
- [ ] Deterministic validation ve audit kayıtlarını uygula.
- [ ] Execution modlarını birbirinden ayır.

### Aşama 3 — AI Evaluator bileşeni
- [ ] Evaluator teknik şartnamesini uygula.
- [ ] Gold Label izolasyonunu otomatik test et.
- [ ] Evaluator'ın kendi test senaryolarını çalıştır.
- [ ] İnsan inceleme yönlendirmesini doğrula.

### Aşama 4 — Ölçüm ve raporlama
- [ ] Tahminleri Gold Reference ile güvenli biçimde birleştir.
- [ ] Metrikleri ve hata analizini hesapla.
- [ ] Dataset quality ile Evaluator performance ölçümlerini ayrı tut.
- [ ] Issue bazlı rapor üret.

### Aşama 5 — Genişletme ve dashboard
- [ ] Diğer Issue değerlendirme türlerini destekle.
- [ ] İkinci SUT adapter'ı için entegrasyon sözleşmesini doğrula.
- [ ] API ve dashboard'u güvenilir kayıtlar üzerine kur.
- [ ] LinkedIn için örnek vaka, canlı demo ve teknik dokümantasyon hazırla.

## 11. Başarı ölçütü

Framework'ün başarısı yalnızca AI Evaluator'ın yüksek skor alması değildir. Sistem ayrıca:
- eksik veya hatalı test paketini çalıştırmamalı,
- Gold Label sızıntısını önlemeli,
- doğru yürütme modunu seçmeli,
- her kararı ve insan müdahalesini izlenebilir kaydetmeli,
- hata ve belirsizliği güvenli yönetmeli,
- SUT ve Evaluator performansını ayrı raporlamalı,
- farklı bir SUT'ye uyarlanabilecek kadar bağımsız olmalıdır.

Bu belge mimari taslaktır. Kodlamaya başlamadan önce veri sözleşmeleri, durum makinesi ve ilk pilotun kabul kriterleri gözden geçirilip onaylanmalıdır.
