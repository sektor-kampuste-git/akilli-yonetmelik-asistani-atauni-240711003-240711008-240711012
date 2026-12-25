
from pathlib import Path
from dataclasses import dataclass
from typing import List
import re

from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Yönetmelik PDF dosyalarının bulunduğu klasör
DATA_DIR = Path("data/yonetmelikler")

# Her metin parçasının yaklaşık uzunluğu
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 150


@dataclass
class DocumentChunk:
    text: str
    source: str
    page: int


def clean_text(text: str) -> str:
    """PDF metnini arama için temizler."""
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def split_text(text: str) -> List[str]:
    """Metni örtüşen parçalara ayırır."""
    chunks = []
    start = 0

    while start < len(text):
        end = start + CHUNK_SIZE
        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start += CHUNK_SIZE - CHUNK_OVERLAP

    return chunks


def load_documents() -> List[DocumentChunk]:
    """Klasördeki PDF belgelerini ve sayfalarını okur."""
    documents = []

    if not DATA_DIR.exists():
        print(f"Belge klasörü bulunamadı: {DATA_DIR}")
        return documents

    pdf_files = list(DATA_DIR.glob("*.pdf"))

    for pdf_path in pdf_files:
        try:
            reader = PdfReader(str(pdf_path))

            for page_number, page in enumerate(reader.pages, start=1):
                text = page.extract_text() or ""
                text = clean_text(text)

                if not text:
                    continue

                for chunk in split_text(text):
                    documents.append(
                        DocumentChunk(
                            text=chunk,
                            source=pdf_path.name,
                            page=page_number
                        )
                    )

        except Exception as error:
            print(f"{pdf_path.name} okunamadı: {error}")

    return documents


class RegulationRAG:
    """Yönetmelik belgelerinde ilgili metinleri arar."""

    def __init__(self):
        self.documents = load_documents()
        self.vectorizer = TfidfVectorizer(
            lowercase=True,
            ngram_range=(1, 2),
            sublinear_tf=True
        )
        self.matrix = None

        if self.documents:
            texts = [doc.text for doc in self.documents]
            self.matrix = self.vectorizer.fit_transform(texts)

    def search(self, question: str, top_k: int = 3):
        """Soruyla en alakalı belge parçalarını getirir."""

        if not question or not question.strip():
            return []

        if self.matrix is None:
            return []

        question_vector = self.vectorizer.transform([question])
        scores = cosine_similarity(
            question_vector,
            self.matrix
        ).flatten()

        best_indices = scores.argsort()[::-1][:top_k]

        results = []

        for index in best_indices:
            score = float(scores[index])

            if score <= 0:
                continue

            doc = self.documents[index]

            results.append({
                "text": doc.text,
                "source": doc.source,
                "page": doc.page,
                "score": round(score, 4)
            })

        return results

    def answer_question(self, question: str) -> str:
        """Bulunan kaynakları kullanıcıya sunar."""

        results = self.search(question)

        if not results:
            return (
                "Bu soruyla ilgili mevcut yönetmelik belgelerinde "
                "yeterli bilgi bulunamadı. Lütfen üniversitenin "
                "resmî öğrenci işleri kaynaklarını kontrol edin."
            )

        answer = "İlgili yönetmelik kaynaklarında bulunan bilgiler:\n\n"

        for number, result in enumerate(results, start=1):
            answer += (
                f"**Kaynak {number}: {result['source']}**\n"
                f"Sayfa: {result['page']}\n"
                f"İlgili metin: {result['text']}\n\n"
            )

        answer += (
            "Not: Bu metinler ilgili belgelerden alınmıştır. "
            "Kesin işlem ve güncel uygulama için resmî yönetmeliği "
            "kontrol ediniz."
        )

        return answer


if __name__ == "__main__":
    rag = RegulationRAG()

    print(f"Yüklenen metin parçası sayısı: {len(rag.documents)}")

    question = input("Akademik sorunuzu yazın: ")
    print(rag.answer_question(question))
