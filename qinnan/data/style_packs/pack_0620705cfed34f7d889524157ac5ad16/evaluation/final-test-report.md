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
      "mean_automated_score": 82.3,
      "mean_marker_cosine_to_reference": 0.909,
      "mean_char_bigram_f1": 0.959,
      "mean_content_retention": 1.0,
      "mean_forbidden_hits": 1.0,
      "mean_length_ratio": 1.0,
      "rule_evidence_hits": 2,
      "rule_evidence_misses": 14,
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
      "mean_automated_score": 84.097,
      "mean_marker_cosine_to_reference": 0.908,
      "mean_char_bigram_f1": 0.953,
      "mean_content_retention": 1.0,
      "mean_forbidden_hits": 0.833,
      "mean_length_ratio": 0.999,
      "rule_evidence_hits": 5,
      "rule_evidence_misses": 11,
      "models": [
        "offline-agent-letters-direct-v1"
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
      "mean_automated_score": 81.807,
      "mean_marker_cosine_to_reference": 0.903,
      "mean_char_bigram_f1": 0.945,
      "mean_content_retention": 1.0,
      "mean_forbidden_hits": 1.0,
      "mean_length_ratio": 0.998,
      "rule_evidence_hits": 3,
      "rule_evidence_misses": 13,
      "models": [
        "offline-agent-letters-generic-v1"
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
      "mean_automated_score": 82.282,
      "mean_marker_cosine_to_reference": 0.908,
      "mean_char_bigram_f1": 0.959,
      "mean_content_retention": 1.0,
      "mean_forbidden_hits": 1.0,
      "mean_length_ratio": 1.0,
      "rule_evidence_hits": 4,
      "rule_evidence_misses": 12,
      "models": [
        "offline-agent-rule-v1"
      ],
      "pack_versions": [
        "0.2.0"
      ],
      "top_retrieved_rules": {
        "R-ALIGN-002": 6,
        "R-ALIGN-004": 6,
        "R-ALIGN-001": 6,
        "R-ALIGN-003": 6,
        "R-SCENE-DIALOGUE": 6
      },
      "retrieved_exemplar_count": 17
    }
  },
  "deltas": {
    "pack_minus_plain": -0.018,
    "pack_minus_bare": -1.815,
    "pack_minus_generic": 0.475
  },
  "failure_case_count": 5,
  "isolation": {
    "checked_segments": 554,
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
  "pack_id": "pack_5f66c3b252834148a9699282a025a7cc",
  "pack_version": "0.2.0",
  "component_hash": "8ce333fa562a05da62acbd1c4738eb6595cbc3134d91c16144cff5546d15b350",
  "run_id": "eval_339e4ec3d70242bca1c1da05359ed899",
  "generated_at": "2026-11-20T14:42:02+00:00"
}

## 案例 1 / {'work': '【第拾贰卷】盼信心焦', 'chapter': '第［235］封 傻劲', 'page': '1', 'segment_id': 'seg_9c145442da9d4ab9a806fdfefa0f9f79', 'chunk_index': 0}
- 输入：写一封信在你不过是绞去十分的一点的脑汁，用去两滴眼泪那么多的墨水，一张白白的信纸，一个和你走起路来的姿势一样方方正正的信封，费了五分钟那么宝贵的时间，贴上五分大洋吾党总理的邮票，可是倒免得我食不甘味，寝不安席，无心工作，厌世悲观，一会儿恨你，一会儿体谅你，一会儿发誓不再爱你，一会儿发誓无论你怎样待我不好，我总死心眼儿爱你，一会儿在想象里把你打了一顿，一会儿在想象里让你把我打了一顿，十足地神经错乱，肉麻而且可笑。你瞧，你何必一定要我发傻劲呢？就是你要证明你自己的不好，也有别的方法，何必不写信？因此，一、二、三，快写吧。
- 参考译文：写一封信在你不过是绞去十分之一点的脑汁，用去两滴眼泪那么多的墨水，一张白白的信纸，一个和你走起路来的姿势一样方方正正的信封，费了五分钟那么宝贵的时间，贴上五分大洋吾党总理的邮票，可是却免得我食不甘味，寝不安席，无心工作，厌世悲观，一会儿恨你，一会儿体谅你，一会儿发誓不再爱你，一会儿发誓无论你怎样待我不好，我总死心眼儿爱你，一会儿在想象里把你打了一顿，一会儿在想象里让你把我打了一顿，十足地神经错乱，肉麻而且可笑。你瞧，你何必一定要我发傻劲呢？就是你要证明你自己的不好，也有别的方法，何必不写信？因此，一、二、三，快写吧。
### plain / local-rule-normalizer-v1 / pack=0.2.0
写一封信在你不过是绞去十分的一点的脑汁，用去两滴眼泪那么多的墨水，一张白白的信纸，一个和你走起路来的姿势一样方方正正的信封，费了五分钟那么宝贵的时间，贴上五分大洋吾党总理的邮票，可是倒免得我食不甘味，寝不安席，无心工作，厌世悲观，一会儿恨你，一会儿体谅你，一会儿发誓不再爱你，一会儿发誓无论你怎样待我不好，我总死心眼儿爱你，一会儿在想象里把你打了一顿，一会儿在想象里让你把我打了一顿，十足地神经错乱，肉麻而且可笑。你瞧，你何必一定要我发傻劲呢？就是你要证明你自己的不好，也有别的方法，何必不写信？因此，一、二、三，快写吧。
指标：{"output_metrics": {"char_count": 261, "cjk_char_count": 232, "sentence_count": 4, "mean_sentence_length": 58.0, "sentence_length_std": 75.25, "punctuation_per_1000": 125.0, "particle_per_1000": 129.31, "modern_particle_per_1000": 64.66, "classical_particle_per_1000": 4.31, "four_char_per_1000": 206.9, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 261, "cjk_char_count": 232, "sentence_count": 4, "mean_sentence_length": 58.0, "sentence_length_std": 75.25, "punctuation_per_1000": 125.0, "particle_per_1000": 129.31, "modern_particle_per_1000": 60.34, "classical_particle_per_1000": 8.62, "four_char_per_1000": 206.9, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9827, "recall": 0.9827, "f1": 0.9827}, "marker_cosine_to_reference": 0.9948, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "translationese_long_de", "message": "“的”字链过长，可能有现代翻译腔", "count": 1, "examples": ["写一封信在你不过是绞去十分的一点的脑汁，用去两滴眼泪那么多的墨水，一张白白的信纸，一个和你走起路来的姿势一样方方正正的信封，费了五分钟那么宝贵的时间，贴上五分大洋吾党总理的邮票，可是倒免得我食不甘味，寝不安席，无心"]}, {"code": "modern_particle_density_high", "message": "现代虚词密度偏高，可能残留普通中文/翻译腔。", "count": 64.66, "examples": []}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "
### bare / offline-agent-letters-direct-v1 / pack=0.2.0
写一封信在你不过是绞去十分的一点的脑汁，用去两滴眼泪那末多的墨水，一张白白的信纸，一个和你走起路来的姿势一样方方正正的信封，费了五分钟那末宝贵的时间，贴上五分大洋吾党总理的邮票，可是倒免得我食不甘味，寝不安席，无心工作，厌世悲观，一会儿恨你，一会儿体谅你，一会儿发誓不再爱你，一会儿发誓无论你怎样待我不好，我总死心眼儿爱你，一会儿在想象里把你打了一顿，一会儿在想象里让你把我打了一顿，十足地神经错乱，肉麻而且可笑。你瞧，你何必一定要我发傻劲哩？就是你要证明你自己的不好，也有别的方法，何必不写信？因此，一、二、三，快写吧。
指标：{"output_metrics": {"char_count": 261, "cjk_char_count": 232, "sentence_count": 4, "mean_sentence_length": 58.0, "sentence_length_std": 75.25, "punctuation_per_1000": 125.0, "particle_per_1000": 125.0, "modern_particle_per_1000": 60.34, "classical_particle_per_1000": 4.31, "four_char_per_1000": 206.9, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 261, "cjk_char_count": 232, "sentence_count": 4, "mean_sentence_length": 58.0, "sentence_length_std": 75.25, "punctuation_per_1000": 125.0, "particle_per_1000": 129.31, "modern_particle_per_1000": 60.34, "classical_particle_per_1000": 8.62, "four_char_per_1000": 206.9, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9567, "recall": 0.9567, "f1": 0.9567}, "marker_cosine_to_reference": 0.9909, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "translationese_long_de", "message": "“的”字链过长，可能有现代翻译腔", "count": 1, "examples": ["写一封信在你不过是绞去十分的一点的脑汁，用去两滴眼泪那末多的墨水，一张白白的信纸，一个和你走起路来的姿势一样方方正正的信封，费了五分钟那末宝贵的时间，贴上五分大洋吾党总理的邮票，可是倒免得我食不甘味，寝不安席，无心"]}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence":
### generic / offline-agent-letters-generic-v1 / pack=0.2.0
写一封信在你不过是绞去十分的一点的脑汁，用去两滴眼泪那么多的墨水，一张白白的信纸，一个和你走起路来的姿势一样方方正正的信封，费了五分钟那么宝贵的时间，贴上五分大洋吾党总理的邮票，可是倒免得我食不甘味，寝不安席，无心工作，厌世悲观，一会儿恨你，一会儿体谅你，一会儿发誓不再爱你，一会儿发誓无论你怎样待我不好，我总死心眼儿爱你，一会儿在想象里把你打了一顿，一会儿在想象里让你把我打了一顿，十足地神经错乱，肉麻而且可笑。你瞧，你何必一定要我发傻劲呢？就是你要证明你自己的不好，也有别的方法，何必不写信？因此，一、二、三，快写吧。
指标：{"output_metrics": {"char_count": 261, "cjk_char_count": 232, "sentence_count": 4, "mean_sentence_length": 58.0, "sentence_length_std": 75.25, "punctuation_per_1000": 125.0, "particle_per_1000": 129.31, "modern_particle_per_1000": 64.66, "classical_particle_per_1000": 4.31, "four_char_per_1000": 206.9, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 261, "cjk_char_count": 232, "sentence_count": 4, "mean_sentence_length": 58.0, "sentence_length_std": 75.25, "punctuation_per_1000": 125.0, "particle_per_1000": 129.31, "modern_particle_per_1000": 60.34, "classical_particle_per_1000": 8.62, "four_char_per_1000": 206.9, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9827, "recall": 0.9827, "f1": 0.9827}, "marker_cosine_to_reference": 0.9948, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "translationese_long_de", "message": "“的”字链过长，可能有现代翻译腔", "count": 1, "examples": ["写一封信在你不过是绞去十分的一点的脑汁，用去两滴眼泪那么多的墨水，一张白白的信纸，一个和你走起路来的姿势一样方方正正的信封，费了五分钟那么宝贵的时间，贴上五分大洋吾党总理的邮票，可是倒免得我食不甘味，寝不安席，无心"]}, {"code": "modern_particle_density_high", "message": "现代虚词密度偏高，可能残留普通中文/翻译腔。", "count": 64.66, "examples": []}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "
### pack / offline-agent-rule-v1 / pack=0.2.0
写一封信在你不过是绞去十分的一点的脑汁，用去两滴眼泪那么多的墨水，一张白白的信纸，一个和你走起路来的姿势一样方方正正的信封，费了五分钟那么宝贵的时间，贴上五分大洋吾党总理的邮票，可是却免得我食不甘味，寝不安席，无心工作，厌世悲观，一会儿恨你，一会儿体谅你，一会儿发誓不再爱你，一会儿发誓无论你怎样待我不好，我总死心眼儿爱你，一会儿在想象里把你打了一顿，一会儿在想象里让你把我打了一顿，十足地神经错乱，肉麻而且可笑。你瞧，你何必一定要我发傻劲呢？便是你要证明你自己的不好，也有别的方法，何必不写信？因此，一、二、三，快写吧。
指标：{"output_metrics": {"char_count": 261, "cjk_char_count": 232, "sentence_count": 4, "mean_sentence_length": 58.0, "sentence_length_std": 75.25, "punctuation_per_1000": 125.0, "particle_per_1000": 125.0, "modern_particle_per_1000": 64.66, "classical_particle_per_1000": 4.31, "four_char_per_1000": 206.9, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 261, "cjk_char_count": 232, "sentence_count": 4, "mean_sentence_length": 58.0, "sentence_length_std": 75.25, "punctuation_per_1000": 125.0, "particle_per_1000": 129.31, "modern_particle_per_1000": 60.34, "classical_particle_per_1000": 8.62, "four_char_per_1000": 206.9, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9827, "recall": 0.9827, "f1": 0.9827}, "marker_cosine_to_reference": 0.9909, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "translationese_long_de", "message": "“的”字链过长，可能有现代翻译腔", "count": 1, "examples": ["写一封信在你不过是绞去十分的一点的脑汁，用去两滴眼泪那么多的墨水，一张白白的信纸，一个和你走起路来的姿势一样方方正正的信封，费了五分钟那么宝贵的时间，贴上五分大洋吾党总理的邮票，可是却免得我食不甘味，寝不安席，无心"]}, {"code": "modern_particle_density_high", "message": "现代虚词密度偏高，可能残留普通中文/翻译腔。", "count": 64.66, "examples": []}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "m

## 案例 2 / {'work': '【第拾贰卷】盼信心焦', 'chapter': '第［236］封 稽首', 'page': '1', 'segment_id': 'seg_67f8b67f09574f0abaf3a7cc17bc6c8f', 'chunk_index': 0}
- 输入：我希望你快些写信给我，好让我放心你已不恼我了。至少也得告诉我一声十个月不写信是从哪一天算起，好让我自即日起伫颈期待它的满期。我很欣幸你恼我得并不彻底，否则你会说永远不再写信给我的。既然不是彻底的恼，那么最好还是索性不恼，因为恕人者最快乐，而我也将感恩不尽，永远纪念你的好处。我不愿说保证以后不再有这种事发生，因为也许为了空间的时间的、心理的生理的、物理的化学的、形而上的形而下的、物质的精神的、个人的社会的种种关系，仍旧会身难自主。
- 参考译文：我希望你快些写信给我，好让我放心你已不恼我了。至少也得告诉我一声十个月不写信是从哪一天算起，好让我自即日起伫颈期待它的满期。我很欣幸你恼我得并不彻底，否则你会说永远不再写信给我的。既然不是彻底的恼，那么最好还是索性不恼，因为恕人者最快乐，而我也将感恩不尽，永远纪念你的好处。我不愿说保证以后不再有这种事发生，因为也许为了空间的时间的、心理的生理的、物理的化学的、形而上的形而下的、物质的精神的、个人的社会的种种关系，仍旧会身难自主。
### plain / local-rule-normalizer-v1 / pack=0.2.0
我希望你快些写信给我，好让我放心你已不恼我了。至少也得告诉我一声十个月不写信是从哪一天算起，好让我自即日起伫颈期待它的满期。我很欣幸你恼我得并不彻底，否则你会说永远不再写信给我的。既然不是彻底的恼，那么最好还是索性不恼，因为恕人者最快乐，而我也将感恩不尽，永远纪念你的好处。我不愿说保证以后不再有这种事发生，因为也许为了空间的时间的、心理的生理的、物理的化学的、形而上的形而下的、物质的精神的、个人的社会的种种关系，仍旧会身难自主。
指标：{"output_metrics": {"char_count": 216, "cjk_char_count": 197, "sentence_count": 5, "mean_sentence_length": 39.4, "sentence_length_std": 17.49, "punctuation_per_1000": 96.45, "particle_per_1000": 197.97, "modern_particle_per_1000": 91.37, "classical_particle_per_1000": 25.38, "four_char_per_1000": 218.27, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 216, "cjk_char_count": 197, "sentence_count": 5, "mean_sentence_length": 39.4, "sentence_length_std": 17.49, "punctuation_per_1000": 96.45, "particle_per_1000": 197.97, "modern_particle_per_1000": 91.37, "classical_particle_per_1000": 25.38, "four_char_per_1000": 218.27, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "translationese_long_de", "message": "“的”字链过长，可能有现代翻译腔", "count": 1, "examples": ["处。我不愿说保证以后不再有这种事发生，因为也许为了空间的时间的、心理的生理的、物理的化学的、形而上的形而下的、物质的精神的、个人的社会的种种关系，仍旧会身难自主。"]}, {"code": "modern_particle_density_high", "message": "现代虚词密度偏高，可能残留普通中文/翻译腔。", "count": 91.37, "examples": []}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_lat
### bare / offline-agent-letters-direct-v1 / pack=0.2.0
我希望你快些写信给我，好让我放心你已不恼我了。至少也得告诉我一声十个月不写信是从哪一天算起，好让我自即日起伫颈期待它的满期。我很欣幸你恼我得并不彻底，否则你会说永远不再写信给我的。既然不是彻底的恼，那末最好还是索性不恼，因为恕人者最快乐，而我也将感恩不尽，永远纪念你的好处。我不愿说保证以后不再有这种事发生，因为也许为了空间的时间的、心理的生理的、物理的化学的、形而上的形而下的、物质的精神的、个人的社会的种种关系，仍旧会身难自主。
指标：{"output_metrics": {"char_count": 216, "cjk_char_count": 197, "sentence_count": 5, "mean_sentence_length": 39.4, "sentence_length_std": 17.49, "punctuation_per_1000": 96.45, "particle_per_1000": 197.97, "modern_particle_per_1000": 91.37, "classical_particle_per_1000": 25.38, "four_char_per_1000": 218.27, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 216, "cjk_char_count": 197, "sentence_count": 5, "mean_sentence_length": 39.4, "sentence_length_std": 17.49, "punctuation_per_1000": 96.45, "particle_per_1000": 197.97, "modern_particle_per_1000": 91.37, "classical_particle_per_1000": 25.38, "four_char_per_1000": 218.27, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9898, "recall": 0.9898, "f1": 0.9898}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "translationese_long_de", "message": "“的”字链过长，可能有现代翻译腔", "count": 1, "examples": ["处。我不愿说保证以后不再有这种事发生，因为也许为了空间的时间的、心理的生理的、物理的化学的、形而上的形而下的、物质的精神的、个人的社会的种种关系，仍旧会身难自主。"]}, {"code": "modern_particle_density_high", "message": "现代虚词密度偏高，可能残留普通中文/翻译腔。", "count": 91.37, "examples": []}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "mi
### generic / offline-agent-letters-generic-v1 / pack=0.2.0
我希望你快些写信给我，好让我放心你已不恼我了。至少也得告诉我一声十个月不写信是从哪一天算起，好让我自即日起伫颈期待它的满期。我颇欣幸你恼我得并不彻底，否则你会说永远不再写信给我的。既然不是彻底的恼，那么最好还是索性不恼，因恕人者最快乐，而我也将感恩不尽，永远纪念你的好处。我不愿说保证以后不再有这种事发生，因也许为了空间的时间的、心理的生理的、物理的化学的、形而上的形而下的、物质的精神的、个人的社会的种种关系，仍旧会身难自主。
指标：{"output_metrics": {"char_count": 214, "cjk_char_count": 195, "sentence_count": 5, "mean_sentence_length": 39.0, "sentence_length_std": 17.1, "punctuation_per_1000": 97.44, "particle_per_1000": 174.36, "modern_particle_per_1000": 92.31, "classical_particle_per_1000": 25.64, "four_char_per_1000": 210.26, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 216, "cjk_char_count": 197, "sentence_count": 5, "mean_sentence_length": 39.4, "sentence_length_std": 17.49, "punctuation_per_1000": 96.45, "particle_per_1000": 197.97, "modern_particle_per_1000": 91.37, "classical_particle_per_1000": 25.38, "four_char_per_1000": 218.27, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9794, "recall": 0.9694, "f1": 0.9744}, "marker_cosine_to_reference": 0.9853, "length_ratio_to_input": 0.991, "forbidden_hits": [{"code": "translationese_long_de", "message": "“的”字链过长，可能有现代翻译腔", "count": 1, "examples": ["好处。我不愿说保证以后不再有这种事发生，因也许为了空间的时间的、心理的生理的、物理的化学的、形而上的形而下的、物质的精神的、个人的社会的种种关系，仍旧会身难自主。"]}, {"code": "modern_particle_density_high", "message": "现代虚词密度偏高，可能残留普通中文/翻译腔。", "count": 92.31, "examples": []}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [],
### pack / offline-agent-rule-v1 / pack=0.2.0
我希望你快些写信给我，好让我放心你已不恼我了。至少也得告诉我一声十个月不写信是从哪一天算起，好让我自即日起伫颈期待它的满期。我很欣幸你恼我得并不彻底，否则你会说永远不再写信给我的。既然不是彻底的恼，那么最好还是索性不恼，因为恕人者最快乐，而我也将感恩不尽，永远纪念你的好处。我不愿说保证以后不再有这种事发生，因为也许为了空间的时间的、心理的生理的、物理的化学的、形而上的形而下的、物质的精神的、个人的社会的种种关系，仍旧会身难自主。
指标：{"output_metrics": {"char_count": 216, "cjk_char_count": 197, "sentence_count": 5, "mean_sentence_length": 39.4, "sentence_length_std": 17.49, "punctuation_per_1000": 96.45, "particle_per_1000": 197.97, "modern_particle_per_1000": 91.37, "classical_particle_per_1000": 25.38, "four_char_per_1000": 218.27, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 216, "cjk_char_count": 197, "sentence_count": 5, "mean_sentence_length": 39.4, "sentence_length_std": 17.49, "punctuation_per_1000": 96.45, "particle_per_1000": 197.97, "modern_particle_per_1000": 91.37, "classical_particle_per_1000": 25.38, "four_char_per_1000": 218.27, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "translationese_long_de", "message": "“的”字链过长，可能有现代翻译腔", "count": 1, "examples": ["处。我不愿说保证以后不再有这种事发生，因为也许为了空间的时间的、心理的生理的、物理的化学的、形而上的形而下的、物质的精神的、个人的社会的种种关系，仍旧会身难自主。"]}, {"code": "modern_particle_density_high", "message": "现代虚词密度偏高，可能残留普通中文/翻译腔。", "count": 91.37, "examples": []}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_lat

## 案例 3 / {'work': '【第拾贰卷】盼信心焦', 'chapter': '第［236］封 稽首', 'page': '1', 'segment_id': 'seg_166f1c40e21649268a54a9c1bb53f86c', 'chunk_index': 0}
- 输入：叔本华说得好，“人类是环境的奴”（叔本华并没有说过这句肤浅的话，至少我不曾读过叔本华，不知道他曾说过这句话）。但为了对你表示最大的忠诚与感激起见，总将竭力避免此等事件的再发生，如果不幸而力有未逮，则惟有等待挨骂一顿，之后复为君臣如初，此则私心的所企祷而无任拜悚者。否则的话，我虽不至于幼稚过火得向你说“人生无趣，四大皆空，一切有为法，如梦幻泡影，Vanity，vanity，all is vanity (2) ，行将自杀以谢君”。当然也不至于sophisticated (3) 得喝香槟酒，搂舞女以消忧。
- 参考译文：叔本华说得好，“人类是环境之奴”（叔本华并没有说过这句肤浅的话，至少我不曾读过叔本华，不知道他曾说过这句话）也。但为了对你表示最大的忠诚与感激起见，总将竭力避免此等事件之再发生，倘不幸而力有未逮，则惟有等待挨骂一顿，之后复为君臣如初，此则私心之所企祷而无任拜悚者也。否则的话，我虽不至于幼稚过火得向你说“人生无趣，四大皆空，一切有为法，如梦幻泡影，Vanity，vanity，all is vanity (2) ，行将自杀以谢君”。当然也不至于sophisticated (3) 得喝香槟酒，搂舞女以消忧。
### plain / local-rule-normalizer-v1 / pack=0.2.0
叔本华说得好，“人类是环境的奴”（叔本华并没有说过这句肤浅的话，至少我不曾读过叔本华，不知道他曾说过这句话）。但为了对你表示最大的忠诚与感激起见，总将竭力避免此等事件的再发生，如果不幸而力有未逮，则惟有等待挨骂一顿，之后复为君臣如初，此则私心的所企祷而无任拜悚者。否则的话，我虽不至于幼稚过火得向你说“人生无趣，四大皆空，一切有为法，如梦幻泡影，Vanity，vanity，all is vanity (2) ，行将自杀以谢君”。当然也不至于sophisticated (3) 得喝香槟酒，搂舞女以消忧。
指标：{"output_metrics": {"char_count": 246, "cjk_char_count": 177, "sentence_count": 4, "mean_sentence_length": 44.25, "sentence_length_std": 19.18, "punctuation_per_1000": 175.14, "particle_per_1000": 209.04, "modern_particle_per_1000": 39.55, "classical_particle_per_1000": 39.55, "four_char_per_1000": 209.04, "dialogue_ratio": 0.297}, "reference_metrics": {"char_count": 247, "cjk_char_count": 178, "sentence_count": 4, "mean_sentence_length": 44.5, "sentence_length_std": 19.22, "punctuation_per_1000": 174.16, "particle_per_1000": 213.48, "modern_particle_per_1000": 22.47, "classical_particle_per_1000": 67.42, "four_char_per_1000": 207.87, "dialogue_ratio": 0.296}, "char_bigram_f1": {"precision": 0.9375, "recall": 0.9322, "f1": 0.9348}, "marker_cosine_to_reference": 0.8948, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-001", "trigger": "的", "evidence": "之"}], "evidence_misses": [{"rule_code": "R-ALIGN-010", "trigger": "了", "expected_evidence": "矣", "source": "【第玖卷
### bare / offline-agent-letters-direct-v1 / pack=0.2.0
叔本华说得好，“人类是环境的奴”（叔本华并没有说过这句肤浅的话，至少我不曾读过叔本华，不晓得他曾说过这句话）。但为了对你表示最大的忠诚与感激起见，总将竭力避免此等事件的再发生，倘不幸而力有未逮，则惟有等待挨骂一顿，之后复为君臣如初，此则私心的所企祷而无任拜悚者。否则的话，我虽不至于幼稚过火得向你说“人生无趣，四大皆空，一切有为法，如梦幻泡影，Vanity，vanity，all is vanity (2) ，行将自杀以谢君”。当然也不至于sophisticated (3) 得喝香槟酒，搂舞女以消忧。
指标：{"output_metrics": {"char_count": 245, "cjk_char_count": 176, "sentence_count": 4, "mean_sentence_length": 44.0, "sentence_length_std": 18.83, "punctuation_per_1000": 176.14, "particle_per_1000": 204.55, "modern_particle_per_1000": 39.77, "classical_particle_per_1000": 39.77, "four_char_per_1000": 210.23, "dialogue_ratio": 0.298}, "reference_metrics": {"char_count": 247, "cjk_char_count": 178, "sentence_count": 4, "mean_sentence_length": 44.5, "sentence_length_std": 19.22, "punctuation_per_1000": 174.16, "particle_per_1000": 213.48, "modern_particle_per_1000": 22.47, "classical_particle_per_1000": 67.42, "four_char_per_1000": 207.87, "dialogue_ratio": 0.296}, "char_bigram_f1": {"precision": 0.9371, "recall": 0.9266, "f1": 0.9318}, "marker_cosine_to_reference": 0.8964, "length_ratio_to_input": 0.996, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-001", "trigger": "的", "evidence": "之"}, {"rule_code": "R-ALIGN-011", "trigger": "知道", "evidence": "晓得"}, {"rule_code": "R-ALIGN-009", "trigger": "
### generic / offline-agent-letters-generic-v1 / pack=0.2.0
叔本华说得好，“人类是环境的奴”（叔本华并并无说过这句肤浅的话，至少我不曾读过叔本华，不晓得他曾说过这句话）。但为了对你表示最大的忠诚与感激起见，总将竭力避免此等事件的再发生，如果不幸而力有未逮，则惟有等待挨骂一顿，之后复为君臣如初，此则私心的所企祷而无任拜悚者。否则的话，我虽不至于幼稚过火得向你说“人生无趣，四大皆空，一切有为法，如梦幻泡影，Vanity，vanity，all is vanity (2) ，行将自杀以谢君”。当然也不至于sophisticated (3) 得喝香槟酒，搂舞女以消忧。
指标：{"output_metrics": {"char_count": 246, "cjk_char_count": 177, "sentence_count": 4, "mean_sentence_length": 44.25, "sentence_length_std": 19.18, "punctuation_per_1000": 175.14, "particle_per_1000": 209.04, "modern_particle_per_1000": 39.55, "classical_particle_per_1000": 39.55, "four_char_per_1000": 209.04, "dialogue_ratio": 0.297}, "reference_metrics": {"char_count": 247, "cjk_char_count": 178, "sentence_count": 4, "mean_sentence_length": 44.5, "sentence_length_std": 19.22, "punctuation_per_1000": 174.16, "particle_per_1000": 213.48, "modern_particle_per_1000": 22.47, "classical_particle_per_1000": 67.42, "four_char_per_1000": 207.87, "dialogue_ratio": 0.296}, "char_bigram_f1": {"precision": 0.9034, "recall": 0.8983, "f1": 0.9008}, "marker_cosine_to_reference": 0.8948, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-001", "trigger": "的", "evidence": "之"}, {"rule_code": "R-ALIGN-011", "trigger": "知道", "evidence": "晓得"}], "evidence_misses": [{"rule_code": "R-ALIG
### pack / offline-agent-rule-v1 / pack=0.2.0
叔本华说得好，“人类是环境的奴”（叔本华并没有说过这句肤浅的话，至少我不曾读过叔本华，不知道他曾说过这句话）。但为了对你表示最大的忠诚与感激起见，总将竭力避免此等事件的再发生，如果不幸而力有未逮，则惟有等待挨骂一顿，之后复为君臣如初，此则私心的所企祷而无任拜悚者。否则的话，我虽不至于幼稚过火得向你说“人生无趣，四大皆空，一切有为法，如梦幻泡影，Vanity，vanity，all is vanity (2) ，行将自杀以谢君”。当然也不至于sophisticated (3) 得喝香槟酒，搂舞女以消忧。
指标：{"output_metrics": {"char_count": 246, "cjk_char_count": 177, "sentence_count": 4, "mean_sentence_length": 44.25, "sentence_length_std": 19.18, "punctuation_per_1000": 175.14, "particle_per_1000": 209.04, "modern_particle_per_1000": 39.55, "classical_particle_per_1000": 39.55, "four_char_per_1000": 209.04, "dialogue_ratio": 0.297}, "reference_metrics": {"char_count": 247, "cjk_char_count": 178, "sentence_count": 4, "mean_sentence_length": 44.5, "sentence_length_std": 19.22, "punctuation_per_1000": 174.16, "particle_per_1000": 213.48, "modern_particle_per_1000": 22.47, "classical_particle_per_1000": 67.42, "four_char_per_1000": 207.87, "dialogue_ratio": 0.296}, "char_bigram_f1": {"precision": 0.9375, "recall": 0.9322, "f1": 0.9348}, "marker_cosine_to_reference": 0.8948, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-001", "trigger": "的", "evidence": "之"}], "evidence_misses": [{"rule_code": "R-ALIGN-010", "trigger": "了", "expected_evidence": "矣", "source": "【第玖卷

## 案例 4 / {'work': '【第拾贰卷】盼信心焦', 'chapter': '第［236］封 稽首', 'page': '1', 'segment_id': 'seg_194c264960af4aed8d85690cbe413a2e', 'chunk_index': 0}
- 输入：但我这奇怪的我会无聊得狂吃东西，以至于生了胃病，是或有可能的。虽然也许现在你要咒我呕血，但真呕血之后，你一定要悔恨；同样你也决不真的希望我生胃病的是不是？太阳、月亮、火炉、钢笔、牛津简明字典，一起为我证明我对于你的忠心永无变更，不胜诚惶诚恐的至，臣稽首。
- 参考译文：但我这奇怪的我会无聊得狂吃东西，以至于生了胃病，是或有可能的。虽然也许现在你要咒我呕血，但真呕血之后，你一定要悔恨；同样你也决不真的希望我生胃病的是不是？太阳、月亮、火炉、钢笔、牛津简明字典，一起为我证明我对于你的忠心永无变更，不胜诚惶诚恐之至，臣稽首。
### plain / local-rule-normalizer-v1 / pack=0.2.0
但我这奇怪的我会无聊得狂吃东西，以至于生了胃病，是或有可能的。虽然也许现在你要咒我呕血，但真呕血之后，你一定要悔恨；同样你也决不真的希望我生胃病的是不是？太阳、月亮、火炉、钢笔、牛津简明字典，一起为我证明我对于你的忠心永无变更，不胜诚惶诚恐的至，臣稽首。
指标：{"output_metrics": {"char_count": 127, "cjk_char_count": 112, "sentence_count": 4, "mean_sentence_length": 28.0, "sentence_length_std": 8.83, "punctuation_per_1000": 133.93, "particle_per_1000": 178.57, "modern_particle_per_1000": 62.5, "classical_particle_per_1000": 53.57, "four_char_per_1000": 187.5, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 127, "cjk_char_count": 112, "sentence_count": 4, "mean_sentence_length": 28.0, "sentence_length_std": 8.83, "punctuation_per_1000": 133.93, "particle_per_1000": 178.57, "modern_particle_per_1000": 53.57, "classical_particle_per_1000": 62.5, "four_char_per_1000": 187.5, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.982, "recall": 0.982, "f1": 0.982}, "marker_cosine_to_reference": 0.9851, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "modern_particle_density_high", "message": "现代虚词密度偏高，可能残留普通中文/翻译腔。", "count": 62.5, "examples": []}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-001", "trigger": "的", "evidence": "之"}], "evidence_mi
### bare / offline-agent-letters-direct-v1 / pack=0.2.0
但我这奇怪的我会无聊得狂吃东西，以至于生了胃病，是或有可能的。虽然也许现在你要咒我呕血，但真呕血之后，你一定要悔恨；同样你也决不真的希望我生胃病的是不是？太阳、月亮、火炉、钢笔、牛津简明字典，一起为我证明我对于你的忠心永无变更，不胜诚惶诚恐的至，臣稽首。
指标：{"output_metrics": {"char_count": 127, "cjk_char_count": 112, "sentence_count": 4, "mean_sentence_length": 28.0, "sentence_length_std": 8.83, "punctuation_per_1000": 133.93, "particle_per_1000": 178.57, "modern_particle_per_1000": 62.5, "classical_particle_per_1000": 53.57, "four_char_per_1000": 187.5, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 127, "cjk_char_count": 112, "sentence_count": 4, "mean_sentence_length": 28.0, "sentence_length_std": 8.83, "punctuation_per_1000": 133.93, "particle_per_1000": 178.57, "modern_particle_per_1000": 53.57, "classical_particle_per_1000": 62.5, "four_char_per_1000": 187.5, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.982, "recall": 0.982, "f1": 0.982}, "marker_cosine_to_reference": 0.9851, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "modern_particle_density_high", "message": "现代虚词密度偏高，可能残留普通中文/翻译腔。", "count": 62.5, "examples": []}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-001", "trigger": "的", "evidence": "之"}], "evidence_mi
### generic / offline-agent-letters-generic-v1 / pack=0.2.0
但我这奇怪的我会无聊得狂吃东西，以至于生了胃病，是或有可能的。虽然也许近来你要咒我呕血，但真呕血之后，你一定要悔恨；同样你也决不真的希望我生胃病的是不是？太阳、月亮、火炉、钢笔、牛津简明字典，一起为我证明我对于你的忠心永无变更，不胜诚惶诚恐的至，臣稽首。
指标：{"output_metrics": {"char_count": 127, "cjk_char_count": 112, "sentence_count": 4, "mean_sentence_length": 28.0, "sentence_length_std": 8.83, "punctuation_per_1000": 133.93, "particle_per_1000": 160.71, "modern_particle_per_1000": 62.5, "classical_particle_per_1000": 53.57, "four_char_per_1000": 187.5, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 127, "cjk_char_count": 112, "sentence_count": 4, "mean_sentence_length": 28.0, "sentence_length_std": 8.83, "punctuation_per_1000": 133.93, "particle_per_1000": 178.57, "modern_particle_per_1000": 53.57, "classical_particle_per_1000": 62.5, "four_char_per_1000": 187.5, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.955, "recall": 0.955, "f1": 0.955}, "marker_cosine_to_reference": 0.9663, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "modern_particle_density_high", "message": "现代虚词密度偏高，可能残留普通中文/翻译腔。", "count": 62.5, "examples": []}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-001", "trigger": "的", "evidence": "之"}], "evidence_mi
### pack / offline-agent-rule-v1 / pack=0.2.0
但我这奇怪的我会无聊得狂吃东西，以至于生了胃病，是或有可能的。虽然也许现在你要咒我呕血，但真呕血之后，你一定要悔恨；同样你也决不真的希望我生胃病的是不是？太阳、月亮、火炉、钢笔、牛津简明字典，一起为我证明我对于你的忠心永无变更，不胜诚惶诚恐的至，臣稽首。
指标：{"output_metrics": {"char_count": 127, "cjk_char_count": 112, "sentence_count": 4, "mean_sentence_length": 28.0, "sentence_length_std": 8.83, "punctuation_per_1000": 133.93, "particle_per_1000": 178.57, "modern_particle_per_1000": 62.5, "classical_particle_per_1000": 53.57, "four_char_per_1000": 187.5, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 127, "cjk_char_count": 112, "sentence_count": 4, "mean_sentence_length": 28.0, "sentence_length_std": 8.83, "punctuation_per_1000": 133.93, "particle_per_1000": 178.57, "modern_particle_per_1000": 53.57, "classical_particle_per_1000": 62.5, "four_char_per_1000": 187.5, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.982, "recall": 0.982, "f1": 0.982}, "marker_cosine_to_reference": 0.9851, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "modern_particle_density_high", "message": "现代虚词密度偏高，可能残留普通中文/翻译腔。", "count": 62.5, "examples": []}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-001", "trigger": "的", "evidence": "之"}], "evidence_mi

## 案例 5 / {'work': '【第拾贰卷】盼信心焦', 'chapter': '第［237］封 捣蛋', 'page': '1', 'segment_id': 'seg_650de48a035e4ae5b114b37c1d6786aa', 'chunk_index': 0}
- 输入：去年有一个时候我专门跟我案头的格言日历捣蛋：
- 参考译文：去年有一个时候我专门跟我案头的格言日历捣蛋：
### plain / local-rule-normalizer-v1 / pack=0.2.0
去年有一个时候我专门跟我案头的格言日历捣蛋：
指标：{"output_metrics": {"char_count": 22, "cjk_char_count": 21, "sentence_count": 1, "mean_sentence_length": 21.0, "sentence_length_std": 0.0, "punctuation_per_1000": 47.62, "particle_per_1000": 47.62, "modern_particle_per_1000": 47.62, "classical_particle_per_1000": 0.0, "four_char_per_1000": 238.1, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 22, "cjk_char_count": 21, "sentence_count": 1, "mean_sentence_length": 21.0, "sentence_length_std": 0.0, "punctuation_per_1000": 47.62, "particle_per_1000": 47.62, "modern_particle_per_1000": 47.62, "classical_particle_per_1000": 0.0, "four_char_per_1000": 238.1, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-001", "trigger": "的", "expected_evidence": "之", "source": "【第拾壹卷】爱至永恒 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "miss_count": 1,
### bare / offline-agent-letters-direct-v1 / pack=0.2.0
去年有一个时候我专门跟我案头的格言日历捣蛋：
指标：{"output_metrics": {"char_count": 22, "cjk_char_count": 21, "sentence_count": 1, "mean_sentence_length": 21.0, "sentence_length_std": 0.0, "punctuation_per_1000": 47.62, "particle_per_1000": 47.62, "modern_particle_per_1000": 47.62, "classical_particle_per_1000": 0.0, "four_char_per_1000": 238.1, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 22, "cjk_char_count": 21, "sentence_count": 1, "mean_sentence_length": 21.0, "sentence_length_std": 0.0, "punctuation_per_1000": 47.62, "particle_per_1000": 47.62, "modern_particle_per_1000": 47.62, "classical_particle_per_1000": 0.0, "four_char_per_1000": 238.1, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-001", "trigger": "的", "expected_evidence": "之", "source": "【第拾壹卷】爱至永恒 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "miss_count": 1,
### generic / offline-agent-letters-generic-v1 / pack=0.2.0
去年有一个时候我专门跟我案头的格言日历捣蛋：
指标：{"output_metrics": {"char_count": 22, "cjk_char_count": 21, "sentence_count": 1, "mean_sentence_length": 21.0, "sentence_length_std": 0.0, "punctuation_per_1000": 47.62, "particle_per_1000": 47.62, "modern_particle_per_1000": 47.62, "classical_particle_per_1000": 0.0, "four_char_per_1000": 238.1, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 22, "cjk_char_count": 21, "sentence_count": 1, "mean_sentence_length": 21.0, "sentence_length_std": 0.0, "punctuation_per_1000": 47.62, "particle_per_1000": 47.62, "modern_particle_per_1000": 47.62, "classical_particle_per_1000": 0.0, "four_char_per_1000": 238.1, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-001", "trigger": "的", "expected_evidence": "之", "source": "【第拾壹卷】爱至永恒 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "miss_count": 1,
### pack / offline-agent-rule-v1 / pack=0.2.0
去年有一个时候我专门跟我案头的格言日历捣蛋：
指标：{"output_metrics": {"char_count": 22, "cjk_char_count": 21, "sentence_count": 1, "mean_sentence_length": 21.0, "sentence_length_std": 0.0, "punctuation_per_1000": 47.62, "particle_per_1000": 47.62, "modern_particle_per_1000": 47.62, "classical_particle_per_1000": 0.0, "four_char_per_1000": 238.1, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 22, "cjk_char_count": 21, "sentence_count": 1, "mean_sentence_length": 21.0, "sentence_length_std": 0.0, "punctuation_per_1000": 47.62, "particle_per_1000": 47.62, "modern_particle_per_1000": 47.62, "classical_particle_per_1000": 0.0, "four_char_per_1000": 238.1, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-001", "trigger": "的", "expected_evidence": "之", "source": "【第拾壹卷】爱至永恒 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "miss_count": 1,

## 案例 6 / {'work': '【第拾贰卷】盼信心焦', 'chapter': '第［237］封 捣蛋', 'page': '1', 'segment_id': 'seg_3fc15f1aeabc4d8d9319033e4eb20a84', 'chunk_index': 0}
- 输入：四月廿九：醇酒与妇人是痛苦的原因。，玛歇尔（痛苦是醇酒与妇人的原因。）
- 参考译文：四月廿九：醇酒与妇人是痛苦之原因。——玛歇尔（痛苦是醇酒与妇人之原因。）
### plain / local-rule-normalizer-v1 / pack=0.2.0
四月廿九：醇酒与妇人是痛苦的原因。，玛歇尔（痛苦是醇酒与妇人的原因。）
指标：{"output_metrics": {"char_count": 35, "cjk_char_count": 29, "sentence_count": 2, "mean_sentence_length": 14.5, "sentence_length_std": 0.5, "punctuation_per_1000": 206.9, "particle_per_1000": 206.9, "modern_particle_per_1000": 68.97, "classical_particle_per_1000": 0.0, "four_char_per_1000": 172.41, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 36, "cjk_char_count": 29, "sentence_count": 2, "mean_sentence_length": 14.5, "sentence_length_std": 0.5, "punctuation_per_1000": 241.38, "particle_per_1000": 206.9, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 68.97, "four_char_per_1000": 172.41, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.8571, "recall": 0.8571, "f1": 0.8571}, "marker_cosine_to_reference": 0.5774, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "modern_particle_density_high", "message": "现代虚词密度偏高，可能残留普通中文/翻译腔。", "count": 68.97, "examples": []}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-001", "trigger": "的", "expected_evi
### bare / offline-agent-letters-direct-v1 / pack=0.2.0
四月廿九：醇酒与妇人是痛苦的原因。，玛歇尔（痛苦是醇酒与妇人的原因。）
指标：{"output_metrics": {"char_count": 35, "cjk_char_count": 29, "sentence_count": 2, "mean_sentence_length": 14.5, "sentence_length_std": 0.5, "punctuation_per_1000": 206.9, "particle_per_1000": 206.9, "modern_particle_per_1000": 68.97, "classical_particle_per_1000": 0.0, "four_char_per_1000": 172.41, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 36, "cjk_char_count": 29, "sentence_count": 2, "mean_sentence_length": 14.5, "sentence_length_std": 0.5, "punctuation_per_1000": 241.38, "particle_per_1000": 206.9, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 68.97, "four_char_per_1000": 172.41, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.8571, "recall": 0.8571, "f1": 0.8571}, "marker_cosine_to_reference": 0.5774, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "modern_particle_density_high", "message": "现代虚词密度偏高，可能残留普通中文/翻译腔。", "count": 68.97, "examples": []}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-001", "trigger": "的", "expected_evi
### generic / offline-agent-letters-generic-v1 / pack=0.2.0
四月廿九：醇酒与妇人是痛苦的原因。，玛歇尔（痛苦是醇酒与妇人的原因。）
指标：{"output_metrics": {"char_count": 35, "cjk_char_count": 29, "sentence_count": 2, "mean_sentence_length": 14.5, "sentence_length_std": 0.5, "punctuation_per_1000": 206.9, "particle_per_1000": 206.9, "modern_particle_per_1000": 68.97, "classical_particle_per_1000": 0.0, "four_char_per_1000": 172.41, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 36, "cjk_char_count": 29, "sentence_count": 2, "mean_sentence_length": 14.5, "sentence_length_std": 0.5, "punctuation_per_1000": 241.38, "particle_per_1000": 206.9, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 68.97, "four_char_per_1000": 172.41, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.8571, "recall": 0.8571, "f1": 0.8571}, "marker_cosine_to_reference": 0.5774, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "modern_particle_density_high", "message": "现代虚词密度偏高，可能残留普通中文/翻译腔。", "count": 68.97, "examples": []}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-001", "trigger": "的", "expected_evi
### pack / offline-agent-rule-v1 / pack=0.2.0
四月廿九：醇酒与妇人是痛苦的原因。，玛歇尔（痛苦是醇酒与妇人的原因。）
指标：{"output_metrics": {"char_count": 35, "cjk_char_count": 29, "sentence_count": 2, "mean_sentence_length": 14.5, "sentence_length_std": 0.5, "punctuation_per_1000": 206.9, "particle_per_1000": 206.9, "modern_particle_per_1000": 68.97, "classical_particle_per_1000": 0.0, "four_char_per_1000": 172.41, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 36, "cjk_char_count": 29, "sentence_count": 2, "mean_sentence_length": 14.5, "sentence_length_std": 0.5, "punctuation_per_1000": 241.38, "particle_per_1000": 206.9, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 68.97, "four_char_per_1000": 172.41, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.8571, "recall": 0.8571, "f1": 0.8571}, "marker_cosine_to_reference": 0.5774, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "modern_particle_density_high", "message": "现代虚词密度偏高，可能残留普通中文/翻译腔。", "count": 68.97, "examples": []}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-001", "trigger": "的", "expected_evi

# 失败案例
[
  {
    "case_index": 1,
    "locator": {
      "work": "【第拾贰卷】盼信心焦",
      "chapter": "第［235］封 傻劲",
      "page": "1",
      "segment_id": "seg_9c145442da9d4ab9a806fdfefa0f9f79",
      "chunk_index": 0
    },
    "output_id": "out_1fbbfc3fec57435f948a08654359fba2",
    "reasons": [
      "命中机械古雅/翻译腔等反面模式。",
      "多条规则词形证据未命中（3），需人工判断是否为合理变化。"
    ],
    "input_excerpt": "写一封信在你不过是绞去十分的一点的脑汁，用去两滴眼泪那么多的墨水，一张白白的信纸，一个和你走起路来的姿势一样方方正正的信封，费了五分钟那么宝贵的时间，贴上五分大洋吾党总理的邮票，可是倒免得我食不甘味，寝不安席，无心工作，厌世悲观，一会儿恨你，一会儿体谅你，一会儿发誓不再爱你，一会儿发誓无论你怎样待我不好，我总死心眼儿爱你，一会儿在想象里把你打了一顿，一会儿在想象里让你把我打了一顿，十足地神经错乱，肉麻而且可笑。你瞧，你何必一定要我发傻劲呢？就是你要证明你自己的不好，也有别的方法，何必不写信？因此，一、二、三，快写吧。",
    "reference_excerpt": "写一封信在你不过是绞去十分之一点的脑汁，用去两滴眼泪那么多的墨水，一张白白的信纸，一个和你走起路来的姿势一样方方正正的信封，费了五分钟那么宝贵的时间，贴上五分大洋吾党总理的邮票，可是却免得我食不甘味，寝不安席，无心工作，厌世悲观，一会儿恨你，一会儿体谅你，一会儿发誓不再爱你，一会儿发誓无论你怎样待我不好，我总死心眼儿爱你，一会儿在想象里把你打了一顿，一会儿在想象里让你把我打了一顿，十足地神经错乱，肉麻而且可笑。你瞧，你何必一定要我发傻劲呢？就是你要证明你自己的不好，也有别的方法，何必不写信？因此，一、二、三，快写吧。",
    "output_excerpt": "写一封信在你不过是绞去十分的一点的脑汁，用去两滴眼泪那么多的墨水，一张白白的信纸，一个和你走起路来的姿势一样方方正正的信封，费了五分钟那么宝贵的时间，贴上五分大洋吾党总理的邮票，可是却免得我食不甘味，寝不安席，无心工作，厌世悲观，一会儿恨你，一会儿体谅你，一会儿发誓不再爱你，一会儿发誓无论你怎样待我不好，我总死心眼儿爱你，一会儿在想象里把你打了一顿，一会儿在想象里让你把我打了一顿，十足地神经错乱，肉麻而且可笑。你瞧，你何必一定要我发傻劲呢？便是你要证明你自己的不好，也有别的方法，何必不写信？因此，一、二、三，快写吧。",
    "retrieved_rule_ids": [
      "R-ALIGN-002",
      "R-ALIGN-004",
      "R-ALIGN-001",
      "R-ALIGN-003",
      "R-SCENE-DIALOGUE"
    ],
    "retrieved_exemplar_ids": [
      "ex_1423d83945bc4134b982ccba613c4362",
      "ex_f74e65b90d88493a83052143fb9933a5",
      "ex_d9c05f68bf7149d3bec401d06ae32040",
      "ex_d4ca2dd4abbd47888e18ef5fb7171dbf",
      "ex_bdfe88b51762405d96d7fb01a0ee8c6f"
    ]
  },
  {
    "case_index": 2,
    "locator": {
      "work": "【第拾贰卷】盼信心焦",
      "chapter": "第［236］封 稽首",
      "page": "1",
      "segment_id": "seg_67f8b67f09574f0abaf3a7cc17bc6c8f",
      "chunk_index": 0
    },
    "output_id": "out_411a70d6aea648e8b4940c8874e4eab1",
    "reasons": [
      "命中机械古雅/翻译腔等反面模式。"
    ],
    "input_excerpt": "我希望你快些写信给我，好让我放心你已不恼我了。至少也得告诉我一声十个月不写信是从哪一天算起，好让我自即日起伫颈期待它的满期。我很欣幸你恼我得并不彻底，否则你会说永远不再写信给我的。既然不是彻底的恼，那么最好还是索性不恼，因为恕人者最快乐，而我也将感恩不尽，永远纪念你的好处。我不愿说保证以后不再有这种事发生，因为也许为了空间的时间的、心理的生理的、物理的化学的、形而上的形而下的、物质的精神的、个人的社会的种种关系，仍旧会身难自主。",
    "reference_excerpt": "我希望你快些写信给我，好让我放心你已不恼我了。至少也得告诉我一声十个月不写信是从哪一天算起，好让我自即日起伫颈期待它的满期。我很欣幸你恼我得并不彻底，否则你会说永远不再写信给我的。既然不是彻底的恼，那么最好还是索性不恼，因为恕人者最快乐，而我也将感恩不尽，永远纪念你的好处。我不愿说保证以后不再有这种事发生，因为也许为了空间的时间的、心理的生理的、物理的化学的、形而上的形而下的、物质的精神的、个人的社会的种种关系，仍旧会身难自主。",
    "output_excerpt": "我希望你快些写信给我，好让我放心你已不恼我了。至少也得告诉我一声十个月不写信是从哪一天算起，好让我自即日起伫颈期待它的满期。我很欣幸你恼我得并不彻底，否则你会说永远不再写信给我的。既然不是彻底的恼，那么最好还是索性不恼，因为恕人者最快乐，而我也将感恩不尽，永远纪念你的好处。我不愿说保证以后不再有这种事发生，因为也许为了空间的时间的、心理的生理的、物理的化学的、形而上的形而下的、物质的精神的、个人的社会的种种关系，仍旧会身难自主。",
    "retrieved_rule_ids": [
      "R-ALIGN-001",
      "R-ALIGN-002",
      "R-ALIGN-004",
      "R-ALIGN-003",
      "R-SCENE-DIALOGUE"
    ],
    "retrieved_exemplar_ids": [
      "ex_7eff94298694485da8ace6ca590fb3b5",
      "ex_f74e65b90d88493a83052143fb9933a5",
      "ex_1423d83945bc4134b982ccba613c4362",
      "ex_0145982d9da047a4927fbb2f4c721590",
      "ex_b0a182c9cfbe4f87b2cf876c367dfdfe"
    ]
  },
  {
    "case_index": 3,
    "locator": {
      "work": "【第拾贰卷】盼信心焦",
      "chapter": "第［236］封 稽首",
      "page": "1",
      "segment_id": "seg_166f1c40e21649268a54a9c1bb53f86c",
      "chunk_index": 0
    },
    "output_id": "out_f3f87275370146819c39b99327e2a432",
    "reasons": [
      "多条规则词形证据未命中（4），需人工判断是否为合理变化。"
    ],
    "input_excerpt": "叔本华说得好，“人类是环境的奴”（叔本华并没有说过这句肤浅的话，至少我不曾读过叔本华，不知道他曾说过这句话）。但为了对你表示最大的忠诚与感激起见，总将竭力避免此等事件的再发生，如果不幸而力有未逮，则惟有等待挨骂一顿，之后复为君臣如初，此则私心的所企祷而无任拜悚者。否则的话，我虽不至于幼稚过火得向你说“人生无趣，四大皆空，一切有为法，如梦幻泡影，Vanity，vanity，all is vanity (2) ，行将自杀以谢君”。当然也不至于sophisticated (3) 得喝香槟酒，搂舞女以消忧。",
    "reference_excerpt": "叔本华说得好，“人类是环境之奴”（叔本华并没有说过这句肤浅的话，至少我不曾读过叔本华，不知道他曾说过这句话）也。但为了对你表示最大的忠诚与感激起见，总将竭力避免此等事件之再发生，倘不幸而力有未逮，则惟有等待挨骂一顿，之后复为君臣如初，此则私心之所企祷而无任拜悚者也。否则的话，我虽不至于幼稚过火得向你说“人生无趣，四大皆空，一切有为法，如梦幻泡影，Vanity，vanity，all is vanity (2) ，行将自杀以谢君”。当然也不至于sophisticated (3) 得喝香槟酒，搂舞女以消忧。",
    "output_excerpt": "叔本华说得好，“人类是环境的奴”（叔本华并没有说过这句肤浅的话，至少我不曾读过叔本华，不知道他曾说过这句话）。但为了对你表示最大的忠诚与感激起见，总将竭力避免此等事件的再发生，如果不幸而力有未逮，则惟有等待挨骂一顿，之后复为君臣如初，此则私心的所企祷而无任拜悚者。否则的话，我虽不至于幼稚过火得向你说“人生无趣，四大皆空，一切有为法，如梦幻泡影，Vanity，vanity，all is vanity (2) ，行将自杀以谢君”。当然也不至于sophisticated (3) 得喝香槟酒，搂舞女以消忧。",
    "retrieved_rule_ids": [
      "R-ALIGN-002",
      "R-SCENE-DIALOGUE",
      "R-ALIGN-004",
      "R-ALIGN-001",
      "R-ALIGN-003"
    ],
    "retrieved_exemplar_ids": [
      "ex_b0a182c9cfbe4f87b2cf876c367dfdfe",
      "ex_1423d83945bc4134b982ccba613c4362",
      "ex_6a91072a4661406aa8e835961262bffa",
      "ex_c1169cea4ad74eb890a77e31df20ccde",
      "ex_7eff94298694485da8ace6ca590fb3b5"
    ]
  },
  {
    "case_index": 4,
    "locator": {
      "work": "【第拾贰卷】盼信心焦",
      "chapter": "第［236］封 稽首",
      "page": "1",
      "segment_id": "seg_194c264960af4aed8d85690cbe413a2e",
      "chunk_index": 0
    },
    "output_id": "out_610c375ebd524a84832d64bab7f14211",
    "reasons": [
      "命中机械古雅/翻译腔等反面模式。"
    ],
    "input_excerpt": "但我这奇怪的我会无聊得狂吃东西，以至于生了胃病，是或有可能的。虽然也许现在你要咒我呕血，但真呕血之后，你一定要悔恨；同样你也决不真的希望我生胃病的是不是？太阳、月亮、火炉、钢笔、牛津简明字典，一起为我证明我对于你的忠心永无变更，不胜诚惶诚恐的至，臣稽首。",
    "reference_excerpt": "但我这奇怪的我会无聊得狂吃东西，以至于生了胃病，是或有可能的。虽然也许现在你要咒我呕血，但真呕血之后，你一定要悔恨；同样你也决不真的希望我生胃病的是不是？太阳、月亮、火炉、钢笔、牛津简明字典，一起为我证明我对于你的忠心永无变更，不胜诚惶诚恐之至，臣稽首。",
    "output_excerpt": "但我这奇怪的我会无聊得狂吃东西，以至于生了胃病，是或有可能的。虽然也许现在你要咒我呕血，但真呕血之后，你一定要悔恨；同样你也决不真的希望我生胃病的是不是？太阳、月亮、火炉、钢笔、牛津简明字典，一起为我证明我对于你的忠心永无变更，不胜诚惶诚恐的至，臣稽首。",
    "retrieved_rule_ids": [
      "R-ALIGN-001",
      "R-ALIGN-002",
      "R-ALIGN-004",
      "R-ALIGN-003",
      "R-SCENE-DIALOGUE"
    ],
    "retrieved_exemplar_ids": [
      "ex_b0a182c9cfbe4f87b2cf876c367dfdfe",
      "ex_1423d83945bc4134b982ccba613c4362",
      "ex_f74e65b90d88493a83052143fb9933a5",
      "ex_b0da2087f67d4985824055542d685139",
      "ex_3ff62a048fb247678ef70ad9aedfe12f"
    ]
  },
  {
    "case_index": 6,
    "locator": {
      "work": "【第拾贰卷】盼信心焦",
      "chapter": "第［237］封 捣蛋",
      "page": "1",
      "segment_id": "seg_3fc15f1aeabc4d8d9319033e4eb20a84",
      "chunk_index": 0
    },
    "output_id": "out_b285dc11392f4eafbb9da2751504ec4c",
    "reasons": [
      "命中机械古雅/翻译腔等反面模式。"
    ],
    "input_excerpt": "四月廿九：醇酒与妇人是痛苦的原因。，玛歇尔（痛苦是醇酒与妇人的原因。）",
    "reference_excerpt": "四月廿九：醇酒与妇人是痛苦之原因。——玛歇尔（痛苦是醇酒与妇人之原因。）",
    "output_excerpt": "四月廿九：醇酒与妇人是痛苦的原因。，玛歇尔（痛苦是醇酒与妇人的原因。）",
    "retrieved_rule_ids": [
      "R-ALIGN-001",
      "R-ALIGN-003",
      "R-ALIGN-002",
      "R-SCENE-DIALOGUE",
      "R-ALIGN-004"
    ],
    "retrieved_exemplar_ids": [
      "ex_1423d83945bc4134b982ccba613c4362",
      "ex_ff8de22494f343c4937b905fac22d407",
      "ex_7eff94298694485da8ace6ca590fb3b5",
      "ex_ef9a6050024040fcacce3b0384283451",
      "ex_6a91072a4661406aa8e835961262bffa"
    ]
  }
]