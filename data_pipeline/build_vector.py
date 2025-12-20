from sentence_transformers import SentenceTransformer
import faiss
import json
import numpy as np
from pathlib import Path


def main():
    # 1. 임베딩 모델 로딩
    model = SentenceTransformer("snunlp/KR-SBERT-V40K-klueNLI-augSTS")

    # 2. 조항 데이터 로드
    with open("data/chunks/articles.json", encoding="utf-8") as f:
        docs = json.load(f)

    texts = [doc["text"] for doc in docs]

    # 3. 임베딩
    embeddings = model.encode(
        texts,
        convert_to_numpy=True,
        show_progress_bar=True
    )

    # 4. FAISS 인덱스 생성
    index = faiss.IndexFlatL2(embeddings.shape[1])
    index.add(embeddings)

    # 5. 저장
    vector_dir = Path("data/vector")
    vector_dir.mkdir(parents=True, exist_ok=True)

    faiss.write_index(index, str(vector_dir / "info_disclosure.faiss"))
    np.save(vector_dir / "metadata.npy", docs)

    print(f"✅ Vector index built: {len(docs)} chunks")


if __name__ == "__main__":
    main()
