import re
import json
from pathlib import Path

ARTICLE_PATTERN = re.compile(r"(제\s?\d+조[^\n]*)")


def chunk_by_article(text: str, source: str):
    matches = list(ARTICLE_PATTERN.finditer(text))
    chunks = []

    for i, match in enumerate(matches):
        start = match.start()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)

        chunk_text = text[start:end].strip()
        article = match.group().strip()

        chunks.append({
            "source": source,
            "article": article,
            "text": chunk_text
        })

    return chunks


if __name__ == "__main__":
    txt_dir = Path("data/text")          # 입력
    chunks_dir = Path("data/chunks")     # 출력
    chunks_dir.mkdir(parents=True, exist_ok=True)  # ✅ 폴더 없으면 생성

    all_chunks = []

    for txt_file in txt_dir.glob("*.txt"):
        text = txt_file.read_text(encoding="utf-8")
        chunks = chunk_by_article(text, txt_file.stem)
        all_chunks.extend(chunks)

        print(f"✅ Chunked: {txt_file.name} ({len(chunks)} articles)")

    out_path = chunks_dir / "articles.json"
    out_path.write_text(
        json.dumps(all_chunks, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )

    print(f"\n📦 Total chunks saved: {out_path}")
