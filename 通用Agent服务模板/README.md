# agent-service-template

通用 Agent 服务模板：LangGraph 状态机 + FastAPI 异步接口，开箱即用的 Agent 工程骨架。

## 技术栈

- **编排**：LangGraph（Plan → Act → Reflect → Respond 四节点，带条件边循环）
- **服务**：FastAPI + Pydantic，暴露 `/health` 与 `/v1/agents/run`
- **工具层**：MCP 工具封装、Function Calling 接口
- **观测**：LangSmith / Langfuse 接入点（轨迹与 Token 成本）
- **部署**：Docker + Linux

## 与 agent-forge 的关系

`agent-forge/` 是第一个脚手架版本；本模板在其基础上强化工具协议与观测接入，作为后续项目的起点。

## 状态

模板设计中，目录内文档先行；代码骨架后续补充。
