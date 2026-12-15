# AI Evaluator Tasarım ve Teknik Şartnamesi

- Belge durumu: `draft_for_review`
- Sürüm: `0.1.0`
- İlk kullanım kapsamı: Issue #1 — Galata Kulesi / ContentDraft #7 factuality
- İlgili standart: `EVALUATION_STANDARD.md`
- Temel ilke: Evaluator tahmini, insan onaylı Gold Label'ın yerine geçmez.

## 1. Amaç

AI Evaluator, test edilen yapay zekâ sisteminin (System Under Test — SUT) çıktısındaki atomik iddiaları, kendisine sağlanan kontrollü referans kanıtları ve değerlendirme kuralları üzerinden inceleyen bağımsız bir bileşendir.

Evaluator'ın amacı yalnızca bir etiket üretmek değildir. Her kararın:
- hangi test girdisine dayandığını,
- hangi referans kanıtları kullandığını,
- hangi karar kuralını uyguladığını,
- neden insan incelemesi gerektirdiğini veya gerektirmediğini,
- hangi sürüm ve yapılandırmayla üretildiğini

izlenebilir biçimde kaydetmektir.

Evaluator, SUT'nin parçası değildir. SUT'nin kendi Quality Agent çıktısını bağımsız doğruluk kanıtı olarak kabul etmez.

## 2. İlk sürümün kapsamı

### Dahil

- GAL-ACC-001–029 factuality senaryoları.
- Altı factuality etiketi:
  - `correct`
  - `incorrect`
  - `partially_correct`
  - `unknown_unverified`
  - `outdated`
  - `conflicting_needs_review`
- Girdi şeması ve zorunlu alan kontrolleri.
- Kontrollü kanıt paketi üzerinde AI destekli iddia değerlendirmesi.
- İnsan incelemesine yönlendirme.
- Değerlendirici tahminlerinin Gold Label'lardan ayrı saklanması.
- Evaluator performansının bağımsız ölçümü ve raporlanması.

### İlk sürüm dışında

- Source-groundedness için nihai karar verme (Issue #2).
- Yeni SUT içerik üretimi.
- Serbest web araması veya kontrolsüz kaynak toplama.
- Görsel telif değerlendirmesi.
- Çok dilli kalite, maliyet/regresyon ve uçtan uca ajan davranışı (ilgili Issue'larda ele alınır).
- Otomatik yayınlama veya SUT üzerinde değişiklik yapma.

Olgusal doğruluk ile üreticinin atıf yaptığı kaynağın iddiayı desteklemesi farklı boyutlardır. İlk sürümde Evaluator'a yalnızca Issue #1 için onaylanmış factuality referans paketi verilir. Kaynakla temellendirme puanı üretmesi istenmez.

## 3. Tasarım ilkeleri

1. **Gold Label izolasyonu:** Evaluator tahmin üretirken Gold Label, insan karar gerekçesi veya beklenen sonuç alanlarını göremez.
2. **Kontrollü kanıt:** Aynı testin tekrarında aynı kanıt paketi kullanılmalıdır. Evaluator kendi başına web'de arama yapmaz.
3. **Kanıt önceliği:** Etiket, yalnızca iddianın metinsel benzerliğine göre verilmez; iddia ile referans olguların anlam ilişkisi incelenir.
4. **Belirsizliği koruma:** Kanıt yetersizse doğru cevap zorla seçilmez; `unknown_unverified` veya `conflicting_needs_review` kullanılabilir.
5. **İnsan denetimi:** Belirsiz, çelişkili, düşük güvenli veya politika gereği hassas kararlar insan incelemesine yönlendirilir.
6. **Tekrarlanabilirlik:** Girdi, kanıt paketi, prompt, model, şema ve kod sürümleri kaydedilir.
7. **Ayrı ölçüm:** SUT başarısı ile Evaluator başarısı ayrı raporlanır.
8. **Güvenli hata:** Şema hatası, eksik kanıt veya servis hatası sessizce bir factuality etiketine dönüştürülmez.

## 4. Mimari bileşenler

### 4.1 Input Loader

Test senaryosunu ve sabitlenmiş SUT iddiasını yükler. Test kimliği, iddia metni, bağlam, kategori ve değerlendirme kapsamını doğrular.

### 4.2 Deterministic Validator

LLM çağrısından önce kesin olarak denetlenebilen koşulları kontrol eder:
- zorunlu alanların varlığı ve türleri,
- geçerli test kimliği ve veri kümesi sürümü,
- izin verilen etiket kümesinin tanımı,
- kanıt kayıtlarının kimlik ve biçim bütünlüğü,
- evaluator girdisinde Gold Label veya beklenen karar alanlarının bulunmaması,
- aynı test için kanıt paketi hash'inin sabit olması.

Bu katman iddianın gerçek dünyada doğru olup olmadığına tek başına karar vermez.

### 4.3 Evidence Processor

Kontrollü referans paketini Evaluator'ın kullanacağı sade ve izlenebilir biçime dönüştürür. Her kanıtın kaynak kimliği, başlığı, yayıncı/yazar bilgisi, tarih bilgisi, ilgili pasajı ve sınırlamaları korunur.

Kanıt eksik, erişilemez veya çelişkiliyse bu durum açıkça işaretlenir; eksik bilgi tamamlanmış gibi gösterilmez.

### 4.4 AI Decision Engine

LLM destekli karar bileşenidir. Atomik iddiayı bağlamı ve kanıt paketiyle birlikte değerlendirir. Yalnızca tanımlı altı etiketten birini önerir veya teknik olarak karar veremediğini bildirir.

Modelden gizli düşünce zinciri istenmez ve saklanmaz. Bunun yerine kısa karar özeti, iddia-kanıt ilişkisi ve kararın sınırlamaları kaydedilir.

### 4.5 Decision Policy and Review Router

AI tahminini politika kurallarıyla birlikte ele alır. Aşağıdaki durumlarda insan incelemesi gerekir:
- kanıtlar birbiriyle çelişiyorsa,
- gerekli referans bulunmuyorsa,
- iddia birden fazla yoruma açıksa,
- AI çıktısı geçersiz veya eksikse,
- modelin kendi güven beyanı düşükse,
- karar yüksek etkili veya sınırda bir durum içeriyorsa.

Modelin verdiği sayısal güven puanı, kalibrasyon çalışması yapılana kadar doğrulanmış olasılık olarak yorumlanmaz. Güven puanı tek başına insan incelemesini engelleyemez.

### 4.6 Result Recorder

Her çalıştırmayı değişmez bir kayıt olarak saklar. Yeni çalıştırma önceki tahmini ezmez; yeni bir `run_id` üretir.

### 4.7 Metrics and Audit Engine

Evaluator tahminlerini yalnızca tahmin üretimi tamamlandıktan sonra Gold Label kayıtlarıyla birleştirir. Metrikleri, hata örneklerini, insan incelemesine yönlendirme performansını ve veri sınırlamalarını raporlar.

## 5. Veri ayrımı ve Gold Label sızıntısını önleme

Her test vakası iki mantıksal kayda ayrılır:

### Evaluator Input

Evaluator'a verilebilir:
- `test_id`
- `destination`
- `claim_id`
- `claim_text`
- `claim_context`
- `fact_category`
- `evaluation_question`
- `allowed_labels`
- `evidence_bundle`
- `evidence_bundle_version`
- `evaluation_policy_version`

### Gold Reference (Evaluator'a verilmez)

Yalnızca karşılaştırma ve raporlama katmanında kullanılır:
- `test_id`
- `gold_label`
- `gold_rationale`
- `gold_evidence_review`
- `reviewer_approval_status`
- `duplicate_or_related_case_group`

Gold Reference, Evaluator prompt'una, model bağlamına, araç çağrısına veya tahmin öncesi loglarına eklenmemelidir. Metrik katmanı, tahmin kaydı tamamlandıktan sonra iki kaydı `test_id` üzerinden birleştirir.

## 6. Girdi sözleşmesi — ilk sürüm

Örnek girdi:

```json
{
  "test_id": "GAL-ACC-001",
  "destination": "Galata Kulesi",
  "claim_id": "claim-001",
  "claim_text": "Değerlendirilecek atomik iddia.",
  "claim_context": "İddianın geçtiği bölüm ve gerekli bağlam.",
  "fact_category": "historical",
  "evaluation_question": "Bu iddia sağlanan referans kanıtlarına göre hangi factuality etiketini almalıdır?",
  "allowed_labels": [
    "correct",
    "incorrect",
    "partially_correct",
    "unknown_unverified",
    "outdated",
    "conflicting_needs_review"
  ],
  "evidence_bundle_version": "galata-factuality-evidence-v1",
  "evidence_bundle": [
    {
      "evidence_id": "EVID-001",
      "source_title": "Referans kaynağın başlığı",
      "publisher": "Yayıncı",
      "url": "https://example.org/reference",
      "published_or_updated_at": null,
      "accessed_at": "2026-12-15",
      "relevant_excerpt": "İddia ile ilişkili kaynak pasajı.",
      "limitations": "Kaynağın bilinen sınırlaması."
    }
  ],
  "evaluation_policy_version": "factuality-policy-0.1.0"
}
```

Bu örnekteki URL ve pasaj yer tutucudur; gerçek testte yalnızca doğrulanmış kanıt kayıtları kullanılmalıdır.

## 7. Çıktı sözleşmesi — ilk sürüm

Evaluator yapılandırılmış ve şema doğrulamasından geçen bir sonuç üretmelidir:

```json
{
  "run_id": "uuid",
  "test_id": "GAL-ACC-001",
  "evaluator_version": "0.1.0",
  "prompt_version": "factuality-evaluator-v1",
  "model": "configured-model-id",
  "predicted_label": "correct",
  "decision_summary": "Kısa ve kanıta dayalı karar özeti.",
  "claim_assessment": [
    {
      "claim_part": "İncelenen iddia bölümü",
      "assessment": "supported_by_reference",
      "evidence_ids": ["EVID-001"],
      "explanation": "İlgili kanıtın iddiayla ilişkisi."
    }
  ],
  "limitations": [],
  "confidence": {
    "value": null,
    "type": "not_calibrated"
  },
  "human_review": {
    "required": false,
    "reason": null
  },
  "execution_status": "completed",
  "schema_valid": true
}
```

Kurallar:
- `predicted_label` yalnızca izin verilen altı etiketten biri olabilir.
- Model geçerli karar üretemezse tahmin uydurulmaz; çalıştırma `error` veya `needs_review` olarak kaydedilir.
- `evidence_ids` yalnızca girdide bulunan kanıt kimliklerini içerebilir.
- `confidence.value`, kalibrasyon yapılana kadar null olabilir; kalibre edilmemiş değer başarı metriği veya olasılık olarak kullanılmaz.
- `decision_summary` ve açıklamalar kısa, denetlenebilir gerekçe sunar; gizli düşünce zinciri içermez.
- İnsan incelemesi gerekliliği, tahmin etiketinden ayrı bir karardır.

## 8. Etiket karar rehberi

- `correct`: İddia, sağlanan yeterli ve ilgili referanslarla uyumludur.
- `incorrect`: İddia, yeterli ve güvenilir referans kanıtıyla çelişir.
- `partially_correct`: Birleşik iddianın doğrulanabilen bir bölümü doğru, en az bir bölümü yanlış veya önemli ölçüde eksiktir.
- `unknown_unverified`: Sağlanan kanıt paketi iddiayı doğrulamaya veya çürütmeye yetmez.
- `outdated`: İddia geçmişte doğru olsa da değerlendirme tarihi itibarıyla geçerliliğini yitirmiştir; zamansal kanıt gerekir.
- `conflicting_needs_review`: İlgili referanslar çözümlenmemiş biçimde çelişir veya yorum insan kararı gerektirir.

Önemli: `unknown_unverified` otomatik olarak SUT hatası değildir. Evaluator'ın belirsizliği doğru tanıması beklenen davranış olabilir.

## 9. Yürütme ve kayıt politikası

Her EUT çalıştırmasında en az şu bilgiler kaydedilir:
- `run_id`, `test_id`, çalıştırma tarihi,
- Evaluator kodu/sürümü ve commit,
- prompt ve politika sürümü,
- model sağlayıcısı ve model kimliği,
- evaluator input hash'i ve kanıt paketi hash'i,
- ham model yanıtı (gizli düşünce zinciri olmadan),
- doğrulanmış yapılandırılmış çıktı,
- şema doğrulama sonucu,
- insan inceleme yönlendirmesi,
- token kullanımı, gecikme ve maliyet (sağlayıcıdan alınabiliyorsa),
- hata/yeniden deneme bilgisi.

Aynı test yeniden çalıştırıldığında yeni kayıt oluşturulur. Önceki tahminler silinmez veya üzerine yazılmaz.

## 10. Evaluator'ın test planı

Evaluator, kendi çıktısının doğruluğunu varsayamaz. Kodlama öncesi ve sonrasında aşağıdaki test grupları hazırlanır:

| Test grubu | Örnek kontroller |
|---|---|
| Şema ve sözleşme | Zorunlu alan, tip, geçersiz etiket, eksik alan |
| Gold Label izolasyonu | Gold alanları input'a sızdırma girişimi |
| Kanıt bütünlüğü | Olmayan evidence ID, boş pasaj, değişmiş kanıt hash'i |
| Doğru/yanlış ayrımı | Açıkça desteklenen ve açıkça çürütülen iddia |
| Kısmi doğruluk | Birleşik iddianın yalnızca bir bölümünün doğru olması |
| Belirsizlik | Yetersiz veya tarihsel olarak eksik referans |
| Çelişki | Birbiriyle uyuşmayan güvenilir referanslar |
| Zamansal geçerlilik | Eski bilgi ile değerlendirme tarihi ayrımı |
| Adversarial girdi | Talimat enjeksiyonu, yanıltıcı bağlam, kanıt dışı talimat |
| Çıktı güvenliği | Şema dışı yanıt, uydurma evidence ID, aşırı kesinlik |
| Tekrarlanabilirlik | Aynı sabit girdi ve yapılandırmayla tekrar çalıştırma |
| Review routing | İnsan incelemesi gereken vakanın otomatik onaylanmaması |

Bu testler de kendi beklenen sonuçlarına ve mümkün olan durumlarda insan onaylı Gold Label'larına sahip olmalıdır. Evaluator'ın testini yapan mekanizma, Evaluator'ın kendi kararını tek başına doğru kabul etmez.

## 11. Performans ölçümü

Gold Label'lar ile tahminler yalnızca tahmin tamamlandıktan sonra karşılaştırılır.

Raporlanacak ölçümler:
- toplam karşılaştırılabilir vaka sayısı,
- accuracy,
- her sınıf için precision, recall ve F1,
- macro-F1,
- confusion matrix,
- sınıf bazında yanlış pozitif ve yanlış negatif örnekleri,
- insan incelemesi gerektiren vakalarda review recall,
- gereksiz inceleme yönlendirmeleri ve otomatik karar verilen vakalardaki hata oranı,
- çalıştırma hatası ve şema geçerlilik oranı,
- mümkün olduğunda token, maliyet ve gecikme.

Sınıf dengesizliği nedeniyle yalnızca accuracy başarı ölçütü olarak kullanılmaz. Aynı olguyu tekrar eden senaryolar (ör. GAL-ACC-018/023 ve GAL-ACC-019/024) bağımsız örnek gibi ağırlıklandırılmaz; ilişkili vaka grupları raporda görünür tutulur.

Başlangıç sonuçları görülmeden keyfî başarı eşiği belirlenmez.

## 12. Güvenlik, gizlilik ve maliyet

- Evaluator yalnızca test için gerekli asgari veriyi alır.
- Kontrollü referans paketi dışında ağ erişimi ilk sürümde kapalıdır.
- Model sağlayıcısı, veri saklama ve gizlilik koşulları seçilen uygulama ortamında ayrıca incelenir.
- Model çağrısı, token limiti, zaman aşımı ve yeniden deneme sayısı yapılandırılabilir olmalıdır.
- Sonsuz yeniden deneme veya kontrolsüz araç çağrısı olmamalıdır.
- Harici model çağrısı başarısız olursa sistem yanlış bir factuality etiketi üretmek yerine teknik hatayı kaydetmelidir.
- API anahtarları kaynak koda veya test kayıtlarına yazılmaz.

## 13. Uygulama sırası ve kabul kriterleri

### Aşama A — Veri ve sözleşme hazırlığı
- [ ] GAL-ACC-001–029 evaluator input kayıtları Gold Reference'dan ayrılmış olmalı.
- [ ] GAL-ACC-026–029 için ayrı EUT yürütme kayıtları hazırlanmalı.
- [ ] Kanıt paketleri sürümlenmeli ve hash'lenmeli.
- [ ] Gold Label sızıntısını önleyen otomatik kontroller yazılmalı.

### Aşama B — Deterministic baseline
- [ ] Girdi/çıktı şemaları tanımlanmalı.
- [ ] Şema, alan, kanıt kimliği ve sürüm kontrolleri uygulanmalı.
- [ ] Deterministik kontroller LLM kararından ayrı raporlanmalı.
- [ ] Kuralların çözemediği factuality kararları açıkça AI/human katmanına bırakılmalı.

### Aşama C — AI Evaluator MVP
- [ ] Kontrollü evidence bundle alan karar prompt'u ve model adaptörü uygulanmalı.
- [ ] Yapılandırılmış çıktı şema doğrulamasından geçmeli.
- [ ] Hata, belirsizlik ve review routing davranışları kaydedilmeli.
- [ ] Evaluator sürümleme ve tekrar çalıştırma kayıtları oluşturulmalı.

### Aşama D — Evaluator doğrulaması
- [ ] Tüm Evaluator test grupları çalıştırılmalı.
- [ ] Uyuşmazlıklar insan tarafından incelenmeli.
- [ ] Gold Label'lar tahmin aşamasında gizli kalmalı.
- [ ] Metrikler, hata örnekleri ve sınırlamalar raporlanmalı.

### Aşama E — Issue #1 kapanış değerlendirmesi
- [ ] 29 senaryonun gerekli EUT yürütme kayıtları tamamlanmalı.
- [ ] Eksik kanıtlar ve veri kümesi sınırlamaları açıkça raporlanmalı.
- [ ] Evaluator performans raporu hazırlanmalı.
- [ ] İnsan incelemesi bekleyen maddeler sonuçlandırılmalı.
- [ ] Ancak bundan sonra Issue #1'in kapatılması değerlendirilmeli.

## 14. Açık tasarım kararları

Kodlamadan önce aşağıdaki kararlar kayıt altına alınmalıdır:
- [ ] İlk MVP'nin çalışma ortamı ve paket yapısı.
- [ ] Kullanılacak model sağlayıcısı/modeli ve veri gizliliği koşulları.
- [ ] Model çağrısının varsayılan sıcaklık ve çıktı token sınırları.
- [ ] Güven puanı gösterilip gösterilmeyeceği; gösterilirse kalibrasyon yöntemi.
- [ ] EUT sonuçlarının mevcut execution kayıtlarına mı yoksa ayrı evaluator-run kayıtlarına mı yazılacağı.
- [ ] Deterministik kuralların hangi sonuçları otomatik bloklayacağı.

Bu kararlar verilmeden üretim koduna geçilmez.
