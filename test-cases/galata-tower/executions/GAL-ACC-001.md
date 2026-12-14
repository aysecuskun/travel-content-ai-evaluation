# GAL-ACC-001 — Test yürütme kaydı

## Test bilgileri

- Test ID: `GAL-ACC-001`
- İlgili veri kaydı: `datasets/galata-tower/content-draft-7-input-record.md`
- İlgili çıktı: ContentDraft `7`, bölüm `story`
- Test durumu: `executed`
- Değerlendirme etiketi: `correct`
- Önem derecesi: `medium`
- Değerlendirme türü: Tarihsel olgusal doğruluk

## Ham çıktıdaki iddia

> Galata Kulesi ... 1348’de ... inşa edildi.

## Değerlendirilen atomik iddia

Bugün bildiğimiz Galata Kulesi'nin Cenevizliler dönemindeki inşası 1348 yılına dayanır.

## Bağımsız kaynaklar ve kanıtlar

### 1. T.C. Kültür ve Turizm Bakanlığı — Galata Kulesi tarihçesi

- URL: https://galatakulesi.gov.tr/tarihce
- İlgili ifade: Cenevizlilerin Pera'yı ele geçirmesinden sonra surlar, burçlar ve Galata Kulesi'nin tamir ve inşa edilerek 1348'de bugünkü kulenin temellerinin atıldığı belirtiliyor.
- Kaynak notu: Aynı sayfa, kulenin bulunduğu bölgede Doğu Roma döneminde, 500'lü yıllarda bir gözlem ve fener kulesi bulunmuş olabileceğini de aktarıyor. Ayrıca kulenin ilk inşa tarihinin tartışmalı olduğunu açıkça belirtiyor.

### 2. Türkiye Diyanet Vakfı İslâm Ansiklopedisi — Galata Kulesi

- URL: https://cdn2.islamansiklopedisi.org.tr/dosya/13/C13004788.pdf
- İlgili ifade: Ceneviz yönetiminin 1348 yılında Galata tahkimatının ana unsuru olan kuleyi yaptırdığı belirtiliyor.
- Kaynak notu: Ansiklopedi maddesi tarihsel anlatımını akademik kaynaklara dayandırıyor.

### 3. Turkish Museums — İstanbul Galata Kulesi

- URL: https://turkishmuseums.kprod.kultur.gov.tr/museum/detail/22341-istanbul-galata-kulesi/22341/1
- İlgili ifade: Bugün bildiğimiz Galata Kulesi'nin inşasının 14. yüzyılın ortalarına dayandığı belirtiliyor.
- Ek bağlam: Mevcut kule alanında MS 6. yüzyıldan itibaren yapılaşmalar olduğu da ifade ediliyor.

## Değerlendirme gerekçesi

Birbirinden ayrı üç kurumsal kaynak, bugün bildiğimiz Galata Kulesi'nin Ceneviz dönemindeki inşasını 14. yüzyılın ortalarına veya doğrudan 1348 yılına tarihlendiriyor. Bakanlığın tarihçe sayfası ile TDV İslâm Ansiklopedisi 1348 yılını açıkça veriyor.

Bununla birlikte, kule alanında daha eski bir gözlem/fener yapısı bulunmuş olabileceğine ilişkin tarihsel anlatı var. Bu nedenle iddiayı, bölgede aynı işlevde hiçbir eski yapı bulunmadığı şeklinde yorumlamamak gerekir. Test edilen ifade, bugün bildiğimiz Ceneviz dönemi kulenin inşa tarihidir.

Bu kapsamda iddia `correct` olarak etiketlendi.

## Kaynağa dayandırılabilirlik notu

ContentDraft'ın kullandığı Vikipedi alıntısı da 1348 tarihini açıkça içeriyor. Dolayısıyla bu testte:

- Olgusal doğruluk: `correct`
- Sağlanan kaynak alıntısının iddiayı desteklemesi: `supported`

Bu iki değerlendirme ayrı tutulmuştur. Vikipedi alıntısı bağımsız Ground Truth olarak kullanılmamış; yalnızca üretilen içeriğin kendi kaynak desteğini kontrol etmek için incelenmiştir.

## Sınırlamalar

- Bu test yalnızca inşa yılını ele alır; kulenin bulunduğu alandaki daha eski yapıların tarihini çözümlemez.
- Kaynaklar arasında daha ayrıntılı tarihsel yorum farklılıkları bulunabilir.
- Tek bir başarılı test, ajanın tüm tarihsel iddialarda güvenilir olduğunu göstermez.

## Sonuç

`GAL-ACC-001` için karar: `correct`.

İlk senaryo tamamlandı. Sonraki senaryoya geçmeden önce bu testin ham iddia, atomik iddia, bağımsız kaynak, değerlendirme etiketi ve gerekçe ayrımını koruduğundan emin olunmalıdır.
