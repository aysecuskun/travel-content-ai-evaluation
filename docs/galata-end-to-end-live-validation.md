# Galata Kulesi — Uçtan Uca Canlı Ajan Testi

## Amaç

Travel Content AI Agent sisteminin Galata Kulesi için gerçek bir canlı çalıştırmada araştırmadan içerik ve görsel çıktısına, kalite kontrollerinden insan incelemesine kadar beklenen iş akışını tamamlayıp tamamlamadığını doğrulamak.

Bu çalışma, her ajanı tek tek LLM testlerine tabi tutmak veya açık GitHub Issue'larını sırayla yeniden ele almak değildir. Test nesnesi ajanların birlikte oluşturduğu sistem davranışıdır.

## Önceki aşamadan devralınanlar

1. **Manuel değerlendirme:** Galata Kulesi içerik iddiaları için Ground Truth, kaynaklar, senaryolar ve insan onaylı Gold Label kararları.
2. **Otomasyon ve raporlama:** Mock/canlı evaluator çalıştırmaları, execution kayıtları, Gold Label karşılaştırması, token/maliyet takibi ve Evaluation Studio dashboard'u.
3. **Issue #1 kapanışı:** 28 senaryoluk canlı toplu evaluator çalışması 28/28 başarılı tamamlandı. 17/28 Gold Label uyumu (%60,71) evaluator-human agreement oranıdır; model doğruluğu değildir.

## Test yaklaşımı

Tek bir Galata Kulesi uçtan uca çalıştırması üzerinden aşağıdaki aşamalar ve aralarındaki veri/karar aktarımı izlenir. Gerçek uygulama yapılandırmasında etkin olmayan bir aşama varmış gibi raporlanmaz.

| Aşama | Sistem düzeyinde doğrulanacak davranış | Kanıt |
|---|---|---|
| Araştırma/keşif | İlgili ve güvenilir kaynakların bulunması, kaynak metadatası ve iddialarla izlenebilirlik | DiscoveryRun ve kaynak kayıtları |
| Aday inceleme | Yinelenenlerin ve uygun olmayan adayların ele alınması; insan onay kapısının korunması | CandidateReview ve karar kaydı |
| İçerik | Onaylı araştırma girdisinden taslak oluşturulması; iddiaların kaynaklarla izlenebilmesi | ContentDraft ve kaynak ilişkileri |
| Görsel | Görsel adayının seçimi, indirme sonucu, metadata ve hak/atıf kontrolü | ImageCandidate, dosya ve rights sonucu |
| Kalite | Kalite kontrolü, başarısızlık/yeniden çalışma/karantina davranışının doğru işletilmesi | Quality sonuçları ve workflow kayıtları |
| İnsan kontrolü | İnsan incelemesi gereken aşamaların yayın izni verilmeden durması | HumanReview ve yayın izni durumu |

## Başarı ölçütleri

- Çalıştırma ve her aşama için benzersiz kayıt kimlikleri bulunması.
- Aşamalar arası veri aktarımının izlenebilir olması.
- Kaynak, iddia, içerik taslağı ve görsel adayı ilişkilerinin kanıtlanması.
- Hatalı veya eksik aşamanın başarılı olarak işaretlenmemesi.
- İnsan onayı gerektiren kapıların atlanmaması.
- Görsel indirme ve hak kontrollerinin birbirinden ayrı kaydedilmesi.
- Token, maliyet ve mevcutsa süre bilgilerinin raporlanması.
- Sonuç raporunun başarılı, başarısız, beklemede ve insan müdahalesi gereken adımları ayırması.

## Kapsam dışı

- Her ajana ayrı bir geniş LLM evaluation suite'i oluşturmak.
- Açık Issue'ları tek tek yeniden test etmek veya yalnızca bu nedenle kapatmak.
- Otomatik evaluator uyuşmazlıklarından Gold Label üretmek.
- İnsan incelemesi veya yayın onayını atlamak.
- Kanıtı bulunmayan aşamaları varsayımla başarılı saymak.

## Sonuç raporu şablonu

Canlı çalışma tamamlandığında rapor en az şu bölümleri içermelidir:

- Çalıştırma kimliği, tarih/saat, uygulama commit'i ve yapılandırma.
- Aşama bazında durum, kayıt kimliği, başlangıç/bitiş zamanı.
- Araştırma kaynakları ve içerik çıktısının izlenebilirliği.
- Görsel indirme ve hak kontrolü sonuçları.
- Hata, tekrar deneme, karantina ve insan müdahalesi.
- Token, tahmini maliyet ve süre (mevcutsa).
- Genel uçtan uca sonuç ve kanıta dayalı sınırlamalar.

**Genel sonuç**, yalnızca tüm zorunlu aşamaların kanıtları görüldüğünde başarılı olarak verilir. İnsan onayı bekleyen iş akışı tamamlanmış/yayına hazır olarak sunulmaz.
