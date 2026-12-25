
import streamlit as st
from rag import cevap_hazirla

st.set_page_config(
    page_title="Akıllı Akademik Rehber",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 Akıllı Akademik Rehber")
st.caption("Atatürk Üniversitesi için yönetmelik ve akademik bilgi asistanı")

st.info(
    "Bu asistan genel ve açık akademik bilgiler sunar. "
    "OBS'ye bağlanmaz; kişisel notları veya öğrenci bilgilerini görüntülemez."
)

st.subheader("Yardımcı olabileceğim konular")
st.write("""
- Ders kayıtları ve danışmanlık
- Sınavlar ve değerlendirme
- Devamsızlık
- AGNO ve başarı değerlendirme
- Ders muafiyeti ve intibak
- Çift anadal, yandal ve yaz okulu
""")

if "mesajlar" not in st.session_state:
    st.session_state.mesajlar = []

for mesaj in st.session_state.mesajlar:
    with st.chat_message(mesaj["rol"]):
        st.markdown(mesaj["icerik"])

soru = st.chat_input("Akademik sorunuzu buraya yazın...")

if soru:
    st.session_state.mesajlar.append({
        "rol": "user",
        "icerik": soru
    })

    with st.chat_message("user"):
        st.markdown(soru)

    with st.chat_message("assistant"):
        with st.spinner("Yönetmelikler inceleniyor..."):
            try:
                cevap = cevap_hazirla(soru)
            except Exception as hata:
                cevap = (
                    "Yanıt hazırlanırken bir hata oluştu. "
                    "Lütfen daha sonra tekrar deneyin."
                )
                st.error(str(hata))

            st.markdown(cevap)

    st.session_state.mesajlar.append({
        "rol": "assistant",
        "icerik": cevap
    })

st.caption(
    "Bilgilendirme amaçlıdır. Kesin ve güncel işlemler için "
    "üniversitenin resmî duyuruları esas alınmalıdır."
)
