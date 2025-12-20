from typing import TypedDict, List, Dict, Any
from langgraph.graph import StateGraph

from search import LawSearcher


class AgentState(TypedDict):
    query: str
    search_results: List[dict]
    decision: Dict[str, Any]


def search_node(state: AgentState):
    """법령 벡터 DB에서 관련 조항 검색"""
    searcher = LawSearcher()
    results = searcher.search(state["query"], top_k=5)
    return {"search_results": results}


def decision_node(state: AgentState):
    """
    PoC용 '판단' 노드 (LLM 없이 규칙 기반으로 최소 판단)
    - 실제 서비스에서는 여기서 LLM을 붙여 근거/요약을 더 정교하게 만들면 됨
    """
    query = state["query"]
    docs = state.get("search_results", []) or []

    # 기본값
    verdict = "NEED_MORE_INFO"
    reason = "관련 조항 검색 결과가 부족합니다. 질의를 더 구체화해 주세요."
    basis = []

    if docs:
        # 직원/성명/명단/개인정보 키워드가 있으면 개인정보 이슈로 부분공개 쪽으로 유도
        privacy_keywords = ["직원", "성명", "명단", "연락처", "주민", "개인정보", "휴대폰", "주소", "인사"]
        if any(k in query for k in privacy_keywords):
            verdict = "PARTIAL_DISCLOSE"
            reason = "성명/연락처 등 개인정보가 포함될 수 있어 마스킹 후 부분공개 검토가 필요합니다."
        else:
            verdict = "DISCLOSE"
            reason = "개인정보/수사/감사 등 비공개 사유에 해당하지 않는 범위라면 공개 검토가 가능합니다."

        # 근거는 검색 상위 3개만 추림
        for d in docs[:3]:
            basis.append({
                "article": d.get("article"),
                "source": d.get("source"),
                "distance": d.get("distance"),
            })

    return {
        "decision": {
            "verdict": verdict,          # DISCLOSE / PARTIAL_DISCLOSE / NON_DISCLOSE / NEED_MORE_INFO
            "reason": reason,            # 한 줄 설명
            "basis": basis,              # 근거 조항(검색 결과 기반)
            "top_matches": docs[:5],     # 필요하면 UI에서 원문도 보여줄 수 있게
        }
    }


# === LangGraph 구성 ===
graph = StateGraph(AgentState)

graph.add_node("search", search_node)
graph.add_node("decide", decision_node)

graph.set_entry_point("search")
graph.add_edge("search", "decide")

agent = graph.compile()


if __name__ == "__main__":
    result = agent.invoke({"query": "2023년 직원 명단을 공개해 주세요"})
    print(result["decision"])
