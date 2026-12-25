# Akıllı Akademik Rehber
## Atatürk Üniversitesi Yönetmelik Asistanı

### 1. Proje Ekibi

| Ad Soyad | Öğrenci Numarası | GitHub |
|---|---|---|
| İsmail Dumlu | 240711003 | ismaildumlu |
| Ahmet Kurt | 240711008 | ahmet5891 |
| Mehmet Mirza Erdem | 240711012 | mirzaerdem |

### 2. Projenin Amacı

Bu projede Atatürk Üniversitesi öğrencilerinin akademik yönetmeliklere ve üniversite kurallarına daha kolay ulaşabilmesini sağlayan Türkçe bir akademik rehber uygulaması geliştirilmiştir.

Öğrenciler devamsızlık, sınavlar, ders kayıtları, yaz okulu, AGNO ve ders muafiyeti gibi konularda sorular sorabilmektedir. Sistem, üniversitenin resmî PDF belgelerinden yararlanarak cevap üretmekte ve ilgili kaynak dosya ile sayfa bilgilerini göstermektedir.

### 3. Projenin Gerçekleştirilen Özellikleri

- Türkçe soru sorma ve cevap alma.
- Atatürk Üniversitesi yönetmelik ve yönergelerindeki bilgileri arama.
- PDF belgelerinden metin çıkarma ve ilgili bölümleri bulma.
- Cevaplarla birlikte kaynak dosya ve sayfa bilgisi gösterme.
- Ders kaydı, devam zorunluluğu, bütünleme, yaz okulu, AGNO ve muafiyet gibi konularda özel cevap kuralları.
- Streamlit tabanlı web arayüzü.
- Bilgi bulunamadığında ilgili kaynaklardan yeterli sonuç alınamadığını belirtmeye yönelik arama yaklaşımı.

Sistemin mevcut sürümü anahtar kelime tabanlı belge arama ve belirli akademik konular için hazırlanmış cevap kuralları kullanmaktadır. Gelişmiş anlamsal vektör arama ve büyük dil modeli entegrasyonu mevcut sürümde tamamlanmış değildir.

### 4. Kullanılan Teknolojiler

- Python
- Streamlit
- PyMuPDF (PDF metin çıkarma)
- Pydantic (veri modeli ve doğrulama)
- Unittest (otomatik testler)
- GitHub (sürüm kontrolü ve ekip çalışması)
- Streamlit Community Cloud (uygulamanın yayınlanması)

### 5. Veri Kaynakları

Sistemde Atatürk Üniversitesi tarafından yayımlanan akademik yönetmelik ve uygulama esaslarına ait PDF belgeleri kullanılmaktadır.

Kullanılan belgeler arasında ön lisans ve lisans eğitim-öğretim yönetmeliği, yaz okulu yönetmeliği, lisansüstü eğitim-öğretim yönetmeliği, başarı değerlendirme esasları, ders muafiyeti ve intibak esasları ile çift anadal ve yandal esasları bulunmaktadır.

### 6. Sistem Mimarisi

Öğrenci Streamlit arayüzünden sorusunu girer. Uygulama, PDF belgelerinden çıkarılmış metinler üzerinde arama yaparak soruyla ilişkili bilgileri bulur.

Belirli akademik konularda tanımlanmış cevap kuralları uygulanır. Sonuçlar kullanıcıya açıklama ve kaynak bilgileriyle birlikte sunulur.

PDF işleme ve arama işlemleri `rag.py` dosyasında, kullanıcı arayüzü `app.py` dosyasında yer almaktadır.

### 7. Test ve Değerlendirme

Proje kapsamında `eval.py` dosyasında 15 otomatik test hazırlanmıştır.

Colab ortamında gerçekleştirilen son test çalıştırmasının sonucu:

- Toplam test: 15
- Başarılı test: 15
- Başarısız test: 0
- Genel sonuç: OK

Testlerde belge bulunması, sınav ve devam soruları, ders kaydı, sayfa ve dosya bilgilerinin gösterilmesi, boş ve ilgisiz sorular, kaynak gösterimi ve güvenlik amaçlı zorlayıcı sorular incelenmiştir.

`eval_cases.json` dosyasında ayrıca normal ve adversarial test senaryoları bulunmaktadır.

15 otomatik testin başarılı olması mevcut test setinin geçtiğini göstermektedir. Daha kapsamlı 30 senaryolu değerlendirme ve en az 8 farklı güvenlik senaryosunun tamamlanması henüz doğrulanmamıştır.

### 8. Güvenlik ve Kişisel Veriler

Sistemin mevcut sürümünde gerçek öğrenci kişisel verileri kullanılmamaktadır.

Uygulamanın verdiği cevaplar resmî akademik karar yerine geçmez. Öğrencilerin kesin işlem ve kararlar için ilgili üniversite birimlerine başvurması gerekir.

Güvenlik değerlendirmeleri ve yapay zekâ kullanımına ilişkin açıklamalar `docs/guvenlik.md` ve ilgili dokümantasyon dosyalarında yer almaktadır.

### 9. Maliyet ve Yayınlama

Uygulama Streamlit Community Cloud üzerinde yayınlanmıştır.

Mevcut sürümde harici ücretli bir yapay zekâ API'si kullanılmadığından soru-cevap işlemleri için model API maliyeti oluşmamaktadır. Yayınlama, kullanılan platformun ücretsiz plan koşullarına tabidir.

**Canlı uygulama:**

https://akilli-yonetmelik-asistani-atauni-240711003-240711008-24071101.streamlit.app/

### 10. Yapay Zekâ Araçlarının Kullanımı

Projenin planlanması, kod geliştirme, hata ayıklama ve dokümantasyon çalışmalarında ChatGPT'den destek alınmıştır.

Yapay zekâ desteğiyle oluşturulan veya düzenlenen çalışmalar ekip üyeleri tarafından incelenmiş ve proje dosyalarına uygulanmıştır.

### 11. Projenin Mevcut Durumu

Projenin temel uygulaması geliştirilmiş ve GitHub ana dalına aktarılmıştır.

PDF belgelerinden metin çıkarma, belge arama, akademik sorulara cevap verme, kaynak gösterme ve otomatik test altyapısı hazırlanmıştır.

Uygulama Streamlit Community Cloud üzerinde yayınlanmış ve demo videosu hazırlanmıştır.

Son otomatik test çalıştırmasında 15 testin tamamı başarılı olmuştur.

### 12. Ekip Üyelerinin Katkıları ve Sorumlulukları

**İsmail Dumlu – 240711003**

- PDF belgelerinin projeye eklenmesi ve belge kaynaklarının hazırlanması.
- `rag.py` dosyasındaki PDF metin çıkarma ve belge arama altyapısının geliştirilmesi.
- Belge ve sayfa bilgilerinin arama sonuçlarında sunulması.

**Ahmet Kurt – 240711008**

- `eval.py` dosyasındaki otomatik test altyapısının hazırlanması.
- `eval_cases.json` test senaryolarının oluşturulması.
- Güvenlik değerlendirmesi ve `docs/guvenlik.md` dokümantasyonunun hazırlanması.
- Testlerin çalıştırılması ve hataların düzeltilmesine katkı.

**Mehmet Mirza Erdem – 240711012**

- `app.py` dosyasındaki Streamlit kullanıcı arayüzünün geliştirilmesi.
- Pydantic tabanlı cevap modeli ve doğrulama kurallarının hazırlanması.
- Proje README ve kullanım/model dokümantasyonunun hazırlanması.
- Uygulamanın yayınlanması ve demo sürecinin yürütülmesi.

### 13. Demo Videosu

Projenin çalışma biçimini ve örnek soru-cevap senaryolarını gösteren demo videosu:

https://youtu.be/Zzl_AoRxFrA

### 14. Proje Deposu

Projenin kaynak kodları, PDF belgeleri, test dosyaları ve dokümantasyonu GitHub deposunda bulunmaktadır.

**GitHub:**  
https://github.com/sektor-kampuste-git/akilli-yonetmelik-asistani-atauni-240711003-240711008-240711012
