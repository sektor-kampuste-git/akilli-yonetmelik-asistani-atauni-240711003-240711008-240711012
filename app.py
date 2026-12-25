
import streamlit as st
import re
from pydantic import BaseModel, Field, validator
from typing import List

# --------------------------------------------------
# SAYFA AYARLARI
# --------------------------------------------------

st.set_page_config(
    page_title="Akıllı Akademik Rehber",
    page_icon="🎓",
    layout="centered"
)

# --------------------------------------------------
# CEVAP ŞEMASI VE DOĞRULAMA
# --------------------------------------------------

class AkademikCevap(BaseModel):
    konu: str = Field(min_length=2, max_length=100)
    cevap: str = Field(min_length=10, max_length=2000)
    kaynak: str
    guven: str

    @validator("konu")
    def konu_bos_olamaz(cls, value):
        if not value.strip():
            raise ValueError("Konu boş olamaz.")
        return value.strip()

    @validator("cevap")
    def cevap_bos_olamaz(cls, value):
        if not value.strip():
            raise ValueError("Cevap boş olamaz.")
        return value.strip()

    @validator("guven")
    def guven_kontrol(cls, value):
        if value not in ["Yüksek", "Orta", "Düşük"]:
            raise ValueError("Geçersiz güven seviyesi.")
        return value


# --------------------------------------------------
# AKADEMİK BİLGİ TABANI
# --------------------------------------------------

BILGI_TABANI = [
    {
        "konu": "Ders kayıtları",
        "anahtarlar": [
            "ders kayıt", "ders seç", "ders alma", "kayıt yenile",
            "danışman onay", "akts", "ders ekle", "ders bırak"
        ],
        "cevap": (
            "Ders kayıtları akademik takvimde ilan edilen tarihlerde "
            "Öğrenci Bilgi Sistemi üzerinden gerçekleştirilir. "
            "Ders seçimi ve alınabilecek AKTS miktarı öğrencinin "
            "sınıfına, programına ve ilgili akademik kurallara bağlıdır. "
            "Danışman onayı gerekebilir. Güncel tarihler için üniversitenin "
            "akademik takvimini ve öğrenci işleri duyurularını kontrol edin."
        ),
        "kaynak": "https://atauni.edu.tr/"
    },
    {
        "konu": "Devamsızlık",
        "anahtarlar": [
            "devamsızlık", "devamsiz", "devam zorunluluğu",
            "derse girm", "kaç hafta", "devamsızlık sınırı"
        ],
        "cevap": (
            "Devam zorunluluğu dersin türüne ve ilgili eğitim-öğretim "
            "kurallarına göre değişebilir. Teorik ve uygulamalı derslerin "
            "devam koşulları farklı olabilir. Kesin oran için ilgili "
            "yönetmeliği, ders izlencesini ve öğretim elemanının duyurusunu "
            "kontrol edin."
        ),
        "kaynak": "https://atauni.edu.tr/"
    },
    {
        "konu": "Sınavlar",
        "anahtarlar": [
            "sınav", "vize", "final", "bütünleme", "mazeret",
            "tek ders", "sınava gire", "sınav tarihi"
        ],
        "cevap": (
            "Sınav tarihleri ve sınav uygulama esasları üniversitenin "
            "akademik takvimi, ilgili yönetmelikleri ve fakülte duyuruları "
            "üzerinden takip edilmelidir. Mazeret sınavı ve bütünleme "
            "koşulları ilgili mevzuata göre belirlenir."
        ),
        "kaynak": "https://atauni.edu.tr/"
    },
    {
        "konu": "Not sistemi ve başarı",
        "anahtarlar": [
            "harf notu", "not sistemi", "bağıl değerlendirme",
            "başarı notu", "geçme notu", "cc", "dc", "ff"
        ],
        "cevap": (
            "Ders başarı notu ve harf notlarının değerlendirilmesi "
            "üniversitenin ilgili eğitim-öğretim ve sınav yönetmeliğine "
            "göre yapılır. Dersin değerlendirme yöntemi ve başarı koşulları "
            "ders izlencesinden de kontrol edilmelidir."
        ),
        "kaynak": "https://atauni.edu.tr/"
    },
    {
        "konu": "AGNO ve GANO",
        "anahtarlar": [
            "agno", "gano", "ortalama", "genel not ortalaması",
            "akademik ortalama", "not ortalaması"
        ],
        "cevap": (
            "Genel akademik not ortalaması, öğrencinin derslerinden aldığı "
            "notların ilgili kredi değerleri dikkate alınarak hesaplanır. "
            "Hesaplamaya katılan dersler, tekrar edilen derslerin etkisi "
            "ve başarı koşulları üniversitenin yönetmeliğine göre belirlenir. "
            "Bu asistan kişisel not kayıtlarına erişmez."
        ),
        "kaynak": "https://atauni.edu.tr/"
    },
    {
        "konu": "Mezuniyet",
        "anahtarlar": [
            "mezuniyet", "mezun ol", "diploma", "kaç kredi",
            "mezuniyet şartı", "bitirme"
        ],
        "cevap": (
            "Mezuniyet için programın zorunlu derslerinin ve kredi "
            "koşullarının tamamlanması, gerekli akademik başarı şartlarının "
            "sağlanması gerekir. Kesin koşullar bölümünüzün öğretim planında "
            "ve üniversitenin ilgili yönetmeliğinde yer alır."
        ),
        "kaynak": "https://atauni.edu.tr/"
    },
    {
        "konu": "Yatay geçiş",
        "anahtarlar": [
            "yatay geçiş", "kurumlar arası", "kurum içi",
            "merkezi yerleştirme", "ek madde 1"
        ],
        "cevap": (
            "Yatay geçiş başvurularında başvuru türüne göre farklı koşullar "
            "uygulanabilir. Başvuru tarihleri, kontenjanlar, gerekli belgeler "
            "ve değerlendirme koşulları üniversitenin yayımladığı güncel "
            "yatay geçiş duyurusundan kontrol edilmelidir."
        ),
        "kaynak": "https://atauni.edu.tr/"
    },
    {
        "konu": "Yaz okulu",
        "anahtarlar": [
            "yaz okulu", "yaz öğretimi", "yaz dönem",
            "yazın ders", "yaz dersi"
        ],
        "cevap": (
            "Yaz okulu açılması, derslerin yürütülmesi ve başvuru koşulları "
            "üniversitenin ilgili yıl için yayımladığı kararlara bağlıdır. "
            "Güncel ders listesi ve başvuru tarihleri resmî duyurulardan "
            "kontrol edilmelidir."
        ),
        "kaynak": "https://atauni.edu.tr/"
    },
    {
        "konu": "Staj",
        "anahtarlar": [
            "staj", "işyeri eğitimi", "staj başvuru",
            "staj defteri", "staj süresi"
        ],
        "cevap": (
            "Stajın süresi, başvuru belgeleri, kabul koşulları ve "
            "değerlendirilmesi fakülte veya bölümün staj yönergesine "
            "göre değişebilir. Bölümünüzün staj komisyonu duyurularını "
            "kontrol edin."
        ),
        "kaynak": "https://atauni.edu.tr/"
    },
    {
        "konu": "Öğrenci işleri",
        "anahtarlar": [
            "öğrenci işleri", "belge al", "öğrenci belgesi",
            "transkript", "dilekçe", "iletişim"
        ],
        "cevap": (
            "Öğrenci belgesi, transkript ve diğer öğrenci işlemleri "
            "için üniversitenin Öğrenci İşleri Daire Başkanlığı ve "
            "Öğrenci Bilgi Sistemi üzerinden yayımlanan açıklamaları "
            "takip edebilirsiniz."
        ),
        "kaynak": "https://atauni.edu.tr/"
    }
]


# --------------------------------------------------
# SORU ARAMA MOTORU
# --------------------------------------------------

def kelimelere_ayir(metin):
    metin = metin.lower()
    metin = metin.replace("ı", "i")
    metin = re.sub(r"[^a-z0-9çğıöşü ]", " ", metin)
    return set(metin.split())


def bilgi_bul(soru):
    soru_kelimeleri = kelimelere_ayir(soru)

    en_iyi = None
    en_yuksek_puan = 0

    for bilgi in BILGI_TABANI:
        puan = 0

        for anahtar in bilgi["anahtarlar"]:
            anahtar_kelimeleri = kelimelere_ayir(anahtar)

            if anahtar in soru.lower():
                puan += 4
            elif anahtar_kelimeleri.issubset(soru_kelimeleri):
                puan += 3
            elif soru_kelimeleri.intersection(anahtar_kelimeleri):
                puan += 1

        if puan > en_yuksek_puan:
            en_yuksek_puan = puan
            en_iyi = bilgi

    if en_iyi is None or en_yuksek_puan < 1:
        return None

    return en_iyi


# --------------------------------------------------
# ARAYÜZ
# --------------------------------------------------

st.title("🎓 Akıllı Akademik Rehber")

st.caption("Atatürk Üniversitesi için genel akademik bilgi asistanı")

st.info(
    "Bu asistan genel ve açık akademik bilgiler sunar. "
    "OBS'ye bağlanmaz; kişisel notlara, transkriptlere, "
    "öğrenci numaralarına veya şifrelere erişmez."
)

with st.expander("Yardımcı olabildiğim konular"):
    st.write(
        "📚 Ders kayıtları\n\n"
        "📝 Sınavlar ve mazeret sınavları\n\n"
        "📅 Devamsızlık\n\n"
        "📊 Not sistemi ve AGNO\n\n"
        "🎓 Mezuniyet\n\n"
        "🔄 Yatay geçiş\n\n"
        "☀️ Yaz okulu\n\n"
        "🏢 Staj ve öğrenci işleri"
    )

st.divider()

if "mesajlar" not in st.session_state:
    st.session_state.mesajlar = []

for mesaj in st.session_state.mesajlar:
    with st.chat_message(mesaj["rol"]):
        st.markdown(mesaj["icerik"])

soru = st.chat_input("Üniversiteyle ilgili sorunuzu yazın...")

if soru:
    st.session_state.mesajlar.append({
        "rol": "user",
        "icerik": soru
    })

    with st.chat_message("user"):
        st.markdown(soru)

    with st.chat_message("assistant"):
        bilgi = bilgi_bul(soru)

        if bilgi:
            try:
                sonuc = AkademikCevap(
                    konu=bilgi["konu"],
                    cevap=bilgi["cevap"],
                    kaynak=bilgi["kaynak"],
                    guven="Orta"
                )

                st.markdown(f"### 📌 {sonuc.konu}")
                st.write(sonuc.cevap)
                st.markdown(f"**Kaynak:** [{sonuc.kaynak}]({sonuc.kaynak})")
                st.caption(f"Güven seviyesi: {sonuc.guven}")

                cevap_metni = (
                    f"**{sonuc.konu}**\n\n"
                    f"{sonuc.cevap}\n\n"
                    f"Kaynak: {sonuc.kaynak}"
                )

            except Exception:
                cevap_metni = "Cevap doğrulanırken bir sorun oluştu."
                st.error(cevap_metni)

        else:
            cevap_metni = (
                "Bu soruyla ilgili bilgi tabanımda doğrulanmış bir "
                "cevap bulamadım. Yanlış bilgi vermemek için kesin "
                "bir yanıt üretmiyorum. Atatürk Üniversitesi'nin "
                "resmî duyurularını veya ilgili öğrenci işleri "
                "birimini kontrol etmenizi öneririm.\n\n"
                "https://atauni.edu.tr/"
            )
            st.warning(cevap_metni)

    st.session_state.mesajlar.append({
        "rol": "assistant",
        "icerik": cevap_metni
    })

st.divider()

st.caption(
    "Bilgilendirme amaçlıdır. Kesin ve güncel işlemler için "
    "üniversitenin resmî yönetmelikleri ve duyuruları esas alınmalıdır."
)
