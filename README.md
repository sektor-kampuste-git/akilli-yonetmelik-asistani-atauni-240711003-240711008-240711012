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
