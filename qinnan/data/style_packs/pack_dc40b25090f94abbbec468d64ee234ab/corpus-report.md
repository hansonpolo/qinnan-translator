# 语料报告与数据隔离

## 总览
- total_files: 17
- total_raw_chars: 
- valid_chars: 1471456
- work_count: 17
- ocr_anomaly_ratio: 0.0
- excluded_segment_count: 1685

## 数据划分
{
  "strategy": "work",
  "ratios_requested": {
    "train": 0.72,
    "val": 0.14,
    "test": 0.14
  },
  "unit_counts": {
    "train": 13,
    "val": 2,
    "test": 2
  },
  "segment_counts": {
    "train": 706,
    "val": 95,
    "test": 333,
    "excluded": 1685
  },
  "char_counts": {
    "train": 891938,
    "val": 158853,
    "test": 173424
  },
  "limitations": []
}

## 泄漏检查
{
  "checked_segments": 1134,
  "exact_violation_count": 0,
  "near_violation_count": 2,
  "status": "mitigated",
  "note": "检查基于归一化字符指纹与 8-gram 重叠；无法保证发现所有改写级泄漏，人工抽查仍有必要。",
  "checked_at": "2026-11-20T12:35:51+00:00",
  "mitigation": {
    "quarantined_segment_ids": [
      "jseg_783bd7b0f83a408f83d5c19eafd62d9c"
    ],
    "recheck_status": "pass",
    "remaining_exact": 0,
    "remaining_near": 0,
    "note": "已将跨集重复中的训练/验证副本隔离；最终测试副本保留。若验证集与测试集重叠，应另备独立测试集。"
  }
}

### 近重复
[
  {
    "segment_ids": [
      "jseg_783bd7b0f83a408f83d5c19eafd62d9c",
      "jseg_c7885b970113498d8c354c8434c32a6d"
    ],
    "splits": [
      "train",
      "test"
    ],
    "jaccard": 0.447,
    "overlap_coefficient": 0.638,
    "severity": "blocking",
    "left_locator": {
      "work_title": "集外集拾遗",
      "chapter": "附录",
      "page_start": 0,
      "page_end": 0
    },
    "right_locator": {
      "work_title": "集外集拾遗补编",
      "chapter": "附录一",
      "page_start": 0,
      "page_end": 0
    },
    "message": "跨训练/验证/测试集检测到高度近重复段落。"
  },
  {
    "segment_ids": [
      "jseg_22fd8c92346940d2aca36add99e833e0",
      "jseg_783bd7b0f83a408f83d5c19eafd62d9c"
    ],
    "splits": [
      "test",
      "train"
    ],
    "jaccard": 0.25,
    "overlap_coefficient": 0.687,
    "severity": "blocking",
    "left_locator": {
      "work_title": "集外集拾遗补编",
      "chapter": "附录一",
      "page_start": 0,
      "page_end": 0
    },
    "right_locator": {
      "work_title": "集外集拾遗",
      "chapter": "附录",
      "page_start": 0,
      "page_end": 0
    },
    "message": "跨训练/验证/测试集检测到高度近重复段落。"
  }
]

## 文件清单
| 文件 | 类型 | 页数 | SHA256 | 状态 | 重复于 |

| --- | --- | --- | --- | --- | --- |

| 1_且介亭杂文.md | markdown | 1 | 23b060780939c99eb1a2a6474a4e9e7dfea2ecbee8b244610ff454f9e97ba852 | ready |  |
| 2_华盖集.md | markdown | 1 | 12f1fe8175513fbb0cfcebd13b200219de2764d2d6dee0c40dd4f3b43aa64986 | ready |  |
| 4_集外集拾遗补编.md | markdown | 1 | 54d6a43e1c77fa6b1d03a9fb59f70a00cfa0397ab57957eab59f85c75f496cc9 | ready |  |
| 5_集外集拾遗.md | markdown | 1 | db470d12e33472033c24b00ac2d0cf65e3d882f1fd813228e44f9b331e8e3b3a | ready |  |
| 6_三闲集.md | markdown | 1 | 9f83e3548a0e55ede560368a68e5130c750dcc4c365e61e1047f86bb6c95baa6 | ready |  |
| 7_伪自由书.md | markdown | 1 | 9814c9cb58e50d06b20c831b88f98f87cf334e22c106b107a9e40fd6f15e60e7 | ready |  |
| 8_热风.md | markdown | 1 | d316e7090c3d02f85ef2868e4529de4e7e5ef635d3f07d1b8f8dd29535a99135 | ready |  |
| 10_集外集.md | markdown | 1 | 648fdac2b4a0eefb98626305826d534ce4641e8245aa7467d2c3fd756d7b6424 | ready |  |
| 12_二心集.md | markdown | 1 | f60b2c74efeb3f3cf22fdf3aa22e5e9ca4f2625972c6dda17dc13d03c3d9decc | ready |  |
| 13_且介亭杂文末编.md | markdown | 1 | 72bed74d98daa84f6785957423ee60832bb810537eee99190550ebb69bef2a98 | ready |  |
| 14_南腔北调集.md | markdown | 1 | cd5771a835969f9b5bc7acc3b0449043023fa4224df843c160186e329b751282 | ready |  |
| 15_准风月谈.md | markdown | 1 | ec9860f609eb840a455a9f913a98a3ca0b2df1d0e9de9d1c92324bd02260d0f6 | ready |  |
| 17_且介亭杂文二集.md | markdown | 1 | b028712f8e11596d1df18ba3774034046294168b1a08463dedb8fbeab13b59f3 | ready |  |
| 18_华盖集续编.md | markdown | 1 | 77fd2bcfe4fc8d8897d359df1a03a57172c07cafbbe1a61f8e0943c62f743224 | ready |  |
| 19_花边文学.md | markdown | 1 | 488f2f9c60057d6d1afb4bc89e34ec547c58433fcfaed5bcab00438754e8a010 | ready |  |
| 21_坟.md | markdown | 1 | e7ce7da7eba6917cfa0a6d4b7cd7237f87e6b8f22fde3fcba5501e6aa03d1a97 | ready |  |
| 23_而已集.md | markdown | 1 | 09894325d1c03ca8994c4bb064367c68e9cc548c001a8f0b0671c5672ee7987b | ready |  |


## 排除内容与理由
| 作品 | 章节 | 页 | 分类 | 理由 |

| --- | --- | --- | --- | --- |

| 南腔北调集 | 南腔北调集 | 1 | heading | 标题/目录行 |
| 南腔北调集 | 题记 | 1 | heading | 标题/目录行 |
| 南腔北调集 | 题记 | 1 | preface_letter | 作家序跋、例言或书信等辅助文本 |
| 南腔北调集 | 题记 | 1 | preface_letter | 作家序跋、例言或书信等辅助文本 |
| 南腔北调集 | “非所计也” | 1 | heading | 标题/目录行 |
| 南腔北调集 | “非所计也” | 1 | editorial_note | 段落以注释/编号标记开头 |
| 南腔北调集 | 林克多《苏联闻见录》序 | 1 | heading | 标题/目录行 |
| 南腔北调集 | 林克多《苏联闻见录》序 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 南腔北调集 | 林克多《苏联闻见录》序 | 1 | preface_letter | 作家序跋、例言或书信等辅助文本 |
| 南腔北调集 | 我们不再受骗了 | 1 | heading | 标题/目录行 |
| 南腔北调集 | 我们不再受骗了 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 南腔北调集 | 《竖琴》前记 | 1 | heading | 标题/目录行 |
| 南腔北调集 | 《竖琴》前记 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 南腔北调集 | 论“第三种人” | 1 | heading | 标题/目录行 |
| 南腔北调集 | 论“第三种人” | 1 | editorial_note | 段落以注释/编号标记开头 |
| 南腔北调集 | “连环图画”辩护 | 1 | heading | 标题/目录行 |
| 南腔北调集 | “连环图画”辩护 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 南腔北调集 | 辱骂和恐吓决不是战斗 | 1 | heading | 标题/目录行 |
| 南腔北调集 | 辱骂和恐吓决不是战斗 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 南腔北调集 | 《自选集》自序 | 1 | heading | 标题/目录行 |
| 南腔北调集 | 《自选集》自序 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 南腔北调集 | 《自选集》自序 | 1 | preface_letter | 作家序跋、例言或书信等辅助文本 |
| 南腔北调集 | 祝中俄文字之交 | 1 | heading | 标题/目录行 |
| 南腔北调集 | 祝中俄文字之交 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 南腔北调集 | 祝中俄文字之交 | 1 | unknown | 文本过短或缺少完整句式，类型不确定 |
| 南腔北调集 | 听说梦 | 1 | heading | 标题/目录行 |
| 南腔北调集 | 听说梦 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 南腔北调集 | 论“赴难”和“逃难” | 1 | heading | 标题/目录行 |
| 南腔北调集 | 论“赴难”和“逃难” | 1 | editorial_note | 段落以注释/编号标记开头 |
| 南腔北调集 | 学生和玉佛 | 1 | heading | 标题/目录行 |
| 南腔北调集 | 学生和玉佛 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 南腔北调集 | 为了忘却的记念 | 1 | heading | 标题/目录行 |
| 南腔北调集 | 为了忘却的记念 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 南腔北调集 | 谁的矛盾 | 1 | heading | 标题/目录行 |
| 南腔北调集 | 谁的矛盾 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 南腔北调集 | 看萧和“看萧的人们”记 | 1 | heading | 标题/目录行 |
| 南腔北调集 | 看萧和“看萧的人们”记 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 南腔北调集 | 《萧伯纳在上海》序 | 1 | heading | 标题/目录行 |
| 南腔北调集 | 《萧伯纳在上海》序 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 南腔北调集 | 《萧伯纳在上海》序 | 1 | preface_letter | 作家序跋、例言或书信等辅助文本 |
| 南腔北调集 | 由中国女人的脚，推定中国人之非中庸，又由此推定孔夫子有胃病 | 1 | heading | 标题/目录行 |
| 南腔北调集 | 由中国女人的脚，推定中国人之非中庸，又由此推定孔夫子有胃病 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 南腔北调集 | 由中国女人的脚，推定中国人之非中庸，又由此推定孔夫子有胃病 | 1 | ocr_damaged | 含 OCR 缺字框或模糊/不可辨注记；需人工校订后再纳入核心风格样本 |
| 南腔北调集 | 我怎么做起小说来 | 1 | heading | 标题/目录行 |
| 南腔北调集 | 我怎么做起小说来 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 南腔北调集 | 关于女人 | 1 | heading | 标题/目录行 |
| 南腔北调集 | 关于女人 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 南腔北调集 | 真假堂吉诃德 | 1 | heading | 标题/目录行 |
| 南腔北调集 | 真假堂吉诃德 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 南腔北调集 | 《守常全集》题记 | 1 | heading | 标题/目录行 |
| 南腔北调集 | 《守常全集》题记 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 南腔北调集 | 《守常全集》题记 | 1 | preface_letter | 作家序跋、例言或书信等辅助文本 |
| 南腔北调集 | 《守常全集》题记 | 1 | preface_letter | 作家序跋、例言或书信等辅助文本 |
| 南腔北调集 | 《守常全集》题记 | 1 | preface_letter | 作家序跋、例言或书信等辅助文本 |
| 南腔北调集 | 《守常全集》题记 | 1 | preface_letter | 作家序跋、例言或书信等辅助文本 |
| 南腔北调集 | 《守常全集》题记 | 1 | preface_letter | 作家序跋、例言或书信等辅助文本 |
| 南腔北调集 | 谈金圣叹 | 1 | heading | 标题/目录行 |
| 南腔北调集 | 谈金圣叹 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 南腔北调集 | 又论“第三种人” | 1 | heading | 标题/目录行 |
| 南腔北调集 | 又论“第三种人” | 1 | editorial_note | 段落以注释/编号标记开头 |
| 南腔北调集 | “蜜蜂”与“蜜” | 1 | heading | 标题/目录行 |
| 南腔北调集 | “蜜蜂”与“蜜” | 1 | editorial_note | 段落以注释/编号标记开头 |
| 南腔北调集 | 经验 | 1 | heading | 标题/目录行 |
| 南腔北调集 | 经验 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 南腔北调集 | 谚语 | 1 | heading | 标题/目录行 |
| 南腔北调集 | 谚语 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 南腔北调集 | 大家降一级试试看 | 1 | heading | 标题/目录行 |
| 南腔北调集 | 大家降一级试试看 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 南腔北调集 | 给文学社信 | 1 | heading | 标题/目录行 |
| 南腔北调集 | 给文学社信 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 南腔北调集 | 关于翻译 | 1 | heading | 标题/目录行 |
| 南腔北调集 | 关于翻译 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 南腔北调集 | 《一个人的受难》序 | 1 | heading | 标题/目录行 |
| 南腔北调集 | 《一个人的受难》序 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 南腔北调集 | 《一个人的受难》序 | 1 | preface_letter | 作家序跋、例言或书信等辅助文本 |
| 南腔北调集 | 祝《涛声》 | 1 | heading | 标题/目录行 |
| 南腔北调集 | 祝《涛声》 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 南腔北调集 | 上海的少女 | 1 | heading | 标题/目录行 |
| 南腔北调集 | 上海的少女 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 南腔北调集 | 上海的儿童 | 1 | heading | 标题/目录行 |
| 南腔北调集 | 上海的儿童 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 南腔北调集 | “论语一年” | 1 | heading | 标题/目录行 |
| 南腔北调集 | “论语一年” | 1 | editorial_note | 段落以注释/编号标记开头 |
| 南腔北调集 | 小品文的危机 | 1 | heading | 标题/目录行 |
| 南腔北调集 | 小品文的危机 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 南腔北调集 | 九一八 | 1 | heading | 标题/目录行 |
| 南腔北调集 | 九一八 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 南腔北调集 | 偶成 | 1 | heading | 标题/目录行 |
| 南腔北调集 | 偶成 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 南腔北调集 | 漫与 | 1 | heading | 标题/目录行 |
| 南腔北调集 | 漫与 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 南腔北调集 | 世故三昧 | 1 | heading | 标题/目录行 |
| 南腔北调集 | 世故三昧 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 南腔北调集 | 谣言世家 | 1 | heading | 标题/目录行 |
| 南腔北调集 | 谣言世家 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 南腔北调集 | 关于妇女解放 | 1 | heading | 标题/目录行 |
| 南腔北调集 | 关于妇女解放 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 南腔北调集 | 论翻印木刻 | 1 | heading | 标题/目录行 |
| 南腔北调集 | 论翻印木刻 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 南腔北调集 | 《木刻创作法》序 | 1 | heading | 标题/目录行 |
| 南腔北调集 | 《木刻创作法》序 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 南腔北调集 | 《木刻创作法》序 | 1 | preface_letter | 作家序跋、例言或书信等辅助文本 |
| 南腔北调集 | 作文秘诀 | 1 | heading | 标题/目录行 |
| 南腔北调集 | 作文秘诀 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 且介亭杂文末编 | 且介亭杂文末编 | 1 | heading | 标题/目录行 |
| 且介亭杂文末编 | 《凯绥·珂勒惠支版画选集》序目 | 1 | heading | 标题/目录行 |
| 且介亭杂文末编 | 《凯绥·珂勒惠支版画选集》序目 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 且介亭杂文末编 | 《凯绥·珂勒惠支版画选集》序目 | 1 | preface_letter | 作家序跋、例言或书信等辅助文本 |
| 且介亭杂文末编 | 记苏联版画展览会 | 1 | heading | 标题/目录行 |
| 且介亭杂文末编 | 记苏联版画展览会 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 且介亭杂文末编 | 我要骗人 | 1 | heading | 标题/目录行 |
| 且介亭杂文末编 | 我要骗人 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 且介亭杂文末编 | 《译文》复刊词 | 1 | heading | 标题/目录行 |
| 且介亭杂文末编 | 《译文》复刊词 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 且介亭杂文末编 | 白莽作《孩儿塔》序 | 1 | heading | 标题/目录行 |
| 且介亭杂文末编 | 白莽作《孩儿塔》序 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 且介亭杂文末编 | 白莽作《孩儿塔》序 | 1 | preface_letter | 作家序跋、例言或书信等辅助文本 |
| 且介亭杂文末编 | 续记 | 1 | heading | 标题/目录行 |
| 且介亭杂文末编 | 续记 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 且介亭杂文末编 | 写于深夜里 | 1 | heading | 标题/目录行 |
| 且介亭杂文末编 | 写于深夜里 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 且介亭杂文末编 | 三月的租界 | 1 | heading | 标题/目录行 |
| 且介亭杂文末编 | 三月的租界 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 且介亭杂文末编 | 《出关》的“关” | 1 | heading | 标题/目录行 |
| 且介亭杂文末编 | 《出关》的“关” | 1 | editorial_note | 段落以注释/编号标记开头 |
| 且介亭杂文末编 | 《呐喊》捷克译本序言 | 1 | heading | 标题/目录行 |
| 且介亭杂文末编 | 《呐喊》捷克译本序言 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 且介亭杂文末编 | 《呐喊》捷克译本序言 | 1 | preface_letter | 作家序跋、例言或书信等辅助文本 |
| 且介亭杂文末编 | 答徐懋庸并关于抗日统一战线问题 | 1 | heading | 标题/目录行 |
| 且介亭杂文末编 | 答徐懋庸并关于抗日统一战线问题 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 且介亭杂文末编 | 关于太炎先生二三事 | 1 | heading | 标题/目录行 |
| 且介亭杂文末编 | 关于太炎先生二三事 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 且介亭杂文末编 | 关于太炎先生二三事 | 1 | ocr_damaged | 含 OCR 缺字框或模糊/不可辨注记；需人工校订后再纳入核心风格样本 |
| 且介亭杂文末编 | 曹靖华译《苏联作家七人集》序 | 1 | heading | 标题/目录行 |
| 且介亭杂文末编 | 曹靖华译《苏联作家七人集》序 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 且介亭杂文末编 | 曹靖华译《苏联作家七人集》序 | 1 | preface_letter | 作家序跋、例言或书信等辅助文本 |
| 且介亭杂文末编 | 因太炎先生而想起的二三事 | 1 | heading | 标题/目录行 |
| 且介亭杂文末编 | 因太炎先生而想起的二三事 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 且介亭杂文末编 | 因太炎先生而想起的二三事 | 1 | unknown | 文本过短或缺少完整句式，类型不确定 |
| 且介亭杂文末编 | 大小奇迹 | 1 | heading | 标题/目录行 |
| 且介亭杂文末编 | 大小奇迹 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 且介亭杂文末编 | 难答的问题 | 1 | heading | 标题/目录行 |
| 且介亭杂文末编 | 难答的问题 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 且介亭杂文末编 | 登错的文章 | 1 | heading | 标题/目录行 |
| 且介亭杂文末编 | 登错的文章 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 且介亭杂文末编 | 《海上述林》上卷序言 | 1 | heading | 标题/目录行 |
| 且介亭杂文末编 | 《海上述林》上卷序言 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 且介亭杂文末编 | 《海上述林》上卷序言 | 1 | preface_letter | 作家序跋、例言或书信等辅助文本 |
| 且介亭杂文末编 | 我的第一个师父 | 1 | heading | 标题/目录行 |
| 且介亭杂文末编 | 我的第一个师父 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 且介亭杂文末编 | 《海上述林》下卷序言 | 1 | heading | 标题/目录行 |
| 且介亭杂文末编 | 《海上述林》下卷序言 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 且介亭杂文末编 | 《海上述林》下卷序言 | 1 | preface_letter | 作家序跋、例言或书信等辅助文本 |
| 且介亭杂文末编 | 答托洛斯基派的信 | 1 | heading | 标题/目录行 |
| 且介亭杂文末编 | 答托洛斯基派的信 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 且介亭杂文末编 | 论现在我们的文学运动 | 1 | heading | 标题/目录行 |
| 且介亭杂文末编 | 论现在我们的文学运动 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 且介亭杂文末编 | 《苏联版画集》序 | 1 | heading | 标题/目录行 |
| 且介亭杂文末编 | 《苏联版画集》序 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 且介亭杂文末编 | 《苏联版画集》序 | 1 | preface_letter | 作家序跋、例言或书信等辅助文本 |
| 且介亭杂文末编 | 半夏小集 | 1 | heading | 标题/目录行 |
| 且介亭杂文末编 | 半夏小集 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 且介亭杂文末编 | “这也是生活”…… | 1 | heading | 标题/目录行 |
| 且介亭杂文末编 | “这也是生活”…… | 1 | editorial_note | 段落以注释/编号标记开头 |
| 且介亭杂文末编 | “立此存照”（一） | 1 | heading | 标题/目录行 |
| 且介亭杂文末编 | “立此存照”（一） | 1 | editorial_note | 段落以注释/编号标记开头 |
| 且介亭杂文末编 | “立此存照”（二） | 1 | heading | 标题/目录行 |
| 且介亭杂文末编 | “立此存照”（二） | 1 | editorial_note | 段落以注释/编号标记开头 |
| 且介亭杂文末编 | 女吊 | 1 | heading | 标题/目录行 |
| 且介亭杂文末编 | 女吊 | 1 | editorial_note | 段落以注释/编号标记开头 |
| 且介亭杂文末编 | “立此存照”（三） | 1 | heading | 标题/目录行 |
| 且介亭杂文末编 | “立此存照”（三） | 1 | editorial_note | 段落以注释/编号标记开头 |
| 且介亭杂文末编 | “立此存照”（四） | 1 | heading | 标题/目录行 |
| 且介亭杂文末编 | “立此存照”（四） | 1 | editorial_note | 段落以注释/编号标记开头 |
| 且介亭杂文末编 | “立此存照”（五） | 1 | heading | 标题/目录行 |
| 且介亭杂文末编 | “立此存照”（五） | 1 | editorial_note | 段落以注释/编号标记开头 |
| 且介亭杂文末编 | “立此存照”（六） | 1 | heading | 标题/目录行 |
| 且介亭杂文末编 | “立此存照”（六） | 1 | editorial_note | 段落以注释/编号标记开头 |
| 且介亭杂文末编 | 后记 | 1 | heading | 标题/目录行 |
| 且介亭杂文末编 | 后记 | 1 | preface_letter | 作家序跋、例言或书信等辅助文本 |
| 华盖集 | 华盖集 | 1 | heading | 标题/目录行 |
| 华盖集 | 题记 | 1 | heading | 标题/目录行 |
| 华盖集 | 题记 | 1 | preface_letter | 作家序跋、例言或书信等辅助文本 |
| 华盖集 | 题记 | 1 | preface_letter | 作家序跋、例言或书信等辅助文本 |
| 华盖集 | 题记 | 1 | preface_letter | 作家序跋、例言或书信等辅助文本 |
| 华盖集 | 题记 | 1 | preface_letter | 作家序跋、例言或书信等辅助文本 |
| 华盖集 | 青年必读书 | 1 | heading | 标题/目录行 |
| 华盖集 | 忽然想到（一至四） | 1 | heading | 标题/目录行 |
| 华盖集 | 通讯 | 1 | heading | 标题/目录行 |
| 华盖集 | 论辩的魂灵 | 1 | heading | 标题/目录行 |
| 华盖集 | 牺牲谟 | 1 | heading | 标题/目录行 |
| 华盖集 | 战士和苍蝇 | 1 | heading | 标题/目录行 |
| 华盖集 | 夏三虫 | 1 | heading | 标题/目录行 |
| 华盖集 | 忽然想到（五至六） | 1 | heading | 标题/目录行 |
| 华盖集 | 杂感 | 1 | heading | 标题/目录行 |
| 华盖集 | 北京通信 | 1 | heading | 标题/目录行 |
| 华盖集 | 导师 | 1 | heading | 标题/目录行 |
| 华盖集 | 长城 | 1 | heading | 标题/目录行 |
| 华盖集 | 忽然想到（七至九） | 1 | heading | 标题/目录行 |
| 华盖集 | “碰壁”之后 | 1 | heading | 标题/目录行 |
