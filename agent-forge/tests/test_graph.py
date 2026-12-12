"""Minimal checks for the graph loop."""

from __future__ import annotations

import asyncio

from app.agent.graph import run_agent


def test_two_iterations_then_respond():
    """With max_iterations=2 the graph reflects twice before responding."""
    result = asyncio.run(run_agent("设计一个带记忆的客服 Agent", max_iterations=2))

    assert len(result["plan"]) == 3
    assert result["iterations"] == 2
    assert result["need_revision"] is False
    assert "结论" in result["answer"]


def test_single_iteration_short_circuits():
    """With max_iterations=1 the graph responds after the first reflection."""
    result = asyncio.run(run_agent("生成一个最小工作流", max_iterations=1))

    assert result["iterations"] == 1
    assert "草案 v1" in result["draft"]
