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
      "mean_automated_score": 89.965,
      "mean_marker_cosine_to_reference": 0.897,
      "mean_char_bigram_f1": 0.966,
      "mean_content_retention": 1.0,
      "mean_forbidden_hits": 0.333,
      "mean_length_ratio": 1.0,
      "rule_evidence_hits": 1,
      "rule_evidence_misses": 16,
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
      "mean_automated_score": 89.647,
      "mean_marker_cosine_to_reference": 0.894,
      "mean_char_bigram_f1": 0.956,
      "mean_content_retention": 1.0,
      "mean_forbidden_hits": 0.333,
      "mean_length_ratio": 1.0,
      "rule_evidence_hits": 2,
      "rule_evidence_misses": 15,
      "models": [
        "offline-agent-hushi-direct-v1"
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
      "mean_automated_score": 89.243,
      "mean_marker_cosine_to_reference": 0.889,
      "mean_char_bigram_f1": 0.945,
      "mean_content_retention": 1.0,
      "mean_forbidden_hits": 0.333,
      "mean_length_ratio": 0.998,
      "rule_evidence_hits": 2,
      "rule_evidence_misses": 15,
      "models": [
        "offline-agent-hushi-generic-academic-v1"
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
      "mean_automated_score": 90.167,
      "mean_marker_cosine_to_reference": 0.902,
      "mean_char_bigram_f1": 0.97,
      "mean_content_retention": 1.0,
      "mean_forbidden_hits": 0.333,
      "mean_length_ratio": 1.0,
      "rule_evidence_hits": 5,
      "rule_evidence_misses": 12,
      "models": [
        "offline-agent-rule-v1"
      ],
      "pack_versions": [
        "0.2.0"
      ],
      "top_retrieved_rules": {
        "R-ALIGN-001": 6,
        "R-ALIGN-002": 6,
        "R-ALIGN-003": 6,
        "R-ALIGN-007": 6,
        "R-ALIGN-008": 6,
        "R-ALIGN-009": 6
      },
      "retrieved_exemplar_count": 14
    }
  },
  "deltas": {
    "pack_minus_plain": 0.202,
    "pack_minus_bare": 0.52,
    "pack_minus_generic": 0.924
  },
  "failure_case_count": 3,
  "isolation": {
    "checked_segments": 796,
    "exemplar_count": 80,
    "rule_count": 30,
    "exemplar_leaks": [],
    "rule_leaks": []
  },
  "evaluation_model_configured": false,
  "independent_session": "所有生成/评价请求均为无共享聊天历史的独立 API 调用；可另配评价模型。",
  "human_blind_review_required": true,
  "auto_metrics_note": "自动指标仅用于辅助筛查，不能作为唯一评估或发布依据；必须保留人工盲评与失败案例复核。",
  "test_set_reuse_warning": "最终测试集原则上只在风格包冻结后运行一次。若查看结果后再改规则/参数，同一测试成绩不能再称为未见数据泛化结果。",
  "test_used_for_tuning": false,
  "pack_id": "pack_fa0c5bfa9bf04074a0226290c68db36a",
  "pack_version": "0.2.0",
  "component_hash": "4d15d3d111c8f3fce511c2aa5233df7fbcbded62e7a3933850420e2a97f5760c",
  "run_id": "eval_9cba5b071522455a84289acd24a32780",
  "generated_at": "2026-11-20T14:27:49+00:00"
}

## 案例 1 / {'work': '第一集 《短篇小说》', 'chapter': '一 最后一课 [2]', 'page': '1', 'segment_id': 'seg_b0a4eebfd6e74d72973ff37327b62e4a', 'chunk_index': 0}
- 输入：著者都德（Alphonse Daudet）生于西历千八百四十年，卒于千八百九十七年，为法国近代文章巨子的一。
- 参考译文：著者都德（Alphonse Daudet）生于西历千八百四十年，卒于千八百九十七年，为法国近代文章巨子之一。
### plain / local-rule-normalizer-v1 / pack=0.2.0
著者都德（Alphonse Daudet）生于西历千八百四十年，卒于千八百九十七年，为法国近代文章巨子的一。
指标：{"output_metrics": {"char_count": 53, "cjk_char_count": 34, "sentence_count": 1, "mean_sentence_length": 34.0, "sentence_length_std": 0.0, "punctuation_per_1000": 147.06, "particle_per_1000": 176.47, "modern_particle_per_1000": 29.41, "classical_particle_per_1000": 88.24, "four_char_per_1000": 205.88, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 53, "cjk_char_count": 34, "sentence_count": 1, "mean_sentence_length": 34.0, "sentence_length_std": 0.0, "punctuation_per_1000": 147.06, "particle_per_1000": 176.47, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 117.65, "four_char_per_1000": 205.88, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9394, "recall": 0.9394, "f1": 0.9394}, "marker_cosine_to_reference": 0.875, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-001", "trigger": "的", "expected_evidence": "之", "source": "第二集 《短篇小说》 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count":
### bare / offline-agent-hushi-direct-v1 / pack=0.2.0
著者都德（Alphonse Daudet）生于西历千八百四十年，卒于千八百九十七年，为法国近代文章巨子的一。
指标：{"output_metrics": {"char_count": 53, "cjk_char_count": 34, "sentence_count": 1, "mean_sentence_length": 34.0, "sentence_length_std": 0.0, "punctuation_per_1000": 147.06, "particle_per_1000": 176.47, "modern_particle_per_1000": 29.41, "classical_particle_per_1000": 88.24, "four_char_per_1000": 205.88, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 53, "cjk_char_count": 34, "sentence_count": 1, "mean_sentence_length": 34.0, "sentence_length_std": 0.0, "punctuation_per_1000": 147.06, "particle_per_1000": 176.47, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 117.65, "four_char_per_1000": 205.88, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9394, "recall": 0.9394, "f1": 0.9394}, "marker_cosine_to_reference": 0.875, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-001", "trigger": "的", "expected_evidence": "之", "source": "第二集 《短篇小说》 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count":
### generic / offline-agent-hushi-generic-academic-v1 / pack=0.2.0
著者都德（Alphonse Daudet）生于西历千八百四十年，卒于千八百九十七年，为法国近代文章巨子的一。
指标：{"output_metrics": {"char_count": 53, "cjk_char_count": 34, "sentence_count": 1, "mean_sentence_length": 34.0, "sentence_length_std": 0.0, "punctuation_per_1000": 147.06, "particle_per_1000": 176.47, "modern_particle_per_1000": 29.41, "classical_particle_per_1000": 88.24, "four_char_per_1000": 205.88, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 53, "cjk_char_count": 34, "sentence_count": 1, "mean_sentence_length": 34.0, "sentence_length_std": 0.0, "punctuation_per_1000": 147.06, "particle_per_1000": 176.47, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 117.65, "four_char_per_1000": 205.88, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9394, "recall": 0.9394, "f1": 0.9394}, "marker_cosine_to_reference": 0.875, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-001", "trigger": "的", "expected_evidence": "之", "source": "第二集 《短篇小说》 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count":
### pack / offline-agent-rule-v1 / pack=0.2.0
著者都德（Alphonse Daudet）生于西历千八百四十年，卒于千八百九十七年，为法国近代文章巨子的一。
指标：{"output_metrics": {"char_count": 53, "cjk_char_count": 34, "sentence_count": 1, "mean_sentence_length": 34.0, "sentence_length_std": 0.0, "punctuation_per_1000": 147.06, "particle_per_1000": 176.47, "modern_particle_per_1000": 29.41, "classical_particle_per_1000": 88.24, "four_char_per_1000": 205.88, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 53, "cjk_char_count": 34, "sentence_count": 1, "mean_sentence_length": 34.0, "sentence_length_std": 0.0, "punctuation_per_1000": 147.06, "particle_per_1000": 176.47, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 117.65, "four_char_per_1000": 205.88, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9394, "recall": 0.9394, "f1": 0.9394}, "marker_cosine_to_reference": 0.875, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-001", "trigger": "的", "expected_evidence": "之", "source": "第二集 《短篇小说》 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count":

## 案例 2 / {'work': '第一集 《短篇小说》', 'chapter': '一 最后一课 [2]', 'page': '1', 'segment_id': 'seg_439386a12b104f02805d3ae8ece1cbf1', 'chunk_index': 0}
- 输入：当西历千八百七十年，法国与普鲁士国开衅，法人大败，普军尽据法的东境；明年进围法京巴黎，破之。和议成，法人赔款五千兆弗郎，约合华银二千兆元，盖五倍于吾国庚子赔款云。赔款之外，复割阿色司、娜恋两省的地以与普国。此篇托为阿色司省一小学生的语气，写割地的惨，以激扬法人爱国的心。
- 参考译文：当西历千八百七十年，法国与普鲁士国开衅，法人大败，普军尽据法之东境；明年进围法京巴黎，破之。和议成，法人赔款五千兆弗郎，约合华银二千兆元，盖五倍于吾国庚子赔款云。赔款之外，复割阿色司、娜恋两省之地以与普国。此篇托为阿色司省一小学生之语气，写割地之惨，以激扬法人爱国之心。
### plain / local-rule-normalizer-v1 / pack=0.2.0
当西历千八百七十年，法国与普鲁士国开衅，法人大败，普军尽据法的东境；明年进围法京巴黎，破之。和议成，法人赔款五千兆弗郎，约合华银二千兆元，盖五倍于吾国庚子赔款云。赔款之外，复割阿色司、娜恋两省的地以与普国。此篇托为阿色司省一小学生的语气，写割地的惨，以激扬法人爱国的心。
指标：{"output_metrics": {"char_count": 135, "cjk_char_count": 119, "sentence_count": 5, "mean_sentence_length": 23.8, "sentence_length_std": 8.13, "punctuation_per_1000": 134.45, "particle_per_1000": 134.45, "modern_particle_per_1000": 42.02, "classical_particle_per_1000": 50.42, "four_char_per_1000": 210.08, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 135, "cjk_char_count": 119, "sentence_count": 5, "mean_sentence_length": 23.8, "sentence_length_std": 8.13, "punctuation_per_1000": 134.45, "particle_per_1000": 134.45, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 92.44, "four_char_per_1000": 210.08, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9153, "recall": 0.9153, "f1": 0.9153}, "marker_cosine_to_reference": 0.538, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-001", "trigger": "的", "evidence": "之"}], "evidence_misses": [], "hit_count": 1, "miss_count": 0, "non_lexical_rules": 6, "note": "词形命中只是规则被使用的弱证据；未命中不等于风格失败，
### bare / offline-agent-hushi-direct-v1 / pack=0.2.0
当西历千八百七十年，法国与普鲁士国开衅，法人大败，普军尽据法的东境；明年进围法京巴黎，破之。和议成，法人赔款五千兆弗郎，约合华银二千兆元，盖五倍于吾国庚子赔款云。赔款之外，复割阿色司、娜恋两省的地以与普国。此篇托为阿色司省一小学生的语气，写割地的惨，以激扬法人爱国的心。
指标：{"output_metrics": {"char_count": 135, "cjk_char_count": 119, "sentence_count": 5, "mean_sentence_length": 23.8, "sentence_length_std": 8.13, "punctuation_per_1000": 134.45, "particle_per_1000": 134.45, "modern_particle_per_1000": 42.02, "classical_particle_per_1000": 50.42, "four_char_per_1000": 210.08, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 135, "cjk_char_count": 119, "sentence_count": 5, "mean_sentence_length": 23.8, "sentence_length_std": 8.13, "punctuation_per_1000": 134.45, "particle_per_1000": 134.45, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 92.44, "four_char_per_1000": 210.08, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9153, "recall": 0.9153, "f1": 0.9153}, "marker_cosine_to_reference": 0.538, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-001", "trigger": "的", "evidence": "之"}], "evidence_misses": [], "hit_count": 1, "miss_count": 0, "non_lexical_rules": 6, "note": "词形命中只是规则被使用的弱证据；未命中不等于风格失败，
### generic / offline-agent-hushi-generic-academic-v1 / pack=0.2.0
当西历千八百七十年，法国与普鲁士国开衅，法人大败，普军尽据法的东境；明年进围法京巴黎，破之。和议成，法人赔款五千兆弗郎，约合华银二千兆元，盖五倍于吾国庚子赔款云。赔款之外，复割阿色司、娜恋两省的地以与普国。此篇托为阿色司省一小学生的语气，写割地的惨，以激扬法人爱国的心。
指标：{"output_metrics": {"char_count": 135, "cjk_char_count": 119, "sentence_count": 5, "mean_sentence_length": 23.8, "sentence_length_std": 8.13, "punctuation_per_1000": 134.45, "particle_per_1000": 134.45, "modern_particle_per_1000": 42.02, "classical_particle_per_1000": 50.42, "four_char_per_1000": 210.08, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 135, "cjk_char_count": 119, "sentence_count": 5, "mean_sentence_length": 23.8, "sentence_length_std": 8.13, "punctuation_per_1000": 134.45, "particle_per_1000": 134.45, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 92.44, "four_char_per_1000": 210.08, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9153, "recall": 0.9153, "f1": 0.9153}, "marker_cosine_to_reference": 0.538, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-001", "trigger": "的", "evidence": "之"}], "evidence_misses": [], "hit_count": 1, "miss_count": 0, "non_lexical_rules": 6, "note": "词形命中只是规则被使用的弱证据；未命中不等于风格失败，
### pack / offline-agent-rule-v1 / pack=0.2.0
当西历千八百七十年，法国与普鲁士国开衅，法人大败，普军尽据法的东境；明年进围法京巴黎，破之。和议成，法人赔款五千兆弗郎，约合华银二千兆元，盖五倍于吾国庚子赔款云。赔款之外，复割阿色司、娜恋两省的地以与普国。此篇托为阿色司省一小学生的语气，写割地的惨，以激扬法人爱国的心。
指标：{"output_metrics": {"char_count": 135, "cjk_char_count": 119, "sentence_count": 5, "mean_sentence_length": 23.8, "sentence_length_std": 8.13, "punctuation_per_1000": 134.45, "particle_per_1000": 134.45, "modern_particle_per_1000": 42.02, "classical_particle_per_1000": 50.42, "four_char_per_1000": 210.08, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 135, "cjk_char_count": 119, "sentence_count": 5, "mean_sentence_length": 23.8, "sentence_length_std": 8.13, "punctuation_per_1000": 134.45, "particle_per_1000": 134.45, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 92.44, "four_char_per_1000": 210.08, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9153, "recall": 0.9153, "f1": 0.9153}, "marker_cosine_to_reference": 0.538, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-001", "trigger": "的", "evidence": "之"}], "evidence_misses": [], "hit_count": 1, "miss_count": 0, "non_lexical_rules": 6, "note": "词形命中只是规则被使用的弱证据；未命中不等于风格失败，

## 案例 3 / {'work': '第一集 《短篇小说》', 'chapter': '一 最后一课 [2]', 'page': '1', 'segment_id': 'seg_35b5eab564a8484cb5644a155637451a', 'chunk_index': 0}
- 输入：这一天早晨，我上学去，时候已很迟了，心中很怕先生要骂。况且昨天汉麦先生说过，今天他要考我们的动静词文法，我倒一个字都不记得了。我想到这里，格外害怕，心想还是逃学去玩一天吧。你看天气这样清明温暖。那边竹篱上，两个小鸟儿唱得怪好听。野外田里，普鲁士的兵士正在操演。我看了几乎把动静词的文法都丢在脑后了。幸亏我胆子还小，不敢真个逃学，赶紧跑上学去。
- 参考译文：这一天早晨，我上学去，时候已很迟了，心中很怕先生要骂。况且昨天汉麦先生说过，今天他要考我们的动静词文法，我却一个字都不记得了。我想到这里，格外害怕，心想还是逃学去玩一天罢。你看天气如此清明温暖。那边竹篱上，两个小鸟儿唱得怪好听。野外田里，普鲁士的兵士正在操演。我看了几乎把动静词的文法都丢在脑后了。幸亏我胆子还小，不敢真个逃学，赶紧跑上学去。
### plain / local-rule-normalizer-v1 / pack=0.2.0
这一天早晨，我上学去，时候已很迟了，心中很怕先生要骂。况且昨天汉麦先生说过，今天他要考我们的动静词文法，我倒一个字都不记得了。我想到这里，格外害怕，心想还是逃学去玩一天吧。你看天气这样清明温暖。那边竹篱上，两个小鸟儿唱得怪好听。野外田里，普鲁士的兵士正在操演。我看了几乎把动静词的文法都丢在脑后了。幸亏我胆子还小，不敢真个逃学，赶紧跑上学去。
指标：{"output_metrics": {"char_count": 171, "cjk_char_count": 152, "sentence_count": 8, "mean_sentence_length": 19.0, "sentence_length_std": 6.48, "punctuation_per_1000": 125.0, "particle_per_1000": 151.32, "modern_particle_per_1000": 59.21, "classical_particle_per_1000": 6.58, "four_char_per_1000": 203.95, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 171, "cjk_char_count": 152, "sentence_count": 8, "mean_sentence_length": 19.0, "sentence_length_std": 6.48, "punctuation_per_1000": 125.0, "particle_per_1000": 144.74, "modern_particle_per_1000": 52.63, "classical_particle_per_1000": 6.58, "four_char_per_1000": 203.95, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9536, "recall": 0.9536, "f1": 0.9536}, "marker_cosine_to_reference": 0.9715, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-001", "trigger": "的", "expected_evidence": "之", "source": "第二集 《短篇小说》 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}, {"rule_co
### bare / offline-agent-hushi-direct-v1 / pack=0.2.0
这一天早晨，我上学去，时候已很迟了，心中很怕先生要骂。况且昨天汉麦先生说过，今天他要考我们的动静词文法，我倒一个字都不记得了。我想到这里，格外害怕，心想还是逃学去玩一天吧。你看天气这样清明温暖。那边竹篱上，两个小鸟儿唱得怪好听。野外田里，普鲁士的兵士正在操演。我看了几乎把动静词的文法都丢在脑后了。幸亏我胆子还小，不敢真个逃学，赶紧跑上学去。
指标：{"output_metrics": {"char_count": 171, "cjk_char_count": 152, "sentence_count": 8, "mean_sentence_length": 19.0, "sentence_length_std": 6.48, "punctuation_per_1000": 125.0, "particle_per_1000": 151.32, "modern_particle_per_1000": 59.21, "classical_particle_per_1000": 6.58, "four_char_per_1000": 203.95, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 171, "cjk_char_count": 152, "sentence_count": 8, "mean_sentence_length": 19.0, "sentence_length_std": 6.48, "punctuation_per_1000": 125.0, "particle_per_1000": 144.74, "modern_particle_per_1000": 52.63, "classical_particle_per_1000": 6.58, "four_char_per_1000": 203.95, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9536, "recall": 0.9536, "f1": 0.9536}, "marker_cosine_to_reference": 0.9715, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-001", "trigger": "的", "expected_evidence": "之", "source": "第二集 《短篇小说》 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}, {"rule_co
### generic / offline-agent-hushi-generic-academic-v1 / pack=0.2.0
这一天早晨，我上学去，时候已颇迟了，心中颇怕先生要骂。况且昨天汉麦先生说过，今天他要考我们的动静词文法，我倒一个字都不记得了。我想到这里，格外害怕，心想还是逃学去玩一天吧。你看天气如此清明温暖。那边竹篱上，两个小鸟儿唱得怪好听。野外田里，普鲁士的兵士正在操演。我看了几乎把动静词的文法都丢在脑后了。幸亏我胆子还小，不敢真个逃学，赶紧跑上学去。
指标：{"output_metrics": {"char_count": 171, "cjk_char_count": 152, "sentence_count": 8, "mean_sentence_length": 19.0, "sentence_length_std": 6.48, "punctuation_per_1000": 125.0, "particle_per_1000": 138.16, "modern_particle_per_1000": 59.21, "classical_particle_per_1000": 6.58, "four_char_per_1000": 203.95, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 171, "cjk_char_count": 152, "sentence_count": 8, "mean_sentence_length": 19.0, "sentence_length_std": 6.48, "punctuation_per_1000": 125.0, "particle_per_1000": 144.74, "modern_particle_per_1000": 52.63, "classical_particle_per_1000": 6.58, "four_char_per_1000": 203.95, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.947, "recall": 0.947, "f1": 0.947}, "marker_cosine_to_reference": 0.9467, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-002", "trigger": "这样", "evidence": "如此"}], "evidence_misses": [{"rule_code": "R-ALIGN-001", "trigger": "的", "expected_evidence": "之", "source": "第二集 《短篇小说》 1", "
### pack / offline-agent-rule-v1 / pack=0.2.0
这一天早晨，我上学去，时候已很迟了，心中很怕先生要骂。况且昨天汉麦先生说过，今天他要考我们的动静词文法，我倒一个字都不记得了。我想到这里，格外害怕，心想还是逃学去玩一天罢。你看天气如此清明温暖。那边竹篱上，两个小鸟儿唱得怪好听。野外田里，普鲁士的兵士正在操演。我看了几乎把动静词的文法都丢在脑后了。幸亏我胆子还小，不敢真个逃学，赶紧跑上学去。
指标：{"output_metrics": {"char_count": 171, "cjk_char_count": 152, "sentence_count": 8, "mean_sentence_length": 19.0, "sentence_length_std": 6.48, "punctuation_per_1000": 125.0, "particle_per_1000": 144.74, "modern_particle_per_1000": 52.63, "classical_particle_per_1000": 6.58, "four_char_per_1000": 203.95, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 171, "cjk_char_count": 152, "sentence_count": 8, "mean_sentence_length": 19.0, "sentence_length_std": 6.48, "punctuation_per_1000": 125.0, "particle_per_1000": 144.74, "modern_particle_per_1000": 52.63, "classical_particle_per_1000": 6.58, "four_char_per_1000": 203.95, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9868, "recall": 0.9868, "f1": 0.9868}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-002", "trigger": "这样", "evidence": "如此"}, {"rule_code": "R-ALIGN-007", "trigger": "吧", "evidence": "罢"}, {"rule_code": "R-ALIGN-017", "trigger": "好", "evidence":

## 案例 4 / {'work': '第一集 《短篇小说》', 'chapter': '一 最后一课 [2]', 'page': '1', 'segment_id': 'seg_6fdba014354641ce921a7afc28c99838', 'chunk_index': 0}
- 输入：我走到市政厅前，看见那边围了一大群的人，在那里读墙上的告示，我心里暗想，这两年，我们的坏消息，败仗哪，赔款哪，都在这里传来。今天又不知有什么坏新闻了。我也无心去打听，一口气跑到汉麦先生的学堂。
- 参考译文：我走到市政厅前，看见那边围了一大群的人，在那里读墙上的告示，我心里暗想，这两年，我们的坏消息，败仗哪，赔款哪，都在这里传来。今天又不知有什么坏新闻了。我也无心去打听，一口气跑到汉麦先生的学堂。
### plain / local-rule-normalizer-v1 / pack=0.2.0
我走到市政厅前，看见那边围了一大群的人，在那里读墙上的告示，我心里暗想，这两年，我们的坏消息，败仗哪，赔款哪，都在这里传来。今天又不知有什么坏新闻了。我也无心去打听，一口气跑到汉麦先生的学堂。
指标：{"output_metrics": {"char_count": 96, "cjk_char_count": 84, "sentence_count": 3, "mean_sentence_length": 28.0, "sentence_length_std": 17.91, "punctuation_per_1000": 142.86, "particle_per_1000": 178.57, "modern_particle_per_1000": 83.33, "classical_particle_per_1000": 11.9, "four_char_per_1000": 178.57, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 96, "cjk_char_count": 84, "sentence_count": 3, "mean_sentence_length": 28.0, "sentence_length_std": 17.91, "punctuation_per_1000": 142.86, "particle_per_1000": 178.57, "modern_particle_per_1000": 83.33, "classical_particle_per_1000": 11.9, "four_char_per_1000": 178.57, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-001", "trigger": "的", "expected_evidence": "之", "source": "第二集 《短篇小说》 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "mis
### bare / offline-agent-hushi-direct-v1 / pack=0.2.0
我走到市政厅前，看见那边围了一大群的人，在那里读墙上的告示，我心里暗想，这两年，我们的坏消息，败仗哪，赔款哪，都在这里传来。今天又不知有甚么坏新闻了。我也无心去打听，一口气跑到汉麦先生的学堂。
指标：{"output_metrics": {"char_count": 96, "cjk_char_count": 84, "sentence_count": 3, "mean_sentence_length": 28.0, "sentence_length_std": 17.91, "punctuation_per_1000": 142.86, "particle_per_1000": 190.48, "modern_particle_per_1000": 83.33, "classical_particle_per_1000": 11.9, "four_char_per_1000": 178.57, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 96, "cjk_char_count": 84, "sentence_count": 3, "mean_sentence_length": 28.0, "sentence_length_std": 17.91, "punctuation_per_1000": 142.86, "particle_per_1000": 178.57, "modern_particle_per_1000": 83.33, "classical_particle_per_1000": 11.9, "four_char_per_1000": 178.57, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9759, "recall": 0.9759, "f1": 0.9759}, "marker_cosine_to_reference": 0.986, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-001", "trigger": "的", "expected_evidence": "之", "source": "第二集 《短篇小说》 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_coun
### generic / offline-agent-hushi-generic-academic-v1 / pack=0.2.0
我走到市政厅前，见那边围了一大群的人，在那里读墙上的告示，我心里暗想，这两年，我们的坏消息，败仗哪，赔款哪，都在这里传来。今天又不知有甚么坏新闻了。我也无心去打听，一口气跑到汉麦先生的学堂。
指标：{"output_metrics": {"char_count": 95, "cjk_char_count": 83, "sentence_count": 3, "mean_sentence_length": 27.67, "sentence_length_std": 17.44, "punctuation_per_1000": 144.58, "particle_per_1000": 192.77, "modern_particle_per_1000": 84.34, "classical_particle_per_1000": 12.05, "four_char_per_1000": 180.72, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 96, "cjk_char_count": 84, "sentence_count": 3, "mean_sentence_length": 28.0, "sentence_length_std": 17.91, "punctuation_per_1000": 142.86, "particle_per_1000": 178.57, "modern_particle_per_1000": 83.33, "classical_particle_per_1000": 11.9, "four_char_per_1000": 178.57, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9634, "recall": 0.9518, "f1": 0.9576}, "marker_cosine_to_reference": 0.986, "length_ratio_to_input": 0.99, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-001", "trigger": "的", "expected_evidence": "之", "source": "第二集 《短篇小说》 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_c
### pack / offline-agent-rule-v1 / pack=0.2.0
我走到市政厅前，看见那边围了一大群的人，在那里读墙上的告示，我心里暗想，这两年，我们的坏消息，败仗哪，赔款哪，都在这里传来。今天又不知有什么坏新闻了。我也无心去打听，一口气跑到汉麦先生的学堂。
指标：{"output_metrics": {"char_count": 96, "cjk_char_count": 84, "sentence_count": 3, "mean_sentence_length": 28.0, "sentence_length_std": 17.91, "punctuation_per_1000": 142.86, "particle_per_1000": 178.57, "modern_particle_per_1000": 83.33, "classical_particle_per_1000": 11.9, "four_char_per_1000": 178.57, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 96, "cjk_char_count": 84, "sentence_count": 3, "mean_sentence_length": 28.0, "sentence_length_std": 17.91, "punctuation_per_1000": 142.86, "particle_per_1000": 178.57, "modern_particle_per_1000": 83.33, "classical_particle_per_1000": 11.9, "four_char_per_1000": 178.57, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-001", "trigger": "的", "expected_evidence": "之", "source": "第二集 《短篇小说》 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}], "hit_count": 0, "mis

## 案例 5 / {'work': '第一集 《短篇小说》', 'chapter': '一 最后一课 [2]', 'page': '1', 'segment_id': 'seg_042faab75228422a95bb31ecf0510d97', 'chunk_index': 0}
- 输入：平日学堂刚上课的时候，总有很大的响声，开抽屉关抽屉的声音，先生铁戒尺的声音，种种响声，街上也常听得见。我本意还想趁这一阵乱响的里面混了进去。不料今天我走到的时候，里面静悄悄地一点声音都没有。我朝窗口一瞧，只见同班的学生都坐好了，汉麦先生拿着他那块铁戒尺，踱来踱去。我没法，只好硬着头皮，推门进去，脸上怪难为情的。幸亏先生还没有说什么，他瞧见我，但说孩子快坐好，我们已要开讲，不等你了。我一跳跳上了我的座位，心还是拍拍的跳。
- 参考译文：平日学堂刚上课的时候，总有很大的响声，开抽屉关抽屉的声音，先生铁戒尺的声音，种种响声，街上也常听得见。我本意还想趁这一阵乱响的里面混了进去。不料今天我走到的时候，里面静悄悄地一点声音都没有。我朝窗口一瞧，只见同班的学生都坐好了，汉麦先生拿着他那块铁戒尺，踱来踱去。我没法，只好硬着头皮，推门进去，脸上怪难为情的。幸亏先生还没有说什么，他瞧见我，但说孩子快坐好，我们已要开讲，不等你了。我一跳跳上了我的座位，心还是拍拍的跳。
### plain / local-rule-normalizer-v1 / pack=0.2.0
平日学堂刚上课的时候，总有很大的响声，开抽屉关抽屉的声音，先生铁戒尺的声音，种种响声，街上也常听得见。我本意还想趁这一阵乱响的里面混了进去。不料今天我走到的时候，里面静悄悄地一点声音都没有。我朝窗口一瞧，只见同班的学生都坐好了，汉麦先生拿着他那块铁戒尺，踱来踱去。我没法，只好硬着头皮，推门进去，脸上怪难为情的。幸亏先生还没有说什么，他瞧见我，但说孩子快坐好，我们已要开讲，不等你了。我一跳跳上了我的座位，心还是拍拍的跳。
指标：{"output_metrics": {"char_count": 211, "cjk_char_count": 187, "sentence_count": 7, "mean_sentence_length": 26.71, "sentence_length_std": 9.42, "punctuation_per_1000": 128.34, "particle_per_1000": 144.39, "modern_particle_per_1000": 80.21, "classical_particle_per_1000": 5.35, "four_char_per_1000": 197.86, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 211, "cjk_char_count": 187, "sentence_count": 7, "mean_sentence_length": 26.71, "sentence_length_std": 9.42, "punctuation_per_1000": 128.34, "particle_per_1000": 144.39, "modern_particle_per_1000": 80.21, "classical_particle_per_1000": 5.35, "four_char_per_1000": 197.86, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "translationese_long_de", "message": "“的”字链过长，可能有现代翻译腔", "count": 1, "examples": ["平日学堂刚上课的时候，总有很大的响声，开抽屉关抽屉的声音，先生铁戒尺的声音，种种响声，街上也常听得见。我本意还想趁这一阵乱响的里面"]}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule
### bare / offline-agent-hushi-direct-v1 / pack=0.2.0
平日学堂刚上课的时候，总有很大的响声，开抽屉关抽屉的声音，先生铁戒尺的声音，种种响声，街上也常听得见。我本意还想趁这一阵乱响的里面混了进去。不料今天我走到的时候，里面静悄悄地一点声音都没有。我朝窗口一瞧，只见同班的学生都坐好了，汉麦先生拿着他那块铁戒尺，踱来踱去。我没法，只好硬着头皮，推门进去，脸上怪难为情的。幸亏先生还没有说甚么，他瞧见我，但说孩子快坐好，我们已要开讲，不等你了。我一跳跳上了我的座位，心还是拍拍的跳。
指标：{"output_metrics": {"char_count": 211, "cjk_char_count": 187, "sentence_count": 7, "mean_sentence_length": 26.71, "sentence_length_std": 9.42, "punctuation_per_1000": 128.34, "particle_per_1000": 149.73, "modern_particle_per_1000": 80.21, "classical_particle_per_1000": 5.35, "four_char_per_1000": 197.86, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 211, "cjk_char_count": 187, "sentence_count": 7, "mean_sentence_length": 26.71, "sentence_length_std": 9.42, "punctuation_per_1000": 128.34, "particle_per_1000": 144.39, "modern_particle_per_1000": 80.21, "classical_particle_per_1000": 5.35, "four_char_per_1000": 197.86, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9892, "recall": 0.9892, "f1": 0.9892}, "marker_cosine_to_reference": 0.9963, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "translationese_long_de", "message": "“的”字链过长，可能有现代翻译腔", "count": 1, "examples": ["平日学堂刚上课的时候，总有很大的响声，开抽屉关抽屉的声音，先生铁戒尺的声音，种种响声，街上也常听得见。我本意还想趁这一阵乱响的里面"]}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_miss
### generic / offline-agent-hushi-generic-academic-v1 / pack=0.2.0
平日学堂刚上课的时候，总有颇大的响声，开抽屉关抽屉的声音，先生铁戒尺的声音，种种响声，街上也常听得见。我本意还想趁这一阵乱响的里面混了进去。不料今天我走到的时候，里面静悄悄地一点声音都并无。我朝窗口一瞧，只见同班的学生都坐好了，汉麦先生拿着他那块铁戒尺，踱来踱去。我没法，只好硬着头皮，推门进去，脸上怪难为情的。幸亏先生还并无说甚么，他瞧见我，但说孩子快坐好，我们已要开讲，不等你了。我一跳跳上了我的座位，心还是拍拍的跳。
指标：{"output_metrics": {"char_count": 211, "cjk_char_count": 187, "sentence_count": 7, "mean_sentence_length": 26.71, "sentence_length_std": 9.42, "punctuation_per_1000": 128.34, "particle_per_1000": 144.39, "modern_particle_per_1000": 80.21, "classical_particle_per_1000": 5.35, "four_char_per_1000": 197.86, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 211, "cjk_char_count": 187, "sentence_count": 7, "mean_sentence_length": 26.71, "sentence_length_std": 9.42, "punctuation_per_1000": 128.34, "particle_per_1000": 144.39, "modern_particle_per_1000": 80.21, "classical_particle_per_1000": 5.35, "four_char_per_1000": 197.86, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9462, "recall": 0.9462, "f1": 0.9462}, "marker_cosine_to_reference": 0.9926, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "translationese_long_de", "message": "“的”字链过长，可能有现代翻译腔", "count": 1, "examples": ["平日学堂刚上课的时候，总有颇大的响声，开抽屉关抽屉的声音，先生铁戒尺的声音，种种响声，街上也常听得见。我本意还想趁这一阵乱响的里面"]}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_miss
### pack / offline-agent-rule-v1 / pack=0.2.0
平日学堂刚上课的时候，总有很大的响声，开抽屉关抽屉的声音，先生铁戒尺的声音，种种响声，街上也常听得见。我本意还想趁这一阵乱响的里面混了进去。不料今天我走到的时候，里面静悄悄地一点声音都没有。我朝窗口一瞧，只见同班的学生都坐好了，汉麦先生拿着他那块铁戒尺，踱来踱去。我没法，只好硬着头皮，推门进去，脸上怪难为情的。幸亏先生还没有说什么，他瞧见我，但说孩子快坐好，我们已要开讲，不等你了。我一跳跳上了我的座位，心还是拍拍的跳。
指标：{"output_metrics": {"char_count": 211, "cjk_char_count": 187, "sentence_count": 7, "mean_sentence_length": 26.71, "sentence_length_std": 9.42, "punctuation_per_1000": 128.34, "particle_per_1000": 144.39, "modern_particle_per_1000": 80.21, "classical_particle_per_1000": 5.35, "four_char_per_1000": 197.86, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 211, "cjk_char_count": 187, "sentence_count": 7, "mean_sentence_length": 26.71, "sentence_length_std": 9.42, "punctuation_per_1000": 128.34, "particle_per_1000": 144.39, "modern_particle_per_1000": 80.21, "classical_particle_per_1000": 5.35, "four_char_per_1000": 197.86, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 1.0, "recall": 1.0, "f1": 1.0}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "translationese_long_de", "message": "“的”字链过长，可能有现代翻译腔", "count": 1, "examples": ["平日学堂刚上课的时候，总有很大的响声，开抽屉关抽屉的声音，先生铁戒尺的声音，种种响声，街上也常听得见。我本意还想趁这一阵乱响的里面"]}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule

## 案例 6 / {'work': '第一集 《短篇小说》', 'chapter': '一 最后一课 [2]', 'page': '1', 'segment_id': 'seg_9cee706618e54b1a901f9300f581cd4e', 'chunk_index': 0}
- 输入：坐定了，定睛一看，才看出先生今天穿了一件很好看的暗绿袍子，挺硬的衬衫，小小的丝帽。这种衣服，除了行礼给奖的日子，他从不轻易穿起的。更可怪的，今天这全学堂都是肃静无哗的。最可怪的，后边那几排空椅子上，也坐满了人，这边是前任的县官和邮政局长，那边是赫叟那老头子。还有几位，我倒不认得了。这些人为什么来呢？赫叟那老头子，带了一本初级文法书摊在膝头上。他那副阔边眼镜，也放在书上，两眼睁睁的望着先生。
- 参考译文：坐定了，定睛一看，才看出先生今天穿了一件很好看的暗绿袍子，挺硬的衬衫，小小的丝帽。这种衣服，除了行礼给奖的日子，他从不轻易穿起的。更可怪的，今天这全学堂都是肃静无哗的。最可怪的，后边那几排空椅子上，也坐满了人，这边是前任的县官和邮政局长，那边是赫叟那老头子。还有几位，我却不认得了。这些人为什么来呢？赫叟那老头子，带了一本初级文法书摊在膝头上。他那副阔边眼镜，也放在书上，两眼睁睁的望着先生。
### plain / local-rule-normalizer-v1 / pack=0.2.0
坐定了，定睛一看，才看出先生今天穿了一件很好看的暗绿袍子，挺硬的衬衫，小小的丝帽。这种衣服，除了行礼给奖的日子，他从不轻易穿起的。更可怪的，今天这全学堂都是肃静无哗的。最可怪的，后边那几排空椅子上，也坐满了人，这边是前任的县官和邮政局长，那边是赫叟那老头子。还有几位，我倒不认得了。这些人为什么来呢？赫叟那老头子，带了一本初级文法书摊在膝头上。他那副阔边眼镜，也放在书上，两眼睁睁的望着先生。
指标：{"output_metrics": {"char_count": 196, "cjk_char_count": 173, "sentence_count": 8, "mean_sentence_length": 21.62, "sentence_length_std": 10.55, "punctuation_per_1000": 132.95, "particle_per_1000": 231.21, "modern_particle_per_1000": 98.27, "classical_particle_per_1000": 11.56, "four_char_per_1000": 213.87, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 196, "cjk_char_count": 173, "sentence_count": 8, "mean_sentence_length": 21.62, "sentence_length_std": 10.55, "punctuation_per_1000": 132.95, "particle_per_1000": 231.21, "modern_particle_per_1000": 98.27, "classical_particle_per_1000": 11.56, "four_char_per_1000": 213.87, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9884, "recall": 0.9884, "f1": 0.9884}, "marker_cosine_to_reference": 1.0, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "modern_particle_density_high", "message": "现代虚词密度偏高，可能残留普通中文/翻译腔。", "count": 98.27, "examples": []}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-001", "trigger": "的",
### bare / offline-agent-hushi-direct-v1 / pack=0.2.0
坐定了，定睛一看，才看出先生今天穿了一件很好看的暗绿袍子，挺硬的衬衫，小小的丝帽。这种衣服，除了行礼给奖的日子，他从不轻易穿起的。更可怪的，今天这全学堂都是肃静无哗的。最可怪的，后边那几排空椅子上，也坐满了人，这边是前任的县官和邮政局长，那边是赫叟那老头子。还有几位，我倒不认得了。这些人为甚么来哩？赫叟那老头子，带了一本初级文法书摊在膝头上。他那副阔边眼镜，也放在书上，两眼睁睁的望着先生。
指标：{"output_metrics": {"char_count": 196, "cjk_char_count": 173, "sentence_count": 8, "mean_sentence_length": 21.62, "sentence_length_std": 10.55, "punctuation_per_1000": 132.95, "particle_per_1000": 231.21, "modern_particle_per_1000": 92.49, "classical_particle_per_1000": 11.56, "four_char_per_1000": 213.87, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 196, "cjk_char_count": 173, "sentence_count": 8, "mean_sentence_length": 21.62, "sentence_length_std": 10.55, "punctuation_per_1000": 132.95, "particle_per_1000": 231.21, "modern_particle_per_1000": 98.27, "classical_particle_per_1000": 11.56, "four_char_per_1000": 213.87, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9651, "recall": 0.9651, "f1": 0.9651}, "marker_cosine_to_reference": 0.9951, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "modern_particle_density_high", "message": "现代虚词密度偏高，可能残留普通中文/翻译腔。", "count": 92.49, "examples": []}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-016", "trigger": "呢", "evidence": "哩"}], 
### generic / offline-agent-hushi-generic-academic-v1 / pack=0.2.0
坐定了，定睛一看，才看出先生今天穿了一件颇好看的暗绿袍子，挺硬的衬衫，小小的丝帽。这种衣服，除了行礼给奖的日子，他从不轻易穿起的。更可怪的，今天这全学堂都是肃静无哗的。最可怪的，后边那几排空椅子上，也坐满了人，这边是前任的县官和邮政局长，那边是赫叟那老头子。还有几位，我倒不认得了。这些人为甚么来呢？赫叟那老头子，带了一本初级文法书摊在膝头上。他那副阔边眼镜，也放在书上，两眼睁睁的望着先生。
指标：{"output_metrics": {"char_count": 196, "cjk_char_count": 173, "sentence_count": 8, "mean_sentence_length": 21.62, "sentence_length_std": 10.55, "punctuation_per_1000": 132.95, "particle_per_1000": 231.21, "modern_particle_per_1000": 98.27, "classical_particle_per_1000": 11.56, "four_char_per_1000": 213.87, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 196, "cjk_char_count": 173, "sentence_count": 8, "mean_sentence_length": 21.62, "sentence_length_std": 10.55, "punctuation_per_1000": 132.95, "particle_per_1000": 231.21, "modern_particle_per_1000": 98.27, "classical_particle_per_1000": 11.56, "four_char_per_1000": 213.87, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9651, "recall": 0.9651, "f1": 0.9651}, "marker_cosine_to_reference": 0.9951, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "modern_particle_density_high", "message": "现代虚词密度偏高，可能残留普通中文/翻译腔。", "count": 98.27, "examples": []}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-001", "trigger": "
### pack / offline-agent-rule-v1 / pack=0.2.0
坐定了，定睛一看，才看出先生今天穿了一件很好看的暗绿袍子，挺硬的衬衫，小小的丝帽。这种衣服，除了行礼给奖的日子，他从不轻易穿起的。更可怪的，今天这全学堂都是肃静无哗的。最可怪的，后边那几排空椅子上，也坐满了人，这边是前任的县官和邮政局长，那边是赫叟那老头子。还有几位，我倒不认得了。这些人为什么来哩？赫叟那老头子，带了一本初级文法书摊在膝头上。他那副阔边眼镜，也放在书上，两眼睁睁的望着先生。
指标：{"output_metrics": {"char_count": 196, "cjk_char_count": 173, "sentence_count": 8, "mean_sentence_length": 21.62, "sentence_length_std": 10.55, "punctuation_per_1000": 132.95, "particle_per_1000": 225.43, "modern_particle_per_1000": 92.49, "classical_particle_per_1000": 11.56, "four_char_per_1000": 213.87, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 196, "cjk_char_count": 173, "sentence_count": 8, "mean_sentence_length": 21.62, "sentence_length_std": 10.55, "punctuation_per_1000": 132.95, "particle_per_1000": 231.21, "modern_particle_per_1000": 98.27, "classical_particle_per_1000": 11.56, "four_char_per_1000": 213.87, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9767, "recall": 0.9767, "f1": 0.9767}, "marker_cosine_to_reference": 0.9976, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "modern_particle_density_high", "message": "现代虚词密度偏高，可能残留普通中文/翻译腔。", "count": 92.49, "examples": []}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-016", "trigger": "呢", "evidence": "哩"}], 

# 失败案例
[
  {
    "case_index": 3,
    "locator": {
      "work": "第一集 《短篇小说》",
      "chapter": "一 最后一课 [2]",
      "page": "1",
      "segment_id": "seg_35b5eab564a8484cb5644a155637451a",
      "chunk_index": 0
    },
    "output_id": "out_b442e9ddbb8d4a0da56b5248008fb0a1",
    "reasons": [
      "多条规则词形证据未命中（3），需人工判断是否为合理变化。"
    ],
    "input_excerpt": "这一天早晨，我上学去，时候已很迟了，心中很怕先生要骂。况且昨天汉麦先生说过，今天他要考我们的动静词文法，我倒一个字都不记得了。我想到这里，格外害怕，心想还是逃学去玩一天吧。你看天气这样清明温暖。那边竹篱上，两个小鸟儿唱得怪好听。野外田里，普鲁士的兵士正在操演。我看了几乎把动静词的文法都丢在脑后了。幸亏我胆子还小，不敢真个逃学，赶紧跑上学去。",
    "reference_excerpt": "这一天早晨，我上学去，时候已很迟了，心中很怕先生要骂。况且昨天汉麦先生说过，今天他要考我们的动静词文法，我却一个字都不记得了。我想到这里，格外害怕，心想还是逃学去玩一天罢。你看天气如此清明温暖。那边竹篱上，两个小鸟儿唱得怪好听。野外田里，普鲁士的兵士正在操演。我看了几乎把动静词的文法都丢在脑后了。幸亏我胆子还小，不敢真个逃学，赶紧跑上学去。",
    "output_excerpt": "这一天早晨，我上学去，时候已很迟了，心中很怕先生要骂。况且昨天汉麦先生说过，今天他要考我们的动静词文法，我倒一个字都不记得了。我想到这里，格外害怕，心想还是逃学去玩一天罢。你看天气如此清明温暖。那边竹篱上，两个小鸟儿唱得怪好听。野外田里，普鲁士的兵士正在操演。我看了几乎把动静词的文法都丢在脑后了。幸亏我胆子还小，不敢真个逃学，赶紧跑上学去。",
    "retrieved_rule_ids": [
      "R-ALIGN-001",
      "R-ALIGN-002",
      "R-ALIGN-003",
      "R-ALIGN-007",
      "R-ALIGN-008",
      "R-ALIGN-009"
    ],
    "retrieved_exemplar_ids": [
      "ex_a53dcc1fe766411b825a154cdcbb08b4",
      "ex_42862b99c8394e81b0f2f20dc4f267f1",
      "ex_c9e5916368454a95bc79626d461eb842",
      "ex_6a402249c67c486cbef9cfa3b5ba2104",
      "ex_33568f97ec9d43a9a72dd46067bb88cf"
    ]
  },
  {
    "case_index": 5,
    "locator": {
      "work": "第一集 《短篇小说》",
      "chapter": "一 最后一课 [2]",
      "page": "1",
      "segment_id": "seg_042faab75228422a95bb31ecf0510d97",
      "chunk_index": 0
    },
    "output_id": "out_0219a2cb83fd4d04be64d20f34c906c2",
    "reasons": [
      "命中机械古雅/翻译腔等反面模式。",
      "多条规则词形证据未命中（4），需人工判断是否为合理变化。"
    ],
    "input_excerpt": "平日学堂刚上课的时候，总有很大的响声，开抽屉关抽屉的声音，先生铁戒尺的声音，种种响声，街上也常听得见。我本意还想趁这一阵乱响的里面混了进去。不料今天我走到的时候，里面静悄悄地一点声音都没有。我朝窗口一瞧，只见同班的学生都坐好了，汉麦先生拿着他那块铁戒尺，踱来踱去。我没法，只好硬着头皮，推门进去，脸上怪难为情的。幸亏先生还没有说什么，他瞧见我，但说孩子快坐好，我们已要开讲，不等你了。我一跳跳上了我的座位，心还是拍拍的跳。",
    "reference_excerpt": "平日学堂刚上课的时候，总有很大的响声，开抽屉关抽屉的声音，先生铁戒尺的声音，种种响声，街上也常听得见。我本意还想趁这一阵乱响的里面混了进去。不料今天我走到的时候，里面静悄悄地一点声音都没有。我朝窗口一瞧，只见同班的学生都坐好了，汉麦先生拿着他那块铁戒尺，踱来踱去。我没法，只好硬着头皮，推门进去，脸上怪难为情的。幸亏先生还没有说什么，他瞧见我，但说孩子快坐好，我们已要开讲，不等你了。我一跳跳上了我的座位，心还是拍拍的跳。",
    "output_excerpt": "平日学堂刚上课的时候，总有很大的响声，开抽屉关抽屉的声音，先生铁戒尺的声音，种种响声，街上也常听得见。我本意还想趁这一阵乱响的里面混了进去。不料今天我走到的时候，里面静悄悄地一点声音都没有。我朝窗口一瞧，只见同班的学生都坐好了，汉麦先生拿着他那块铁戒尺，踱来踱去。我没法，只好硬着头皮，推门进去，脸上怪难为情的。幸亏先生还没有说什么，他瞧见我，但说孩子快坐好，我们已要开讲，不等你了。我一跳跳上了我的座位，心还是拍拍的跳。",
    "retrieved_rule_ids": [
      "R-ALIGN-001",
      "R-ALIGN-002",
      "R-ALIGN-003",
      "R-ALIGN-007",
      "R-ALIGN-008",
      "R-ALIGN-009"
    ],
    "retrieved_exemplar_ids": [
      "ex_33568f97ec9d43a9a72dd46067bb88cf",
      "ex_42862b99c8394e81b0f2f20dc4f267f1",
      "ex_ffbad2ae7c69479bbfdf8c26dbf25541",
      "ex_6a402249c67c486cbef9cfa3b5ba2104",
      "ex_8b560937c51d4ef0825ce806b43eb0ca"
    ]
  },
  {
    "case_index": 6,
    "locator": {
      "work": "第一集 《短篇小说》",
      "chapter": "一 最后一课 [2]",
      "page": "1",
      "segment_id": "seg_9cee706618e54b1a901f9300f581cd4e",
      "chunk_index": 0
    },
    "output_id": "out_9f0908235858427b8bb14e9f79dd1167",
    "reasons": [
      "命中机械古雅/翻译腔等反面模式。",
      "多条规则词形证据未命中（3），需人工判断是否为合理变化。"
    ],
    "input_excerpt": "坐定了，定睛一看，才看出先生今天穿了一件很好看的暗绿袍子，挺硬的衬衫，小小的丝帽。这种衣服，除了行礼给奖的日子，他从不轻易穿起的。更可怪的，今天这全学堂都是肃静无哗的。最可怪的，后边那几排空椅子上，也坐满了人，这边是前任的县官和邮政局长，那边是赫叟那老头子。还有几位，我倒不认得了。这些人为什么来呢？赫叟那老头子，带了一本初级文法书摊在膝头上。他那副阔边眼镜，也放在书上，两眼睁睁的望着先生。",
    "reference_excerpt": "坐定了，定睛一看，才看出先生今天穿了一件很好看的暗绿袍子，挺硬的衬衫，小小的丝帽。这种衣服，除了行礼给奖的日子，他从不轻易穿起的。更可怪的，今天这全学堂都是肃静无哗的。最可怪的，后边那几排空椅子上，也坐满了人，这边是前任的县官和邮政局长，那边是赫叟那老头子。还有几位，我却不认得了。这些人为什么来呢？赫叟那老头子，带了一本初级文法书摊在膝头上。他那副阔边眼镜，也放在书上，两眼睁睁的望着先生。",
    "output_excerpt": "坐定了，定睛一看，才看出先生今天穿了一件很好看的暗绿袍子，挺硬的衬衫，小小的丝帽。这种衣服，除了行礼给奖的日子，他从不轻易穿起的。更可怪的，今天这全学堂都是肃静无哗的。最可怪的，后边那几排空椅子上，也坐满了人，这边是前任的县官和邮政局长，那边是赫叟那老头子。还有几位，我倒不认得了。这些人为什么来哩？赫叟那老头子，带了一本初级文法书摊在膝头上。他那副阔边眼镜，也放在书上，两眼睁睁的望着先生。",
    "retrieved_rule_ids": [
      "R-ALIGN-001",
      "R-ALIGN-002",
      "R-ALIGN-003",
      "R-ALIGN-007",
      "R-ALIGN-008",
      "R-ALIGN-009"
    ],
    "retrieved_exemplar_ids": [
      "ex_32b6cc02f53049e887a47776b12cdd2f",
      "ex_42862b99c8394e81b0f2f20dc4f267f1",
      "ex_6a402249c67c486cbef9cfa3b5ba2104",
      "ex_33568f97ec9d43a9a72dd46067bb88cf",
      "ex_c9e5916368454a95bc79626d461eb842"
    ]
  }
]