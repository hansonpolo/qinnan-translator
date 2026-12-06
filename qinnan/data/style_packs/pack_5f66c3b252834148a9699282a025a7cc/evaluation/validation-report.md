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
      "mean_automated_score": 90.742,
      "mean_marker_cosine_to_reference": 0.987,
      "mean_char_bigram_f1": 0.976,
      "mean_content_retention": 1.0,
      "mean_forbidden_hits": 0.5,
      "mean_length_ratio": 1.0,
      "rule_evidence_hits": 1,
      "rule_evidence_misses": 13,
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
      "mean_automated_score": 90.298,
      "mean_marker_cosine_to_reference": 0.978,
      "mean_char_bigram_f1": 0.967,
      "mean_content_retention": 1.0,
      "mean_forbidden_hits": 0.5,
      "mean_length_ratio": 1.0,
      "rule_evidence_hits": 4,
      "rule_evidence_misses": 10,
      "models": [
        "offline-agent-letters-direct-v1"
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
      "mean_automated_score": 88.12,
      "mean_marker_cosine_to_reference": 0.945,
      "mean_char_bigram_f1": 0.915,
      "mean_content_retention": 1.0,
      "mean_forbidden_hits": 0.5,
      "mean_length_ratio": 0.994,
      "rule_evidence_hits": 5,
      "rule_evidence_misses": 9,
      "models": [
        "offline-agent-letters-generic-v1"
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
      "mean_automated_score": 91.187,
      "mean_marker_cosine_to_reference": 0.994,
      "mean_char_bigram_f1": 0.988,
      "mean_content_retention": 1.0,
      "mean_forbidden_hits": 0.5,
      "mean_length_ratio": 1.0,
      "rule_evidence_hits": 6,
      "rule_evidence_misses": 8,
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
        "R-SCENE-DIALOGUE": 6,
        "R-ALIGN-004": 6
      },
      "retrieved_exemplar_count": 21
    }
  },
  "deltas": {
    "pack_minus_plain": 0.445,
    "pack_minus_bare": 0.889,
    "pack_minus_generic": 3.067
  },
  "failure_case_count": 3,
  "isolation": {
    "checked_segments": 408,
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
  "pack_id": "pack_78be89f7aa0047b09db45798e2d1d8ff",
  "pack_version": "0.1.0",
  "component_hash": "0f7817e800c3d9022a999fff78b0ac8f194ff76d83486baec7e2e883069e34ac",
  "run_id": "eval_86a52636a38a439fb22d9fdea24d513b",
  "generated_at": "2026-11-20T14:40:52+00:00"
}

## 案例 1 / {'work': '【第柒卷】知心交心', 'chapter': '第［132］封 诚意', 'page': '1', 'segment_id': 'seg_a63b160cc7ca4a8e8965a4726503255e', 'chunk_index': 0}
- 输入：昨夜我实在想怨命，开始是因为今天明天有两天假放，日子无法过去，后来是怨恨你，我说我一定要变成恶鬼和你缠绕，世上没有比你更可恨的人。
- 参考译文：昨夜我简直想怨命，开始是因为今天明天有两天假放，日子无法过去，后来是怨恨你，我说我一定要变成恶鬼和你缠绕，世上没有比你更可恨的人。
### plain / local-rule-normalizer-v1 / pack=0.1.0
昨夜我实在想怨命，开始是因为今天明天有两天假放，日子无法过去，后来是怨恨你，我说我一定要变成恶鬼和你缠绕，世上没有比你更可恨的人。
指标：{"output_metrics": {"char_count": 65, "cjk_char_count": 59, "sentence_count": 1, "mean_sentence_length": 59.0, "sentence_length_std": 0.0, "punctuation_per_1000": 101.69, "particle_per_1000": 135.59, "modern_particle_per_1000": 16.95, "classical_particle_per_1000": 0.0, "four_char_per_1000": 203.39, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 65, "cjk_char_count": 59, "sentence_count": 1, "mean_sentence_length": 59.0, "sentence_length_std": 0.0, "punctuation_per_1000": 101.69, "particle_per_1000": 118.64, "modern_particle_per_1000": 16.95, "classical_particle_per_1000": 0.0, "four_char_per_1000": 203.39, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9483, "recall": 0.9483, "f1": 0.9483}, "marker_cosine_to_reference": 0.9487, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-001", "trigger": "的", "expected_evidence": "之", "source": "【第拾壹卷】爱至永恒 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}, {"rule_code": "
### bare / offline-agent-letters-direct-v1 / pack=0.1.0
昨夜我实在想怨命，开始是因为今天明天有两天假放，日子无法过去，后来是怨恨你，我说我一定要变成恶鬼和你缠绕，世上没有比你更可恨的人。
指标：{"output_metrics": {"char_count": 65, "cjk_char_count": 59, "sentence_count": 1, "mean_sentence_length": 59.0, "sentence_length_std": 0.0, "punctuation_per_1000": 101.69, "particle_per_1000": 135.59, "modern_particle_per_1000": 16.95, "classical_particle_per_1000": 0.0, "four_char_per_1000": 203.39, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 65, "cjk_char_count": 59, "sentence_count": 1, "mean_sentence_length": 59.0, "sentence_length_std": 0.0, "punctuation_per_1000": 101.69, "particle_per_1000": 118.64, "modern_particle_per_1000": 16.95, "classical_particle_per_1000": 0.0, "four_char_per_1000": 203.39, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9483, "recall": 0.9483, "f1": 0.9483}, "marker_cosine_to_reference": 0.9487, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-001", "trigger": "的", "expected_evidence": "之", "source": "【第拾壹卷】爱至永恒 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}, {"rule_code": "
### generic / offline-agent-letters-generic-v1 / pack=0.1.0
昨夜我实在想怨命，开始是因今天明天有两天假放，日子无法过去，后来是怨恨你，我说我一定要变成恶鬼和你缠绕，世上并无比你更可恨的人。
指标：{"output_metrics": {"char_count": 64, "cjk_char_count": 58, "sentence_count": 1, "mean_sentence_length": 58.0, "sentence_length_std": 0.0, "punctuation_per_1000": 103.45, "particle_per_1000": 103.45, "modern_particle_per_1000": 17.24, "classical_particle_per_1000": 0.0, "four_char_per_1000": 206.9, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 65, "cjk_char_count": 59, "sentence_count": 1, "mean_sentence_length": 59.0, "sentence_length_std": 0.0, "punctuation_per_1000": 101.69, "particle_per_1000": 118.64, "modern_particle_per_1000": 16.95, "classical_particle_per_1000": 0.0, "four_char_per_1000": 203.39, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.8772, "recall": 0.8621, "f1": 0.8696}, "marker_cosine_to_reference": 0.825, "length_ratio_to_input": 0.985, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-001", "trigger": "的", "expected_evidence": "之", "source": "【第拾壹卷】爱至永恒 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}, {"rule_code": "
### pack / offline-agent-rule-v1 / pack=0.1.0
昨夜我简直想怨命，开始是因为今天明天有两天假放，日子无法过去，后来是怨恨你，我说我一定要变成恶鬼和你缠绕，世上没有比你更可恨的人。
指标：{"output_metrics": {"char_count": 65, "cjk_char_count": 59, "sentence_count": 1, "mean_sentence_length": 59.0, "sentence_length_std": 0.0, "punctuation_per_1000": 101.69, "particle_per_1000": 118.64, "modern_particle_per_1000": 16.95, "classical_particle_per_1000": 0.0, "four_char_per_1000": 203.39, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 65, "cjk_char_count": 59, "sentence_count": 1, "mean_sentence_length": 59.0, "sentence_length_std": 0.0, "punctuation_per_1000": 101.69, "particle_per_1000": 118.64, "modern_particle_per_1000": 16.95, "classical_particle_per_1000": 0.0, "four_char_per_1000": 203.39, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-008", "trigger": "实在", "evidence": "简直"}], "evidence_misses": [{"rule_code": "R-ALIGN-001", "trigger": "的", "expected_evidence": "之", "source": "【第拾壹卷】爱至永恒 1", "note": "词形证据未出现

## 案例 2 / {'work': '【第柒卷】知心交心', 'chapter': '第［132］封 诚意', 'page': '1', 'segment_id': 'seg_0fdf0d0947204a008c0bb7bb1ac7e573', 'chunk_index': 0}
- 输入：顶不好的就是那种说着不确定的话的人，今天任小鬼说“或许”来看我，你想我能欢迎他吗？既不决定，对我说什么，自然啦我不能出去，因为一出去他来了，那是我的不好；但是不出去他不来，他倒不负责任，还有比这种更不公平的事吗？你也哄过我不少次了。其实你决不会来看我的，何必说那种来看你不来看你的话呢。不给人希望也不给人失望，这是fair play (1) ，给了人希望再叫人失望，这不是明明作弄人？总之是太少诚意，今后我先预答你一句：“我永不愿你来看我”，这样可以免得你找寻别的理由。
- 参考译文：顶不好的就是那种说着不确定的话的人，今天任小鬼说“或许”来看我，你想我能欢迎他吗？既不决定，对我说什么，自然啦我不能出去，因为一出去他来了，那是我的不好；然而不出去他不来，他却不负责任，还有比这种更不公平的事吗？你也哄过我不少次了。其实你决不会来看我的，何必说那种来看你不来看你的话呢。不给人希望也不给人失望，这是fair play (1) ，给了人希望再叫人失望，这不是明明作弄人？总之是太少诚意，今后我先预答你一句：“我永不愿你来看我”，这样可以免得你找寻别的理由。
### plain / local-rule-normalizer-v1 / pack=0.1.0
顶不好的就是那种说着不确定的话的人，今天任小鬼说“或许”来看我，你想我能欢迎他吗？既不决定，对我说什么，自然啦我不能出去，因为一出去他来了，那是我的不好；但是不出去他不来，他倒不负责任，还有比这种更不公平的事吗？你也哄过我不少次了。其实你决不会来看我的，何必说那种来看你不来看你的话呢。不给人希望也不给人失望，这是fair play (1) ，给了人希望再叫人失望，这不是明明作弄人？总之是太少诚意，今后我先预答你一句：“我永不愿你来看我”，这样可以免得你找寻别的理由。
指标：{"output_metrics": {"char_count": 232, "cjk_char_count": 195, "sentence_count": 7, "mean_sentence_length": 27.86, "sentence_length_std": 8.76, "punctuation_per_1000": 143.59, "particle_per_1000": 220.51, "modern_particle_per_1000": 71.79, "classical_particle_per_1000": 25.64, "four_char_per_1000": 210.26, "dialogue_ratio": 0.06}, "reference_metrics": {"char_count": 232, "cjk_char_count": 195, "sentence_count": 7, "mean_sentence_length": 27.86, "sentence_length_std": 8.76, "punctuation_per_1000": 143.59, "particle_per_1000": 215.38, "modern_particle_per_1000": 71.79, "classical_particle_per_1000": 25.64, "four_char_per_1000": 210.26, "dialogue_ratio": 0.06}, "char_bigram_f1": {"precision": 0.9742, "recall": 0.9742, "f1": 0.9742}, "marker_cosine_to_reference": 0.9922, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "modern_particle_density_high", "message": "现代虚词密度偏高，可能残留普通中文/翻译腔。", "count": 71.79, "examples": []}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-001", "trigger": "的", "evidence": "之"}], 
### bare / offline-agent-letters-direct-v1 / pack=0.1.0
顶不好的就是那种说着不确定的话的人，今天任小鬼说“或许”来看我，你想我能欢迎他吗？既不决定，对我说甚么，自然啦我不能出去，因为一出去他来了，那是我的不好；但是不出去他不来，他倒不负责任，还有比这种更不公平的事吗？你也哄过我不少次了。其实你决不会来看我的，何必说那种来看你不来看你的话哩。不给人希望也不给人失望，这是fair play (1) ，给了人希望再叫人失望，这不是明明作弄人？总之是太少诚意，今后我先预答你一句：“我永不愿你来看我”，这样可以免得你找寻别的理由。
指标：{"output_metrics": {"char_count": 232, "cjk_char_count": 195, "sentence_count": 7, "mean_sentence_length": 27.86, "sentence_length_std": 8.76, "punctuation_per_1000": 143.59, "particle_per_1000": 220.51, "modern_particle_per_1000": 66.67, "classical_particle_per_1000": 25.64, "four_char_per_1000": 210.26, "dialogue_ratio": 0.06}, "reference_metrics": {"char_count": 232, "cjk_char_count": 195, "sentence_count": 7, "mean_sentence_length": 27.86, "sentence_length_std": 8.76, "punctuation_per_1000": 143.59, "particle_per_1000": 215.38, "modern_particle_per_1000": 71.79, "classical_particle_per_1000": 25.64, "four_char_per_1000": 210.26, "dialogue_ratio": 0.06}, "char_bigram_f1": {"precision": 0.9536, "recall": 0.9536, "f1": 0.9536}, "marker_cosine_to_reference": 0.9867, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "modern_particle_density_high", "message": "现代虚词密度偏高，可能残留普通中文/翻译腔。", "count": 66.67, "examples": []}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-001", "trigger": "的", "evidence": "之"}, {
### generic / offline-agent-letters-generic-v1 / pack=0.1.0
顶不好的就是那种说着不确定的话的人，今天任小鬼说“或许”来看我，你想我能欢迎他吗？既不决定，对我说甚么，自然啦我不能出去，因一出去他来了，那是我的不好；然而不出去他不来，他倒不负责任，还有比这种更不公平的事吗？你也哄过我不少次了。其实你决不会来看我的，何必说那种来看你不来看你的话呢。不给人希望也不给人失望，这是fair play (1) ，给了人希望再叫人失望，这不是明明作弄人？总之是太少诚意，今后我先预答你一句：“我永不愿你来看我”，如此可以免得你找寻别的理由。
指标：{"output_metrics": {"char_count": 231, "cjk_char_count": 194, "sentence_count": 7, "mean_sentence_length": 27.71, "sentence_length_std": 8.71, "punctuation_per_1000": 144.33, "particle_per_1000": 211.34, "modern_particle_per_1000": 72.16, "classical_particle_per_1000": 25.77, "four_char_per_1000": 206.19, "dialogue_ratio": 0.061}, "reference_metrics": {"char_count": 232, "cjk_char_count": 195, "sentence_count": 7, "mean_sentence_length": 27.86, "sentence_length_std": 8.76, "punctuation_per_1000": 143.59, "particle_per_1000": 215.38, "modern_particle_per_1000": 71.79, "classical_particle_per_1000": 25.64, "four_char_per_1000": 210.26, "dialogue_ratio": 0.06}, "char_bigram_f1": {"precision": 0.9585, "recall": 0.9536, "f1": 0.9561}, "marker_cosine_to_reference": 0.9857, "length_ratio_to_input": 0.996, "forbidden_hits": [{"code": "modern_particle_density_high", "message": "现代虚词密度偏高，可能残留普通中文/翻译腔。", "count": 72.16, "examples": []}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-001", "trigger": "的", "evidence": "之"}
### pack / offline-agent-rule-v1 / pack=0.1.0
顶不好的便是那种说着不确定的话的人，今天任小鬼说“或许”来看我，你想我能欢迎他吗？既不决定，对我说什么，自然啦我不能出去，因为一出去他来了，那是我的不好；然而不出去他不来，他却不负责任，还有比这种更不公平的事吗？你也哄过我不少次了。其实你决不会来看我的，何必说那种来看你不来看你的话呢。不给人希望也不给人失望，这是fair play (1) ，给了人希望再叫人失望，这不是明明作弄人？总之是太少诚意，今后我先预答你一句：“我永不愿你来看我”，这样可以免得你找寻别的理由。
指标：{"output_metrics": {"char_count": 232, "cjk_char_count": 195, "sentence_count": 7, "mean_sentence_length": 27.86, "sentence_length_std": 8.76, "punctuation_per_1000": 143.59, "particle_per_1000": 210.26, "modern_particle_per_1000": 71.79, "classical_particle_per_1000": 25.64, "four_char_per_1000": 210.26, "dialogue_ratio": 0.06}, "reference_metrics": {"char_count": 232, "cjk_char_count": 195, "sentence_count": 7, "mean_sentence_length": 27.86, "sentence_length_std": 8.76, "punctuation_per_1000": 143.59, "particle_per_1000": 215.38, "modern_particle_per_1000": 71.79, "classical_particle_per_1000": 25.64, "four_char_per_1000": 210.26, "dialogue_ratio": 0.06}, "char_bigram_f1": {"precision": 0.9897, "recall": 0.9897, "f1": 0.9897}, "marker_cosine_to_reference": 0.9972, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "modern_particle_density_high", "message": "现代虚词密度偏高，可能残留普通中文/翻译腔。", "count": 71.79, "examples": []}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-001", "trigger": "的", "evidence": "之"}, {

## 案例 3 / {'work': '【第柒卷】知心交心', 'chapter': '第［132］封 诚意', 'page': '1', 'segment_id': 'seg_98ac85c0c5fc4b2381ed21be37263409', 'chunk_index': 0}
- 输入：脸孔实在不像人，我也实实在在怕得看见人，让大家忘了我，我也忘了大家吧，讨厌的还要回到家里去。只有寂寞最自由。
- 参考译文：脸孔简直不像人，我也实实在在怕得看见人，让大家忘了我，我也忘了大家吧，讨厌的还要回到家里去。只有寂寞最自由。
### plain / local-rule-normalizer-v1 / pack=0.1.0
脸孔实在不像人，我也实实在在怕得看见人，让大家忘了我，我也忘了大家吧，讨厌的还要回到家里去。只有寂寞最自由。
指标：{"output_metrics": {"char_count": 54, "cjk_char_count": 48, "sentence_count": 2, "mean_sentence_length": 24.0, "sentence_length_std": 17.0, "punctuation_per_1000": 125.0, "particle_per_1000": 187.5, "modern_particle_per_1000": 83.33, "classical_particle_per_1000": 41.67, "four_char_per_1000": 166.67, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 54, "cjk_char_count": 48, "sentence_count": 2, "mean_sentence_length": 24.0, "sentence_length_std": 17.0, "punctuation_per_1000": 125.0, "particle_per_1000": 166.67, "modern_particle_per_1000": 83.33, "classical_particle_per_1000": 41.67, "four_char_per_1000": 166.67, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9362, "recall": 0.9362, "f1": 0.9362}, "marker_cosine_to_reference": 0.981, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "modern_particle_density_high", "message": "现代虚词密度偏高，可能残留普通中文/翻译腔。", "count": 83.33, "examples": []}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-001", "trigger": "的", "expecte
### bare / offline-agent-letters-direct-v1 / pack=0.1.0
脸孔实在不像人，我也实实在在怕得看见人，让大家忘了我，我也忘了大家吧，讨厌的还要回到家里去。只有寂寞最自由。
指标：{"output_metrics": {"char_count": 54, "cjk_char_count": 48, "sentence_count": 2, "mean_sentence_length": 24.0, "sentence_length_std": 17.0, "punctuation_per_1000": 125.0, "particle_per_1000": 187.5, "modern_particle_per_1000": 83.33, "classical_particle_per_1000": 41.67, "four_char_per_1000": 166.67, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 54, "cjk_char_count": 48, "sentence_count": 2, "mean_sentence_length": 24.0, "sentence_length_std": 17.0, "punctuation_per_1000": 125.0, "particle_per_1000": 166.67, "modern_particle_per_1000": 83.33, "classical_particle_per_1000": 41.67, "four_char_per_1000": 166.67, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9362, "recall": 0.9362, "f1": 0.9362}, "marker_cosine_to_reference": 0.981, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "modern_particle_density_high", "message": "现代虚词密度偏高，可能残留普通中文/翻译腔。", "count": 83.33, "examples": []}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-001", "trigger": "的", "expecte
### generic / offline-agent-letters-generic-v1 / pack=0.1.0
脸孔实在不像人，我也实实在在怕得见人，让大家忘了我，我也忘了大家吧，讨厌的还要回到家里去。只有寂寞最自由。
指标：{"output_metrics": {"char_count": 53, "cjk_char_count": 47, "sentence_count": 2, "mean_sentence_length": 23.5, "sentence_length_std": 16.5, "punctuation_per_1000": 127.66, "particle_per_1000": 191.49, "modern_particle_per_1000": 85.11, "classical_particle_per_1000": 42.55, "four_char_per_1000": 170.21, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 54, "cjk_char_count": 48, "sentence_count": 2, "mean_sentence_length": 24.0, "sentence_length_std": 17.0, "punctuation_per_1000": 125.0, "particle_per_1000": 166.67, "modern_particle_per_1000": 83.33, "classical_particle_per_1000": 41.67, "four_char_per_1000": 166.67, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.913, "recall": 0.8936, "f1": 0.9032}, "marker_cosine_to_reference": 0.981, "length_ratio_to_input": 0.981, "forbidden_hits": [{"code": "modern_particle_density_high", "message": "现代虚词密度偏高，可能残留普通中文/翻译腔。", "count": 85.11, "examples": []}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-001", "trigger": "的", "expe
### pack / offline-agent-rule-v1 / pack=0.1.0
脸孔简直不像人，我也实简直在怕得看见人，让大家忘了我，我也忘了大家吧，讨厌的还要回到家里去。只有寂寞最自由。
指标：{"output_metrics": {"char_count": 54, "cjk_char_count": 48, "sentence_count": 2, "mean_sentence_length": 24.0, "sentence_length_std": 17.0, "punctuation_per_1000": 125.0, "particle_per_1000": 145.83, "modern_particle_per_1000": 83.33, "classical_particle_per_1000": 41.67, "four_char_per_1000": 166.67, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 54, "cjk_char_count": 48, "sentence_count": 2, "mean_sentence_length": 24.0, "sentence_length_std": 17.0, "punctuation_per_1000": 125.0, "particle_per_1000": 166.67, "modern_particle_per_1000": 83.33, "classical_particle_per_1000": 41.67, "four_char_per_1000": 166.67, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9362, "recall": 0.9362, "f1": 0.9362}, "marker_cosine_to_reference": 0.967, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "modern_particle_density_high", "message": "现代虚词密度偏高，可能残留普通中文/翻译腔。", "count": 83.33, "examples": []}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-008", "trigger": "实在", "evidence": "简直"}], "evidence

## 案例 4 / {'work': '【第柒卷】知心交心', 'chapter': '第［132］封 诚意', 'page': '1', 'segment_id': 'seg_4812085f33244501a9fc001408ee6d0f', 'chunk_index': 0}
- 输入：你说过你希望将来，因此我希望你将来能到我坟墓上看我。
- 参考译文：你说过你希望将来，因此我希望你将来能到我坟墓上看我。
### plain / local-rule-normalizer-v1 / pack=0.1.0
你说过你希望将来，因此我希望你将来能到我坟墓上看我。
指标：{"output_metrics": {"char_count": 26, "cjk_char_count": 24, "sentence_count": 1, "mean_sentence_length": 24.0, "sentence_length_std": 0.0, "punctuation_per_1000": 83.33, "particle_per_1000": 41.67, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 0.0, "four_char_per_1000": 250.0, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 26, "cjk_char_count": 24, "sentence_count": 1, "mean_sentence_length": 24.0, "sentence_length_std": 0.0, "punctuation_per_1000": 83.33, "particle_per_1000": 41.67, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 0.0, "four_char_per_1000": 250.0, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [], "hit_count": 0, "miss_count": 0, "non_lexical_rules": 5, "note": "词形命中只是规则被使用的弱证据；未命中不等于风格失败，需结合人工评分。"}, "automated_score": 97.5, "automated_score_note": "仅为可复跑的辅助指标，不能替代人工盲评、规则回查和失败案
### bare / offline-agent-letters-direct-v1 / pack=0.1.0
你说过你希望将来，因此我希望你将来能到我坟墓上看我。
指标：{"output_metrics": {"char_count": 26, "cjk_char_count": 24, "sentence_count": 1, "mean_sentence_length": 24.0, "sentence_length_std": 0.0, "punctuation_per_1000": 83.33, "particle_per_1000": 41.67, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 0.0, "four_char_per_1000": 250.0, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 26, "cjk_char_count": 24, "sentence_count": 1, "mean_sentence_length": 24.0, "sentence_length_std": 0.0, "punctuation_per_1000": 83.33, "particle_per_1000": 41.67, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 0.0, "four_char_per_1000": 250.0, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [], "hit_count": 0, "miss_count": 0, "non_lexical_rules": 5, "note": "词形命中只是规则被使用的弱证据；未命中不等于风格失败，需结合人工评分。"}, "automated_score": 97.5, "automated_score_note": "仅为可复跑的辅助指标，不能替代人工盲评、规则回查和失败案
### generic / offline-agent-letters-generic-v1 / pack=0.1.0
你说过你希望将来，因此我希望你将来能到我坟墓上看我。
指标：{"output_metrics": {"char_count": 26, "cjk_char_count": 24, "sentence_count": 1, "mean_sentence_length": 24.0, "sentence_length_std": 0.0, "punctuation_per_1000": 83.33, "particle_per_1000": 41.67, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 0.0, "four_char_per_1000": 250.0, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 26, "cjk_char_count": 24, "sentence_count": 1, "mean_sentence_length": 24.0, "sentence_length_std": 0.0, "punctuation_per_1000": 83.33, "particle_per_1000": 41.67, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 0.0, "four_char_per_1000": 250.0, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [], "hit_count": 0, "miss_count": 0, "non_lexical_rules": 5, "note": "词形命中只是规则被使用的弱证据；未命中不等于风格失败，需结合人工评分。"}, "automated_score": 97.5, "automated_score_note": "仅为可复跑的辅助指标，不能替代人工盲评、规则回查和失败案
### pack / offline-agent-rule-v1 / pack=0.1.0
你说过你希望将来，因此我希望你将来能到我坟墓上看我。
指标：{"output_metrics": {"char_count": 26, "cjk_char_count": 24, "sentence_count": 1, "mean_sentence_length": 24.0, "sentence_length_std": 0.0, "punctuation_per_1000": 83.33, "particle_per_1000": 41.67, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 0.0, "four_char_per_1000": 250.0, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 26, "cjk_char_count": 24, "sentence_count": 1, "mean_sentence_length": 24.0, "sentence_length_std": 0.0, "punctuation_per_1000": 83.33, "particle_per_1000": 41.67, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 0.0, "four_char_per_1000": 250.0, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [], "hit_count": 0, "miss_count": 0, "non_lexical_rules": 5, "note": "词形命中只是规则被使用的弱证据；未命中不等于风格失败，需结合人工评分。"}, "automated_score": 97.5, "automated_score_note": "仅为可复跑的辅助指标，不能替代人工盲评、规则回查和失败案

## 案例 5 / {'work': '【第柒卷】知心交心', 'chapter': '第［132］封 诚意', 'page': '1', 'segment_id': 'seg_6bf6e5f39a4e47878ebda4f7e3319913', 'chunk_index': 0}
- 输入：什么都欺负人，二三十家电影院连一张好片子都没有，日子怎么过去！啊啊。
- 参考译文：什么都欺负人，二三十家电影院连一张好片子都没有，日子怎么过去！啊啊。
### plain / local-rule-normalizer-v1 / pack=0.1.0
什么都欺负人，二三十家电影院连一张好片子都没有，日子怎么过去！啊啊。
指标：{"output_metrics": {"char_count": 34, "cjk_char_count": 30, "sentence_count": 2, "mean_sentence_length": 15.0, "sentence_length_std": 13.0, "punctuation_per_1000": 133.33, "particle_per_1000": 166.67, "modern_particle_per_1000": 66.67, "classical_particle_per_1000": 0.0, "four_char_per_1000": 200.0, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 34, "cjk_char_count": 30, "sentence_count": 2, "mean_sentence_length": 15.0, "sentence_length_std": 13.0, "punctuation_per_1000": 133.33, "particle_per_1000": 166.67, "modern_particle_per_1000": 66.67, "classical_particle_per_1000": 0.0, "four_char_per_1000": 200.0, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "modern_particle_density_high", "message": "现代虚词密度偏高，可能残留普通中文/翻译腔。", "count": 66.67, "examples": []}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-014", "trigger": "什", "expected_evidence": "
### bare / offline-agent-letters-direct-v1 / pack=0.1.0
甚么都欺负人，二三十家电影院连一张好片子都没有，日子怎么过去！啊啊。
指标：{"output_metrics": {"char_count": 34, "cjk_char_count": 30, "sentence_count": 2, "mean_sentence_length": 15.0, "sentence_length_std": 13.0, "punctuation_per_1000": 133.33, "particle_per_1000": 200.0, "modern_particle_per_1000": 66.67, "classical_particle_per_1000": 0.0, "four_char_per_1000": 200.0, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 34, "cjk_char_count": 30, "sentence_count": 2, "mean_sentence_length": 15.0, "sentence_length_std": 13.0, "punctuation_per_1000": 133.33, "particle_per_1000": 166.67, "modern_particle_per_1000": 66.67, "classical_particle_per_1000": 0.0, "four_char_per_1000": 200.0, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9655, "recall": 0.9655, "f1": 0.9655}, "marker_cosine_to_reference": 0.9535, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "modern_particle_density_high", "message": "现代虚词密度偏高，可能残留普通中文/翻译腔。", "count": 66.67, "examples": []}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-014", "trigger": "什", "evidence": "甚"}], "evidence_misse
### generic / offline-agent-letters-generic-v1 / pack=0.1.0
甚么都欺负人，二三十家电影院连一张好片子都并无，日子如何过去！啊啊。
指标：{"output_metrics": {"char_count": 34, "cjk_char_count": 30, "sentence_count": 2, "mean_sentence_length": 15.0, "sentence_length_std": 13.0, "punctuation_per_1000": 133.33, "particle_per_1000": 266.67, "modern_particle_per_1000": 66.67, "classical_particle_per_1000": 0.0, "four_char_per_1000": 200.0, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 34, "cjk_char_count": 30, "sentence_count": 2, "mean_sentence_length": 15.0, "sentence_length_std": 13.0, "punctuation_per_1000": 133.33, "particle_per_1000": 166.67, "modern_particle_per_1000": 66.67, "classical_particle_per_1000": 0.0, "four_char_per_1000": 200.0, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.7586, "recall": 0.7586, "f1": 0.7586}, "marker_cosine_to_reference": 0.8771, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "modern_particle_density_high", "message": "现代虚词密度偏高，可能残留普通中文/翻译腔。", "count": 66.67, "examples": []}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-014", "trigger": "什", "evidence": "甚"}], "evidence_miss
### pack / offline-agent-rule-v1 / pack=0.1.0
什么都欺负人，二三十家电影院连一张好片子都没有，日子怎么过去！啊啊。
指标：{"output_metrics": {"char_count": 34, "cjk_char_count": 30, "sentence_count": 2, "mean_sentence_length": 15.0, "sentence_length_std": 13.0, "punctuation_per_1000": 133.33, "particle_per_1000": 166.67, "modern_particle_per_1000": 66.67, "classical_particle_per_1000": 0.0, "four_char_per_1000": 200.0, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 34, "cjk_char_count": 30, "sentence_count": 2, "mean_sentence_length": 15.0, "sentence_length_std": 13.0, "punctuation_per_1000": 133.33, "particle_per_1000": 166.67, "modern_particle_per_1000": 66.67, "classical_particle_per_1000": 0.0, "four_char_per_1000": 200.0, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "modern_particle_density_high", "message": "现代虚词密度偏高，可能残留普通中文/翻译腔。", "count": 66.67, "examples": []}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-014", "trigger": "什", "expected_evidence": "

## 案例 6 / {'work': '【第柒卷】知心交心', 'chapter': '第［132］封 诚意', 'page': '1', 'segment_id': 'seg_e71517d1aa5d4eecb3a1dfcd834f0827', 'chunk_index': 0}
- 输入：永远爱你，尽管你那样不好。
- 参考译文：永远爱你，尽管你那样不好。
### plain / local-rule-normalizer-v1 / pack=0.1.0
永远爱你，尽管你那样不好。
指标：{"output_metrics": {"char_count": 13, "cjk_char_count": 11, "sentence_count": 1, "mean_sentence_length": 11.0, "sentence_length_std": 0.0, "punctuation_per_1000": 181.82, "particle_per_1000": 90.91, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 0.0, "four_char_per_1000": 181.82, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 13, "cjk_char_count": 11, "sentence_count": 1, "mean_sentence_length": 11.0, "sentence_length_std": 0.0, "punctuation_per_1000": 181.82, "particle_per_1000": 90.91, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 0.0, "four_char_per_1000": 181.82, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [], "hit_count": 0, "miss_count": 0, "non_lexical_rules": 5, "note": "词形命中只是规则被使用的弱证据；未命中不等于风格失败，需结合人工评分。"}, "automated_score": 97.5, "automated_score_note": "仅为可复跑的辅助指标，不能替代人工盲评、规则回查
### bare / offline-agent-letters-direct-v1 / pack=0.1.0
永远爱你，尽管你那样不好。
指标：{"output_metrics": {"char_count": 13, "cjk_char_count": 11, "sentence_count": 1, "mean_sentence_length": 11.0, "sentence_length_std": 0.0, "punctuation_per_1000": 181.82, "particle_per_1000": 90.91, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 0.0, "four_char_per_1000": 181.82, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 13, "cjk_char_count": 11, "sentence_count": 1, "mean_sentence_length": 11.0, "sentence_length_std": 0.0, "punctuation_per_1000": 181.82, "particle_per_1000": 90.91, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 0.0, "four_char_per_1000": 181.82, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [], "hit_count": 0, "miss_count": 0, "non_lexical_rules": 5, "note": "词形命中只是规则被使用的弱证据；未命中不等于风格失败，需结合人工评分。"}, "automated_score": 97.5, "automated_score_note": "仅为可复跑的辅助指标，不能替代人工盲评、规则回查
### generic / offline-agent-letters-generic-v1 / pack=0.1.0
永远爱你，尽管你那样不好。
指标：{"output_metrics": {"char_count": 13, "cjk_char_count": 11, "sentence_count": 1, "mean_sentence_length": 11.0, "sentence_length_std": 0.0, "punctuation_per_1000": 181.82, "particle_per_1000": 90.91, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 0.0, "four_char_per_1000": 181.82, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 13, "cjk_char_count": 11, "sentence_count": 1, "mean_sentence_length": 11.0, "sentence_length_std": 0.0, "punctuation_per_1000": 181.82, "particle_per_1000": 90.91, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 0.0, "four_char_per_1000": 181.82, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [], "hit_count": 0, "miss_count": 0, "non_lexical_rules": 5, "note": "词形命中只是规则被使用的弱证据；未命中不等于风格失败，需结合人工评分。"}, "automated_score": 97.5, "automated_score_note": "仅为可复跑的辅助指标，不能替代人工盲评、规则回查
### pack / offline-agent-rule-v1 / pack=0.1.0
永远爱你，尽管你那样不好。
指标：{"output_metrics": {"char_count": 13, "cjk_char_count": 11, "sentence_count": 1, "mean_sentence_length": 11.0, "sentence_length_std": 0.0, "punctuation_per_1000": 181.82, "particle_per_1000": 90.91, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 0.0, "four_char_per_1000": 181.82, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 13, "cjk_char_count": 11, "sentence_count": 1, "mean_sentence_length": 11.0, "sentence_length_std": 0.0, "punctuation_per_1000": 181.82, "particle_per_1000": 90.91, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 0.0, "four_char_per_1000": 181.82, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [], "hit_count": 0, "miss_count": 0, "non_lexical_rules": 5, "note": "词形命中只是规则被使用的弱证据；未命中不等于风格失败，需结合人工评分。"}, "automated_score": 97.5, "automated_score_note": "仅为可复跑的辅助指标，不能替代人工盲评、规则回查

# 失败案例
[
  {
    "case_index": 2,
    "locator": {
      "work": "【第柒卷】知心交心",
      "chapter": "第［132］封 诚意",
      "page": "1",
      "segment_id": "seg_0fdf0d0947204a008c0bb7bb1ac7e573",
      "chunk_index": 0
    },
    "output_id": "out_bb95928c9f8745c6afe9c45a7b9fb7b1",
    "reasons": [
      "命中机械古雅/翻译腔等反面模式。",
      "多条规则词形证据未命中（4），需人工判断是否为合理变化。"
    ],
    "input_excerpt": "顶不好的就是那种说着不确定的话的人，今天任小鬼说“或许”来看我，你想我能欢迎他吗？既不决定，对我说什么，自然啦我不能出去，因为一出去他来了，那是我的不好；但是不出去他不来，他倒不负责任，还有比这种更不公平的事吗？你也哄过我不少次了。其实你决不会来看我的，何必说那种来看你不来看你的话呢。不给人希望也不给人失望，这是fair play (1) ，给了人希望再叫人失望，这不是明明作弄人？总之是太少诚意，今后我先预答你一句：“我永不愿你来看我”，这样可以免得你找寻别的理由。",
    "reference_excerpt": "顶不好的就是那种说着不确定的话的人，今天任小鬼说“或许”来看我，你想我能欢迎他吗？既不决定，对我说什么，自然啦我不能出去，因为一出去他来了，那是我的不好；然而不出去他不来，他却不负责任，还有比这种更不公平的事吗？你也哄过我不少次了。其实你决不会来看我的，何必说那种来看你不来看你的话呢。不给人希望也不给人失望，这是fair play (1) ，给了人希望再叫人失望，这不是明明作弄人？总之是太少诚意，今后我先预答你一句：“我永不愿你来看我”，这样可以免得你找寻别的理由。",
    "output_excerpt": "顶不好的便是那种说着不确定的话的人，今天任小鬼说“或许”来看我，你想我能欢迎他吗？既不决定，对我说什么，自然啦我不能出去，因为一出去他来了，那是我的不好；然而不出去他不来，他却不负责任，还有比这种更不公平的事吗？你也哄过我不少次了。其实你决不会来看我的，何必说那种来看你不来看你的话呢。不给人希望也不给人失望，这是fair play (1) ，给了人希望再叫人失望，这不是明明作弄人？总之是太少诚意，今后我先预答你一句：“我永不愿你来看我”，这样可以免得你找寻别的理由。",
    "retrieved_rule_ids": [
      "R-ALIGN-002",
      "R-SCENE-DIALOGUE",
      "R-ALIGN-004",
      "R-ALIGN-001",
      "R-ALIGN-003"
    ],
    "retrieved_exemplar_ids": [
      "ex_d09b547298634d248dee7a00ddee82ff",
      "ex_3157825dd0764160bd6903767517423c",
      "ex_6e34fd83cab74e009d9da70ec51c620d",
      "ex_8cae7d1df6c240a2ae236bc2257e3857",
      "ex_aa156236d1874086b331e15245c1fcde"
    ]
  },
  {
    "case_index": 3,
    "locator": {
      "work": "【第柒卷】知心交心",
      "chapter": "第［132］封 诚意",
      "page": "1",
      "segment_id": "seg_98ac85c0c5fc4b2381ed21be37263409",
      "chunk_index": 0
    },
    "output_id": "out_7612606e90f7425fb415bd10af94b55d",
    "reasons": [
      "命中机械古雅/翻译腔等反面模式。"
    ],
    "input_excerpt": "脸孔实在不像人，我也实实在在怕得看见人，让大家忘了我，我也忘了大家吧，讨厌的还要回到家里去。只有寂寞最自由。",
    "reference_excerpt": "脸孔简直不像人，我也实实在在怕得看见人，让大家忘了我，我也忘了大家吧，讨厌的还要回到家里去。只有寂寞最自由。",
    "output_excerpt": "脸孔简直不像人，我也实简直在怕得看见人，让大家忘了我，我也忘了大家吧，讨厌的还要回到家里去。只有寂寞最自由。",
    "retrieved_rule_ids": [
      "R-ALIGN-003",
      "R-ALIGN-001",
      "R-ALIGN-002",
      "R-SCENE-DIALOGUE",
      "R-ALIGN-004"
    ],
    "retrieved_exemplar_ids": [
      "ex_f3a4f0ee0e034e189b896a4469b348c5",
      "ex_f12ecbeac8ed4a4aa43400a9eeb51a42",
      "ex_8889b7c1e5cd43ce8b6f47a6b3fd56ee",
      "ex_b1a9779bfc13437484f2638948bf771b",
      "ex_aa156236d1874086b331e15245c1fcde"
    ]
  },
  {
    "case_index": 5,
    "locator": {
      "work": "【第柒卷】知心交心",
      "chapter": "第［132］封 诚意",
      "page": "1",
      "segment_id": "seg_6bf6e5f39a4e47878ebda4f7e3319913",
      "chunk_index": 0
    },
    "output_id": "out_8bfe53257d5248e386b46fa631054678",
    "reasons": [
      "命中机械古雅/翻译腔等反面模式。"
    ],
    "input_excerpt": "什么都欺负人，二三十家电影院连一张好片子都没有，日子怎么过去！啊啊。",
    "reference_excerpt": "什么都欺负人，二三十家电影院连一张好片子都没有，日子怎么过去！啊啊。",
    "output_excerpt": "什么都欺负人，二三十家电影院连一张好片子都没有，日子怎么过去！啊啊。",
    "retrieved_rule_ids": [
      "R-ALIGN-001",
      "R-ALIGN-003",
      "R-ALIGN-002",
      "R-SCENE-DIALOGUE",
      "R-ALIGN-004"
    ],
    "retrieved_exemplar_ids": [
      "ex_21f8b63d5a49458fbc3f6b28d74bb7ee",
      "ex_3157825dd0764160bd6903767517423c",
      "ex_f3a4f0ee0e034e189b896a4469b348c5",
      "ex_8053952a43b1406cadb01551e9adf4ce",
      "ex_e4072d540e7140ce991b76eaceb47fc3"
    ]
  }
]