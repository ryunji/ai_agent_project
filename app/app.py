import streamlit as st
from agent_graph import agent

st.title("Information Disclosure AI Agent (PoC)")

query = st.text_area(
    "정보공개청구 내용을 입력하세요",
    placeholder="예: 2023년 ○○과 소속 공무원의 성명과 담당업무 목록을 공개해 주세요."
)

if "loading" not in st.session_state:
    st.session_state.loading = False

clicked = st.button("판단 요청", disabled=st.session_state.loading)

if clicked:
    if not query.strip():
        st.warning("질문을 입력하세요.")
    else:
        st.session_state.loading = True
        with st.spinner("🔎 관련 법령을 검색하고 판단 중입니다..."):
            result = agent.invoke({"query": query})
        st.session_state.loading = False

        st.subheader("📌 판단 결과")

        # ✅ KeyError 방어
        if "decision" in result:
            st.json(result["decision"])
        else:
            st.error("❌ decision 결과가 없습니다. agent_graph.py에서 decision 노드가 동작하는지 확인하세요.")
            st.json(result)
