# GAL-ACC-002–010 — İnsan incelemesi ve Gold Label kararları

- İnceleme tarihi: 2026-12-15
- İnceleyen: `user_project_owner`
- İnceleme türü: Kullanıcı tarafından yapılan referans etiketi onayı
- İçerik: ContentDraft #7 — `story`
- Model/prompt: `gpt-6-luna` / `content-v4`
- Otomatik evaluator: `not_run`

## Karar özeti

Kullanıcı, GAL-ACC-002 ve GAL-ACC-004–010 vakalarının factuality etiketlerini `correct`, source-groundedness etiketlerini `supported` olarak onayladı. Bu kararlar, önceki geçici değerlendirmelerin yerine insan tarafından onaylanmış Gold Label olarak kaydedilmiştir.

| Test ID | İnsan onaylı olgusal doğruluk Gold Label | İnsan onaylı kaynakla temellendirme Gold Label | Gold Label durumu |
|---|---|---|---|
| GAL-ACC-002 | `correct` | `supported` | `approved` |
| GAL-ACC-003 | `partially_correct` | `unsupported` | `approved` |
| GAL-ACC-004 | `correct` | `supported` | `approved` |
| GAL-ACC-005 | `correct` | `supported` | `approved` |
| GAL-ACC-006 | `correct` | `supported` | `approved` |
| GAL-ACC-007 | `correct` | `supported` | `approved` |
| GAL-ACC-008 | `correct` | `supported` | `approved` |
| GAL-ACC-009 | `correct` | `supported` | `approved` |
| GAL-ACC-010 | `correct` | `supported` | `approved` |

## GAL-ACC-003 — 1453 sonrası müdahaleler ve onarımlar

**İnsan tarafından onaylanan factuality etiketi:** `partially_correct`

**İnsan tarafından onaylanan source-groundedness etiketi:** `unsupported` (2026-12-15).

**Karar gerekçesi:** 1453 sonrasında Galata Kulesi'nde yapısal müdahaleler ve onarımlar gerçekleştiğine ilişkin tarihsel bilgiler vardır. Bununla birlikte bilgiler tek bir kesin tarihe, tek bir onarım olayına veya bütünüyle kesinleşmiş bir kronolojiye indirgenemez. Kaynaklar farklı dönem ve müdahalelere işaret eder; Zağanos Paşa tarafından yeniden yükseltildiği anlatısı rivayet niteliğindedir. Bu nedenle özgün iddianın genel yönü bütünüyle yanlış değildir, ancak kesin ve tekil bir olay gibi sunulması aşırı kesinlik yaratır.

**Kaynakla temellendirme gerekçesi:** ContentDraft girdi kaydındaki üretici Wikipedia alıntısı, 1453 sonrasında Pera'daki Cenevizlilerin koloniyi Osmanlı yönetimine devretmesini anlatır; kuledeki hasarlı bölümlerin onarıldığını söylemez. Bu nedenle üreticinin sunduğu kanıt, onarım iddiasını desteklememektedir. Bağımsız Ground Truth bulguları, üreticinin gösterdiği kaynağın iddiayı desteklediği anlamına gelmez.

**Gold Label durumu:** Kullanıcı 2026-12-15 tarihinde factuality=`partially_correct` ve source-groundedness=`unsupported` kararlarını onayladı. İki boyut da onaylandığından GAL-ACC-003 Gold Label durumu `approved` olarak güncellendi.

## GAL-ACC-002 ve GAL-ACC-004–010 — Onay kaydı

Kullanıcı, bu vakaların her birini inceleyerek aşağıdaki iki boyutu onayladı:

- Olgusal doğruluk: `correct`
- Kaynakla temellendirme: `supported`

GAL-ACC-004 için önceki geçici `partially_correct` değerlendirmesi, kullanıcının sonraki insan incelemesi ve açık onayıyla `correct` olarak güncellendi. Bu değişiklik, “sonraki yüzyıllar” ifadesinin kapsamına ilişkin önceki ihtiyatlı değerlendirmeyi kullanıcı incelemesinin sonucu olarak supersede eder; kararın kaynağı ve tarihi bu dosyada korunur.

## Değerlendirme sınırları

1. Bu dosya insan onayını kaydeder; otomatik evaluator çalıştırması değildir.
2. Tüm evaluator tahminleri `not_run` olarak kalır.
3. İnsan onaylı Gold Label, içerik yayımlama izni veya Orchestrator PASS kararı değildir.
4. GAL-ACC-003 source-groundedness kararı 2026-12-15 tarihinde kullanıcı tarafından `unsupported` olarak onaylandı; bağımsız factuality kanıtı ile üreticinin kaynak alıntısı birbirine karıştırılmamalıdır.
5. Bu kararlar yalnızca ContentDraft #7'nin `story` iddiaları ve burada belirtilen test ID'leri için geçerlidir.
