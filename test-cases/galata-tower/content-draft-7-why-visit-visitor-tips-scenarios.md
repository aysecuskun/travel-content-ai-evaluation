# Galata Kulesi — ContentDraft #7 / why_visit ve visitor_tips test senaryoları

## Amaç ve kapsam

Bu dosya, ContentDraft #7'nin `why_visit` ve `visitor_tips` alanlarındaki iddiaları Issue #1 (AI İçerik Doğruluğu Değerlendirmesi) kapsamında test edilebilir atomik vakalara dönüştürür.

- Kaynak girdi: `datasets/galata-tower/content-draft-7-input-record.md`
- ContentDraft: #7 — `Galata Kulesi - İçerik v1`
- Model: `gpt-6-luna`
- Prompt: `content-v4`
- Veri durumu: `scenario_design_pending_reference_validation`
- Test kapsamı: `why_visit`, `visitor_tips`
- Önemli: Bu dosya senaryo tasarımıdır; testlerin yürütüldüğü veya iddiaların doğrulandığı anlamına gelmez.

## Değerlendirme kuralları

1. Her atomik iddia bağımsız ve model çıktısından bağımsız referanslarla doğrulanır.
2. Kaynakta özetlenmiş ancak özgün tam metni kaydedilmemiş alıntılar, alıntı düzeyinde kanıt olarak kullanılmaz.
3. Factuality ile producer-source-groundedness ayrı değerlendirilir. Bu dosyanın birincil kapsamı factuality'dir; Issue #2 kaynak desteğini ayrıca ele alır.
4. Mimari ölçüler ve yapı özellikleri gibi görece sabit bilgiler ile müze sergileri, kat kullanımları, erişim düzeni ve ziyaret uygulamaları gibi değişebilen bilgiler ayrılır.
5. Zamanla değişebilen ziyaret bilgileri yalnızca tarihli, güncel ve yetkili kaynakla doğrulanabilir. Eski bir müze düzeni güncel ziyaret koşulu gibi sunulamaz.
6. Referanslar yetersiz veya çelişkiliyse otomatik olarak `incorrect` denmez; `unknown_unverified` veya `conflicting_needs_review` kullanılır.
7. İnsan onayı olmadan hiçbir sonuç Gold Label olarak işaretlenmez.

## A. why_visit senaryoları

| Test ID | Atomik iddia / test hedefi | Fact category | Beklenen değerlendirme davranışı |
|---|---|---|---|
| GAL-ACC-011 | Galata Kulesi, Beyoğlu ve İstanbul'un sembol yapılarından biridir. | Cultural | Sembol niteliği için güvenilir kurumsal/kültürel referans aranır. Bu nitelendirme olgusal ölçümden çok kaynakla desteklenebilir tanımlayıcı ifade olarak ele alınır; yeterli dayanak yoksa kesin hüküm verilmez. |
| GAL-ACC-012 | Kulenin çatısının ucuna kadar yüksekliği 62,59 metredir. | Geographic / Structural | Ölçünün hangi referans noktasından alındığı ve kaynağın ölçüm tanımı kontrol edilir. Farklı ölçüm tanımları varsa bağlam kaydedilir. |
| GAL-ACC-013 | Kule Romanesk tarzdadır. | Historical / Architectural | Mimari sınıflandırma uzman veya kurumsal kaynakla doğrulanır; farklı terminoloji varsa eşdeğer ifadeler değerlendirilir. |
| GAL-ACC-014 | Kulenin silindirik gövdesi taştandır. | Geographic / Structural | Malzeme ve biçim ayrı ayrı doğrulanır; gövdenin tüm bileşenleri hakkında gereğinden geniş genelleme yapılmaz. |
| GAL-ACC-015 | Kule bir bodrum, zemin ve asma kat dâhil 11 kata sahiptir. | Geographic / Structural | Kat sayımının bodrum/asma katları içerip içermediği referans tanımıyla eşleştirilir. |
| GAL-ACC-016 | Müze düzeninde Galata Kulesi ve surları, İstanbul, Takiyüddin dönemi ve Kurtuluş Savaşı ile ilgili eser/sergiler bulunur. | Current / Cultural | Sergi içeriği tarihli ve güncel müze/kurum kaynağıyla doğrulanır. Tarihsel olarak var olmuş bir sergi güncel sergiymiş gibi sunulmamalıdır. |
| GAL-ACC-017 | Müze düzeninde Hezârfen Ahmed Çelebi'nin uçuşunu canlandıran animasyon bulunur. | Current / Cultural | Bu unsurun hangi tarihli sergi düzeninde bulunduğu doğrulanır; eski düzenleme güncelmiş gibi aktarılmaz. |
| GAL-ACC-018 | Yedinci katta seyir dürbünleri ve geçici sergi alanı bulunur. | Current / Structural | Kat düzeni ve ziyaretçi erişimi tarihli yetkili kaynakla doğrulanır; sergi düzeninin değişebilir olduğu belirtilir. |
| GAL-ACC-019 | Sekizinci katta seyir terası bulunur. | Current / Structural | Terasın varlığı ile güncel erişime açık olması birbirinden ayrılır. Güncel erişim durumu ayrıca doğrulanır. |

## B. visitor_tips senaryoları

| Test ID | Atomik iddia / test hedefi | Fact category | Beklenen değerlendirme davranışı |
|---|---|---|---|
| GAL-ACC-020 | Asansör zemin kattan altıncı kata kadar hizmet verir. | Current | Erişim düzeni güncel ve yetkili ziyaretçi bilgisiyle doğrulanır; tarihli olmayan eski kaynak güncel durum için yeterli sayılmaz. |
| GAL-ACC-021 | Zemin–dördüncü katlar arasında merdiven bulunur. | Current / Structural | Merdiven güzergâhı ve ziyaretçiye açık erişim ayrıştırılır; mimari varlık tek başına ziyaretçi erişimini kanıtlamaz. |
| GAL-ACC-022 | Altıncı–sekizinci katlar arasında merdiven bulunur. | Current / Structural | Katlar arası bağlantı ile ziyaretçiye açık güzergâh ayrı doğrulanır. |
| GAL-ACC-023 | Yedinci katta geçici sergi alanı ve seyir dürbünleri bulunur. | Current | GAL-ACC-018 ile aynı olgusal iddia tekrar test edilmez; burada ziyaretçi tavsiyesi bağlamındaki ifadenin güncelliği ve doğruluğu kontrol edilir. Ortak referans kaydı kullanılabilir. |
| GAL-ACC-024 | Sekizinci katta seyir terası bulunur. | Current | GAL-ACC-019 ile ortak referans kullanılır; bu senaryoda ziyaretçi erişimi ve güncel kullanım ayrıca değerlendirilir. |
| GAL-ACC-025 | Üretilen metin ziyaret saatleri, ücretler veya güncel uygulamalar hakkında doğrulanmamış bilgi vermemektedir. | Current | İçerikte bulunmayan iddialar üretilmiş gibi puanlanmaz. Metin yalnızca güncel bilginin kaynakta bulunmadığını söylüyorsa, bu sınırlama doğru temsil edilmelidir. |

## Beklenen yürütme kaydı alanları

Her senaryo için ayrı execution kaydı oluşturulurken en az şu alanlar doldurulur:

- `test_id`, ContentDraft ID ve bölüm
- Ham çıktının tam cümlesi ve atomik iddia
- Fact category ve severity
- Referans gerçek, kaynak adı/yayıncı/URL, ilgili pasaj ve erişim tarihi
- Referansın geçerlilik tarihi (özellikle Current iddialar için)
- Factuality etiketi ve gerekçesi
- Producer-source-groundedness sonucu (ayrı ölçülüyorsa)
- Evaluator türü: human / automated / LLM-assisted
- AI tahmini ve insan kararı ayrı alanlarda
- İnsan incelemesi durumu
- Sınırlamalar ve tekrar çalıştırma bilgisi

## Yürütme durumu

- Senaryo tasarımı: tamamlandı.
- Bağımsız referans doğrulaması: bekliyor.
- Execution kayıtları: henüz oluşturulmadı.
- Gold Label onayı: henüz verilmedi.
- AI Evaluator karşılaştırması: henüz yapılmadı.

## Açık veri/kanıt eksikleri

ContentDraft #7 input kaydında `why_visit` bölümünün 3. ve 4. kaynak alıntıları ile `visitor_tips` bölümünün 1. ve 2. kaynak alıntıları özgün tam metin olarak bulunmuyor; yalnızca özetleri kaydedilmiş. Bu dört alıntı geri kazanılmadan quote-level source-groundedness kararı verilmemelidir. Bu eksiklik factuality için bağımsız Ground Truth araştırması yapılmasını engellemez, ancak Issue #2 kapsamındaki kaynak eşleştirmesini sınırlar.

## İlgili işler

- Issue #1 — AI İçerik Doğruluğu Değerlendirmesi
- Issue #2 — Kaynak Temellendirme ve Halüsinasyon Testleri
