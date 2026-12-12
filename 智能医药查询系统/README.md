# medical-query-agent

智能医药查询系统：用 LangGraph 编排多步检索与核对，用 FastAPI 对外提供查询服务。

## 技术栈

- **编排**：LangGraph（Plan → Retrieve → Verify → Answer）
- **服务**：FastAPI + Pydantic
- **检索**：RAG + Milvus（药品说明书 / 指南向量化）
- **持久化**：MySQL（药品元数据、 query 审计）
- **缓存**：Redis（热点药品与相互作用结果）

## 核心功能

1. **药品信息查询**：适应症、用法用量、禁忌与不良反应一站式检索
2. **相互作用核对**：多药联用的配伍禁忌与相互作用风险校验
3. **循证用药推荐**：从疾病到候选用药，逐条附带证据来源引用

## 本地运行

```bash
pip install -r requirements.txt
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

浏览器打开 `http://127.0.0.1:8000` 即可使用中文查询界面；`POST /api/query` 提供 JSON 接口。

无需外部 API Key：内置演示知识库存放于 `app/knowledge.py`，覆盖 7 种药品与 4 组相互作用。

## 代码结构

```
app/
  knowledge.py   # 内置药品与相互作用数据（对应 Milvus/MySQL 位置）
  graph.py       # LangGraph 四步查询图：Plan→Retrieve→Verify→Answer
  main.py        # FastAPI 服务与页面入口
static/index.html # 中文查询界面
```

> 医疗数据仅用于技术演示，不构成诊疗建议。
