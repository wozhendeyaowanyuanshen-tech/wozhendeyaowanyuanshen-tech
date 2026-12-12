"""FastAPI 服务入口。"""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

from app.graph import run_query

STATIC = Path(__file__).resolve().parent.parent / "static"


class QueryRequest(BaseModel):
    question: str = Field(min_length=1, max_length=500)


app = FastAPI(title="智能医药查询系统", version="0.1.0")


@app.get("/health")
async def health() -> dict:
    return {"status": "ok", "service": "medical-query-agent"}


@app.post("/api/query")
async def query(payload: QueryRequest) -> dict:
    return run_query(payload.question)


@app.get("/", response_class=HTMLResponse)
async def index() -> HTMLResponse:
    html = (STATIC / "index.html").read_text(encoding="utf-8")
    return HTMLResponse(content=html)
