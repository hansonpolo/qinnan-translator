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
      "mean_automated_score": 97.5,
      "mean_marker_cosine_to_reference": 1.0,
      "mean_char_bigram_f1": 1.0,
      "mean_content_retention": 1.0,
      "mean_forbidden_hits": 0.0,
      "mean_length_ratio": 1.0,
      "rule_evidence_hits": 0,
      "rule_evidence_misses": 6,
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
      "mean_automated_score": 97.5,
      "mean_marker_cosine_to_reference": 1.0,
      "mean_char_bigram_f1": 1.0,
      "mean_content_retention": 1.0,
      "mean_forbidden_hits": 0.0,
      "mean_length_ratio": 1.0,
      "rule_evidence_hits": 0,
      "rule_evidence_misses": 6,
      "models": [
        "offline-agent-zhutrans-direct-v1"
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
      "mean_automated_score": 97.5,
      "mean_marker_cosine_to_reference": 1.0,
      "mean_char_bigram_f1": 1.0,
      "mean_content_retention": 1.0,
      "mean_forbidden_hits": 0.0,
      "mean_length_ratio": 1.0,
      "rule_evidence_hits": 0,
      "rule_evidence_misses": 6,
      "models": [
        "offline-agent-zhutrans-generic-v1"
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
      "mean_automated_score": 97.5,
      "mean_marker_cosine_to_reference": 1.0,
      "mean_char_bigram_f1": 1.0,
      "mean_content_retention": 1.0,
      "mean_forbidden_hits": 0.0,
      "mean_length_ratio": 1.0,
      "rule_evidence_hits": 0,
      "rule_evidence_misses": 6,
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
        "R-ALIGN-004": 6,
        "R-ALIGN-006": 6,
        "R-ALIGN-008": 3,
        "R-SCENE-DIALOGUE": 3
      },
      "retrieved_exemplar_count": 20
    }
  },
  "deltas": {
    "pack_minus_plain": 0.0,
    "pack_minus_bare": 0.0,
    "pack_minus_generic": 0.0
  },
  "failure_case_count": 0,
  "isolation": {
    "checked_segments": 1366,
    "exemplar_count": 80,
    "rule_count": 20,
    "exemplar_leaks": [],
    "rule_leaks": []
  },
  "evaluation_model_configured": false,
  "independent_session": "所有生成/评价请求均为无共享聊天历史的独立 API 调用；可另配评价模型。",
  "human_blind_review_required": true,
  "auto_metrics_note": "自动指标仅用于辅助筛查，不能作为唯一评估或发布依据；必须保留人工盲评与失败案例复核。",
  "test_set_reuse_warning": "验证集可用于迭代校准；不得将最终测试集用于规则生成或参数调整。",
  "test_used_for_tuning": false,
  "pack_id": "pack_c2b678840f7c4daca21850806ecaf696",
  "pack_version": "0.1.0",
  "component_hash": "d86b2b6e55d54ff8a62f46ef297b68df076f0364d9223691f66ed8497aee0a0c",
  "run_id": "eval_0a78b3169e474a0c80772b6b0e36f3e0",
  "generated_at": "2026-11-20T14:47:36+00:00"
}

## 案例 1 / {'work': '二 威尼斯商人', 'chapter': '二 威尼斯商人', 'page': '1', 'segment_id': 'seg_cb91d330219844bb99da028be9c56853', 'chunk_index': 0}
- 输入：《威尼斯商人》《无事烦恼》《皆大欢喜》《第十二夜》，都是莎氏第二期的作品，他在喜剧上的才能，在这时期已经发展到了最高峰。《无事烦恼》以下三剧，是被称为Three Sunny Comedies(愉快的三部曲)的；《威尼斯商人》则是一本特出的杰作，在轻快明朗的喜剧节奏里，插入了犹太人夏洛克这一个悲剧的性格，格外加强了戏剧的效果。
- 参考译文：《威尼斯商人》《无事烦恼》《皆大欢喜》《第十二夜》，都是莎氏第二期的作品，他在喜剧上的才能，在这时期已经发展到了最高峰。《无事烦恼》以下三剧，是被称为Three Sunny Comedies(愉快的三部曲)的；《威尼斯商人》则是一本特出的杰作，在轻快明朗的喜剧节奏里，插入了犹太人夏洛克这一个悲剧的性格，格外加强了戏剧的效果。
### plain / local-rule-normalizer-v1 / pack=0.1.0
《威尼斯商人》《无事烦恼》《皆大欢喜》《第十二夜》，都是莎氏第二期的作品，他在喜剧上的才能，在这时期已经发展到了最高峰。《无事烦恼》以下三剧，是被称为Three Sunny Comedies(愉快的三部曲)的；《威尼斯商人》则是一本特出的杰作，在轻快明朗的喜剧节奏里，插入了犹太人夏洛克这一个悲剧的性格，格外加强了戏剧的效果。
指标：{"output_metrics": {"char_count": 161, "cjk_char_count": 119, "sentence_count": 3, "mean_sentence_length": 39.67, "sentence_length_std": 14.7, "punctuation_per_1000": 201.68, "particle_per_1000": 210.08, "modern_particle_per_1000": 92.44, "classical_particle_per_1000": 8.4, "four_char_per_1000": 218.49, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 161, "cjk_char_count": 119, "sentence_count": 3, "mean_sentence_length": 39.67, "sentence_length_std": 14.7, "punctuation_per_1000": 201.68, "particle_per_1000": 210.08, "modern_particle_per_1000": 92.44, "classical_particle_per_1000": 8.4, "four_char_per_1000": 218.49, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-002", "trigger": "的", "expected_evidence": "之", "source": "二 晚安，睡睡吧 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "mis
### bare / offline-agent-zhutrans-direct-v1 / pack=0.1.0
《威尼斯商人》《无事烦恼》《皆大欢喜》《第十二夜》，都是莎氏第二期的作品，他在喜剧上的才能，在这时期已经发展到了最高峰。《无事烦恼》以下三剧，是被称为Three Sunny Comedies(愉快的三部曲)的；《威尼斯商人》则是一本特出的杰作，在轻快明朗的喜剧节奏里，插入了犹太人夏洛克这一个悲剧的性格，格外加强了戏剧的效果。
指标：{"output_metrics": {"char_count": 161, "cjk_char_count": 119, "sentence_count": 3, "mean_sentence_length": 39.67, "sentence_length_std": 14.7, "punctuation_per_1000": 201.68, "particle_per_1000": 210.08, "modern_particle_per_1000": 92.44, "classical_particle_per_1000": 8.4, "four_char_per_1000": 218.49, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 161, "cjk_char_count": 119, "sentence_count": 3, "mean_sentence_length": 39.67, "sentence_length_std": 14.7, "punctuation_per_1000": 201.68, "particle_per_1000": 210.08, "modern_particle_per_1000": 92.44, "classical_particle_per_1000": 8.4, "four_char_per_1000": 218.49, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-002", "trigger": "的", "expected_evidence": "之", "source": "二 晚安，睡睡吧 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "mis
### generic / offline-agent-zhutrans-generic-v1 / pack=0.1.0
《威尼斯商人》《无事烦恼》《皆大欢喜》《第十二夜》，都是莎氏第二期的作品，他在喜剧上的才能，在这时期已经发展到了最高峰。《无事烦恼》以下三剧，是被称为Three Sunny Comedies(愉快的三部曲)的；《威尼斯商人》则是一本特出的杰作，在轻快明朗的喜剧节奏里，插入了犹太人夏洛克这一个悲剧的性格，格外加强了戏剧的效果。
指标：{"output_metrics": {"char_count": 161, "cjk_char_count": 119, "sentence_count": 3, "mean_sentence_length": 39.67, "sentence_length_std": 14.7, "punctuation_per_1000": 201.68, "particle_per_1000": 210.08, "modern_particle_per_1000": 92.44, "classical_particle_per_1000": 8.4, "four_char_per_1000": 218.49, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 161, "cjk_char_count": 119, "sentence_count": 3, "mean_sentence_length": 39.67, "sentence_length_std": 14.7, "punctuation_per_1000": 201.68, "particle_per_1000": 210.08, "modern_particle_per_1000": 92.44, "classical_particle_per_1000": 8.4, "four_char_per_1000": 218.49, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-002", "trigger": "的", "expected_evidence": "之", "source": "二 晚安，睡睡吧 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "mis
### pack / offline-agent-rule-v1 / pack=0.1.0
《威尼斯商人》《无事烦恼》《皆大欢喜》《第十二夜》，都是莎氏第二期的作品，他在喜剧上的才能，在这时期已经发展到了最高峰。《无事烦恼》以下三剧，是被称为Three Sunny Comedies(愉快的三部曲)的；《威尼斯商人》则是一本特出的杰作，在轻快明朗的喜剧节奏里，插入了犹太人夏洛克这一个悲剧的性格，格外加强了戏剧的效果。
指标：{"output_metrics": {"char_count": 161, "cjk_char_count": 119, "sentence_count": 3, "mean_sentence_length": 39.67, "sentence_length_std": 14.7, "punctuation_per_1000": 201.68, "particle_per_1000": 210.08, "modern_particle_per_1000": 92.44, "classical_particle_per_1000": 8.4, "four_char_per_1000": 218.49, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 161, "cjk_char_count": 119, "sentence_count": 3, "mean_sentence_length": 39.67, "sentence_length_std": 14.7, "punctuation_per_1000": 201.68, "particle_per_1000": 210.08, "modern_particle_per_1000": 92.44, "classical_particle_per_1000": 8.4, "four_char_per_1000": 218.49, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-002", "trigger": "的", "expected_evidence": "之", "source": "二 晚安，睡睡吧 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "mis

## 案例 2 / {'work': '二 威尼斯商人', 'chapter': '二 威尼斯商人', 'page': '1', 'segment_id': 'seg_9e48447bf50246e2a834bc86dcdbd520', 'chunk_index': 0}
- 输入：阿拉贡亲王} 鲍细霞的求婚者
- 参考译文：阿拉贡亲王} 鲍细霞的求婚者
### plain / local-rule-normalizer-v1 / pack=0.1.0
阿拉贡亲王} 鲍细霞的求婚者
指标：{"output_metrics": {"char_count": 13, "cjk_char_count": 12, "sentence_count": 1, "mean_sentence_length": 12.0, "sentence_length_std": 0.0, "punctuation_per_1000": 83.33, "particle_per_1000": 166.67, "modern_particle_per_1000": 83.33, "classical_particle_per_1000": 83.33, "four_char_per_1000": 166.67, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 13, "cjk_char_count": 12, "sentence_count": 1, "mean_sentence_length": 12.0, "sentence_length_std": 0.0, "punctuation_per_1000": 83.33, "particle_per_1000": 166.67, "modern_particle_per_1000": 83.33, "classical_particle_per_1000": 83.33, "four_char_per_1000": 166.67, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-002", "trigger": "的", "expected_evidence": "之", "source": "二 晚安，睡睡吧 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "miss_coun
### bare / offline-agent-zhutrans-direct-v1 / pack=0.1.0
阿拉贡亲王} 鲍细霞的求婚者
指标：{"output_metrics": {"char_count": 13, "cjk_char_count": 12, "sentence_count": 1, "mean_sentence_length": 12.0, "sentence_length_std": 0.0, "punctuation_per_1000": 83.33, "particle_per_1000": 166.67, "modern_particle_per_1000": 83.33, "classical_particle_per_1000": 83.33, "four_char_per_1000": 166.67, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 13, "cjk_char_count": 12, "sentence_count": 1, "mean_sentence_length": 12.0, "sentence_length_std": 0.0, "punctuation_per_1000": 83.33, "particle_per_1000": 166.67, "modern_particle_per_1000": 83.33, "classical_particle_per_1000": 83.33, "four_char_per_1000": 166.67, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-002", "trigger": "的", "expected_evidence": "之", "source": "二 晚安，睡睡吧 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "miss_coun
### generic / offline-agent-zhutrans-generic-v1 / pack=0.1.0
阿拉贡亲王} 鲍细霞的求婚者
指标：{"output_metrics": {"char_count": 13, "cjk_char_count": 12, "sentence_count": 1, "mean_sentence_length": 12.0, "sentence_length_std": 0.0, "punctuation_per_1000": 83.33, "particle_per_1000": 166.67, "modern_particle_per_1000": 83.33, "classical_particle_per_1000": 83.33, "four_char_per_1000": 166.67, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 13, "cjk_char_count": 12, "sentence_count": 1, "mean_sentence_length": 12.0, "sentence_length_std": 0.0, "punctuation_per_1000": 83.33, "particle_per_1000": 166.67, "modern_particle_per_1000": 83.33, "classical_particle_per_1000": 83.33, "four_char_per_1000": 166.67, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-002", "trigger": "的", "expected_evidence": "之", "source": "二 晚安，睡睡吧 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "miss_coun
### pack / offline-agent-rule-v1 / pack=0.1.0
阿拉贡亲王} 鲍细霞的求婚者
指标：{"output_metrics": {"char_count": 13, "cjk_char_count": 12, "sentence_count": 1, "mean_sentence_length": 12.0, "sentence_length_std": 0.0, "punctuation_per_1000": 83.33, "particle_per_1000": 166.67, "modern_particle_per_1000": 83.33, "classical_particle_per_1000": 83.33, "four_char_per_1000": 166.67, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 13, "cjk_char_count": 12, "sentence_count": 1, "mean_sentence_length": 12.0, "sentence_length_std": 0.0, "punctuation_per_1000": 83.33, "particle_per_1000": 166.67, "modern_particle_per_1000": 83.33, "classical_particle_per_1000": 83.33, "four_char_per_1000": 166.67, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-002", "trigger": "的", "expected_evidence": "之", "source": "二 晚安，睡睡吧 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "miss_coun

## 案例 3 / {'work': '二 威尼斯商人', 'chapter': '二 威尼斯商人', 'page': '1', 'segment_id': 'seg_e37c08201af2416195fc9f344c49c2c0', 'chunk_index': 0}
- 输入：杜拔尔犹太人，夏洛克的朋友
- 参考译文：杜拔尔犹太人，夏洛克的朋友
### plain / local-rule-normalizer-v1 / pack=0.1.0
杜拔尔犹太人，夏洛克的朋友
指标：{"output_metrics": {"char_count": 13, "cjk_char_count": 12, "sentence_count": 1, "mean_sentence_length": 12.0, "sentence_length_std": 0.0, "punctuation_per_1000": 83.33, "particle_per_1000": 83.33, "modern_particle_per_1000": 83.33, "classical_particle_per_1000": 0.0, "four_char_per_1000": 166.67, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 13, "cjk_char_count": 12, "sentence_count": 1, "mean_sentence_length": 12.0, "sentence_length_std": 0.0, "punctuation_per_1000": 83.33, "particle_per_1000": 83.33, "modern_particle_per_1000": 83.33, "classical_particle_per_1000": 0.0, "four_char_per_1000": 166.67, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-002", "trigger": "的", "expected_evidence": "之", "source": "二 晚安，睡睡吧 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "miss_count": 1,
### bare / offline-agent-zhutrans-direct-v1 / pack=0.1.0
杜拔尔犹太人，夏洛克的朋友
指标：{"output_metrics": {"char_count": 13, "cjk_char_count": 12, "sentence_count": 1, "mean_sentence_length": 12.0, "sentence_length_std": 0.0, "punctuation_per_1000": 83.33, "particle_per_1000": 83.33, "modern_particle_per_1000": 83.33, "classical_particle_per_1000": 0.0, "four_char_per_1000": 166.67, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 13, "cjk_char_count": 12, "sentence_count": 1, "mean_sentence_length": 12.0, "sentence_length_std": 0.0, "punctuation_per_1000": 83.33, "particle_per_1000": 83.33, "modern_particle_per_1000": 83.33, "classical_particle_per_1000": 0.0, "four_char_per_1000": 166.67, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-002", "trigger": "的", "expected_evidence": "之", "source": "二 晚安，睡睡吧 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "miss_count": 1,
### generic / offline-agent-zhutrans-generic-v1 / pack=0.1.0
杜拔尔犹太人，夏洛克的朋友
指标：{"output_metrics": {"char_count": 13, "cjk_char_count": 12, "sentence_count": 1, "mean_sentence_length": 12.0, "sentence_length_std": 0.0, "punctuation_per_1000": 83.33, "particle_per_1000": 83.33, "modern_particle_per_1000": 83.33, "classical_particle_per_1000": 0.0, "four_char_per_1000": 166.67, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 13, "cjk_char_count": 12, "sentence_count": 1, "mean_sentence_length": 12.0, "sentence_length_std": 0.0, "punctuation_per_1000": 83.33, "particle_per_1000": 83.33, "modern_particle_per_1000": 83.33, "classical_particle_per_1000": 0.0, "four_char_per_1000": 166.67, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-002", "trigger": "的", "expected_evidence": "之", "source": "二 晚安，睡睡吧 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "miss_count": 1,
### pack / offline-agent-rule-v1 / pack=0.1.0
杜拔尔犹太人，夏洛克的朋友
指标：{"output_metrics": {"char_count": 13, "cjk_char_count": 12, "sentence_count": 1, "mean_sentence_length": 12.0, "sentence_length_std": 0.0, "punctuation_per_1000": 83.33, "particle_per_1000": 83.33, "modern_particle_per_1000": 83.33, "classical_particle_per_1000": 0.0, "four_char_per_1000": 166.67, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 13, "cjk_char_count": 12, "sentence_count": 1, "mean_sentence_length": 12.0, "sentence_length_std": 0.0, "punctuation_per_1000": 83.33, "particle_per_1000": 83.33, "modern_particle_per_1000": 83.33, "classical_particle_per_1000": 0.0, "four_char_per_1000": 166.67, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-002", "trigger": "的", "expected_evidence": "之", "source": "二 晚安，睡睡吧 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "miss_count": 1,

## 案例 4 / {'work': '二 威尼斯商人', 'chapter': '二 威尼斯商人', 'page': '1', 'segment_id': 'seg_b42da6bae343447daabd35a10e1617f8', 'chunk_index': 0}
- 输入：朗西洛脱·高波小丑，夏洛克的仆人
- 参考译文：朗西洛脱·高波小丑，夏洛克的仆人
### plain / local-rule-normalizer-v1 / pack=0.1.0
朗西洛脱·高波小丑，夏洛克的仆人
指标：{"output_metrics": {"char_count": 16, "cjk_char_count": 14, "sentence_count": 1, "mean_sentence_length": 14.0, "sentence_length_std": 0.0, "punctuation_per_1000": 142.86, "particle_per_1000": 71.43, "modern_particle_per_1000": 71.43, "classical_particle_per_1000": 0.0, "four_char_per_1000": 214.29, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 16, "cjk_char_count": 14, "sentence_count": 1, "mean_sentence_length": 14.0, "sentence_length_std": 0.0, "punctuation_per_1000": 142.86, "particle_per_1000": 71.43, "modern_particle_per_1000": 71.43, "classical_particle_per_1000": 0.0, "four_char_per_1000": 214.29, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-002", "trigger": "的", "expected_evidence": "之", "source": "二 晚安，睡睡吧 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "miss_count": 
### bare / offline-agent-zhutrans-direct-v1 / pack=0.1.0
朗西洛脱·高波小丑，夏洛克的仆人
指标：{"output_metrics": {"char_count": 16, "cjk_char_count": 14, "sentence_count": 1, "mean_sentence_length": 14.0, "sentence_length_std": 0.0, "punctuation_per_1000": 142.86, "particle_per_1000": 71.43, "modern_particle_per_1000": 71.43, "classical_particle_per_1000": 0.0, "four_char_per_1000": 214.29, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 16, "cjk_char_count": 14, "sentence_count": 1, "mean_sentence_length": 14.0, "sentence_length_std": 0.0, "punctuation_per_1000": 142.86, "particle_per_1000": 71.43, "modern_particle_per_1000": 71.43, "classical_particle_per_1000": 0.0, "four_char_per_1000": 214.29, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-002", "trigger": "的", "expected_evidence": "之", "source": "二 晚安，睡睡吧 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "miss_count": 
### generic / offline-agent-zhutrans-generic-v1 / pack=0.1.0
朗西洛脱·高波小丑，夏洛克的仆人
指标：{"output_metrics": {"char_count": 16, "cjk_char_count": 14, "sentence_count": 1, "mean_sentence_length": 14.0, "sentence_length_std": 0.0, "punctuation_per_1000": 142.86, "particle_per_1000": 71.43, "modern_particle_per_1000": 71.43, "classical_particle_per_1000": 0.0, "four_char_per_1000": 214.29, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 16, "cjk_char_count": 14, "sentence_count": 1, "mean_sentence_length": 14.0, "sentence_length_std": 0.0, "punctuation_per_1000": 142.86, "particle_per_1000": 71.43, "modern_particle_per_1000": 71.43, "classical_particle_per_1000": 0.0, "four_char_per_1000": 214.29, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-002", "trigger": "的", "expected_evidence": "之", "source": "二 晚安，睡睡吧 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "miss_count": 
### pack / offline-agent-rule-v1 / pack=0.1.0
朗西洛脱·高波小丑，夏洛克的仆人
指标：{"output_metrics": {"char_count": 16, "cjk_char_count": 14, "sentence_count": 1, "mean_sentence_length": 14.0, "sentence_length_std": 0.0, "punctuation_per_1000": 142.86, "particle_per_1000": 71.43, "modern_particle_per_1000": 71.43, "classical_particle_per_1000": 0.0, "four_char_per_1000": 214.29, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 16, "cjk_char_count": 14, "sentence_count": 1, "mean_sentence_length": 14.0, "sentence_length_std": 0.0, "punctuation_per_1000": 142.86, "particle_per_1000": 71.43, "modern_particle_per_1000": 71.43, "classical_particle_per_1000": 0.0, "four_char_per_1000": 214.29, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-002", "trigger": "的", "expected_evidence": "之", "source": "二 晚安，睡睡吧 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "miss_count": 

## 案例 5 / {'work': '二 威尼斯商人', 'chapter': '二 威尼斯商人', 'page': '1', 'segment_id': 'seg_a0000cbb7d954c9ebc088cce8cf2b670', 'chunk_index': 0}
- 输入：威尼斯众士绅、法庭官吏、狱吏、鲍细霞家中的仆人及其他侍从
- 参考译文：威尼斯众士绅、法庭官吏、狱吏、鲍细霞家中的仆人及其他侍从
### plain / local-rule-normalizer-v1 / pack=0.1.0
威尼斯众士绅、法庭官吏、狱吏、鲍细霞家中的仆人及其他侍从
指标：{"output_metrics": {"char_count": 28, "cjk_char_count": 25, "sentence_count": 1, "mean_sentence_length": 25.0, "sentence_length_std": 0.0, "punctuation_per_1000": 120.0, "particle_per_1000": 120.0, "modern_particle_per_1000": 40.0, "classical_particle_per_1000": 40.0, "four_char_per_1000": 200.0, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 28, "cjk_char_count": 25, "sentence_count": 1, "mean_sentence_length": 25.0, "sentence_length_std": 0.0, "punctuation_per_1000": 120.0, "particle_per_1000": 120.0, "modern_particle_per_1000": 40.0, "classical_particle_per_1000": 40.0, "four_char_per_1000": 200.0, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-002", "trigger": "的", "expected_evidence": "之", "source": "二 晚安，睡睡吧 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "miss_count": 1, "
### bare / offline-agent-zhutrans-direct-v1 / pack=0.1.0
威尼斯众士绅、法庭官吏、狱吏、鲍细霞家中的仆人及其他侍从
指标：{"output_metrics": {"char_count": 28, "cjk_char_count": 25, "sentence_count": 1, "mean_sentence_length": 25.0, "sentence_length_std": 0.0, "punctuation_per_1000": 120.0, "particle_per_1000": 120.0, "modern_particle_per_1000": 40.0, "classical_particle_per_1000": 40.0, "four_char_per_1000": 200.0, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 28, "cjk_char_count": 25, "sentence_count": 1, "mean_sentence_length": 25.0, "sentence_length_std": 0.0, "punctuation_per_1000": 120.0, "particle_per_1000": 120.0, "modern_particle_per_1000": 40.0, "classical_particle_per_1000": 40.0, "four_char_per_1000": 200.0, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-002", "trigger": "的", "expected_evidence": "之", "source": "二 晚安，睡睡吧 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "miss_count": 1, "
### generic / offline-agent-zhutrans-generic-v1 / pack=0.1.0
威尼斯众士绅、法庭官吏、狱吏、鲍细霞家中的仆人及其他侍从
指标：{"output_metrics": {"char_count": 28, "cjk_char_count": 25, "sentence_count": 1, "mean_sentence_length": 25.0, "sentence_length_std": 0.0, "punctuation_per_1000": 120.0, "particle_per_1000": 120.0, "modern_particle_per_1000": 40.0, "classical_particle_per_1000": 40.0, "four_char_per_1000": 200.0, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 28, "cjk_char_count": 25, "sentence_count": 1, "mean_sentence_length": 25.0, "sentence_length_std": 0.0, "punctuation_per_1000": 120.0, "particle_per_1000": 120.0, "modern_particle_per_1000": 40.0, "classical_particle_per_1000": 40.0, "four_char_per_1000": 200.0, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-002", "trigger": "的", "expected_evidence": "之", "source": "二 晚安，睡睡吧 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "miss_count": 1, "
### pack / offline-agent-rule-v1 / pack=0.1.0
威尼斯众士绅、法庭官吏、狱吏、鲍细霞家中的仆人及其他侍从
指标：{"output_metrics": {"char_count": 28, "cjk_char_count": 25, "sentence_count": 1, "mean_sentence_length": 25.0, "sentence_length_std": 0.0, "punctuation_per_1000": 120.0, "particle_per_1000": 120.0, "modern_particle_per_1000": 40.0, "classical_particle_per_1000": 40.0, "four_char_per_1000": 200.0, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 28, "cjk_char_count": 25, "sentence_count": 1, "mean_sentence_length": 25.0, "sentence_length_std": 0.0, "punctuation_per_1000": 120.0, "particle_per_1000": 120.0, "modern_particle_per_1000": 40.0, "classical_particle_per_1000": 40.0, "four_char_per_1000": 200.0, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-002", "trigger": "的", "expected_evidence": "之", "source": "二 晚安，睡睡吧 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "miss_count": 1, "

## 案例 6 / {'work': '二 威尼斯商人', 'chapter': '二 威尼斯商人', 'page': '1', 'segment_id': 'seg_fb5773f88862488ca724dbdfa8d0cc26', 'chunk_index': 0}
- 输入：一部分在威尼斯；一部分在大陆上的贝尔蒙脱，鲍细霞邸宅所在地
- 参考译文：一部分在威尼斯；一部分在大陆上的贝尔蒙脱，鲍细霞邸宅所在地
### plain / local-rule-normalizer-v1 / pack=0.1.0
一部分在威尼斯；一部分在大陆上的贝尔蒙脱，鲍细霞邸宅所在地
指标：{"output_metrics": {"char_count": 29, "cjk_char_count": 27, "sentence_count": 2, "mean_sentence_length": 13.5, "sentence_length_std": 6.5, "punctuation_per_1000": 74.07, "particle_per_1000": 185.19, "modern_particle_per_1000": 37.04, "classical_particle_per_1000": 0.0, "four_char_per_1000": 222.22, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 29, "cjk_char_count": 27, "sentence_count": 2, "mean_sentence_length": 13.5, "sentence_length_std": 6.5, "punctuation_per_1000": 74.07, "particle_per_1000": 185.19, "modern_particle_per_1000": 37.04, "classical_particle_per_1000": 0.0, "four_char_per_1000": 222.22, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-002", "trigger": "的", "expected_evidence": "之", "source": "二 晚安，睡睡吧 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "miss_count": 
### bare / offline-agent-zhutrans-direct-v1 / pack=0.1.0
一部分在威尼斯；一部分在大陆上的贝尔蒙脱，鲍细霞邸宅所在地
指标：{"output_metrics": {"char_count": 29, "cjk_char_count": 27, "sentence_count": 2, "mean_sentence_length": 13.5, "sentence_length_std": 6.5, "punctuation_per_1000": 74.07, "particle_per_1000": 185.19, "modern_particle_per_1000": 37.04, "classical_particle_per_1000": 0.0, "four_char_per_1000": 222.22, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 29, "cjk_char_count": 27, "sentence_count": 2, "mean_sentence_length": 13.5, "sentence_length_std": 6.5, "punctuation_per_1000": 74.07, "particle_per_1000": 185.19, "modern_particle_per_1000": 37.04, "classical_particle_per_1000": 0.0, "four_char_per_1000": 222.22, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-002", "trigger": "的", "expected_evidence": "之", "source": "二 晚安，睡睡吧 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "miss_count": 
### generic / offline-agent-zhutrans-generic-v1 / pack=0.1.0
一部分在威尼斯；一部分在大陆上的贝尔蒙脱，鲍细霞邸宅所在地
指标：{"output_metrics": {"char_count": 29, "cjk_char_count": 27, "sentence_count": 2, "mean_sentence_length": 13.5, "sentence_length_std": 6.5, "punctuation_per_1000": 74.07, "particle_per_1000": 185.19, "modern_particle_per_1000": 37.04, "classical_particle_per_1000": 0.0, "four_char_per_1000": 222.22, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 29, "cjk_char_count": 27, "sentence_count": 2, "mean_sentence_length": 13.5, "sentence_length_std": 6.5, "punctuation_per_1000": 74.07, "particle_per_1000": 185.19, "modern_particle_per_1000": 37.04, "classical_particle_per_1000": 0.0, "four_char_per_1000": 222.22, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-002", "trigger": "的", "expected_evidence": "之", "source": "二 晚安，睡睡吧 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "miss_count": 
### pack / offline-agent-rule-v1 / pack=0.1.0
一部分在威尼斯；一部分在大陆上的贝尔蒙脱，鲍细霞邸宅所在地
指标：{"output_metrics": {"char_count": 29, "cjk_char_count": 27, "sentence_count": 2, "mean_sentence_length": 13.5, "sentence_length_std": 6.5, "punctuation_per_1000": 74.07, "particle_per_1000": 185.19, "modern_particle_per_1000": 37.04, "classical_particle_per_1000": 0.0, "four_char_per_1000": 222.22, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 29, "cjk_char_count": 27, "sentence_count": 2, "mean_sentence_length": 13.5, "sentence_length_std": 6.5, "punctuation_per_1000": 74.07, "particle_per_1000": 185.19, "modern_particle_per_1000": 37.04, "classical_particle_per_1000": 0.0, "four_char_per_1000": 222.22, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-002", "trigger": "的", "expected_evidence": "之", "source": "二 晚安，睡睡吧 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "miss_count": 
