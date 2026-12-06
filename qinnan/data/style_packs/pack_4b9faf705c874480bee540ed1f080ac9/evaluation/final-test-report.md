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
      "mean_automated_score": 84.145,
      "mean_marker_cosine_to_reference": 0.708,
      "mean_char_bigram_f1": 0.942,
      "mean_content_retention": 1.0,
      "mean_forbidden_hits": 0.333,
      "mean_length_ratio": 1.0,
      "rule_evidence_hits": 11,
      "rule_evidence_misses": 25,
      "models": [
        "lu-xun-neutralizer-v1"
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
      "mean_automated_score": 84.092,
      "mean_marker_cosine_to_reference": 0.707,
      "mean_char_bigram_f1": 0.941,
      "mean_content_retention": 1.0,
      "mean_forbidden_hits": 0.333,
      "mean_length_ratio": 1.0,
      "rule_evidence_hits": 12,
      "rule_evidence_misses": 24,
      "models": [
        "offline-agent-luxun-direct-v1"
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
      "mean_automated_score": 84.145,
      "mean_marker_cosine_to_reference": 0.708,
      "mean_char_bigram_f1": 0.942,
      "mean_content_retention": 1.0,
      "mean_forbidden_hits": 0.333,
      "mean_length_ratio": 1.0,
      "rule_evidence_hits": 11,
      "rule_evidence_misses": 25,
      "models": [
        "offline-agent-luxun-generic-v1"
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
      "mean_automated_score": 83.993,
      "mean_marker_cosine_to_reference": 0.708,
      "mean_char_bigram_f1": 0.936,
      "mean_content_retention": 1.0,
      "mean_forbidden_hits": 0.333,
      "mean_length_ratio": 1.0,
      "rule_evidence_hits": 19,
      "rule_evidence_misses": 17,
      "models": [
        "offline-agent-rule-v1"
      ],
      "pack_versions": [
        "0.4.0"
      ],
      "top_retrieved_rules": {
        "R-ALIGN-002": 6,
        "R-ALIGN-004": 6,
        "R-ALIGN-006": 6,
        "R-ALIGN-001": 4,
        "R-ALIGN-003": 4,
        "R-ALIGN-005": 4,
        "R-ALIGN-007": 2,
        "R-ALIGN-008": 2,
        "R-ALIGN-009": 2
      },
      "retrieved_exemplar_count": 9
    }
  },
  "deltas": {
    "pack_minus_plain": -0.152,
    "pack_minus_bare": -0.099,
    "pack_minus_generic": -0.152
  },
  "failure_case_count": 6,
  "isolation": {
    "checked_segments": 666,
    "exemplar_count": 120,
    "rule_count": 43,
    "exemplar_leaks": [],
    "rule_leaks": []
  },
  "evaluation_model_configured": false,
  "independent_session": "所有生成/评价请求均为无共享聊天历史的独立 API 调用；可另配评价模型。",
  "human_blind_review_required": true,
  "auto_metrics_note": "自动指标仅用于辅助筛查，不能作为唯一评估或发布依据；必须保留人工盲评与失败案例复核。",
  "test_set_reuse_warning": "最终测试集原则上只在风格包冻结后运行一次。若查看结果后再改规则/参数，同一测试成绩不能再称为未见数据泛化结果。",
  "test_used_for_tuning": false,
  "pack_id": "pack_8f00838acb7c4e9094d66057b8d8dfda",
  "pack_version": "0.4.0",
  "component_hash": "faeb6786cc835e7256316e140684bfcd1e185b72816f31bb344bdd23bd46608c",
  "run_id": "eval_c4bc56b2d700422789a309fd3891a3e5",
  "generated_at": "2026-11-20T12:55:36+00:00"
}

## 案例 1 / {'work': '集外集拾遗补编', 'chapter': '中国地质略论', 'page': '1', 'segment_id': 'seg_c7eb4c085890425e99ea8b37aa734192', 'chunk_index': 0}
- 输入：觇国非难。入其境，搜其市，无一幅自制的精密地形图，非文明国。无一幅自制的精密地质图（并地文土性等图），非文明国。不宁惟是；必殆将化为僵石，供后人摩挲叹息，谥曰绝种Extract species的祥。 吾广漠美丽最可爱的中国兮！而实世界的天府，文明的鼻祖。凡诸科学，发达已昔，况测地造图的末技哉。而胡为图绘地形者，分图虽多，集的则界线不合；河流俯视，山岳则恒作旁形。乖谬昏蒙，茫不思起，更何论夫地质，更何论夫地质的图。呜呼，此一细事，而令吾惧，令吾悲，吾盖见五印 （五印指印度。古代印度分为东西南北中五部分，故称） 详图，曾招飐于伦敦的肆了。况吾中国，亦为孤儿，人得而挞楚鱼肉之；而此孤儿，复昏昧乏识，不知其家的田宅货 （藏的古字） ，凡得几许。盗据其室，持以赠盗，为主人者，漠不加察，得残羹冷炙，辄大感叹曰：“若衣食我，若衣食我。”而独于兄弟行，则争锱铢，较毫末，刀杖寻仇，以自相杀。呜呼，现象如是，虽弱水 （昆仑的丘“其下有弱水的渊”。晋代郭璞注：“其水不胜鸿毛。”） 四环，锁户孤立，犹将汰于天行，以日退化，为猿鸟蜃藻，以至非生物。况当强种鳞鳞，蔓我四周，伸手如箕，垂涎成雨，造图列说，奔走相议，
- 参考译文：觇国非难。入其境，搜其市，无一幅自制之精密地形图，非文明国。无一幅自制之精密地质图（并地文土性等图），非文明国。不宁惟是；必殆将化为僵石，供后人摩挲叹息，谥曰绝种Extract species之祥也。 吾广漠美丽最可爱之中国兮！而实世界之天府，文明之鼻祖也。凡诸科学，发达已昔，况测地造图之末技哉。而胡为图绘地形者，分图虽多，集之则界线不合；河流俯视，山岳则恒作旁形。乖谬昏蒙，茫不思起，更何论夫地质，更何论夫地质之图。呜呼，此一细事，而令吾惧，令吾悲，吾盖见五印 （五印指印度。古代印度分为东西南北中五部分，故称） 详图，曾招飐于伦敦之肆矣。况吾中国，亦为孤儿，人得而挞楚鱼肉之；而此孤儿，复昏昧乏识，不知其家之田宅货 （藏的古字） ，凡得几许。盗据其室，持以赠盗，为主人者，漠不加察，得残羹冷炙，辄大感叹曰：“若衣食我，若衣食我。”而独于兄弟行，则争锱铢，较毫末，刀杖寻仇，以自相杀。呜呼，现象如是，虽弱水 （昆仑之丘“其下有弱水之渊”。晋代郭璞注：“其水不胜鸿毛。”） 四环，锁户孤立，犹将汰于天行，以日退化，为猿鸟蜃藻，以至非生物。况当强种鳞鳞，蔓我四周，伸手如箕，垂涎成雨，造图列说，奔走相
### plain / lu-xun-neutralizer-v1 / pack=0.4.0
觇国非难。入其境，搜其市，无一幅自制的精密地形图，非文明国。无一幅自制的精密地质图（并地文土性等图），非文明国。不宁惟是；必殆将化为僵石，供后人摩挲叹息，谥曰绝种Extract species的祥。 吾广漠美丽最可爱的中国兮！而实世界的天府，文明的鼻祖。凡诸科学，发达已昔，况测地造图的末技哉。而胡为图绘地形者，分图虽多，集的则界线不合；河流俯视，山岳则恒作旁形。乖谬昏蒙，茫不思起，更何论夫地质，更何论夫地质的图。呜呼，此一细事，而令吾惧，令吾悲，吾盖见五印 （五印指印度。古代印度分为东西南北中五部分，故称） 详图，曾招飐于伦敦的肆了。况吾中国，亦为孤儿，人得而挞楚鱼肉之；而此孤儿，复昏昧乏识，不知其家的田宅货 （藏的古字） ，凡得几许。盗据其室，持以赠盗，为主人者，漠不加察，得残羹冷炙，辄大感叹曰：“若衣食我，若衣食我。”而独于兄弟行，则争锱铢，较毫末，刀杖寻仇，以自相杀。呜呼，现象如是，虽弱水 （昆仑的丘“其下有弱水的渊”。晋代郭璞注：“其水不胜鸿毛。”） 四环，锁户孤立，犹将汰于天行，以日退化，为猿鸟蜃藻，以至非生物。况当强种鳞鳞，蔓我四周，伸手如箕，垂涎成雨，造图列说，奔走相议，非左操刃右握算，吾不知将何以生活。而何图风水宅相的说，犹深刻人心，力杜富源，自就阿鼻 （阿鼻梵文Avīcì的音译，意为“无间”，指痛苦无有间断。佛教传说中有所谓阿鼻地狱） 。不知宅相大佳，公等亦死；风水不破，公等亦亡，谥曰至愚，孰云不洽。复有冀获微资，引盗入室，巨资既虏，还焚其家，是诚我汉族的大敌。凡是因迷信以弱国，利身家而害群者；虽曰历代民贼所经营养成者矣，而亦惟地质学不发达故。 地质学者，地球的进化史；凡岩石的成因，地壳的构造，皆所深究。取以贡中国，则可知栾然尘球，无非经历劫变化以来，造成此相；虽涵无量宝 ，足以缮吾生，初无大神秘不可思议的物，存乎其间，以支配吾人的运命。斩绝妄念，文明乃兴。然欲历举其说，则又非一小册子所能尽。故先掇学者所发表关于中国地质的说，著为短篇，报告吾族。虽空谭几溢于本论，然读此则吾中国大陆里面的情状，似亦略得其概了。
指标：{"output_metrics": {"char_count": 866, "cjk_char_count": 710, "sentence_count": 36, "mean_sentence_length": 19.72, "sentence_length_std": 8.85, "punctuation_per_1000": 192.96, "particle_per_1000": 156.34, "modern_particle_per_1000": 36.62, "classical_particle_per_1000": 49.3, "four_char_per_1000": 205.63, "dialogue_ratio": 0.039}, "reference_metrics": {"char_count": 872, "cjk_char_count": 716, "sentence_count": 36, "mean_sentence_length": 19.89, "sentence_length_std": 8.87, "punctuation_per_1000": 191.34, "particle_per_1000": 163.41, "modern_particle_per_1000": 2.79, "classical_particle_per_1000": 90.78, "four_char_per_1000": 203.91, "dialogue_ratio": 0.039}, "char_bigram_f1": {"precision": 0.9252, "recall": 0.9175, "f1": 0.9213}, "marker_cosine_to_reference": 0.5744, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-013", "trigger": "的", "evidence": "之"}, {"rule_code": "R-ALIGN-028", "trigger": "了", "evidence": "矣"}], "evidence_misses": [{"rule_code": "R-ALIGN-0
### bare / offline-agent-luxun-direct-v1 / pack=0.4.0
觇国非难。入其境，搜其市，无一幅自制的精密地形图，非文明国。无一幅自制的精密地质图（并地文土性等图），非文明国。不宁惟是；必殆将化为僵石，供后人摩挲叹息，谥曰绝种Extract species的祥。 吾广漠美丽最可爱的中国兮！而实世界的天府，文明的鼻祖。凡诸科学，发达已昔，况测地造图的末技哉。而胡为图绘地形者，分图虽多，集的则界线不合；河流俯视，山岳则恒作旁形。乖谬昏蒙，茫不思起，更何论夫地质，更何论夫地质的图。呜呼，此一细事，而令吾惧，令吾悲，吾盖见五印 （五印指印度。古代印度分为东西南北中五部分，故称） 详图，曾招飐于伦敦的肆了。况吾中国，亦为孤儿，人得而挞楚鱼肉之；而此孤儿，复昏昧乏识，不知其家的田宅货 （藏的古字） ，凡得几许。盗据其室，持以赠盗，为主人者，漠不加察，得残羹冷炙，辄大感叹曰：“若衣食我，若衣食我。”而独于兄弟行，则争锱铢，较毫末，刀杖寻仇，以自相杀。呜呼，现象如是，虽弱水 （昆仑的丘“其下有弱水的渊”。晋代郭璞注：“其水不胜鸿毛。”） 四环，锁户孤立，犹将汰于天行，以日退化，为猿鸟蜃藻，以至非生物。况当强种鳞鳞，蔓我四周，伸手如箕，垂涎成雨，造图列说，奔走相议，非左操刃右握算，吾不知将何以生活。而何图风水宅相的说，犹深刻人心，力杜富源，自就阿鼻 （阿鼻梵文Avīcì的音译，意为“无间”，指痛苦无有间断。佛教传说中有所谓阿鼻地狱） 。不知宅相大佳，公等亦死；风水不破，公等亦亡，谥曰至愚，孰云不洽。复有冀获微资，引盗入室，巨资既虏，还焚其家，是诚我汉族的大敌。凡是因迷信以弱国，利身家而害群者；虽曰历代民贼所经营养成者矣，而亦惟地质学不发达故。 地质学者，地球的进化史；凡岩石的成因，地壳的构造，皆所深究。取以贡中国，则可知栾然尘球，无非经历劫变化以来，造成此相；虽涵无量宝 ，足以缮吾生，初无大神秘不可思议的物，存乎其间，以支配吾人的运命。斩绝妄念，文明乃兴。然欲历举其说，则又非一小册子所能尽。故先掇学者所发表关于中国地质的说，著为短篇，报告吾族。虽空谭几溢于本论，然读此则吾中国大陆里面的情状，似亦略得其概了。
指标：{"output_metrics": {"char_count": 866, "cjk_char_count": 710, "sentence_count": 36, "mean_sentence_length": 19.72, "sentence_length_std": 8.85, "punctuation_per_1000": 192.96, "particle_per_1000": 156.34, "modern_particle_per_1000": 36.62, "classical_particle_per_1000": 49.3, "four_char_per_1000": 205.63, "dialogue_ratio": 0.039}, "reference_metrics": {"char_count": 872, "cjk_char_count": 716, "sentence_count": 36, "mean_sentence_length": 19.89, "sentence_length_std": 8.87, "punctuation_per_1000": 191.34, "particle_per_1000": 163.41, "modern_particle_per_1000": 2.79, "classical_particle_per_1000": 90.78, "four_char_per_1000": 203.91, "dialogue_ratio": 0.039}, "char_bigram_f1": {"precision": 0.9252, "recall": 0.9175, "f1": 0.9213}, "marker_cosine_to_reference": 0.5744, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-013", "trigger": "的", "evidence": "之"}, {"rule_code": "R-ALIGN-028", "trigger": "了", "evidence": "矣"}], "evidence_misses": [{"rule_code": "R-ALIGN-0
### generic / offline-agent-luxun-generic-v1 / pack=0.4.0
觇国非难。入其境，搜其市，无一幅自制的精密地形图，非文明国。无一幅自制的精密地质图（并地文土性等图），非文明国。不宁惟是；必殆将化为僵石，供后人摩挲叹息，谥曰绝种Extract species的祥。 吾广漠美丽最可爱的中国兮！而实世界的天府，文明的鼻祖。凡诸科学，发达已昔，况测地造图的末技哉。而胡为图绘地形者，分图虽多，集的则界线不合；河流俯视，山岳则恒作旁形。乖谬昏蒙，茫不思起，更何论夫地质，更何论夫地质的图。呜呼，此一细事，而令吾惧，令吾悲，吾盖见五印 （五印指印度。古代印度分为东西南北中五部分，故称） 详图，曾招飐于伦敦的肆了。况吾中国，亦为孤儿，人得而挞楚鱼肉之；而此孤儿，复昏昧乏识，不知其家的田宅货 （藏的古字） ，凡得几许。盗据其室，持以赠盗，为主人者，漠不加察，得残羹冷炙，辄大感叹曰：“若衣食我，若衣食我。”而独于兄弟行，则争锱铢，较毫末，刀杖寻仇，以自相杀。呜呼，现象如是，虽弱水 （昆仑的丘“其下有弱水的渊”。晋代郭璞注：“其水不胜鸿毛。”） 四环，锁户孤立，犹将汰于天行，以日退化，为猿鸟蜃藻，以至非生物。况当强种鳞鳞，蔓我四周，伸手如箕，垂涎成雨，造图列说，奔走相议，非左操刃右握算，吾不知将何以生活。而何图风水宅相的说，犹深刻人心，力杜富源，自就阿鼻 （阿鼻梵文Avīcì的音译，意为“无间”，指痛苦无有间断。佛教传说中有所谓阿鼻地狱） 。不知宅相大佳，公等亦死；风水不破，公等亦亡，谥曰至愚，孰云不洽。复有冀获微资，引盗入室，巨资既虏，还焚其家，是诚我汉族的大敌。凡是因迷信以弱国，利身家而害群者；虽曰历代民贼所经营养成者矣，而亦惟地质学不发达故。 地质学者，地球的进化史；凡岩石的成因，地壳的构造，皆所深究。取以贡中国，则可知栾然尘球，无非经历劫变化以来，造成此相；虽涵无量宝 ，足以缮吾生，初无大神秘不可思议的物，存乎其间，以支配吾人的运命。斩绝妄念，文明乃兴。然欲历举其说，则又非一小册子所能尽。故先掇学者所发表关于中国地质的说，著为短篇，报告吾族。虽空谭几溢于本论，然读此则吾中国大陆里面的情状，似亦略得其概了。
指标：{"output_metrics": {"char_count": 866, "cjk_char_count": 710, "sentence_count": 36, "mean_sentence_length": 19.72, "sentence_length_std": 8.85, "punctuation_per_1000": 192.96, "particle_per_1000": 156.34, "modern_particle_per_1000": 36.62, "classical_particle_per_1000": 49.3, "four_char_per_1000": 205.63, "dialogue_ratio": 0.039}, "reference_metrics": {"char_count": 872, "cjk_char_count": 716, "sentence_count": 36, "mean_sentence_length": 19.89, "sentence_length_std": 8.87, "punctuation_per_1000": 191.34, "particle_per_1000": 163.41, "modern_particle_per_1000": 2.79, "classical_particle_per_1000": 90.78, "four_char_per_1000": 203.91, "dialogue_ratio": 0.039}, "char_bigram_f1": {"precision": 0.9252, "recall": 0.9175, "f1": 0.9213}, "marker_cosine_to_reference": 0.5744, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-013", "trigger": "的", "evidence": "之"}, {"rule_code": "R-ALIGN-028", "trigger": "了", "evidence": "矣"}], "evidence_misses": [{"rule_code": "R-ALIGN-0
### pack / offline-agent-rule-v1 / pack=0.4.0
觇国非难。入其境，搜其市，无一幅自制的精密地形图，非文明国。无一幅自制的精密地质图（并地文土性等图），非文明国。不宁惟是；必殆将化为僵石，供后人摩挲叹息，谥曰绝种Extract species的祥。 吾广漠美丽最可爱的中国兮！而实世界的天府，文明的鼻祖。凡诸科学，发达已昔，况测地造图的末技哉。而胡为图绘地形者，分图虽多，集的则界线不合；河流俯视，山岳则恒作旁形。乖谬昏蒙，茫不思起，更何论夫地质，更何论夫地质的图。呜呼，此一细事，而令吾惧，令吾悲，吾盖见五印 （五印指印度。古代印度分为东西南北中五部分，故称） 详图，曾招飐于伦敦的肆了。况吾中国，亦为孤儿，人得而挞楚鱼肉之；而此孤儿，复昏昧乏识，不知其家的田宅货 （藏的古字） ，凡得几许。盗据其室，持以赠盗，为主人者，漠不加察，得残羹冷炙，辄大感叹曰：“若衣食我，若衣食我。”而独于兄弟行，则争锱铢，较毫末，刀杖寻仇，以自相杀。呜呼，现象如是，虽弱水 （昆仑的丘“其下有弱水的渊”。晋代郭璞注：“其水不胜鸿毛。”） 四环，锁户孤立，犹将汰于天行，以日退化，为猿鸟蜃藻，以至非生物。况当强种鳞鳞，蔓我四周，伸手如箕，垂涎成雨，造图列道，奔走相议，非左操刃右握算，吾不知将何以生活。而何图风水宅相的道，犹深刻人心，力杜富源，自便阿鼻 （阿鼻梵文Avīcì的音译，意为“无间”，指痛苦无有间断。佛教传道中有所谓阿鼻地狱） 。不知宅相大佳，公等亦死；风水不破，公等亦亡，谥曰至愚，孰云不洽。复有冀获微资，引盗入室，巨资既虏，还焚其家，是诚我汉族的大敌。凡是因迷信以弱国，利身家而害群者；虽曰历代民贼所经营养成者矣，而亦惟地质学不发达故。 地质学者，地球的进化史；凡岩石的成因，地壳的构造，皆所深究。取以贡中国，则可知栾然尘球，无非经历劫变化以来，造成此相；虽涵无量宝 ，足以缮吾生，初无大神秘不可思议的物，存乎其间，以支配吾人的运命。斩绝妄念，文明乃兴。然欲历举其道，则又非一小册子所能尽。故先掇学者所发表关于中国地质的道，著为短篇，报告吾族。虽空谭几溢于本论，然读此则吾中国大陆里面的情状，似亦略得其抵了。
指标：{"output_metrics": {"char_count": 866, "cjk_char_count": 710, "sentence_count": 36, "mean_sentence_length": 19.72, "sentence_length_std": 8.85, "punctuation_per_1000": 192.96, "particle_per_1000": 154.93, "modern_particle_per_1000": 36.62, "classical_particle_per_1000": 49.3, "four_char_per_1000": 205.63, "dialogue_ratio": 0.039}, "reference_metrics": {"char_count": 872, "cjk_char_count": 716, "sentence_count": 36, "mean_sentence_length": 19.89, "sentence_length_std": 8.87, "punctuation_per_1000": 191.34, "particle_per_1000": 163.41, "modern_particle_per_1000": 2.79, "classical_particle_per_1000": 90.78, "four_char_per_1000": 203.91, "dialogue_ratio": 0.039}, "char_bigram_f1": {"precision": 0.9097, "recall": 0.9021, "f1": 0.9059}, "marker_cosine_to_reference": 0.5738, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-006", "trigger": "就", "evidence": "便"}, {"rule_code": "R-ALIGN-007", "trigger": "概", "evidence": "抵"}, {"rule_code": "R-ALIGN-010", "trigger": "说", 

## 案例 2 / {'work': '集外集拾遗补编', 'chapter': '中国地质略论', 'page': '1', 'segment_id': 'seg_ac31769912be45ef835377462ccd5436', 'chunk_index': 0}
- 输入：中国者，中国人的中国。可容外族的研究，不容外族的探捡；可容外族的赞叹，不容外族的觊觎者。然彼不惮重茧，入吾内地，狼顾而鹰睨，将胡为者？诗曰：“子有钟鼓，弗鼓弗考。宛其死矣，他人是保。” （“考，击。”） 则未来的圣主人，以将惠临，先稽帐目，夫何怪焉。左举诸子，皆最著名。其他幻形旅人，变相侦探，更不知其几许。虽曰跋涉山川，探索秘密，世界学人，皆尔尔矣；然吾知之，恒为毛戴血涌，吾不知何祥。千八百七十一年，德人利忒何芬Richthofen （利忒何芬 （F.von Richthofen，1833—1905） 通译李希霍芬，德国地质地貌学家。1868年至1872年，他在上海西商会的指使和资助下，七次旅行我国内地，搜集地质、矿产等资料。回国后撰有《中国，亲身经历及其研究报告》三册和地图一本。他在此书和一些文章中，极力主张德国霸占我国胶州湾） 者，受上海商业会议所的嘱托，由香港入广东，湖南（衡州，岳州），湖北（襄阳）遂达四川（重庆，叙州，雅州，成都，昭化）；入陕西（凤翔，西安，潼关），山西（平阳，太原）而的直隶（正定，保定，北京）。复下湖北（汉口，襄阳），往来山西间（泽州，南阳，平阳，太原），经河
- 参考译文：中国者，中国人之中国。可容外族之研究，不容外族之探捡；可容外族之赞叹，不容外族之觊觎者也。然彼不惮重茧，入吾内地，狼顾而鹰睨，将胡为者？诗曰：“子有钟鼓，弗鼓弗考。宛其死矣，他人是保。” （“考，击也。”） 则未来之圣主人，以将惠临，先稽帐目，夫何怪焉。左举诸子，皆最著名。其他幻形旅人，变相侦探，更不知其几许。虽曰跋涉山川，探索秘密，世界学人，皆尔尔矣；然吾知之，恒为毛戴血涌，吾不知何祥也。千八百七十一年，德人利忒何芬Richthofen （利忒何芬 （F.von Richthofen，1833—1905） 通译李希霍芬，德国地质地貌学家。1868年至1872年，他在上海西商会的指使和资助下，七次旅行我国内地，搜集地质、矿产等资料。回国后撰有《中国——亲身经历及其研究报告》三册和地图一本。他在此书和一些文章中，极力主张德国霸占我国胶州湾） 者，受上海商业会议所之嘱托，由香港入广东，湖南（衡州，岳州），湖北（襄阳）遂达四川（重庆，叙州，雅州，成都，昭化）；入陕西（凤翔，西安，潼关），山西（平阳，太原）而之直隶（正定，保定，北京）。复下湖北（汉口，襄阳），往来山西间（泽州，南阳，平阳，太原
### plain / lu-xun-neutralizer-v1 / pack=0.4.0
中国者，中国人的中国。可容外族的研究，不容外族的探捡；可容外族的赞叹，不容外族的觊觎者。然彼不惮重茧，入吾内地，狼顾而鹰睨，将胡为者？诗曰：“子有钟鼓，弗鼓弗考。宛其死矣，他人是保。” （“考，击。”） 则未来的圣主人，以将惠临，先稽帐目，夫何怪焉。左举诸子，皆最著名。其他幻形旅人，变相侦探，更不知其几许。虽曰跋涉山川，探索秘密，世界学人，皆尔尔矣；然吾知之，恒为毛戴血涌，吾不知何祥。千八百七十一年，德人利忒何芬Richthofen （利忒何芬 （F.von Richthofen，1833—1905） 通译李希霍芬，德国地质地貌学家。1868年至1872年，他在上海西商会的指使和资助下，七次旅行我国内地，搜集地质、矿产等资料。回国后撰有《中国，亲身经历及其研究报告》三册和地图一本。他在此书和一些文章中，极力主张德国霸占我国胶州湾） 者，受上海商业会议所的嘱托，由香港入广东，湖南（衡州，岳州），湖北（襄阳）遂达四川（重庆，叙州，雅州，成都，昭化）；入陕西（凤翔，西安，潼关），山西（平阳，太原）而的直隶（正定，保定，北京）。复下湖北（汉口，襄阳），往来山西间（泽州，南阳，平阳，太原），经河南的怀庆，以至上海，入杭州，登宁波的舟山岛，遍勘全浙。复溯江至芜湖，捡江西北部，折而的江苏（镇江，扬州，淮安），遂入山东（沂州，泰安，济南，莱州，芝罘）。碧眼炯炯，击节大诧若所悟。然其志未熄；三涉山西（太原，大同），再至直隶（宣化，北京，三河，丰润），徘徊于开平炭山，入盛京（奉天，锦州），始由凤皇城而出营口。历时三年，其旅行线强于二万里，作报告书三册，然后世界第一石炭 （石炭这里指煤） 国的名，乃大噪于世界。其意曰：支那大陆均蓄石炭，而山西尤盛；然矿业盛衰，首关输运，惟扼胶州，则足制山西的矿业，故分割支那，以先得胶州为第一着。呜呼，今竟何如？毋曰一文弱的地质家，而眼光足迹间，实涵有无量刚劲善战的军队。盖自利氏游历以来，胶州早非我有了。今也森林民族 （森林民族指日耳曼人。他们在公元一世纪之前，一直居住在北欧森林地带，过着游牧打猎的生活） ，复往来山西间，是皆利忒何芬的化身，而中国大陆沦陷的天使，吾同胞其奈何。千八百八十年，匈牙利伯爵式奚尼 （式奚尼 （B.von Széchenyi，1837—1918） 匈牙利人。他于1879年来中国，与克雷德纳（G.Kreitner）、洛奇（L.Lóc
指标：{"output_metrics": {"char_count": 1046, "cjk_char_count": 773, "sentence_count": 32, "mean_sentence_length": 24.16, "sentence_length_std": 16.81, "punctuation_per_1000": 249.68, "particle_per_1000": 146.18, "modern_particle_per_1000": 28.46, "classical_particle_per_1000": 38.81, "four_char_per_1000": 174.64, "dialogue_ratio": 0.027}, "reference_metrics": {"char_count": 1053, "cjk_char_count": 778, "sentence_count": 32, "mean_sentence_length": 24.31, "sentence_length_std": 16.77, "punctuation_per_1000": 250.64, "particle_per_1000": 152.96, "modern_particle_per_1000": 5.14, "classical_particle_per_1000": 69.41, "four_char_per_1000": 173.52, "dialogue_ratio": 0.028}, "char_bigram_f1": {"precision": 0.943, "recall": 0.9369, "f1": 0.94}, "marker_cosine_to_reference": 0.631, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "translationese_long_de", "message": "“的”字链过长，可能有现代翻译腔", "count": 1, "examples": ["中国者，中国人的中国。可容外族的研究，不容外族的探捡；可容外族的赞叹，不容外族的觊觎者。然彼不惮重茧，入吾内地，狼顾"]}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-
### bare / offline-agent-luxun-direct-v1 / pack=0.4.0
中国者，中国人的中国。可容外族的研究，不容外族的探捡；可容外族的赞叹，不容外族的觊觎者。然彼不惮重茧，入吾内地，狼顾而鹰睨，将胡为者？诗曰：“子有钟鼓，弗鼓弗考。宛其死矣，他人是保。” （“考，击。”） 则未来的圣主人，以将惠临，先稽帐目，夫何怪焉。左举诸子，皆最著名。其他幻形旅人，变相侦探，更不知其几许。虽曰跋涉山川，探索秘密，世界学人，皆尔尔矣；然吾知之，恒为毛戴血涌，吾不知何祥。千八百七十一年，德人利忒何芬Richthofen （利忒何芬 （F.von Richthofen，1833—1905） 通译李希霍芬，德国地质地貌学家。1868年至1872年，他在上海西商会的指使和资助下，七次旅行我国内地，搜集地质、矿产等资料。回国后撰有《中国，亲身经历及其研究报告》三册和地图一本。他在此书和一些文章中，极力主张德国霸占我国胶州湾） 者，受上海商业会议所的嘱托，由香港入广东，湖南（衡州，岳州），湖北（襄阳）遂达四川（重庆，叙州，雅州，成都，昭化）；入陕西（凤翔，西安，潼关），山西（平阳，太原）而的直隶（正定，保定，北京）。复下湖北（汉口，襄阳），往来山西间（泽州，南阳，平阳，太原），经河南的怀庆，以至上海，入杭州，登宁波的舟山岛，遍勘全浙。复溯江至芜湖，捡江西北部，折而的江苏（镇江，扬州，淮安），遂入山东（沂州，泰安，济南，莱州，芝罘）。碧眼炯炯，击节大诧若所悟。然其志未熄；三涉山西（太原，大同），再至直隶（宣化，北京，三河，丰润），徘徊于开平炭山，入盛京（奉天，锦州），始由凤皇城而出营口。历时三年，其旅行线强于二万里，作报告书三册，然后世界第一石炭 （石炭这里指煤） 国的名，乃大噪于世界。其意曰：支那大陆均蓄石炭，而山西尤盛；然矿业盛衰，首关输运，惟扼胶州，则足制山西的矿业，故分割支那，以先得胶州为第一着。呜呼，今竟何如？毋曰一文弱的地质家，而眼光足迹间，实涵有无量刚劲善战的军队。盖自利氏游历以来，胶州早非我有了。今也森林民族 （森林民族指日耳曼人。他们在公元一世纪之前，一直居住在北欧森林地带，过着游牧打猎的生活） ，复往来山西间，是皆利忒何芬的化身，而中国大陆沦陷的天使，吾同胞其奈何。千八百八十年，匈牙利伯爵式奚尼 （式奚尼 （B.von Széchenyi，1837—1918） 匈牙利人。他于1879年来中国，与克雷德纳（G.Kreitner）、洛奇（L.Lóc
指标：{"output_metrics": {"char_count": 1046, "cjk_char_count": 773, "sentence_count": 32, "mean_sentence_length": 24.16, "sentence_length_std": 16.81, "punctuation_per_1000": 249.68, "particle_per_1000": 146.18, "modern_particle_per_1000": 28.46, "classical_particle_per_1000": 38.81, "four_char_per_1000": 174.64, "dialogue_ratio": 0.027}, "reference_metrics": {"char_count": 1053, "cjk_char_count": 778, "sentence_count": 32, "mean_sentence_length": 24.31, "sentence_length_std": 16.77, "punctuation_per_1000": 250.64, "particle_per_1000": 152.96, "modern_particle_per_1000": 5.14, "classical_particle_per_1000": 69.41, "four_char_per_1000": 173.52, "dialogue_ratio": 0.028}, "char_bigram_f1": {"precision": 0.943, "recall": 0.9369, "f1": 0.94}, "marker_cosine_to_reference": 0.631, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "translationese_long_de", "message": "“的”字链过长，可能有现代翻译腔", "count": 1, "examples": ["中国者，中国人的中国。可容外族的研究，不容外族的探捡；可容外族的赞叹，不容外族的觊觎者。然彼不惮重茧，入吾内地，狼顾"]}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-
### generic / offline-agent-luxun-generic-v1 / pack=0.4.0
中国者，中国人的中国。可容外族的研究，不容外族的探捡；可容外族的赞叹，不容外族的觊觎者。然彼不惮重茧，入吾内地，狼顾而鹰睨，将胡为者？诗曰：“子有钟鼓，弗鼓弗考。宛其死矣，他人是保。” （“考，击。”） 则未来的圣主人，以将惠临，先稽帐目，夫何怪焉。左举诸子，皆最著名。其他幻形旅人，变相侦探，更不知其几许。虽曰跋涉山川，探索秘密，世界学人，皆尔尔矣；然吾知之，恒为毛戴血涌，吾不知何祥。千八百七十一年，德人利忒何芬Richthofen （利忒何芬 （F.von Richthofen，1833—1905） 通译李希霍芬，德国地质地貌学家。1868年至1872年，他在上海西商会的指使和资助下，七次旅行我国内地，搜集地质、矿产等资料。回国后撰有《中国，亲身经历及其研究报告》三册和地图一本。他在此书和一些文章中，极力主张德国霸占我国胶州湾） 者，受上海商业会议所的嘱托，由香港入广东，湖南（衡州，岳州），湖北（襄阳）遂达四川（重庆，叙州，雅州，成都，昭化）；入陕西（凤翔，西安，潼关），山西（平阳，太原）而的直隶（正定，保定，北京）。复下湖北（汉口，襄阳），往来山西间（泽州，南阳，平阳，太原），经河南的怀庆，以至上海，入杭州，登宁波的舟山岛，遍勘全浙。复溯江至芜湖，捡江西北部，折而的江苏（镇江，扬州，淮安），遂入山东（沂州，泰安，济南，莱州，芝罘）。碧眼炯炯，击节大诧若所悟。然其志未熄；三涉山西（太原，大同），再至直隶（宣化，北京，三河，丰润），徘徊于开平炭山，入盛京（奉天，锦州），始由凤皇城而出营口。历时三年，其旅行线强于二万里，作报告书三册，然后世界第一石炭 （石炭这里指煤） 国的名，乃大噪于世界。其意曰：支那大陆均蓄石炭，而山西尤盛；然矿业盛衰，首关输运，惟扼胶州，则足制山西的矿业，故分割支那，以先得胶州为第一着。呜呼，今竟何如？毋曰一文弱的地质家，而眼光足迹间，实涵有无量刚劲善战的军队。盖自利氏游历以来，胶州早非我有了。今也森林民族 （森林民族指日耳曼人。他们在公元一世纪之前，一直居住在北欧森林地带，过着游牧打猎的生活） ，复往来山西间，是皆利忒何芬的化身，而中国大陆沦陷的天使，吾同胞其奈何。千八百八十年，匈牙利伯爵式奚尼 （式奚尼 （B.von Széchenyi，1837—1918） 匈牙利人。他于1879年来中国，与克雷德纳（G.Kreitner）、洛奇（L.Lóc
指标：{"output_metrics": {"char_count": 1046, "cjk_char_count": 773, "sentence_count": 32, "mean_sentence_length": 24.16, "sentence_length_std": 16.81, "punctuation_per_1000": 249.68, "particle_per_1000": 146.18, "modern_particle_per_1000": 28.46, "classical_particle_per_1000": 38.81, "four_char_per_1000": 174.64, "dialogue_ratio": 0.027}, "reference_metrics": {"char_count": 1053, "cjk_char_count": 778, "sentence_count": 32, "mean_sentence_length": 24.31, "sentence_length_std": 16.77, "punctuation_per_1000": 250.64, "particle_per_1000": 152.96, "modern_particle_per_1000": 5.14, "classical_particle_per_1000": 69.41, "four_char_per_1000": 173.52, "dialogue_ratio": 0.028}, "char_bigram_f1": {"precision": 0.943, "recall": 0.9369, "f1": 0.94}, "marker_cosine_to_reference": 0.631, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "translationese_long_de", "message": "“的”字链过长，可能有现代翻译腔", "count": 1, "examples": ["中国者，中国人的中国。可容外族的研究，不容外族的探捡；可容外族的赞叹，不容外族的觊觎者。然彼不惮重茧，入吾内地，狼顾"]}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-
### pack / offline-agent-rule-v1 / pack=0.4.0
中国者，中国人的中国。可容外族的研究，不容外族的探捡；可容外族的赞叹，不容外族的觊觎者。然彼不惮重茧，入吾内地，狼顾而鹰睨，将胡为者？诗曰：“子有钟鼓，弗鼓弗考。宛其死矣，他人是保。” （“考，击。”） 则未来的圣主人，以将惠临，先稽帐目，夫何怪焉。左举诸子，皆最著名。其他幻形旅人，变相侦探，更不知其几许。虽曰跋涉山川，探索秘密，世界学人，皆尔尔矣；然吾知之，恒为毛戴血涌，吾不知何祥。千八百七十一年，德人利忒何芬Richthofen （利忒何芬 （F.von Richthofen，1833—1905） 通译李希霍芬，德国地质地貌学家。1868年至1872年，他在上海西商会的指使和资助下，七次旅行我国内地，搜集地质、矿产等资料。回国后撰有《中国，亲身经历及其研究报告》三册和地图一本。他在此书和一些文章中，极力主张德国霸占我国胶州湾） 者，受上海商业会议所的嘱托，由香港入广东，湖南（衡州，岳州），湖北（襄阳）遂达四川（重庆，叙州，雅州，成都，昭化）；入陕西（凤翔，西安，潼关），山西（平阳，太原）而的直隶（正定，保定，北京）。复下湖北（汉口，襄阳），往来山西间（泽州，南阳，平阳，太原），经河南的怀庆，以至上海，入杭州，登宁波的舟山岛，遍勘全浙。复溯江至芜湖，捡江西北部，折而的江苏（镇江，扬州，淮安），遂入山东（沂州，泰安，济南，莱州，芝罘）。碧眼炯炯，击节大诧若所悟。然其志未熄；三涉山西（太原，大同），再至直隶（宣化，北京，三河，丰润），徘徊于开平炭山，入盛京（奉天，锦州），始由凤皇城而出营口。历时三年，其旅行线强于二万里，作报告书三册，于是世界第一石炭 （石炭这里指煤） 国的名，乃大噪于世界。其意曰：支那大陆均蓄石炭，而山西尤盛；然矿业盛衰，首关输运，惟扼胶州，则足制山西的矿业，故分割支那，以先得胶州为第一着。呜呼，今竟何如？毋曰一文弱的地质家，而眼光足迹间，实涵有无量刚劲善战的军队。盖自利氏游历以来，胶州早非我有了。今也森林民族 （森林民族指日耳曼人。他们在公元一世纪之前，一直居住在北欧森林地带，过着游牧打猎的生活） ，复往来山西间，是皆利忒何芬的化身，而中国大陆沦陷的天使，吾同胞其奈何。千八百八十年，匈牙利伯爵式奚尼 （式奚尼 （B.von Széchenyi，1837—1918） 匈牙利人。他于1879年来中国，与克雷德纳（G.Kreitner）、洛奇（L.Lóc
指标：{"output_metrics": {"char_count": 1046, "cjk_char_count": 773, "sentence_count": 32, "mean_sentence_length": 24.16, "sentence_length_std": 16.81, "punctuation_per_1000": 249.68, "particle_per_1000": 147.48, "modern_particle_per_1000": 28.46, "classical_particle_per_1000": 40.1, "four_char_per_1000": 174.64, "dialogue_ratio": 0.027}, "reference_metrics": {"char_count": 1053, "cjk_char_count": 778, "sentence_count": 32, "mean_sentence_length": 24.31, "sentence_length_std": 16.77, "punctuation_per_1000": 250.64, "particle_per_1000": 152.96, "modern_particle_per_1000": 5.14, "classical_particle_per_1000": 69.41, "four_char_per_1000": 173.52, "dialogue_ratio": 0.028}, "char_bigram_f1": {"precision": 0.9469, "recall": 0.9408, "f1": 0.9438}, "marker_cosine_to_reference": 0.6355, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "translationese_long_de", "message": "“的”字链过长，可能有现代翻译腔", "count": 1, "examples": ["中国者，中国人的中国。可容外族的研究，不容外族的探捡；可容外族的赞叹，不容外族的觊觎者。然彼不惮重茧，入吾内地，狼顾"]}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": 

## 案例 3 / {'work': '集外集拾遗补编', 'chapter': '中国地质略论', 'page': '1', 'segment_id': 'seg_ac31769912be45ef835377462ccd5436', 'chunk_index': 1}
- 输入：乃偕地理学者三人，由上海溯江以达湖北（汉口，襄阳），经陕（西安）甘（静宁，安定，兰州，凉州，甘州）而出国境；复入甘肃（安定，巩昌），捡四川（成都，雅州）云南（大理）由缅甸以去。历时三年，挥金十万，著纪行三册行于世。盖于利忒何芬氏探捡未详的地，尤加意焉。越四年，俄人阿布佉夫 （阿布佉夫 （Б.А.Обручев，1863—1956） 通译奥勃鲁契夫，俄国地质地理学家。1892年至1894年间参加波丹宁为首的考察队来中国进行地质考察，回国后著有《亚洲中部、华北和南山》二卷） 探捡北部的满洲，直隶（北京，保定，正定），山西（太原），甘肃（宁夏，兰州，凉州，甘州），蒙古等。其后三年，复有法国里昂商业会议所 （里昂商业会议所通译里昂商会，法国的商人团体的一。成立于1702年。它的主要职责是讨论所在城市或地区的事宜，向政府提出工商方面的建议等。1791年因立宪会议下令取消各地商会而解散，1802年恢复。1895年至1897年，法国矿业工程师杜克洛（Duclos）考察我国云南、贵州、四川地区，提出了关于当地矿物资源的报告书；随后，里昂商会为进一步考察对华进行贸易渗透的前景，向上述地区派出了以法国外交
- 参考译文：乃偕地理学者三人，由上海溯江以达湖北（汉口，襄阳），经陕（西安）甘（静宁，安定，兰州，凉州，甘州）而出国境；复入甘肃（安定，巩昌），捡四川（成都，雅州）云南（大理）由缅甸以去。历时三年，挥金十万，著纪行三册行于世。盖于利忒何芬氏探捡未详之地，尤加意焉。越四年，俄人阿布佉夫 （阿布佉夫 （Б.А.Обручев，1863—1956） 通译奥勃鲁契夫，俄国地质地理学家。1892年至1894年间参加波丹宁为首的考察队来中国进行地质考察，回国后著有《亚洲中部、华北和南山》二卷） 探捡北部之满洲，直隶（北京，保定，正定），山西（太原），甘肃（宁夏，兰州，凉州，甘州），蒙古等。其后三年，复有法国里昂商业会议所 （里昂商业会议所通译里昂商会，法国的商人团体之一。成立于1702年。它的主要职责是讨论所在城市或地区的事宜，向政府提出工商方面的建议等。1791年因立宪会议下令取消各地商会而解散，1802年恢复。1895年至1897年，法国矿业工程师杜克洛（Duclos）考察我国云南、贵州、四川地区，提出了关于当地矿物资源的报告书；随后，里昂商会为进一步考察对华进行贸易渗透的前景，向上述地区派出了以法国外交
### plain / lu-xun-neutralizer-v1 / pack=0.4.0
乃偕地理学者三人，由上海溯江以达湖北（汉口，襄阳），经陕（西安）甘（静宁，安定，兰州，凉州，甘州）而出国境；复入甘肃（安定，巩昌），捡四川（成都，雅州）云南（大理）由缅甸以去。历时三年，挥金十万，著纪行三册行于世。盖于利忒何芬氏探捡未详的地，尤加意焉。越四年，俄人阿布佉夫 （阿布佉夫 （Б.А.Обручев，1863—1956） 通译奥勃鲁契夫，俄国地质地理学家。1892年至1894年间参加波丹宁为首的考察队来中国进行地质考察，回国后著有《亚洲中部、华北和南山》二卷） 探捡北部的满洲，直隶（北京，保定，正定），山西（太原），甘肃（宁夏，兰州，凉州，甘州），蒙古等。其后三年，复有法国里昂商业会议所 （里昂商业会议所通译里昂商会，法国的商人团体的一。成立于1702年。它的主要职责是讨论所在城市或地区的事宜，向政府提出工商方面的建议等。1791年因立宪会议下令取消各地商会而解散，1802年恢复。1895年至1897年，法国矿业工程师杜克洛（Duclos）考察我国云南、贵州、四川地区，提出了关于当地矿物资源的报告书；随后，里昂商会为进一步考察对华进行贸易渗透的前景，向上述地区派出了以法国外交部委任的领事艾米尔·罗歇（Emil Rocher）率领的考察团） 的探捡队十人，探捡南部的广西，河南（河内），云南，四川（雅州，松潘）等。调查精密，于广西，四川尤详。是诸地者，非连接于俄法的殖民地者欤？其能勿惧！先年，日本理学博士神保，巨智部，铃木的辽东， （神保即神保小虎（1867—1924）；巨智部 ，即巨智部忠承（1854—1927）；铃木 ，即铃木敏。三人均为日本地质矿产学者，曾在1895年7月至10月到我国辽东半岛勘察地质矿产情况。下文的西和田 ，即西和田久学（1873—1936），地质矿产学者，1897年曾到我国热河进行金矿勘察。平林 ，即平林武（？—1935），地质矿产学者，1900年11月至翌年5月到我国江西、福建两省勘探地质矿产。井上 ，即井上禧的助，曾任日本地质调查所所长，1898年4月至6月曾到我国福建省建宁、古田等地进行地质矿产调查。和田 ，即和田维四郎（1856—1920），日本地质学的创始人的一。1899年曾到我国探察大冶铁矿，后又于1900年、1902年两度到我国探矿。小川 ，即小川琢治（1870—1941），地质矿产学者，1902年受日本外务省派遣到我国
指标：{"output_metrics": {"char_count": 1024, "cjk_char_count": 722, "sentence_count": 27, "mean_sentence_length": 26.74, "sentence_length_std": 17.79, "punctuation_per_1000": 217.45, "particle_per_1000": 101.11, "modern_particle_per_1000": 30.47, "classical_particle_per_1000": 29.09, "four_char_per_1000": 175.9, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 1024, "cjk_char_count": 722, "sentence_count": 27, "mean_sentence_length": 26.74, "sentence_length_std": 17.79, "punctuation_per_1000": 217.45, "particle_per_1000": 101.11, "modern_particle_per_1000": 18.01, "classical_particle_per_1000": 41.55, "four_char_per_1000": 175.9, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.975, "recall": 0.975, "f1": 0.975}, "marker_cosine_to_reference": 0.8724, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-040", "trigger": "立", "evidence": "即"}], "evidence_misses": [{"rule_code": "R-ALIGN-013", "trigger": "的", "expected_evidence": "之", "source": "南腔北调集 1"
### bare / offline-agent-luxun-direct-v1 / pack=0.4.0
乃偕地理学者三人，由上海溯江以达湖北（汉口，襄阳），经陕（西安）甘（静宁，安定，兰州，凉州，甘州）而出国境；复入甘肃（安定，巩昌），捡四川（成都，雅州）云南（大理）由缅甸以去。历时三年，挥金十万，著纪行三册行于世。盖于利忒何芬氏探捡未详的地，尤加意焉。越四年，俄人阿布佉夫 （阿布佉夫 （Б.А.Обручев，1863—1956） 通译奥勃鲁契夫，俄国地质地理学家。1892年至1894年间参加波丹宁为首的考察队来中国进行地质考察，回国后著有《亚洲中部、华北和南山》二卷） 探捡北部的满洲，直隶（北京，保定，正定），山西（太原），甘肃（宁夏，兰州，凉州，甘州），蒙古等。其后三年，复有法国里昂商业会议所 （里昂商业会议所通译里昂商会，法国的商人团体的一。成立于1702年。它的主要职责是讨论所在城市或地区的事宜，向政府提出工商方面的建议等。1791年因立宪会议下令取消各地商会而解散，1802年恢复。1895年至1897年，法国矿业工程师杜克洛（Duclos）考察我国云南、贵州、四川地区，提出了关于当地矿物资源的报告书；随后，里昂商会为进一步考察对华进行贸易渗透的前景，向上述地区派出了以法国外交部委任的领事艾米尔·罗歇（Emil Rocher）率领的考察团） 的探捡队十人，探捡南部的广西，河南（河内），云南，四川（雅州，松潘）等。调查精密，于广西，四川尤详。是诸地者，非连接于俄法的殖民地者欤？其能勿惧！先年，日本理学博士神保，巨智部，铃木的辽东， （神保即神保小虎（1867—1924）；巨智部 ，即巨智部忠承（1854—1927）；铃木 ，即铃木敏。三人均为日本地质矿产学者，曾在1895年7月至10月到我国辽东半岛勘察地质矿产情况。下文的西和田 ，即西和田久学（1873—1936），地质矿产学者，1897年曾到我国热河进行金矿勘察。平林 ，即平林武（？—1935），地质矿产学者，1900年11月至翌年5月到我国江西、福建两省勘探地质矿产。井上 ，即井上禧的助，曾任日本地质调查所所长，1898年4月至6月曾到我国福建省建宁、古田等地进行地质矿产调查。和田 ，即和田维四郎（1856—1920），日本地质学的创始人的一。1899年曾到我国探察大冶铁矿，后又于1900年、1902年两度到我国探矿。小川 ，即小川琢治（1870—1941），地质矿产学者，1902年受日本外务省派遣到我国
指标：{"output_metrics": {"char_count": 1024, "cjk_char_count": 722, "sentence_count": 27, "mean_sentence_length": 26.74, "sentence_length_std": 17.79, "punctuation_per_1000": 217.45, "particle_per_1000": 101.11, "modern_particle_per_1000": 30.47, "classical_particle_per_1000": 29.09, "four_char_per_1000": 175.9, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 1024, "cjk_char_count": 722, "sentence_count": 27, "mean_sentence_length": 26.74, "sentence_length_std": 17.79, "punctuation_per_1000": 217.45, "particle_per_1000": 101.11, "modern_particle_per_1000": 18.01, "classical_particle_per_1000": 41.55, "four_char_per_1000": 175.9, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.975, "recall": 0.975, "f1": 0.975}, "marker_cosine_to_reference": 0.8724, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-040", "trigger": "立", "evidence": "即"}], "evidence_misses": [{"rule_code": "R-ALIGN-013", "trigger": "的", "expected_evidence": "之", "source": "南腔北调集 1"
### generic / offline-agent-luxun-generic-v1 / pack=0.4.0
乃偕地理学者三人，由上海溯江以达湖北（汉口，襄阳），经陕（西安）甘（静宁，安定，兰州，凉州，甘州）而出国境；复入甘肃（安定，巩昌），捡四川（成都，雅州）云南（大理）由缅甸以去。历时三年，挥金十万，著纪行三册行于世。盖于利忒何芬氏探捡未详的地，尤加意焉。越四年，俄人阿布佉夫 （阿布佉夫 （Б.А.Обручев，1863—1956） 通译奥勃鲁契夫，俄国地质地理学家。1892年至1894年间参加波丹宁为首的考察队来中国进行地质考察，回国后著有《亚洲中部、华北和南山》二卷） 探捡北部的满洲，直隶（北京，保定，正定），山西（太原），甘肃（宁夏，兰州，凉州，甘州），蒙古等。其后三年，复有法国里昂商业会议所 （里昂商业会议所通译里昂商会，法国的商人团体的一。成立于1702年。它的主要职责是讨论所在城市或地区的事宜，向政府提出工商方面的建议等。1791年因立宪会议下令取消各地商会而解散，1802年恢复。1895年至1897年，法国矿业工程师杜克洛（Duclos）考察我国云南、贵州、四川地区，提出了关于当地矿物资源的报告书；随后，里昂商会为进一步考察对华进行贸易渗透的前景，向上述地区派出了以法国外交部委任的领事艾米尔·罗歇（Emil Rocher）率领的考察团） 的探捡队十人，探捡南部的广西，河南（河内），云南，四川（雅州，松潘）等。调查精密，于广西，四川尤详。是诸地者，非连接于俄法的殖民地者欤？其能勿惧！先年，日本理学博士神保，巨智部，铃木的辽东， （神保即神保小虎（1867—1924）；巨智部 ，即巨智部忠承（1854—1927）；铃木 ，即铃木敏。三人均为日本地质矿产学者，曾在1895年7月至10月到我国辽东半岛勘察地质矿产情况。下文的西和田 ，即西和田久学（1873—1936），地质矿产学者，1897年曾到我国热河进行金矿勘察。平林 ，即平林武（？—1935），地质矿产学者，1900年11月至翌年5月到我国江西、福建两省勘探地质矿产。井上 ，即井上禧的助，曾任日本地质调查所所长，1898年4月至6月曾到我国福建省建宁、古田等地进行地质矿产调查。和田 ，即和田维四郎（1856—1920），日本地质学的创始人的一。1899年曾到我国探察大冶铁矿，后又于1900年、1902年两度到我国探矿。小川 ，即小川琢治（1870—1941），地质矿产学者，1902年受日本外务省派遣到我国
指标：{"output_metrics": {"char_count": 1024, "cjk_char_count": 722, "sentence_count": 27, "mean_sentence_length": 26.74, "sentence_length_std": 17.79, "punctuation_per_1000": 217.45, "particle_per_1000": 101.11, "modern_particle_per_1000": 30.47, "classical_particle_per_1000": 29.09, "four_char_per_1000": 175.9, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 1024, "cjk_char_count": 722, "sentence_count": 27, "mean_sentence_length": 26.74, "sentence_length_std": 17.79, "punctuation_per_1000": 217.45, "particle_per_1000": 101.11, "modern_particle_per_1000": 18.01, "classical_particle_per_1000": 41.55, "four_char_per_1000": 175.9, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.975, "recall": 0.975, "f1": 0.975}, "marker_cosine_to_reference": 0.8724, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-040", "trigger": "立", "evidence": "即"}], "evidence_misses": [{"rule_code": "R-ALIGN-013", "trigger": "的", "expected_evidence": "之", "source": "南腔北调集 1"
### pack / offline-agent-rule-v1 / pack=0.4.0
乃偕地理学者三人，由上海溯江以达湖北（汉口，襄阳），经陕（西安）甘（静宁，安定，兰州，凉州，甘州）而出国境；复入甘肃（安定，巩昌），捡四川（成都，雅州）云南（大理）由缅甸以去。历时三年，挥金十万，著纪行三册行于世。盖于利忒何芬氏探捡未详的地，尤加意焉。越四年，俄人阿布佉夫 （阿布佉夫 （Б.А.Обручев，1863—1956） 通译奥勃鲁契夫，俄国地质地理学家。1892年至1894年间参加波丹宁为首的考察队来中国进行地质考察，回国后著有《亚洲中部、华北和南山》二卷） 探捡北部的满洲，直隶（北京，保定，正定），山西（太原），甘肃（宁夏，兰州，凉州，甘州），蒙古等。其后三年，复有法国里昂商业会议所 （里昂商业会议所通译里昂商会，法国的商人团体的一。成立于1702年。它的主要职责是讨论所在城市或地区的事宜，向政府提出工商方面的建议等。1791年因立宪会议下令取消各地商会而解散，1802年恢复。1895年至1897年，法国矿业工程师杜克洛（Duclos）考察我国云南、贵州、四川地区，提出了关于当地矿物资源的报告书；随后，里昂商会为进一步考察对华进行贸易渗透的前景，向上述地区派出了以法国外交部委任的领事艾米尔·罗歇（Emil Rocher）率领的考察团） 的探捡队十人，探捡南部的广西，河南（河内），云南，四川（雅州，松潘）等。调查精密，于广西，四川尤详。是诸地者，非连接于俄法的殖民地者欤？其能勿惧！先年，日本理学博士神保，巨智部，铃木的辽东， （神保即神保小虎（1867—1924）；巨智部 ，即巨智部忠承（1854—1927）；铃木 ，即铃木敏。三人均为日本地质矿产学者，曾在1895年7月至10月到我国辽东半岛勘察地质矿产情况。下文的西和田 ，即西和田久学（1873—1936），地质矿产学者，1897年曾到我国热河进行金矿勘察。平林 ，即平林武（？—1935），地质矿产学者，1900年11月至翌年5月到我国江西、福建两省勘探地质矿产。井上 ，即井上禧的助，曾任日本地质调查所所长，1898年4月至6月曾到我国福建省建宁、古田等地进行地质矿产调查。和田 ，即和田维四郎（1856—1920），日本地质学的创始人的一。1899年曾到我国探察大冶铁矿，后又于1900年、1902年两度到我国探矿。小川 ，即小川琢治（1870—1941），地质矿产学者，1902年受日本外务省派遣到我国
指标：{"output_metrics": {"char_count": 1024, "cjk_char_count": 722, "sentence_count": 27, "mean_sentence_length": 26.74, "sentence_length_std": 17.79, "punctuation_per_1000": 217.45, "particle_per_1000": 101.11, "modern_particle_per_1000": 30.47, "classical_particle_per_1000": 29.09, "four_char_per_1000": 175.9, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 1024, "cjk_char_count": 722, "sentence_count": 27, "mean_sentence_length": 26.74, "sentence_length_std": 17.79, "punctuation_per_1000": 217.45, "particle_per_1000": 101.11, "modern_particle_per_1000": 18.01, "classical_particle_per_1000": 41.55, "four_char_per_1000": 175.9, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.975, "recall": 0.975, "f1": 0.975}, "marker_cosine_to_reference": 0.8724, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-040", "trigger": "立", "evidence": "即"}], "evidence_misses": [{"rule_code": "R-ALIGN-013", "trigger": "的", "expected_evidence": "之", "source": "南腔北调集 1"

## 案例 4 / {'work': '集外集拾遗补编', 'chapter': '中国地质略论', 'page': '1', 'segment_id': 'seg_ac31769912be45ef835377462ccd5436', 'chunk_index': 2}
- 输入：山田 ，即山田邦彦，地质矿产学者，1903年6月曾到我国四川、贵州、云南等地勘探矿产资源） 理学士西和田的热河，学士平林，井上，斋藤的南部诸地，均以调查地质为目的。递和田，小川，细井，岩浦，山田五专门家，复勘诸处，一订前探捡者报告的谬，则去岁事。
- 参考译文：山田 ，即山田邦彦，地质矿产学者，1903年6月曾到我国四川、贵州、云南等地勘探矿产资源） 理学士西和田之热河，学士平林，井上，斋藤之南部诸地，均以调查地质为目的。递和田，小川，细井，岩浦，山田五专门家，复勘诸处，一订前探捡者报告之谬，则去岁事也。
### plain / lu-xun-neutralizer-v1 / pack=0.4.0
山田 ，即山田邦彦，地质矿产学者，1903年6月曾到我国四川、贵州、云南等地勘探矿产资源） 理学士西和田的热河，学士平林，井上，斋藤的南部诸地，均以调查地质为目的。递和田，小川，细井，岩浦，山田五专门家，复勘诸处，一订前探捡者报告的谬，则去岁事。
指标：{"output_metrics": {"char_count": 121, "cjk_char_count": 97, "sentence_count": 2, "mean_sentence_length": 48.5, "sentence_length_std": 15.5, "punctuation_per_1000": 195.88, "particle_per_1000": 113.4, "modern_particle_per_1000": 41.24, "classical_particle_per_1000": 30.93, "four_char_per_1000": 164.95, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 122, "cjk_char_count": 98, "sentence_count": 2, "mean_sentence_length": 49.0, "sentence_length_std": 15.0, "punctuation_per_1000": 193.88, "particle_per_1000": 122.45, "modern_particle_per_1000": 10.2, "classical_particle_per_1000": 71.43, "four_char_per_1000": 163.27, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9375, "recall": 0.9278, "f1": 0.9326}, "marker_cosine_to_reference": 0.6155, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-013", "trigger": "的", "expected_evidence": "之", "source": "南腔北调集 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}, {"rule_code": 
### bare / offline-agent-luxun-direct-v1 / pack=0.4.0
山田 ，即山田邦彦，地质矿产学者，1903年6月曾到我国四川、贵州、云南等地勘探矿产资源） 理学士西和田的热河，学士平林，井上，斋藤的南部诸地，均以调查地质为目的。递和田，小川，细井，岩浦，山田五专门家，复勘诸处，一订前探捡者报告的谬，则去岁事。
指标：{"output_metrics": {"char_count": 121, "cjk_char_count": 97, "sentence_count": 2, "mean_sentence_length": 48.5, "sentence_length_std": 15.5, "punctuation_per_1000": 195.88, "particle_per_1000": 113.4, "modern_particle_per_1000": 41.24, "classical_particle_per_1000": 30.93, "four_char_per_1000": 164.95, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 122, "cjk_char_count": 98, "sentence_count": 2, "mean_sentence_length": 49.0, "sentence_length_std": 15.0, "punctuation_per_1000": 193.88, "particle_per_1000": 122.45, "modern_particle_per_1000": 10.2, "classical_particle_per_1000": 71.43, "four_char_per_1000": 163.27, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9375, "recall": 0.9278, "f1": 0.9326}, "marker_cosine_to_reference": 0.6155, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-013", "trigger": "的", "expected_evidence": "之", "source": "南腔北调集 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}, {"rule_code": 
### generic / offline-agent-luxun-generic-v1 / pack=0.4.0
山田 ，即山田邦彦，地质矿产学者，1903年6月曾到我国四川、贵州、云南等地勘探矿产资源） 理学士西和田的热河，学士平林，井上，斋藤的南部诸地，均以调查地质为目的。递和田，小川，细井，岩浦，山田五专门家，复勘诸处，一订前探捡者报告的谬，则去岁事。
指标：{"output_metrics": {"char_count": 121, "cjk_char_count": 97, "sentence_count": 2, "mean_sentence_length": 48.5, "sentence_length_std": 15.5, "punctuation_per_1000": 195.88, "particle_per_1000": 113.4, "modern_particle_per_1000": 41.24, "classical_particle_per_1000": 30.93, "four_char_per_1000": 164.95, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 122, "cjk_char_count": 98, "sentence_count": 2, "mean_sentence_length": 49.0, "sentence_length_std": 15.0, "punctuation_per_1000": 193.88, "particle_per_1000": 122.45, "modern_particle_per_1000": 10.2, "classical_particle_per_1000": 71.43, "four_char_per_1000": 163.27, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9375, "recall": 0.9278, "f1": 0.9326}, "marker_cosine_to_reference": 0.6155, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-013", "trigger": "的", "expected_evidence": "之", "source": "南腔北调集 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}, {"rule_code": 
### pack / offline-agent-rule-v1 / pack=0.4.0
山田 ，即山田邦彦，地质矿产学者，1903年6月曾到我国四川、贵州、云南等地勘探矿产资源） 理学士西和田的热河，学士平林，井上，斋藤的南部诸地，均以调查地质为目的。递和田，小川，细井，岩浦，山田五专门家，复勘诸处，一订前探捡者报告的谬，则去岁事。
指标：{"output_metrics": {"char_count": 121, "cjk_char_count": 97, "sentence_count": 2, "mean_sentence_length": 48.5, "sentence_length_std": 15.5, "punctuation_per_1000": 195.88, "particle_per_1000": 113.4, "modern_particle_per_1000": 41.24, "classical_particle_per_1000": 30.93, "four_char_per_1000": 164.95, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 122, "cjk_char_count": 98, "sentence_count": 2, "mean_sentence_length": 49.0, "sentence_length_std": 15.0, "punctuation_per_1000": 193.88, "particle_per_1000": 122.45, "modern_particle_per_1000": 10.2, "classical_particle_per_1000": 71.43, "four_char_per_1000": 163.27, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9375, "recall": 0.9278, "f1": 0.9326}, "marker_cosine_to_reference": 0.6155, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [], "evidence_misses": [{"rule_code": "R-ALIGN-013", "trigger": "的", "expected_evidence": "之", "source": "南腔北调集 1", "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。"}, {"rule_code": 

## 案例 5 / {'work': '集外集拾遗补编', 'chapter': '中国地质略论', 'page': '1', 'segment_id': 'seg_43dec63f42b54366af074eba7a64db0c', 'chunk_index': 0}
- 输入：昔德儒康德Kant （康德 （I.Kant，1724—1804） 德国哲学家。1755年发表《自然通史和天体论》，提出关于太阳系起源的星云假说，认为宇宙中无限混沌的原始物质彼此吸引、相撞、发热、旋转而成星云；旋转着的星云在其赤道面上甩出物质，依次形成太阳系诸行星） 唱星云说，法儒拉布拉Laplace （拉布拉 （P.Laplace，1749—1827） 通译拉普拉斯，法国科学家。他于1796年根据角动量守恒原则解释星云冷凝体的加速自转，独立地提出了与康德相似的论点） 和之。以地球为宇宙间大气体中析出的一份，回旋空间，不知历几亿万劫，凝为流质；尔后日就冷缩，外皮遂坚，是曰地壳。至其中心，议者綦众：有内部融体说，有内部非融体说，有内外固体中挟融体说。各据学理，以文其议。然地球中心，奥不可测，欲辨孰长，盖甚难了。惟以理想名地面的始曰基础统系Fundamental formation （基础统系也称基础建造，指原始地壳） ，其上地层，则据当时气候状态，及蕴藏僵石Fossil的种类，分四大代Era，细析的曰纪Period，析纪曰世Epoch。然此诸地层则又非掘吾人立足地，即能灿然毕备。大都错综残
- 参考译文：昔德儒康德Kant （康德 （I.Kant，1724—1804） 德国哲学家。1755年发表《自然通史和天体论》，提出关于太阳系起源的星云假说，认为宇宙中无限混沌的原始物质彼此吸引、相撞、发热、旋转而成星云；旋转着的星云在其赤道面上甩出物质，依次形成太阳系诸行星） 唱星云说，法儒拉布拉Laplace （拉布拉 （P.Laplace，1749—1827） 通译拉普拉斯，法国科学家。他于1796年根据角动量守恒原则解释星云冷凝体的加速自转，独立地提出了与康德相似的论点） 和之。以地球为宇宙间大气体中析出之一份，回旋空间，不知历几亿万劫，凝为流质；尔后日就冷缩，外皮遂坚，是曰地壳。至其中心，议者綦众：有内部融体说，有内部非融体说，有内外固体中挟融体说。各据学理，以文其议。然地球中心，奥不可测，欲辨孰长，盖甚难矣。惟以理想名地面之始曰基础统系Fundamental formation （基础统系也称基础建造，指原始地壳） ，其上地层，则据当时气候状态，及蕴藏僵石Fossil之种类，分四大代Era，细析之曰纪Period，析纪曰世Epoch。然此诸地层则又非掘吾人立足地，即能灿然毕备也。大都错综
### plain / lu-xun-neutralizer-v1 / pack=0.4.0
昔德儒康德Kant （康德 （I.Kant，1724—1804） 德国哲学家。1755年发表《自然通史和天体论》，提出关于太阳系起源的星云假说，认为宇宙中无限混沌的原始物质彼此吸引、相撞、发热、旋转而成星云；旋转着的星云在其赤道面上甩出物质，依次形成太阳系诸行星） 唱星云说，法儒拉布拉Laplace （拉布拉 （P.Laplace，1749—1827） 通译拉普拉斯，法国科学家。他于1796年根据角动量守恒原则解释星云冷凝体的加速自转，独立地提出了与康德相似的论点） 和之。以地球为宇宙间大气体中析出的一份，回旋空间，不知历几亿万劫，凝为流质；尔后日就冷缩，外皮遂坚，是曰地壳。至其中心，议者綦众：有内部融体说，有内部非融体说，有内外固体中挟融体说。各据学理，以文其议。然地球中心，奥不可测，欲辨孰长，盖甚难了。惟以理想名地面的始曰基础统系Fundamental formation （基础统系也称基础建造，指原始地壳） ，其上地层，则据当时气候状态，及蕴藏僵石Fossil的种类，分四大代Era，细析的曰纪Period，析纪曰世Epoch。然此诸地层则又非掘吾人立足地，即能灿然毕备。大都错综残缺，散布诸方。如吾中国，常于此见新，而于彼则获古。盖以荒古气候水陆的不齐，而地层遂难一致。犹谭人类史者，昌言专制立宪共和，为政体进化的公例；然专制方严，一血刃而骤列于共和者，宁不能得的历史间哉。地层变例，亦如是耳。今言中国，则以地质年代Geological Chronology为次。（一）原始代或太古代Archean Era 地球初成，汽凝为水，是即当时的遗迹，居基础统系之上，而始为地质学家所目击者。故吾侪目所能见的地层，以是为极古。其岩石以片麻，云母，绿泥为至多，然大都经火力而变质。捡眎石层，略无生物，惟据石类析的为： （12）老连志亚纪Laurentian Period （11）比宇鲁亚纪Huronian Period 二纪。后虽有发见阿屯（意即初生生物） （阿屯 （Eozone） 美国科学家达逊曾在隐生宙（即文中的原始代）形成的加拿大石灰岩中，发现类似原生动物有孔虫的遗迹，取名为Eozone） 的说，而经德人眉彪 （眉彪 （1825—1908） 又译梅标士，德国科学家。他经过研究，否定了隐生宙存在过有孔类原生动物的说法） 研究以来，已知其谬；盖尔时实惟荒天赤地，绝无微生命存其间。
指标：{"output_metrics": {"char_count": 1063, "cjk_char_count": 761, "sentence_count": 29, "mean_sentence_length": 26.24, "sentence_length_std": 16.91, "punctuation_per_1000": 170.83, "particle_per_1000": 168.2, "modern_particle_per_1000": 36.79, "classical_particle_per_1000": 44.68, "four_char_per_1000": 199.74, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 1066, "cjk_char_count": 764, "sentence_count": 29, "mean_sentence_length": 26.34, "sentence_length_std": 16.91, "punctuation_per_1000": 170.16, "particle_per_1000": 171.47, "modern_particle_per_1000": 14.4, "classical_particle_per_1000": 70.68, "four_char_per_1000": 200.26, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9513, "recall": 0.9476, "f1": 0.9494}, "marker_cosine_to_reference": 0.7795, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-010", "trigger": "说", "evidence": "道"}, {"rule_code": "R-ALIGN-013", "trigger": "的", "evidence": "之"}, {"rule_code": "R-ALIGN-040", "trigger": "立", 
### bare / offline-agent-luxun-direct-v1 / pack=0.4.0
昔德儒康德Kant （康德 （I.Kant，1724—1804） 德国哲学家。1755年发表《自然通史和天体论》，提出关于太阳系起源的星云假说，认为宇宙中无限混沌的原始物质彼此吸引、相撞、发热、旋转而成星云；旋转着的星云在其赤道面上甩出物质，依次形成太阳系诸行星） 唱星云说，法儒拉布拉Laplace （拉布拉 （P.Laplace，1749—1827） 通译拉普拉斯，法国科学家。他于1796年根据角动量守恒原则解释星云冷凝体的加速自转，独立地提出了与康德相似的论点） 和之。以地球为宇宙间大气体中析出的一份，回旋空间，不知历几亿万劫，凝为流质；尔后日就冷缩，外皮遂坚，是曰地壳。至其中心，议者綦众：有内部融体说，有内部非融体说，有内外固体中挟融体说。各据学理，以文其议。然地球中心，奥不可测，欲辨孰长，盖甚难了。惟以理想名地面的始曰基础统系Fundamental formation （基础统系也称基础建造，指原始地壳） ，其上地层，则据当时气候状态，及蕴藏僵石Fossil的种类，分四大代Era，细析的曰纪Period，析纪曰世Epoch。然此诸地层则又非掘吾人立足地，即能灿然毕备。大都错综残缺，散布诸方。如吾中国，常于此见新，而于彼则获古。盖以荒古气候水陆的不齐，而地层遂难一致。犹谭人类史者，昌言专制立宪共和，为政体进化的公例；然专制方严，一血刃而骤列于共和者，宁不能得的历史间哉。地层变例，亦如是耳。今言中国，则以地质年代Geological Chronology为次。（一）原始代或太古代Archean Era 地球初成，汽凝为水，是即当时的遗迹，居基础统系之上，而始为地质学家所目击者。故吾侪目所能见的地层，以是为极古。其岩石以片麻，云母，绿泥为至多，然大都经火力而变质。捡眎石层，略无生物，惟据石类析的为： （12）老连志亚纪Laurentian Period （11）比宇鲁亚纪Huronian Period 二纪。后虽有发见阿屯（意即初生生物） （阿屯 （Eozone） 美国科学家达逊曾在隐生宙（即文中的原始代）形成的加拿大石灰岩中，发现类似原生动物有孔虫的遗迹，取名为Eozone） 的说，而经德人眉彪 （眉彪 （1825—1908） 又译梅标士，德国科学家。他经过研究，否定了隐生宙存在过有孔类原生动物的说法） 研究以来，已知其谬；盖尔时实惟荒天赤地，绝无微生命存其间。
指标：{"output_metrics": {"char_count": 1063, "cjk_char_count": 761, "sentence_count": 29, "mean_sentence_length": 26.24, "sentence_length_std": 16.91, "punctuation_per_1000": 170.83, "particle_per_1000": 168.2, "modern_particle_per_1000": 36.79, "classical_particle_per_1000": 44.68, "four_char_per_1000": 199.74, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 1066, "cjk_char_count": 764, "sentence_count": 29, "mean_sentence_length": 26.34, "sentence_length_std": 16.91, "punctuation_per_1000": 170.16, "particle_per_1000": 171.47, "modern_particle_per_1000": 14.4, "classical_particle_per_1000": 70.68, "four_char_per_1000": 200.26, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9513, "recall": 0.9476, "f1": 0.9494}, "marker_cosine_to_reference": 0.7795, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-010", "trigger": "说", "evidence": "道"}, {"rule_code": "R-ALIGN-013", "trigger": "的", "evidence": "之"}, {"rule_code": "R-ALIGN-040", "trigger": "立", 
### generic / offline-agent-luxun-generic-v1 / pack=0.4.0
昔德儒康德Kant （康德 （I.Kant，1724—1804） 德国哲学家。1755年发表《自然通史和天体论》，提出关于太阳系起源的星云假说，认为宇宙中无限混沌的原始物质彼此吸引、相撞、发热、旋转而成星云；旋转着的星云在其赤道面上甩出物质，依次形成太阳系诸行星） 唱星云说，法儒拉布拉Laplace （拉布拉 （P.Laplace，1749—1827） 通译拉普拉斯，法国科学家。他于1796年根据角动量守恒原则解释星云冷凝体的加速自转，独立地提出了与康德相似的论点） 和之。以地球为宇宙间大气体中析出的一份，回旋空间，不知历几亿万劫，凝为流质；尔后日就冷缩，外皮遂坚，是曰地壳。至其中心，议者綦众：有内部融体说，有内部非融体说，有内外固体中挟融体说。各据学理，以文其议。然地球中心，奥不可测，欲辨孰长，盖甚难了。惟以理想名地面的始曰基础统系Fundamental formation （基础统系也称基础建造，指原始地壳） ，其上地层，则据当时气候状态，及蕴藏僵石Fossil的种类，分四大代Era，细析的曰纪Period，析纪曰世Epoch。然此诸地层则又非掘吾人立足地，即能灿然毕备。大都错综残缺，散布诸方。如吾中国，常于此见新，而于彼则获古。盖以荒古气候水陆的不齐，而地层遂难一致。犹谭人类史者，昌言专制立宪共和，为政体进化的公例；然专制方严，一血刃而骤列于共和者，宁不能得的历史间哉。地层变例，亦如是耳。今言中国，则以地质年代Geological Chronology为次。（一）原始代或太古代Archean Era 地球初成，汽凝为水，是即当时的遗迹，居基础统系之上，而始为地质学家所目击者。故吾侪目所能见的地层，以是为极古。其岩石以片麻，云母，绿泥为至多，然大都经火力而变质。捡眎石层，略无生物，惟据石类析的为： （12）老连志亚纪Laurentian Period （11）比宇鲁亚纪Huronian Period 二纪。后虽有发见阿屯（意即初生生物） （阿屯 （Eozone） 美国科学家达逊曾在隐生宙（即文中的原始代）形成的加拿大石灰岩中，发现类似原生动物有孔虫的遗迹，取名为Eozone） 的说，而经德人眉彪 （眉彪 （1825—1908） 又译梅标士，德国科学家。他经过研究，否定了隐生宙存在过有孔类原生动物的说法） 研究以来，已知其谬；盖尔时实惟荒天赤地，绝无微生命存其间。
指标：{"output_metrics": {"char_count": 1063, "cjk_char_count": 761, "sentence_count": 29, "mean_sentence_length": 26.24, "sentence_length_std": 16.91, "punctuation_per_1000": 170.83, "particle_per_1000": 168.2, "modern_particle_per_1000": 36.79, "classical_particle_per_1000": 44.68, "four_char_per_1000": 199.74, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 1066, "cjk_char_count": 764, "sentence_count": 29, "mean_sentence_length": 26.34, "sentence_length_std": 16.91, "punctuation_per_1000": 170.16, "particle_per_1000": 171.47, "modern_particle_per_1000": 14.4, "classical_particle_per_1000": 70.68, "four_char_per_1000": 200.26, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9513, "recall": 0.9476, "f1": 0.9494}, "marker_cosine_to_reference": 0.7795, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-010", "trigger": "说", "evidence": "道"}, {"rule_code": "R-ALIGN-013", "trigger": "的", "evidence": "之"}, {"rule_code": "R-ALIGN-040", "trigger": "立", 
### pack / offline-agent-rule-v1 / pack=0.4.0
昔德儒康德Kant （康德 （I.Kant，1724—1804） 德国哲学家。1755年发表《自然通史和天体论》，提出关于太阳系起源的星云假道，认为宇宙中无限混沌的原始物质彼此吸引、相撞、发热、旋转而成星云；旋转着的星云在其赤道面上甩出物质，依次形成太阳系诸行星） 唱星云道，法儒拉布拉Laplace （拉布拉 （P.Laplace，1749—1827） 通译拉普拉斯，法国科学家。他于1796年根据角动量守恒原则解释星云冷凝体的加速自转，独立地提出了与康德相似的论点） 和之。以地球为宇宙间大气体中析出的一份，回旋空间，不知历几亿万劫，凝为流质；尔后日便冷缩，外皮遂坚，是曰地壳。至其中心，议者綦众：有内部融体道，有内部非融体道，有内外固体中挟融体道。各据学理，以文其议。然地球中心，奥不可测，欲辨孰长，盖甚难了。惟以理想名地面的始曰基础统系Fundamental formation （基础统系也称基础建造，指原始地壳） ，其上地层，则据当时气候状态，及蕴藏僵石Fossil的种类，分四大代Era，细析的曰纪Period，析纪曰世Epoch。然此诸地层则又非掘吾人立足地，即能灿然毕备。大都错综残缺，散布诸方。如吾中国，常于此见新，而于彼则获古。盖以荒古气候水陆的不齐，而地层遂难一致。犹谭人类史者，昌言专制立宪共和，为政体进化的公例；然专制方严，一血刃而骤列于共和者，宁不能得的历史间哉。地层变例，亦如是耳。今言中国，则以地质年代Geological Chronology为次。（一）原始代或太古代Archean Era 地球初成，汽凝为水，是即当时的遗迹，居基础统系之上，而始为地质学家所目击者。故吾侪目所能见的地层，以是为极古。其岩石以片麻，云母，绿泥为至多，然大都经火力而变质。捡眎石层，略无生物，惟据石类析的为： （12）老连志亚纪Laurentian Period （11）比宇鲁亚纪Huronian Period 二纪。后虽有发见阿屯（意即初生生物） （阿屯 （Eozone） 美国科学家达逊曾在隐生宙（即文中的原始代）形成的加拿大石灰岩中，发现类似原生动物有孔虫的遗迹，取名为Eozone） 的道，而经德人眉彪 （眉彪 （1825—1908） 又译梅标士，德国科学家。他经过研究，否定了隐生宙存在过有孔类原生动物的道法） 研究以来，已知其谬；盖尔时实惟荒天赤地，绝无微生命存其间。
指标：{"output_metrics": {"char_count": 1063, "cjk_char_count": 761, "sentence_count": 29, "mean_sentence_length": 26.24, "sentence_length_std": 16.91, "punctuation_per_1000": 170.83, "particle_per_1000": 166.89, "modern_particle_per_1000": 36.79, "classical_particle_per_1000": 44.68, "four_char_per_1000": 199.74, "dialogue_ratio": 0.0}, "reference_metrics": {"char_count": 1066, "cjk_char_count": 764, "sentence_count": 29, "mean_sentence_length": 26.34, "sentence_length_std": 16.91, "punctuation_per_1000": 170.16, "particle_per_1000": 171.47, "modern_particle_per_1000": 14.4, "classical_particle_per_1000": 70.68, "four_char_per_1000": 200.26, "dialogue_ratio": 0.0}, "char_bigram_f1": {"precision": 0.9316, "recall": 0.9279, "f1": 0.9297}, "marker_cosine_to_reference": 0.7789, "length_ratio_to_input": 1.0, "forbidden_hits": [], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"rule_code": "R-ALIGN-006", "trigger": "就", "evidence": "便"}, {"rule_code": "R-ALIGN-010", "trigger": "说", "evidence": "道"}, {"rule_code": "R-ALIGN-013", "trigger": "的",

## 案例 6 / {'work': '集外集拾遗补编', 'chapter': '中国地质略论', 'page': '1', 'segment_id': 'seg_43dec63f42b54366af074eba7a64db0c', 'chunk_index': 1}
- 输入：虽未能知其蕴藏何如，然太古代地层中，则恒产金银铜铂电石红宝石的属，意吾国黄海沿岸地方，亦当如是耳。（二）古生代Palaeozoic Era 以始有生物，故以生命名者，分六纪 （按寒武利亚纪后，当有奥陶纪（Ordovician Period）） ： （10）寒武利亚纪Cambrian Period （9）志留利亚纪Silurian Period （8）泥盆纪Devonian Period （7）石炭纪Carboniferous Period （6）二叠纪Permian Period 岩石繁多，以水成者，若砂，硅，粘板，石炭 （按石炭当系石灰的误） 等；以火成者，若花刚，闪丝，辉丝等。石类既自少而至多，生物亦由简以进复，然当（10）纪时，尚鲜见。递及（9）纪，则藻类，三叶虫，珊瑚虫的族日盛，然惟水产物而止耳。入（8）纪，而鱼，而苇 （苇又作大苇（calamits），通译芦木，一种木贼纲的古植物） ，而鳞木，而印木，渐由水产以超陆产。然亦惟隐花植物，高贵生物，未获见。降及（6）纪，而两栖动物及爬虫出，盖已随时日的变迁，以日趋于高等了。是即造化自著的进化论，而达尔文 （达尔文 （C.R.Dar
- 参考译文：虽未能知其蕴藏何如，然太古代地层中，则恒产金银铜铂电石红宝石之属，意吾国黄海沿岸地方，亦当如是耳。（二）古生代Palaeozoic Era 以始有生物，故以生命名者也，分六纪 （按寒武利亚纪后，当有奥陶纪（Ordovician Period）） ： （10）寒武利亚纪Cambrian Period （9）志留利亚纪Silurian Period （8）泥盆纪Devonian Period （7）石炭纪Carboniferous Period （6）二叠纪Permian Period 岩石繁多，以水成者，若砂，硅，粘板，石炭 （按石炭当系石灰之误） 等；以火成者，若花刚，闪丝，辉丝等。石类既自少而至多，生物亦由简以进复，然当（10）纪时，尚鲜见也。递及（9）纪，则藻类，三叶虫，珊瑚虫之族日盛，然惟水产物而止耳。入（8）纪，而鱼，而苇 （苇又作大苇（calamits），通译芦木，一种木贼纲的古植物） ，而鳞木，而印木，渐由水产以超陆产。然亦惟隐花植物而已，高贵生物，未获见也。降及（6）纪，而两栖动物及爬虫出，盖已随时日之变迁，以日趋于高等矣。是即造化自著之进化论，而达尔文 （达尔文 （C.
### plain / lu-xun-neutralizer-v1 / pack=0.4.0
虽未能知其蕴藏何如，然太古代地层中，则恒产金银铜铂电石红宝石的属，意吾国黄海沿岸地方，亦当如是耳。（二）古生代Palaeozoic Era 以始有生物，故以生命名者，分六纪 （按寒武利亚纪后，当有奥陶纪（Ordovician Period）） ： （10）寒武利亚纪Cambrian Period （9）志留利亚纪Silurian Period （8）泥盆纪Devonian Period （7）石炭纪Carboniferous Period （6）二叠纪Permian Period 岩石繁多，以水成者，若砂，硅，粘板，石炭 （按石炭当系石灰的误） 等；以火成者，若花刚，闪丝，辉丝等。石类既自少而至多，生物亦由简以进复，然当（10）纪时，尚鲜见。递及（9）纪，则藻类，三叶虫，珊瑚虫的族日盛，然惟水产物而止耳。入（8）纪，而鱼，而苇 （苇又作大苇（calamits），通译芦木，一种木贼纲的古植物） ，而鳞木，而印木，渐由水产以超陆产。然亦惟隐花植物，高贵生物，未获见。降及（6）纪，而两栖动物及爬虫出，盖已随时日的变迁，以日趋于高等了。是即造化自著的进化论，而达尔文 （达尔文 （C.R.Darwin，1809—1882） 英国生物学家，进化论的奠基者。著有《物种起源》等。他提出以自然选择为基础的进化学说，阐明了在自然条件的作用下，生物从低级向高级发展、进化的客观规律，摧毁了各种唯心主义的神造论、目的论和生物不变论） 剽窃的以成十九世纪的伟著者。蕴藏矿物以是代为最富。（10）纪的见于中国者，自辽东半岛直亘朝鲜北部；虽土质确荦 （“结为确荦，融为坳堂。”） ，不宜稼穑，而所产金银铜锡的属，实远胜于他纪诸岩石，土人仅耕石田，于生计可绰有余裕焉。其（9）纪岩石，则分布于陕西至四川的山间，以产金著。其（8）纪岩石，则在云南北境及四川的东北。变质岩中，常含玉类，而岩石脉络间，亦少产银铁铜铅，搜全世界，以此纪岩石为至多，而石类亦均适于用。其上则（7）纪矣，产煤铁綦多，故以石炭名其纪。而吾中国本部，实蔓延分布，无地无之，合计石炭的量，远驾欧土（详见第五）；是实榜陀罗Pandora （榜陀罗通译潘多拉，希腊神话中的一个美女。主神宙斯把她送给厄匹米修斯为妻，并交给她一只箱子，内装疾病、灾害、罪恶等祸患，“希望”则藏在底层。她和厄匹米修斯见面时，打开箱盖，向人间放出各种祸患，倒把“希望”关在箱里
指标：{"output_metrics": {"char_count": 1018, "cjk_char_count": 709, "sentence_count": 23, "mean_sentence_length": 30.83, "sentence_length_std": 20.0, "punctuation_per_1000": 224.26, "particle_per_1000": 172.07, "modern_particle_per_1000": 38.08, "classical_particle_per_1000": 55.01, "four_char_per_1000": 186.18, "dialogue_ratio": 0.02}, "reference_metrics": {"char_count": 1025, "cjk_char_count": 716, "sentence_count": 23, "mean_sentence_length": 31.13, "sentence_length_std": 20.18, "punctuation_per_1000": 222.07, "particle_per_1000": 178.77, "modern_particle_per_1000": 13.97, "classical_particle_per_1000": 85.2, "four_char_per_1000": 189.94, "dialogue_ratio": 0.02}, "char_bigram_f1": {"precision": 0.9407, "recall": 0.9315, "f1": 0.9361}, "marker_cosine_to_reference": 0.7764, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "translationese_long_de", "message": "“的”字链过长，可能有现代翻译腔", "count": 1, "examples": ["物从低级向高级发展、进化的客观规律，摧毁了各种唯心主义的神造论、目的论和生物不变论） 剽窃的以成十九世纪的伟著者。蕴藏矿物以是代为最富。（10"]}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"r
### bare / offline-agent-luxun-direct-v1 / pack=0.4.0
虽未能知其蕴藏何如，然太古代地层中，则恒产金银铜铂电石红宝石的属，意吾国黄海沿岸地方，亦当如是耳。（二）古生代Palaeozoic Era 以始有生物，故以生命名者，分六纪 （按寒武利亚纪后，当有奥陶纪（Ordovician Period）） ： （10）寒武利亚纪Cambrian Period （9）志留利亚纪Silurian Period （8）泥盆纪Devonian Period （7）石炭纪Carboniferous Period （6）二叠纪Permian Period 岩石繁多，以水成者，若砂，硅，粘板，石炭 （按石炭当系石灰的误） 等；以火成者，若花刚，闪丝，辉丝等。石类既自少而至多，生物亦由简以进复，然当（10）纪时，尚鲜见。递及（9）纪，则藻类，三叶虫，珊瑚虫的族日盛，然惟水产物而止耳。入（8）纪，而鱼，而苇 （苇又作大苇（calamits），通译芦木，一种木贼纲的古植物） ，而鳞木，而印木，渐由水产以超陆产。然亦惟隐花植物，高贵生物，未获见。降及（6）纪，而两栖动物及爬虫出，盖已随时日的变迁，以日趋于高等了。是即造化自著的进化论，而达尔文 （达尔文 （C.R.Darwin，1809—1882） 英国生物学家，进化论的奠基者。著有《物种起源》等。他提出以自然选择为基础的进化学说，阐明了在自然条件的作用下，生物从低级向高级发展、进化的客观规律，摧毁了各种唯心主义的神造论、目的论和生物不变论） 剽窃的以成十九世纪的伟著者。蕴藏矿物以是代为最富。（10）纪的见于中国者，自辽东半岛直亘朝鲜北部；虽土质确荦 （“结为确荦，融为坳堂。”） ，不宜稼穑，而所产金银铜锡的属，实远胜于他纪诸岩石，土人仅耕石田，于生计可绰有余裕焉。其（9）纪岩石，则分布于陕西至四川的山间，以产金著。其（8）纪岩石，则在云南北境及四川的东北。变质岩中，常含玉类，而岩石脉络间，亦少产银铁铜铅，搜全世界，以此纪岩石为至多，而石类亦均适于用。其上则（7）纪矣，产煤铁綦多，故以石炭名其纪。而吾中国本部，实蔓延分布，无地无之，合计石炭的量，远驾欧土（详见第五）；是实榜陀罗Pandora （榜陀罗通译潘多拉，希腊神话中的一个美女。主神宙斯把伊送给厄匹米修斯为妻，并交给伊一只箱子，内装疾病、灾害、罪恶等祸患，“希望”则藏在底层。伊和厄匹米修斯见面时，打开箱盖，向人间放出各种祸患，倒把“希望”关在箱里
指标：{"output_metrics": {"char_count": 1018, "cjk_char_count": 709, "sentence_count": 23, "mean_sentence_length": 30.83, "sentence_length_std": 20.0, "punctuation_per_1000": 224.26, "particle_per_1000": 167.84, "modern_particle_per_1000": 38.08, "classical_particle_per_1000": 55.01, "four_char_per_1000": 186.18, "dialogue_ratio": 0.02}, "reference_metrics": {"char_count": 1025, "cjk_char_count": 716, "sentence_count": 23, "mean_sentence_length": 31.13, "sentence_length_std": 20.18, "punctuation_per_1000": 222.07, "particle_per_1000": 178.77, "modern_particle_per_1000": 13.97, "classical_particle_per_1000": 85.2, "four_char_per_1000": 189.94, "dialogue_ratio": 0.02}, "char_bigram_f1": {"precision": 0.9322, "recall": 0.9231, "f1": 0.9276}, "marker_cosine_to_reference": 0.7716, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "translationese_long_de", "message": "“的”字链过长，可能有现代翻译腔", "count": 1, "examples": ["物从低级向高级发展、进化的客观规律，摧毁了各种唯心主义的神造论、目的论和生物不变论） 剽窃的以成十九世纪的伟著者。蕴藏矿物以是代为最富。（10"]}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"r
### generic / offline-agent-luxun-generic-v1 / pack=0.4.0
虽未能知其蕴藏何如，然太古代地层中，则恒产金银铜铂电石红宝石的属，意吾国黄海沿岸地方，亦当如是耳。（二）古生代Palaeozoic Era 以始有生物，故以生命名者，分六纪 （按寒武利亚纪后，当有奥陶纪（Ordovician Period）） ： （10）寒武利亚纪Cambrian Period （9）志留利亚纪Silurian Period （8）泥盆纪Devonian Period （7）石炭纪Carboniferous Period （6）二叠纪Permian Period 岩石繁多，以水成者，若砂，硅，粘板，石炭 （按石炭当系石灰的误） 等；以火成者，若花刚，闪丝，辉丝等。石类既自少而至多，生物亦由简以进复，然当（10）纪时，尚鲜见。递及（9）纪，则藻类，三叶虫，珊瑚虫的族日盛，然惟水产物而止耳。入（8）纪，而鱼，而苇 （苇又作大苇（calamits），通译芦木，一种木贼纲的古植物） ，而鳞木，而印木，渐由水产以超陆产。然亦惟隐花植物，高贵生物，未获见。降及（6）纪，而两栖动物及爬虫出，盖已随时日的变迁，以日趋于高等了。是即造化自著的进化论，而达尔文 （达尔文 （C.R.Darwin，1809—1882） 英国生物学家，进化论的奠基者。著有《物种起源》等。他提出以自然选择为基础的进化学说，阐明了在自然条件的作用下，生物从低级向高级发展、进化的客观规律，摧毁了各种唯心主义的神造论、目的论和生物不变论） 剽窃的以成十九世纪的伟著者。蕴藏矿物以是代为最富。（10）纪的见于中国者，自辽东半岛直亘朝鲜北部；虽土质确荦 （“结为确荦，融为坳堂。”） ，不宜稼穑，而所产金银铜锡的属，实远胜于他纪诸岩石，土人仅耕石田，于生计可绰有余裕焉。其（9）纪岩石，则分布于陕西至四川的山间，以产金著。其（8）纪岩石，则在云南北境及四川的东北。变质岩中，常含玉类，而岩石脉络间，亦少产银铁铜铅，搜全世界，以此纪岩石为至多，而石类亦均适于用。其上则（7）纪矣，产煤铁綦多，故以石炭名其纪。而吾中国本部，实蔓延分布，无地无之，合计石炭的量，远驾欧土（详见第五）；是实榜陀罗Pandora （榜陀罗通译潘多拉，希腊神话中的一个美女。主神宙斯把她送给厄匹米修斯为妻，并交给她一只箱子，内装疾病、灾害、罪恶等祸患，“希望”则藏在底层。她和厄匹米修斯见面时，打开箱盖，向人间放出各种祸患，倒把“希望”关在箱里
指标：{"output_metrics": {"char_count": 1018, "cjk_char_count": 709, "sentence_count": 23, "mean_sentence_length": 30.83, "sentence_length_std": 20.0, "punctuation_per_1000": 224.26, "particle_per_1000": 172.07, "modern_particle_per_1000": 38.08, "classical_particle_per_1000": 55.01, "four_char_per_1000": 186.18, "dialogue_ratio": 0.02}, "reference_metrics": {"char_count": 1025, "cjk_char_count": 716, "sentence_count": 23, "mean_sentence_length": 31.13, "sentence_length_std": 20.18, "punctuation_per_1000": 222.07, "particle_per_1000": 178.77, "modern_particle_per_1000": 13.97, "classical_particle_per_1000": 85.2, "four_char_per_1000": 189.94, "dialogue_ratio": 0.02}, "char_bigram_f1": {"precision": 0.9407, "recall": 0.9315, "f1": 0.9361}, "marker_cosine_to_reference": 0.7764, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "translationese_long_de", "message": "“的”字链过长，可能有现代翻译腔", "count": 1, "examples": ["物从低级向高级发展、进化的客观规律，摧毁了各种唯心主义的神造论、目的论和生物不变论） 剽窃的以成十九世纪的伟著者。蕴藏矿物以是代为最富。（10"]}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"r
### pack / offline-agent-rule-v1 / pack=0.4.0
虽未能知其蕴藏何如，然太古代地层中，则恒产金银铜铂电石红宝石的属，意吾国黄海沿岸地方，亦当如是耳。（二）古生代Palaeozoic Era 以始有生物，故以生命名者，分六纪 （按寒武利亚纪后，当有奥陶纪（Ordovician Period）） ： （10）寒武利亚纪Cambrian Period （9）志留利亚纪Silurian Period （8）泥盆纪Devonian Period （7）石炭纪Carboniferous Period （6）二叠纪Permian Period 岩石繁多，以水成者，若砂，硅，粘板，石炭 （按石炭当系石灰的误） 等；以火成者，若花刚，闪丝，辉丝等。石类既自少而至多，生物亦由简以进复，然当（10）纪时，尚鲜见。递及（9）纪，则藻类，三叶虫，珊瑚虫的族日盛，然惟水产物而止耳。入（8）纪，而鱼，而苇 （苇又作大苇（calamits），通译芦木，一种木贼纲的古植物） ，而鳞木，而印木，渐由水产以超陆产。然亦惟隐花植物，高贵生物，未获见。降及（6）纪，而两栖动物及爬虫出，盖已随时日的变迁，以日趋于高等了。是即造化自著的进化论，而达尔文 （达尔文 （C.R.Darwin，1809—1882） 英国生物学家，进化论的奠基者。著有《物种起源》等。他提出以自然选择为基础的进化学道，阐明了在自然条件的作用下，生物从低级向高级发展、进化的客观规律，摧毁了各种唯心主义的神造论、目的论和生物不变论） 剽窃的以成十九世纪的伟著者。蕴藏矿物以是代为最富。（10）纪的见于中国者，自辽东半岛直亘朝鲜北部；虽土质确荦 （“结为确荦，融为坳堂。”） ，不宜稼穑，而所产金银铜锡的属，实远胜于他纪诸岩石，土人仅耕石田，于生计可绰有余裕焉。其（9）纪岩石，则分布于陕西至四川的山间，以产金著。其（8）纪岩石，则在云南北境及四川的东北。变质岩中，常含玉类，而岩石脉络间，亦少产银铁铜铅，搜全世界，以此纪岩石为至多，而石类亦均适于用。其上则（7）纪矣，产煤铁綦多，故以石炭名其纪。而吾中国本部，实蔓延分布，无地无之，合计石炭的量，远驾欧土（详见第五）；是实榜陀罗Pandora （榜陀罗通译潘多拉，希腊神话中的一个美女。主神宙斯把伊送给厄匹米修斯为妻，并交给伊一只箱子，内装疾病、灾害、罪恶等祸患，“希望”则藏在底层。伊和厄匹米修斯见面时，打开箱盖，向人间放出各种祸患，却把“希望”关在箱里
指标：{"output_metrics": {"char_count": 1018, "cjk_char_count": 709, "sentence_count": 23, "mean_sentence_length": 30.83, "sentence_length_std": 20.0, "punctuation_per_1000": 224.26, "particle_per_1000": 167.84, "modern_particle_per_1000": 38.08, "classical_particle_per_1000": 55.01, "four_char_per_1000": 186.18, "dialogue_ratio": 0.02}, "reference_metrics": {"char_count": 1025, "cjk_char_count": 716, "sentence_count": 23, "mean_sentence_length": 31.13, "sentence_length_std": 20.18, "punctuation_per_1000": 222.07, "particle_per_1000": 178.77, "modern_particle_per_1000": 13.97, "classical_particle_per_1000": 85.2, "four_char_per_1000": 189.94, "dialogue_ratio": 0.02}, "char_bigram_f1": {"precision": 0.9322, "recall": 0.9231, "f1": 0.9276}, "marker_cosine_to_reference": 0.7716, "length_ratio_to_input": 1.0, "forbidden_hits": [{"code": "translationese_long_de", "message": "“的”字链过长，可能有现代翻译腔", "count": 1, "examples": ["物从低级向高级发展、进化的客观规律，摧毁了各种唯心主义的神造论、目的论和生物不变论） 剽窃的以成十九世纪的伟著者。蕴藏矿物以是代为最富。（10"]}], "content_retention": {"number_recall": 1.0, "latin_recall": 1.0, "missing_numbers": [], "missing_latin": [], "term_checked": 0, "term_issues": [], "score": 1.0}, "rule_evidence": {"evidence_hits": [{"r

# 失败案例
[
  {
    "case_index": 1,
    "locator": {
      "work": "集外集拾遗补编",
      "chapter": "中国地质略论",
      "page": "1",
      "segment_id": "seg_c7eb4c085890425e99ea8b37aa734192",
      "chunk_index": 0
    },
    "output_id": "out_c9ed86b9b51c49189389b69a557b82fb",
    "reasons": [
      "多条规则词形证据未命中（3），需人工判断是否为合理变化。"
    ],
    "input_excerpt": "觇国非难。入其境，搜其市，无一幅自制的精密地形图，非文明国。无一幅自制的精密地质图（并地文土性等图），非文明国。不宁惟是；必殆将化为僵石，供后人摩挲叹息，谥曰绝种Extract species的祥。 吾广漠美丽最可爱的中国兮！而实世界的天府，文明的鼻祖。凡诸科学，发达已昔，况测地造图的末技哉。而胡为图绘地形者，分图虽多，集的则界线不合；河流俯视，山岳则恒作旁形。乖谬昏蒙，茫不思起，更何论夫地质，更何论夫地质的图。呜呼，此一细事，而令吾惧，令吾悲，吾盖见五印 （五印指印度。古代印度分为东西南北中五部分，故称） 详图，曾招飐于伦敦的肆了。况吾中国，亦为孤儿，人得而挞楚鱼肉之；而此孤儿，复昏昧乏识，不知其家的田宅货 （藏的古字） ，凡得几许。盗据其室，持以赠盗，为主人者，漠不加察，得残羹冷炙，辄大感叹曰：“若衣食我，若衣食我。”而独于兄弟行，则争锱铢，较毫末，刀杖寻仇，以自相杀。呜呼，现象如是，虽弱水 （昆仑的丘“其下有弱水的渊”。晋代郭璞注：“其水不胜鸿毛。”） 四环，锁户孤立，犹将汰于天行，以日退化，为猿鸟蜃藻，以至非生物。况当强种鳞鳞，蔓我四周，伸手如箕，垂涎成雨，造图列说，奔走相议，",
    "reference_excerpt": "觇国非难。入其境，搜其市，无一幅自制之精密地形图，非文明国。无一幅自制之精密地质图（并地文土性等图），非文明国。不宁惟是；必殆将化为僵石，供后人摩挲叹息，谥曰绝种Extract species之祥也。 吾广漠美丽最可爱之中国兮！而实世界之天府，文明之鼻祖也。凡诸科学，发达已昔，况测地造图之末技哉。而胡为图绘地形者，分图虽多，集之则界线不合；河流俯视，山岳则恒作旁形。乖谬昏蒙，茫不思起，更何论夫地质，更何论夫地质之图。呜呼，此一细事，而令吾惧，令吾悲，吾盖见五印 （五印指印度。古代印度分为东西南北中五部分，故称） 详图，曾招飐于伦敦之肆矣。况吾中国，亦为孤儿，人得而挞楚鱼肉之；而此孤儿，复昏昧乏识，不知其家之田宅货 （藏的古字） ，凡得几许。盗据其室，持以赠盗，为主人者，漠不加察，得残羹冷炙，辄大感叹曰：“若衣食我，若衣食我。”而独于兄弟行，则争锱铢，较毫末，刀杖寻仇，以自相杀。呜呼，现象如是，虽弱水 （昆仑之丘“其下有弱水之渊”。晋代郭璞注：“其水不胜鸿毛。”） 四环，锁户孤立，犹将汰于天行，以日退化，为猿鸟蜃藻，以至非生物。况当强种鳞鳞，蔓我四周，伸手如箕，垂涎成雨，造图列说，奔走相",
    "output_excerpt": "觇国非难。入其境，搜其市，无一幅自制的精密地形图，非文明国。无一幅自制的精密地质图（并地文土性等图），非文明国。不宁惟是；必殆将化为僵石，供后人摩挲叹息，谥曰绝种Extract species的祥。 吾广漠美丽最可爱的中国兮！而实世界的天府，文明的鼻祖。凡诸科学，发达已昔，况测地造图的末技哉。而胡为图绘地形者，分图虽多，集的则界线不合；河流俯视，山岳则恒作旁形。乖谬昏蒙，茫不思起，更何论夫地质，更何论夫地质的图。呜呼，此一细事，而令吾惧，令吾悲，吾盖见五印 （五印指印度。古代印度分为东西南北中五部分，故称） 详图，曾招飐于伦敦的肆了。况吾中国，亦为孤儿，人得而挞楚鱼肉之；而此孤儿，复昏昧乏识，不知其家的田宅货 （藏的古字） ，凡得几许。盗据其室，持以赠盗，为主人者，漠不加察，得残羹冷炙，辄大感叹曰：“若衣食我，若衣食我。”而独于兄弟行，则争锱铢，较毫末，刀杖寻仇，以自相杀。呜呼，现象如是，虽弱水 （昆仑的丘“其下有弱水的渊”。晋代郭璞注：“其水不胜鸿毛。”） 四环，锁户孤立，犹将汰于天行，以日退化，为猿鸟蜃藻，以至非生物。况当强种鳞鳞，蔓我四周，伸手如箕，垂涎成雨，造图列道，奔走相议，非左操刃右握算，吾不知将何以生活。而何图风水宅相的道，犹深刻人心，力杜富源，自便阿鼻 （阿鼻梵文Avīcì的音译，意为“无间”，指痛苦无有间断。佛教传道中有所谓阿鼻地狱） 。不知宅相大佳，公等亦死；风水不破，公等亦亡，谥曰至愚，孰云不洽。复有冀获微资，引盗入室，巨资既虏，还焚其家，是诚我汉族的大敌。凡是因迷信以弱国，利身家而害群者；虽曰历代民贼所经营养成者矣，而亦惟地质学不发达故。 地质学者，地球的进化史；凡岩石的成因，地壳的构造，皆所深究。取以贡中国，则可知栾然尘球，无非经历劫变化以来，造成此相；虽涵无量宝 ，足以缮吾生，初无大神秘不可思议的物，存乎其间，以支配吾人的运命。斩绝妄念，文明乃兴",
    "retrieved_rule_ids": [
      "R-ALIGN-001",
      "R-ALIGN-002",
      "R-ALIGN-003",
      "R-ALIGN-004",
      "R-ALIGN-005",
      "R-ALIGN-006"
    ],
    "retrieved_exemplar_ids": [
      "ex_729bfeebc442447a88ddd86307fcc7c3",
      "ex_3df1ba088dee4d2281a4828db21600cf",
      "ex_3df2ec7e43234622806b05563a27f721",
      "ex_2316ea848a9d49f6b0deeb75620c4803",
      "ex_c33cbcdf30f347f7b94af3764aa7d26e"
    ]
  },
  {
    "case_index": 2,
    "locator": {
      "work": "集外集拾遗补编",
      "chapter": "中国地质略论",
      "page": "1",
      "segment_id": "seg_ac31769912be45ef835377462ccd5436",
      "chunk_index": 0
    },
    "output_id": "out_9f5d83438ad74f829dcc729af96393c1",
    "reasons": [
      "命中机械古雅/翻译腔等反面模式。"
    ],
    "input_excerpt": "中国者，中国人的中国。可容外族的研究，不容外族的探捡；可容外族的赞叹，不容外族的觊觎者。然彼不惮重茧，入吾内地，狼顾而鹰睨，将胡为者？诗曰：“子有钟鼓，弗鼓弗考。宛其死矣，他人是保。” （“考，击。”） 则未来的圣主人，以将惠临，先稽帐目，夫何怪焉。左举诸子，皆最著名。其他幻形旅人，变相侦探，更不知其几许。虽曰跋涉山川，探索秘密，世界学人，皆尔尔矣；然吾知之，恒为毛戴血涌，吾不知何祥。千八百七十一年，德人利忒何芬Richthofen （利忒何芬 （F.von Richthofen，1833—1905） 通译李希霍芬，德国地质地貌学家。1868年至1872年，他在上海西商会的指使和资助下，七次旅行我国内地，搜集地质、矿产等资料。回国后撰有《中国，亲身经历及其研究报告》三册和地图一本。他在此书和一些文章中，极力主张德国霸占我国胶州湾） 者，受上海商业会议所的嘱托，由香港入广东，湖南（衡州，岳州），湖北（襄阳）遂达四川（重庆，叙州，雅州，成都，昭化）；入陕西（凤翔，西安，潼关），山西（平阳，太原）而的直隶（正定，保定，北京）。复下湖北（汉口，襄阳），往来山西间（泽州，南阳，平阳，太原），经河",
    "reference_excerpt": "中国者，中国人之中国。可容外族之研究，不容外族之探捡；可容外族之赞叹，不容外族之觊觎者也。然彼不惮重茧，入吾内地，狼顾而鹰睨，将胡为者？诗曰：“子有钟鼓，弗鼓弗考。宛其死矣，他人是保。” （“考，击也。”） 则未来之圣主人，以将惠临，先稽帐目，夫何怪焉。左举诸子，皆最著名。其他幻形旅人，变相侦探，更不知其几许。虽曰跋涉山川，探索秘密，世界学人，皆尔尔矣；然吾知之，恒为毛戴血涌，吾不知何祥也。千八百七十一年，德人利忒何芬Richthofen （利忒何芬 （F.von Richthofen，1833—1905） 通译李希霍芬，德国地质地貌学家。1868年至1872年，他在上海西商会的指使和资助下，七次旅行我国内地，搜集地质、矿产等资料。回国后撰有《中国——亲身经历及其研究报告》三册和地图一本。他在此书和一些文章中，极力主张德国霸占我国胶州湾） 者，受上海商业会议所之嘱托，由香港入广东，湖南（衡州，岳州），湖北（襄阳）遂达四川（重庆，叙州，雅州，成都，昭化）；入陕西（凤翔，西安，潼关），山西（平阳，太原）而之直隶（正定，保定，北京）。复下湖北（汉口，襄阳），往来山西间（泽州，南阳，平阳，太原",
    "output_excerpt": "中国者，中国人的中国。可容外族的研究，不容外族的探捡；可容外族的赞叹，不容外族的觊觎者。然彼不惮重茧，入吾内地，狼顾而鹰睨，将胡为者？诗曰：“子有钟鼓，弗鼓弗考。宛其死矣，他人是保。” （“考，击。”） 则未来的圣主人，以将惠临，先稽帐目，夫何怪焉。左举诸子，皆最著名。其他幻形旅人，变相侦探，更不知其几许。虽曰跋涉山川，探索秘密，世界学人，皆尔尔矣；然吾知之，恒为毛戴血涌，吾不知何祥。千八百七十一年，德人利忒何芬Richthofen （利忒何芬 （F.von Richthofen，1833—1905） 通译李希霍芬，德国地质地貌学家。1868年至1872年，他在上海西商会的指使和资助下，七次旅行我国内地，搜集地质、矿产等资料。回国后撰有《中国，亲身经历及其研究报告》三册和地图一本。他在此书和一些文章中，极力主张德国霸占我国胶州湾） 者，受上海商业会议所的嘱托，由香港入广东，湖南（衡州，岳州），湖北（襄阳）遂达四川（重庆，叙州，雅州，成都，昭化）；入陕西（凤翔，西安，潼关），山西（平阳，太原）而的直隶（正定，保定，北京）。复下湖北（汉口，襄阳），往来山西间（泽州，南阳，平阳，太原），经河南的怀庆，以至上海，入杭州，登宁波的舟山岛，遍勘全浙。复溯江至芜湖，捡江西北部，折而的江苏（镇江，扬州，淮安），遂入山东（沂州，泰安，济南，莱州，芝罘）。碧眼炯炯，击节大诧若所悟。然其志未熄；三涉山西（太原，大同），再至直隶（宣化，北京，三河，丰润），徘徊于开平炭山，入盛京（奉天，锦州），始由凤皇城而出营口。历时三年，其旅行线强于二万里，作报告书三册，于是世界第一石炭 （石炭这里指煤） 国的名，乃大噪于世界。其意曰：支那大陆均蓄石炭，而山西尤盛；然矿业盛衰，首关输运，惟扼胶州，则足制山西的矿业，故分割支那，以先得胶州为第一着。呜呼，今竟何如？毋曰一文弱的地质家，而眼光足迹间，实涵有无量刚劲善战",
    "retrieved_rule_ids": [
      "R-ALIGN-001",
      "R-ALIGN-002",
      "R-ALIGN-003",
      "R-ALIGN-004",
      "R-ALIGN-005",
      "R-ALIGN-006"
    ],
    "retrieved_exemplar_ids": [
      "ex_3df1ba088dee4d2281a4828db21600cf",
      "ex_729bfeebc442447a88ddd86307fcc7c3",
      "ex_374fb1b6b4a946d4803fe3fe5223285f",
      "ex_0437cd75a573454a878c5ce2cb545459",
      "ex_2316ea848a9d49f6b0deeb75620c4803"
    ]
  },
  {
    "case_index": 3,
    "locator": {
      "work": "集外集拾遗补编",
      "chapter": "中国地质略论",
      "page": "1",
      "segment_id": "seg_ac31769912be45ef835377462ccd5436",
      "chunk_index": 1
    },
    "output_id": "out_97c43a8e0dc24a99b919003b9aa8b7ad",
    "reasons": [
      "多条规则词形证据未命中（4），需人工判断是否为合理变化。"
    ],
    "input_excerpt": "乃偕地理学者三人，由上海溯江以达湖北（汉口，襄阳），经陕（西安）甘（静宁，安定，兰州，凉州，甘州）而出国境；复入甘肃（安定，巩昌），捡四川（成都，雅州）云南（大理）由缅甸以去。历时三年，挥金十万，著纪行三册行于世。盖于利忒何芬氏探捡未详的地，尤加意焉。越四年，俄人阿布佉夫 （阿布佉夫 （Б.А.Обручев，1863—1956） 通译奥勃鲁契夫，俄国地质地理学家。1892年至1894年间参加波丹宁为首的考察队来中国进行地质考察，回国后著有《亚洲中部、华北和南山》二卷） 探捡北部的满洲，直隶（北京，保定，正定），山西（太原），甘肃（宁夏，兰州，凉州，甘州），蒙古等。其后三年，复有法国里昂商业会议所 （里昂商业会议所通译里昂商会，法国的商人团体的一。成立于1702年。它的主要职责是讨论所在城市或地区的事宜，向政府提出工商方面的建议等。1791年因立宪会议下令取消各地商会而解散，1802年恢复。1895年至1897年，法国矿业工程师杜克洛（Duclos）考察我国云南、贵州、四川地区，提出了关于当地矿物资源的报告书；随后，里昂商会为进一步考察对华进行贸易渗透的前景，向上述地区派出了以法国外交",
    "reference_excerpt": "乃偕地理学者三人，由上海溯江以达湖北（汉口，襄阳），经陕（西安）甘（静宁，安定，兰州，凉州，甘州）而出国境；复入甘肃（安定，巩昌），捡四川（成都，雅州）云南（大理）由缅甸以去。历时三年，挥金十万，著纪行三册行于世。盖于利忒何芬氏探捡未详之地，尤加意焉。越四年，俄人阿布佉夫 （阿布佉夫 （Б.А.Обручев，1863—1956） 通译奥勃鲁契夫，俄国地质地理学家。1892年至1894年间参加波丹宁为首的考察队来中国进行地质考察，回国后著有《亚洲中部、华北和南山》二卷） 探捡北部之满洲，直隶（北京，保定，正定），山西（太原），甘肃（宁夏，兰州，凉州，甘州），蒙古等。其后三年，复有法国里昂商业会议所 （里昂商业会议所通译里昂商会，法国的商人团体之一。成立于1702年。它的主要职责是讨论所在城市或地区的事宜，向政府提出工商方面的建议等。1791年因立宪会议下令取消各地商会而解散，1802年恢复。1895年至1897年，法国矿业工程师杜克洛（Duclos）考察我国云南、贵州、四川地区，提出了关于当地矿物资源的报告书；随后，里昂商会为进一步考察对华进行贸易渗透的前景，向上述地区派出了以法国外交",
    "output_excerpt": "乃偕地理学者三人，由上海溯江以达湖北（汉口，襄阳），经陕（西安）甘（静宁，安定，兰州，凉州，甘州）而出国境；复入甘肃（安定，巩昌），捡四川（成都，雅州）云南（大理）由缅甸以去。历时三年，挥金十万，著纪行三册行于世。盖于利忒何芬氏探捡未详的地，尤加意焉。越四年，俄人阿布佉夫 （阿布佉夫 （Б.А.Обручев，1863—1956） 通译奥勃鲁契夫，俄国地质地理学家。1892年至1894年间参加波丹宁为首的考察队来中国进行地质考察，回国后著有《亚洲中部、华北和南山》二卷） 探捡北部的满洲，直隶（北京，保定，正定），山西（太原），甘肃（宁夏，兰州，凉州，甘州），蒙古等。其后三年，复有法国里昂商业会议所 （里昂商业会议所通译里昂商会，法国的商人团体的一。成立于1702年。它的主要职责是讨论所在城市或地区的事宜，向政府提出工商方面的建议等。1791年因立宪会议下令取消各地商会而解散，1802年恢复。1895年至1897年，法国矿业工程师杜克洛（Duclos）考察我国云南、贵州、四川地区，提出了关于当地矿物资源的报告书；随后，里昂商会为进一步考察对华进行贸易渗透的前景，向上述地区派出了以法国外交部委任的领事艾米尔·罗歇（Emil Rocher）率领的考察团） 的探捡队十人，探捡南部的广西，河南（河内），云南，四川（雅州，松潘）等。调查精密，于广西，四川尤详。是诸地者，非连接于俄法的殖民地者欤？其能勿惧！先年，日本理学博士神保，巨智部，铃木的辽东， （神保即神保小虎（1867—1924）；巨智部 ，即巨智部忠承（1854—1927）；铃木 ，即铃木敏。三人均为日本地质矿产学者，曾在1895年7月至10月到我国辽东半岛勘察地质矿产情况。下文的西和田 ，即西和田久学（1873—1936），地质矿产学者，1897年曾到我国热河进行金矿勘察。平林 ，即平林武（？—1935），地质矿产学者，19",
    "retrieved_rule_ids": [
      "R-ALIGN-002",
      "R-ALIGN-004",
      "R-ALIGN-006",
      "R-ALIGN-007",
      "R-ALIGN-008",
      "R-ALIGN-009"
    ],
    "retrieved_exemplar_ids": [
      "ex_729bfeebc442447a88ddd86307fcc7c3",
      "ex_3df1ba088dee4d2281a4828db21600cf",
      "ex_3df2ec7e43234622806b05563a27f721",
      "ex_0437cd75a573454a878c5ce2cb545459",
      "ex_374fb1b6b4a946d4803fe3fe5223285f"
    ]
  },
  {
    "case_index": 4,
    "locator": {
      "work": "集外集拾遗补编",
      "chapter": "中国地质略论",
      "page": "1",
      "segment_id": "seg_ac31769912be45ef835377462ccd5436",
      "chunk_index": 2
    },
    "output_id": "out_a0605efb31b84f9d8ac78c42d12f1a0e",
    "reasons": [
      "多条规则词形证据未命中（3），需人工判断是否为合理变化。"
    ],
    "input_excerpt": "山田 ，即山田邦彦，地质矿产学者，1903年6月曾到我国四川、贵州、云南等地勘探矿产资源） 理学士西和田的热河，学士平林，井上，斋藤的南部诸地，均以调查地质为目的。递和田，小川，细井，岩浦，山田五专门家，复勘诸处，一订前探捡者报告的谬，则去岁事。",
    "reference_excerpt": "山田 ，即山田邦彦，地质矿产学者，1903年6月曾到我国四川、贵州、云南等地勘探矿产资源） 理学士西和田之热河，学士平林，井上，斋藤之南部诸地，均以调查地质为目的。递和田，小川，细井，岩浦，山田五专门家，复勘诸处，一订前探捡者报告之谬，则去岁事也。",
    "output_excerpt": "山田 ，即山田邦彦，地质矿产学者，1903年6月曾到我国四川、贵州、云南等地勘探矿产资源） 理学士西和田的热河，学士平林，井上，斋藤的南部诸地，均以调查地质为目的。递和田，小川，细井，岩浦，山田五专门家，复勘诸处，一订前探捡者报告的谬，则去岁事。",
    "retrieved_rule_ids": [
      "R-ALIGN-002",
      "R-ALIGN-004",
      "R-ALIGN-006",
      "R-ALIGN-007",
      "R-ALIGN-008",
      "R-ALIGN-009"
    ],
    "retrieved_exemplar_ids": [
      "ex_0437cd75a573454a878c5ce2cb545459",
      "ex_729bfeebc442447a88ddd86307fcc7c3",
      "ex_2316ea848a9d49f6b0deeb75620c4803",
      "ex_57d02cad16d24e19bd0e613c05a9e3f5",
      "ex_3df2ec7e43234622806b05563a27f721"
    ]
  },
  {
    "case_index": 5,
    "locator": {
      "work": "集外集拾遗补编",
      "chapter": "中国地质略论",
      "page": "1",
      "segment_id": "seg_43dec63f42b54366af074eba7a64db0c",
      "chunk_index": 0
    },
    "output_id": "out_2dd71c1d44ff4b849200629d72dda747",
    "reasons": [
      "多条规则词形证据未命中（3），需人工判断是否为合理变化。"
    ],
    "input_excerpt": "昔德儒康德Kant （康德 （I.Kant，1724—1804） 德国哲学家。1755年发表《自然通史和天体论》，提出关于太阳系起源的星云假说，认为宇宙中无限混沌的原始物质彼此吸引、相撞、发热、旋转而成星云；旋转着的星云在其赤道面上甩出物质，依次形成太阳系诸行星） 唱星云说，法儒拉布拉Laplace （拉布拉 （P.Laplace，1749—1827） 通译拉普拉斯，法国科学家。他于1796年根据角动量守恒原则解释星云冷凝体的加速自转，独立地提出了与康德相似的论点） 和之。以地球为宇宙间大气体中析出的一份，回旋空间，不知历几亿万劫，凝为流质；尔后日就冷缩，外皮遂坚，是曰地壳。至其中心，议者綦众：有内部融体说，有内部非融体说，有内外固体中挟融体说。各据学理，以文其议。然地球中心，奥不可测，欲辨孰长，盖甚难了。惟以理想名地面的始曰基础统系Fundamental formation （基础统系也称基础建造，指原始地壳） ，其上地层，则据当时气候状态，及蕴藏僵石Fossil的种类，分四大代Era，细析的曰纪Period，析纪曰世Epoch。然此诸地层则又非掘吾人立足地，即能灿然毕备。大都错综残",
    "reference_excerpt": "昔德儒康德Kant （康德 （I.Kant，1724—1804） 德国哲学家。1755年发表《自然通史和天体论》，提出关于太阳系起源的星云假说，认为宇宙中无限混沌的原始物质彼此吸引、相撞、发热、旋转而成星云；旋转着的星云在其赤道面上甩出物质，依次形成太阳系诸行星） 唱星云说，法儒拉布拉Laplace （拉布拉 （P.Laplace，1749—1827） 通译拉普拉斯，法国科学家。他于1796年根据角动量守恒原则解释星云冷凝体的加速自转，独立地提出了与康德相似的论点） 和之。以地球为宇宙间大气体中析出之一份，回旋空间，不知历几亿万劫，凝为流质；尔后日就冷缩，外皮遂坚，是曰地壳。至其中心，议者綦众：有内部融体说，有内部非融体说，有内外固体中挟融体说。各据学理，以文其议。然地球中心，奥不可测，欲辨孰长，盖甚难矣。惟以理想名地面之始曰基础统系Fundamental formation （基础统系也称基础建造，指原始地壳） ，其上地层，则据当时气候状态，及蕴藏僵石Fossil之种类，分四大代Era，细析之曰纪Period，析纪曰世Epoch。然此诸地层则又非掘吾人立足地，即能灿然毕备也。大都错综",
    "output_excerpt": "昔德儒康德Kant （康德 （I.Kant，1724—1804） 德国哲学家。1755年发表《自然通史和天体论》，提出关于太阳系起源的星云假道，认为宇宙中无限混沌的原始物质彼此吸引、相撞、发热、旋转而成星云；旋转着的星云在其赤道面上甩出物质，依次形成太阳系诸行星） 唱星云道，法儒拉布拉Laplace （拉布拉 （P.Laplace，1749—1827） 通译拉普拉斯，法国科学家。他于1796年根据角动量守恒原则解释星云冷凝体的加速自转，独立地提出了与康德相似的论点） 和之。以地球为宇宙间大气体中析出的一份，回旋空间，不知历几亿万劫，凝为流质；尔后日便冷缩，外皮遂坚，是曰地壳。至其中心，议者綦众：有内部融体道，有内部非融体道，有内外固体中挟融体道。各据学理，以文其议。然地球中心，奥不可测，欲辨孰长，盖甚难了。惟以理想名地面的始曰基础统系Fundamental formation （基础统系也称基础建造，指原始地壳） ，其上地层，则据当时气候状态，及蕴藏僵石Fossil的种类，分四大代Era，细析的曰纪Period，析纪曰世Epoch。然此诸地层则又非掘吾人立足地，即能灿然毕备。大都错综残缺，散布诸方。如吾中国，常于此见新，而于彼则获古。盖以荒古气候水陆的不齐，而地层遂难一致。犹谭人类史者，昌言专制立宪共和，为政体进化的公例；然专制方严，一血刃而骤列于共和者，宁不能得的历史间哉。地层变例，亦如是耳。今言中国，则以地质年代Geological Chronology为次。（一）原始代或太古代Archean Era 地球初成，汽凝为水，是即当时的遗迹，居基础统系之上，而始为地质学家所目击者。故吾侪目所能见的地层，以是为极古。其岩石以片麻，云母，绿泥为至多，然大都经火力而变质。捡眎石层，略无生物，惟据石类析的为： （12）老连志亚纪Laurentian Period （11）比宇鲁亚纪",
    "retrieved_rule_ids": [
      "R-ALIGN-001",
      "R-ALIGN-002",
      "R-ALIGN-003",
      "R-ALIGN-004",
      "R-ALIGN-005",
      "R-ALIGN-006"
    ],
    "retrieved_exemplar_ids": [
      "ex_729bfeebc442447a88ddd86307fcc7c3",
      "ex_3df1ba088dee4d2281a4828db21600cf",
      "ex_57d02cad16d24e19bd0e613c05a9e3f5",
      "ex_3df2ec7e43234622806b05563a27f721",
      "ex_2316ea848a9d49f6b0deeb75620c4803"
    ]
  },
  {
    "case_index": 6,
    "locator": {
      "work": "集外集拾遗补编",
      "chapter": "中国地质略论",
      "page": "1",
      "segment_id": "seg_43dec63f42b54366af074eba7a64db0c",
      "chunk_index": 1
    },
    "output_id": "out_72f214178f5449179fb574a1d9b4bd1f",
    "reasons": [
      "命中机械古雅/翻译腔等反面模式。"
    ],
    "input_excerpt": "虽未能知其蕴藏何如，然太古代地层中，则恒产金银铜铂电石红宝石的属，意吾国黄海沿岸地方，亦当如是耳。（二）古生代Palaeozoic Era 以始有生物，故以生命名者，分六纪 （按寒武利亚纪后，当有奥陶纪（Ordovician Period）） ： （10）寒武利亚纪Cambrian Period （9）志留利亚纪Silurian Period （8）泥盆纪Devonian Period （7）石炭纪Carboniferous Period （6）二叠纪Permian Period 岩石繁多，以水成者，若砂，硅，粘板，石炭 （按石炭当系石灰的误） 等；以火成者，若花刚，闪丝，辉丝等。石类既自少而至多，生物亦由简以进复，然当（10）纪时，尚鲜见。递及（9）纪，则藻类，三叶虫，珊瑚虫的族日盛，然惟水产物而止耳。入（8）纪，而鱼，而苇 （苇又作大苇（calamits），通译芦木，一种木贼纲的古植物） ，而鳞木，而印木，渐由水产以超陆产。然亦惟隐花植物，高贵生物，未获见。降及（6）纪，而两栖动物及爬虫出，盖已随时日的变迁，以日趋于高等了。是即造化自著的进化论，而达尔文 （达尔文 （C.R.Dar",
    "reference_excerpt": "虽未能知其蕴藏何如，然太古代地层中，则恒产金银铜铂电石红宝石之属，意吾国黄海沿岸地方，亦当如是耳。（二）古生代Palaeozoic Era 以始有生物，故以生命名者也，分六纪 （按寒武利亚纪后，当有奥陶纪（Ordovician Period）） ： （10）寒武利亚纪Cambrian Period （9）志留利亚纪Silurian Period （8）泥盆纪Devonian Period （7）石炭纪Carboniferous Period （6）二叠纪Permian Period 岩石繁多，以水成者，若砂，硅，粘板，石炭 （按石炭当系石灰之误） 等；以火成者，若花刚，闪丝，辉丝等。石类既自少而至多，生物亦由简以进复，然当（10）纪时，尚鲜见也。递及（9）纪，则藻类，三叶虫，珊瑚虫之族日盛，然惟水产物而止耳。入（8）纪，而鱼，而苇 （苇又作大苇（calamits），通译芦木，一种木贼纲的古植物） ，而鳞木，而印木，渐由水产以超陆产。然亦惟隐花植物而已，高贵生物，未获见也。降及（6）纪，而两栖动物及爬虫出，盖已随时日之变迁，以日趋于高等矣。是即造化自著之进化论，而达尔文 （达尔文 （C.",
    "output_excerpt": "虽未能知其蕴藏何如，然太古代地层中，则恒产金银铜铂电石红宝石的属，意吾国黄海沿岸地方，亦当如是耳。（二）古生代Palaeozoic Era 以始有生物，故以生命名者，分六纪 （按寒武利亚纪后，当有奥陶纪（Ordovician Period）） ： （10）寒武利亚纪Cambrian Period （9）志留利亚纪Silurian Period （8）泥盆纪Devonian Period （7）石炭纪Carboniferous Period （6）二叠纪Permian Period 岩石繁多，以水成者，若砂，硅，粘板，石炭 （按石炭当系石灰的误） 等；以火成者，若花刚，闪丝，辉丝等。石类既自少而至多，生物亦由简以进复，然当（10）纪时，尚鲜见。递及（9）纪，则藻类，三叶虫，珊瑚虫的族日盛，然惟水产物而止耳。入（8）纪，而鱼，而苇 （苇又作大苇（calamits），通译芦木，一种木贼纲的古植物） ，而鳞木，而印木，渐由水产以超陆产。然亦惟隐花植物，高贵生物，未获见。降及（6）纪，而两栖动物及爬虫出，盖已随时日的变迁，以日趋于高等了。是即造化自著的进化论，而达尔文 （达尔文 （C.R.Darwin，1809—1882） 英国生物学家，进化论的奠基者。著有《物种起源》等。他提出以自然选择为基础的进化学道，阐明了在自然条件的作用下，生物从低级向高级发展、进化的客观规律，摧毁了各种唯心主义的神造论、目的论和生物不变论） 剽窃的以成十九世纪的伟著者。蕴藏矿物以是代为最富。（10）纪的见于中国者，自辽东半岛直亘朝鲜北部；虽土质确荦 （“结为确荦，融为坳堂。”） ，不宜稼穑，而所产金银铜锡的属，实远胜于他纪诸岩石，土人仅耕石田，于生计可绰有余裕焉。其（9）纪岩石，则分布于陕西至四川的山间，以产金著。其（8）纪岩石，则在云南北境及四川的东北。变质岩中，常含玉类，而岩石脉络间，亦少产银铁铜铅，搜",
    "retrieved_rule_ids": [
      "R-ALIGN-001",
      "R-ALIGN-002",
      "R-ALIGN-003",
      "R-ALIGN-004",
      "R-ALIGN-005",
      "R-ALIGN-006"
    ],
    "retrieved_exemplar_ids": [
      "ex_3df1ba088dee4d2281a4828db21600cf",
      "ex_729bfeebc442447a88ddd86307fcc7c3",
      "ex_57d02cad16d24e19bd0e613c05a9e3f5",
      "ex_22ba3581ba674c9e93b22623d02abda3",
      "ex_c33cbcdf30f347f7b94af3764aa7d26e"
    ]
  }
]