# Akıllı Akademik Rehber

**Atatürk Üniversitesi öğrencileri için Türkçe akademik yönetmelik asistanı.**

## Proje Hakkında

Akıllı Akademik Rehber, Atatürk Üniversitesi öğrencilerinin akademik yönetmelikler, sınavlar, ders kayıtları ve öğrenci işlemleri hakkındaki sorularına resmî PDF belgelerinden yararlanarak cevap vermeyi amaçlayan bir projedir.

Projenin temel amacı, öğrencilerin akademik kurallara daha hızlı ve anlaşılır biçimde ulaşmasını sağlamaktır.

## Projemizi Farklı Kılan Özellikler

- **Akademik durum analizi:** Öğrencinin anlattığı duruma uygun yönetmelik bilgilerini bulmayı hedefler.
- **Yönetmelik karşılaştırma:** Farklı tarihlerde yayımlanan yönetmelik sürümlerini karşılaştırmak planlanmaktadır.
- **Kaynak gösterimi:** Bulunan bilgilerin belge adı ve sayfa numarasıyla sunulması.
- **Güvenilir cevap yaklaşımı:** Kaynaklarda yeterli bilgi bulunmadığında tahmin yürütmek yerine kullanıcıyı bilgilendirme.

## Mevcut Sistem

- Python ile geliştirilmiştir.
- Streamlit arayüzü kullanır.
- PDF belgelerinden metin çıkarır.
- Anahtar kelime tabanlı arama ile ilgili belge bölümlerini bulur.
- Cevaplarda belge adı ve sayfa numarasını gösterir.
- Pydantic ile yapılandırılmış cevap doğrulaması içeren Mirza dalı da bulunmaktadır.
- Değerlendirme için 15 test senaryosu hazırlanmıştır.

**Not:** Mevcut belge arama yöntemi anahtar kelime eşleşmesine dayanmaktadır. Embedding tabanlı anlamsal arama ve üretken yapay zekâ entegrasyonu henüz tamamlanmış özellikler olarak sunulmamaktadır.

## Kullanılan Teknolojiler

- Python
- Streamlit
- PyMuPDF
- Pydantic
- unittest
- Git ve GitHub

## Veri Kaynakları

Atatürk Üniversitesi tarafından yayımlanan resmî yönetmelikler, yönergeler ve akademik uygulama esasları.

## Değerlendirme ve Testler

- Toplam 15 test senaryosu hazırlanmıştır.
- 10 normal kullanım senaryosu bulunmaktadır.
- 5 adversarial güvenlik senaryosu bulunmaktadır.
- Testler Google Colab ortamında çalıştırılmış ve 15/15 başarılı sonuç alınmıştır.
- Yerel bilgisayarda tekrar çalıştırma sonucu ayrıca eklenecektir.

## Güvenlik ve Gizlilik

- Gerçek öğrenci kişisel verileri kullanılmamalıdır.
- Kullanıcıdan gereksiz kişisel bilgi istenmez.
- Güvenlik kurallarını aşmaya yönelik girişimler değerlendirme senaryolarında test edilir.
- Sistem resmî akademik karar verme yetkisine sahip değildir.
- Önemli akademik işlemler ilgili üniversite biriminden doğrulanmalıdır.

Ayrıntılar: `docs/guvenlik.md`

## Model Kartı

Sistemin çalışma yaklaşımı, veri kaynakları ve sınırlılıkları `docs/model_karti.md` dosyasında açıklanmıştır.

## Proje Ekibi

- İsmail Dumlu — GitHub: [@ismaildumlu](https://github.com/ismaildumlu)
- Ahmet Kurt — GitHub: [@ahmet5891](https://github.com/ahmet5891)
- Mehmet Mirza Erdem — GitHub: [@mirzaerdem](https://github.com/mirzaerdem)

## Kurulum

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Gelecek Geliştirmeler

- Türkçe embedding tabanlı anlamsal arama
- Vektör veritabanı entegrasyonu
- Yapay zekâ model sağlayıcılarının entegrasyonu
- Yönetmelik sürümlerinin karşılaştırılması
- Daha kapsamlı otomatik değerlendirme ve güvenlik testleri

## Proje Durumu

Proje geliştirme aşamasındadır. Mevcut özellikler ile planlanan geliştirmeler README içerisinde ayrı ayrı belirtilmiştir.
# 🎓 Akıllı Akademik Rehber

**Atatürk Üniversitesi için Türkçe, kaynak gösteren ve güvenilir akademik yönetmelik asistanı**

## 1. Proje Hakkında

Akıllı Akademik Rehber, Atatürk Üniversitesi öğrencilerinin üniversite yönetmelikleri, akademik kurallar ve öğrenci işlemleri hakkındaki sorularına Türkçe yanıt vermek amacıyla geliştirilen yapay zekâ destekli bir akademik danışmanlık sistemidir.

Projenin temel amacı, öğrencilerin karmaşık yönetmelik metinlerini kolayca anlamalarını, ihtiyaç duydukları akademik bilgilere hızlı ulaşmalarını ve verilen cevapları resmî kaynaklardan doğrulayabilmelerini sağlamaktır.

Sistem; yönetmeliklerden bilgi getirme, kaynak gösterme, yapılandırılmış cevap üretme ve güvenlik kontrolleri gibi özellikleri bir araya getirecek şekilde tasarlanmıştır.

## 2. Projemizi Farklı Kılan Özellikler

- **Akademik durum analizi:** Öğrencinin anlattığı akademik duruma uygun yönetmelik maddelerini bulma ve açıklama.
- **Yönetmelik karşılaştırma:** Farklı tarihlerde yayımlanan yönetmelik sürümlerindeki değişiklikleri belirleme.
- **Doğrudan kaynak gösterme:** Cevapların dayandığı belgeyi, sayfayı ve ilgili madde numarasını gösterme.
- **Güvenilir cevap sistemi:** Kaynaklarda yeterli bilgi bulunmadığında tahmin yürütmek yerine kullanıcıyı bilgilendirme.
- **Türkçe doğal dil desteği:** Aynı akademik sorunun farklı ifadelerle sorulmasını anlayabilme.
- **Gizlilik odaklı yaklaşım:** OBS hesaplarına ve kişisel öğrenci kayıtlarına erişmeden genel akademik rehberlik sağlama.

## 3. Sistem Özellikleri

### Akademik soru-cevap sistemi

Öğrenciler doğal Türkçe kullanarak akademik sorular sorabilir.

Sistemin kapsadığı başlıca konular:

- Ders kayıtları ve ders seçimi
- Devamsızlık ve devam zorunluluğu
- Vize, final, bütünleme ve mazeret sınavları
- Sınav sonuçlarına itiraz
- Harf notları ve başarı değerlendirmesi
- AGNO ve GANO hesaplama kuralları
- Mezuniyet koşulları
- Yatay geçiş
- Yaz okulu
- Staj ve uygulamalı eğitim
- Öğrenci işleri işlemleri

### RAG tabanlı bilgi erişimi

Sistem, üniversitenin resmî yönetmelik ve yönerge belgelerinden ilgili bilgileri bulmak üzere Retrieval-Augmented Generation (RAG) yaklaşımıyla tasarlanmıştır.

RAG işlem akışı:

1. Resmî PDF ve metin belgeleri sisteme alınır.
2. Belgeler metin parçalarına ayrılır.
3. Metin parçaları vektör temsillerine dönüştürülür.
4. Kullanıcının sorusuyla ilgili parçalar aranır.
5. Bulunan bilgiler cevap oluşturma sürecine aktarılır.
6. Cevapla birlikte kaynak bilgisi gösterilir.

### Kaynak gösterme

Sistem cevaplarda mümkün olduğunda aşağıdaki bilgileri sunar:

- Yönetmelik veya belge adı
- İlgili madde numarası
- Sayfa numarası
- Resmî belge bağlantısı

### Güvenilir cevap üretimi

Bilgi tabanında yeterli dayanak bulunmadığında sistem kesin olmayan bilgiler üretmek yerine kullanıcıyı resmî kaynaklara yönlendirir.

## 4. Teknik Mimari

Projenin temel bileşenleri:

| Bileşen | Görevi |
|---|---|
| Streamlit | Kullanıcı arayüzü |
| Python | Uygulama ve iş mantığı |
| RAG | Yönetmeliklerden bilgi getirme |
| Vektör arama | İlgili belge parçalarını bulma |
| Pydantic | Yapılandırılmış çıktıları doğrulama |
| LLM sağlayıcıları | Türkçe cevap üretimi |
| GitHub | Sürüm kontrolü ve ekip çalışması |

### Sistem akışı

```text
Kullanıcı
   |
   v
Streamlit Arayüzü
   |
   v
Soru Analizi
   |
   v
RAG Bilgi Erişimi
   |
   v
Resmî Yönetmelik Belgeleri
   |
   v
İlgili Bilgilerin Getirilmesi
   |
   v
Yapay Zekâ Modeli
   |
   v
Pydantic Çıktı Doğrulaması
   |
   v
Kaynaklı Akademik Cevap
```

## 5. Yapılandırılmış Çıktı ve Doğrulama

Sistem cevapların belirlenen bir şemaya uygun olmasını sağlamak amacıyla Pydantic kullanacak şekilde tasarlanmıştır.

Cevap şemasında şu alanlar bulunur:

- Konu
- Cevap metni
- Kaynak belge
- Madde ve sayfa bilgisi
- Güven seviyesi

Doğrulama kontrolleri:

1. Cevap metninin boş olmaması.
2. Konu bilgisinin geçerli olması.
3. Güven seviyesinin izin verilen değerlerden biri olması.

## 6. Model Sağlayıcıları

Sistem, farklı yapay zekâ sağlayıcılarıyla çalışabilecek sağlayıcıdan bağımsız bir mimari hedeflemektedir.

Yapılandırmada kullanılacak temel ortam değişkenleri:

```env
MODEL_PROVIDER=
MODEL_NAME=
API_KEY=
BASE_URL=
```

Farklı sağlayıcılar arasında geçiş yapılabilmesi ve API bilgilerinin kaynak kodunda tutulmaması amaçlanmaktadır.

## 7. Güvenlik ve Gizlilik

Projenin güvenlik yaklaşımı:

- OBS sistemine doğrudan bağlantı kurulmaması.
- Öğrencilerin kişisel not ve transkript bilgilerinin istenmemesi.
- API anahtarlarının ortam değişkenlerinde tutulması.
- Prompt injection saldırılarına karşı girdi ve talimat kontrolleri.
- Kullanıcı yetkilerinin sınırlandırılması.
- Yönetmelik dışındaki bilgilerin resmî bilgi gibi sunulmaması.
- Belirsiz durumlarda insan kontrolüne ve ilgili üniversite birimine yönlendirme.

### KVKK ve yapay zekâ yönetişimi

Sistem kişisel öğrenci kayıtlarına erişmeyecek şekilde tasarlanmıştır. Veri minimizasyonu ve gizlilik ilkeleri esas alınır.

Projenin kullanım amacı, öğrencilere genel akademik bilgi sunmaktır. Sistem resmî akademik karar verme yetkisine sahip değildir.

AB Yapay Zekâ Yasası (EU AI Act) açısından sistemin kullanım amacı ve risk sınıflandırması proje dokümantasyonunda gerekçeli olarak değerlendirilecektir.

## 8. Değerlendirme ve Test Süreci

Sistem performansını değerlendirmek amacıyla otomatik test altyapısı hedeflenmektedir.

Değerlendirme kapsamı:

- En az 15 normal kullanıcı sorusu.
- En az 5 adversarial ve yanıltıcı soru.
- Yanlış veya kaynaksız cevap üretme denemeleri.
- Prompt injection testleri.
- Kişisel veri isteme ve gizlilik testleri.
- Kaynak doğruluğu kontrolleri.
- Pydantic şema doğrulama testleri.

Test sonuçlarının başarı oranı, başarısız vakalar ve değerlendirme tarihiyle birlikte raporlanması hedeflenmektedir.

GitHub Actions kullanılarak testlerin otomatik çalıştırılması planlanmaktadır.

## 9. Maliyet Analizi

Projenin maliyet değerlendirmesinde şu unsurlar dikkate alınacaktır:

- Kullanılan model sağlayıcısı.
- Girdi ve çıktı token miktarı.
- İstek başına tahmini maliyet.
- Aylık tahmini kullanım maliyeti.
- Önbellekleme (cache) kullanımı.
- Ücretsiz ve yerel model alternatifleri.

Maliyetlerin gerçek kullanım ve sağlayıcı fiyatlarına göre hesaplanması esas alınacaktır.

## 10. Kurulum ve Çalıştırma

Gerekli ortam:

- Python 3.10 veya üzeri
- pip
- Git

Depoyu indirin:

```bash
git clone https://github.com/sektor-kampuste-git/akilli-yonetmelik-asistani-atauni-240711003-240711008-240711012.git
cd akilli-yonetmelik-asistani-atauni-240711003-240711008-240711012
```

Bağımlılıkları yükleyin:

```bash
pip install -r requirements.txt
```

Uygulamayı başlatın:

```bash
streamlit run app.py
```

Gizli bilgiler gerekiyorsa `.env.example` dosyasındaki değişkenler esas alınarak yerel ortam yapılandırılır. Gerçek API anahtarları GitHub'a yüklenmez.

## 11. Demo ve Dağıtım

Uygulamanın herkese açık bir web adresi üzerinden erişilebilir olması hedeflenmektedir.

Demo bağlantısı: **Kalıcı yayın adresi oluşturulduğunda buraya eklenecektir.**

Dağıtım sürecinde:

- Ücretsiz veya uygun maliyetli barındırma seçeneği kullanılacaktır.
- Gizli bilgiler ortam değişkenlerinde tutulacaktır.
- Uygulama oturum açma gerektirmeden test edilebilir olacaktır.
- Yayınlanan sürümün temel işlevleri kontrol edilecektir.

## 12. Proje Dokümantasyonu

Depoda aşağıdaki belgeler yer alacaktır:

```text
docs/
├── kullanim_senaryosu.md
└── model_karti.md

README.md
TESLIM.md
requirements.txt
app.py
.env.example
```

- `kullanim_senaryosu.md`: Kullanıcı akışı ve örnek kullanım.
- `model_karti.md`: Sistem amacı, kullanım sınırları, değerlendirme ve riskler.
- `TESLIM.md`: Proje teslim bilgileri, ekip görevleri ve sorumluluklar.

## 13. Yapay Zekâ Kullanım Beyanı

Proje geliştirme sürecinde kod taslağı oluşturma, hata ayıklama, teknik araştırma ve dokümantasyon çalışmalarında yapay zekâ araçlarından yararlanılmaktadır.

Yapay zekâ tarafından üretilen kod ve içerikler ekip üyeleri tarafından gözden geçirilerek projeye uyarlanır. Sistem tarafından sunulan akademik bilgilerin doğruluğu resmî üniversite kaynakları üzerinden değerlendirilmelidir.

## 14. Sınırlamalar

- Sistem üniversitenin resmî karar organı değildir.
- Akademik işlemler hakkında kesin karar vermez.
- Kişisel öğrenci notlarını veya OBS kayıtlarını görüntülemez.
- Yönetmelik değişikliklerinin bilgi tabanına güncel biçimde aktarılması gerekir.
- Model cevapları ve kaynak eşleşmeleri test edilmelidir.

## 15. Proje Ekibi

| Ekip üyesi | Görev alanı | GitHub |
|---|---|---|
| İsmail Dumlu | Yönetmelik belgeleri, RAG ve kaynak erişimi | [@ismaildumlu](https://github.com/ismaildumlu) |
| Ahmet Kurt | Test, güvenlik ve değerlendirme | [@ahmet5891](https://github.com/ahmet5891) |
| Mehmet Mirza Erdem | Ana uygulama, arayüz ve entegrasyon | [@mirzaerdem](https://github.com/mirzaerdem) |

Ekip üyelerinin katkıları GitHub commit geçmişi ve teslim sorumluluk tablosu üzerinden takip edilir.

## 16. Veri Kaynakları

- [Atatürk Üniversitesi Resmî Web Sitesi](https://atauni.edu.tr/)
- Atatürk Üniversitesi tarafından yayımlanan eğitim-öğretim ve sınav yönetmelikleri.
- Üniversitenin resmî yönergeleri.
- Akademik takvim ve öğrenci işleri duyuruları.

## 17. Lisans

Proje için lisans seçimi ekip tarafından belirlenecektir.

---

**Proje:** Akıllı Akademik Rehber

**Kurum:** Atatürk Üniversitesi

**Ders:** Bulut Bilişim ve Yapay Zekâ Teknolojileri


## Otomatik Test Sonucu

Colab ortamında `python eval.py` komutu çalıştırılmıştır.

- Toplam test: 15
- Başarılı: 15
- Başarısız: 0
- Sonuç: OK


## Canlı Uygulama

[Akıllı Akademik Rehber'i aç](https://akilli-yonetmelik-asistani-atauni-240711003-240711008-24071101.streamlit.app/)


## Proje Demo Videosu

https://youtu.be/Zzl_AoRxFrA
