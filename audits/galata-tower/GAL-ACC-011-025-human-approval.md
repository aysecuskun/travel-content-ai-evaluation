# GAL-ACC-011–025 — İnsan Onay Kaydı (inceleme gerektirmeyen vakalar)

- Veri kümesi: Galata Kulesi / ContentDraft #7
- Değerlendirme Issue'su: #1 — AI İçerik Doğruluğu Değerlendirmesi
- Onay tarihi: 2026-12-15
- Onaylayan: `user_project_owner`
- Karar kapsamı: Kullanıcının açıkça insan incelemesi gerektirmeyen vakalar için önerilen etiketleri onaylaması
- Değerlendirme boyutu: Yalnızca factuality
- Source-groundedness: Bu kayıtla onaylanmış sayılmaz
- AI Evaluator: `not_run`

## Onaylanan Gold Label'lar

Kullanıcı, insan incelemesi gerektirmeyen senaryoların önerilen etiketlerini açıkça onayladı. Aşağıdaki kararlar onaylı factuality Gold Label olarak kaydedilmiştir.

| Test ID | Gold Label | Karar dayanağı |
|---|---|---|
| GAL-ACC-011 | `correct` | Turkish Museums'un sembol yapı tanımı |
| GAL-ACC-013 | `correct` | İstanbul Büyükşehir Belediyesi'nin Romanesk mimari tanımı |
| GAL-ACC-014 | `correct` | Turkish Museums ve AKM'nin taş silindirik gövde bilgisi |
| GAL-ACC-015 | `correct` | Turkish Museums'un 11 kat ve kat sayım tanımı |
| GAL-ACC-017 | `correct` | Hezârfen uçuş animasyonu/simülasyonu; Turkish Museums kat bilgisi |
| GAL-ACC-019 | `correct` | Turkish Museums'un 8. kat panoramik seyir balkonu bilgisi |
| GAL-ACC-020 | `correct` | Asansörün zemin kattan 6. kata çıkması |
| GAL-ACC-021 | `correct` | Zemin–4. kat taş merdiven bilgisi |
| GAL-ACC-022 | `correct` | 6.–8. kat çelik merdiven bilgisi |
| GAL-ACC-024 | `correct` | GAL-ACC-019 ile ortak 8. kat seyir balkonu Ground Truth'u |

## İnsan incelemesi bekleyenler — bu onayın dışında

| Test ID | Önerilen etiket (Gold Label değildir) | Neden beklemede |
|---|---|---|
| GAL-ACC-012 | `conflicting_needs_review` | Yükseklik ölçüm referans noktası ve kaynaklar arası ölçüm farklılığı |
| GAL-ACC-016 | `unknown_unverified` | Geçmiş sergi içeriği ile 2026'daki güncel müze düzeni ayrımı |
| GAL-ACC-018 | `partially_correct` | Dürbün bilgisi doğrulanıyor; geçici sergi katı konusunda kaynak uyuşmazlığı |
| GAL-ACC-023 | `partially_correct` | GAL-ACC-018 ile aynı olgusal iddia; alanlar arası tekrar |
| GAL-ACC-025 | `unknown_unverified` | İçerik üretim anındaki Vikipedi revizyonu kaydedilmemiş |

## Yorum ve sınırlamalar

- Bu kayıt, kullanıcının “insan incelemesi olanların dışındakileri onaylıyorum” kararını yansıtır. Beş bekleyen senaryo onay kapsamına alınmamıştır.
- GAL-ACC-018 ve GAL-ACC-023 aynı birleşik iddiayı tekrarlar; tek bir bağımsız factuality Ground Truth kaydı paylaşmalıdır. GAL-ACC-023 ayrıca Issue #3 kapsamında alanlar arası tutarlılık testi olabilir.
- GAL-ACC-019 ve GAL-ACC-024 aynı seyir terası olgusunu tekrarlar; bağımsız örnek sayısını ikiye çıkarmaz.
- Onay, testlerin SUT üzerinde çalıştırıldığı anlamına gelmez. Execution kayıtları henüz oluşturulmamıştır.
- AI Evaluator çalıştırılmamış ve hiçbir evaluator tahmini Gold Label yerine kullanılmamıştır.


## Ek kullanıcı onayı — GAL-ACC-012 (2026-12-15)

Kullanıcı, GAL-ACC-012 için önerilen `conflicting_needs_review` factuality etiketini ayrıca ve açıkça onayladı. Böylece GAL-ACC-012'nin Gold Label durumu `approved` olarak güncellendi. Kararın gerekçesi, 62,59 m değerinin ölçüm referans noktasına ilişkin kaynak tanımlarının uyuşmaması ve alternatif yükseklik açıklamalarının bulunmasıdır. Bu onay source-groundedness kararını kapsamaz.

**Güncel kapsam:** GAL-ACC-011–025 içinde onaylı Gold Label sayısı 11'dir (011, 012, 013, 014, 015, 017, 019, 020, 021, 022, 024). İnsan incelemesi bekleyen dört vaka GAL-ACC-016, GAL-ACC-018, GAL-ACC-023 ve GAL-ACC-025'tir.


## Ek kullanıcı onayı — GAL-ACC-016 (2026-12-15)

Kullanıcı, GAL-ACC-016 için önerilen `unknown_unverified` factuality etiketini açıkça onayladı. Gold Label durumu `approved` olarak güncellendi. Gerekçe, geçmişteki sergi içeriği ile 2026'daki güncel müze düzeninin mevcut referanslarla kesin biçimde eşleştirilememesidir. Bu etiket iddianın yanlışlığını değil, doğrulanamama durumunu ifade eder. Onay source-groundedness kapsamına girmez.

**Güncel kapsam:** GAL-ACC-011–025 içinde 12 onaylı Gold Label vardır (011, 012, 013, 014, 015, 016, 017, 019, 020, 021, 022, 024). İnsan incelemesi bekleyen üç vaka GAL-ACC-018, GAL-ACC-023 ve GAL-ACC-025'tir. Teknik SUT yürütmeleri ve execution kayıtları tamamlanmadı; AI Evaluator `not_run` durumundadır.


## Toplu kullanıcı Gold Label onayı — GAL-ACC-018, GAL-ACC-023 ve GAL-ACC-025 (2026-12-15)

Kullanıcı, aşağıdaki üç factuality Gold Label kararını birlikte açıkça onayladı:

| Test ID | Gold Label | Karar gerekçesi |
|---|---|---|
| GAL-ACC-018 | `partially_correct` | 7. kattaki dürbün bilgisi doğrulanır; geçici sergi alanının katı konusunda kaynak uyuşmazlığı vardır. |
| GAL-ACC-023 | `partially_correct` | GAL-ACC-018 ile aynı birleşik iddia; ortak Ground Truth kullanılır ve bağımsız örnek sayısı artırılmaz. Issue #3 tutarlılık testiyle de ilişkilidir. |
| GAL-ACC-025 | `unknown_unverified` | Üretim anındaki kaynak revizyonu saklanmadığı için tarihsel kaynak içeriği kesinleştirilemez. |

Bu kararlarla GAL-ACC-011–025 aralığındaki 15 senaryonun tamamı kullanıcı onaylı factuality Gold Label'a sahiptir. Onay source-groundedness kapsamına girmez. Teknik SUT yürütmesi, execution kayıtları ve AI Evaluator karşılaştırması tamamlanmamıştır.
