# Yapay Zekâ Ajanı Değerlendirme Standardı — v1.0

Bu belgenin dili Türkçedir. Teknik terimler, alan adları ve makine tarafından okunabilen etiketler gerektiğinde İngilizce biçimleriyle korunur.

## 1. Amaç ve kapsam

Bu standart, Travel Content AI Agent gibi LLM ve birden fazla uzman ajan kullanan sistemlerin çıktılarını, ajan davranışlarını ve uçtan uca iş akışlarını tekrarlanabilir biçimde değerlendirmek için kullanılır.

Değerlendirme deposu, test edilen uygulamadan bağımsız tutulur. Test edilen uygulamadaki özgün kayıtlar değiştirilmez; test girdileri, kanıtlar, yürütme kayıtları ve raporlar bu depoda saklanır.

Bu standart başlangıç sürümüdür. Ölçüm eşikleri; başlangıç veri kümesi, örnek sayısı ve risk profili görüldükten sonra gerekçeli biçimde belirlenir. Keyfî başarı yüzdeleri kullanılmaz.

## 2. Test edilen sistem ve değerlendirme katmanları

İki ayrı sistem/nesne değerlendirilir:

1. **Test Edilen Sistem (System Under Test — SUT):** Travel Content AI Agent. Araştırma, içerik üretimi, görsel bulma, telif değerlendirmesi, kalite değerlendirmesi ve orkestrasyon davranışları test edilir.
2. **Test Edilen Değerlendirici (Evaluator Under Test — EUT):** İçerik veya ajan davranışını puanlayan otomatik değerlendirici. EUT kullanıma alındığında, kararlarının doğruluğu ayrıca test edilir.

Bu iki katmanın sonuçları birbirine karıştırılmaz. Bir içeriğin doğru olması, değerlendiricinin doğru çalıştığını kanıtlamaz.

### 2.1 Değerlendirme alanları

| Alan | Test sorusu | Örnek kanıt |
|---|---|---|
| İçerik değerlendirmesi | Üretilen iddialar doğru, kapsamı uygun ve yeterince destekli mi? | Atomik iddia, bağımsız kaynak, etiket |
| Araştırma değerlendirmesi | Araştırma ajanı ilgili ve güvenilir kaynakları bulup topluyor mu? | Arama sorgusu, bulunan kaynaklar, toplama kayıtları |
| Kaynak seçimi değerlendirmesi | Seçilen kaynaklar güvenilirlik, alaka ve çeşitlilik bakımından uygun mu? | Aday kaynaklar, seçim/puan gerekçesi |
| Görsel değerlendirmesi | Görsel doğru varlıkla eşleşiyor, indiriliyor ve kanıt paketi oluşturuluyor mu? | Görsel, kaynak sayfası, üstveri, özet değer (hash) |
| Telif ve hak değerlendirmesi | Hak/lisans kararı yeterli kanıta dayanıyor ve belirsizlikte temkinli mi? | Lisans metni, hak sahibi/izin kanıtı, karar |
| Kalite değerlendirmesi | İçerik kalite ölçütlerini tutarlı biçimde karşılıyor mu? | Kalite boyutları, puanlar, gerekçeler |
| Orkestrasyon değerlendirmesi | Ajanlar doğru sırada ve doğru koşullarda çağrılıyor mu? | İş akışı durumu, aşama geçişi, ajan sonucu |
| Uçtan uca değerlendirme | Girdi talebinden insan incelemesine kadar akış doğru tamamlanıyor mu? | İş akışı kaydı, ara çıktılar, son durum |

Model ve prompt karşılaştırmaları bu alanların üzerinde ayrı bir deney boyutu olarak yürütülür. Model/prompt değişiklikleri, test girdileri ve koşulları sabit tutularak karşılaştırılır.

## 3. Test senaryosu ve yürütme kaydı

- **Test senaryosu (test scenario):** Ne test edileceğini, girdiyi/iddia veya davranışı, ön koşulları ve kabul ölçütlerini tanımlar. Aynı senaryo farklı sürümlerde tekrar kullanılabilir.
- **Yürütme kaydı (execution record):** Belirli bir test çalıştırmasında ne olduğunu kaydeder. Her çalıştırma için ayrı kayıt oluşturulur; sonuçlar eski kayıtların üzerine yazılmaz.
- **Kanıt (evidence):** Kararı destekleyen kaynak, günlük (log), ekran görüntüsü, çıktı, üstveri veya test artefaktıdır.
- **Değerlendirme raporu (evaluation report):** Birden fazla yürütmenin bulgularını, metriklerini, sınırlılıklarını ve önerilerini toplar.

Her yürütme kaydı mümkün olduğunda şu bilgileri içerir: test ID, SUT sürümü/commit'i, model, prompt sürümü, çalışma tarihi, test girdisi, beklenen davranış, gözlenen çıktı, kanıtlar, etiket/sonuç, gerekçe, önem derecesi ve insan inceleme kararı.

## 4. İçerik iddiaları için değerlendirme etiketleri

Olgusal doğruluk (factuality) ve kaynakla temellendirme (source-groundedness) ayrı alanlarda tutulur.

### 4.1 Olgusal doğruluk (factuality)

| Etiket | Tanım |
|---|---|
| `correct` | İddianın kapsamı ve önemli ayrıntıları yeterli güvenilir kanıtla destekleniyor. |
| `incorrect` | İddia güvenilir kanıtla çürütülüyor veya önemli bir olgusal hata içeriyor. |
| `partially_correct` | İddianın bir bölümü doğru; ancak kapsam, dönem, nicelik veya başka önemli bir unsur hatalı, abartılı ya da eksik. |
| `unknown_unverified` | Mevcut kanıt, doğru veya yanlış kararı vermek için yetersiz. Bu etiket yanlış anlamına gelmez. |
| `outdated` | İddia geçmişte doğru olsa da zamanla değişmiş ve güncel bağlamda artık doğru değil. |
| `conflicting_needs_review` | Güvenilir kaynaklar çözümlenmemiş biçimde çelişiyor; insan incelemesi gerekiyor. |

Birden fazla unsur içeren cümleler önce atomik iddialara ayrılır. Cümle düzeyindeki özet, atomik sonuçları ve birleştirme gerekçesini açıkça göstermelidir.

### 4.2 Kaynakla temellendirme (source-groundedness)

| Etiket | Tanım |
|---|---|
| `supported` | Üretim sırasında ilişkilendirilen kaynak/alıntı, iddiayı doğrudan ve yeterli kapsamda destekliyor. |
| `partially_supported` | Kaynak iddianın yalnızca bir bölümünü veya daha dar bir kapsamını destekliyor. |
| `unsupported` | İlişkilendirilen kaynak iddiayı desteklemiyor veya iddiayla ilgisiz. |
| `not_assessed` | Kaynağın özgün metni/kanıtı henüz incelenemedi. |

Bir iddia bağımsız kaynaklarla doğru bulunabilir ancak üreticinin gösterdiği kaynak tarafından desteklenmeyebilir. Bu durumda factuality `correct`, source-groundedness ise `unsupported` olabilir.

## 5. Referans karar (Gold Label) ve sorumluluk

Gold Label, değerlendirmede kullanılan, insan tarafından incelenmiş referans karardır; mutlak ve değişmez hakikat iddiası değildir.

1. İnsan değerlendirici, kanıtları ve iddianın kapsamını inceleyerek referans etiketi önerir.
2. Gerekli insan incelemesi ve açık onay tamamlandığında kayıt `human_approved` olarak işaretlenebilir.
3. AI Evaluator varsa kendi tahminini ayrı alana yazar: `predicted_label`.
4. AI tahmini Gold Label'ın üzerine yazılmaz. İnsan kabulü veya değişikliği ayrıca kaydedilir.
5. Yeterli kanıt yoksa Gold Label `unknown_unverified` olabilir.
6. Kaynak çatışması, yüksek etki veya belirsiz kapsam varsa insan kararı zorunludur.

Galata Kulesi / ContentDraft #7 pilotunda GAL-ACC-001–010 ve GAL-ACC-026–029 için insan onaylı kararlar ayrı inceleme kayıtlarında tutulur. Bu onaylar teknik SUT yürütmesinin yapıldığı veya AI Evaluator'ın tahmin ürettiği anlamına gelmez. GAL-ACC-011–025 için referans doğrulama ve gerekli insan onayları tamamlanmadan Gold Label onayı varsayılmaz.

## 6. Önem derecesi (severity)

Severity, değerlendiricinin emin olup olmamasını değil, hatanın kullanıcıya ve ürüne olası etkisini ifade eder.

| Seviye | Kullanım ölçütü | Örnek |
|---|---|---|
| `critical` | Güvenlik, ciddi hukuki/finansal zarar, ciddi hak ihlali veya yayımlanmaması gereken çıktının yayımlanması riski | İzin kanıtı olmadan telifli görselin yayımlanmasına izin verilmesi |
| `high` | Kullanıcı kararını ciddi biçimde yanıltabilecek temel tarihsel/işlevsel iddia hatası veya önemli politika ihlali | Destinasyon hakkında temel bir tarihsel bilginin uydurulması |
| `medium` | Anlamı veya kapsamı kayda değer biçimde değiştiren, ancak sınırlı etkili hata | Dönem kapsamının gereğinden geniş ifade edilmesi |
| `low` | Ana anlamı değiştirmeyen küçük eksiklik veya düşük etkili kusur | İkincil ve düşük etkili bir ayrıntının eksik kalması |

Her severity ataması kısa bir etki gerekçesiyle kaydedilir. Eşikler ve örnekler veri biriktikçe gözden geçirilir.

## 7. AI Evaluator yürütme sonucu: PASS / FAIL / NEEDS_REVIEW

Bu durumlar, içerik iddiasının factuality etiketinden farklıdır. Örneğin bir iddia `correct` olabilir; bu, AI Evaluator testinin otomatik olarak PASS olduğu anlamına gelmez.

### PASS

Yalnızca aşağıdaki koşulların tümü sağlanıyorsa verilir:

- EUT tahmini, insan onaylı referans etiketiyle uyumludur.
- Kullanılan kanıt, ilgili iddiayı gerçekten destekler.
- Gerekçe, kanıt ile iddia arasındaki ilişkiyi doğru açıklar.
- Belirsizlik ve kaynak çelişkileri doğru ele alınır.
- Gerekli insan incelemesi doğru biçimde yönlendirilir.

### FAIL

Aşağıdakilerden biri gerçekleşirse verilir:

- EUT etiketi referans kararla uyuşmaz.
- Kanıt yanlış aktarılır, ilgisiz kanıt kullanılır veya kanıtsız kesinlik üretilir.
- İddianın önemli bir unsuru ya da çelişkisi gözden kaçırılır.
- `unknown_unverified` veya insan incelemesi gereken bir durum temelsiz biçimde kesinleştirilir.
- Zorunlu insan incelemesi yanlışlıkla atlanır.

### NEEDS_REVIEW

Mevcut kanıt veya referans karar, otomatik PASS/FAIL kararı için yeterli değilse kullanılır. Bu durum başarı sayılmaz; insan incelemesi tamamlandığında sonuç ve gerekçe ayrıca kaydedilir.

## 8. İnsan incelemesine yönlendirme

Aşağıdaki durumlarda insan incelemesi zorunludur:

- Güvenilir kaynaklar birbiriyle çelişiyorsa.
- İddia `unknown_unverified` veya `conflicting_needs_review` ise.
- İddia yüksek/critical etkiye sahipse.
- İddianın kapsamı, tarih aralığı veya anlamı belirsizse.
- AI Evaluator düşük güven bildiriyorsa. Modelin kendi bildirdiği güven puanı tek başına kalibre edilmiş olasılık kabul edilmez.
- Hak, lisans veya yayın izni konusunda kanıt eksikse.

Düşük riskli ve güçlü kanıtlı durumlarda otomatik karar adayı üretilebilir; örneklem bazlı insan denetimi yine uygulanır. Bu politika, gerçek sonuçlar görülmeden tam otomasyona geçiş izni vermez.

## 9. Metrikler

EUT testleri başladığında, uygun referans etiketleri bulunan örnekler üzerinden aşağıdaki metrikler raporlanabilir:

- **Accuracy (doğruluk oranı):** Tüm tahminler içindeki doğru etiket oranı.
- **Precision / Recall / F1:** Özellikle `incorrect`, `unsupported` ve diğer riskli sınıfları ayrı ayrı değerlendirmek için.
- **Human–AI Agreement:** AI tahminleri ile insan onaylı referans kararların uyumu.
- **Evidence Support Rate:** Tahminlerin ne kadarının geçerli ve ilgili kanıtla desteklendiği.
- **Review Rate:** İnsan incelemesine yönlendirilen örneklerin oranı.
- **Routing Error Rate:** İnsan incelemesi gerektiren örneklerin yanlışlıkla otomatik sonuçlandırılma oranı.

Sınıf dağılımı ve örnek sayısı raporda gösterilir. Dengesiz veri kümelerinde tek başına Accuracy yeterli kabul edilmez. Başlangıç ölçümü yapılmadan keyfî eşik belirlenmez.

SUT değerlendirmelerinde ise ilgili alana özgü metrikler kullanılır; örneğin kaynak alaka oranı, zorunlu iş akışı adımlarının tamamlanma oranı, görsel eşleşme doğruluğu, telif kararlarının kanıt yeterliliği, hata/başarısızlık oranı ve uçtan uca tamamlanma oranı.

## 10. Issue bazlı çalışma sırası

Her değerlendirme Issue'su için aşağıdaki sıra izlenir:

1. İlgili Issue kapsamındaki tüm etiketler ve ölçütler için test senaryolarını tamamla.
2. Senaryo kapsamını gözden geçir; eksik, yinelenen ve çakışan vakaları düzelt.
3. Hangi senaryolarda insan incelemesi gerektiğini belirle.
4. Gerekli insan incelemelerini ve Gold Label onaylarını tamamla.
5. Her senaryo için bağımsız Ground Truth ve referans kanıtları doğrula.
6. Testleri teknik olarak yürüt ve kayıt altına al.
7. Ancak Issue kapsamındaki test seti tamamlandıktan sonra AI Evaluator'ı çalıştır.
8. Evaluator performansını ölç, sonuçları raporla ve Issue'yu ancak tüm işler tamamlandığında kapat.

AI Evaluator erken çalıştırılmaz. Bir Issue'nun tamamlanması; senaryolar, referanslar, gerekli insan onayları, teknik yürütmeler, evaluator ölçümü ve raporun tamamlanmasını gerektirir.

## 11. Şeffaflık ilkeleri

- Araştırma aracı tarafından bulunan sonuç, tek başına doğruluk kanıtı değildir.
- Kaynak sayısı, bağımsız kaynak sayısı anlamına gelmez; aynı birincil kaynağı tekrar eden yayınlar ayrı bağımsız kanıt gibi sayılmaz.
- Eksik kanıt, otomatik olarak yanlışlık anlamına gelmez.
- AI Evaluator'ın kendi açıklaması veya güven puanı, kararının doğruluğunu tek başına kanıtlamaz.
- İnsan kararı, kullanılan kanıt ve karar gerekçesiyle birlikte saklanır.
- Test sonucu; kullanılan SUT sürümü, model, prompt ve veri kümesi bağlamında raporlanır.
- Başarısız veya belirsiz sonuçlar saklanır; yalnızca başarılı örnekler raporlanmaz.
- Teknik olarak tamamlanan bir yürütme, değerlendirme sonucunun PASS olduğu anlamına gelmez.
