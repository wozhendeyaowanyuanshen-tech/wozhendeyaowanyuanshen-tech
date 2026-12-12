"""内置药品知识库（演示数据）。

无需外部 API Key 或网络请求；数据仅用于技术演示，不构成诊疗建议。
真实项目中应替换为 Milvus 向量库 + MySQL 元数据 + Redis 缓存。
"""

from __future__ import annotations

DRUGS: dict[str, dict] = {
    "阿莫西林": {
        "name": "阿莫西林 (Amoxicillin)",
        "category": "青霉素类抗生素",
        "indications": ["上呼吸道感染", "中耳炎", "尿路感染", "肺炎链球菌感染"],
        "dosage": "成人常规 500mg，每 8 小时一次；具体遵医嘱",
        "contraindications": ["青霉素过敏者禁用", "传染性单核细胞增多症患者慎用"],
        "side_effects": ["皮疹", "恶心", "腹泻", "过敏反应"],
        "source": "演示知识库 · 药品说明书摘要",
    },
    "布洛芬": {
        "name": "布洛芬 (Ibuprofen)",
        "category": "非甾体抗炎药 (NSAID)",
        "indications": ["发热", "轻中度疼痛", "关节痛", "痛经"],
        "dosage": "成人 200-400mg，每 4-6 小时一次，24 小时不超过 1200mg",
        "contraindications": ["活动性消化道溃疡", "严重肝肾功能不全", "妊娠晚期"],
        "side_effects": ["胃部不适", "恶心", "头晕", "胃肠道出血风险"],
        "source": "演示知识库 · 药品说明书摘要",
    },
    "二甲双胍": {
        "name": "二甲双胍 (Metformin)",
        "category": "双胍类降糖药",
        "indications": ["2 型糖尿病", "胰岛素抵抗"],
        "dosage": "起始 500mg 每日一次，随餐服用，逐步加量至每日 2000mg",
        "contraindications": ["严重肾功能不全", "酮症酸中毒", "严重感染"],
        "side_effects": ["胃肠道不适", "腹泻", "金属味", "维生素 B12 缺乏"],
        "source": "演示知识库 · 药品说明书摘要",
    },
    "奥美拉唑": {
        "name": "奥美拉唑 (Omeprazole)",
        "category": "质子泵抑制剂 (PPI)",
        "indications": ["胃食管反流病", "消化性溃疡", "幽门螺杆菌根除辅助"],
        "dosage": "成人 20mg，每日一次，早餐前服用",
        "contraindications": ["对奥美拉唑过敏", "与某些抗逆转录病毒药联用"],
        "side_effects": ["头痛", "腹痛", "恶心", "长期用可致营养吸收下降"],
        "source": "演示知识库 · 药品说明书摘要",
    },
    "阿托伐他汀": {
        "name": "阿托伐他汀 (Atorvastatin)",
        "category": "他汀类降脂药",
        "indications": ["高胆固醇血症", "动脉粥样硬化性心血管病预防"],
        "dosage": "起始 10-20mg，每日一次，睡前服用",
        "contraindications": ["活动性肝病", "妊娠期", "与强效 CYP3A4 抑制剂联用"],
        "side_effects": ["肌痛", "肝酶升高", "头痛", "横纹肌溶解（罕见）"],
        "source": "演示知识库 · 药品说明书摘要",
    },
    "阿司匹林": {
        "name": "阿司匹林 (Aspirin)",
        "category": "非甾体抗炎药 (NSAID) / 抗血小板药",
        "indications": ["解热镇痛", "心脑血管疾病二级预防", "抗血小板聚集"],
        "dosage": "解热镇痛 300-600mg 单次；抗血小板 75-100mg 每日一次（遵医嘱）",
        "contraindications": ["活动性消化道溃疡", "出血倾向", "哮喘患者慎用", "儿童病毒感染期禁用"],
        "side_effects": ["胃肠道不适", "出血风险增加", "过敏反应"],
        "source": "演示知识库 · 药品说明书摘要",
    },
    "克拉霉素": {
        "name": "克拉霉素 (Clarithromycin)",
        "category": "大环内酯类抗生素",
        "indications": ["呼吸道感染", "皮肤软组织感染", "幽门螺杆菌根除方案"],
        "dosage": "成人 250-500mg，每 12 小时一次",
        "contraindications": ["大环内酯类过敏", "严重肝功能不全", "与某些他汀类联用"],
        "side_effects": ["胃肠道不适", "口苦", "QT 间期延长", "肝酶升高"],
        "source": "演示知识库 · 药品说明书摘要",
    },
}

INTERACTIONS: dict[tuple[str, str], dict] = {
    ("布洛芬", "阿司匹林"): {
        "level": "高风险",
        "desc": "两者同为 NSAID，联用显著增加胃肠道出血与肾损伤风险。",
        "advice": "避免自行联用，如需镇痛请咨询医生选择替代方案。",
    },
    ("布洛芬", "奥美拉唑"): {
        "level": "中风险",
        "desc": "奥美拉唑可降低胃黏膜损伤风险，但布洛芬仍可能影响肾功能。",
        "advice": "联用需监测肾功能，短期使用并遵医嘱。",
    },
    ("二甲双胍", "酒精"): {
        "level": "高风险",
        "desc": "酒精与二甲双胍联用增加乳酸酸中毒风险。",
        "advice": "用药期间应避免饮酒。",
    },
    ("阿托伐他汀", "克拉霉素"): {
        "level": "高风险",
        "desc": "克拉霉素抑制 CYP3A4，可显著升高他汀血药浓度，增加肌病风险。",
        "advice": "避免联用，必要时暂停他汀并咨询医生。",
    },
}


def find_drug(text: str) -> str | None:
    """从文本中识别药品名（最长匹配优先）。"""
    for name in sorted(DRUGS, key=len, reverse=True):
        if name in text:
            return name
    return None


def find_interaction(drugs: list[str]) -> dict | None:
    """检查所给药品两两之间是否存在已知相互作用。"""
    for i, a in enumerate(drugs):
        for b in drugs[i + 1 :]:
            entry = INTERACTIONS.get((a, b)) or INTERACTIONS.get((b, a))
            if entry:
                return {"a": a, "b": b, **entry}
    return None
