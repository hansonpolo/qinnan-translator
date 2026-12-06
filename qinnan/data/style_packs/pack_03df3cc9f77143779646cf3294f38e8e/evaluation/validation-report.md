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
      "mean_automated_score": 85.917,
      "mean_marker_cosine_to_reference": 0.682,
      "mean_char_bigram_f1": 0.878,
      "mean_content_retention": 1.0,
      "mean_forbidden_hits": 0.0,
      "mean_length_ratio": 1.0,
      "rule_evidence_hits": 5,
      "rule_evidence_misses": 44,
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
      "successful_count": 0,
      "error_count": 6,
      "mean_automated_score": 0.0,
      "mean_marker_cosine_to_reference": 0.0,
      "mean_char_bigram_f1": 0.0,
      "mean_content_retention": 0.0,
      "mean_forbidden_hits": 0.0,
      "mean_length_ratio": 0.0,
      "rule_evidence_hits": 0,
      "rule_evidence_misses": 0,
      "models": [],
      "pack_versions": [],
      "top_retrieved_rules": {},
      "retrieved_exemplar_count": 0
    },
    "generic": {
      "case_count": 6,
      "successful_count": 0,
      "error_count": 6,
      "mean_automated_score": 0.0,
      "mean_marker_cosine_to_reference": 0.0,
      "mean_char_bigram_f1": 0.0,
      "mean_content_retention": 0.0,
      "mean_forbidden_hits": 0.0,
      "mean_length_ratio": 0.0,
      "rule_evidence_hits": 0,
      "rule_evidence_misses": 0,
      "models": [],
      "pack_versions": [],
      "top_retrieved_rules": {},
      "retrieved_exemplar_count": 0
    },
    "pack": {
      "case_count": 6,
      "successful_count": 0,
      "error_count": 6,
      "mean_automated_score": 0.0,
      "mean_marker_cosine_to_reference": 0.0,
      "mean_char_bigram_f1": 0.0,
      "mean_content_retention": 0.0,
      "mean_forbidden_hits": 0.0,
      "mean_length_ratio": 0.0,
      "rule_evidence_hits": 0,
      "rule_evidence_misses": 0,
      "models": [],
      "pack_versions": [],
      "top_retrieved_rules": {},
      "retrieved_exemplar_count": 0
    }
  },
  "deltas": {
    "pack_minus_plain": -85.917,
    "pack_minus_bare": 0.0,
    "pack_minus_generic": 0.0
  },
  "failure_case_count": 6,
  "isolation": {
    "checked_segments": 1306,
    "exemplar_count": 100,
    "rule_count": 88,
    "exemplar_leaks": [],
    "rule_leaks": []
  },
  "evaluation_model_configured": false,
  "independent_session": "所有生成/评价请求均为无共享聊天历史的独立 API 调用；可另配评价模型。",
  "human_blind_review_required": true,
  "auto_metrics_note": "自动指标仅用于辅助筛查，不能作为唯一评估或发布依据；必须保留人工盲评与失败案例复核。",
  "test_set_reuse_warning": "验证集可用于迭代校准；不得将最终测试集用于规则生成或参数调整。",
  "test_used_for_tuning": false,
  "pack_id": "pack_fe37d463e0fd427e888bc24f364e3793",
  "pack_version": "0.1.0",
  "component_hash": "da746deca20ba608d387f1b2b1c0c9a4ef213ecb593b4bb45d26b793ab023c41",
  "run_id": "eval_6298f88a4dec4d2698a5b6ed4d7b7b90",
  "generated_at": "2026-11-20T11:02:55+00:00"
}

## 案例 1 / {'work': '拊掌录', 'chapter': '李迫大梦', 'page': '1', 'segment_id': 'seg_f2bc9fde25e645a98ae7a213b7898144', 'chunk_index': 0}
- 输入：凡人苟渡黑逞河者，与言加齿几而山，必能忆之。
山为亚巴拉姜山的分支，耸然矗河的西岸，其高际天，实为河上的镇山。
四时代谢，及旦晚阴晴，山容辄随物候而变，因的村庄中承家的妇恒视这山若寒暑表。
若在晴稳时，则山色青紫驳露，接于蔚蓝的中，空翠爽肌；或天淡无云，则峰尖如被云巾，蓊然作白气，斜日倒烛，则片云直幻为圆光，周转岩顶，如仙人的现其圆明者。
山趺的下，村人炊烟缕缕而上，树阴辄出楼角及瓦缝，隐隐若画。
是村古了，方美洲新立，荷兰人曾于这殖民；年代既久，村人于是就不专属荷兰，然荷人遗宅犹有存者。
宅的墙墉，均砌小砖，砖盖得诸荷兰。
窗眼作木格，古制触目。
屋角四翘，屋顶置箭羽，乘信风而转，用表风色。
- 参考译文：凡人苟渡黑逞河者，与言加齿几而山，必能忆之。山为亚巴拉姜山之分支，耸然矗河之西岸，其高际天，实为河上之镇山。四时代谢，及旦晚阴晴，山容辄随物候而变，因之村庄中承家之妇恒视此山若寒暑表焉。若在晴稳时，则山色青紫驳露，接于蔚蓝之中，空翠爽肌；或天淡无云，则峰尖如被云巾，蓊然作白气，斜日倒烛，则片云直幻为圆光，周转岩顶，如仙人之现其圆明焉者。山趺之下，村人炊烟缕缕而上，树阴辄出楼角及瓦缝，隐隐若画。是村古矣，方美洲新立，荷兰人曾于此殖民；年代既久，村人乃不专属荷兰，然荷人遗宅犹有存者。宅之墙墉，均砌小砖，砖盖得诸荷兰。窗眼作木格，古制触目。屋角四翘，屋顶置箭羽，乘信风而转，用表风色。
### plain / local-rule-normalizer-v1 / pack=0.1.0
凡人苟渡黑逞河者，与言加齿几而山，必能忆之。
山为亚巴拉姜山的分支，耸然矗河的西岸，其高际天，实为河上的镇山。
四时代谢，及旦晚阴晴，山容辄随物候而变，因的村庄中承家的妇恒视这山若寒暑表。
若在晴稳时，则山色青紫驳露，接于蔚蓝的中，空翠爽肌；或天淡无云，则峰尖如被云巾，蓊然作白气，斜日倒烛，则片云直幻为圆光，周转岩顶，如仙人的现其圆明者。
山趺的下，村人炊烟缕缕而上，树阴辄出楼角及瓦缝，隐隐若画。
是村古了，方美洲新立，荷兰人曾于这殖民；年代既久，村人于是就不专属荷兰，然荷人遗宅犹有存者。
宅的墙墉，均砌小砖，砖盖得诸荷兰。
窗眼作木格，古制触目。
屋角四翘，屋顶置箭羽，乘信风而转，用表风色。
指标：{"output_metrics": {"char_count": 292, "cjk_char_count": 251, "sentence_count": 11, "mean_sentence_length": 22.82, "sentence_length_std": 8.87, "punctuation_per_1000": 163.35, "particle_per_1000": 167.33, "modern_particle_per_1000": 39.84, "classical_particle_per_1000": 35.86, "four_char_per_1000": 215.14, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 292, "cjk_char_count": 251, "sentence_count": 11, "mean_sentence_length": 22.82, "sentence_length_std": 9.2, "punctuation_per_1000": 163.35, "particle_per_1000": 159.36, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 79.68, "four_char_per_1000": 215.14, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.88, "recall": 0.88, "f1": 0.88}, "marker_cosine_to_reference": 0.4915, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "LIN-ALIGN-039", "trigger": "的", "evidence": "之"}], "evidence_misses": [{"rule_code": "LIN-ALIGN-002", "trigger": "于是就", "expected_evidence": "遂", "source": "吟边燕语 1", "
### bare /  / pack=0.1.0

指标：{}
### generic /  / pack=0.1.0

指标：{}
### pack /  / pack=0.1.0

指标：{}

## 案例 2 / {'work': '拊掌录', 'chapter': '李迫大梦', 'page': '1', 'segment_id': 'seg_57ca6f8640f94d84a36811b233a93dc2', 'chunk_index': 0}
- 输入：村中有李迫·樊·温格耳者，温驯而寡过，旧望也。
先烈恒以武功著，而先烈勇质于是就不附诸其人的身。
其人匪特温驯已也，且睦邻而善事其妻，唯其惧内，于是村中的主妇咸谓李迫忠能事妇人，礼重如长者。
天下人苟得阃教检束，无不扶服如鼠猬了；其处外接物，安能长王其气？是犹铁质锻的烈火，长短随锻人所命耳。
可知密帐温帏中的教养，较诸牧师的演说，变化气质，为倍十也。
由这观之，家有悍妻，转为男子的福；是果名为福也，则李迫的福已殊异于常人了。
- 参考译文：村中有李迫·樊·温格耳者，温驯而寡过，旧望也。先烈恒以武功著，而先烈勇质乃不附诸其人之身。其人匪特温驯已也，且睦邻而善事其妻，唯其惧内，于是村中之主妇咸谓李迫忠能事妇人，礼重如长者。天下人苟得阃教检束，无不扶服如鼠猬矣；其处外接物，安能长王其气？是犹铁质锻之烈火，长短随锻人所命耳。可知密帐温帏中之教养，较诸牧师之演说，变化气质，为倍十也。由此观之，家有悍妻，转为男子之福；是果名为福也，则李迫之福已殊异于常人矣。
### plain / local-rule-normalizer-v1 / pack=0.1.0
村中有李迫·樊·温格耳者，温驯而寡过，旧望也。
先烈恒以武功著，而先烈勇质于是就不附诸其人的身。
其人匪特温驯已也，且睦邻而善事其妻，唯其惧内，于是村中的主妇咸谓李迫忠能事妇人，礼重如长者。
天下人苟得阃教检束，无不扶服如鼠猬了；其处外接物，安能长王其气？是犹铁质锻的烈火，长短随锻人所命耳。
可知密帐温帏中的教养，较诸牧师的演说，变化气质，为倍十也。
由这观之，家有悍妻，转为男子的福；是果名为福也，则李迫的福已殊异于常人了。
指标：{"output_metrics": {"char_count": 209, "cjk_char_count": 182, "sentence_count": 9, "mean_sentence_length": 20.22, "sentence_length_std": 8.3, "punctuation_per_1000": 148.35, "particle_per_1000": 247.25, "modern_particle_per_1000": 49.45, "classical_particle_per_1000": 93.41, "four_char_per_1000": 214.29, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 207, "cjk_char_count": 180, "sentence_count": 9, "mean_sentence_length": 20.0, "sentence_length_std": 8.27, "punctuation_per_1000": 150.0, "particle_per_1000": 233.33, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 138.89, "four_char_per_1000": 216.67, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.8729, "recall": 0.8827, "f1": 0.8778}, "marker_cosine_to_reference": 0.6783, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "LIN-ALIGN-039", "trigger": "的", "evidence": "之"}], "evidence_misses": [{"rule_code": "LIN-ALIGN-002", "trigger": "于是就", "expected_evidence": "遂", "source": "吟边燕语 1"
### bare /  / pack=0.1.0

指标：{}
### generic /  / pack=0.1.0

指标：{}
### pack /  / pack=0.1.0

指标：{}

## 案例 3 / {'work': '拊掌录', 'chapter': '李迫大梦', 'page': '1', 'segment_id': 'seg_5f581017f63747ee9f1300f18d78b5b2', 'chunk_index': 0}
- 输入：李迫每出，遇邻妇，辄呜呜自鸣其苦趣；于是邻妇怜之，偶聚，亦诮其妻为过举。
其村中小儿见李迫驯而不忤，辄噪随其后，与的调诙。
李迫的处儿中，亦水乳，百窘不见忤状，且助的戏，告以古红人的事迹，小儿听者津津然。
于是李迫每出，则群儿引襟而行，履迹相续，或直趣其背，拈其须，虽狎不怒。
至于狞狗见之，亦噤而不吠，似悦的也。
李迫的见重于村人如这，而独惰于治生。
- 参考译文：李迫每出，遇邻妇，辄呜呜自鸣其苦趣；于是邻妇怜之，偶聚，亦诮其妻为过举。其村中小儿见李迫驯而不忤，辄噪随其后，与之调诙。李迫之处儿中，亦水乳，百窘不见忤状，且助之戏，告以古红人之事迹，小儿听者津津然。于是李迫每出，则群儿引襟而行，履迹相续，或直趣其背，拈其须，虽狎弗怒。至于狞狗见之，亦噤而弗吠，似悦之也。李迫之见重于村人如此，而独惰于治生。
### plain / local-rule-normalizer-v1 / pack=0.1.0
李迫每出，遇邻妇，辄呜呜自鸣其苦趣；于是邻妇怜之，偶聚，亦诮其妻为过举。
其村中小儿见李迫驯而不忤，辄噪随其后，与的调诙。
李迫的处儿中，亦水乳，百窘不见忤状，且助的戏，告以古红人的事迹，小儿听者津津然。
于是李迫每出，则群儿引襟而行，履迹相续，或直趣其背，拈其须，虽狎不怒。
至于狞狗见之，亦噤而不吠，似悦的也。
李迫的见重于村人如这，而独惰于治生。
指标：{"output_metrics": {"char_count": 171, "cjk_char_count": 145, "sentence_count": 7, "mean_sentence_length": 20.71, "sentence_length_std": 7.23, "punctuation_per_1000": 179.31, "particle_per_1000": 234.48, "modern_particle_per_1000": 41.38, "classical_particle_per_1000": 110.34, "four_char_per_1000": 186.21, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 171, "cjk_char_count": 145, "sentence_count": 7, "mean_sentence_length": 20.71, "sentence_length_std": 7.23, "punctuation_per_1000": 179.31, "particle_per_1000": 241.38, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 165.52, "four_char_per_1000": 186.21, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.875, "recall": 0.875, "f1": 0.875}, "marker_cosine_to_reference": 0.7368, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "LIN-ALIGN-039", "trigger": "的", "evidence": "之"}], "evidence_misses": [{"rule_code": "LIN-ALIGN-015", "trigger": "不", "expected_evidence": "弗", "source": "吟边燕语 1",
### bare /  / pack=0.1.0

指标：{}
### generic /  / pack=0.1.0

指标：{}
### pack /  / pack=0.1.0

指标：{}

## 案例 4 / {'work': '拊掌录', 'chapter': '李迫大梦', 'page': '1', 'segment_id': 'seg_7cc8fd2317d54e8795d6666ab9fa2a5b', 'chunk_index': 0}
- 输入：李迫的为人，固非惰，譬如垂竿钓鱼，竟日不得一鱼，李迫亦夷然无忤；有时荷枪登峰入谷，穷日至晚，得数松鼠，即以为足，我无
- 参考译文：李迫之为人，固非惰，譬如垂竿钓鱼，竟日不得一鱼，李迫亦夷然无忤；有时荷枪登峰入谷，穷日至晚，得数松鼠，即以为足，余无
### plain / local-rule-normalizer-v1 / pack=0.1.0
李迫的为人，固非惰，譬如垂竿钓鱼，竟日不得一鱼，李迫亦夷然无忤；有时荷枪登峰入谷，穷日至晚，得数松鼠，即以为足，我无
指标：{"output_metrics": {"char_count": 58, "cjk_char_count": 49, "sentence_count": 2, "mean_sentence_length": 24.5, "sentence_length_std": 2.5, "punctuation_per_1000": 183.67, "particle_per_1000": 102.04, "modern_particle_per_1000": 20.41, "classical_particle_per_1000": 20.41, "four_char_per_1000": 183.67, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 58, "cjk_char_count": 49, "sentence_count": 2, "mean_sentence_length": 24.5, "sentence_length_std": 2.5, "punctuation_per_1000": 183.67, "particle_per_1000": 102.04, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 40.82, "four_char_per_1000": 183.67, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9167, "recall": 0.9167, "f1": 0.9167}, "marker_cosine_to_reference": 0.875, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "LIN-ALIGN-015", "trigger": "不", "expected_evidence": "弗", "source": "吟边燕语 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}, {"rule_code": "LIN
### bare /  / pack=0.1.0

指标：{}
### generic /  / pack=0.1.0

指标：{}
### pack /  / pack=0.1.0

指标：{}

## 案例 5 / {'work': '拊掌录', 'chapter': '李迫大梦', 'page': '1', 'segment_id': 'seg_137d731980de4941b33ed2154adfcde3', 'chunk_index': 0}
- 输入：冀也。
若邻居有事，则悉力助之，虽秽恶的役及打稻编篱，均踊跃勉趋其事，无有所却。
妇人苟授以笺柬，那即为邮，凡其夫所不屑为，苟授李迫，李迫咸诺。
总言之：盖李迫忠于为人，而惰于为己的。
苟自行其田，则推却退衄以为苦，自云：“我田硗，举村田殆我田为至硗，即使力耕，岁获亦否。
”因的己田的篱委于泥滓，所畜牛即自啮其园蔬，李迫无恤也。
盖李迫的田，稂莠的长，如得人培植的力，日值增高。
李迫有时亦奋迅将行田，而天雨又适至了。
因的广田都荒，独留二亩莳秣及薯蓣而已。
- 参考译文：冀也。若邻居有事，则悉力助之，虽秽恶之役及打稻编篱，均踊跃勉趋其事，无有所却。妇人苟授以笺柬，彼即为邮，凡其夫所不屑为，苟授李迫，李迫咸诺。总言之：盖李迫忠于为人，而惰于为己者也。苟自行其田，则推却退衄以为苦，自云：“吾田硗，举村田殆吾田为至硗，即使力耕，岁获亦否。”因之己田之篱委于泥滓，所畜牛即自啮其园蔬，李迫无恤也。盖李迫之田，稂莠之长，如得人培植之力，日值增高。李迫有时亦奋迅将行田，而天雨又适至矣。因之广田皆荒，独留二亩莳秣及薯蓣而已。
### plain / local-rule-normalizer-v1 / pack=0.1.0
冀也。
若邻居有事，则悉力助之，虽秽恶的役及打稻编篱，均踊跃勉趋其事，无有所却。
妇人苟授以笺柬，那即为邮，凡其夫所不屑为，苟授李迫，李迫咸诺。
总言之：盖李迫忠于为人，而惰于为己的。
苟自行其田，则推却退衄以为苦，自云：“我田硗，举村田殆我田为至硗，即使力耕，岁获亦否。
”因的己田的篱委于泥滓，所畜牛即自啮其园蔬，李迫无恤也。
盖李迫的田，稂莠的长，如得人培植的力，日值增高。
李迫有时亦奋迅将行田，而天雨又适至了。
因的广田都荒，独留二亩莳秣及薯蓣而已。
指标：{"output_metrics": {"char_count": 222, "cjk_char_count": 188, "sentence_count": 9, "mean_sentence_length": 20.89, "sentence_length_std": 9.12, "punctuation_per_1000": 180.85, "particle_per_1000": 228.72, "modern_particle_per_1000": 47.87, "classical_particle_per_1000": 69.15, "four_char_per_1000": 186.17, "dialogue_ratio": 0.122}, "reference_metrics": {"char_count": 223, "cjk_char_count": 189, "sentence_count": 9, "mean_sentence_length": 21.0, "sentence_length_std": 9.07, "punctuation_per_1000": 179.89, "particle_per_1000": 227.51, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 121.69, "four_char_per_1000": 185.19, "dialogue_ratio": 0.117}, "char_bigram_f1": {"precision": 0.861, "recall": 0.8564, "f1": 0.8587}, "marker_cosine_to_reference": 0.6675, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "LIN-ALIGN-039", "trigger": "的", "evidence": "之"}], "evidence_misses": [{"rule_code": "LIN-ALIGN-001", "trigger": "都", "expected_evidence": "皆", "source": "离恨天 
### bare /  / pack=0.1.0

指标：{}
### generic /  / pack=0.1.0

指标：{}
### pack /  / pack=0.1.0

指标：{}

## 案例 6 / {'work': '拊掌录', 'chapter': '李迫大梦', 'page': '1', 'segment_id': 'seg_43426743acb440c5a591fbbc8b5ea434', 'chunk_index': 0}
- 输入：李迫的子，褴缕如孤露。
子说小李迫，性质于是就酷肖其父，袭其父的旧衣，宛然一李迫也。
出辄随母的跟，服其父的敝裤，裤巨，则以手引之，犹贵妇人在雨中的自引其裙裾然。
然李迫者，乐天人也，长日汶汶，似机轴的上濡膏满之，溃不能动；自谓人生度这时世，平安无忧患事也。
食辄不检，遇其贱而易得者即需为日食，意受一辨尼的馁甘也，若力一金镑的工，则为惫。
长日摇首噫气，悠悠然心安而理得，设非其妻日呶呶用力攻其耳，则李迫于人间初无忧烦的事。
李迫一举一动，其妻必丑诋之，习为常事而已。
方其受诋时，李迫则耸肩举目，摇首而他顾，久于是就成为恒性。
然尚巧藏而诡笑，不你，亦得詈责。
久的无术，于是就潜出舍外而避之。
所云舍外，盖直万古怕妇的人乐土也。
- 参考译文：李迫之子，褴缕如孤露。子曰小李迫，性质乃酷肖其父，袭其父之旧衣，宛然一李迫也。出辄随母之跟，服其父之敝裤，裤巨，则以手引之，犹贵妇人在雨中之自引其裙裾然。然李迫者，乐天人也，长日汶汶，似机轴之上濡膏满之，溃不能动；自谓人生度此时世，平安无忧患事也。食辄不检，遇其贱而易得者即需为日食，意受一辨尼之馁甘也，若力一金镑之工，则为惫。长日摇首噫气，悠悠然心安而理得，设非其妻日呶呶用力攻其耳，则李迫于人间初无忧烦之事。李迫一举一动，其妻必丑诋之，习为常事而已。方其受诋时，李迫则耸肩举目，摇首而他顾，久乃成为恒性。然尚巧藏而诡笑，不尔，亦得詈责。久之无术，乃潜出舍外而避之。所云舍外，盖直万古怕妇之人乐土也。
### plain / local-rule-normalizer-v1 / pack=0.1.0
李迫的子，褴缕如孤露。
子说小李迫，性质于是就酷肖其父，袭其父的旧衣，宛然一李迫也。
出辄随母的跟，服其父的敝裤，裤巨，则以手引之，犹贵妇人在雨中的自引其裙裾然。
然李迫者，乐天人也，长日汶汶，似机轴的上濡膏满之，溃不能动；自谓人生度这时世，平安无忧患事也。
食辄不检，遇其贱而易得者即需为日食，意受一辨尼的馁甘也，若力一金镑的工，则为惫。
长日摇首噫气，悠悠然心安而理得，设非其妻日呶呶用力攻其耳，则李迫于人间初无忧烦的事。
李迫一举一动，其妻必丑诋之，习为常事而已。
方其受诋时，李迫则耸肩举目，摇首而他顾，久于是就成为恒性。
然尚巧藏而诡笑，不你，亦得詈责。
久的无术，于是就潜出舍外而避之。
所云舍外，盖直万古怕妇的人乐土也。
指标：{"output_metrics": {"char_count": 307, "cjk_char_count": 266, "sentence_count": 12, "mean_sentence_length": 22.17, "sentence_length_std": 9.16, "punctuation_per_1000": 154.14, "particle_per_1000": 240.6, "modern_particle_per_1000": 41.35, "classical_particle_per_1000": 93.98, "four_char_per_1000": 203.01, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 301, "cjk_char_count": 260, "sentence_count": 12, "mean_sentence_length": 21.67, "sentence_length_std": 9.23, "punctuation_per_1000": 157.69, "particle_per_1000": 219.23, "modern_particle_per_1000": 0.0, "classical_particle_per_1000": 126.92, "four_char_per_1000": 200.0, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.8491, "recall": 0.8687, "f1": 0.8588}, "marker_cosine_to_reference": 0.6449, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "LIN-ALIGN-039", "trigger": "的", "evidence": "之"}], "evidence_misses": [{"rule_code": "LIN-ALIGN-002", "trigger": "于是就", "expected_evidence": "遂", "source": "吟边燕语
### bare /  / pack=0.1.0

指标：{}
### generic /  / pack=0.1.0

指标：{}
### pack /  / pack=0.1.0

指标：{}

# 失败案例
[
  {
    "case_index": 1,
    "locator": {
      "work": "拊掌录",
      "chapter": "李迫大梦",
      "page": "1",
      "segment_id": "seg_f2bc9fde25e645a98ae7a213b7898144",
      "chunk_index": 0
    },
    "output_id": "out_64e28a48ec2f49c7a6da1d702d8b2211",
    "reasons": [
      "生成失败：尚未配置「stylistic_translation」角色的模型。请先在“API 与模型配置”中填写 Base URL、模型名和 API Key；系统不会使用任何默认生成模型。"
    ],
    "input_excerpt": "凡人苟渡黑逞河者，与言加齿几而山，必能忆之。\n山为亚巴拉姜山的分支，耸然矗河的西岸，其高际天，实为河上的镇山。\n四时代谢，及旦晚阴晴，山容辄随物候而变，因的村庄中承家的妇恒视这山若寒暑表。\n若在晴稳时，则山色青紫驳露，接于蔚蓝的中，空翠爽肌；或天淡无云，则峰尖如被云巾，蓊然作白气，斜日倒烛，则片云直幻为圆光，周转岩顶，如仙人的现其圆明者。\n山趺的下，村人炊烟缕缕而上，树阴辄出楼角及瓦缝，隐隐若画。\n是村古了，方美洲新立，荷兰人曾于这殖民；年代既久，村人于是就不专属荷兰，然荷人遗宅犹有存者。\n宅的墙墉，均砌小砖，砖盖得诸荷兰。\n窗眼作木格，古制触目。\n屋角四翘，屋顶置箭羽，乘信风而转，用表风色。",
    "reference_excerpt": "凡人苟渡黑逞河者，与言加齿几而山，必能忆之。山为亚巴拉姜山之分支，耸然矗河之西岸，其高际天，实为河上之镇山。四时代谢，及旦晚阴晴，山容辄随物候而变，因之村庄中承家之妇恒视此山若寒暑表焉。若在晴稳时，则山色青紫驳露，接于蔚蓝之中，空翠爽肌；或天淡无云，则峰尖如被云巾，蓊然作白气，斜日倒烛，则片云直幻为圆光，周转岩顶，如仙人之现其圆明焉者。山趺之下，村人炊烟缕缕而上，树阴辄出楼角及瓦缝，隐隐若画。是村古矣，方美洲新立，荷兰人曾于此殖民；年代既久，村人乃不专属荷兰，然荷人遗宅犹有存者。宅之墙墉，均砌小砖，砖盖得诸荷兰。窗眼作木格，古制触目。屋角四翘，屋顶置箭羽，乘信风而转，用表风色。",
    "output_excerpt": "",
    "retrieved_rule_ids": [],
    "retrieved_exemplar_ids": []
  },
  {
    "case_index": 2,
    "locator": {
      "work": "拊掌录",
      "chapter": "李迫大梦",
      "page": "1",
      "segment_id": "seg_57ca6f8640f94d84a36811b233a93dc2",
      "chunk_index": 0
    },
    "output_id": "out_920cec6764f54cffb9d21970b7e8e273",
    "reasons": [
      "生成失败：尚未配置「stylistic_translation」角色的模型。请先在“API 与模型配置”中填写 Base URL、模型名和 API Key；系统不会使用任何默认生成模型。"
    ],
    "input_excerpt": "村中有李迫·樊·温格耳者，温驯而寡过，旧望也。\n先烈恒以武功著，而先烈勇质于是就不附诸其人的身。\n其人匪特温驯已也，且睦邻而善事其妻，唯其惧内，于是村中的主妇咸谓李迫忠能事妇人，礼重如长者。\n天下人苟得阃教检束，无不扶服如鼠猬了；其处外接物，安能长王其气？是犹铁质锻的烈火，长短随锻人所命耳。\n可知密帐温帏中的教养，较诸牧师的演说，变化气质，为倍十也。\n由这观之，家有悍妻，转为男子的福；是果名为福也，则李迫的福已殊异于常人了。",
    "reference_excerpt": "村中有李迫·樊·温格耳者，温驯而寡过，旧望也。先烈恒以武功著，而先烈勇质乃不附诸其人之身。其人匪特温驯已也，且睦邻而善事其妻，唯其惧内，于是村中之主妇咸谓李迫忠能事妇人，礼重如长者。天下人苟得阃教检束，无不扶服如鼠猬矣；其处外接物，安能长王其气？是犹铁质锻之烈火，长短随锻人所命耳。可知密帐温帏中之教养，较诸牧师之演说，变化气质，为倍十也。由此观之，家有悍妻，转为男子之福；是果名为福也，则李迫之福已殊异于常人矣。",
    "output_excerpt": "",
    "retrieved_rule_ids": [],
    "retrieved_exemplar_ids": []
  },
  {
    "case_index": 3,
    "locator": {
      "work": "拊掌录",
      "chapter": "李迫大梦",
      "page": "1",
      "segment_id": "seg_5f581017f63747ee9f1300f18d78b5b2",
      "chunk_index": 0
    },
    "output_id": "out_7c69a5f8705546568556573dfdd41c02",
    "reasons": [
      "生成失败：尚未配置「stylistic_translation」角色的模型。请先在“API 与模型配置”中填写 Base URL、模型名和 API Key；系统不会使用任何默认生成模型。"
    ],
    "input_excerpt": "李迫每出，遇邻妇，辄呜呜自鸣其苦趣；于是邻妇怜之，偶聚，亦诮其妻为过举。\n其村中小儿见李迫驯而不忤，辄噪随其后，与的调诙。\n李迫的处儿中，亦水乳，百窘不见忤状，且助的戏，告以古红人的事迹，小儿听者津津然。\n于是李迫每出，则群儿引襟而行，履迹相续，或直趣其背，拈其须，虽狎不怒。\n至于狞狗见之，亦噤而不吠，似悦的也。\n李迫的见重于村人如这，而独惰于治生。",
    "reference_excerpt": "李迫每出，遇邻妇，辄呜呜自鸣其苦趣；于是邻妇怜之，偶聚，亦诮其妻为过举。其村中小儿见李迫驯而不忤，辄噪随其后，与之调诙。李迫之处儿中，亦水乳，百窘不见忤状，且助之戏，告以古红人之事迹，小儿听者津津然。于是李迫每出，则群儿引襟而行，履迹相续，或直趣其背，拈其须，虽狎弗怒。至于狞狗见之，亦噤而弗吠，似悦之也。李迫之见重于村人如此，而独惰于治生。",
    "output_excerpt": "",
    "retrieved_rule_ids": [],
    "retrieved_exemplar_ids": []
  },
  {
    "case_index": 4,
    "locator": {
      "work": "拊掌录",
      "chapter": "李迫大梦",
      "page": "1",
      "segment_id": "seg_7cc8fd2317d54e8795d6666ab9fa2a5b",
      "chunk_index": 0
    },
    "output_id": "out_cf711f3029a1467185da906e267fee77",
    "reasons": [
      "生成失败：尚未配置「stylistic_translation」角色的模型。请先在“API 与模型配置”中填写 Base URL、模型名和 API Key；系统不会使用任何默认生成模型。"
    ],
    "input_excerpt": "李迫的为人，固非惰，譬如垂竿钓鱼，竟日不得一鱼，李迫亦夷然无忤；有时荷枪登峰入谷，穷日至晚，得数松鼠，即以为足，我无",
    "reference_excerpt": "李迫之为人，固非惰，譬如垂竿钓鱼，竟日不得一鱼，李迫亦夷然无忤；有时荷枪登峰入谷，穷日至晚，得数松鼠，即以为足，余无",
    "output_excerpt": "",
    "retrieved_rule_ids": [],
    "retrieved_exemplar_ids": []
  },
  {
    "case_index": 5,
    "locator": {
      "work": "拊掌录",
      "chapter": "李迫大梦",
      "page": "1",
      "segment_id": "seg_137d731980de4941b33ed2154adfcde3",
      "chunk_index": 0
    },
    "output_id": "out_409ab6a82fe747e889821c636970e471",
    "reasons": [
      "生成失败：尚未配置「stylistic_translation」角色的模型。请先在“API 与模型配置”中填写 Base URL、模型名和 API Key；系统不会使用任何默认生成模型。"
    ],
    "input_excerpt": "冀也。\n若邻居有事，则悉力助之，虽秽恶的役及打稻编篱，均踊跃勉趋其事，无有所却。\n妇人苟授以笺柬，那即为邮，凡其夫所不屑为，苟授李迫，李迫咸诺。\n总言之：盖李迫忠于为人，而惰于为己的。\n苟自行其田，则推却退衄以为苦，自云：“我田硗，举村田殆我田为至硗，即使力耕，岁获亦否。\n”因的己田的篱委于泥滓，所畜牛即自啮其园蔬，李迫无恤也。\n盖李迫的田，稂莠的长，如得人培植的力，日值增高。\n李迫有时亦奋迅将行田，而天雨又适至了。\n因的广田都荒，独留二亩莳秣及薯蓣而已。",
    "reference_excerpt": "冀也。若邻居有事，则悉力助之，虽秽恶之役及打稻编篱，均踊跃勉趋其事，无有所却。妇人苟授以笺柬，彼即为邮，凡其夫所不屑为，苟授李迫，李迫咸诺。总言之：盖李迫忠于为人，而惰于为己者也。苟自行其田，则推却退衄以为苦，自云：“吾田硗，举村田殆吾田为至硗，即使力耕，岁获亦否。”因之己田之篱委于泥滓，所畜牛即自啮其园蔬，李迫无恤也。盖李迫之田，稂莠之长，如得人培植之力，日值增高。李迫有时亦奋迅将行田，而天雨又适至矣。因之广田皆荒，独留二亩莳秣及薯蓣而已。",
    "output_excerpt": "",
    "retrieved_rule_ids": [],
    "retrieved_exemplar_ids": []
  },
  {
    "case_index": 6,
    "locator": {
      "work": "拊掌录",
      "chapter": "李迫大梦",
      "page": "1",
      "segment_id": "seg_43426743acb440c5a591fbbc8b5ea434",
      "chunk_index": 0
    },
    "output_id": "out_fca8aa95803944578659f159736f65d9",
    "reasons": [
      "生成失败：尚未配置「stylistic_translation」角色的模型。请先在“API 与模型配置”中填写 Base URL、模型名和 API Key；系统不会使用任何默认生成模型。"
    ],
    "input_excerpt": "李迫的子，褴缕如孤露。\n子说小李迫，性质于是就酷肖其父，袭其父的旧衣，宛然一李迫也。\n出辄随母的跟，服其父的敝裤，裤巨，则以手引之，犹贵妇人在雨中的自引其裙裾然。\n然李迫者，乐天人也，长日汶汶，似机轴的上濡膏满之，溃不能动；自谓人生度这时世，平安无忧患事也。\n食辄不检，遇其贱而易得者即需为日食，意受一辨尼的馁甘也，若力一金镑的工，则为惫。\n长日摇首噫气，悠悠然心安而理得，设非其妻日呶呶用力攻其耳，则李迫于人间初无忧烦的事。\n李迫一举一动，其妻必丑诋之，习为常事而已。\n方其受诋时，李迫则耸肩举目，摇首而他顾，久于是就成为恒性。\n然尚巧藏而诡笑，不你，亦得詈责。\n久的无术，于是就潜出舍外而避之。\n所云舍外，盖直万古怕妇的人乐土也。",
    "reference_excerpt": "李迫之子，褴缕如孤露。子曰小李迫，性质乃酷肖其父，袭其父之旧衣，宛然一李迫也。出辄随母之跟，服其父之敝裤，裤巨，则以手引之，犹贵妇人在雨中之自引其裙裾然。然李迫者，乐天人也，长日汶汶，似机轴之上濡膏满之，溃不能动；自谓人生度此时世，平安无忧患事也。食辄不检，遇其贱而易得者即需为日食，意受一辨尼之馁甘也，若力一金镑之工，则为惫。长日摇首噫气，悠悠然心安而理得，设非其妻日呶呶用力攻其耳，则李迫于人间初无忧烦之事。李迫一举一动，其妻必丑诋之，习为常事而已。方其受诋时，李迫则耸肩举目，摇首而他顾，久乃成为恒性。然尚巧藏而诡笑，不尔，亦得詈责。久之无术，乃潜出舍外而避之。所云舍外，盖直万古怕妇之人乐土也。",
    "output_excerpt": "",
    "retrieved_rule_ids": [],
    "retrieved_exemplar_ids": []
  }
]