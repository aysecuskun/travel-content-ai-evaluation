# GAL-ACC-001 — İnsan incelemesi ve Ground Truth dosyası

- Test ID: `GAL-ACC-001`
- İnceleme tarihi: 2026-12-15
- İnceleme türü: Kaynak karşılaştırması ve iddia kapsamı kontrolü
- İnsan reviewer: `user_project_owner`
- İnsan kararı: `approved`
- Gold Label durumu: `approved`
- İnsan onaylı olgusal doğruluk Gold Label: `correct`
- İnsan onaylı kaynakla temellendirme Gold Label: `supported`
- Değerlendirici tahmini: `not_run`

## 1. İncelenen ham iddia

ContentDraft #7 içindeki story cümlesi:

> Galata Kulesi, Cenevizlilerin Galata’daki kolonisini genişletip tahkimat kurduğu dönemde, 1348’de surların baş kulesi ve gözetleme yapısı olarak inşa edildi.

GAL-ACC-001 için atomik iddia:

> Günümüzde Galata Kulesi olarak bilinen yapı, Cenevizliler tarafından 1348 yılında inşa edilmiştir.

Bu atomik iddia, Galata bölgesinde daha eski bir yapının bulunup bulunmadığı iddiasıyla aynı değildir. Ayrıca 1335–1349 tarih aralığında bölgedeki tahkimatların inşası iddiasıyla da karıştırılmamalıdır.

## 2. Üretici kaynak — bağımsız Ground Truth değildir

- Kaynak: Türkçe Wikipedia, “Galata Kulesi”
- URL: https://tr.wikipedia.org/wiki/Galata_Kulesi
- ContentDraft #7 kaynak sonucu: `59`
- İlgili üretici alıntısı: “Günümüzde Galata Kulesi olarak bilinen ... surların baş kulesi, 1348'de inşa edildi.”

Bu kaynak, modelin iddiayı hangi kanıta dayandırdığını incelemek için tutulur. Tek başına bağımsız Ground Truth veya insan onayı sayılmaz.

## 3. Bağımsız / kurumsal kaynak karşılaştırması

### A. T.C. Kültür ve Turizm Bakanlığı — Galata Kulesi tarihçe sayfası

URL: https://galatakulesi.gov.tr/tarihce

Sayfa iki ayrı tarihsel kapsamı ayırıyor:
- Bugünkü kulenin bulunduğu bölgede, Doğu Roma döneminde 500'lü yıllarda bir gözlem/fener kulesi yapılmış olabileceğini tarih literatüründe ileri sürülen bir görüş olarak aktarıyor.
- Cenevizlilerin Pera'yı ele geçirmesinden sonra surların, burçların ve Galata Kulesi'nin tamir/inşa edildiğini; 1348'de bugünkü kulenin temellerinin atıldığını belirtiyor.

Değerlendirme: Sayfa, 500'lü yıllardaki olası yapı ile bugünkü kulenin temelleri için verilen 1348 tarihini aynı iddia olarak sunmuyor. Eski yapıya ilişkin anlatım kesin hüküm değil, literatürde ileri sürülen bir olasılık olarak aktarılıyor.

### B. Turkish Museums — Galata Tower

URL: https://muze.gov.tr/s3/MysFileLibrary/566f7fe8-c812-421d-9baa-86e7bb228337.pdf

İlgili anlatım:
- Mevcut kule alanında MS 6. yüzyıldan beri bazı yapıların bulunduğunu söylüyor.
- “Galata Kulesi, bildiğimiz şekliyle” inşasını 1348'e tarihlendiriyor.
- Galata tahkimatlarının 1335–1349 arasında inşa edildiğini ayrıca belirtiyor.

Değerlendirme: Bu kaynak, bölgedeki eski yapılaşma, mevcut kule ve daha geniş tahkimat dönemi arasında açık bir kapsam ayrımı yapıyor.

### C. Hasan Sercan Sağlam (2020) — hakemli akademik makale

Başlık: “Galata Kulesi’nin Ceneviz Dönemine Yönelik Bir Yeniden Değerlendirme”
Yayın: YILLIK: Annual of Istanbul Studies, 2, 53–80.
DOI: https://doi.org/10.53979/yillik.2020.4
Makale: https://dergipark.org.tr/tr/pub/yillik/article/844752

Özetin ilgili sonucu:
- Kulenin Bizans dönemine uzanan geçmişi olduğuna dair somut veri bulunmadığını savunuyor.
- Ceneviz dönemi ve yapının mimari evreleri hakkındaki yerleşik bazı kabulleri yeniden değerlendiriyor.
- İlk yapısal değişikliğin Osmanlılar tarafından yaklaşık 1453'te yapıldığı sonucunu öne sürüyor.

Değerlendirme: Bu çalışma, eski Bizans kulesi anlatısını kesin tarihsel gerçek olarak kabul etmemek için önemli akademik karşı kanıt sunuyor. Bununla birlikte, makalenin özeti 1348 tarihinin her ayrıntısını tek başına kanıtlayan birincil belge değildir; makalenin tam argümanı ve dayandığı birincil kaynaklar gerektiğinde ayrıca incelenmelidir.

## 4. Kapsam ve çelişki analizi

Şu anki kaynaklar arasında, dar kapsamlı “bugün bildiğimiz Galata Kulesi'nin inşası 1348'e dayanır” iddiasını doğrudan yanlışlayan bir kanıt tespit edilmedi.

Görünen tarih farklılıkları farklı nesne veya olayları anlatıyor olabilir:
1. Galata bölgesinde / bugünkü kulenin bulunduğu yerde daha eski bir yapı bulunması (olası 500'ler veya 6. yüzyıl yapılaşması).
2. Ceneviz tahkimatlarının daha geniş inşa dönemi (1335–1349).
3. Bugün bildiğimiz kulenin inşası / temellerinin atılması (1348).
4. Kulenin sonraki dönemlerde onarılması veya yapısal değişiklik geçirmesi.

Bu ayrım, “1348'de bugünkü kulenin temelleri atıldı / bugün bildiğimiz kule 1348'e tarihlenir” ifadesini destekler; ancak “Galata'da ilk kez 1348'de herhangi bir kule yapıldı” veya “bugünkü yapının bütün mimari unsurları 1348'den kalmadır” gibi daha geniş iddiaları desteklemez.

## 5. İnsan tarafından onaylanan referans kararı

- Olgusal doğruluk için araştırma önerisi: `correct` (yalnızca yukarıdaki dar ve açık kapsamlı atomik iddia için; provisional).
- Kaynakla temellendirme için araştırma önerisi: `supported` (Wikipedia alıntısı, iddianın üretici kaynakta bulunduğunu gösteriyor; doğruluğu tek başına kanıtlamıyor).
- Önem derecesi: `low` (mevcut dar iddia için; kapsam genişletilirse yeniden değerlendirilmeli).
- Değerlendirici tahmini: `not_run`.
- İnsan kararı: `approved`.
- Gold Label: `approved`.

**İnsan onayı kaydı:** Kullanıcı 2026-12-15 tarihinde yukarıdaki dar kapsamlı atomik iddia için `correct` factuality ve `supported` source-groundedness kararlarını açıkça onayladı. Bu iki insan onaylı etiket GAL-ACC-001'in Gold Label referansıdır. Onay yalnızca belirtilen atomik iddia ve kapsam için geçerlidir; daha geniş iddialara genellenemez.

## 6. İnsan reviewer kararı

Aşağıdaki alanlar insan reviewer tarafından doldurulmalıdır:

- İnsan olgusal doğruluk kararı: `correct`
- İnsan kaynakla temellendirme kararı: `supported`
- Karar gerekçesi: Bugün bildiğimiz Galata Kulesi'nin 1348'e tarihlenmesi, incelenen kurumsal kaynaklarla destekleniyor. Daha eski yapı olasılığı ve 1335–1349 tahkimat dönemi farklı kapsamlar olarak ayrıldı.
- İnceleyen: `user_project_owner`
- İnceleme tarihi: `2026-12-15`
- Gold Label durumu: `approved`

Karar seçenekleri:
- `correct`: Dar kapsamlı atomik iddia doğru kabul ediliyor.
- `partially_correct`: İddia, kapsam veya tarihsel bağlam bakımından önemli bir düzeltme gerektiriyor.
- `conflicting_needs_review`: Kaynaklar aynı nesne ve aynı tarihsel olayı anlatmalarına rağmen çözülemeyen doğrudan çelişki içeriyor.
- `unknown_unverified`: Mevcut kanıtlar karar vermek için yeterli değil.

