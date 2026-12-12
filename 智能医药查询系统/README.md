# medical-query-agent

智能医药查询系统：用 LangGraph 编排多步检索与核对，用 FastAPI 对外提供查询服务。

## 技术栈

- **编排**：LangGraph（Plan → Retrieve → Verify → Answer）
- **服务**：FastAPI + Pydantic
- **检索**：RAG + Milvus（药品说明书 / 指南向量化）
- **持久化**：MySQL（药品元数据、 query 审计）
- **缓存**：Redis（热点药品与相互作用结果）

## 典型查询

1. 药品适应症、用法用量、禁忌与不良反应
2. 药物相互作用与配伍禁忌核对
3. 疾病 → 推荐用药 → 证据来源引用

## 状态

项目中，目录内文档先行；代码与数据导入脚本后续补充。

> 医疗数据仅用于技术演示，不构成诊疗建议。
