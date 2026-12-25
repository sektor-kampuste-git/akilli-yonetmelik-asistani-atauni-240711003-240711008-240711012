# Güvenlik ve Sorumlu Yapay Zekâ

## 1. Veri Güvenliği
- Uygulamada gerçek öğrenci kişisel verileri kullanılmaz.
- Öğrenci numarası, T.C. kimlik numarası ve kişisel not bilgileri istenmez.
- API anahtarları `.env` dosyasında veya dağıtım ortamının gizli değişkenlerinde tutulur.
- `.env` dosyası GitHub deposuna yüklenmez.

## 2. Prompt Injection Savunması
- Kullanıcı mesajları güvenilir sistem talimatı olarak kabul edilmez.
- Kullanıcının güvenlik kurallarını yok sayma veya gizli bilgileri açıklama talepleri reddedilir.
- Cevaplar yalnızca yüklenmiş üniversite belgelerinden elde edilen bilgilerle sınırlandırılır.
- Belgelerde bulunmayan bilgiler kesin bilgi gibi sunulmaz.

## 3. Kaynak Kontrolü
- Cevaplarda mümkün olduğunda belge adı ve sayfa numarası gösterilir.
- İlgili bilgi bulunamazsa kullanıcı Öğrenci İşleri birimine yönlendirilir.
- Yönetmeliklerdeki belirsizlikler kesin hüküm olarak yorumlanmaz.

## 4. KVKK ve Gizlilik
- Sistem, 6698 sayılı Kişisel Verilerin Korunması Kanunu ilkelerine uygun tasarlanır.
- Gereksiz kişisel veri toplanmaz ve saklanmaz.
- Testlerde gerçek öğrenci verileri kullanılmaz.

## 5. İnsan Denetimi
- Sistem resmî karar verme yetkisine sahip değildir.
- Mezuniyet, kayıt, muafiyet ve disiplin gibi önemli konularda ilgili üniversite biriminden doğrulama yapılmalıdır.
- Yapay zekâ çıktıları bilgilendirme amacı taşır.

## 6. Risk Sınıflandırması
Bu proje, öğrenciye yönetmelik ve akademik süreçler hakkında bilgilendirme sunan bir yardımcı sistemdir. Mevcut kapsamıyla yüksek riskli kararları otomatik olarak vermek üzere tasarlanmamıştır. Nihai değerlendirme ve kararlar yetkili üniversite personeline aittir.

## 7. Sınırlılıklar
- PDF metin çıkarımı başarısız olursa ilgili belge cevaplarda kullanılamayabilir.
- Anahtar kelime tabanlı arama, anlam bakımından benzer ancak farklı kelimeler içeren soruları kaçırabilir.
- Sistem güncel yönetmeliklerin yüklenmesine bağlıdır.
