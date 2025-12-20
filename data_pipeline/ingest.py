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

#시작 : pdf로부터 텍스트를 추출한다.
if __name__ == "__main__":
    
    # 1. 부모 디렉토리 경로 정의
    raw_dir = Path("data/raw")
    text_dir = Path("data/text")

    # 2. text 폴더가 없으면 생성# 2. 폴더가 없으면 생성 (parents=True: 상위 폴더까지 생성, exist_ok=True: 이미 있어도 에러 안 냄)
    text_dir.mkdir(parents=True, exist_ok=True)

    for pdf in raw_dir.glob("*.pdf"):
        text = extract_text_from_pdf(pdf)

        # PDF 이름 그대로 txt 생성
        out_path = text_dir / f"{pdf.stem}.txt"
        out_path.write_text(text, encoding="utf-8")

        print(f"✅ Extracted: {pdf.name} → {out_path}")