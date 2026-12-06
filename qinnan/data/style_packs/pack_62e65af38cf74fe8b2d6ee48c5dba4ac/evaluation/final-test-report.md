# 最终测试报告

{
  "kind": "final_test",
  "split": "test",
  "case_count": 6,
  "arm_stats": {
    "plain": {
      "case_count": 6,
      "successful_count": 6,
      "error_count": 0,
      "mean_automated_score": 90.62,
      "mean_marker_cosine_to_reference": 0.831,
      "mean_char_bigram_f1": 0.991,
      "mean_content_retention": 1.0,
      "mean_forbidden_hits": 0.167,
      "mean_length_ratio": 1.0,
      "rule_evidence_hits": 1,
      "rule_evidence_misses": 7,
      "models": [
        "local-rule-normalizer-v1"
      ],
      "pack_versions": [
        "0.2.0"
      ],
      "top_retrieved_rules": {},
      "retrieved_exemplar_count": 0
    },
    "bare": {
      "case_count": 6,
      "successful_count": 6,
      "error_count": 0,
      "mean_automated_score": 89.572,
      "mean_marker_cosine_to_reference": 0.831,
      "mean_char_bigram_f1": 0.944,
      "mean_content_retention": 1.0,
      "mean_forbidden_hits": 0.167,
      "mean_length_ratio": 1.0,
      "rule_evidence_hits": 2,
      "rule_evidence_misses": 6,
      "models": [
        "offline-agent-zhutrans-direct-v1"
      ],
      "pack_versions": [
        "0.2.0"
      ],
      "top_retrieved_rules": {},
      "retrieved_exemplar_count": 0
    },
    "generic": {
      "case_count": 6,
      "successful_count": 6,
      "error_count": 0,
      "mean_automated_score": 89.708,
      "mean_marker_cosine_to_reference": 0.833,
      "mean_char_bigram_f1": 0.948,
      "mean_content_retention": 1.0,
      "mean_forbidden_hits": 0.167,
      "mean_length_ratio": 1.0,
      "rule_evidence_hits": 3,
      "rule_evidence_misses": 5,
      "models": [
        "offline-agent-zhutrans-generic-v1"
      ],
      "pack_versions": [
        "0.2.0"
      ],
      "top_retrieved_rules": {},
      "retrieved_exemplar_count": 0
    },
    "pack": {
      "case_count": 6,
      "successful_count": 6,
      "error_count": 0,
      "mean_automated_score": 90.762,
      "mean_marker_cosine_to_reference": 0.832,
      "mean_char_bigram_f1": 0.996,
      "mean_content_retention": 1.0,
      "mean_forbidden_hits": 0.167,
      "mean_length_ratio": 1.0,
      "rule_evidence_hits": 4,
      "rule_evidence_misses": 4,
      "models": [
        "offline-agent-rule-v1"
      ],
      "pack_versions": [
        "0.2.0"
      ],
      "top_retrieved_rules": {
        "R-ALIGN-002": 6,
        "R-ALIGN-001": 6,
        "R-ALIGN-003": 6,
        "R-ALIGN-004": 6,
        "R-ALIGN-006": 6,
        "R-SCENE-DIALOGUE": 3,
        "R-ALIGN-008": 3
      },
      "retrieved_exemplar_count": 22
    }
  },
  "deltas": {
    "pack_minus_plain": 0.142,
    "pack_minus_bare": 1.19,
    "pack_minus_generic": 1.054
  },
  "failure_case_count": 1,
  "isolation": {
    "checked_segments": 1346,
    "exemplar_count": 80,
    "rule_count": 20,
    "exemplar_leaks": [],
    "rule_leaks": []
  },
  "evaluation_model_configured": false,
  "independent_session": "所有生成/评价请求均为无共享聊天历史的独立 API 调用；可另配评价模型。",
  "human_blind_review_required": true,
  "auto_metrics_note": "自动指标仅用于辅助筛查，不能作为唯一评估或发布依据；必须保留人工盲评与失败案例复核。",
  "test_set_reuse_warning": "最终测试集原则上只在风格包冻结后运行一次。若查看结果后再改规则/参数，同一测试成绩不能再称为未见数据泛化结果。",
  "test_used_for_tuning": false,
  "pack_id": "pack_a1872dc51b4f40b996f8546523f233a8",
  "pack_version": "0.2.0",
  "component_hash": "7683c4a8ba9ddeb98c382756450721f639c9ba19157f1abaf4f1a88563cf41a7",
  "run_id": "eval_2d7cc2b5e8d7459fa245fa49c34821bf",
  "generated_at": "2026-11-20T14:50:50+00:00"
}

## 案例 1 / {'work': '一 暴风雨', 'chapter': '一 暴风雨', 'page': '1', 'segment_id': 'seg_04eb83121209406987e648a008cd7751', 'chunk_index': 0}
- 输入：莎氏在完成他的最后一本悲剧杰作《英雄叛国记》(Coriolanus)后，差不多已经殚尽他的毕生的精力，他的晚期只写了一本幻想剧《暴风雨》，两本传奇剧《冬天的故事》和《还璧记》(Cymbeline)，它们共通的特色，就是有一段悲欢离合的情节，而最后以复和宽恕，和团圆作为结束，正像一个老翁在阅历人世沧桑之后，时间的磨练已经使他失去原来愤世嫉俗的不平的气，而对一切抱着宽容的态度。这里我们选取《暴风雨》和《冬天的故事》二剧，代表作者晚期的作风。
- 参考译文：莎氏在完成他的最后一本悲剧杰作《英雄叛国记》(Coriolanus)后，差不多已经殚尽他的毕生的精力，他的晚期只写了一本幻想剧《暴风雨》，两本传奇剧《冬天的故事》和《还璧记》(Cymbeline)，它们共通的特色，就是有一段悲欢离合的情节，而最后以复和宽恕，和团圆作为结束，正像一个老翁在阅历人世沧桑之后，时间的磨练已经使他失去原来愤世嫉俗的不平之气，而对一切抱着宽容的态度。这里我们选取《暴风雨》和《冬天的故事》二剧，代表作者晚期的作风。
### plain / local-rule-normalizer-v1 / pack=0.2.0
莎氏在完成他的最后一本悲剧杰作《英雄叛国记》(Coriolanus)后，差不多已经殚尽他的毕生的精力，他的晚期只写了一本幻想剧《暴风雨》，两本传奇剧《冬天的故事》和《还璧记》(Cymbeline)，它们共通的特色，就是有一段悲欢离合的情节，而最后以复和宽恕，和团圆作为结束，正像一个老翁在阅历人世沧桑之后，时间的磨练已经使他失去原来愤世嫉俗的不平的气，而对一切抱着宽容的态度。这里我们选取《暴风雨》和《冬天的故事》二剧，代表作者晚期的作风。
指标：{"output_metrics": {"char_count": 220, "cjk_char_count": 172, "sentence_count": 2, "mean_sentence_length": 86.0, "sentence_length_std": 60.0, "punctuation_per_1000": 168.6, "particle_per_1000": 226.74, "modern_particle_per_1000": 87.21, "classical_particle_per_1000": 17.44, "four_char_per_1000": 191.86, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 220, "cjk_char_count": 172, "sentence_count": 2, "mean_sentence_length": 86.0, "sentence_length_std": 60.0, "punctuation_per_1000": 168.6, "particle_per_1000": 226.74, "modern_particle_per_1000": 81.4, "classical_particle_per_1000": 23.26, "four_char_per_1000": 191.86, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9883, "recall": 0.9883, "f1": 0.9883}, "marker_cosine_to_reference": 0.9967, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-002", "trigger": "的", "evidence": "之"}], "evidence_misses": [{"rule_code": "R-ALIGN-006", "trigger": "就", "expected_evidence": "便", "source": "一 如汤沃雪 1", "no
### bare / offline-agent-zhutrans-direct-v1 / pack=0.2.0
莎氏在完成他的最后一本悲剧杰作《英雄叛国记》(Coriolanus)后，差不多已经殚尽他的毕生的精力，他的晚期只写了一本幻想剧《暴风雨》，两本传奇剧《冬天的故事》和《还璧记》(Cymbeline)，它们共通的特色，就是有一段悲欢离合的情节，而最后以复和宽恕，和团圆作为结束，正像一个老翁在阅历人世沧桑之后，时间的磨练已经使他失去原来愤世嫉俗的不平的气，而对一切抱着宽容的态度。这里我们选取《暴风雨》和《冬天的故事》二剧，代表作者晚期的作风。
指标：{"output_metrics": {"char_count": 220, "cjk_char_count": 172, "sentence_count": 2, "mean_sentence_length": 86.0, "sentence_length_std": 60.0, "punctuation_per_1000": 168.6, "particle_per_1000": 226.74, "modern_particle_per_1000": 87.21, "classical_particle_per_1000": 17.44, "four_char_per_1000": 191.86, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 220, "cjk_char_count": 172, "sentence_count": 2, "mean_sentence_length": 86.0, "sentence_length_std": 60.0, "punctuation_per_1000": 168.6, "particle_per_1000": 226.74, "modern_particle_per_1000": 81.4, "classical_particle_per_1000": 23.26, "four_char_per_1000": 191.86, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9883, "recall": 0.9883, "f1": 0.9883}, "marker_cosine_to_reference": 0.9967, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-002", "trigger": "的", "evidence": "之"}], "evidence_misses": [{"rule_code": "R-ALIGN-006", "trigger": "就", "expected_evidence": "便", "source": "一 如汤沃雪 1", "no
### generic / offline-agent-zhutrans-generic-v1 / pack=0.2.0
莎氏在完成他的最后一本悲剧杰作《英雄叛国记》(Coriolanus)后，差不多已经殚尽他的毕生的精力，他的晚期只写了一本幻想剧《暴风雨》，两本传奇剧《冬天的故事》和《还璧记》(Cymbeline)，它们共通的特色，就是有一段悲欢离合的情节，而最后以复和宽恕，和团圆作为结束，正像一个老翁在阅历人世沧桑之后，时间的磨练已经使他失去原来愤世嫉俗的不平的气，而对一切抱着宽容的态度。这里我们选取《暴风雨》和《冬天的故事》二剧，代表作者晚期的作风。
指标：{"output_metrics": {"char_count": 220, "cjk_char_count": 172, "sentence_count": 2, "mean_sentence_length": 86.0, "sentence_length_std": 60.0, "punctuation_per_1000": 168.6, "particle_per_1000": 226.74, "modern_particle_per_1000": 87.21, "classical_particle_per_1000": 17.44, "four_char_per_1000": 191.86, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 220, "cjk_char_count": 172, "sentence_count": 2, "mean_sentence_length": 86.0, "sentence_length_std": 60.0, "punctuation_per_1000": 168.6, "particle_per_1000": 226.74, "modern_particle_per_1000": 81.4, "classical_particle_per_1000": 23.26, "four_char_per_1000": 191.86, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9883, "recall": 0.9883, "f1": 0.9883}, "marker_cosine_to_reference": 0.9967, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-002", "trigger": "的", "evidence": "之"}], "evidence_misses": [{"rule_code": "R-ALIGN-006", "trigger": "就", "expected_evidence": "便", "source": "一 如汤沃雪 1", "no
### pack / offline-agent-rule-v1 / pack=0.2.0
莎氏在完成他的最后一本悲剧杰作《英雄叛国记》(Coriolanus)后，差不多已经殚尽他的毕生的精力，他的晚期只写了一本幻想剧《暴风雨》，两本传奇剧《冬天的故事》和《还璧记》(Cymbeline)，它们共通的特色，便是有一段悲欢离合的情节，而最后以复和宽恕，和团圆作为结束，正像一个老翁在阅历人世沧桑之后，时间的磨练已经使他失去原来愤世嫉俗的不平的气，而对一切抱着宽容的态度。这里我们选取《暴风雨》和《冬天的故事》二剧，代表作者晚期的作风。
指标：{"output_metrics": {"char_count": 220, "cjk_char_count": 172, "sentence_count": 2, "mean_sentence_length": 86.0, "sentence_length_std": 60.0, "punctuation_per_1000": 168.6, "particle_per_1000": 220.93, "modern_particle_per_1000": 87.21, "classical_particle_per_1000": 17.44, "four_char_per_1000": 191.86, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 220, "cjk_char_count": 172, "sentence_count": 2, "mean_sentence_length": 86.0, "sentence_length_std": 60.0, "punctuation_per_1000": 168.6, "particle_per_1000": 226.74, "modern_particle_per_1000": 81.4, "classical_particle_per_1000": 23.26, "four_char_per_1000": 191.86, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9766, "recall": 0.9766, "f1": 0.9766}, "marker_cosine_to_reference": 0.9942, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-002", "trigger": "的", "evidence": "之"}, {"rule_code": "R-ALIGN-006", "trigger": "就", "evidence": "便"}], "evidence_misses": [], "hit_count": 2, "miss_count": 

## 案例 2 / {'work': '一 暴风雨', 'chapter': '一 暴风雨', 'page': '1', 'segment_id': 'seg_445b43969aab4181abfa1ba145a722b2', 'chunk_index': 0}
- 输入：从热情的仲夏夜的幽梦，到感伤怀旧的负曝闲谈，这不但显示了莎氏整个创作生活过程，也恰恰反映了人生的全面。我们的诗人虽然辍笔了，可是密兰达与茀迪南、珀娣妲与茀洛利泽的身上，我们倒可以看出他把新生的希望完全寄托与这些下一代的青年男女。我们的诗人老了，但是他永远是年青的。
- 参考译文：从热情的仲夏夜的幽梦，到感伤怀旧的负曝闲谈，这不但显示了莎氏整个创作生活过程，也恰恰反映了人生的全面。我们的诗人虽然辍笔了，可是密兰达与茀迪南、珀娣妲与茀洛利泽的身上，我们却可以看出他把新生的希望完全寄托与这些下一代的青年男女。我们的诗人老了，然而他永远是年青的。
### plain / local-rule-normalizer-v1 / pack=0.2.0
从热情的仲夏夜的幽梦，到感伤怀旧的负曝闲谈，这不但显示了莎氏整个创作生活过程，也恰恰反映了人生的全面。我们的诗人虽然辍笔了，可是密兰达与茀迪南、珀娣妲与茀洛利泽的身上，我们倒可以看出他把新生的希望完全寄托与这些下一代的青年男女。我们的诗人老了，但是他永远是年青的。
指标：{"output_metrics": {"char_count": 132, "cjk_char_count": 122, "sentence_count": 3, "mean_sentence_length": 40.67, "sentence_length_std": 18.12, "punctuation_per_1000": 81.97, "particle_per_1000": 254.1, "modern_particle_per_1000": 139.34, "classical_particle_per_1000": 16.39, "four_char_per_1000": 213.11, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 132, "cjk_char_count": 122, "sentence_count": 3, "mean_sentence_length": 40.67, "sentence_length_std": 18.12, "punctuation_per_1000": 81.97, "particle_per_1000": 245.9, "modern_particle_per_1000": 139.34, "classical_particle_per_1000": 16.39, "four_char_per_1000": 213.11, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9587, "recall": 0.9587, "f1": 0.9587}, "marker_cosine_to_reference": 0.9903, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "modern_particle_density_high", "message": "现代虚词密度偏高，可能残留普通中文/翻译腔。", "count": 139.34, "examples": []}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-001", "trigger": "倒
### bare / offline-agent-zhutrans-direct-v1 / pack=0.2.0
从热情的仲夏夜的幽梦，到感伤怀旧的负曝闲谈，这不但显示了莎氏整个创作生活过程，也恰恰反映了人生的全面。我们的诗人虽然辍笔了，可是密兰达与茀迪南、珀娣妲与茀洛利泽的身上，我们倒可以看出他把新生的希望完全寄托与这些下一代的青年男女。我们的诗人老了，但是他永远是年青的。
指标：{"output_metrics": {"char_count": 132, "cjk_char_count": 122, "sentence_count": 3, "mean_sentence_length": 40.67, "sentence_length_std": 18.12, "punctuation_per_1000": 81.97, "particle_per_1000": 254.1, "modern_particle_per_1000": 139.34, "classical_particle_per_1000": 16.39, "four_char_per_1000": 213.11, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 132, "cjk_char_count": 122, "sentence_count": 3, "mean_sentence_length": 40.67, "sentence_length_std": 18.12, "punctuation_per_1000": 81.97, "particle_per_1000": 245.9, "modern_particle_per_1000": 139.34, "classical_particle_per_1000": 16.39, "four_char_per_1000": 213.11, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9587, "recall": 0.9587, "f1": 0.9587}, "marker_cosine_to_reference": 0.9903, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "modern_particle_density_high", "message": "现代虚词密度偏高，可能残留普通中文/翻译腔。", "count": 139.34, "examples": []}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-001", "trigger": "倒
### generic / offline-agent-zhutrans-generic-v1 / pack=0.2.0
从热情的仲夏夜的幽梦，到感伤怀旧的负曝闲谈，这不但显示了莎氏整个创作生活过程，也恰恰反映了人生的全面。我们的诗人虽然辍笔了，可是密兰达与茀迪南、珀娣妲与茀洛利泽的身上，我们倒可以看出他把新生的希望完全寄托与这些下一代的青年男女。我们的诗人老了，然而他永远是年青的。
指标：{"output_metrics": {"char_count": 132, "cjk_char_count": 122, "sentence_count": 3, "mean_sentence_length": 40.67, "sentence_length_std": 18.12, "punctuation_per_1000": 81.97, "particle_per_1000": 245.9, "modern_particle_per_1000": 139.34, "classical_particle_per_1000": 16.39, "four_char_per_1000": 213.11, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 132, "cjk_char_count": 122, "sentence_count": 3, "mean_sentence_length": 40.67, "sentence_length_std": 18.12, "punctuation_per_1000": 81.97, "particle_per_1000": 245.9, "modern_particle_per_1000": 139.34, "classical_particle_per_1000": 16.39, "four_char_per_1000": 213.11, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9835, "recall": 0.9835, "f1": 0.9835}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "modern_particle_density_high", "message": "现代虚词密度偏高，可能残留普通中文/翻译腔。", "count": 139.34, "examples": []}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-010", "trigger": "但是", "evidence": "然而"}], "e
### pack / offline-agent-rule-v1 / pack=0.2.0
从热情的仲夏夜的幽梦，到感伤怀旧的负曝闲谈，这不但显示了莎氏整个创作生活过程，也恰恰反映了人生的全面。我们的诗人虽然辍笔了，可是密兰达与茀迪南、珀娣妲与茀洛利泽的身上，我们却可以看出他把新生的希望完全寄托与这些下一代的青年男女。我们的诗人老了，然而他永远是年青的。
指标：{"output_metrics": {"char_count": 132, "cjk_char_count": 122, "sentence_count": 3, "mean_sentence_length": 40.67, "sentence_length_std": 18.12, "punctuation_per_1000": 81.97, "particle_per_1000": 245.9, "modern_particle_per_1000": 139.34, "classical_particle_per_1000": 16.39, "four_char_per_1000": 213.11, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 132, "cjk_char_count": 122, "sentence_count": 3, "mean_sentence_length": 40.67, "sentence_length_std": 18.12, "punctuation_per_1000": 81.97, "particle_per_1000": 245.9, "modern_particle_per_1000": 139.34, "classical_particle_per_1000": 16.39, "four_char_per_1000": 213.11, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "modern_particle_density_high", "message": "现代虚词密度偏高，可能残留普通中文/翻译腔。", "count": 139.34, "examples": []}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-001", "trigger": "倒", "evidence": "却"}, {"rule_code": 

## 案例 3 / {'work': '一 暴风雨', 'chapter': '一 暴风雨', 'page': '1', 'segment_id': 'seg_93701891c172450b856b72a75ef683d4', 'chunk_index': 0}
- 输入：其他侍候普洛士丕罗的精灵们
- 参考译文：其他侍候普洛士丕罗的精灵们
### plain / local-rule-normalizer-v1 / pack=0.2.0
其他侍候普洛士丕罗的精灵们
指标：{"output_metrics": {"char_count": 13, "cjk_char_count": 13, "sentence_count": 1, "mean_sentence_length": 13.0, "sentence_length_std": 0.0, "punctuation_per_1000": 0.0, "particle_per_1000": 307.69, "modern_particle_per_1000": 76.92, "classical_particle_per_1000": 76.92, "four_char_per_1000": 230.77, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 13, "cjk_char_count": 13, "sentence_count": 1, "mean_sentence_length": 13.0, "sentence_length_std": 0.0, "punctuation_per_1000": 0.0, "particle_per_1000": 307.69, "modern_particle_per_1000": 76.92, "classical_particle_per_1000": 76.92, "four_char_per_1000": 230.77, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-002", "trigger": "的", "expected_evidence": "之", "source": "二 晚安，睡睡吧 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "miss_count": 
### bare / offline-agent-zhutrans-direct-v1 / pack=0.2.0
其他侍候普洛士丕罗的精灵们
指标：{"output_metrics": {"char_count": 13, "cjk_char_count": 13, "sentence_count": 1, "mean_sentence_length": 13.0, "sentence_length_std": 0.0, "punctuation_per_1000": 0.0, "particle_per_1000": 307.69, "modern_particle_per_1000": 76.92, "classical_particle_per_1000": 76.92, "four_char_per_1000": 230.77, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 13, "cjk_char_count": 13, "sentence_count": 1, "mean_sentence_length": 13.0, "sentence_length_std": 0.0, "punctuation_per_1000": 0.0, "particle_per_1000": 307.69, "modern_particle_per_1000": 76.92, "classical_particle_per_1000": 76.92, "four_char_per_1000": 230.77, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-002", "trigger": "的", "expected_evidence": "之", "source": "二 晚安，睡睡吧 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "miss_count": 
### generic / offline-agent-zhutrans-generic-v1 / pack=0.2.0
其他侍候普洛士丕罗的精灵们
指标：{"output_metrics": {"char_count": 13, "cjk_char_count": 13, "sentence_count": 1, "mean_sentence_length": 13.0, "sentence_length_std": 0.0, "punctuation_per_1000": 0.0, "particle_per_1000": 307.69, "modern_particle_per_1000": 76.92, "classical_particle_per_1000": 76.92, "four_char_per_1000": 230.77, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 13, "cjk_char_count": 13, "sentence_count": 1, "mean_sentence_length": 13.0, "sentence_length_std": 0.0, "punctuation_per_1000": 0.0, "particle_per_1000": 307.69, "modern_particle_per_1000": 76.92, "classical_particle_per_1000": 76.92, "four_char_per_1000": 230.77, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-002", "trigger": "的", "expected_evidence": "之", "source": "二 晚安，睡睡吧 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "miss_count": 
### pack / offline-agent-rule-v1 / pack=0.2.0
其他侍候普洛士丕罗的精灵们
指标：{"output_metrics": {"char_count": 13, "cjk_char_count": 13, "sentence_count": 1, "mean_sentence_length": 13.0, "sentence_length_std": 0.0, "punctuation_per_1000": 0.0, "particle_per_1000": 307.69, "modern_particle_per_1000": 76.92, "classical_particle_per_1000": 76.92, "four_char_per_1000": 230.77, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 13, "cjk_char_count": 13, "sentence_count": 1, "mean_sentence_length": 13.0, "sentence_length_std": 0.0, "punctuation_per_1000": 0.0, "particle_per_1000": 307.69, "modern_particle_per_1000": 76.92, "classical_particle_per_1000": 76.92, "four_char_per_1000": 230.77, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-002", "trigger": "的", "expected_evidence": "之", "source": "二 晚安，睡睡吧 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "miss_count": 

## 案例 4 / {'work': '一 暴风雨', 'chapter': '一 暴风雨', 'page': '1', 'segment_id': 'seg_c12c33ec2cfd4a468321a6c1b3de287a', 'chunk_index': 0}
- 输入：第一场在海中的一只船上；暴风雨和雷电
- 参考译文：第一场在海中的一只船上；暴风雨和雷电
### plain / local-rule-normalizer-v1 / pack=0.2.0
第一场在海中的一只船上；暴风雨和雷电
指标：{"output_metrics": {"char_count": 18, "cjk_char_count": 17, "sentence_count": 2, "mean_sentence_length": 8.5, "sentence_length_std": 2.5, "punctuation_per_1000": 58.82, "particle_per_1000": 176.47, "modern_particle_per_1000": 58.82, "classical_particle_per_1000": 0.0, "four_char_per_1000": 176.47, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 18, "cjk_char_count": 17, "sentence_count": 2, "mean_sentence_length": 8.5, "sentence_length_std": 2.5, "punctuation_per_1000": 58.82, "particle_per_1000": 176.47, "modern_particle_per_1000": 58.82, "classical_particle_per_1000": 0.0, "four_char_per_1000": 176.47, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-002", "trigger": "的", "expected_evidence": "之", "source": "二 晚安，睡睡吧 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "miss_count": 1,
### bare / offline-agent-zhutrans-direct-v1 / pack=0.2.0
第一场在海中的一只船上；暴风雨和雷电
指标：{"output_metrics": {"char_count": 18, "cjk_char_count": 17, "sentence_count": 2, "mean_sentence_length": 8.5, "sentence_length_std": 2.5, "punctuation_per_1000": 58.82, "particle_per_1000": 176.47, "modern_particle_per_1000": 58.82, "classical_particle_per_1000": 0.0, "four_char_per_1000": 176.47, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 18, "cjk_char_count": 17, "sentence_count": 2, "mean_sentence_length": 8.5, "sentence_length_std": 2.5, "punctuation_per_1000": 58.82, "particle_per_1000": 176.47, "modern_particle_per_1000": 58.82, "classical_particle_per_1000": 0.0, "four_char_per_1000": 176.47, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-002", "trigger": "的", "expected_evidence": "之", "source": "二 晚安，睡睡吧 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "miss_count": 1,
### generic / offline-agent-zhutrans-generic-v1 / pack=0.2.0
第一场在海中的一只船上；暴风雨和雷电
指标：{"output_metrics": {"char_count": 18, "cjk_char_count": 17, "sentence_count": 2, "mean_sentence_length": 8.5, "sentence_length_std": 2.5, "punctuation_per_1000": 58.82, "particle_per_1000": 176.47, "modern_particle_per_1000": 58.82, "classical_particle_per_1000": 0.0, "four_char_per_1000": 176.47, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 18, "cjk_char_count": 17, "sentence_count": 2, "mean_sentence_length": 8.5, "sentence_length_std": 2.5, "punctuation_per_1000": 58.82, "particle_per_1000": 176.47, "modern_particle_per_1000": 58.82, "classical_particle_per_1000": 0.0, "four_char_per_1000": 176.47, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-002", "trigger": "的", "expected_evidence": "之", "source": "二 晚安，睡睡吧 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "miss_count": 1,
### pack / offline-agent-rule-v1 / pack=0.2.0
第一场在海中的一只船上；暴风雨和雷电
指标：{"output_metrics": {"char_count": 18, "cjk_char_count": 17, "sentence_count": 2, "mean_sentence_length": 8.5, "sentence_length_std": 2.5, "punctuation_per_1000": 58.82, "particle_per_1000": 176.47, "modern_particle_per_1000": 58.82, "classical_particle_per_1000": 0.0, "four_char_per_1000": 176.47, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 18, "cjk_char_count": 17, "sentence_count": 2, "mean_sentence_length": 8.5, "sentence_length_std": 2.5, "punctuation_per_1000": 58.82, "particle_per_1000": 176.47, "modern_particle_per_1000": 58.82, "classical_particle_per_1000": 0.0, "four_char_per_1000": 176.47, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-002", "trigger": "的", "expected_evidence": "之", "source": "二 晚安，睡睡吧 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "miss_count": 1,

## 案例 5 / {'work': '一 暴风雨', 'chapter': '一 暴风雨', 'page': '1', 'segment_id': 'seg_336bc2545fea48cf8a048d53a0b94f91', 'chunk_index': 0}
- 输入：【船长及水手头目上。
- 参考译文：【船长及水手头目上。
### plain / local-rule-normalizer-v1 / pack=0.2.0
【船长及水手头目上。
指标：{"output_metrics": {"char_count": 10, "cjk_char_count": 8, "sentence_count": 1, "mean_sentence_length": 8.0, "sentence_length_std": 0.0, "punctuation_per_1000": 250.0, "particle_per_1000": 0.0, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 0.0, "four_char_per_1000": 250.0, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 10, "cjk_char_count": 8, "sentence_count": 1, "mean_sentence_length": 8.0, "sentence_length_std": 0.0, "punctuation_per_1000": 250.0, "particle_per_1000": 0.0, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 0.0, "four_char_per_1000": 250.0, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [], "hit_count": 0, "miss_count": 0, "non_lexical_rules": 4, "note": "词形命中只是规则被使用的弱证据；未命中不等于风格失败，需结合人工评分。"}, "automated_score": 97.5, "automated_score_note": "仅为可复跑的辅助指标，不能替代人工盲评、规则回查和失败案例分析；分数不代
### bare / offline-agent-zhutrans-direct-v1 / pack=0.2.0
【船长及水手头目上。
指标：{"output_metrics": {"char_count": 10, "cjk_char_count": 8, "sentence_count": 1, "mean_sentence_length": 8.0, "sentence_length_std": 0.0, "punctuation_per_1000": 250.0, "particle_per_1000": 0.0, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 0.0, "four_char_per_1000": 250.0, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 10, "cjk_char_count": 8, "sentence_count": 1, "mean_sentence_length": 8.0, "sentence_length_std": 0.0, "punctuation_per_1000": 250.0, "particle_per_1000": 0.0, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 0.0, "four_char_per_1000": 250.0, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [], "hit_count": 0, "miss_count": 0, "non_lexical_rules": 4, "note": "词形命中只是规则被使用的弱证据；未命中不等于风格失败，需结合人工评分。"}, "automated_score": 97.5, "automated_score_note": "仅为可复跑的辅助指标，不能替代人工盲评、规则回查和失败案例分析；分数不代
### generic / offline-agent-zhutrans-generic-v1 / pack=0.2.0
【船长及水手头目上。
指标：{"output_metrics": {"char_count": 10, "cjk_char_count": 8, "sentence_count": 1, "mean_sentence_length": 8.0, "sentence_length_std": 0.0, "punctuation_per_1000": 250.0, "particle_per_1000": 0.0, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 0.0, "four_char_per_1000": 250.0, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 10, "cjk_char_count": 8, "sentence_count": 1, "mean_sentence_length": 8.0, "sentence_length_std": 0.0, "punctuation_per_1000": 250.0, "particle_per_1000": 0.0, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 0.0, "four_char_per_1000": 250.0, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [], "hit_count": 0, "miss_count": 0, "non_lexical_rules": 4, "note": "词形命中只是规则被使用的弱证据；未命中不等于风格失败，需结合人工评分。"}, "automated_score": 97.5, "automated_score_note": "仅为可复跑的辅助指标，不能替代人工盲评、规则回查和失败案例分析；分数不代
### pack / offline-agent-rule-v1 / pack=0.2.0
【船长及水手头目上。
指标：{"output_metrics": {"char_count": 10, "cjk_char_count": 8, "sentence_count": 1, "mean_sentence_length": 8.0, "sentence_length_std": 0.0, "punctuation_per_1000": 250.0, "particle_per_1000": 0.0, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 0.0, "four_char_per_1000": 250.0, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 10, "cjk_char_count": 8, "sentence_count": 1, "mean_sentence_length": 8.0, "sentence_length_std": 0.0, "punctuation_per_1000": 250.0, "particle_per_1000": 0.0, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 0.0, "four_char_per_1000": 250.0, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [], "hit_count": 0, "miss_count": 0, "non_lexical_rules": 4, "note": "词形命中只是规则被使用的弱证据；未命中不等于风格失败，需结合人工评分。"}, "automated_score": 97.5, "automated_score_note": "仅为可复跑的辅助指标，不能替代人工盲评、规则回查和失败案例分析；分数不代

## 案例 6 / {'work': '一 暴风雨', 'chapter': '一 暴风雨', 'page': '1', 'segment_id': 'seg_ffac2d5ca5574c73b7b9e21b7df84096', 'chunk_index': 0}
- 输入：头目有，船长。 什么事?
- 参考译文：头目有，船长。 什么事?
### plain / local-rule-normalizer-v1 / pack=0.2.0
头目有，船长。 什么事?
指标：{"output_metrics": {"char_count": 11, "cjk_char_count": 8, "sentence_count": 2, "mean_sentence_length": 4.0, "sentence_length_std": 1.0, "punctuation_per_1000": 375.0, "particle_per_1000": 0.0, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 0.0, "four_char_per_1000": 0.0, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 11, "cjk_char_count": 8, "sentence_count": 2, "mean_sentence_length": 4.0, "sentence_length_std": 1.0, "punctuation_per_1000": 375.0, "particle_per_1000": 0.0, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 0.0, "four_char_per_1000": 0.0, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 0.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-017", "trigger": "什", "expected_evidence": "甚", "source": "三 一个教师所说的故事 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "miss_count": 1, "non_lexical_r
### bare / offline-agent-zhutrans-direct-v1 / pack=0.2.0
头目有，船长。 甚么事?
指标：{"output_metrics": {"char_count": 11, "cjk_char_count": 8, "sentence_count": 2, "mean_sentence_length": 4.0, "sentence_length_std": 1.0, "punctuation_per_1000": 375.0, "particle_per_1000": 125.0, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 0.0, "four_char_per_1000": 0.0, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 11, "cjk_char_count": 8, "sentence_count": 2, "mean_sentence_length": 4.0, "sentence_length_std": 1.0, "punctuation_per_1000": 375.0, "particle_per_1000": 0.0, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 0.0, "four_char_per_1000": 0.0, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.7143, "recall": 0.7143, "f1": 0.7143}, "marker_cosine_to_reference": 0.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-017", "trigger": "什", "evidence": "甚"}], "evidence_misses": [], "hit_count": 1, "miss_count": 0, "non_lexical_rules": 4, "note": "词形命中只是规则被使用的弱证据；未命中不等于风格失败，需结合人工评分。"}, "automated_score":
### generic / offline-agent-zhutrans-generic-v1 / pack=0.2.0
头目有，船长。 甚么事?
指标：{"output_metrics": {"char_count": 11, "cjk_char_count": 8, "sentence_count": 2, "mean_sentence_length": 4.0, "sentence_length_std": 1.0, "punctuation_per_1000": 375.0, "particle_per_1000": 125.0, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 0.0, "four_char_per_1000": 0.0, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 11, "cjk_char_count": 8, "sentence_count": 2, "mean_sentence_length": 4.0, "sentence_length_std": 1.0, "punctuation_per_1000": 375.0, "particle_per_1000": 0.0, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 0.0, "four_char_per_1000": 0.0, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.7143, "recall": 0.7143, "f1": 0.7143}, "marker_cosine_to_reference": 0.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-017", "trigger": "什", "evidence": "甚"}], "evidence_misses": [], "hit_count": 1, "miss_count": 0, "non_lexical_rules": 4, "note": "词形命中只是规则被使用的弱证据；未命中不等于风格失败，需结合人工评分。"}, "automated_score":
### pack / offline-agent-rule-v1 / pack=0.2.0
头目有，船长。 什么事?
指标：{"output_metrics": {"char_count": 11, "cjk_char_count": 8, "sentence_count": 2, "mean_sentence_length": 4.0, "sentence_length_std": 1.0, "punctuation_per_1000": 375.0, "particle_per_1000": 0.0, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 0.0, "four_char_per_1000": 0.0, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 11, "cjk_char_count": 8, "sentence_count": 2, "mean_sentence_length": 4.0, "sentence_length_std": 1.0, "punctuation_per_1000": 375.0, "particle_per_1000": 0.0, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 0.0, "four_char_per_1000": 0.0, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 0.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-017", "trigger": "什", "expected_evidence": "甚", "source": "三 一个教师所说的故事 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "miss_count": 1, "non_lexical_r

# 失败案例
[
  {
    "case_index": 2,
    "locator": {
      "work": "一 暴风雨",
      "chapter": "一 暴风雨",
      "page": "1",
      "segment_id": "seg_445b43969aab4181abfa1ba145a722b2",
      "chunk_index": 0
    },
    "output_id": "out_f45a017e756648278898c9eafd39c462",
    "reasons": [
      "命中机械古雅/翻译腔等反面模式。"
    ],
    "input_excerpt": "从热情的仲夏夜的幽梦，到感伤怀旧的负曝闲谈，这不但显示了莎氏整个创作生活过程，也恰恰反映了人生的全面。我们的诗人虽然辍笔了，可是密兰达与茀迪南、珀娣妲与茀洛利泽的身上，我们倒可以看出他把新生的希望完全寄托与这些下一代的青年男女。我们的诗人老了，但是他永远是年青的。",
    "reference_excerpt": "从热情的仲夏夜的幽梦，到感伤怀旧的负曝闲谈，这不但显示了莎氏整个创作生活过程，也恰恰反映了人生的全面。我们的诗人虽然辍笔了，可是密兰达与茀迪南、珀娣妲与茀洛利泽的身上，我们却可以看出他把新生的希望完全寄托与这些下一代的青年男女。我们的诗人老了，然而他永远是年青的。",
    "output_excerpt": "从热情的仲夏夜的幽梦，到感伤怀旧的负曝闲谈，这不但显示了莎氏整个创作生活过程，也恰恰反映了人生的全面。我们的诗人虽然辍笔了，可是密兰达与茀迪南、珀娣妲与茀洛利泽的身上，我们却可以看出他把新生的希望完全寄托与这些下一代的青年男女。我们的诗人老了，然而他永远是年青的。",
    "retrieved_rule_ids": [
      "R-ALIGN-001",
      "R-ALIGN-002",
      "R-ALIGN-003",
      "R-ALIGN-004",
      "R-ALIGN-006",
      "R-ALIGN-008"
    ],
    "retrieved_exemplar_ids": [
      "ex_6f66bc6f943c442a9543318f0fe916c0",
      "ex_6d4c2764873d4150ae374894039cdf7a",
      "ex_02a193f3546f463a87a6a32dae110a55",
      "ex_568e986e91dc4bae85c795122eedf9d8",
      "ex_0f88853463504b31b43372ff573292cd"
    ]
  }
]