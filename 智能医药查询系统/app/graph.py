"""LangGraph 查询图：Plan → Retrieve → Verify → Answer。"""

from __future__ import annotations

from typing import TypedDict

from langgraph.graph import END, START, StateGraph

from app.knowledge import DRUGS, find_drug, find_interaction


class QueryState(TypedDict):
    question: str
    intent: str          # info | interaction | unknown
    drugs: list[str]
    facts: dict
    interaction: dict | None
    answer: str
    sources: list[str]


def plan_node(state: QueryState) -> dict:
    """识别查询意图与涉及的药品。"""
    q = state["question"]
    drugs: list[str] = []
    # 收集文本中出现的所有药品
    for name in sorted(DRUGS, key=len, reverse=True):
        if name in q and name not in drugs:
            drugs.append(name)

    if len(drugs) >= 2 or "相互作用" in q or "联用" in q or "一起吃" in q:
        intent = "interaction"
    elif drugs:
        intent = "info"
    else:
        intent = "unknown"
    return {"intent": intent, "drugs": drugs}


def retrieve_node(state: QueryState) -> dict:
    """检索药品信息（对应 RAG + Milvus 的位置）。"""
    facts = {name: DRUGS[name] for name in state["drugs"] if name in DRUGS}
    sources = [d["source"] for d in facts.values()]
    return {"facts": facts, "sources": sources}


def verify_node(state: QueryState) -> dict:
    """核对相互作用与禁忌（Verify 步骤）。"""
    interaction = None
    if state["intent"] == "interaction" and len(state["drugs"]) >= 2:
        interaction = find_interaction(state["drugs"])
    elif state["intent"] == "info" and state["drugs"]:
        # 单药也检查与提示词中提到但非药品词（如酒精）的风险
        if "酒精" in state["question"] or "喝酒" in state["question"]:
            interaction = find_interaction([state["drugs"][0], "酒精"])
    return {"interaction": interaction}


def _format_info(fact: dict) -> str:
    lines = [
        f"### {fact['name']}",
        f"- **分类**：{fact['category']}",
        f"- **适应症**：{'、'.join(fact['indications'])}",
        f"- **用法用量**：{fact['dosage']}",
        f"- **禁忌**：{'；'.join(fact['contraindications'])}",
        f"- **不良反应**：{'、'.join(fact['side_effects'])}",
    ]
    return "\n".join(lines)


def answer_node(state: QueryState) -> dict:
    """生成结构化答案。"""
    if state["intent"] == "unknown" or not state["facts"]:
        answer = (
            "未在内置知识库中识别到药品。当前演示库包含："
            + "、".join(DRUGS)
            + "。请尝试询问其中一种药品，或询问两种药品的相互作用。"
        )
    elif state["intent"] == "interaction":
        parts = []
        if state["interaction"]:
            it = state["interaction"]
            parts.append(
                f"### ⚠️ {it['a']} + {it['b']}：{it['level']}\n"
                f"- **风险说明**：{it['desc']}\n"
                f"- **建议**：{it['advice']}"
            )
        else:
            parts.append(
                "### ✅ 未发现已知相互作用\n"
                "内置演示库未收录这两种药品的相互作用记录，"
                "这不代表绝对安全，实际用药请咨询医生或药师。"
            )
        for name, fact in state["facts"].items():
            parts.append(_format_info(fact))
        answer = "\n\n".join(parts)
    else:
        answer = "\n\n".join(_format_info(f) for f in state["facts"].values())
        if state["interaction"]:
            it = state["interaction"]
            answer += (
                f"\n\n### ⚠️ 额外风险提示：{it['a']} + {it['b']}（{it['level']}）\n"
                f"{it['desc']}\n建议：{it['advice']}"
            )

    answer += "\n\n> ⚕️ 本结果基于演示知识库，仅供技术演示，不构成诊疗建议。"
    return {"answer": answer}


def build_graph():
    """编译查询图。"""
    return (
        StateGraph(QueryState)
        .add_node("plan", plan_node)
        .add_node("retrieve", retrieve_node)
        .add_node("verify", verify_node)
        .add_node("answer", answer_node)
        .add_edge(START, "plan")
        .add_edge("plan", "retrieve")
        .add_edge("retrieve", "verify")
        .add_edge("verify", "answer")
        .add_edge("answer", END)
        .compile(name="medical-query-agent")
    )


graph = build_graph()


def run_query(question: str) -> dict:
    """执行一次查询，返回结果字典。"""
    initial: QueryState = {
        "question": question,
        "intent": "",
        "drugs": [],
        "facts": {},
        "interaction": None,
        "answer": "",
        "sources": [],
    }
    result = graph.invoke(initial)
    return {
        "question": question,
        "intent": result["intent"],
        "drugs": result["drugs"],
        "answer": result["answer"],
        "sources": sorted(set(result["sources"])),
    }
