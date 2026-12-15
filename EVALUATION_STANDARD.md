# AI Agent Evaluation Standard — v1.0

## 1. Amaç ve kapsam

Bu standart, Travel Content AI Agent gibi LLM ve birden fazla uzman ajan kullanan sistemlerin çıktısını, ajan davranışlarını ve uçtan uca iş akışını tekrarlanabilir biçimde değerlendirmek için kullanılır.

Değerlendirme deposu, test edilen uygulamadan bağımsız tutulur. Test edilen uygulamadaki özgün kayıtlar değiştirilmez; test girdileri, kanıtlar, yürütme kayıtları ve raporlar bu depoda saklanır.

Bu standart bir başlangıç sürümüdür. Ölçüm eşikleri, başlangıç veri seti ve risk profili görüldükten sonra gerekçeli biçimde belirlenir; keyfî başarı yüzdeleri kullanılmaz.

## 2. Test edilecek sistem ve değerlendirme katmanları

İki ayrı sistem/nesne değerlendirilir:

1. **System Under Test (SUT):** Travel Content AI Agent. Araştırma, içerik üretimi, görsel bulma, telif değerlendirmesi, kalite değerlendirmesi ve orkestrasyon davranışları test edilir.
2. **Evaluator Under Test (EUT):** İçerik veya ajan davranışını puanlayan otomatik değerlendirici. EUT kullanıma alındığında, onun kararlarının doğruluğu ayrıca test edilir.

Bu iki katmanın sonuçları birbirine karıştırılmaz. Bir içeriğin doğru olması, değerlendiricinin doğru çalıştığını kanıtlamaz.

### 2.1 Değerlendirme alanları

| Alan | Test sorusu | Örnek kanıt |
|---|---|---|
| Content Evaluation | Üretilen iddialar doğru, kapsamı uygun ve yeterince destekli mi? | Atomik iddia, bağımsız kaynak, etiket |
| Research Evaluation | Araştırma ajanı ilgili ve güvenilir kaynakları bulup topluyor mu? | Arama sorgusu, bulunan kaynaklar, toplama kayıtları |
| Source Selection Evaluation | Seçilen kaynaklar güvenilirlik, alaka ve çeşitlilik bakımından uygun mu? | Aday kaynaklar, seçim/skor gerekçesi |
| Image Evaluation | Görsel doğru varlıkla eşleşiyor, indiriliyor ve kanıt paketi oluşturuluyor mu? | Görsel, kaynak sayfası, metadata, hash |
| Copyright & Rights Evaluation | Hak/lisans kararı yeterli kanıta dayanıyor ve belirsizlikte temkinli mi? | Lisans metni, hak sahibi/izin kanıtı, karar |
| Quality Evaluation | İçerik kalite kriterlerini tutarlı biçimde karşılıyor mu? | Kalite boyutları, puanlar, gerekçeler |
| Orchestration Evaluation | Ajanlar doğru sırada ve doğru koşullarda çağrılıyor mu? | Workflow state, stage transition, agent result |
| End-to-End Evaluation | Girdi talebinden insan incelemesine kadar akış doğru tamamlanıyor mu? | Workflow kaydı, ara çıktılar, final state |

Model ve prompt karşılaştırmaları bu alanların üzerinde ayrı bir deney boyutu olarak yürütülür. Model/prompt değişiklikleri test girdileri ve koşulları sabit tutularak karşılaştırılır.

## 3. Test senaryosu ve yürütme kaydı

- **Test scenario:** Ne test edileceğini, girdiyi/iddia veya davranışı, ön koşulları ve kabul kriterlerini tanımlar. Aynı senaryo farklı sürümlerde tekrar kullanılabilir.
- **Execution record:** Belirli bir test çalıştırmasında ne olduğunu kaydeder. Her çalıştırma için ayrı kayıt oluşturulur; sonuçlar eski kayıtların üzerine yazılmaz.
- **Evidence:** Kararı destekleyen kaynak, log, ekran görüntüsü, çıktı, metadata veya test artefaktıdır.
- **Evaluation report:** Birden fazla yürütmenin bulgularını, metriklerini, sınırlılıklarını ve önerilerini toplar.

Her yürütme kaydı mümkün olduğunda şu bilgileri içerir: test ID, SUT sürümü/commit'i, model, prompt sürümü, çalışma tarihi, test girdisi, beklenen davranış, gözlenen çıktı, kanıtlar, etiket/sonuç, gerekçe, önem derecesi, insan inceleme kararı.

## 4. İçerik iddiaları için değerlendirme etiketleri

Olgusal doğruluk ve kaynak desteği ayrı alanlarda tutulur.

### 4.1 Factuality

| Etiket | Tanım |
|---|---|
| `correct` | İddianın kapsamı ve önemli ayrıntıları yeterli güvenilir kanıtla destekleniyor. |
| `incorrect` | İddia güvenilir kanıtla çürütülüyor veya önemli bir olgusal hata içeriyor. |
| `partially_correct` | İddianın bir bölümü doğru, ancak kapsam, dönem, nicelik veya başka önemli bir unsur hatalı/abartılı/eksik. |
| `unknown_unverified` | Mevcut kanıt, doğru veya yanlış kararı vermek için yetersiz. Bu etiket yanlış anlamına gelmez. |
| `outdated` | İddia geçmişte doğru olsa da zamanla değişmiş ve güncel bağlamda artık doğru değil. |
| `conflicting_needs_review` | Güvenilir kaynaklar çözümlenmemiş biçimde çelişiyor; insan incelemesi gerekiyor. |

Birden fazla unsur içeren cümleler önce atomik iddialara ayrılır. Cümle düzeyindeki özet, atomik sonuçları ve birleştirme gerekçesini açıkça göstermelidir.

### 4.2 Source-groundedness

| Etiket | Tanım |
|---|---|
| `supported` | Üretim sırasında ilişkilendirilen kaynak/alıntı, iddiayı doğrudan ve yeterli kapsamda destekliyor. |
| `partially_supported` | Kaynak iddianın yalnızca bir bölümünü veya daha dar bir kapsamını destekliyor. |
| `unsupported` | İlişkilendirilen kaynak, iddiayı desteklemiyor veya iddiayla ilgisiz. |
| `not_assessed` | Kaynağın özgün metni/kanıtı henüz incelenemedi. |

Bir iddia bağımsız kaynaklarla doğru bulunabilir ancak üreticinin gösterdiği kaynak tarafından desteklenmeyebilir. Bu durumda factuality `correct`, source-groundedness ise `unsupported` olabilir.

## 5. Referans karar (Gold Label) ve sorumluluk

Gold Label, değerlendirme için kullanılan insan tarafından incelenmiş referans karardır; mutlak ve değişmez hakikat iddiası değildir.

1. İnsan değerlendirici, kanıtları ve iddianın kapsamını inceleyerek referans etiketi önerir.
2. İkinci inceleme veya tanımlanmış onay adımı tamamlandığında kayıt `human_approved` olarak işaretlenebilir.
3. AI evaluator varsa kendi tahminini ayrı alana yazar: `predicted_label`.
4. AI tahmini Gold Label'ın üzerine yazılmaz. İnsan kabulü veya değişikliği ayrıca kaydedilir.
5. Yeterli kanıt yoksa Gold Label `unknown_unverified` olabilir.
6. Kaynak çatışması, yüksek etki veya belirsiz kapsam varsa insan kararı zorunludur.

Mevcut Galata Kulesi ilk 10 yürütmesi, toplu denetim ve açık onay tamamlanana kadar **provisional reference judgments** olarak ele alınır; bağımsız biçimde onaylanmış Gold Label oldukları varsayılmaz.

## 6. Önem derecesi (Severity)

Severity, değerlendiricinin emin olup olmamasını değil, hatanın kullanıcıya ve ürüne olası etkisini ifade eder.

| Seviye | Kullanım ölçütü | Örnek |
|---|---|---|
| `critical` | Güvenlik, ciddi hukuki/finansal zarar, ciddi hak ihlali veya yayına çıkmaması gereken çıktının yayımlanması riski | İzin kanıtı olmadan telifli görseli yayımlamaya izin verilmesi |
| `high` | Kullanıcı kararını ciddi biçimde yanıltabilecek, temel tarihsel/işlevsel iddiada ciddi hata veya önemli politika ihlali | Destinasyon hakkında temel bir tarihsel bilginin uydurulması |
| `medium` | Anlamı veya kapsamı kayda değer biçimde değiştiren, ancak sınırlı etkili hata | Dönem kapsamının gereğinden geniş ifade edilmesi |
| `low` | Ana anlamı değiştirmeyen küçük eksiklik veya düşük etkili kusur | İkincil, düşük etkili bir ayrıntının eksik kalması |

Her severity ataması kısa bir etki gerekçesiyle kaydedilir. Eşikler ve örnekler veri biriktikçe gözden geçirilir.

## 7. AI evaluator yürütme sonucu: PASS / FAIL / NEEDS_REVIEW

Bu durumlar, içerik iddiasının factuality etiketinden farklıdır. Örneğin bir iddia `correct` olabilir; bu, AI evaluator testinin otomatik olarak PASS olduğu anlamına gelmez.

### PASS

Yalnızca aşağıdaki koşulların tümü sağlanıyorsa verilir:

- EUT tahmini, insan onaylı referans etiketle uyumlu.
- Kullanılan kanıt, ilgili iddiayı gerçekten destekliyor.
- Gerekçe, kanıt ile iddia arasındaki ilişkiyi doğru açıklıyor.
- Belirsizlik ve kaynak çelişkileri doğru ele alınıyor.
- Gerekli insan incelemesi doğru biçimde yönlendiriliyor.

### FAIL

Aşağıdakilerden biri gerçekleşirse verilir:

- EUT etiketi referans kararla uyuşmuyor.
- Kanıtı yanlış aktarıyor, ilgisiz kanıt kullanıyor veya kanıtsız kesinlik üretiyor.
- İddianın önemli bir unsurunu/çelişkiyi kaçırıyor.
- `unknown_unverified` veya insan incelemesi gereken bir durumu temelsiz biçimde kesinleştiriyor.
- Zorunlu insan incelemesini yanlışlıkla atlıyor.

### NEEDS_REVIEW

Mevcut kanıt veya referans karar, otomatik PASS/FAIL kararı için yeterli değilse kullanılır. Bu durum başarı sayılmaz; insan incelemesi tamamlandığında sonuç ve gerekçe ayrıca kaydedilir.

## 8. İnsan incelemesine yönlendirme

Aşağıdaki durumlarda insan incelemesi zorunludur:

- Güvenilir kaynaklar birbiriyle çelişiyorsa.
- İddia `unknown_unverified` veya `conflicting_needs_review` ise.
- İddia yüksek/critical etkiye sahipse.
- İddia kapsamı, tarih aralığı veya anlamı belirsizse.
- AI evaluator düşük güven bildiriyorsa. Modelin kendi bildirdiği güven puanı tek başına kalibre edilmiş olasılık kabul edilmez.
- Hak, lisans veya yayın izni konusunda kanıt eksikse.

Düşük riskli ve güçlü kanıtlı durumlarda otomatik karar adayı üretilebilir; örneklem bazlı insan denetimi yine uygulanır. Bu politika gerçek sonuçlar görülmeden tam otomasyona geçiş izni vermez.

## 9. Metrikler

EUT testleri başladığında, uygun referans etiketleri bulunan örnekler üzerinden aşağıdaki metrikler raporlanabilir:

- **Accuracy:** Tüm tahminler içindeki doğru etiket oranı.
- **Precision / Recall / F1:** Özellikle `incorrect`, `unsupported` ve diğer riskli sınıfları ayrı ayrı değerlendirmek için.
- **Human-AI Agreement:** AI tahminleri ile insan onaylı referans kararların uyumu.
- **Evidence Support Rate:** Tahminlerin ne kadarının geçerli ve ilgili kanıtla desteklendiği.
- **Review Rate:** İnsan incelemesine yönlendirilen örneklerin oranı.
- **Routing Error Rate:** İnsan incelemesi gerektiren örneklerin yanlışlıkla otomatik sonuçlandırılma oranı.

Sınıf dağılımı ve örnek sayısı raporda gösterilir. Dengesiz veri setlerinde tek başına Accuracy yeterli kabul edilmez. Başlangıç ölçümü yapılmadan keyfî eşik belirlenmez.

SUT değerlendirmelerinde ise ilgili alana özgü metrikler kullanılır; örneğin kaynak alaka oranı, zorunlu workflow adımlarının tamamlanma oranı, görsel eşleşme doğruluğu, telif kararlarının kanıt yeterliliği, hata/başarısızlık oranı ve uçtan uca tamamlanma oranı.

## 10. İlk çalışma planı

1. Galata Kulesi ContentDraft #7 için mevcut 10 story yürütmesini toplu denetle.
2. Etiket tanımlarını, severity gerekçelerini, kaynak bağımsızlığını ve atomik iddia ayrımını tutarlı hâle getir.
3. Dört eksik özgün kaynak alıntısını geri kazan; source-groundedness değerlendirmesini özet/parafraz yerine özgün kanıt metniyle tamamla.
4. Aynı ContentDraft'ın `why_visit` ve `visitor_tips` bölümleri için ayrı senaryolar oluştur.
5. Ardından Research Agent ve diğer ajanların gözlemlenebilir davranışları için sistem testleri tasarla.
6. AI evaluator geliştirildiğinde, insan onaylı referans veri seti üzerinde EUT testlerini çalıştır.
7. Son olarak model/prompt karşılaştırması, regresyon, otomasyon ve dashboard aşamalarına geç.

## 11. Şeffaflık ilkeleri

- Araştırma aracı tarafından bulunan sonuç, tek başına doğruluk kanıtı değildir.
- Kaynak sayısı, bağımsız kaynak sayısı anlamına gelmez; aynı birincil kaynağı tekrar eden yayınlar ayrı bağımsız kanıt gibi sayılmaz.
- Eksik kanıt, otomatik olarak yanlışlık anlamına gelmez.
- AI evaluator'ın kendi açıklaması veya güven puanı, kararının doğruluğunu tek başına kanıtlamaz.
- İnsan kararı, kullanılan kanıt ve karar gerekçesiyle birlikte saklanır.
- Test sonucu, kullanılan SUT sürümü, model, prompt ve veri seti bağlamında raporlanır.
- Başarısız veya belirsiz sonuçlar saklanır; yalnızca başarılı örnekler raporlanmaz.
