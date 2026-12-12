# agent-service-template

通用 Agent 服务模板：LangGraph 状态机 + FastAPI 异步接口，开箱即用的 Agent 工程骨架。

## 核心功能

- **状态机编排**：LangGraph 四节点流程，覆盖规划、执行、自检与输出
- **服务化接口**：FastAPI 暴露健康检查与 Agent 调用接口，可直接对接前端
- **工具与观测**：预留 MCP 工具封装、Function Calling 与轨迹/成本埋点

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
