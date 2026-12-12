"""Four-node agent graph with a bounded reflection loop.

Original single-node template: langchain-ai/new-langgraph-project (MIT).
Modified by wozhendeyaowanyuanshen-tech: multi-node state machine, conditional
edge, deterministic teaching stub, async runner.
"""

from __future__ import annotations

from langchain_core.messages import AIMessage, HumanMessage
from langgraph.graph import END, START, StateGraph

from app.agent.state import AgentState


def plan_node(state: AgentState) -> dict:
    """Break the incoming task into a short, explicit plan."""
    task = state["task"]
    plan = [
        f"澄清目标：{task}",
        "列出约束与验收标准",
        "产出草案并进入自检",
    ]
    return {"plan": plan, "messages": [AIMessage(content="计划已生成")]}


def act_node(state: AgentState) -> dict:
    """Produce a draft. Replace this stub with a model or tool call."""
    iteration = state.get("iterations", 0)
    task = state["task"]
    steps = "；".join(state.get("plan", []))
    draft = f"步骤：{steps}。草案 v{iteration + 1}：围绕「{task}」给出可执行方案与验收清单。"
    return {"draft": draft, "messages": [AIMessage(content=draft)]}


def reflect_node(state: AgentState) -> dict:
    """Score the draft. Deterministic on purpose, so tests are stable."""
    iterations = state.get("iterations", 0) + 1
    need_revision = iterations < state.get("max_iterations", 2)
    critique = "需要二次修订：补充验收标准" if need_revision else "自检通过"
    return {
        "iterations": iterations,
        "need_revision": need_revision,
        "critique": critique,
        "messages": [AIMessage(content=critique)],
    }


def respond_node(state: AgentState) -> dict:
    """Return a structured final answer."""
    answer = f"## 结论\n{state.get('draft', '')}\n\n## 自检\n{state.get('critique', '')}"
    return {"answer": answer, "messages": [AIMessage(content=answer)]}


def route_after_reflect(state: AgentState) -> str:
    """Route back to act while revisions remain, otherwise respond."""
    return "act" if state.get("need_revision") else "respond"


def build_graph():
    """Compile the agent graph."""
    return (
        StateGraph(AgentState)
        .add_node("plan", plan_node)
        .add_node("act", act_node)
        .add_node("reflect", reflect_node)
        .add_node("respond", respond_node)
        .add_edge(START, "plan")
        .add_edge("plan", "act")
        .add_edge("act", "reflect")
        .add_conditional_edges(
            "reflect",
            route_after_reflect,
            {"act": "act", "respond": "respond"},
        )
        .add_edge("respond", END)
        .compile(name="agent-forge")
    )


graph = build_graph()


async def run_agent(task: str, max_iterations: int = 2) -> dict:
    """Run the graph for one task and return the final state."""
    initial_state: AgentState = {
        "messages": [HumanMessage(content=task)],
        "task": task,
        "plan": [],
        "draft": "",
        "critique": "",
        "answer": "",
        "iterations": 0,
        "need_revision": False,
        "max_iterations": max_iterations,
    }
    return await graph.ainvoke(initial_state, config={"recursion_limit": 20})
