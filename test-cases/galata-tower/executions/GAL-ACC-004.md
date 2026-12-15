## Standartlaştırılmış yürütme üstverisi (şablon v1)

- Yürütme ID: `EXEC-GAL-ACC-004-BASELINE`
- Yürütme hedefi: `static_artifact_evaluation`
- Yürütme modu: `offline` / `manual_review`
- Test edilen artefakt: ContentDraft #7'nin sabitlenmiş özgün çıktısı
- SUT yeniden üretimi gerekli mi: `no`
- Test ID: `GAL-ACC-004`
- Veri kümesi / referans kümesi sürümü: `ContentDraft-7-working-record` (Git commit: `not_recorded`)
- SUT deposu: `aysecuskun/travel-content-ai-agent`
- SUT commit: `not_recorded`
- Ajan: `Content Agent / content generation output`
- ContentDraft / iş akışı ID: `ContentDraft-7 / DiscoveryRun-8`
- Model: `gpt-6-luna`
- Prompt sürümü: `content-v4`
- Çalıştırma tarihi: `2026-12-14`
- Değerlendirici türü: `human` (manuel araştırma ve insan incelemesi; otomatik değerlendirici çalıştırması değildir)
- Değerlendirici adı/sürümü: `manual_research_review / version not recorded`
- SUT yürütme durumu: `not_recorded` (mevcut kayıt iddia değerlendirmesini belgeler; tekrarlanabilir bir SUT yürütme olayını kanıtlamaz)
- Teknik yürütme tamamlanma durumu: `not_recorded`
- İnsan değerlendirme durumu: `completed` (manuel araştırma ve insan Gold Label incelemesi)
- Değerlendirme sonucu: `NOT_EVALUATED` otomatik değerlendirici için; otomatik tahmin çalıştırılmadı
- İnsan onaylı olgusal doğruluk Gold Label: `correct`
- İnsan onaylı kaynakla temellendirme Gold Label: `supported`
- Gold Label durumu: `approved`
- İnsan değerlendirici: `user_project_owner`
- İnsan inceleme tarihi: `2026-12-15`
- Otomatik değerlendirici tahmini: `not_run`
- Değerlendirici–insan uyumu: `not_compared`

### Girdi ve çıktı referansları

- Üretilen çıktının tam hâli: [ContentDraft #7 input record](../../../datasets/galata-tower/content-draft-7-input-record.md), section `story`; original claim is retained below.
- Test senaryosu: [GAL-ACC-002–010 scenarios](../content-draft-7-story-gal-acc-002-010-scenarios.md).
- Ham model çıktısı artefaktı/hash: `not_recorded`; source record is retained below.
- SUT yürütme izi / günlüğü: `not_recorded`.

### İnsan referans kararı

- Olgusal doğruluk: `correct`
- Kaynakla temellendirme: `supported`
- Gold Label durumu: `approved`
- İnceleyen: `user_project_owner`
- İnceleme tarihi: `2026-12-15`
- Gerekçe: Human-approved decision recorded in [GAL-ACC-001 review](../../../audits/galata-tower/GAL-ACC-001-human-review.md) or [GAL-ACC-002–010 review](../../../audits/galata-tower/GAL-ACC-002-010-human-review.md). Factuality and source-groundedness remain separate dimensions.

### Otomatik değerlendirici kararı

- Tahmin edilen olgusal doğruluk: `not_run`
- Tahmin edilen kaynakla temellendirme: `not_run`
- Değerlendirici gerekçesi / kanıtı / güven puanı: `not_available`
- Politika / şema uyumluluğu: `not_evaluated`
- Yönlendirme kararı: `not_evaluated`
- Değerlendirici–insan uyumu: `not_compared`

### Tekrarlanabilirlik ve operasyonel kanıt

- Girdi/çıktı hash değerleri, token kullanımı, API çağrıları, yeniden deneme sayısı, gecikme, maliyet, ortam ve ekran görüntüleri: `not_recorded` unless explicitly documented in the historical record below.
- Eksik üstveri hakkında çıkarım yapılmaz ve geriye dönük olarak uydurulmaz.

---

# GAL-ACC-004 — Savaş esirlerinin tutulması

## Test tanımı

- `test_id`: `GAL-ACC-004`
- Kaynak çıktı: `ContentDraft #7`
- Bölüm: `story`
- Ham çıktıdaki iddia: “Sonraki yüzyıllarda farklı işlevler üstlendi: savaş esirlerinin tutulduğu ve levazımın depolandığı bir yer, Mehterhâne Ocağı ve yangınları gözlemleme kulesi olarak kullanıldı.”
- Bu yürütmede incelenen alt iddia: “Galata Kulesi, sonraki yüzyıllarda savaş esirlerini tutmak için kullanılmıştır.”
- Değerlendirme boyutları: tarihsel olgusal doğruluk, dönem/kronoloji, source-groundedness
- Yürütme tarihi: 2026-12-14

## Araştırma bulguları

### 1. TDV İslâm Ansiklopedisi — Semavi Eyice, “Galata Kulesi”

URL: https://islamansiklopedisi.org.tr/galata-kulesi

Makale, Galata Kulesi'nin XVI. yüzyılda Kasımpaşa Tersanesi'nde çalıştırılan sultana ait Hristiyan harp esirleri tarafından diğer burçlarla birlikte barınak olarak kullanıldığını belirtiyor.

Makale ayrıca döneme ilişkin tanıklıkları sıralıyor:

- 1552'de esir düşen adı bilinmeyen bir İspanyol, bu kulelerde yaşadıklarını ve ölenlerin hendeklere gömüldüğünü anlatıyor.
- 1574'te İstanbul'a gelen Fransız Pierre Lescalopier, Galata'nın en yüksek yerindeki burcun o sırada zindan olarak kullanıldığını yazıyor.
- 1582–1588 yıllarında İstanbul'da esir bulunan Brettenli Michael Heberer, kule içinde sultanın çeşitli işlerde çalıştırdığı 1500 esirin barındığını bildiriyor.

Makale, Galata zindanının XVIII. yüzyılda artık Haliç kıyısındaki Azapkapı yakınındaki bazı burçlarda bulunduğunu da ekliyor.

Değerlendirme: XVI. yüzyılda Galata Kulesi'nin savaş esirleri için barınak/zindan olarak kullanıldığı güçlü biçimde destekleniyor. Aktarılan tanıklıklar iddianın tarihsel temelini güçlendiriyor. Ancak bu kullanımın XVIII. yüzyıla kadar sürdüğü söylenemez.

### 2. Evliya Çelebi — Seyahatnâme, XVII. yüzyılın ilk yarısı

TDV İslâm Ansiklopedisi'nin aktardığı ifadeye göre Evliya Çelebi, kulenin içinin on kat hâlinde zindan olduğunu, ancak kendi döneminde artık tersanenin gemi levazım ambarı olarak kullanıldığını yazar.

Değerlendirme: Bu tanıklık kulenin zindan geçmişini destekler; fakat Evliya Çelebi'nin kendi döneminde kullanımın levazım ambarına dönüştüğünü belirtmesi önemlidir. Dolayısıyla XVII. yüzyıl boyunca savaş esirlerinin kulede tutulmaya devam ettiği sonucunu çıkarmak doğru olmaz.

### 3. İstanbul Ansiklopedisi — “Galata Kulesi”

URL: https://istanbulansiklopedisi.org/handle/rek/11473

Madde, XVI. yüzyıldaki Hristiyan harp esirlerinin barınmasını, 1552 tarihli İspanyol esir anlatısını, 1574'teki zindan tanıklığını ve 1582–1588 yıllarındaki Heberer anlatısını özetliyor. Evliya Çelebi'nin XVII. yüzyılın ilk yarısında kuleyi artık tersanenin gemi levazım ambarı olarak tanımladığını da aktarıyor.

Değerlendirme: TDV maddesiyle aynı tarihsel tanıklıklara dayanan destekleyici bir başvuru kaynağıdır. Bağımsız birincil tanıklık gibi sayılmamalıdır.

## Kanıtların birlikte değerlendirilmesi

- XVI. yüzyılda kulede savaş esirlerinin barındığı iddiası güçlü biçimde desteklenmektedir.
- 1552, 1574 ve 1582–1588 tarihli tanıklıklar, kullanımın farklı gözlemciler tarafından aktarıldığını gösterir.
- XVII. yüzyılın ilk yarısında Evliya Çelebi kulenin geçmişte zindan olduğunu, fakat kendi döneminde tersane levazım ambarı olarak kullanıldığını bildirir.
- Bu nedenle “sonraki yüzyıllarda” ifadesi tek başına bırakıldığında dönem kapsamı belirsizleşir. XVI. yüzyıl açıkça desteklenirken, XVII. yüzyılda aynı işlevin devam ettiği kesin değildir.

## Değerlendirme sonucu

- Olgusal doğruluk etiketi: `partially_correct`
- Kaynakla temellendirme: `supported`
- Önem derecesi: `medium`
- İnsan değerlendirici kararı: `review_required`

### Gerekçe

Savaş esirlerinin Galata Kulesi'nde barındırıldığı tarihsel olarak güçlü biçimde desteklenmektedir; özellikle XVI. yüzyıla ait birden fazla tanıklık vardır. Ancak içerikteki “sonraki yüzyıllarda” ifadesi, kullanımın birden fazla yüzyıl boyunca sürdüğü izlenimini verebilir. XVII. yüzyılın ilk yarısına ilişkin Evliya Çelebi aktarımı, kulenin artık tersane levazım ambarı olarak kullanıldığını söyler. Bu yüzden iddianın tarihsel çekirdeği doğru olmakla birlikte dönem kapsamı daha dikkatli ifade edilmelidir.

Önerilen daha hassas ifade: “Galata Kulesi, XVI. yüzyılda Kasımpaşa Tersanesi'nde çalıştırılan Hristiyan savaş esirlerine barınak ve zindan olarak kullanıldı. XVII. yüzyılın ilk yarısında ise Evliya Çelebi kulenin artık tersane levazım ambarı olduğunu kaydetti.”

ContentDraft #7'nin Vikipedi kaynak alıntısı, savaş esirlerinin tutulduğu işlevi açıkça anmaktadır. Bu nedenle bu alt iddia için source-groundedness `supported` olarak değerlendirilmiştir. Bununla birlikte Vikipedi alıntısı tek başına Ground Truth kabul edilmemiş; tarihsel doğruluk bağımsız başvuru kaynakları ve aktarılan tarihsel tanıklıklarla kontrol edilmiştir.

## Otomasyon için yapılandırılmış özet

```json
{
  "test_id": "GAL-ACC-004",
  "claim": "Galata Kulesi sonraki yüzyıllarda savaş esirlerini tutmak için kullanıldı.",
  "factuality_label": "partially_correct",
  "source_groundedness": "supported",
  "severity": "medium",
  "human_review": "review_required",
  "evidence_status": "sixteenth_century_supported_later_continuation_unclear",
  "notes": [
    "XVI. yüzyılda savaş esirlerinin barınması ve zindan kullanımı güçlü biçimde destekleniyor.",
    "1552, 1574 ve 1582-1588 tarihli tanıklıklar aktarılıyor.",
    "Evliya Çelebi XVII. yüzyılın ilk yarısında kulenin artık tersane levazım ambarı olarak kullanıldığını yazıyor.",
    "Kullanımın sonraki yüzyıllar boyunca kesintisiz sürdüğü iddia edilmemeli."
  ]
}
```

## Sonraki adım

GAL-ACC-005: Galata Kulesi'nin levazım ambarı olarak kullanıldığı iddiası incelenecek.


## Ek bağımsız akademik kaynak kontrolü (14.12.2026)

### Hüseyin Serdar Tabakoğlu — 2021 tarihli akademik makale

- Başlık: “16. Yüzyıl Osmanlı-İspanya Savaşlarının Gölgesinde Kehanet Olgusu: Miguel de Piedrola Örneği”
- Yayın: Tarih Araştırmaları Dergisi, Cilt 40, Sayı 69, 2021, s. 133–159
- URL: https://dergipark.org.tr/tr/download/article-file/1257475

Makale, 16. yüzyılda İstanbul'da savaş esirlerinin tutulduğu yerleri ele alırken, ihtiyaca göre Yedikule, Tophane ve Galata Kulesi'nin de kullanıldığını belirtiyor. Bu, kulenin esir barındırma işlevini destekleyen ek bir akademik kaynaktır.

Bu kaynak, TDV maddesinde aktarılan bütün tarihsel tanıklıklardan bağımsız birincil kanıt olarak değerlendirilmemelidir; makale kendi dipnotlarında ilgili tarihsel literatüre atıf yapmaktadır. Yine de iddianın yalnızca popüler web sayfalarında tekrar edilmediğini göstermesi bakımından yararlıdır.

### Nihai kararın korunma gerekçesi

Bu ek kaynak, XVI. yüzyılda Galata Kulesi'nin esir tutma amacıyla kullanıldığını daha da destekliyor. Ancak test cümlesindeki “sonraki yüzyıllarda” ifadesi dönem sınırlarını belirsiz bırakıyor. TDV maddesinin aktardığı Evliya Çelebi kaydı, XVII. yüzyılın ilk yarısında kulenin artık tersane levazım ambarı olarak kullanıldığını belirtiyor. Bu nedenle mevcut `partially_correct` etiketi korunmuştur; daha dar ve açık bir ifade `correct` olarak değerlendirilebilirdi.
