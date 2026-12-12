# agent-forge

一个面向 Agent 开发的最小可用脚手架：**LangGraph 负责图编排与反射循环，FastAPI 负责服务化暴露**。

本项目参考并重构了以下两个 MIT 许可的开源项目，保留原作者署名与许可证：

- [langchain-ai/new-langgraph-project](https://github.com/langchain-ai/new-langgraph-project) — 提供 `StateGraph` 单节点模板与工程结构（MIT, Copyright 2024 LangChain）。
- [rafsaf/minimal-fastapi-postgres-template](https://github.com/rafsaf/minimal-fastapi-postgres-template) — 提供 FastAPI 入口、lifespan、CORS / TrustedHost 中间件的组织方式（MIT, Copyright 2021 rafsaf）。

重构重点：去掉数据库与认证样板，把“单节点图”改成 **Plan → Act → Reflect → Respond** 四节点带条件边循环，并补上可直接测试的 HTTP 接口。

## 核心功能

- **四节点 Agent 流程**：Plan 拆解任务、Act 调用工具、Reflect 自检、Respond 输出结构化结果
- **有界反射循环**：用 `max_iterations` 限制修订次数，避免无限循环
- **服务化接口**：FastAPI 暴露 `/v1/agents/run` 与 `/health`，附带可运行的最小测试

## 架构

```
POST /v1/agents/run
        │
        ▼
   Plan（拆任务） ──► Act（生成草案） ──► Reflect（自检）
                            ▲                  │
                            └── need_revision ─┘
                                               │ pass
                                               ▼
                                          Respond ──► JSON
```

状态显式定义在 `app/agent/state.py`；循环上限由 `max_iterations` 控制，避免无限反射。

## 快速开始

```bash
uv venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
uv pip install -e ".[dev]"
uvicorn app.main:app --reload
```

打开 `http://127.0.0.1:8000/` 查看 OpenAPI 文档，然后：

```bash
curl -X POST http://127.0.0.1:8000/v1/agents/run \
  -H 'Content-Type: application/json' \
  -d '{"task":"设计一个带记忆的客服 Agent","max_iterations":2}'
```

测试：

```bash
pytest -q
```

## 目录

```
app/
  main.py            # FastAPI 应用入口（源自 FastAPI 模板）
  config.py          # 环境变量配置
  schemas.py         # 请求/响应模型
  agent/
    state.py         # LangGraph 状态定义
    graph.py         # 四节点图 + 条件边（源自 LangGraph 模板）
  api/
    routes.py        # /health 与 /v1/agents/run
tests/test_graph.py  # 图的最小测试
```

## 如何替换成真实 Agent

1. 在 `reflect_node` 中把确定性判断替换为模型打分或规则评测。
2. 在 `act_node` 中接入真实工具：用 LangChain retriever + 向量库做 RAG 检索，或接代码执行、MCP client。
3. 用 `MemorySaver` 或外部 checkpointer 替换内存状态，实现多轮会话恢复。
4. 在 FastAPI 层加鉴权与速率限制，再上生产。

## License

MIT。详见 [LICENSE](LICENSE)。
