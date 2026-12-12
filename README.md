<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=24&duration=3200&pause=900&color=7C3AED&center=true&vCenter=true&width=760&lines=Agent+Developer;LangGraph+%2B+FastAPI;Building+resilient+agents;Tools%2C+Memory%2C+Loops" alt="typing header" />

<p>
  <img src="https://img.shields.io/badge/Goal-Agent%20Development-7C3AED?style=for-the-badge" alt="goal" />
  <img src="https://img.shields.io/badge/LangGraph-graph%20orchestration-111827?style=for-the-badge" alt="langgraph" />
  <img src="https://img.shields.io/badge/FastAPI-service%20layer-009485?style=for-the-badge" alt="fastapi" />
</p>

</div>

<br />

## 👋 关于我

- 🎯 **方向**：Agent 开发——把大模型变成可编排、可观测、可部署的服务。
- 🧩 **当前重点**：LangGraph 状态机、FastAPI 服务化、Milvus 向量检索、MySQL 持久化、MCP 工具接入、Prompt 工程与模型评测。
- 🛠️ **工作方式**：先画状态图，再写节点，最后补评测；拒绝“只有 prompt 没有架构”的 demo。
- 🧰 **技能**：Python、Java、LangChain、LangGraph、FastAPI、RAG、Milvus、MySQL、Redis、Docker、Linux、Git、MCP、Prompt 工程 —— 从检索与持久化，到图编排、服务化与容器部署。
- 📦 **在造**：[agent-forge/](./agent-forge) —— 基于两个 MIT 开源项目二次构建的 Agent 工程脚手架，位于本仓库子目录。

<br />

## 🧠 Agent 技术栈

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Java-007396?style=for-the-badge&logo=openjdk&logoColor=white" alt="Java" />
  <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge" alt="LangChain" />
  <img src="https://img.shields.io/badge/LangGraph-111827?style=for-the-badge" alt="LangGraph" />
  <img src="https://img.shields.io/badge/RAG-retrieval%20%2B%20grounding-4B5563?style=for-the-badge" alt="RAG" />
  <img src="https://img.shields.io/badge/Milvus-01A2E8?style=for-the-badge" alt="Milvus" />
  <img src="https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white" alt="MySQL" />
  <img src="https://img.shields.io/badge/Redis-DC382D?style=for-the-badge&logo=redis&logoColor=white" alt="Redis" />
  <img src="https://img.shields.io/badge/MCP-tool%20protocol-7C3AED?style=for-the-badge" alt="MCP" />
  <img src="https://img.shields.io/badge/FastAPI-009485?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI" />
  <img src="https://img.shields.io/badge/Pydantic-E92063?style=for-the-badge&logo=pydantic&logoColor=white" alt="Pydantic" />
  <img src="https://img.shields.io/badge/uv-DE5FE9?style=for-the-badge" alt="uv" />
  <img src="https://img.shields.io/badge/Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white" alt="Pytest" />
  <img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white" alt="Docker" />
  <img src="https://img.shields.io/badge/Linux-FCC624?style=for-the-badge&logo=linux&logoColor=black" alt="Linux" />
  <img src="https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white" alt="Git" />
</p>

<br />

## 🏗️ 我的 Agent 构建流水线

```mermaid
flowchart LR
    A[任务输入] --> B[Plan 节点<br/>拆解步骤]
    B --> C[Act 节点<br/>RAG 检索 / 工具调用]
    C --> D[Reflect 节点<br/>自检与打分]
    D -- 需要修订 --> C
    D -- 通过 --> E[Respond 节点<br/>结构化输出]
    E --> F[FastAPI /v1/agents/run]
```

> 核心原则：**状态显式、边可控、循环有上限**。这三点决定一个 Agent 是玩具还是服务。

<br />

## 🧭 当前关注

- 🧪 **评测与可观测**：LangSmith / Langfuse、轨迹追踪、Token 成本与准确率分析
- 🧩 **工具协议**：MCP 工具封装、Skill 复用、Function Calling 稳定性
- 🗄️ **检索与持久化**：Milvus 混合检索 + MySQL 元数据 + Redis 缓存
- ☕ **工程化**：Docker 容器化、Linux / CI、Python 主栈 + Java 服务集成

<br />

## 📦 精选项目

| 项目 | 说明 |
| --- | --- |
| [agent-forge/](./agent-forge) | LangGraph 图编排 + FastAPI 服务层，带反射循环与最小可跑测试 |
| [medical-query-agent/](./medical-query-agent) | 智能医药查询系统：LangGraph 多步检索核对 + FastAPI，覆盖药品、相互作用与循证引用 |
| [agent-service-template/](./agent-service-template) | 通用 Agent 服务模板：LangGraph 状态机 + FastAPI 异步接口，预留 MCP 与观测接入 |

<a href="./agent-forge">
  <img src="https://img.shields.io/badge/agent--forge-view%20source-7C3AED?style=for-the-badge" alt="agent-forge" />
</a>

<br />

## 📊 GitHub 数据

| <img src="https://github-readme-stats.vercel.app/api?username=wozhendeyaowanyuanshen-tech&show_icons=true&include_all_commits=true&theme=tokyonight&hide_border=true" alt="stats" /> | <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=wozhendeyaowanyuanshen-tech&layout=compact&theme=tokyonight&hide_border=true" alt="top langs" /> |
| --- | --- |

<img src="https://streak-stats.demolab.com/?user=wozhendeyaowanyuanshen-tech&theme=tokyonight&hide_border=true" alt="streak" />

<br />

## 📫 联系

- GitHub Issues：欢迎直接在本仓库开 issue 讨论 Agent 架构问题。
- 协作方向：Agent 可观测性、工具调用安全边界、长任务状态恢复。

---

<sub>本页使用动态 SVG 服务（github-readme-stats / readme-typing-svg / streak-stats）；若某张卡片不显示，通常是上游服务临时不可用，刷新即可。</sub>
