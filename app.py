import streamlit as st

st.set_page_config(page_title="Akıllı Akademik Rehber")

st.title("🎓 Akıllı Akademik Rehber")
st.write("Atatürk Üniversitesi Yönetmelik Asistanı")

st.write("Üniversiteyle ilgili merak ettiğiniz soruları buradan sorabilirsiniz.")

st.subheader("Yardımcı olabileceğim konular")

st.write("- Devamsızlık")
st.write("- Sınavlar")
st.write("- Ders kayıtları")
st.write("- Üniversite yönetmelikleri")

# Önceki mesajları saklama
if "mesajlar" not in st.session_state:
    st.session_state.mesajlar = []

# Mesajları ekranda gösterme
for mesaj in st.session_state.mesajlar:
    with st.chat_message(mesaj["rol"]):
        st.write(mesaj["icerik"])

# Kullanıcıdan soru alma
soru = st.chat_input("Sorunuzu buraya yazın...")

if soru:
    st.session_state.mesajlar.append({
        "rol": "user",
        "icerik": soru
    })

    with st.chat_message("user"):
        st.write(soru)

    cevap = (
        "Sorunuz alındı. Bu konuda doğru cevap verebilmek "
        "için üniversitenin resmi yönetmeliklerinden "
        "yararlanılacaktır."
    )

    with st.chat_message("assistant"):
        st.write(cevap)

    st.session_state.mesajlar.append({
        "rol": "assistant",
        "icerik": cevap
    })
