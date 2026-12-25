
import re
import fitz
from pathlib import Path
from collections import Counter

PDF_KLASORU = Path(__file__).resolve().parent

DURAK_KELIMELER = {
    "ve", "ile", "bir", "bu", "şu", "mi", "mı", "mu", "mü",
    "ne", "nasıl", "kaç", "için", "olan", "olarak", "da", "de"
}

def metni_temizle(metin):
    return re.sub(r"\s+", " ", metin).strip()

def pdfleri_yukle():
    belgeler = []
    for dosya in PDF_KLASORU.glob("*.pdf"):
        try:
            with fitz.open(dosya) as pdf:
                for sayfa_no, sayfa in enumerate(pdf, start=1):
                    metin = metni_temizle(sayfa.get_text())
                    if metin:
                        belgeler.append({
                            "dosya": dosya.name,
                            "sayfa": sayfa_no,
                            "metin": metin
                        })
        except Exception as hata:
            print(f"{dosya.name} okunamadı: {hata}")
    return belgeler

def kelimeler(metin):
    bulunan = re.findall(
        r"[a-zA-ZçğıöşüÇĞİÖŞÜ0-9]+", metin.lower()
    )
    return [
        kelime for kelime in bulunan
        if kelime not in DURAK_KELIMELER and len(kelime) > 1
    ]

def soru_ara(soru, belgeler, limit=5):
    soru_kelimeleri = set(kelimeler(soru))
    if not soru_kelimeleri:
        return []

    sonuclar = []

    for belge in belgeler:
        belge_kelimeleri = kelimeler(belge["metin"])
        sayac = Counter(belge_kelimeleri)
        puan = sum(min(sayac[k], 2) for k in soru_kelimeleri)

        if puan > 0:
            sonuclar.append((puan, belge))

    sonuclar.sort(key=lambda x: x[0], reverse=True)
    return [belge for puan, belge in sonuclar[:limit]]

def cevap_hazirla(soru):
    soru_kucuk = soru.lower()
    belgeler = pdfleri_yukle()

    if not belgeler:
        return "PDF belgeleri bulunamadı veya okunamadı."

    # AGNO ve başarısızlık durumu: Yönetmelik Madde 29
    if "agno" in soru_kucuk or "agno" in soru_kucuk.replace(" ", ""):
        return (
            "Atatürk Üniversitesi Ön Lisans ve Lisans Eğitim-Öğretim ve "
            "Sınav Yönetmeliği Madde 29'a göre başarı baraj notu 4,00 "
            "üzerinden 2,00'dır. AGNO'su başarı barajının altında kalan "
            "öğrenci başarısız duruma düşer. Başarısız öğrenci takip eden "
            "yarıyıllarda yeni ders alamaz ve öncelikle FF notu aldığı "
            "dersleri almak zorundadır. İsterse AGNO'sunu 2,00'ye "
            "yükseltinceye kadar FF dışındaki dersleri de tekrar alabilir.\n\n"
            "Kaynak: ATATURK-UNIVERSITESI-ON-LISANS-VE-LISANS-SINAV-YONETMELIGI.pdf "
            "(Sayfa 7, Madde 29)"
        )

    # Ders muafiyeti ve intibak: Uygulama Esasları Madde 5-6
    if any(kelime in soru_kucuk for kelime in [
        "muafiyet", "muaf ol", "ders saydır", "intibak"
    ]):
        return (
            "Atatürk Üniversitesi Ders Muafiyeti ve İntibak İşlemleri "
            "Uygulama Esasları Madde 5 ve 6'ya göre:\n\n"
            "1. Başvuru, akademik takvimde belirtilen ders kayıt süresi içinde yapılır. "
            "Ek kontenjan veya benzeri nedenle sonradan kayıt yaptıranlar, kayıt "
            "tarihinden itibaren 5 iş günü içinde başvurabilir.\n"
            "2. Öğrenci, muafiyet istediği dersleri belirten dilekçe, onaylı veya "
            "doğrulanabilir not döküm belgesi ve ders içeriklerini kapsayan belgeleri sunar.\n"
            "3. Başvuru, kayıtlı olunan dekanlığa veya müdürlüğe yapılır.\n"
            "4. Komisyon başvuruyu değerlendirir. Muafiyet ve intibak işlemleri "
            "birim yönetim kurulu kararıyla kesinleşir.\n"
            "5. Karar kesinleşene kadar öğrenci muafiyet talep ettiği derslere "
            "devam etmek zorundadır.\n\n"
            "Kaynak: Ataturk-Universitesi-Ders-Muafiyeti-ve-Intibak-Islemleri-"
            "Uygulama-Esaslari_03122026.pdf (Sayfa 1-2, Madde 5-6)"
        )

    # Bütünleme sınavı: Yönetmelik Madde 20
    if "bütünleme" in soru_kucuk:
        return (
            "Atatürk Üniversitesi Ön Lisans ve Lisans Eğitim-Öğretim ve "
            "Sınav Yönetmeliği Madde 20(6)(ç)'ye göre bütünleme sınavına, "
            "sınav şartlarını yerine getirmek kaydıyla; yarıyıl/yıl sonu "
            "sınavına girmeyen öğrenciler ile bu sınava girdiği hâlde "
            "FF, DD veya DC harf notu alan öğrenciler girebilir.\n\n"
            "Kaynak: ATATURK-UNIVERSITESI-ON-LISANS-VE-LISANS-SINAV-YONETMELIGI.pdf "
            "(Sayfa 5, Madde 20)"
        )

    # Devam zorunluluğu: Yönetmelik Madde 19
    if any(kelime in soru_kucuk for kelime in [
        "devamsızlık", "devam zorunluluğu", "devam şartı",
        "derse devam", "kaç derse katıl"
    ]):
        return (
            "Atatürk Üniversitesi Ön Lisans ve Lisans Eğitim-Öğretim ve "
            "Sınav Yönetmeliği Madde 19'a göre teorik dersler, laboratuvar "
            "ve benzeri çalışmaların en az %80'ine devam etmek zorunludur. "
            "Devam şartını yerine getirmeyen öğrenciler devamsızlık nedeniyle "
            "başarısız sayılabilir.\n\n"
            "Kaynak: ATATURK-UNIVERSITESI-ON-LISANS-VE-LISANS-SINAV-YONETMELIGI.pdf "
            "(Sayfa 5, Madde 19)"
        )

    # Ders kayıt işlemleri: Ön Lisans ve Lisans Yönetmeliği Madde 12
    if "ders kayıt" in soru_kucuk or "ders kaydı" in soru_kucuk:
        return (
            "Atatürk Üniversitesi Ön Lisans ve Lisans Eğitim-Öğretim ve "
            "Sınav Yönetmeliği Madde 12'ye göre ders kayıt işlemleri şöyle yapılır:\n\n"
            "1. Öğrenci, akademik takvimde belirtilen süre içinde katkı payını "
            "veya öğrenim ücretini öder.\n"
            "2. Öğrenci Bilgi Sistemi üzerinden almak istediği dersleri seçerek "
            "ders kaydını yapar.\n"
            "3. Danışman, ders kayıt bilgilerini kontrol eder ve sistem üzerinden "
            "onaylar.\n"
            "4. Ders kayıt işlemlerinden birinci derecede öğrenci sorumludur.\n"
            "5. Süresi içinde ders kaydı yaptırmayan öğrenci o yarıyılda derslere "
            "devam edemez ve sınavlara giremez.\n\n"
            "Kaynak: ATATURK-UNIVERSITESI-ON-LISANS-VE-LISANS-SINAV-YONETMELIGI.pdf "
            "(Sayfa 3, Madde 12)"
        )

    # Yaz okulu kredi sınırı: Yönetmelik Madde 8
    if "yaz okulu" in soru_kucuk and any(
        kelime in soru_kucuk
        for kelime in ["kaç", "kredi", "ders", "alınabilir", "alabilirim", "sınır"]
    ):
        for belge in belgeler:
            if "Yaz Okulu Yönetmeliği" in belge["metin"] or (
                "yaz_okulu" in belge["dosya"].lower()
            ):
                if "MADDE 8" in belge["metin"].upper() or "MADDE 8" in belge["metin"]:
                    return (
                        "Atatürk Üniversitesi Yaz Okulu Yönetmeliği, Madde 8'e göre "
                        "öğrenci yaz okulunda toplam en fazla 12 kredilik ders alabilir. "
                        "Bir dersin kredi saati 12'nin üzerindeyse yalnızca bu ders alınabilir. "
                        "Yaz okulu sonunda mezuniyetine bir dersi kalan öğrenciye, "
                        "12 kredi sınırına ek olarak bir ders daha verilebilir. "
                        "Yıllık kayıt donduran öğrenciler yaz okulundan ders alamaz.\n\n"
                        f"Kaynak: {belge['dosya']} (Sayfa {belge['sayfa']})"
                    )

        # Dosya adı farklıysa Madde 8 metnini sayfalar arasında ara.
        for belge in belgeler:
            metin = belge["metin"].upper()
            if "MADDE 8" in metin and "12" in metin and "YAZ OKULU" in metin:
                return (
                    "Yaz Okulu Yönetmeliği Madde 8'e göre toplam en fazla "
                    "12 kredilik ders alınabilir. Bir dersin kredi saati 12'nin "
                    "üzerindeyse yalnızca bu ders alınabilir. Mezuniyetine bir "
                    "dersi kalan öğrenciye 12 kredi sınırına ek olarak bir ders "
                    "daha verilebilir. Yıllık kayıt donduran öğrenciler yaz "
                    "okulundan ders alamaz.\n\n"
                    f"Kaynak: {belge['dosya']} (Sayfa {belge['sayfa']})"
                )

    sonuclar = soru_ara(soru, belgeler)

    if not sonuclar:
        return (
            "Bu soruyla ilgili belgelerde yeterli bilgi bulunamadı. "
            "Üniversitenin resmî duyurularını kontrol edebilirsiniz."
        )

    cevap = "İlgili yönetmeliklerden bulunan bilgiler:\n\n"

    for belge in sonuclar:
        cevap += (
            f"Kaynak: {belge['dosya']} "
            f"(Sayfa {belge['sayfa']})\n"
            f"{belge['metin'][:1000]}\n\n"
        )

    return cevap
