# Test Yürütme Kaydı Şablonu

> Bu şablonu her gerçek test çalıştırması için kopyalayın. Test senaryosu neyin test edileceğini tanımlar; yürütme kaydı belirli bir çalıştırmada ne olduğunu belgeler. Çıktı, etiket, tarih, kaynak veya inceleyen kararı uydurmayın. Uygun olduğunda `not_recorded` veya `not_applicable` kullanın.

## 1. Çalıştırma üstverisi

- Yürütme hedefi: `SUT_generation` / `static_artifact_evaluation` / `EUT_evaluation` / `other`
- Yürütme modu: `live` / `offline` / `replay` / `manual_review`
- Test edilen artefakt: özgün SUT çıktısı / sabit test girdisi / evaluator girdisi

- Yürütme ID:
- Test ID:
- Veri kümesi / referans kümesi sürümü:
- SUT deposu:
- SUT commit:
- Ajan:
- ContentDraft / iş akışı ID:
- Model:
- Prompt sürümü:
- Çalıştırma tarihi (UTC veya saat dilimi belirtilmiş):
- Değerlendirici türü: `human` / `automated` / `LLM_assisted` / `hybrid`
- Değerlendirici adı/sürümü:
- Yürütme durumu: `executed` / `blocked` / `error` / `not_run`
- SUT üretim çalıştırması bu test için gerekli mi: `yes` / `no` / `not_applicable`

## 2. Girdi ve ham çıktı

### Test girdisi

Tam girdiyi buraya ekleyin veya değişmez girdi kaydını belirtin.

### Ham model / ajan çıktısı

Tam çıktıyı buraya ekleyin veya değişmez artefaktın bağlantısını verin. Özgün çıktıyı sessizce düzenlemeyin veya normalleştirmeyin.

## 3. Değerlendirilen atomik iddia veya ajan davranışı

Her iddia/davranış için ayrı bir alt bölüm oluşturun. Birbirinden bağımsız doğrulanabilen birden fazla olguyu tek etikette birleştirmeyin.

### İddia / davranış 1

- İddia ID:
- Tam metin / gözlenen davranış:
- Atomik yorum:
- Olgu kategorisi / davranış kategorisi:
- Önem derecesi: `critical` / `high` / `medium` / `low` / `not_assessed`

#### Referans kanıtı

Her referans için:
- Kaynak başlığı:
- Yayıncı / yazar:
- URL:
- Yayın / güncelleme tarihi:
- Erişim tarihi ve saati:
- Destekleyen veya çürüten tam pasaj:
- Kanıt ilişkisi / kaynak bağımlılığı:
- Referansın geçerlilik dönemi (değişebilen bilgiler için):

#### İnsan referans kararı

- İnsan factuality / davranış etiketi:
- Gold Label durumu: `provisional` / `approved` / `rejected` / `not_reviewed`
- İnsan değerlendirici:
- İnsan inceleme tarihi:
- Gerekçe:
- Bilinen belirsizlik / sınırlama:

#### Otomatik değerlendirici kararı

- Tahmin edilen etiket:
- Değerlendirici gerekçesi:
- Değerlendiricinin gösterdiği kanıt:
- Güven puanı (yalnızca tanımlı/kalibre edilmiş bir puan sunuluyorsa):
- Politika / şema uyumluluğu:
- Yönlendirme kararı: `no_review` / `human_review` / `blocked`
- Değerlendirici–insan uyumu: `match` / `mismatch` / `not_compared`

#### İddia düzeyinde değerlendirme sonucu

- Sonuç: `PASS` / `FAIL` / `NEEDS_REVIEW` / `NOT_EVALUATED`
- Gerekçe:
- Gerekli takip işi:

Her atomik iddia veya davranış için 3. bölümü tekrarlayın.

## 4. Yürütme düzeyinde sonuç

- Teknik yürütme tamamlandı mı: `yes` / `no`
- Değerlendirme sonucu: `PASS` / `FAIL` / `NEEDS_REVIEW` / `NOT_EVALUATED`
- Engelleyici hatalar:
- Çözümlenmemiş inceleme maddeleri:
- Özet gerekçe:
- Sınırlamalar:

**Yürütme türlerini karıştırmayın:** Önceden üretilmiş ve değişmez biçimde kaydedilmiş bir ContentDraft'ın çevrimdışı factuality incelemesi, `static_artifact_evaluation` olarak kaydedilir; bu yeni bir SUT üretim çalıştırması değildir. Kontrollü evaluator girdileri `EUT_evaluation` kapsamında yürütülür. SUT yeniden üretimi yalnızca senaryonun amacı yeni üretim davranışını test etmekse gerekir.

Teknik yürütmenin tamamlanması ile değerlendirmenin başarılı olması farklı şeylerdir. Teknik olarak tamamlanan bir çalıştırma yine de FAIL veya NEEDS_REVIEW sonucu alabilir.

## 5. Tekrarlanabilirlik ve operasyonel kanıt

- Girdi artefaktı / hash:
- Çıktı artefaktı / hash:
- Referans veri kümesi commit:
- Günlükler / iz (trace) ID'leri:
- Token kullanımı:
- API çağrıları:
- Yeniden deneme sayısı:
- Gecikme:
- Tahmini maliyet:
- Ortam / yapılandırma:
- Ekler / ekran görüntüleri:

## 6. İnceleme ve onay

- İnceleyen:
- İnceleme durumu: `pending` / `approved` / `changes_requested`
- İnceleme notları:
- İnceleme tarihi:

## Etiket rehberi

### Olgusal doğruluk etiketleri

- `correct`
- `incorrect`
- `partially_correct`
- `unknown_unverified`
- `outdated`
- `conflicting_needs_review`

### Kaynakla temellendirme etiketleri (ayrı boyut)

- `supported`
- `partially_supported`
- `unsupported`
- `not_assessed`

Olgusal olarak doğru bir iddia, üreticinin atıf yaptığı kaynak tarafından desteklenmiyor olabilir. Tersine, bir kaynak yanlış bir iddiayı sadık biçimde aktarıyor olabilir. Bu iki boyutu ayrı kaydedin.

### PASS / FAIL / NEEDS_REVIEW

- `PASS`: Değerlendirilen davranış, tanımlı kabul ölçütlerini ve gerekli kanıt/politika kontrollerini karşılar.
- `FAIL`: Yanlış iddia, kanıtsız kesinlik, geçersiz kanıt, zorunlu kontrolün atlanması veya yanlış yönlendirme gibi tanımlı bir ölçüt ihlal edilir.
- `NEEDS_REVIEW`: Kanıt belirsiz/çelişkilidir, gerekli insan kararı bekleniyordur veya değerlendirici güvenli biçimde karar veremiyordur.
- `NOT_EVALUATED`: Geçerli bir değerlendirme henüz yapılmamıştır.

Değerlendirici tahmini Gold Label değildir. İnsan onaylı referans kararları otomatik tahminlerden ayrı saklanmalıdır.
