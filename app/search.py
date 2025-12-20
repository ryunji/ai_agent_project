import faiss
import numpy as np
import json
from pathlib import Path
from sentence_transformers import SentenceTransformer


VECTOR_DIR = Path("../data/vector")
INDEX_PATH = VECTOR_DIR / "info_disclosure.faiss"
META_PATH = VECTOR_DIR / "metadata.npy"

MODEL_NAME = "snunlp/KR-SBERT-V40K-klueNLI-augSTS"


class LawSearcher:
    def __init__(self):
        # 1. 모델 로드 (build_vector.py와 동일해야 함)
        self.model = SentenceTransformer(MODEL_NAME)

        # 2. FAISS 인덱스 로드
        if not INDEX_PATH.exists():
            raise FileNotFoundError(f"FAISS index not found: {INDEX_PATH}")
        self.index = faiss.read_index(str(INDEX_PATH))

        # 3. 메타데이터 로드
        if not META_PATH.exists():
            raise FileNotFoundError(f"Metadata not found: {META_PATH}")
        self.metadata = np.load(META_PATH, allow_pickle=True)

        print(f"✅ Loaded index ({self.index.ntotal} vectors)")

    def search(self, query: str, top_k: int = 5):
        """
        질문(query)에 대해 관련 법 조항 top_k개 반환
        """
        # 1. 질문 임베딩
        query_vec = self.model.encode([query], convert_to_numpy=True)

        # 2. 벡터 검색
        distances, indices = self.index.search(query_vec, top_k)

        results = []
        for rank, idx in enumerate(indices[0]):
            if idx == -1:
                continue

            doc = self.metadata[idx]

            results.append({
                "rank": rank + 1,
                "distance": float(distances[0][rank]),
                "source": doc.get("source"),
                "article": doc.get("article"),
                "text": doc.get("text")
            })

        return results


if __name__ == "__main__":
    searcher = LawSearcher()

    while True:
        query = input("\n🔎 질문을 입력하세요 (종료: exit): ").strip()
        if query.lower() in ("exit", "quit"):
            break

        results = searcher.search(query, top_k=5)

        if not results:
            print("❌ 관련 조항을 찾지 못했습니다.")
            continue

        print("\n📚 관련 법 조항")
        for r in results:
            print("-" * 60)
            print(f"[{r['rank']}] {r['article']} ({r['source']})")
            print(r["text"][:500] + ("..." if len(r["text"]) > 500 else ""))
