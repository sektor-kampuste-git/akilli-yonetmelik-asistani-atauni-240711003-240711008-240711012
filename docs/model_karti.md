# Model Kartı — Akıllı Akademik Rehber

## 1. Proje Bilgisi
- **Proje adı:** Akıllı Akademik Rehber
- **Kurum:** Atatürk Üniversitesi
- **Amaç:** Öğrencilerin akademik yönetmelik ve uygulama esasları hakkında bilgi edinmesine yardımcı olmak.

## 2. Sistem Yaklaşımı
Sistem, yüklenen PDF belgelerinden metin çıkarır ve kullanıcının sorusundaki kelimelerle belge metinlerini karşılaştırır. Eşleşme puanına göre en ilgili metinleri bulup kullanıcıya sunar.

**Önemli:** Mevcut sürüm, anahtar kelime tabanlı belge arama sistemidir. Embedding, vektör veritabanı veya üretken yapay zekâ modeli kullanmamaktadır.

## 3. Veri Kaynakları
- Atatürk Üniversitesi akademik yönetmelikleri
- Eğitim-öğretim ve sınav uygulama esasları
- Yaz okulu ve muafiyet belgeleri
- Projeye yüklenen diğer resmî PDF belgeleri

## 4. Girdi ve Çıktılar
- **Girdi:** Öğrencinin Türkçe sorusu.
- **İşlem:** PDF metinlerinin çıkarılması ve kelime benzerliğine göre sıralanması.
- **Çıktı:** İlgili belge bölümleri, belge adı ve sayfa numarası.

## 5. Kullanım Alanı
- Ders kayıtları
- Sınav süreçleri
- Devam zorunluluğu
- Notlandırma
- Yaz okulu
- Ders muafiyeti ve intibak

## 6. Sınırlılıklar
- Kelime tabanlı arama, anlamca benzer farklı ifadeleri kaçırabilir.
- PDF metni çıkarılamayan belgeler kullanılamaz.
- Belgelerde bulunmayan bilgiler kesin cevap olarak verilmemelidir.
- Sistem resmî akademik karar vermez.

## 7. Güvenlik ve Gizlilik
- Gerçek öğrenci kişisel verileri kullanılmamalıdır.
- Kullanıcıdan gereksiz kişisel bilgi istenmez.
- Önemli akademik kararlar ilgili üniversite biriminden doğrulanmalıdır.

## 8. Gelecek Geliştirmeler
- Türkçe embedding modeliyle anlamsal arama
- Vektör veritabanı entegrasyonu
- Kaynak gösterimli üretken yapay zekâ cevapları
- Otomatik değerlendirme ve güvenlik testlerinin genişletilmesi
- Farklı yapay zekâ sağlayıcılarıyla entegrasyon
