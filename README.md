# Travel Content AI Evaluation

**Yapay zekâ uygulamalarını ve ajan tabanlı sistemleri test etmek, değerlendirmek ve güvenilirliklerini ölçmek için bağımsız bir değerlendirme çerçevesi.**

## Proje Hakkında

Travel Content AI Evaluation, yapay zekâ tarafından üretilen çıktıların doğruluğunu, güvenilirliğini, tutarlılığını ve kalitesini değerlendirmek amacıyla geliştirilen bağımsız bir projedir.

Projenin temel amacı, geleneksel yazılım testlerinin ötesine geçerek Büyük Dil Modelleri (LLM) ve yapay zekâ ajanları kullanan sistemler için sistematik değerlendirme yöntemleri geliştirmektir.

Yapay zekâ çıktılarının yalnızca ikna edici görünmesi yeterli değildir. Üretilen bilgilerin kanıtlarla desteklenmesi, talimatlara uygun olması, belirsizlikleri doğru yönetmesi ve farklı senaryolarda tutarlı davranması gerekir.

Bu proje, söz konusu gereksinimleri ölçülebilir ve tekrarlanabilir değerlendirme süreçlerine dönüştürmeyi hedefler.

## Projenin Amaçları

- Yapay zekâ tarafından üretilen bilgilerin doğruluğunu değerlendirmek.
- Desteklenmeyen iddiaları ve olası halüsinasyonları tespit etmek.
- Kaynak gösterimi ve kanıta dayalı içerik üretimini kontrol etmek.
- Tekrarlanan çıktılar arasındaki tutarlılığı ölçmek.
- Prompt ve talimatlara uyumluluğu değerlendirmek.
- Çok dilli içeriklerin kalitesini incelemek.
- Adversarial ve uç durum senaryolarıyla sistemleri sınamak.
- Model değişikliklerinden kaynaklanan kalite kayıplarını tespit etmek.
- Token kullanımı, API maliyeti ve yanıt süresini izlemek.
- Yapılandırılmış değerlendirme raporları oluşturmak.

## Değerlendirme Alanları

| Değerlendirme Alanı | Amaç |
|---|---|
| Bilgi Doğruluğu | Üretilen bilgilerin doğruluğunu incelemek |
| Kanıta Dayandırma | İddiaların mevcut kaynaklarla desteklenmesini kontrol etmek |
| Halüsinasyon Tespiti | Uydurulmuş veya desteklenmeyen bilgileri belirlemek |
| Kaynak ve Atıf Kontrolü | Kaynakların uygunluğunu ve atıfların geçerliliğini değerlendirmek |
| Çıktı Tutarlılığı | Tekrarlanan üretimlerdeki farklılıkları ölçmek |
| Çok Dilli Kalite | Farklı dillerdeki içeriklerin doğruluğunu değerlendirmek |
| Talimat Uyumluluğu | Sistem ve kullanıcı talimatlarına uygunluğu kontrol etmek |
| Güvenlik Değerlendirmesi | Güvensiz davranışları ve politika ihlallerini tespit etmek |
| Model Regresyonu | Model değişiklikleri sonrasında kalite farklılıklarını belirlemek |
| Maliyet ve Performans | Token tüketimini, API maliyetini ve yanıt süresini ölçmek |

## Planlanan Mimari

Proje, birbirinden bağımsız ve yeniden kullanılabilir bileşenler üzerine kurulacaktır.

- **Datasets:** Değerlendirme senaryoları ve referans örnekleri.
- **Evaluators:** Otomatik değerlendirme ve doğrulama mekanizmaları.
- **Runners:** Değerlendirme senaryolarını çalıştıran bileşenler.
- **Metrics:** Kalite ve performans ölçümleri.
- **Regression:** Farklı model ve sürümlerin sonuçlarını karşılaştırma.
- **Reports:** Değerlendirme sonuçlarının raporlanması.
- **Integrations:** Harici yapay zekâ uygulamalarıyla entegrasyon.
- **Tests:** Test ve değerlendirme mekanizmalarının doğrulanması.

## Değerlendirme Yaklaşımı

Projede birden fazla değerlendirme yöntemi birlikte kullanılacaktır:

1. **Deterministik değerlendirme:** Şema, format, zorunlu alanlar ve önceden tanımlanmış kuralların otomatik kontrolü.
2. **Kanıta dayalı değerlendirme:** Üretilen iddiaların kaynaklarla ve referans verilerle karşılaştırılması.
3. **LLM destekli değerlendirme:** Bağlam ve anlam gerektiren kalite ölçümlerinin yapılması.
4. **İnsan değerlendirmesi:** Öznel veya yüksek etkili kararların insan tarafından incelenmesi.
5. **Regresyon değerlendirmesi:** Model ve prompt değişikliklerinin sonuçlara etkisinin ölçülmesi.

LLM tarafından verilen değerlendirmeler kesin doğrular olarak kabul edilmeyecektir. Değerlendiricilerin kendileri de test edilecek ve doğrulanacaktır.

## Test Otomasyonu ve CI/CD

Değerlendirme süreçlerinin otomatikleştirilmesi hedeflenmektedir.

Planlanan yetenekler:

- Otomatik değerlendirme senaryoları.
- Regresyon kontrolleri.
- Tekrarlanabilir test veri setleri.
- Yapılandırılmış kalite metrikleri.
- CI/CD süreçlerine entegrasyon.
- Belirlenen kalite eşiklerine göre değerlendirme sonuçları.

## Travel Content AI Agent ile İlişkisi

Bu proje, [Travel Content AI Agent](https://github.com/aysecuskun/travel-content-ai-agent) projesinden bağımsız olarak geliştirilmektedir.

İki projenin sorumlulukları farklıdır:

- **Travel Content AI Agent:** Araştırma, içerik üretimi ve uzmanlaşmış yapay zekâ ajanlarının iş akışlarını yönetir.
- **Travel Content AI Evaluation:** Bu sistemlerin ürettiği çıktıları, davranışlarını ve güvenilirliğini değerlendirir.

Bu ayrım, yapay zekâ sistemlerinin geliştirilmesi ile performanslarının bağımsız olarak ölçülmesini birbirinden ayırmayı amaçlar.

## Geliştirme Durumu

**Geliştirme aşamasında.**

Proje başlangıç ve mimari planlama aşamasındadır.

İlk geliştirme aşamasında yeniden kullanılabilir değerlendirme altyapısı, yapılandırılmış veri setleri, deterministik kontroller ve otomatik regresyon testlerine odaklanılacaktır.

## Temel İlkeler

- Varsayımlar yerine kanıt.
- Ölçülebilir kalite kriterleri.
- Tekrarlanabilir değerlendirme sonuçları.
- Şeffaflık ve sınırlılıkların açıkça belirtilmesi.
- Bağımsız ve yeniden kullanılabilir bileşenler.
- Sorumlu yapay zekâ değerlendirmesi.

## Lisans

Lisans seçimi henüz kesinleştirilmemiştir.
