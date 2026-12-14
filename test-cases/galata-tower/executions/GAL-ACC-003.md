# GAL-ACC-003 — 1453 sonrası onarım iddiası

## Test tanımı

- `test_id`: `GAL-ACC-003`
- Kaynak çıktı: `ContentDraft #7`
- Bölüm: `story`
- Ham çıktıdaki iddia: “Konstantinopolis’in 1453’te Osmanlı yönetimine geçmesinin ardından kuledeki hasarlı bölümler onarıldı.”
- Atomik iddia: “Galata Kulesi’nde 1453 sonrasında meydana gelen tahribatın ardından kulede onarım / yeniden yükseltme çalışması yapıldı.”
- Değerlendirme boyutları: tarihsel olgusal doğruluk, kronoloji, source-groundedness
- Yürütme tarihi: 2026-12-14

## Araştırma bulguları

### 1. TDV İslâm Ansiklopedisi — Semavi Eyice

URL: https://islamansiklopedisi.org.tr/galata-kulesi

Makale, 1453 fethinin ardından Galata Kulesi’nin tepesinden yaklaşık 10 arşın (7,58 m) kadarının yıktırıldığını aktarıyor. Hemen ardından, surların ve kulenin Fatih döneminde Zağanos Paşa idaresinde tamir ettirilmiş olduğuna dair bir **rivayet** bulunduğunu belirtiyor.

Aynı makale, 1509 depreminde kule ve surların zarar gördüğünü; bu hasarın ardından Mimar Murad b. Hayreddin idaresinde yapılan onarımın 1510 ortalarında tamamlandığını ayrıca ve daha kesin bir dille aktarıyor.

Değerlendirme: 1453 sonrası tahribat iddiasını destekliyor. Zağanos Paşa yönetimindeki onarım anlatısını ise kesin bilgi olarak değil, rivayet olarak sunuyor. 1509–1510 onarımı, 1453 sonrası onarım iddiasını tek başına kanıtlamaz.

### 2. Hasan Sercan Sağlam — “Galata Kulesi’nin Ceneviz Dönemine Yönelik Bir Yeniden Değerlendirme”

Yayın: YILLIK: Annual of Istanbul Studies 2 (2020), s. 53–80.

URL: https://dergipark.org.tr/en/download/article-file/1461392

Çalışma, 1453 sonrasında Galata tahkimatlarında ve kulede tahribat yaşandığına ilişkin dönemin tanıklıklarını inceliyor. Zağanos Paşa’nın kuleyi yeniden yükselttiği iddiasının, Ahmed Vefik Paşa’nın aktardığı anonim Osmanlı kaynaklarına dayandığını belirtiyor.

Makalenin değerlendirmesi, 1453 dolaylarında kulede bir yeniden yükseltme yapılmış olabileceğine dair tarihsel ve mimari ipuçları bulunduğu yönünde. Bununla birlikte yazar, mevcut mimari verilerden kesin bir sonuca ulaşmak için henüz erken olduğunu açıkça belirtiyor.

Değerlendirme: Onarım / yeniden yükseltme anlatısının tarih yazımında dayanakları olduğunu gösteriyor; ancak iddiayı tartışmasız ve kesin bir olgu hâline getirmiyor.

### 3. Kültür ve Turizm Bakanlığı — Galata Kulesi tarihçesi

URL: https://galatakulesi.gov.tr/tarihce

Resmî tarihçe, 1453 sonrasında Cenevizlilerin koloniyi çatışma yaşanmadan Osmanlı’ya devrettiğini ve 1509 depreminde hasar gören kulenin 1510 itibarıyla onarıldığını aktarıyor. 1453 sonrasındaki Zağanos Paşa onarım rivayetine değinmiyor.

Değerlendirme: 1453 sonrası onarım iddiasını doğrulamıyor; ancak bu sessizlik iddianın yanlış olduğunu da kanıtlamaz. 1509–1510 onarımını ayrı bir tarihsel olay olarak destekliyor.

## Kanıtların birlikte değerlendirilmesi

- 1453 sonrasında kulede tahribat yaşandığına ilişkin tarihsel tanıklıklar bulunmaktadır.
- Zağanos Paşa yönetiminde kulenin yeniden yükseltildiği / onarıldığı anlatısı TDV İslâm Ansiklopedisi’nde rivayet olarak aktarılır.
- 2020 tarihli akademik çalışma bu anlatının kaynaklarını ve mimari izlerini tartışır; olasılığı destekleyen ipuçları sunar, ancak kesin sonuca varmaz.
- 1509 depremi sonrası 1510'da yapılan onarım daha açık biçimde belgelenmiştir. Bu olay, 1453 sonrasındaki olası onarımla karıştırılmamalıdır.

## Değerlendirme sonucu

- Olgusal doğruluk etiketi: `unknown_unverified`
- Source-groundedness: `unsupported`
- Önem derecesi: `medium`
- İnsan değerlendirici kararı: `review_required`

### Gerekçe

İddianın tarihsel bir dayanağı ve makul bir olasılığı vardır; ancak eldeki kaynaklar 1453 sonrası onarımı kesinleşmiş bir olgu olarak ortaya koymamaktadır. TDV İslâm Ansiklopedisi bu bilgiyi açıkça rivayet olarak aktarırken, akademik çalışma da mimari açıdan kesin bir sonuca varılamadığını belirtmektedir. Bu nedenle iddiayı doğrudan `correct` olarak etiketlemek aşırı kesinlik olur. İddianın yanlış olduğu da gösterilemediğinden `incorrect` etiketi uygun değildir. Mevcut kanıt düzeyinde en ihtiyatlı etiket `unknown_unverified` olarak belirlenmiştir.

ContentDraft #7'nin bu cümle için kaydettiği Wikipedia alıntısı yalnızca Cenevizlilerin koloniyi Osmanlı'ya devretmesini anlatmaktadır; kulenin tahrip edilmesi veya onarılması hakkında kanıt sunmamaktadır. Bu nedenle olgusal doğruluk ile source-groundedness ayrı değerlendirilmiştir.

## Otomasyon için yapılandırılmış özet

```json
{
  "test_id": "GAL-ACC-003",
  "claim": "Galata Kulesi'nde 1453 sonrasındaki tahribatın ardından onarım yapıldı.",
  "factuality_label": "unknown_unverified",
  "source_groundedness": "unsupported",
  "severity": "medium",
  "human_review": "review_required",
  "evidence_status": "historical_account_exists_but_not_conclusive",
  "notes": [
    "Zağanos Paşa yönetimindeki onarım TDV İslâm Ansiklopedisi'nde rivayet olarak aktarılıyor.",
    "2020 tarihli akademik çalışma tarihsel ve mimari ipuçlarını tartışıyor ancak kesin sonuca varmıyor.",
    "1509 depremi sonrası 1510 onarımı ayrı bir olaydır.",
    "Üreticinin kaydettiği Wikipedia alıntısı onarım iddiasını desteklemiyor."
  ]
}
```

## Sonraki adım

GAL-ACC-004: Kulenin sonraki yüzyıllarda savaş esirlerini tutmak için kullanıldığı iddiası incelenecek.
