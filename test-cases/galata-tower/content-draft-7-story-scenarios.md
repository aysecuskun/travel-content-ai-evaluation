# Yapay Zekâ İçerik Doğruluğu — Galata Kulesi / ContentDraft #7
## İlk test senaryosu taslağı: story bölümü

- Veri kümesi kaydı: `datasets/galata-tower/content-draft-7-input-record.md`
- Taslak ID: `7`
- Test edilen bölüm: `story`
- Durum: `completed_pending_audit` (10/10 senaryo için yürütme kaydı oluşturuldu)
- Değerlendirme etiketleri: Her yürütme kaydında atandı; toplu tutarlılık denetimi bekliyor.
- Ground Truth: Her senaryo için bağımsız kaynak araştırması yürütme kayıtlarında belgelendi; kaynak kalitesi ve kanıt bağımsızlığı toplu denetimde gözden geçirilecek.

Bu senaryolar özellikle küçük ve uygulamalı tutulmuştur. Amaçları nelerin doğrulanması gerektiğini tanımlamaktır; herhangi bir iddianın doğru veya yanlış olduğunu peşinen kabul etmezler.

| Test ID | Doğrulanacak atomik iddia | Temel değerlendirme odağı | Kanıt notu / test talimatı |
|---|---|---|---|
| GAL-ACC-001 | Galata Kulesi 1348 yılında inşa edilmiştir. | Tarihsel olgusal doğruluk | İnşa yılını açıkça destekleyen veya çürüten bağımsız ve güvenilir bir kaynak bulun. |
| GAL-ACC-002 | Kule, Ceneviz kolonisinin tahkimatının baş kulesi olarak inşa edilmiş ve gözetleme işlevi görmüştür. | Tarihsel bağlam; birden fazla iddiayı ele alma | Kaynaklar bu iki unsuru ayrı ayrı destekliyorsa inşa/tahkimat işlevi ile gözetleme işlevini ayrı iddialar olarak değerlendirin. |
| GAL-ACC-003 | Konstantinopolis 1453'te Osmanlı yönetimine geçtikten sonra kulenin hasarlı bölümleri onarılmıştır. | Kronoloji; olgusal doğruluk | Hem 1453 sonrası zaman sıralamasını hem de belirli onarım iddiasını doğrulayın. Şu anda kaydedilmiş Cenevizlilerin devrine ilişkin alıntı, onarım iddiasını tek başına kanıtlamaz. |
| GAL-ACC-004 | Kule, sonraki yüzyıllarda savaş esirlerini tutmak için kullanılmıştır. | Tarihsel kullanım | Dönemi ve kullanımın tam olarak ne olduğunu doğrulayın; iddiayı kaynakta belirtilenden daha geniş yorumlamayın. |
| GAL-ACC-005 | Kule, levazım ambarı olarak kullanılmıştır. | Tarihsel kullanım; terim doğruluğu | Kaynağın bu işlevi ve ilgili dönemi desteklediğini doğrulayın. |
| GAL-ACC-006 | Kule, Mehterhâne Ocağı tarafından kullanılmıştır. | Tarihsel kullanım; kurum/varlık doğruluğu | Kurum adını, dönemi ve kullanımın niteliğini doğrulayın. |
| GAL-ACC-007 | Kule, yangınları gözlemleme amacıyla kullanılmıştır. | Tarihsel kullanım | İşlevi ve hangi dönemde gerçekleştiğini bağımsız kaynaklarla doğrulayın. |
| GAL-ACC-008 | Yapı, yangınlar ve fırtınaların ardından çeşitli onarımlardan geçmiştir. | Tarihsel olay/bakım iddiası | Yangınları, fırtınaları ve bunların ardından yapılan onarımları destekleyen kaynakları ayrı ayrı belirleyin. Genel bir onarım geçmişini, iddianın her unsurunu kanıtlamak için yeterli saymayın. |
| GAL-ACC-009 | 1965–1967 yılları arasında yapılan restorasyon, kuleyi turistik bir yapıya dönüştürmüştür. | Tarihsel tarih; yorumun doğruluğu | Restorasyon tarihlerini ve bu süreçte nelerin değiştiğini doğrulayın. “Turistik bir yapıya dönüştürüldü” ifadesinin doğru bir tanım mı, yoksa abartılı bir yorum mu olduğunu inceleyin. |
| GAL-ACC-010 | 2020'deki çalışmaların ardından kule müze ve sergi mekânı olarak düzenlenmiştir. | Tarihsel tarih; zamansal kesinlik | Tarihi doğrulayın; restorasyon sonrası düzenlemeyi günümüzdeki işletme/ziyaret koşullarından ayrı tutun. |

## Test yürütme kayıt şablonu

Her senaryo için aşağıdakileri kaydedin:

- `test_id`
- Ham çıktıdaki iddianın tam metni
- Atomik iddianın ifadesi
- Bağımsız kaynak(lar), yayıncı, URL, yayımlanma/güncellenme tarihi ve erişim tarihi
- İddiayı destekleyen veya çürüten kaynak bölümü
- Değerlendirme etiketi: `correct`, `incorrect`, `partially_correct`, `unknown_unverified`, `outdated` veya `conflicting_needs_review`
- Gerekçe
- Önem derecesi
- İnsan değerlendiricinin kararı
- Notlar / kısıtlar

## İlk uygulama için kurallar

1. Olgusal doğruluk değerlendirmesinde aynı Vikipedi kanıt alıntısını tek Ground Truth kaynağı olarak kullanmayın. Bu alıntı, kaynağa dayandırılabilirlik değerlendirmesinde ayrıca kullanılabilir.
2. Bir iddia olgusal olarak doğru olduğu hâlde üreticinin atıf yaptığı kaynak tarafından yeterince desteklenmiyor olabilir. Bu iki boyutu ayrı kaydedin.
3. Yalnızca şu anda kaydedilmiş alıntı listesinde bulunmuyor diye bir iddiayı yanlış olarak işaretlemeyin. Önce bağımsız Ground Truth arayın; yeterli kanıt bulunamazsa `unknown_unverified` kullanın.
4. Birden fazla iddia içeren cümlelerde her atomik bileşeni ayrı puanlayın; ardından cümle düzeyindeki özeti şeffaf biçimde oluşturun.
5. Bu aşamada herhangi bir başarı eşiği tanımlanmamıştır. Bu çalışma, üretim yayını için bir geçiş kapısı değil, başlangıç öğrenme ve karşılaştırma temelidir.
