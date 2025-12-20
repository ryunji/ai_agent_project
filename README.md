🧠 정보공개청구(Information Disclosure) AI Agent (PoC)

 본 프로젝트는 공공기관 정보공개청구 업무를 보조하는 AI Agent의 PoC(Proof of Concept) 입니다.
법령 및 내부 문서를 기반으로 정보 공개 가능 여부를 판단하고, 그 근거 조항을 함께 제시하는 것을 목표로 합니다.

🎯 프로젝트 목적 (Why PoC?)

공공기관 및 대기업에서는
- 내부 규정·법령·지침이 방대하고
- 담당자 개인의 숙련도에 따라 판단 편차가 발생하며
- 반복적인 규정 질의·판단 업무가 많습니다.
- 본 PoC는 다음 가능성을 검증합니다:

📄 내부 문서를 벡터화하여 질의응답(RAG) 이 가능한지
⚖️ 법령 근거 기반으로 판단(공개/부분공개/비공개) 이 가능한지
🧩 해당 구조가 대기업 내부 규정 QA Agent로 확장 가능한지

🏗️ 아키텍처 개요
[법령 PDF 수집]
   ↓
[텍스트 추출]
   ↓
[조항 단위 Chunking]
   ↓
[임베딩 + FAISS 벡터 DB]
   ↓
[표현 질의(Search)]
   ↓
[판단 Agent (근거 조항 기반)]

📂 프로젝트 구조
ai-info-disclosure-agent/
├─ ingest_pdf.py        # PDF → 텍스트 추출
├─ chunk_articles.py    # 텍스트 → 조항 단위 분리
├─ build_vector.py      # 조항 → 임베딩 → FAISS 인덱스 생성
├─ search.py            # 질의 → 관련 법 조항 검색
├─ agent.py             # (예정) 판단 로직 Agent
│
├─ data/
│  ├─ raw/              # 법령 PDF 원본
│  ├─ text/             # PDF 추출 텍스트
│  ├─ chunks/           # 조항 단위 JSON
│  └─ vector/           # (gitignore) 벡터 DB 결과물
│
└─ README.md

🔍 주요 기능
1️⃣ 법령 기반 질의 검색 (RAG)

법령 문서를 조항 단위로 분리

SentenceTransformer 기반 임베딩

FAISS를 활용한 벡터 검색

2️⃣ 근거 중심 응답

단순 요약 ❌

관련 법 조항 + 원문 근거 제공 ⭕

3️⃣ 판단 Agent 확장 가능 구조

DISCLOSE / PARTIAL / NON / NEED_MORE_INFO

내부 규정·보안·법무 판단 Agent로 확장 가능

🧪 예시 질의
Q. 2023년 ○○과 직원 명단을 공개해 주세요.

→ PARTIAL DISCLOSE
근거: 정보공개법 제9조 제1항 제6호
사유: 개인정보(성명) 마스킹 필요

🛠️ 사용 기술

Python 3.11

sentence-transformers (KR-SBERT)

FAISS

pdfplumber

JSON 기반 메타데이터 관리

🚀 실행 방법 (PoC 기준)
# 1. PDF → 텍스트
python ingest_pdf.py

# 2. 조항 단위 분리
python chunk_articles.py

# 3. 벡터 인덱스 생성
python build_vector.py

# 4. 질의 테스트
python search.py

🔐 Git 관리 정책

실행 결과물(venv, 벡터 DB 등)은 .gitignore로 제외

재현 가능한 소스 코드 중심 커밋

📌 확장 아이디어

공공기관 민원 자동 분류/판단

대기업 내부 규정 QA Agent

보안·법무·개인정보 판단 Agent

전자결재/업무 시스템 연계

🧾 참고

본 프로젝트는 실제 행정 판단을 대체하지 않으며,
업무 보조 및 PoC 검증을 목적으로 합니다.

✨ 한 줄 요약 (면접용)

“법령 문서를 벡터화하여
근거 기반 판단이 가능한 정보공개청구 AI Agent PoC를 구현했습니다.”
