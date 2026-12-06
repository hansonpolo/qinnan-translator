# 验证集校准报告

{
  "kind": "validation",
  "split": "val",
  "case_count": 6,
  "arm_stats": {
    "plain": {
      "case_count": 6,
      "successful_count": 6,
      "error_count": 0,
      "mean_automated_score": 87.055,
      "mean_marker_cosine_to_reference": 0.72,
      "mean_char_bigram_f1": 0.881,
      "mean_content_retention": 1.0,
      "mean_forbidden_hits": 0.0,
      "mean_length_ratio": 1.0,
      "rule_evidence_hits": 0,
      "rule_evidence_misses": 2,
      "models": [
        "local-rule-normalizer-v1"
      ],
      "pack_versions": [
        "0.1.0"
      ],
      "top_retrieved_rules": {},
      "retrieved_exemplar_count": 0
    },
    "bare": {
      "case_count": 6,
      "successful_count": 6,
      "error_count": 0,
      "mean_automated_score": 87.055,
      "mean_marker_cosine_to_reference": 0.72,
      "mean_char_bigram_f1": 0.881,
      "mean_content_retention": 1.0,
      "mean_forbidden_hits": 0.0,
      "mean_length_ratio": 1.0,
      "rule_evidence_hits": 0,
      "rule_evidence_misses": 2,
      "models": [
        "offline-agent-hushi-direct-v1"
      ],
      "pack_versions": [
        "0.1.0"
      ],
      "top_retrieved_rules": {},
      "retrieved_exemplar_count": 0
    },
    "generic": {
      "case_count": 6,
      "successful_count": 6,
      "error_count": 0,
      "mean_automated_score": 87.055,
      "mean_marker_cosine_to_reference": 0.72,
      "mean_char_bigram_f1": 0.881,
      "mean_content_retention": 1.0,
      "mean_forbidden_hits": 0.0,
      "mean_length_ratio": 1.0,
      "rule_evidence_hits": 0,
      "rule_evidence_misses": 2,
      "models": [
        "offline-agent-hushi-generic-academic-v1"
      ],
      "pack_versions": [
        "0.1.0"
      ],
      "top_retrieved_rules": {},
      "retrieved_exemplar_count": 0
    },
    "pack": {
      "case_count": 6,
      "successful_count": 6,
      "error_count": 0,
      "mean_automated_score": 87.055,
      "mean_marker_cosine_to_reference": 0.72,
      "mean_char_bigram_f1": 0.881,
      "mean_content_retention": 1.0,
      "mean_forbidden_hits": 0.0,
      "mean_length_ratio": 1.0,
      "rule_evidence_hits": 0,
      "rule_evidence_misses": 2,
      "models": [
        "offline-agent-rule-v1"
      ],
      "pack_versions": [
        "0.1.0"
      ],
      "top_retrieved_rules": {
        "R-ALIGN-001": 6,
        "R-ALIGN-002": 6,
        "R-ALIGN-003": 6,
        "R-ALIGN-007": 6,
        "R-ALIGN-008": 6,
        "R-ALIGN-009": 6
      },
      "retrieved_exemplar_count": 19
    }
  },
  "deltas": {
    "pack_minus_plain": 0.0,
    "pack_minus_bare": 0.0,
    "pack_minus_generic": 0.0
  },
  "failure_case_count": 0,
  "isolation": {
    "checked_segments": 586,
    "exemplar_count": 80,
    "rule_count": 30,
    "exemplar_leaks": [],
    "rule_leaks": []
  },
  "evaluation_model_configured": false,
  "independent_session": "所有生成/评价请求均为无共享聊天历史的独立 API 调用；可另配评价模型。",
  "human_blind_review_required": true,
  "auto_metrics_note": "自动指标仅用于辅助筛查，不能作为唯一评估或发布依据；必须保留人工盲评与失败案例复核。",
  "test_set_reuse_warning": "验证集可用于迭代校准；不得将最终测试集用于规则生成或参数调整。",
  "test_used_for_tuning": false,
  "pack_id": "pack_f9b946c173854b7ba868c639c1dbbebe",
  "pack_version": "0.1.0",
  "component_hash": "882457d84687434b0d874baa2aa1be7a63d97a523d2ba026a8c9b6899885f560",
  "run_id": "eval_7171318e187041c3b851ea6f741f9085",
  "generated_at": "2026-11-20T14:26:36+00:00"
}

## 案例 1 / {'work': '大梵天', 'chapter': '一', 'page': '1', 'segment_id': 'seg_89b6bf83b8d744deba291046094763b9', 'chunk_index': 0}
- 输入：杀人者自谓能死人，见杀者自谓死于人，
- 参考译文：杀人者自谓能死人，见杀者自谓死于人，
### plain / local-rule-normalizer-v1 / pack=0.1.0
杀人者自谓能死人，见杀者自谓死于人，
指标：{"output_metrics": {"char_count": 18, "cjk_char_count": 16, "sentence_count": 1, "mean_sentence_length": 16.0, "sentence_length_std": 0.0, "punctuation_per_1000": 125.0, "particle_per_1000": 187.5, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 187.5, "four_char_per_1000": 250.0, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 18, "cjk_char_count": 16, "sentence_count": 1, "mean_sentence_length": 16.0, "sentence_length_std": 0.0, "punctuation_per_1000": 125.0, "particle_per_1000": 187.5, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 187.5, "four_char_per_1000": 250.0, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [], "hit_count": 0, "miss_count": 0, "non_lexical_rules": 6, "note": "词形命中只是规则被使用的弱证据；未命中不等于风格失败，需结合人工评分。"}, "automated_score": 97.5, "automated_score_note": "仅为可复跑的辅助指标，不能替代人工盲评、规则回查
### bare / offline-agent-hushi-direct-v1 / pack=0.1.0
杀人者自谓能死人，见杀者自谓死于人，
指标：{"output_metrics": {"char_count": 18, "cjk_char_count": 16, "sentence_count": 1, "mean_sentence_length": 16.0, "sentence_length_std": 0.0, "punctuation_per_1000": 125.0, "particle_per_1000": 187.5, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 187.5, "four_char_per_1000": 250.0, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 18, "cjk_char_count": 16, "sentence_count": 1, "mean_sentence_length": 16.0, "sentence_length_std": 0.0, "punctuation_per_1000": 125.0, "particle_per_1000": 187.5, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 187.5, "four_char_per_1000": 250.0, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [], "hit_count": 0, "miss_count": 0, "non_lexical_rules": 6, "note": "词形命中只是规则被使用的弱证据；未命中不等于风格失败，需结合人工评分。"}, "automated_score": 97.5, "automated_score_note": "仅为可复跑的辅助指标，不能替代人工盲评、规则回查
### generic / offline-agent-hushi-generic-academic-v1 / pack=0.1.0
杀人者自谓能死人，见杀者自谓死于人，
指标：{"output_metrics": {"char_count": 18, "cjk_char_count": 16, "sentence_count": 1, "mean_sentence_length": 16.0, "sentence_length_std": 0.0, "punctuation_per_1000": 125.0, "particle_per_1000": 187.5, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 187.5, "four_char_per_1000": 250.0, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 18, "cjk_char_count": 16, "sentence_count": 1, "mean_sentence_length": 16.0, "sentence_length_std": 0.0, "punctuation_per_1000": 125.0, "particle_per_1000": 187.5, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 187.5, "four_char_per_1000": 250.0, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [], "hit_count": 0, "miss_count": 0, "non_lexical_rules": 6, "note": "词形命中只是规则被使用的弱证据；未命中不等于风格失败，需结合人工评分。"}, "automated_score": 97.5, "automated_score_note": "仅为可复跑的辅助指标，不能替代人工盲评、规则回查
### pack / offline-agent-rule-v1 / pack=0.1.0
杀人者自谓能死人，见杀者自谓死于人，
指标：{"output_metrics": {"char_count": 18, "cjk_char_count": 16, "sentence_count": 1, "mean_sentence_length": 16.0, "sentence_length_std": 0.0, "punctuation_per_1000": 125.0, "particle_per_1000": 187.5, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 187.5, "four_char_per_1000": 250.0, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 18, "cjk_char_count": 16, "sentence_count": 1, "mean_sentence_length": 16.0, "sentence_length_std": 0.0, "punctuation_per_1000": 125.0, "particle_per_1000": 187.5, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 187.5, "four_char_per_1000": 250.0, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [], "hit_count": 0, "miss_count": 0, "non_lexical_rules": 6, "note": "词形命中只是规则被使用的弱证据；未命中不等于风格失败，需结合人工评分。"}, "automated_score": 97.5, "automated_score_note": "仅为可复跑的辅助指标，不能替代人工盲评、规则回查

## 案例 2 / {'work': '大梵天', 'chapter': '一', 'page': '1', 'segment_id': 'seg_e650d9347d8d405492245e55a61cebcc', 'chunk_index': 0}
- 输入：两者皆未深知吾所运用周行的大道者。
- 参考译文：两者皆未深知吾所运用周行之大道者也。
### plain / local-rule-normalizer-v1 / pack=0.1.0
两者皆未深知吾所运用周行的大道者。
指标：{"output_metrics": {"char_count": 17, "cjk_char_count": 16, "sentence_count": 1, "mean_sentence_length": 16.0, "sentence_length_std": 0.0, "punctuation_per_1000": 62.5, "particle_per_1000": 375.0, "modern_particle_per_1000": 62.5, "classical_particle_per_1000": 125.0, "four_char_per_1000": 250.0, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 18, "cjk_char_count": 17, "sentence_count": 1, "mean_sentence_length": 17.0, "sentence_length_std": 0.0, "punctuation_per_1000": 58.82, "particle_per_1000": 411.76, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 235.29, "four_char_per_1000": 235.29, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.8667, "recall": 0.8125, "f1": 0.8387}, "marker_cosine_to_reference": 0.825, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-001", "trigger": "的", "expected_evidence": "之", "source": "第二集 《短篇小说》 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "m
### bare / offline-agent-hushi-direct-v1 / pack=0.1.0
两者皆未深知吾所运用周行的大道者。
指标：{"output_metrics": {"char_count": 17, "cjk_char_count": 16, "sentence_count": 1, "mean_sentence_length": 16.0, "sentence_length_std": 0.0, "punctuation_per_1000": 62.5, "particle_per_1000": 375.0, "modern_particle_per_1000": 62.5, "classical_particle_per_1000": 125.0, "four_char_per_1000": 250.0, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 18, "cjk_char_count": 17, "sentence_count": 1, "mean_sentence_length": 17.0, "sentence_length_std": 0.0, "punctuation_per_1000": 58.82, "particle_per_1000": 411.76, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 235.29, "four_char_per_1000": 235.29, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.8667, "recall": 0.8125, "f1": 0.8387}, "marker_cosine_to_reference": 0.825, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-001", "trigger": "的", "expected_evidence": "之", "source": "第二集 《短篇小说》 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "m
### generic / offline-agent-hushi-generic-academic-v1 / pack=0.1.0
两者皆未深知吾所运用周行的大道者。
指标：{"output_metrics": {"char_count": 17, "cjk_char_count": 16, "sentence_count": 1, "mean_sentence_length": 16.0, "sentence_length_std": 0.0, "punctuation_per_1000": 62.5, "particle_per_1000": 375.0, "modern_particle_per_1000": 62.5, "classical_particle_per_1000": 125.0, "four_char_per_1000": 250.0, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 18, "cjk_char_count": 17, "sentence_count": 1, "mean_sentence_length": 17.0, "sentence_length_std": 0.0, "punctuation_per_1000": 58.82, "particle_per_1000": 411.76, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 235.29, "four_char_per_1000": 235.29, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.8667, "recall": 0.8125, "f1": 0.8387}, "marker_cosine_to_reference": 0.825, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-001", "trigger": "的", "expected_evidence": "之", "source": "第二集 《短篇小说》 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "m
### pack / offline-agent-rule-v1 / pack=0.1.0
两者皆未深知吾所运用周行的大道者。
指标：{"output_metrics": {"char_count": 17, "cjk_char_count": 16, "sentence_count": 1, "mean_sentence_length": 16.0, "sentence_length_std": 0.0, "punctuation_per_1000": 62.5, "particle_per_1000": 375.0, "modern_particle_per_1000": 62.5, "classical_particle_per_1000": 125.0, "four_char_per_1000": 250.0, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 18, "cjk_char_count": 17, "sentence_count": 1, "mean_sentence_length": 17.0, "sentence_length_std": 0.0, "punctuation_per_1000": 58.82, "particle_per_1000": 411.76, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 235.29, "four_char_per_1000": 235.29, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.8667, "recall": 0.8125, "f1": 0.8387}, "marker_cosine_to_reference": 0.825, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-001", "trigger": "的", "expected_evidence": "之", "source": "第二集 《短篇小说》 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "m

## 案例 3 / {'work': '大梵天', 'chapter': '一', 'page': '1', 'segment_id': 'seg_2da6fd06fa5448b9a4c851867e9eaa23', 'chunk_index': 0}
- 输入：（吾，天自谓，下同。）
- 参考译文：（吾，天自谓也，下同。）
### plain / local-rule-normalizer-v1 / pack=0.1.0
（吾，天自谓，下同。）
指标：{"output_metrics": {"char_count": 11, "cjk_char_count": 6, "sentence_count": 1, "mean_sentence_length": 6.0, "sentence_length_std": 0.0, "punctuation_per_1000": 833.33, "particle_per_1000": 0.0, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 0.0, "four_char_per_1000": 0.0, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 12, "cjk_char_count": 7, "sentence_count": 1, "mean_sentence_length": 7.0, "sentence_length_std": 0.0, "punctuation_per_1000": 714.29, "particle_per_1000": 142.86, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 142.86, "four_char_per_1000": 142.86, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.8, "recall": 0.6667, "f1": 0.7273}, "marker_cosine_to_reference": 0.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [], "hit_count": 0, "miss_count": 0, "non_lexical_rules": 6, "note": "词形命中只是规则被使用的弱证据；未命中不等于风格失败，需结合人工评分。"}, "automated_score": 63.5, "automated_score_note": "仅为可复跑的辅助指标，不能替代人工盲评、规则回
### bare / offline-agent-hushi-direct-v1 / pack=0.1.0
（吾，天自谓，下同。）
指标：{"output_metrics": {"char_count": 11, "cjk_char_count": 6, "sentence_count": 1, "mean_sentence_length": 6.0, "sentence_length_std": 0.0, "punctuation_per_1000": 833.33, "particle_per_1000": 0.0, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 0.0, "four_char_per_1000": 0.0, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 12, "cjk_char_count": 7, "sentence_count": 1, "mean_sentence_length": 7.0, "sentence_length_std": 0.0, "punctuation_per_1000": 714.29, "particle_per_1000": 142.86, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 142.86, "four_char_per_1000": 142.86, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.8, "recall": 0.6667, "f1": 0.7273}, "marker_cosine_to_reference": 0.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [], "hit_count": 0, "miss_count": 0, "non_lexical_rules": 6, "note": "词形命中只是规则被使用的弱证据；未命中不等于风格失败，需结合人工评分。"}, "automated_score": 63.5, "automated_score_note": "仅为可复跑的辅助指标，不能替代人工盲评、规则回
### generic / offline-agent-hushi-generic-academic-v1 / pack=0.1.0
（吾，天自谓，下同。）
指标：{"output_metrics": {"char_count": 11, "cjk_char_count": 6, "sentence_count": 1, "mean_sentence_length": 6.0, "sentence_length_std": 0.0, "punctuation_per_1000": 833.33, "particle_per_1000": 0.0, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 0.0, "four_char_per_1000": 0.0, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 12, "cjk_char_count": 7, "sentence_count": 1, "mean_sentence_length": 7.0, "sentence_length_std": 0.0, "punctuation_per_1000": 714.29, "particle_per_1000": 142.86, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 142.86, "four_char_per_1000": 142.86, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.8, "recall": 0.6667, "f1": 0.7273}, "marker_cosine_to_reference": 0.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [], "hit_count": 0, "miss_count": 0, "non_lexical_rules": 6, "note": "词形命中只是规则被使用的弱证据；未命中不等于风格失败，需结合人工评分。"}, "automated_score": 63.5, "automated_score_note": "仅为可复跑的辅助指标，不能替代人工盲评、规则回
### pack / offline-agent-rule-v1 / pack=0.1.0
（吾，天自谓，下同。）
指标：{"output_metrics": {"char_count": 11, "cjk_char_count": 6, "sentence_count": 1, "mean_sentence_length": 6.0, "sentence_length_std": 0.0, "punctuation_per_1000": 833.33, "particle_per_1000": 0.0, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 0.0, "four_char_per_1000": 0.0, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 12, "cjk_char_count": 7, "sentence_count": 1, "mean_sentence_length": 7.0, "sentence_length_std": 0.0, "punctuation_per_1000": 714.29, "particle_per_1000": 142.86, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 142.86, "four_char_per_1000": 142.86, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.8, "recall": 0.6667, "f1": 0.7273}, "marker_cosine_to_reference": 0.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [], "hit_count": 0, "miss_count": 0, "non_lexical_rules": 6, "note": "词形命中只是规则被使用的弱证据；未命中不等于风格失败，需结合人工评分。"}, "automated_score": 63.5, "automated_score_note": "仅为可复跑的辅助指标，不能替代人工盲评、规则回

## 案例 4 / {'work': '大梵天', 'chapter': '一', 'page': '1', 'segment_id': 'seg_414eac0003ac415cab20997ddade781e', 'chunk_index': 0}
- 输入：老子曰：“常有司杀者杀。夫代司杀者杀，是谓代大匠斫。夫代大匠斫者，希有不伤其手者了。”
- 参考译文：老子曰：“常有司杀者杀。夫代司杀者杀，是谓代大匠斫。夫代大匠斫者，希有不伤其手者矣。”
### plain / local-rule-normalizer-v1 / pack=0.1.0
老子曰：“常有司杀者杀。夫代司杀者杀，是谓代大匠斫。夫代大匠斫者，希有不伤其手者了。”
指标：{"output_metrics": {"char_count": 43, "cjk_char_count": 35, "sentence_count": 3, "mean_sentence_length": 11.67, "sentence_length_std": 2.05, "punctuation_per_1000": 228.57, "particle_per_1000": 257.14, "modern_particle_per_1000": 28.57, "classical_particle_per_1000": 142.86, "four_char_per_1000": 171.43, "dialogue_ratio": 0.907}, "reference_metrics": {"char_count": 43, "cjk_char_count": 35, "sentence_count": 3, "mean_sentence_length": 11.67, "sentence_length_std": 2.05, "punctuation_per_1000": 228.57, "particle_per_1000": 257.14, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 171.43, "four_char_per_1000": 171.43, "dialogue_ratio": 0.907}, "char_bigram_f1": {"precision": 0.9706, "recall": 0.9706, "f1": 0.9706}, "marker_cosine_to_reference": 0.96, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [], "hit_count": 0, "miss_count": 0, "non_lexical_rules": 6, "note": "词形命中只是规则被使用的弱证据；未命中不等于风格失败，需结合人工评分。"}, "automated_score": 95.73, "automated_score_not
### bare / offline-agent-hushi-direct-v1 / pack=0.1.0
老子曰：“常有司杀者杀。夫代司杀者杀，是谓代大匠斫。夫代大匠斫者，希有不伤其手者了。”
指标：{"output_metrics": {"char_count": 43, "cjk_char_count": 35, "sentence_count": 3, "mean_sentence_length": 11.67, "sentence_length_std": 2.05, "punctuation_per_1000": 228.57, "particle_per_1000": 257.14, "modern_particle_per_1000": 28.57, "classical_particle_per_1000": 142.86, "four_char_per_1000": 171.43, "dialogue_ratio": 0.907}, "reference_metrics": {"char_count": 43, "cjk_char_count": 35, "sentence_count": 3, "mean_sentence_length": 11.67, "sentence_length_std": 2.05, "punctuation_per_1000": 228.57, "particle_per_1000": 257.14, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 171.43, "four_char_per_1000": 171.43, "dialogue_ratio": 0.907}, "char_bigram_f1": {"precision": 0.9706, "recall": 0.9706, "f1": 0.9706}, "marker_cosine_to_reference": 0.96, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [], "hit_count": 0, "miss_count": 0, "non_lexical_rules": 6, "note": "词形命中只是规则被使用的弱证据；未命中不等于风格失败，需结合人工评分。"}, "automated_score": 95.73, "automated_score_not
### generic / offline-agent-hushi-generic-academic-v1 / pack=0.1.0
老子曰：“常有司杀者杀。夫代司杀者杀，是谓代大匠斫。夫代大匠斫者，希有不伤其手者了。”
指标：{"output_metrics": {"char_count": 43, "cjk_char_count": 35, "sentence_count": 3, "mean_sentence_length": 11.67, "sentence_length_std": 2.05, "punctuation_per_1000": 228.57, "particle_per_1000": 257.14, "modern_particle_per_1000": 28.57, "classical_particle_per_1000": 142.86, "four_char_per_1000": 171.43, "dialogue_ratio": 0.907}, "reference_metrics": {"char_count": 43, "cjk_char_count": 35, "sentence_count": 3, "mean_sentence_length": 11.67, "sentence_length_std": 2.05, "punctuation_per_1000": 228.57, "particle_per_1000": 257.14, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 171.43, "four_char_per_1000": 171.43, "dialogue_ratio": 0.907}, "char_bigram_f1": {"precision": 0.9706, "recall": 0.9706, "f1": 0.9706}, "marker_cosine_to_reference": 0.96, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [], "hit_count": 0, "miss_count": 0, "non_lexical_rules": 6, "note": "词形命中只是规则被使用的弱证据；未命中不等于风格失败，需结合人工评分。"}, "automated_score": 95.73, "automated_score_not
### pack / offline-agent-rule-v1 / pack=0.1.0
老子曰：“常有司杀者杀。夫代司杀者杀，是谓代大匠斫。夫代大匠斫者，希有不伤其手者了。”
指标：{"output_metrics": {"char_count": 43, "cjk_char_count": 35, "sentence_count": 3, "mean_sentence_length": 11.67, "sentence_length_std": 2.05, "punctuation_per_1000": 228.57, "particle_per_1000": 257.14, "modern_particle_per_1000": 28.57, "classical_particle_per_1000": 142.86, "four_char_per_1000": 171.43, "dialogue_ratio": 0.907}, "reference_metrics": {"char_count": 43, "cjk_char_count": 35, "sentence_count": 3, "mean_sentence_length": 11.67, "sentence_length_std": 2.05, "punctuation_per_1000": 228.57, "particle_per_1000": 257.14, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 171.43, "four_char_per_1000": 171.43, "dialogue_ratio": 0.907}, "char_bigram_f1": {"precision": 0.9706, "recall": 0.9706, "f1": 0.9706}, "marker_cosine_to_reference": 0.96, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [], "hit_count": 0, "miss_count": 0, "non_lexical_rules": 6, "note": "词形命中只是规则被使用的弱证据；未命中不等于风格失败，需结合人工评分。"}, "automated_score": 95.73, "automated_score_not

## 案例 5 / {'work': '大梵天', 'chapter': '三', 'page': '1', 'segment_id': 'seg_8aa597d9030648348d7fc9335a5dff3d', 'chunk_index': 0}
- 输入：弃我者，其为计拙。
- 参考译文：弃我者，其为计拙也。
### plain / local-rule-normalizer-v1 / pack=0.1.0
弃我者，其为计拙。
指标：{"output_metrics": {"char_count": 9, "cjk_char_count": 7, "sentence_count": 1, "mean_sentence_length": 7.0, "sentence_length_std": 0.0, "punctuation_per_1000": 285.71, "particle_per_1000": 428.57, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 285.71, "four_char_per_1000": 142.86, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 10, "cjk_char_count": 8, "sentence_count": 1, "mean_sentence_length": 8.0, "sentence_length_std": 0.0, "punctuation_per_1000": 250.0, "particle_per_1000": 500.0, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 375.0, "four_char_per_1000": 125.0, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 0.8571, "f1": 0.9231}, "marker_cosine_to_reference": 0.866, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [], "hit_count": 0, "miss_count": 0, "non_lexical_rules": 6, "note": "词形命中只是规则被使用的弱证据；未命中不等于风格失败，需结合人工评分。"}, "automated_score": 92.06, "automated_score_note": "仅为可复跑的辅助指标，不能替代人
### bare / offline-agent-hushi-direct-v1 / pack=0.1.0
弃我者，其为计拙。
指标：{"output_metrics": {"char_count": 9, "cjk_char_count": 7, "sentence_count": 1, "mean_sentence_length": 7.0, "sentence_length_std": 0.0, "punctuation_per_1000": 285.71, "particle_per_1000": 428.57, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 285.71, "four_char_per_1000": 142.86, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 10, "cjk_char_count": 8, "sentence_count": 1, "mean_sentence_length": 8.0, "sentence_length_std": 0.0, "punctuation_per_1000": 250.0, "particle_per_1000": 500.0, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 375.0, "four_char_per_1000": 125.0, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 0.8571, "f1": 0.9231}, "marker_cosine_to_reference": 0.866, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [], "hit_count": 0, "miss_count": 0, "non_lexical_rules": 6, "note": "词形命中只是规则被使用的弱证据；未命中不等于风格失败，需结合人工评分。"}, "automated_score": 92.06, "automated_score_note": "仅为可复跑的辅助指标，不能替代人
### generic / offline-agent-hushi-generic-academic-v1 / pack=0.1.0
弃我者，其为计拙。
指标：{"output_metrics": {"char_count": 9, "cjk_char_count": 7, "sentence_count": 1, "mean_sentence_length": 7.0, "sentence_length_std": 0.0, "punctuation_per_1000": 285.71, "particle_per_1000": 428.57, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 285.71, "four_char_per_1000": 142.86, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 10, "cjk_char_count": 8, "sentence_count": 1, "mean_sentence_length": 8.0, "sentence_length_std": 0.0, "punctuation_per_1000": 250.0, "particle_per_1000": 500.0, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 375.0, "four_char_per_1000": 125.0, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 0.8571, "f1": 0.9231}, "marker_cosine_to_reference": 0.866, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [], "hit_count": 0, "miss_count": 0, "non_lexical_rules": 6, "note": "词形命中只是规则被使用的弱证据；未命中不等于风格失败，需结合人工评分。"}, "automated_score": 92.06, "automated_score_note": "仅为可复跑的辅助指标，不能替代人
### pack / offline-agent-rule-v1 / pack=0.1.0
弃我者，其为计拙。
指标：{"output_metrics": {"char_count": 9, "cjk_char_count": 7, "sentence_count": 1, "mean_sentence_length": 7.0, "sentence_length_std": 0.0, "punctuation_per_1000": 285.71, "particle_per_1000": 428.57, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 285.71, "four_char_per_1000": 142.86, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 10, "cjk_char_count": 8, "sentence_count": 1, "mean_sentence_length": 8.0, "sentence_length_std": 0.0, "punctuation_per_1000": 250.0, "particle_per_1000": 500.0, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 375.0, "four_char_per_1000": 125.0, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 0.8571, "f1": 0.9231}, "marker_cosine_to_reference": 0.866, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [], "hit_count": 0, "miss_count": 0, "non_lexical_rules": 6, "note": "词形命中只是规则被使用的弱证据；未命中不等于风格失败，需结合人工评分。"}, "automated_score": 92.06, "automated_score_note": "仅为可复跑的辅助指标，不能替代人

## 案例 6 / {'work': '大梵天', 'chapter': '三', 'page': '1', 'segment_id': 'seg_8d28397447204dc8aa87d4467c3c3231', 'chunk_index': 0}
- 输入：背我而高飞者，不知我即其高飞的翼。
- 参考译文：背我而高飞者，不知我即其高飞之翼也。
### plain / local-rule-normalizer-v1 / pack=0.1.0
背我而高飞者，不知我即其高飞的翼。
指标：{"output_metrics": {"char_count": 17, "cjk_char_count": 15, "sentence_count": 1, "mean_sentence_length": 15.0, "sentence_length_std": 0.0, "punctuation_per_1000": 133.33, "particle_per_1000": 266.67, "modern_particle_per_1000": 66.67, "classical_particle_per_1000": 133.33, "four_char_per_1000": 200.0, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 18, "cjk_char_count": 16, "sentence_count": 1, "mean_sentence_length": 16.0, "sentence_length_std": 0.0, "punctuation_per_1000": 125.0, "particle_per_1000": 312.5, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 250.0, "four_char_per_1000": 187.5, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.8571, "recall": 0.8, "f1": 0.8276}, "marker_cosine_to_reference": 0.6708, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-001", "trigger": "的", "expected_evidence": "之", "source": "第二集 《短篇小说》 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "m
### bare / offline-agent-hushi-direct-v1 / pack=0.1.0
背我而高飞者，不知我即其高飞的翼。
指标：{"output_metrics": {"char_count": 17, "cjk_char_count": 15, "sentence_count": 1, "mean_sentence_length": 15.0, "sentence_length_std": 0.0, "punctuation_per_1000": 133.33, "particle_per_1000": 266.67, "modern_particle_per_1000": 66.67, "classical_particle_per_1000": 133.33, "four_char_per_1000": 200.0, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 18, "cjk_char_count": 16, "sentence_count": 1, "mean_sentence_length": 16.0, "sentence_length_std": 0.0, "punctuation_per_1000": 125.0, "particle_per_1000": 312.5, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 250.0, "four_char_per_1000": 187.5, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.8571, "recall": 0.8, "f1": 0.8276}, "marker_cosine_to_reference": 0.6708, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-001", "trigger": "的", "expected_evidence": "之", "source": "第二集 《短篇小说》 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "m
### generic / offline-agent-hushi-generic-academic-v1 / pack=0.1.0
背我而高飞者，不知我即其高飞的翼。
指标：{"output_metrics": {"char_count": 17, "cjk_char_count": 15, "sentence_count": 1, "mean_sentence_length": 15.0, "sentence_length_std": 0.0, "punctuation_per_1000": 133.33, "particle_per_1000": 266.67, "modern_particle_per_1000": 66.67, "classical_particle_per_1000": 133.33, "four_char_per_1000": 200.0, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 18, "cjk_char_count": 16, "sentence_count": 1, "mean_sentence_length": 16.0, "sentence_length_std": 0.0, "punctuation_per_1000": 125.0, "particle_per_1000": 312.5, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 250.0, "four_char_per_1000": 187.5, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.8571, "recall": 0.8, "f1": 0.8276}, "marker_cosine_to_reference": 0.6708, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-001", "trigger": "的", "expected_evidence": "之", "source": "第二集 《短篇小说》 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "m
### pack / offline-agent-rule-v1 / pack=0.1.0
背我而高飞者，不知我即其高飞的翼。
指标：{"output_metrics": {"char_count": 17, "cjk_char_count": 15, "sentence_count": 1, "mean_sentence_length": 15.0, "sentence_length_std": 0.0, "punctuation_per_1000": 133.33, "particle_per_1000": 266.67, "modern_particle_per_1000": 66.67, "classical_particle_per_1000": 133.33, "four_char_per_1000": 200.0, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 18, "cjk_char_count": 16, "sentence_count": 1, "mean_sentence_length": 16.0, "sentence_length_std": 0.0, "punctuation_per_1000": 125.0, "particle_per_1000": 312.5, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 250.0, "four_char_per_1000": 187.5, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.8571, "recall": 0.8, "f1": 0.8276}, "marker_cosine_to_reference": 0.6708, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-001", "trigger": "的", "expected_evidence": "之", "source": "第二集 《短篇小说》 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "m
