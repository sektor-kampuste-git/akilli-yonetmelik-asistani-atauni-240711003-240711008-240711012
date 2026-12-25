import os
import re
import fitz
from pathlib import Path
from collections import Counter

PDF_KLASORU = Path(".")

def metni_temizle(metin):
    metin = re.sub(r"\s+", " ", metin)
    return metin.strip()

def pdfleri_yukle():
    belgeler = []

    for dosya in PDF_KLASORU.glob("*.pdf"):
        try:
            belge = fitz.open(dosya)

            for sayfa_no, sayfa in enumerate(belge, start=1):
                metin = metni_temizle(sayfa.get_text())

                if metin:
                    belgeler.append({
                        "dosya": dosya.name,
                        "sayfa": sayfa_no,
                        "metin": metin
                    })

            belge.close()

        except Exception as hata:
            print(f"{dosya.name} okunamadı: {hata}")

    return belgeler

def kelimeler(metin):
    return set(re.findall(r"[a-zA-ZçğıöşüÇĞİÖŞÜ0-9]+", metin.lower()))

def soru_ara(soru, belgeler, limit=5):
    soru_kelimeleri = kelimeler(soru)
    sonuclar = []

    for belge in belgeler:
        belge_kelimeleri = kelimeler(belge["metin"])
        ortak = soru_kelimeleri.intersection(belge_kelimeleri)

        if ortak:
            puan = len(ortak) / max(len(soru_kelimeleri), 1)
            sonuclar.append((puan, belge))

    sonuclar.sort(key=lambda x: x[0], reverse=True)
    return [belge for puan, belge in sonuclar[:limit]]

def cevap_hazirla(soru):
    belgeler = pdfleri_yukle()

    if not belgeler:
        return "PDF belgeleri bulunamadı veya okunamadı."

    sonuclar = soru_ara(soru, belgeler)

    if not sonuclar:
        return "Bu soruyla ilgili belgelerde yeterli bilgi bulunamadı. Öğrenci İşleri ile görüşebilirsiniz."

    cevap = "İlgili yönetmeliklerden bulunan bilgiler:\n\n"

    for belge in sonuclar:
        cevap += (
            f"Kaynak: {belge['dosya']} "
            f"(Sayfa {belge['sayfa']})\n"
            f"{belge['metin'][:1200]}\n\n"
        )

    return cevap
