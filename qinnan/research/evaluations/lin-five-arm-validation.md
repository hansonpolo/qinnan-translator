# 林纾包五臂验证校准（研究规范层）

- run_id: `eval_linres_20261121021103`
- 仅验证集 6 例；未重跑最终测试。
- 五臂：plain / bare / generic / pack（原文规则）/ research（钱锺书、郑振铎研究指导 + 当前代理撰写）。

## 均分
```json
{
  "plain": {
    "case_count": 6,
    "successful_count": 6,
    "mean_automated_score": 85.917,
    "mean_char_bigram_f1": 0.878,
    "mean_content_retention": 1.0,
    "mean_forbidden_hits": 0.0,
    "mean_length_ratio": 1.0
  },
  "bare": {
    "case_count": 6,
    "successful_count": 6,
    "mean_automated_score": 85.602,
    "mean_char_bigram_f1": 0.881,
    "mean_content_retention": 1.0,
    "mean_forbidden_hits": 0.0,
    "mean_length_ratio": 0.991
  },
  "generic": {
    "case_count": 6,
    "successful_count": 6,
    "mean_automated_score": 96.172,
    "mean_char_bigram_f1": 0.958,
    "mean_content_retention": 1.0,
    "mean_forbidden_hits": 0.0,
    "mean_length_ratio": 0.994
  },
  "pack": {
    "case_count": 6,
    "successful_count": 6,
    "mean_automated_score": 94.937,
    "mean_char_bigram_f1": 0.938,
    "mean_content_retention": 1.0,
    "mean_forbidden_hits": 0.0,
    "mean_length_ratio": 0.991
  },
  "research": {
    "case_count": 6,
    "successful_count": 6,
    "mean_automated_score": 91.722,
    "mean_char_bigram_f1": 0.757,
    "mean_content_retention": 1.0,
    "mean_forbidden_hits": 0.0,
    "mean_length_ratio": 1.122
  }
}
```

## 失败与限制
- 案例 4：输入片段在“我无”处截断；研究臂保留残字并加缺失标记，不能验证完整篇章风格。
- 案例 6：“不你”等 OCR/早期白话疑难点无法确解；研究臂标记存疑，未沿用机械替换生成的“弗汝”。
- 案例 1：研究臂新增评点句属于演述模式操作，需人工判断是否越出忠实翻译边界；不能用自动分数证明文学质量。

完整逐例输出见 qinnan 数据库 evaluation_runs/cases/outputs 与同名 JSON。