import pdfplumber
from pathlib import Path

def extract_text_from_pdf(pdf_path: Path) -> str:
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text


if __name__ == "__main__":
    raw_dir = Path("data/raw")
    for pdf in raw_dir.glob("*.pdf"):
        text = extract_text_from_pdf(pdf)
        # 1. 부모 디렉토리 경로 정의
        chunks_dir = Path("data/chunks")

        # 2. 폴더가 없으면 생성 (parents=True: 상위 폴더까지 생성, exist_ok=True: 이미 있어도 에러 안 냄)
        chunks_dir.mkdir(parents=True, exist_ok=True)

        # 3. 파일 경로 지정
        out_path = chunks_dir / f"{pdf.stem}.txt"
        out_path.write_text(text, encoding="utf-8")
