# 朱生豪译文风格包 1.0.0-rc1

- pack_key: `zhu_shenghao_translation`
- 状态: `frozen_tested_candidate`
- 流程: `two_stage_available`
- 训练任务: `train_9e35940c99254d62b6a9161e67a1e844`
- 权重微调: 未执行；本包是语料证据、规则、样例索引和提示词的可移植集合。
- API Key: 不包含；导入后需使用自己的模型配置。

## 目录
- `manifest.json`: 版本、语料版本、模型角色、数据划分与组件哈希
- `corpus-report.*`: 清洗、排除、作品清单、隔离与泄漏检查
- `style-profile.*`: 可复跑统计与子风格
- `transformation-playbook.*`: 已验证/候选/案例/假设规则
- `exemplars.jsonl`, `retrieval-index.json`: 仅训练集样例与本地索引
- `anti-patterns.*`: 反面约束
- `prompts/`: 两阶段与训练提示词模板
- `evaluation/`: 验证、最终测试与失败案例
- `lineage.json`: 任务、模型用途、步骤和来源血缘

导入其他琴南翻译器实例后，需检查 manifest 并配置模型。
