"""Explicit state schema for the agent graph.

Derived from langchain-ai/new-langgraph-project (MIT), where state was a single
``changeme`` field. Here every field has a purpose in the loop.
"""

from __future__ import annotations

from typing import Annotated

from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages
from typing_extensions import TypedDict


class AgentState(TypedDict):
    """State passed between plan / act / reflect / respond nodes."""

    messages: Annotated[list[BaseMessage], add_messages]
    task: str
    plan: list[str]
    draft: str
    critique: str
    answer: str
    iterations: int
    need_revision: bool
    max_iterations: int
