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
      "mean_automated_score": 72.062,
      "mean_marker_cosine_to_reference": 0.516,
      "mean_char_bigram_f1": 0.727,
      "mean_content_retention": 1.0,
      "mean_forbidden_hits": 0.5,
      "mean_length_ratio": 1.0,
      "rule_evidence_hits": 3,
      "rule_evidence_misses": 72,
      "models": [
        "local-rule-normalizer-v1"
      ],
      "pack_versions": [
        "0.4.0"
      ],
      "top_retrieved_rules": {},
      "retrieved_exemplar_count": 0
    },
    "bare": {
      "case_count": 6,
      "successful_count": 6,
      "error_count": 0,
      "mean_automated_score": 76.288,
      "mean_marker_cosine_to_reference": 0.585,
      "mean_char_bigram_f1": 0.838,
      "mean_content_retention": 1.0,
      "mean_forbidden_hits": 0.5,
      "mean_length_ratio": 0.988,
      "rule_evidence_hits": 23,
      "rule_evidence_misses": 52,
      "models": [
        "offline-agent-direct-v1"
      ],
      "pack_versions": [
        "0.4.0"
      ],
      "top_retrieved_rules": {},
      "retrieved_exemplar_count": 0
    },
    "generic": {
      "case_count": 6,
      "successful_count": 6,
      "error_count": 0,
      "mean_automated_score": 93.828,
      "mean_marker_cosine_to_reference": 0.987,
      "mean_char_bigram_f1": 0.854,
      "mean_content_retention": 1.0,
      "mean_forbidden_hits": 0.0,
      "mean_length_ratio": 0.993,
      "rule_evidence_hits": 23,
      "rule_evidence_misses": 52,
      "models": [
        "offline-agent-generic-v1"
      ],
      "pack_versions": [
        "0.4.0"
      ],
      "top_retrieved_rules": {},
      "retrieved_exemplar_count": 0
    },
    "pack": {
      "case_count": 6,
      "successful_count": 6,
      "error_count": 0,
      "mean_automated_score": 93.87,
      "mean_marker_cosine_to_reference": 0.97,
      "mean_char_bigram_f1": 0.88,
      "mean_content_retention": 1.0,
      "mean_forbidden_hits": 0.0,
      "mean_length_ratio": 0.987,
      "rule_evidence_hits": 42,
      "rule_evidence_misses": 33,
      "models": [
        "offline-agent-rule-v1"
      ],
      "pack_versions": [
        "0.4.0"
      ],
      "top_retrieved_rules": {
        "LIN-ALIGN-002": 5,
        "LIN-ALIGN-003": 5,
        "LIN-ALIGN-004": 5,
        "LIN-ALIGN-005": 5,
        "LIN-ALIGN-006": 5,
        "LIN-ALIGN-001": 3,
        "LIN-ALIGN-007": 2,
        "LIN-ALIGN-009": 1,
        "LIN-ALIGN-010": 1,
        "LIN-ALIGN-011": 1,
        "LIN-ALIGN-013": 1,
        "LIN-ALIGN-016": 1,
        "LIN-ALIGN-008": 1
      },
      "retrieved_exemplar_count": 19
    }
  },
  "deltas": {
    "pack_minus_plain": 21.808,
    "pack_minus_bare": 17.582,
    "pack_minus_generic": 0.042
  },
  "failure_case_count": 6,
  "isolation": {
    "checked_segments": 1340,
    "exemplar_count": 100,
    "rule_count": 88,
    "exemplar_leaks": [],
    "rule_leaks": []
  },
  "evaluation_model_configured": false,
  "independent_session": "所有生成/评价请求均为无共享聊天历史的独立 API 调用；可另配评价模型。",
  "human_blind_review_required": true,
  "auto_metrics_note": "自动指标仅用于辅助筛查，不能作为唯一评估或发布依据；必须保留人工盲评与失败案例复核。",
  "test_set_reuse_warning": "最终测试集原则上只在风格包冻结后运行一次。若查看结果后再改规则/参数，同一测试成绩不能再称为未见数据泛化结果。",
  "test_used_for_tuning": false,
  "pack_id": "pack_982f8ae9e9c84e959bc5a9f2d8667506",
  "pack_version": "0.4.0",
  "component_hash": "4cb57d5b83081c89c0c0914a28cdc32ddf7791a71329990c6afbca48374966c1",
  "run_id": "eval_11b6426e37c44af8a3603f0a4a2543be",
  "generated_at": "2026-11-20T11:08:02+00:00"
}

## 案例 1 / {'work': '神窝', 'chapter': '第一章', 'page': '1', 'segment_id': 'seg_5da1092d7433465b88d307907a69b53e', 'chunk_index': 0}
- 输入：（纽约附近丛山）之趺，有村舍一区。
中有人呼说：“白齐，你、锉白薯，备午膳。
”（于村舍前之）左方，松树的下，有美好的女子，其旁尤有壮美的男子，与的同坐。
这（女忽言说）：“白齐的为名，伧荒极了”。
男子攒眉言说：“这女貌既不飏，于是就（取这之）姓名，这尤不幸。
”美女姓克莫司，答说：“人既非佳，即名的丑劣，亦（有为什么）紧要，后这尚有为什么人偶这劣物，无论白齐可嗤，即更很于这者，而亦为什么害？这女一双对眼及其肌理的恶，尤
- 参考译文：（纽约附近丛山）之趺，有村舍一区。中有人呼曰：“白齐，汝、锉白薯，备午膳。”（于村舍前之）左方，松树之下，有美好之女子，其旁尤有壮美之男子，与之同坐。此（女忽言曰）：“白齐之为名，伧荒极矣”。男子攒眉言曰：“此女貌既不飏，乃（取此之）姓名，此尤不幸。”美女姓克莫司，答曰：“人既非佳，即名之丑劣，亦（有何）紧要，后此尚有何人偶此劣物，无论白齐可嗤，即更甚于此者，而亦何害？此女一双对眼及其肌理之恶，尤
### plain / local-rule-normalizer-v1 / pack=0.4.0
（纽约附近丛山）之趺，有村舍一区。
中有人呼说：“白齐，你、锉白薯，备午膳。
”（于村舍前之）左方，松树的下，有美好的女子，其旁尤有壮美的男子，与的同坐。
这（女忽言说）：“白齐的为名，伧荒极了”。
男子攒眉言说：“这女貌既不飏，于是就（取这之）姓名，这尤不幸。
”美女姓克莫司，答说：“人既非佳，即名的丑劣，亦（有为什么）紧要，后这尚有为什么人偶这劣物，无论白齐可嗤，即更很于这者，而亦为什么害？这女一双对眼及其肌理的恶，尤
指标：{"output_metrics": {"char_count": 208, "cjk_char_count": 162, "sentence_count": 7, "mean_sentence_length": 23.14, "sentence_length_std": 14.0, "punctuation_per_1000": 283.95, "particle_per_1000": 209.88, "modern_particle_per_1000": 49.38, "classical_particle_per_1000": 55.56, "four_char_per_1000": 172.84, "dialogue_ratio": 0.26}, "reference_metrics": {"char_count": 200, "cjk_char_count": 154, "sentence_count": 7, "mean_sentence_length": 22.0, "sentence_length_std": 12.13, "punctuation_per_1000": 298.7, "particle_per_1000": 155.84, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 103.9, "four_char_per_1000": 168.83, "dialogue_ratio": 0.25}, "char_bigram_f1": {"precision": 0.6335, "recall": 0.6667, "f1": 0.6497}, "marker_cosine_to_reference": 0.4394, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "translationese_long_de", "message": "“的”字链过长，可能有现代翻译腔", "count": 1, "examples": ["白齐，你、锉白薯，备午膳。\n”（于村舍前之）左方，松树的下，有美好的女子，其旁尤有壮美的男子，与的同坐。\n这（女忽言说）：“白齐的为"]}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code":
### bare / offline-agent-direct-v1 / pack=0.4.0
（纽约附近丛山）之趺，有村舍一区。
中有人呼曰：“白齐，你、锉白薯，备午膳。
”（于村舍前之）左方，松树的下，有美好的女子，其旁尤有壮美的男子，与的同坐。
此（女忽言曰）：“白齐的为名，伧荒极了”。
男子攒眉言曰：“此女貌既不飏，遂（取此之）姓名，此尤不幸。
”美女姓克莫司，答曰：“人既非佳，即名的丑劣，亦（有何）紧要，后此尚有何人偶此劣物，无论白齐可嗤，即更甚于此者，而亦何害？此女一双对眼及其肌理的恶，尤
指标：{"output_metrics": {"char_count": 200, "cjk_char_count": 154, "sentence_count": 7, "mean_sentence_length": 22.0, "sentence_length_std": 12.13, "punctuation_per_1000": 298.7, "particle_per_1000": 155.84, "modern_particle_per_1000": 51.95, "classical_particle_per_1000": 51.95, "four_char_per_1000": 168.83, "dialogue_ratio": 0.26}, "reference_metrics": {"char_count": 200, "cjk_char_count": 154, "sentence_count": 7, "mean_sentence_length": 22.0, "sentence_length_std": 12.13, "punctuation_per_1000": 298.7, "particle_per_1000": 155.84, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 103.9, "four_char_per_1000": 168.83, "dialogue_ratio": 0.25}, "char_bigram_f1": {"precision": 0.8693, "recall": 0.8693, "f1": 0.8693}, "marker_cosine_to_reference": 0.6128, "length_ratio_to_input": 0.962, "forbidden_hits": [{"code": "translationese_long_de", "message": "“的”字链过长，可能有现代翻译腔", "count": 1, "examples": ["白齐，你、锉白薯，备午膳。\n”（于村舍前之）左方，松树的下，有美好的女子，其旁尤有壮美的男子，与的同坐。\n此（女忽言曰）：“白齐的为"]}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code"
### generic / offline-agent-generic-v1 / pack=0.4.0
（纽约附近丛山）之趺，有村舍一区。
中有人呼言：“白齐，你、锉白薯，备午膳。
”（于村舍前之）左方，松树之下，有美好之女子，其旁尤有壮美之男子，与之同坐。
斯（女忽言言）：“白齐之为名，伧荒极矣”。
男子攒眉言言：“斯女貌既不飏，遂（取斯之）姓名，斯尤不幸。
”美女姓克莫司，答言：“人既非佳，即名之丑劣，亦（有为何）紧要，后斯尚有为何人偶斯劣物，无论白齐可嗤，即更颇于斯者，而亦为何害？斯女一双对眼及其肌理之恶，尤
指标：{"output_metrics": {"char_count": 203, "cjk_char_count": 157, "sentence_count": 7, "mean_sentence_length": 22.43, "sentence_length_std": 13.06, "punctuation_per_1000": 292.99, "particle_per_1000": 165.61, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 101.91, "four_char_per_1000": 165.61, "dialogue_ratio": 0.256}, "reference_metrics": {"char_count": 200, "cjk_char_count": 154, "sentence_count": 7, "mean_sentence_length": 22.0, "sentence_length_std": 12.13, "punctuation_per_1000": 298.7, "particle_per_1000": 155.84, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 103.9, "four_char_per_1000": 168.83, "dialogue_ratio": 0.25}, "char_bigram_f1": {"precision": 0.7756, "recall": 0.7908, "f1": 0.7832}, "marker_cosine_to_reference": 0.9627, "length_ratio_to_input": 0.977, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "LIN-ALIGN-002", "trigger": "于是就", "evidence": "遂"}, {"rule_code": "LIN-ALIGN-012", "trigger": "为什么", "evidence": "何"}, {"rule_code": "LIN-ALIGN-027", "trigger
### pack / offline-agent-rule-v1 / pack=0.4.0
（纽约附近丛山）之趺，有村舍一区。
中有人呼曰：“白齐，汝、锉白薯，备午膳。
”（于村舍前之）左方，松树之下，有美好之女子，其旁尤有壮美之男子，与之同坐。
斯（女忽言曰）：“白齐之为名，伧荒极了”。
男子攒眉言曰：“斯女貌既弗飏，遂（取斯之）姓名，斯尤弗幸。
”美女姓克莫司，答曰：“人既非佳，即名之丑劣，亦（有何）紧要，后斯尚有何人偶斯劣物，无论白齐可嗤，即更甚于斯者，而亦何害？斯女一双对眼及其肌理之恶，尤
指标：{"output_metrics": {"char_count": 200, "cjk_char_count": 154, "sentence_count": 7, "mean_sentence_length": 22.0, "sentence_length_std": 12.13, "punctuation_per_1000": 298.7, "particle_per_1000": 168.83, "modern_particle_per_1000": 6.49, "classical_particle_per_1000": 110.39, "four_char_per_1000": 168.83, "dialogue_ratio": 0.26}, "reference_metrics": {"char_count": 200, "cjk_char_count": 154, "sentence_count": 7, "mean_sentence_length": 22.0, "sentence_length_std": 12.13, "punctuation_per_1000": 298.7, "particle_per_1000": 155.84, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 103.9, "four_char_per_1000": 168.83, "dialogue_ratio": 0.25}, "char_bigram_f1": {"precision": 0.8431, "recall": 0.8431, "f1": 0.8431}, "marker_cosine_to_reference": 0.9738, "length_ratio_to_input": 0.962, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "LIN-ALIGN-002", "trigger": "于是就", "evidence": "遂"}, {"rule_code": "LIN-ALIGN-004", "trigger": "很", "evidence": "甚"}, {"rule_code": "LIN-ALIGN-012", "trigger": "

## 案例 2 / {'work': '神窝', 'chapter': '第一章', 'page': '1', 'segment_id': 'seg_fe39436cf0924d0485bb6adf22d547b6', 'chunk_index': 0}
- 输入：令人生憎。
”男名亚孟答说：“你言太刻。
这女至可怜，奈为什么加以丑诋。
这女眼固非佳，而风貌尚美，果得良医为医，其目疾则亦可侪于完人，况这女态度亦佳，风姿尤媚，亦为什么可憎的有？以我观之，这女态度不惟靡其邻，如果加以教育，则亭亭物表了。
”克莫司说：“你注意这村女耶？你爱其人，于是就忘其丑，你谓这女有特出的材，果使白齐闻之，必且倾心于你。
”亚孟闻（之），色赧而愠说：“妄啊！”克莫司亦怒说：“你亦不为非妄，我闻你言，不几生我好奇的心。
盖这女的近我前，初未闻其音吐。
”亚孟说：“你不悦其人，故不知其美。
以我度之，这女决非常人，你但观其室的措置精洁，已足验其人的行为。
”克莫司说：“我使令的外，初不与言。
”亚孟比较不谓然，心滋不怿。
- 参考译文：令人生憎。”男名亚孟答曰：“汝言太刻。此女至可怜，奈何加以丑诋。此女眼固非佳，而风貌尚美，果得良医为医，其目疾则亦可侪于完人，况此女态度亦佳，风姿尤媚，亦何可憎之有？以我观之，此女态度不惟靡其邻，如果加以教育，则亭亭物表矣。”克莫司曰：“汝注意此村女耶？汝爱其人，遂忘其丑，汝谓此女有特出之材，果使白齐闻之，必且倾心于汝。”亚孟闻（之），色赧而愠曰：“妄哉！”克莫司亦怒曰：“汝亦不为非妄，吾闻汝言，不几生我好奇之心。盖此女之近吾前，初未闻其音吐。”亚孟曰：“汝不悦其人，故不知其美。以我度之，此女决非常人，汝但观其室之措置精洁，已足验其人之行为。”克莫司曰：“吾使令之外，初不与言。”亚孟颇不谓然，心滋不怿。
### plain / local-rule-normalizer-v1 / pack=0.4.0
令人生憎。
”男名亚孟答说：“你言太刻。
这女至可怜，奈为什么加以丑诋。
这女眼固非佳，而风貌尚美，果得良医为医，其目疾则亦可侪于完人，况这女态度亦佳，风姿尤媚，亦为什么可憎的有？以我观之，这女态度不惟靡其邻，如果加以教育，则亭亭物表了。
”克莫司说：“你注意这村女耶？你爱其人，于是就忘其丑，你谓这女有特出的材，果使白齐闻之，必且倾心于你。
”亚孟闻（之），色赧而愠说：“妄啊！”克莫司亦怒说：“你亦不为非妄，我闻你言，不几生我好奇的心。
盖这女的近我前，初未闻其音吐。
”亚孟说：“你不悦其人，故不知其美。
以我度之，这女决非常人，你但观其室的措置精洁，已足验其人的行为。
”克莫司说：“我使令的外，初不与言。
”亚孟比较不谓然，心滋不怿。
指标：{"output_metrics": {"char_count": 312, "cjk_char_count": 253, "sentence_count": 14, "mean_sentence_length": 18.07, "sentence_length_std": 10.84, "punctuation_per_1000": 233.2, "particle_per_1000": 217.39, "modern_particle_per_1000": 35.57, "classical_particle_per_1000": 79.05, "four_char_per_1000": 193.68, "dialogue_ratio": 0.837}, "reference_metrics": {"char_count": 305, "cjk_char_count": 246, "sentence_count": 14, "mean_sentence_length": 17.57, "sentence_length_std": 10.44, "punctuation_per_1000": 239.84, "particle_per_1000": 182.93, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 113.82, "four_char_per_1000": 191.06, "dialogue_ratio": 0.807}, "char_bigram_f1": {"precision": 0.6825, "recall": 0.702, "f1": 0.6922}, "marker_cosine_to_reference": 0.7505, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "LIN-ALIGN-039", "trigger": "的", "evidence": "之"}], "evidence_misses": [{"rule_code": "LIN-ALIGN-002", "trigger": "于是就", "expected_evidence": "遂", "source":
### bare / offline-agent-direct-v1 / pack=0.4.0
令人生憎。
”男名亚孟答曰：“你言太刻。
此女至可怜，奈何加以丑诋。
此女眼固非佳，而风貌尚美，果得良医为医，其目疾则亦可侪于完人，况此女态度亦佳，风姿尤媚，亦何可憎的有？以我观之，此女态度不惟靡其邻，如果加以教育，则亭亭物表了。
”克莫司曰：“你注意此村女耶？你爱其人，遂忘其丑，你谓此女有特出的材，果使白齐闻之，必且倾心于你。
”亚孟闻（之），色赧而愠曰：“妄也！”克莫司亦怒曰：“你亦不为非妄，我闻你言，不几生我好奇的心。
盖此女的近我前，初未闻其音吐。
”亚孟曰：“你不悦其人，故不知其美。
以我度之，此女决甚人，你但观其室的措置精洁，已足验其人的行为。
”克莫司曰：“我使令的外，初不与言。
”亚孟比较不谓然，心滋不怿。
指标：{"output_metrics": {"char_count": 305, "cjk_char_count": 246, "sentence_count": 14, "mean_sentence_length": 17.57, "sentence_length_std": 10.32, "punctuation_per_1000": 239.84, "particle_per_1000": 182.93, "modern_particle_per_1000": 32.52, "classical_particle_per_1000": 81.3, "four_char_per_1000": 191.06, "dialogue_ratio": 0.833}, "reference_metrics": {"char_count": 305, "cjk_char_count": 246, "sentence_count": 14, "mean_sentence_length": 17.57, "sentence_length_std": 10.44, "punctuation_per_1000": 239.84, "particle_per_1000": 182.93, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 113.82, "four_char_per_1000": 191.06, "dialogue_ratio": 0.807}, "char_bigram_f1": {"precision": 0.8082, "recall": 0.8082, "f1": 0.8082}, "marker_cosine_to_reference": 0.8382, "length_ratio_to_input": 0.978, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "LIN-ALIGN-002", "trigger": "于是就", "evidence": "遂"}, {"rule_code": "LIN-ALIGN-012", "trigger": "为什么", "evidence": "何"}, {"rule_code": "LIN-ALIGN-032", "t
### generic / offline-agent-generic-v1 / pack=0.4.0
令人生憎。
”男名亚孟答言：“你言太刻。
斯女至可怜，奈为何加以丑诋。
斯女眼固非佳，而风貌尚美，果得良医为医，其目疾则亦可侪于完人，况斯女态度亦佳，风姿尤媚，亦为何可憎之有？以我观之，斯女态度不惟靡其邻，如果加以教育，则亭亭物表矣。
”克莫司言：“你注意斯村女耶？你爱其人，遂忘其丑，你谓斯女有特出之材，果使白齐闻之，必且倾心于你。
”亚孟闻（之），色赧而愠言：“妄啊！”克莫司亦怒言：“你亦不为非妄，我闻你言，不几生我好奇之心。
盖斯女之近我前，初未闻其音吐。
”亚孟言：“你不悦其人，故不知其美。
以我度之，斯女决颇人，你但观其室之措置精洁，已足验其人之行为。
”克莫司言：“我使令之外，初不与言。
”亚孟比较不谓然，心滋不怿。
指标：{"output_metrics": {"char_count": 307, "cjk_char_count": 248, "sentence_count": 14, "mean_sentence_length": 17.71, "sentence_length_std": 10.46, "punctuation_per_1000": 237.9, "particle_per_1000": 185.48, "modern_particle_per_1000": 4.03, "classical_particle_per_1000": 108.87, "four_char_per_1000": 189.52, "dialogue_ratio": 0.834}, "reference_metrics": {"char_count": 305, "cjk_char_count": 246, "sentence_count": 14, "mean_sentence_length": 17.57, "sentence_length_std": 10.44, "punctuation_per_1000": 239.84, "particle_per_1000": 182.93, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 113.82, "four_char_per_1000": 191.06, "dialogue_ratio": 0.807}, "char_bigram_f1": {"precision": 0.7652, "recall": 0.7714, "f1": 0.7683}, "marker_cosine_to_reference": 0.9902, "length_ratio_to_input": 0.984, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "LIN-ALIGN-002", "trigger": "于是就", "evidence": "遂"}, {"rule_code": "LIN-ALIGN-003", "trigger": "比较", "evidence": "颇"}, {"rule_code": "LIN-ALIGN-012", "tr
### pack / offline-agent-rule-v1 / pack=0.4.0
令人生憎。
”男名亚孟答曰：“汝言太刻。
斯女至可怜，奈何加以丑诋。
斯女眼固非佳，而风貌尚美，果得良医为医，其目疾则亦可侪于完人，况斯女态度亦佳，风姿尤媚，亦何可憎之有？以余观之，斯女态度弗惟靡其邻，如果加以教育，则亭亭物表了。
”克莫司曰：“汝注意斯村女耶？汝爱其人，遂忘其丑，汝谓斯女有特出之材，果使白齐闻之，必且倾心于汝。
”亚孟闻（之），色赧而愠曰：“妄哉！”克莫司亦怒曰：“汝亦弗为非妄，余闻汝言，弗几生余好奇之心。
盖斯女之近余前，初未闻其音吐。
”亚孟曰：“汝弗悦其人，故弗知其美。
以余度之，斯女决甚人，汝但观其室之措置精洁，已足验其人之行为。
”克莫司曰：“余使令之外，初弗与言。
”亚孟颇弗谓然，心滋弗怿。
指标：{"output_metrics": {"char_count": 304, "cjk_char_count": 245, "sentence_count": 14, "mean_sentence_length": 17.5, "sentence_length_std": 10.37, "punctuation_per_1000": 240.82, "particle_per_1000": 216.33, "modern_particle_per_1000": 4.08, "classical_particle_per_1000": 142.86, "four_char_per_1000": 191.84, "dialogue_ratio": 0.836}, "reference_metrics": {"char_count": 305, "cjk_char_count": 246, "sentence_count": 14, "mean_sentence_length": 17.57, "sentence_length_std": 10.44, "punctuation_per_1000": 239.84, "particle_per_1000": 182.93, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 113.82, "four_char_per_1000": 191.06, "dialogue_ratio": 0.807}, "char_bigram_f1": {"precision": 0.8033, "recall": 0.8, "f1": 0.8016}, "marker_cosine_to_reference": 0.9127, "length_ratio_to_input": 0.975, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "LIN-ALIGN-002", "trigger": "于是就", "evidence": "遂"}, {"rule_code": "LIN-ALIGN-003", "trigger": "比较", "evidence": "颇"}, {"rule_code": "LIN-ALIGN-011", "trigg

## 案例 3 / {'work': '神窝', 'chapter': '第一章', 'page': '1', 'segment_id': 'seg_ab7c847aaad94e7780f152e9033b76b3', 'chunk_index': 0}
- 输入：克莫司，纽约富翁的女也，去年始识美术家的亚孟。
亚孟因以艺术名于社会的中，二月以内那这定婚。
凡纽约的人都知之，亚孟慈爱的人，其才望尤著于时，其与女定婚，为意很得，以为后来乐境正复未央。
及女养病是间，始采其性情奇劣，则终身的累且无穷极。
- 参考译文：克莫司，纽约富翁之女也，去年始识美术家之亚孟。亚孟因以艺术名于社会之中，二月以内彼此定婚。凡纽约之人皆知之，亚孟慈爱之人，其才望尤著于时，其与女定婚，为意甚得，以为后来乐境正复未央。及女养病是间，始采其性情奇劣，则终身之累且无穷极。
### plain / local-rule-normalizer-v1 / pack=0.4.0
克莫司，纽约富翁的女也，去年始识美术家的亚孟。
亚孟因以艺术名于社会的中，二月以内那这定婚。
凡纽约的人都知之，亚孟慈爱的人，其才望尤著于时，其与女定婚，为意很得，以为后来乐境正复未央。
及女养病是间，始采其性情奇劣，则终身的累且无穷极。
指标：{"output_metrics": {"char_count": 116, "cjk_char_count": 102, "sentence_count": 4, "mean_sentence_length": 25.5, "sentence_length_std": 8.41, "punctuation_per_1000": 137.25, "particle_per_1000": 254.9, "modern_particle_per_1000": 58.82, "classical_particle_per_1000": 98.04, "four_char_per_1000": 196.08, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 116, "cjk_char_count": 102, "sentence_count": 4, "mean_sentence_length": 25.5, "sentence_length_std": 8.41, "punctuation_per_1000": 137.25, "particle_per_1000": 235.29, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 156.86, "four_char_per_1000": 196.08, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.8119, "recall": 0.8119, "f1": 0.8119}, "marker_cosine_to_reference": 0.4946, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "modern_particle_density_high", "message": "现代虚词密度偏高，可能残留普通中文/翻译腔。", "count": 58.82, "examples": []}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "LIN-ALIGN-039", "trigger": "的", "evidence": "之"}], "evi
### bare / offline-agent-direct-v1 / pack=0.4.0
克莫司，纽约富翁的女也，去年始识美术家的亚孟。
亚孟因以艺术名于社会的中，二月以内彼此定婚。
凡纽约的人都知之，亚孟慈爱的人，其才望尤著于时，其与女定婚，为意甚得，以为后来乐境正复未央。
及女养病是间，始采其性情奇劣，则终身的累且无穷极。
指标：{"output_metrics": {"char_count": 116, "cjk_char_count": 102, "sentence_count": 4, "mean_sentence_length": 25.5, "sentence_length_std": 8.41, "punctuation_per_1000": 137.25, "particle_per_1000": 235.29, "modern_particle_per_1000": 58.82, "classical_particle_per_1000": 98.04, "four_char_per_1000": 196.08, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 116, "cjk_char_count": 102, "sentence_count": 4, "mean_sentence_length": 25.5, "sentence_length_std": 8.41, "punctuation_per_1000": 137.25, "particle_per_1000": 235.29, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 156.86, "four_char_per_1000": 196.08, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.8614, "recall": 0.8614, "f1": 0.8614}, "marker_cosine_to_reference": 0.5148, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "modern_particle_density_high", "message": "现代虚词密度偏高，可能残留普通中文/翻译腔。", "count": 58.82, "examples": []}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "LIN-ALIGN-004", "trigger": "很", "evidence": "甚"}, {"ru
### generic / offline-agent-generic-v1 / pack=0.4.0
克莫司，纽约富翁之女也，去年始识美术家之亚孟。
亚孟因以艺术名于社会之中，二月以内彼斯定婚。
凡纽约之人都知之，亚孟慈爱之人，其才望尤著于时，其与女定婚，为意颇得，以为后来乐境正复未央。
及女养病是间，始采其性情奇劣，则终身之累且无穷极。
指标：{"output_metrics": {"char_count": 116, "cjk_char_count": 102, "sentence_count": 4, "mean_sentence_length": 25.5, "sentence_length_std": 8.41, "punctuation_per_1000": 137.25, "particle_per_1000": 225.49, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 156.86, "four_char_per_1000": 196.08, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 116, "cjk_char_count": 102, "sentence_count": 4, "mean_sentence_length": 25.5, "sentence_length_std": 8.41, "punctuation_per_1000": 137.25, "particle_per_1000": 235.29, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 156.86, "four_char_per_1000": 196.08, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9406, "recall": 0.9406, "f1": 0.9406}, "marker_cosine_to_reference": 0.9816, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "LIN-ALIGN-008", "trigger": "那", "evidence": "彼"}, {"rule_code": "LIN-ALIGN-027", "trigger": "这", "evidence": "斯"}, {"rule_code": "LIN-ALIGN-039", "trigger": "的", "e
### pack / offline-agent-rule-v1 / pack=0.4.0
克莫司，纽约富翁之女也，去年始识美术家之亚孟。
亚孟因以艺术名于社会之中，二月以内彼斯定婚。
凡纽约之人皆知之，亚孟慈爱之人，其才望尤著于时，其与女定婚，为意甚得，以为后来乐境正复未央。
及女养病是间，始采其性情奇劣，则终身之累且无穷极。
指标：{"output_metrics": {"char_count": 116, "cjk_char_count": 102, "sentence_count": 4, "mean_sentence_length": 25.5, "sentence_length_std": 8.41, "punctuation_per_1000": 137.25, "particle_per_1000": 235.29, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 156.86, "four_char_per_1000": 196.08, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 116, "cjk_char_count": 102, "sentence_count": 4, "mean_sentence_length": 25.5, "sentence_length_std": 8.41, "punctuation_per_1000": 137.25, "particle_per_1000": 235.29, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 156.86, "four_char_per_1000": 196.08, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9802, "recall": 0.9802, "f1": 0.9802}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "LIN-ALIGN-001", "trigger": "都", "evidence": "皆"}, {"rule_code": "LIN-ALIGN-004", "trigger": "很", "evidence": "甚"}, {"rule_code": "LIN-ALIGN-008", "trigger": "那", "evid

## 案例 4 / {'work': '神窝', 'chapter': '第一章', 'page': '1', 'segment_id': 'seg_72540b92a1da44d9b021ff76a96ec77b', 'chunk_index': 0}
- 输入：白齐的父性武英司，为村人中的小封者，拓其我舍赁人，冀得赀以附益，每年纽约中富人乐野居者，恒至是间。
克莫司者家有五人，及亚孟为六数，悉居是间。
武英司的妻为无教育的村妇，然治庖为村中第一。
但有一女，年十六了，病在对眼，而发黑而短，森森如刷。
且长日奔走，肌肤为日光所炙而微黝。
衣粗布的衣，然躯干既柔媚可人，音吐尤佳妙，异于常女，且言语矜庄，无村人荒伧的气。
冬间田事既闲，长日读书，一举一动咸以城中闺秀为式。
- 参考译文：白齐之父性武英司，为村人中之小封者，拓其余舍赁人，冀得赀以附益，每年纽约中富人乐野居者，恒至是间。克莫司者家有五人，及亚孟为六数，悉居是间。武英司之妻为无教育之村妇，然治庖为村中第一。但有一女，年十六矣，病在对眼，而发黑而短，森森如刷。且长日奔走，肌肤为日光所炙而微黝。衣粗布之衣，然躯干既柔媚可人，音吐尤佳妙，异于常女，且言语矜庄，无村人荒伧之气。冬间田事既闲，长日读书，一举一动咸以城中闺秀为式。
### plain / local-rule-normalizer-v1 / pack=0.4.0
白齐的父性武英司，为村人中的小封者，拓其我舍赁人，冀得赀以附益，每年纽约中富人乐野居者，恒至是间。
克莫司者家有五人，及亚孟为六数，悉居是间。
武英司的妻为无教育的村妇，然治庖为村中第一。
但有一女，年十六了，病在对眼，而发黑而短，森森如刷。
且长日奔走，肌肤为日光所炙而微黝。
衣粗布的衣，然躯干既柔媚可人，音吐尤佳妙，异于常女，且言语矜庄，无村人荒伧的气。
冬间田事既闲，长日读书，一举一动咸以城中闺秀为式。
指标：{"output_metrics": {"char_count": 200, "cjk_char_count": 173, "sentence_count": 7, "mean_sentence_length": 24.71, "sentence_length_std": 9.28, "punctuation_per_1000": 156.07, "particle_per_1000": 161.85, "modern_particle_per_1000": 40.46, "classical_particle_per_1000": 40.46, "four_char_per_1000": 219.65, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 200, "cjk_char_count": 173, "sentence_count": 7, "mean_sentence_length": 24.71, "sentence_length_std": 9.28, "punctuation_per_1000": 156.07, "particle_per_1000": 161.85, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 80.92, "four_char_per_1000": 219.65, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.907, "recall": 0.907, "f1": 0.907}, "marker_cosine_to_reference": 0.6442, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "LIN-ALIGN-020", "trigger": "我", "expected_evidence": "余", "source": "吟边燕语 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}, {"rule_code"
### bare / offline-agent-direct-v1 / pack=0.4.0
白齐的父性武英司，为村人中的小封者，拓其我舍赁人，冀得赀以附益，每年纽约中富人乐野居者，恒至是间。
克莫司者家有五人，及亚孟为六数，悉居是间。
武英司的妻为无教育的村妇，然治庖为村中第一。
但有一女，年十六了，病在对眼，而发黑而短，森森如刷。
且长日奔走，肌肤为日光所炙而微黝。
衣粗布的衣，然躯干既柔媚可人，音吐尤佳妙，异于常女，且言语矜庄，无村人荒伧的气。
冬间田事既闲，长日读书，一举一动咸以城中闺秀为式。
指标：{"output_metrics": {"char_count": 200, "cjk_char_count": 173, "sentence_count": 7, "mean_sentence_length": 24.71, "sentence_length_std": 9.28, "punctuation_per_1000": 156.07, "particle_per_1000": 161.85, "modern_particle_per_1000": 40.46, "classical_particle_per_1000": 40.46, "four_char_per_1000": 219.65, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 200, "cjk_char_count": 173, "sentence_count": 7, "mean_sentence_length": 24.71, "sentence_length_std": 9.28, "punctuation_per_1000": 156.07, "particle_per_1000": 161.85, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 80.92, "four_char_per_1000": 219.65, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.907, "recall": 0.907, "f1": 0.907}, "marker_cosine_to_reference": 0.6442, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "LIN-ALIGN-020", "trigger": "我", "expected_evidence": "余", "source": "吟边燕语 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}, {"rule_code"
### generic / offline-agent-generic-v1 / pack=0.4.0
白齐之父性武英司，为村人中之小封者，拓其我舍赁人，冀得赀以附益，每年纽约中富人乐野居者，恒至是间。
克莫司者家有五人，及亚孟为六数，悉居是间。
武英司之妻为无教育之村妇，然治庖为村中第一。
但有一女，年十六矣，病在对眼，而发黑而短，森森如刷。
且长日奔走，肌肤为日光所炙而微黝。
衣粗布之衣，然躯干既柔媚可人，音吐尤佳妙，异于常女，且言语矜庄，无村人荒伧之气。
冬间田事既闲，长日读书，一举一动咸以城中闺秀为式。
指标：{"output_metrics": {"char_count": 200, "cjk_char_count": 173, "sentence_count": 7, "mean_sentence_length": 24.71, "sentence_length_std": 9.28, "punctuation_per_1000": 156.07, "particle_per_1000": 161.85, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 80.92, "four_char_per_1000": 219.65, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 200, "cjk_char_count": 173, "sentence_count": 7, "mean_sentence_length": 24.71, "sentence_length_std": 9.28, "punctuation_per_1000": 156.07, "particle_per_1000": 161.85, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 80.92, "four_char_per_1000": 219.65, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9884, "recall": 0.9884, "f1": 0.9884}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "LIN-ALIGN-039", "trigger": "的", "evidence": "之"}, {"rule_code": "LIN-ALIGN-018", "trigger": "了", "evidence": "矣"}], "evidence_misses": [{"rule_code": "LIN-ALIGN-020", 
### pack / offline-agent-rule-v1 / pack=0.4.0
白齐之父性武英司，为村人中之小封者，拓其余舍赁人，冀得赀以附益，每年纽约中富人乐野居者，恒至是间。
克莫司者家有五人，及亚孟为六数，悉居是间。
武英司之妻为无教育之村妇，然治庖为村中第一。
但有一女，年十六了，病在对眼，而发黑而短，森森如刷。
且长日奔走，肌肤为日光所炙而微黝。
衣粗布之衣，然躯干既柔媚可人，音吐尤佳妙，异于常女，且言语矜庄，无村人荒伧之气。
冬间田事既闲，长日读书，一举一动咸以城中闺秀为式。
指标：{"output_metrics": {"char_count": 200, "cjk_char_count": 173, "sentence_count": 7, "mean_sentence_length": 24.71, "sentence_length_std": 9.28, "punctuation_per_1000": 156.07, "particle_per_1000": 161.85, "modern_particle_per_1000": 5.78, "classical_particle_per_1000": 75.14, "four_char_per_1000": 219.65, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 200, "cjk_char_count": 173, "sentence_count": 7, "mean_sentence_length": 24.71, "sentence_length_std": 9.28, "punctuation_per_1000": 156.07, "particle_per_1000": 161.85, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 80.92, "four_char_per_1000": 219.65, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9884, "recall": 0.9884, "f1": 0.9884}, "marker_cosine_to_reference": 0.9904, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "LIN-ALIGN-020", "trigger": "我", "evidence": "余"}, {"rule_code": "LIN-ALIGN-039", "trigger": "的", "evidence": "之"}], "evidence_misses": [{"rule_code": "LIN-ALIGN-05

## 案例 5 / {'work': '神窝', 'chapter': '第一章', 'page': '1', 'segment_id': 'seg_3d3469e40b134bb2b7c29a40f9f31fc3', 'chunk_index': 0}
- 输入：方亚孟评骘这女的时，尚说：“白齐室中，似为骨董的肆，你不离目，失的交臂了。
那室如美术的室，那手制的泥人，即使专门家所为，亦尽逊其技。
”克莫司傲然说：“似这对眼的村姑，胡
- 参考译文：方亚孟评骘此女之时，尚曰：“白齐室中，似为骨董之肆，汝不离目，失之交臂矣。彼室如美术之室，彼手制之泥人，即使专门家所为，亦尽逊其技。”克莫司傲然曰：“似此对眼之村姑，胡
### plain / local-rule-normalizer-v1 / pack=0.4.0
方亚孟评骘这女的时，尚说：“白齐室中，似为骨董的肆，你不离目，失的交臂了。
那室如美术的室，那手制的泥人，即使专门家所为，亦尽逊其技。
”克莫司傲然说：“似这对眼的村姑，胡
指标：{"output_metrics": {"char_count": 84, "cjk_char_count": 69, "sentence_count": 3, "mean_sentence_length": 23.0, "sentence_length_std": 6.68, "punctuation_per_1000": 217.39, "particle_per_1000": 231.88, "modern_particle_per_1000": 101.45, "classical_particle_per_1000": 14.49, "four_char_per_1000": 173.91, "dialogue_ratio": 0.667}, "reference_metrics": {"char_count": 84, "cjk_char_count": 69, "sentence_count": 3, "mean_sentence_length": 23.0, "sentence_length_std": 6.68, "punctuation_per_1000": 217.39, "particle_per_1000": 173.91, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 115.94, "four_char_per_1000": 173.91, "dialogue_ratio": 0.643}, "char_bigram_f1": {"precision": 0.6029, "recall": 0.6029, "f1": 0.6029}, "marker_cosine_to_reference": 0.2271, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "modern_particle_density_high", "message": "现代虚词密度偏高，可能残留普通中文/翻译腔。", "count": 101.45, "examples": []}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "LIN-ALIGN-008", "trigger": "那
### bare / offline-agent-direct-v1 / pack=0.4.0
方亚孟评骘此女的时，尚曰：“白齐室中，似为骨董的肆，你不离目，失的交臂了。
彼室如美术的室，彼手制的泥人，即使专门家所为，亦尽逊其技。
”克莫司傲然曰：“似此对眼的村姑，胡
指标：{"output_metrics": {"char_count": 84, "cjk_char_count": 69, "sentence_count": 3, "mean_sentence_length": 23.0, "sentence_length_std": 6.68, "punctuation_per_1000": 217.39, "particle_per_1000": 173.91, "modern_particle_per_1000": 101.45, "classical_particle_per_1000": 14.49, "four_char_per_1000": 173.91, "dialogue_ratio": 0.667}, "reference_metrics": {"char_count": 84, "cjk_char_count": 69, "sentence_count": 3, "mean_sentence_length": 23.0, "sentence_length_std": 6.68, "punctuation_per_1000": 217.39, "particle_per_1000": 173.91, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 115.94, "four_char_per_1000": 173.91, "dialogue_ratio": 0.643}, "char_bigram_f1": {"precision": 0.7647, "recall": 0.7647, "f1": 0.7647}, "marker_cosine_to_reference": 0.2449, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "modern_particle_density_high", "message": "现代虚词密度偏高，可能残留普通中文/翻译腔。", "count": 101.45, "examples": []}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "LIN-ALIGN-008", "trigger": "那", "evidence": "彼"}, {"
### generic / offline-agent-generic-v1 / pack=0.4.0
方亚孟评骘斯女之时，尚言：“白齐室中，似为骨董之肆，你不离目，失之交臂矣。
彼室如美术之室，彼手制之泥人，即使专门家所为，亦尽逊其技。
”克莫司傲然言：“似斯对眼之村姑，胡
指标：{"output_metrics": {"char_count": 84, "cjk_char_count": 69, "sentence_count": 3, "mean_sentence_length": 23.0, "sentence_length_std": 6.68, "punctuation_per_1000": 217.39, "particle_per_1000": 173.91, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 115.94, "four_char_per_1000": 173.91, "dialogue_ratio": 0.667}, "reference_metrics": {"char_count": 84, "cjk_char_count": 69, "sentence_count": 3, "mean_sentence_length": 23.0, "sentence_length_std": 6.68, "punctuation_per_1000": 217.39, "particle_per_1000": 173.91, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 115.94, "four_char_per_1000": 173.91, "dialogue_ratio": 0.643}, "char_bigram_f1": {"precision": 0.8529, "recall": 0.8529, "f1": 0.8529}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "LIN-ALIGN-008", "trigger": "那", "evidence": "彼"}, {"rule_code": "LIN-ALIGN-027", "trigger": "这", "evidence": "斯"}, {"rule_code": "LIN-ALIGN-039", "trigger": "的", "evid
### pack / offline-agent-rule-v1 / pack=0.4.0
方亚孟评骘斯女之时，尚曰：“白齐室中，似为骨董之肆，汝弗离目，失之交臂了。
彼室如美术之室，彼手制之泥人，即使专门家所为，亦尽逊其技。
”克莫司傲然曰：“似斯对眼之村姑，胡
指标：{"output_metrics": {"char_count": 84, "cjk_char_count": 69, "sentence_count": 3, "mean_sentence_length": 23.0, "sentence_length_std": 6.68, "punctuation_per_1000": 217.39, "particle_per_1000": 188.41, "modern_particle_per_1000": 14.49, "classical_particle_per_1000": 115.94, "four_char_per_1000": 173.91, "dialogue_ratio": 0.667}, "reference_metrics": {"char_count": 84, "cjk_char_count": 69, "sentence_count": 3, "mean_sentence_length": 23.0, "sentence_length_std": 6.68, "punctuation_per_1000": 217.39, "particle_per_1000": 173.91, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 115.94, "four_char_per_1000": 173.91, "dialogue_ratio": 0.643}, "char_bigram_f1": {"precision": 0.8824, "recall": 0.8824, "f1": 0.8824}, "marker_cosine_to_reference": 0.9697, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "LIN-ALIGN-008", "trigger": "那", "evidence": "彼"}, {"rule_code": "LIN-ALIGN-013", "trigger": "你", "evidence": "汝"}, {"rule_code": "LIN-ALIGN-015", "trigger": "不", 

## 案例 6 / {'work': '神窝', 'chapter': '第一章', 'page': '1', 'segment_id': 'seg_72423566b7a04f1b87702a58b77fd95b', 'chunk_index': 0}
- 输入：研以美术？且我平日，初不属目这奇劣。
”正于这时，而在人立于克莫司的前，说：“这上帝的力及我境遇所适，故使婢女至这，非人力也。
我固笨劣，无得我的人，这我命也。
夫以女郎生长右族，盛富而美，我廉廉猥贱，又为什么能及？我虽无丰厚的履席，然很自爱，不愿女郎的横加訾议。
女郎固美丽而富，然以良心言，则大逊于人。
”
- 参考译文：研以美术？且吾平日，初不属目此奇劣。”正于此时，而在人立于克莫司之前，曰：“此上帝之力及吾境遇所适，故使婢女至此，非人力也。吾固笨劣，无得我之人，此吾命也。夫以女郎生长右族，盛富而美，吾廉廉猥贱，又何能及？吾虽无丰厚之履席，然甚自爱，不愿女郎之横加訾议。女郎固美丽而富，然以良心言，则大逊于人。”
### plain / local-rule-normalizer-v1 / pack=0.4.0
研以美术？且我平日，初不属目这奇劣。
”正于这时，而在人立于克莫司的前，说：“这上帝的力及我境遇所适，故使婢女至这，非人力也。
我固笨劣，无得我的人，这我命也。
夫以女郎生长右族，盛富而美，我廉廉猥贱，又为什么能及？我虽无丰厚的履席，然很自爱，不愿女郎的横加訾议。
女郎固美丽而富，然以良心言，则大逊于人。
”
指标：{"output_metrics": {"char_count": 150, "cjk_char_count": 125, "sentence_count": 7, "mean_sentence_length": 17.86, "sentence_length_std": 9.48, "punctuation_per_1000": 200.0, "particle_per_1000": 224.0, "modern_particle_per_1000": 40.0, "classical_particle_per_1000": 64.0, "four_char_per_1000": 208.0, "dialogue_ratio": 0.78}, "reference_metrics": {"char_count": 148, "cjk_char_count": 123, "sentence_count": 7, "mean_sentence_length": 17.57, "sentence_length_std": 9.35, "punctuation_per_1000": 203.25, "particle_per_1000": 186.99, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 105.69, "four_char_per_1000": 211.38, "dialogue_ratio": 0.75}, "char_bigram_f1": {"precision": 0.6935, "recall": 0.7049, "f1": 0.6992}, "marker_cosine_to_reference": 0.5385, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "LIN-ALIGN-004", "trigger": "很", "expected_evidence": "甚", "source": "吟边燕语 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}, {"rule_code
### bare / offline-agent-direct-v1 / pack=0.4.0
研以美术？且我平日，初不属目此奇劣。
”正于此时，而在人立于克莫司的前，曰：“此上帝的力及我境遇所适，故使婢女至此，非人力也。
我固笨劣，无得我的人，此我命也。
夫以女郎生长右族，盛富而美，我廉廉猥贱，又何能及？我虽无丰厚的履席，然甚自爱，不愿女郎的横加訾议。
女郎固美丽而富，然以良心言，则大逊于人。
”
指标：{"output_metrics": {"char_count": 148, "cjk_char_count": 123, "sentence_count": 7, "mean_sentence_length": 17.57, "sentence_length_std": 9.35, "punctuation_per_1000": 203.25, "particle_per_1000": 186.99, "modern_particle_per_1000": 40.65, "classical_particle_per_1000": 65.04, "four_char_per_1000": 211.38, "dialogue_ratio": 0.777}, "reference_metrics": {"char_count": 148, "cjk_char_count": 123, "sentence_count": 7, "mean_sentence_length": 17.57, "sentence_length_std": 9.35, "punctuation_per_1000": 203.25, "particle_per_1000": 186.99, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 105.69, "four_char_per_1000": 211.38, "dialogue_ratio": 0.75}, "char_bigram_f1": {"precision": 0.8197, "recall": 0.8197, "f1": 0.8197}, "marker_cosine_to_reference": 0.6528, "length_ratio_to_input": 0.987, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "LIN-ALIGN-004", "trigger": "很", "evidence": "甚"}, {"rule_code": "LIN-ALIGN-012", "trigger": "为什么", "evidence": "何"}, {"rule_code": "LIN-ALIGN-032", "trigger
### generic / offline-agent-generic-v1 / pack=0.4.0
研以美术？且我平日，初不属目斯奇劣。
”正于斯时，而在人立于克莫司之前，言：“斯上帝之力及我境遇所适，故使婢女至斯，非人力也。
我固笨劣，无得我之人，斯我命也。
夫以女郎生长右族，盛富而美，我廉廉猥贱，又为何能及？我虽无丰厚之履席，然颇自爱，不愿女郎之横加訾议。
女郎固美丽而富，然以良心言，则大逊于人。
”
指标：{"output_metrics": {"char_count": 149, "cjk_char_count": 124, "sentence_count": 7, "mean_sentence_length": 17.71, "sentence_length_std": 9.41, "punctuation_per_1000": 201.61, "particle_per_1000": 185.48, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 104.84, "four_char_per_1000": 209.68, "dialogue_ratio": 0.779}, "reference_metrics": {"char_count": 148, "cjk_char_count": 123, "sentence_count": 7, "mean_sentence_length": 17.57, "sentence_length_std": 9.35, "punctuation_per_1000": 203.25, "particle_per_1000": 186.99, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 105.69, "four_char_per_1000": 211.38, "dialogue_ratio": 0.75}, "char_bigram_f1": {"precision": 0.7886, "recall": 0.7951, "f1": 0.7918}, "marker_cosine_to_reference": 0.9861, "length_ratio_to_input": 0.994, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "LIN-ALIGN-012", "trigger": "为什么", "evidence": "何"}, {"rule_code": "LIN-ALIGN-027", "trigger": "这", "evidence": "斯"}, {"rule_code": "LIN-ALIGN-039", "trigger"
### pack / offline-agent-rule-v1 / pack=0.4.0
研以美术？且余平日，初弗属目斯奇劣。
”正于斯时，而在人立于克莫司之前，曰：“斯上帝之力及余境遇所适，故使婢女至斯，非人力也。
余固笨劣，无得吾之人，此余命也。
夫以女郎生长右族，盛富而美，余廉廉猥贱，又何能及？余虽无丰厚之履席，然甚自爱，弗愿女郎之横加訾议。
女郎固美丽而富，然以良心言，则大逊于人。
”
指标：{"output_metrics": {"char_count": 148, "cjk_char_count": 123, "sentence_count": 7, "mean_sentence_length": 17.57, "sentence_length_std": 9.35, "punctuation_per_1000": 203.25, "particle_per_1000": 203.25, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 121.95, "four_char_per_1000": 211.38, "dialogue_ratio": 0.777}, "reference_metrics": {"char_count": 148, "cjk_char_count": 123, "sentence_count": 7, "mean_sentence_length": 17.57, "sentence_length_std": 9.35, "punctuation_per_1000": 203.25, "particle_per_1000": 186.99, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 105.69, "four_char_per_1000": 211.38, "dialogue_ratio": 0.75}, "char_bigram_f1": {"precision": 0.7869, "recall": 0.7869, "f1": 0.7869}, "marker_cosine_to_reference": 0.9733, "length_ratio_to_input": 0.987, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "LIN-ALIGN-004", "trigger": "很", "evidence": "甚"}, {"rule_code": "LIN-ALIGN-006", "trigger": "我的", "evidence": "吾之"}, {"rule_code": "LIN-ALIGN-012", "trigger"

# 失败案例
[
  {
    "case_index": 1,
    "locator": {
      "work": "神窝",
      "chapter": "第一章",
      "page": "1",
      "segment_id": "seg_5da1092d7433465b88d307907a69b53e",
      "chunk_index": 0
    },
    "output_id": "out_6a503d21fd3343a6aaeaa567432fdcbd",
    "reasons": [
      "多条规则词形证据未命中（7），需人工判断是否为合理变化。"
    ],
    "input_excerpt": "（纽约附近丛山）之趺，有村舍一区。\n中有人呼说：“白齐，你、锉白薯，备午膳。\n”（于村舍前之）左方，松树的下，有美好的女子，其旁尤有壮美的男子，与的同坐。\n这（女忽言说）：“白齐的为名，伧荒极了”。\n男子攒眉言说：“这女貌既不飏，于是就（取这之）姓名，这尤不幸。\n”美女姓克莫司，答说：“人既非佳，即名的丑劣，亦（有为什么）紧要，后这尚有为什么人偶这劣物，无论白齐可嗤，即更很于这者，而亦为什么害？这女一双对眼及其肌理的恶，尤",
    "reference_excerpt": "（纽约附近丛山）之趺，有村舍一区。中有人呼曰：“白齐，汝、锉白薯，备午膳。”（于村舍前之）左方，松树之下，有美好之女子，其旁尤有壮美之男子，与之同坐。此（女忽言曰）：“白齐之为名，伧荒极矣”。男子攒眉言曰：“此女貌既不飏，乃（取此之）姓名，此尤不幸。”美女姓克莫司，答曰：“人既非佳，即名之丑劣，亦（有何）紧要，后此尚有何人偶此劣物，无论白齐可嗤，即更甚于此者，而亦何害？此女一双对眼及其肌理之恶，尤",
    "output_excerpt": "（纽约附近丛山）之趺，有村舍一区。\n中有人呼曰：“白齐，汝、锉白薯，备午膳。\n”（于村舍前之）左方，松树之下，有美好之女子，其旁尤有壮美之男子，与之同坐。\n斯（女忽言曰）：“白齐之为名，伧荒极了”。\n男子攒眉言曰：“斯女貌既弗飏，遂（取斯之）姓名，斯尤弗幸。\n”美女姓克莫司，答曰：“人既非佳，即名之丑劣，亦（有何）紧要，后斯尚有何人偶斯劣物，无论白齐可嗤，即更甚于斯者，而亦何害？斯女一双对眼及其肌理之恶，尤",
    "retrieved_rule_ids": [
      "LIN-ALIGN-002",
      "LIN-ALIGN-003",
      "LIN-ALIGN-004",
      "LIN-ALIGN-005",
      "LIN-ALIGN-006",
      "LIN-ALIGN-007"
    ],
    "retrieved_exemplar_ids": [
      "ex_ecd5be2db4d948ce8a777bb38c9639dd",
      "ex_2a5750005e1c4785b65201cd0a337b6a",
      "ex_5f87939963ad4a649b6a0c519d14a073",
      "ex_479dc49e0e7647be87ec7b57528f8abb",
      "ex_ceb0b77fea9a4249b06717f7f01084b0"
    ]
  },
  {
    "case_index": 2,
    "locator": {
      "work": "神窝",
      "chapter": "第一章",
      "page": "1",
      "segment_id": "seg_fe39436cf0924d0485bb6adf22d547b6",
      "chunk_index": 0
    },
    "output_id": "out_5b480534f8d8460cb595312d6c7e238a",
    "reasons": [
      "多条规则词形证据未命中（9），需人工判断是否为合理变化。"
    ],
    "input_excerpt": "令人生憎。\n”男名亚孟答说：“你言太刻。\n这女至可怜，奈为什么加以丑诋。\n这女眼固非佳，而风貌尚美，果得良医为医，其目疾则亦可侪于完人，况这女态度亦佳，风姿尤媚，亦为什么可憎的有？以我观之，这女态度不惟靡其邻，如果加以教育，则亭亭物表了。\n”克莫司说：“你注意这村女耶？你爱其人，于是就忘其丑，你谓这女有特出的材，果使白齐闻之，必且倾心于你。\n”亚孟闻（之），色赧而愠说：“妄啊！”克莫司亦怒说：“你亦不为非妄，我闻你言，不几生我好奇的心。\n盖这女的近我前，初未闻其音吐。\n”亚孟说：“你不悦其人，故不知其美。\n以我度之，这女决非常人，你但观其室的措置精洁，已足验其人的行为。\n”克莫司说：“我使令的外，初不与言。\n”亚孟比较不谓然，心滋不怿。",
    "reference_excerpt": "令人生憎。”男名亚孟答曰：“汝言太刻。此女至可怜，奈何加以丑诋。此女眼固非佳，而风貌尚美，果得良医为医，其目疾则亦可侪于完人，况此女态度亦佳，风姿尤媚，亦何可憎之有？以我观之，此女态度不惟靡其邻，如果加以教育，则亭亭物表矣。”克莫司曰：“汝注意此村女耶？汝爱其人，遂忘其丑，汝谓此女有特出之材，果使白齐闻之，必且倾心于汝。”亚孟闻（之），色赧而愠曰：“妄哉！”克莫司亦怒曰：“汝亦不为非妄，吾闻汝言，不几生我好奇之心。盖此女之近吾前，初未闻其音吐。”亚孟曰：“汝不悦其人，故不知其美。以我度之，此女决非常人，汝但观其室之措置精洁，已足验其人之行为。”克莫司曰：“吾使令之外，初不与言。”亚孟颇不谓然，心滋不怿。",
    "output_excerpt": "令人生憎。\n”男名亚孟答曰：“汝言太刻。\n斯女至可怜，奈何加以丑诋。\n斯女眼固非佳，而风貌尚美，果得良医为医，其目疾则亦可侪于完人，况斯女态度亦佳，风姿尤媚，亦何可憎之有？以余观之，斯女态度弗惟靡其邻，如果加以教育，则亭亭物表了。\n”克莫司曰：“汝注意斯村女耶？汝爱其人，遂忘其丑，汝谓斯女有特出之材，果使白齐闻之，必且倾心于汝。\n”亚孟闻（之），色赧而愠曰：“妄哉！”克莫司亦怒曰：“汝亦弗为非妄，余闻汝言，弗几生余好奇之心。\n盖斯女之近余前，初未闻其音吐。\n”亚孟曰：“汝弗悦其人，故弗知其美。\n以余度之，斯女决甚人，汝但观其室之措置精洁，已足验其人之行为。\n”克莫司曰：“余使令之外，初弗与言。\n”亚孟颇弗谓然，心滋弗怿。",
    "retrieved_rule_ids": [
      "LIN-ALIGN-001",
      "LIN-ALIGN-002",
      "LIN-ALIGN-003",
      "LIN-ALIGN-004",
      "LIN-ALIGN-005",
      "LIN-ALIGN-006"
    ],
    "retrieved_exemplar_ids": [
      "ex_2fa425ee003b4433b6cf39912f7f219a",
      "ex_ceb0b77fea9a4249b06717f7f01084b0",
      "ex_2a5750005e1c4785b65201cd0a337b6a",
      "ex_836eb14985164e7f978e945dac8dacac",
      "ex_1d5f8aa92e304d31933bc11d07b13cda"
    ]
  },
  {
    "case_index": 3,
    "locator": {
      "work": "神窝",
      "chapter": "第一章",
      "page": "1",
      "segment_id": "seg_ab7c847aaad94e7780f152e9033b76b3",
      "chunk_index": 0
    },
    "output_id": "out_bea3ec1698d2458f8a33cab98697765c",
    "reasons": [
      "多条规则词形证据未命中（3），需人工判断是否为合理变化。"
    ],
    "input_excerpt": "克莫司，纽约富翁的女也，去年始识美术家的亚孟。\n亚孟因以艺术名于社会的中，二月以内那这定婚。\n凡纽约的人都知之，亚孟慈爱的人，其才望尤著于时，其与女定婚，为意很得，以为后来乐境正复未央。\n及女养病是间，始采其性情奇劣，则终身的累且无穷极。",
    "reference_excerpt": "克莫司，纽约富翁之女也，去年始识美术家之亚孟。亚孟因以艺术名于社会之中，二月以内彼此定婚。凡纽约之人皆知之，亚孟慈爱之人，其才望尤著于时，其与女定婚，为意甚得，以为后来乐境正复未央。及女养病是间，始采其性情奇劣，则终身之累且无穷极。",
    "output_excerpt": "克莫司，纽约富翁之女也，去年始识美术家之亚孟。\n亚孟因以艺术名于社会之中，二月以内彼斯定婚。\n凡纽约之人皆知之，亚孟慈爱之人，其才望尤著于时，其与女定婚，为意甚得，以为后来乐境正复未央。\n及女养病是间，始采其性情奇劣，则终身之累且无穷极。",
    "retrieved_rule_ids": [
      "LIN-ALIGN-001",
      "LIN-ALIGN-002",
      "LIN-ALIGN-003",
      "LIN-ALIGN-004",
      "LIN-ALIGN-005",
      "LIN-ALIGN-006"
    ],
    "retrieved_exemplar_ids": [
      "ex_4867497628d3402aa616defd6a303888",
      "ex_8ca92d29a382456d98b32624bc8d7da2",
      "ex_a2850d6f302a4b4cbc74665d48683e2a",
      "ex_ceb0b77fea9a4249b06717f7f01084b0",
      "ex_5ba670fd129c4110a431682ccf0184e8"
    ]
  },
  {
    "case_index": 4,
    "locator": {
      "work": "神窝",
      "chapter": "第一章",
      "page": "1",
      "segment_id": "seg_72540b92a1da44d9b021ff76a96ec77b",
      "chunk_index": 0
    },
    "output_id": "out_c95019d167454b869f49e2c4d7558035",
    "reasons": [
      "多条规则词形证据未命中（4），需人工判断是否为合理变化。"
    ],
    "input_excerpt": "白齐的父性武英司，为村人中的小封者，拓其我舍赁人，冀得赀以附益，每年纽约中富人乐野居者，恒至是间。\n克莫司者家有五人，及亚孟为六数，悉居是间。\n武英司的妻为无教育的村妇，然治庖为村中第一。\n但有一女，年十六了，病在对眼，而发黑而短，森森如刷。\n且长日奔走，肌肤为日光所炙而微黝。\n衣粗布的衣，然躯干既柔媚可人，音吐尤佳妙，异于常女，且言语矜庄，无村人荒伧的气。\n冬间田事既闲，长日读书，一举一动咸以城中闺秀为式。",
    "reference_excerpt": "白齐之父性武英司，为村人中之小封者，拓其余舍赁人，冀得赀以附益，每年纽约中富人乐野居者，恒至是间。克莫司者家有五人，及亚孟为六数，悉居是间。武英司之妻为无教育之村妇，然治庖为村中第一。但有一女，年十六矣，病在对眼，而发黑而短，森森如刷。且长日奔走，肌肤为日光所炙而微黝。衣粗布之衣，然躯干既柔媚可人，音吐尤佳妙，异于常女，且言语矜庄，无村人荒伧之气。冬间田事既闲，长日读书，一举一动咸以城中闺秀为式。",
    "output_excerpt": "白齐之父性武英司，为村人中之小封者，拓其余舍赁人，冀得赀以附益，每年纽约中富人乐野居者，恒至是间。\n克莫司者家有五人，及亚孟为六数，悉居是间。\n武英司之妻为无教育之村妇，然治庖为村中第一。\n但有一女，年十六了，病在对眼，而发黑而短，森森如刷。\n且长日奔走，肌肤为日光所炙而微黝。\n衣粗布之衣，然躯干既柔媚可人，音吐尤佳妙，异于常女，且言语矜庄，无村人荒伧之气。\n冬间田事既闲，长日读书，一举一动咸以城中闺秀为式。",
    "retrieved_rule_ids": [
      "LIN-ALIGN-006",
      "LIN-ALIGN-009",
      "LIN-ALIGN-010",
      "LIN-ALIGN-011",
      "LIN-ALIGN-013",
      "LIN-ALIGN-016"
    ],
    "retrieved_exemplar_ids": [
      "ex_bee7afa69a1b4e9d8838e3fbd94ca735",
      "ex_5ba670fd129c4110a431682ccf0184e8",
      "ex_1b9d4c22be03478f914ec684d87c034a",
      "ex_0abcd1047cc34a7d87d22adbd44b6b8b",
      "ex_2fa425ee003b4433b6cf39912f7f219a"
    ]
  },
  {
    "case_index": 5,
    "locator": {
      "work": "神窝",
      "chapter": "第一章",
      "page": "1",
      "segment_id": "seg_3d3469e40b134bb2b7c29a40f9f31fc3",
      "chunk_index": 0
    },
    "output_id": "out_b6d5832e809946359c6c824c0d8d4260",
    "reasons": [
      "多条规则词形证据未命中（4），需人工判断是否为合理变化。"
    ],
    "input_excerpt": "方亚孟评骘这女的时，尚说：“白齐室中，似为骨董的肆，你不离目，失的交臂了。\n那室如美术的室，那手制的泥人，即使专门家所为，亦尽逊其技。\n”克莫司傲然说：“似这对眼的村姑，胡",
    "reference_excerpt": "方亚孟评骘此女之时，尚曰：“白齐室中，似为骨董之肆，汝不离目，失之交臂矣。彼室如美术之室，彼手制之泥人，即使专门家所为，亦尽逊其技。”克莫司傲然曰：“似此对眼之村姑，胡",
    "output_excerpt": "方亚孟评骘斯女之时，尚曰：“白齐室中，似为骨董之肆，汝弗离目，失之交臂了。\n彼室如美术之室，彼手制之泥人，即使专门家所为，亦尽逊其技。\n”克莫司傲然曰：“似斯对眼之村姑，胡",
    "retrieved_rule_ids": [
      "LIN-ALIGN-002",
      "LIN-ALIGN-003",
      "LIN-ALIGN-004",
      "LIN-ALIGN-005",
      "LIN-ALIGN-007",
      "LIN-ALIGN-008"
    ],
    "retrieved_exemplar_ids": [
      "ex_2fa425ee003b4433b6cf39912f7f219a",
      "ex_5d42d251aa7f4c07ac5324785ee99b78",
      "ex_0abcd1047cc34a7d87d22adbd44b6b8b",
      "ex_5f87939963ad4a649b6a0c519d14a073",
      "ex_5a29c34fa10a4c499c6083ac72dea6fc"
    ]
  },
  {
    "case_index": 6,
    "locator": {
      "work": "神窝",
      "chapter": "第一章",
      "page": "1",
      "segment_id": "seg_72423566b7a04f1b87702a58b77fd95b",
      "chunk_index": 0
    },
    "output_id": "out_a69267e9a80f440f874049fca775cd65",
    "reasons": [
      "多条规则词形证据未命中（6），需人工判断是否为合理变化。"
    ],
    "input_excerpt": "研以美术？且我平日，初不属目这奇劣。\n”正于这时，而在人立于克莫司的前，说：“这上帝的力及我境遇所适，故使婢女至这，非人力也。\n我固笨劣，无得我的人，这我命也。\n夫以女郎生长右族，盛富而美，我廉廉猥贱，又为什么能及？我虽无丰厚的履席，然很自爱，不愿女郎的横加訾议。\n女郎固美丽而富，然以良心言，则大逊于人。\n”",
    "reference_excerpt": "研以美术？且吾平日，初不属目此奇劣。”正于此时，而在人立于克莫司之前，曰：“此上帝之力及吾境遇所适，故使婢女至此，非人力也。吾固笨劣，无得我之人，此吾命也。夫以女郎生长右族，盛富而美，吾廉廉猥贱，又何能及？吾虽无丰厚之履席，然甚自爱，不愿女郎之横加訾议。女郎固美丽而富，然以良心言，则大逊于人。”",
    "output_excerpt": "研以美术？且余平日，初弗属目斯奇劣。\n”正于斯时，而在人立于克莫司之前，曰：“斯上帝之力及余境遇所适，故使婢女至斯，非人力也。\n余固笨劣，无得吾之人，此余命也。\n夫以女郎生长右族，盛富而美，余廉廉猥贱，又何能及？余虽无丰厚之履席，然甚自爱，弗愿女郎之横加訾议。\n女郎固美丽而富，然以良心言，则大逊于人。\n”",
    "retrieved_rule_ids": [
      "LIN-ALIGN-001",
      "LIN-ALIGN-002",
      "LIN-ALIGN-003",
      "LIN-ALIGN-004",
      "LIN-ALIGN-005",
      "LIN-ALIGN-006"
    ],
    "retrieved_exemplar_ids": [
      "ex_2a5750005e1c4785b65201cd0a337b6a",
      "ex_3cdbc79e8cdc4049a7f55165d1ed922a",
      "ex_597213fe9adb470aa14782f46fcddcbc",
      "ex_5ba670fd129c4110a431682ccf0184e8",
      "ex_5f87939963ad4a649b6a0c519d14a073"
    ]
  }
]