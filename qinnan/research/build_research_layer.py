from __future__ import annotations
import json, pathlib, re, hashlib, datetime, glob

ROOT = pathlib.Path('/mnt/tos/workspace')
QINNAN = ROOT/'qinnan'
SRC = ROOT/'202611/ad6d2e83-林纾的翻译_钱钟书__z-library.sk_1lib.sk_z-lib.sk_.pdf_by_PaddleOCR-VL-1.6.md'
TEXT = SRC.read_text(encoding='utf-8')
LINES = TEXT.splitlines()
PREPARED = ROOT/'202611/prepared'
CORE_FILES = sorted((PREPARED).glob('[0-9][0-9]_L*.md'))
SEGMENTS = QINNAN/'data/jobs/train_f7bd196aa5ce446abb6cb44b9529953c/01_snapshot_clean/segments.jsonl'

def line_no(needle: str) -> int:
    idx = TEXT.find(needle)
    if idx < 0:
        raise ValueError('quote not found: '+needle[:80])
    return TEXT[:idx].count('\n') + 1

def corpus_hits(needle: str):
    hits=[]
    # use a shorter normalized core phrase for corpus search
    phrase = re.sub(r'[“”"‘’]', '', needle)
    phrase = phrase[:18]
    for f in CORE_FILES:
        try:
            t = f.read_text(encoding='utf-8', errors='ignore')
        except Exception:
            continue
        if phrase and phrase in t:
            hits.append(f.name)
    seg_hit = False
    if SEGMENTS.exists() and phrase:
        for line in SEGMENTS.read_text(encoding='utf-8', errors='ignore').splitlines():
            if phrase in line:
                seg_hit = True; break
    return {'search_phrase': phrase, 'core_files': hits[:8], 'segment_snapshot_hit': seg_hit,
            'note': '仅表示相同短语在本次 19 部核心语料中出现；研究文章所指具体篇目/章节仍以研究来源为准，不冒充独立逐句对读。'}

def q(text):
    ln=line_no(text)
    return {'quote': text, 'source_file': SRC.name, 'line_start': ln, 'line_end': ln + text.count('\n'),
            'source_type': '研究文章原文引述', 'corpus_crosscheck': corpus_hits(text)}

QIAN = {'researcher':'钱锺书','article':'《林纾的翻译》','article_section':'正文（《林纾的翻译》）','source_file':SRC.name,'source_line_range':[184,399],'source_kind':'后世学者研究（含林译与原作/他译片段对读）'}
ZHENG = {'researcher':'郑振铎','article':'《林琴南先生》','article_section':'三、翻译的得失与文类问题','source_file':SRC.name,'source_line_range':[58,182],'source_kind':'后世学者研究（含同时代读者评价与沈雁冰转引评价）'}

rules = [
 {
  'rule_id':'RR-LIN-01','writer_key':'lin_shu','layer':'research_guidance','kind':'adaptive_amplification',
  'name':'喜剧场面的渲染与谐谑加强（演述模式）',
  'source':QIAN,
  'trigger':'喜剧、滑稽人物或夸张争吵场面；输入已包含可笑动作/语气，且用户显式选择“林译式译写/演述”模式。',
  'action':'可在不新增人物、关键事件和因果的前提下，强化既有动作、神态、语气的对比与节奏；允许有限渲染，使场面更活泼。必须在增补日志记录规则号与新增内容类型。',
  'scope':'林纾译者包；仅 adaptive_retelling 模式默认启用；faithful_translation 只做句式节奏层面的风格化，不新增喜剧细节。',
  'do_not_apply':'悲剧/严肃说理/人物关系敏感场景；输入没有喜剧依据时；严格忠实模式；不能把研究者举的《滑稽外史》例句当作可复制名句。',
  'counterexample':'钱锺书指出林纾让那格“似带讴歌”的哭唱夸张过火，使假装哭泣变成明显做戏，损害入情入理的写实；并引李贽“太戏！不象！”为戒。',
  'evidence_quotes':[q('他一定觉得迭更司的描写还不够淋漓尽致，所以浓浓地渲染一下，增添了人物和情景的可笑。'), q('往往是捐助自己的“谐谑”，为迭更司的幽默加油加酱')],
  'evidence_level':'research_case_study','formal_generation_allowed':True,'default_enabled_in':'adaptive_retelling','confidence':0.72,
  'source_claims_distinction':'钱锺书的研究概括；所举《滑稽外史》片段为研究文章中的林译例句。'
 },
 {
  'rule_id':'RR-LIN-02','writer_key':'lin_shu','layer':'research_guidance','kind':'dialogue_balance_insertion',
  'name':'以简短反应/插话平衡对话场面（演述模式）',
  'source':QIAN,
  'trigger':'一人长篇独白、对话一方反应缺失或话轮呆板；上下文已有人物关系和情绪依据。',
  'action':'可补入简短动作、神态或受话人反应（如一句怨言、一个动作），用于平衡话轮和场面；不得改变说话人立场、人物关系或情节结果。增补必须可追溯到 RR-LIN-02。',
  'scope':'小说/叙事文学的对话场景；adaptive_retelling 模式。忠实模式不得新增台词。',
  'do_not_apply':'戏剧翻译中原文对话结构本身完整时；史料/论说文；无法判断说话人时；会把评点写成人物事实时。',
  'counterexample':'若补入的话改变人物决定、泄露后文信息或制造新情节，则越界；钱锺书所举“翁乃苦我”是“凭空穿插”但仅为短怨言/场面波折，不是新事件。',
  'evidence_quotes':[q('“翁乃苦我”这句怨言是林纾凭空穿插进去的，添个波折，使场面平衡；否则司圭尔一个人滔滔独白，他儿子那方面便显得呆板冷落了。'), q('这里补充一下，那里润饰一下，因而语言更具体、情景更活泼，整个描述笔酣墨饱。')],
  'evidence_level':'research_case_study','formal_generation_allowed':True,'default_enabled_in':'adaptive_retelling','confidence':0.68,
  'source_claims_distinction':'钱锺书对《滑稽外史》译例的分析；本次未在 19 部核心 OCR 中找到“翁乃苦我”原段，具体篇目证据来自研究文章。'
 },
 {
  'rule_id':'RR-LIN-03','writer_key':'lin_shu','layer':'research_guidance','kind':'metaphor_extension',
  'name':'把抽象状态具象化为动作比喻（演述模式）',
  'trigger':'描写读书、行走、艰难越过障碍、人群/水流等可视觉化场景；原文已有相近动作或状态。',
  'action':'可延展一个贴近场景的具象比喻（如“力跃字沟”式的动作形象），但喻体必须由当前动作/对象支持；不得引入无关典故、人物或新事实。',
  'scope':'景物、动作、教育/读书场景；adaptive_retelling。忠实模式保留原有比喻密度，不新增比喻。',
  'do_not_apply':'法律/科学/数字密集文本；悲剧高潮中会破坏克制感时；严格忠实模式；不能复制“力跃字沟”原句到新文本。',
  'counterexample':'若比喻引入原文没有的历史典故或改变对象性质（如把读书困难写成真实战争），属于无依据增饰。',
  'evidence_quotes':[q('或则加一个比喻，使描叙愈有风趣，例如《拊掌录》里《睡洞》：'), q('“……而笨者读不上口，先生则以夏楚助之，使力跃字沟而过。”'), q('原文只仿佛杜甫《漫成》诗所说“读书难字过”，并无“力跃字沟”这个新奇的形象。')],
  'evidence_level':'research_plus_corpus_phrase','formal_generation_allowed':True,'default_enabled_in':'adaptive_retelling','confidence':0.7,
  'source_claims_distinction':'钱锺书研究例句指向《拊掌录·睡洞》；“力跃字沟”短语本轮在核心语料 03_L03_拊掌录.md 中检到，可作短语级旁证，但不替代逐句原文对读。'
 },
 {
  'rule_id':'RR-LIN-04','writer_key':'lin_shu','layer':'research_guidance','kind':'narrator_commentary_closure',
  'name':'评点式引申议论与“外史氏曰”收束（演述模式）',
  'trigger':'段落或章节结尾具有道德、因果、世情可引申空间；用户显式允许林译式演述/评点。',
  'action':'可以叙述者/评点者口吻追加一两句显豁议论或收束语，形式可参考“外史氏曰”“于是乎……”等评点笔法；必须与人物台词、叙事事实分层显示，并记录为研究指导型增补。',
  'scope':'章回/笔记/小说式叙述的段落收束；仅 adaptive_retelling。忠实/严格忠实模式关闭。',
  'do_not_apply':'用户要求严格忠实；戏剧人物对白内部；科学/公文/证据链文本；不得把评点写成原文已有情节、作者明确结论或新增史实。',
  'counterexample':'钱锺书指出“外史氏曰”在原文只是括弧附属短句，“作为翻译，这种增补是不足为训的”，但从修辞/文章作法看可启发心思；因此它是演述模式的可选规则，不是忠实翻译的通用规则。',
  'evidence_quotes':[q('又或则引申几句议论，使含意更能显豁，例如《贼史》第二章：'), q('儿之死，正以腹中无物耳！有物又焉能死？'), q('“外史氏曰”云云在原文是括弧里的附属短句，译成文言只等于：“此语殆非妄”。作为翻译，这种增补是不足为训的，'), q('他确按照他的了解，在译文里有节制地掺进评点家所谓“顿荡”、“波澜”、“画龙点睛”、“颊上添毫”之笔，使作品更符合“古文义法”')],
  'evidence_level':'research_case_study','formal_generation_allowed':True,'default_enabled_in':'adaptive_retelling','confidence':0.74,
  'source_claims_distinction':'钱锺书研究概括及《贼史》译例；“外史氏曰”短语在本轮其他林译作品中也有出现，属于林译评点笔法的跨作品旁证，但《贼史》第二章具体出处依据研究文章。'
 },
 {
  'rule_id':'RR-LIN-05','writer_key':'lin_shu','layer':'research_guidance','kind':'genre_conversion_warning',
  'name':'戏剧不可默认小说化：对话/叙述比例约束',
  'source':ZHENG,
  'trigger':'源文为剧本（幕、场、对白、舞台说明）或用户使用译者包处理戏剧。',
  'action':'忠实翻译模式必须保留幕场结构、话轮、舞台说明和对话比例，不得把大段对白改成叙述。若用户显式选择“林译演述/小说化译写”，可调整对话与叙述比例，但必须标注“文类转换/演述模式”及删改记录。',
  'scope':'戏剧文本；所有译者模式可参考；林纾包尤其需要该警示，因为郑振铎指出林译曾把剧本译成小说。',
  'do_not_apply':'源文本身是小说/叙事散文时不套用戏剧结构规则；不得把郑振铎的批评当成“应当小说化”的正面规范。',
  'counterexample':'郑振铎批评《亨利第四》《凯撒遗事》《群鬼》等被译成小说，“原文的美与风格及重要的对话完全消灭不见”。',
  'evidence_quotes':[q('小说与戏剧，性质本大不同。但林先生却把许多的极好的剧本，译成了小说——添进了许多叙事，删减了许多对话，简直变成与原本完全不同的一部书了。')],
  'evidence_level':'research_criticism','formal_generation_allowed':True,'default_enabled_in':'faithful_translation','confidence':0.8,
  'source_claims_distinction':'郑振铎的批评性研究判断；不是林纾本人声明的翻译规则，也不是本次 OCR 统计归纳。'
 },
 {
  'rule_id':'RR-LIN-06','writer_key':'lin_shu','layer':'research_guidance','kind':'abridgement_compression',
  'name':'删节/压缩必须显式授权并保留因果链',
  'source':ZHENG,
  'trigger':'用户选择演述/节译模式，或原文存在重复铺陈、冗长枚举；需要压缩篇幅时。',
  'action':'可压缩重复描写、冗长枚举和次要过渡，但必须保留主要人物、关键事件、因果关系、结局指向和对话功能；在删节日志中记录删除类型与位置。严格忠实模式只允许句法紧缩，不删除信息点。',
  'scope':'林译式节译/演述；其他译者模式作为可选研究规范。默认 faithful 不做实质性删节。',
  'do_not_apply':'法律/学术论证/数字与限定条件；会改变人物动机或结局时；用户要求完整忠实；不能把郑振铎所述“任意删节”当作无条件许可。',
  'counterexample':'郑振铎举《九十三》译《双雄义死录》“不知减少了多少”，并推测可能与口译者使用删节本有关；说明删节来源复杂，不能美化成所有林译都有意为之。',
  'evidence_quotes':[q('林先生的翻译，还有一点不见得好，便是任意删节原文。如法国预勾的九十三(Quatre-vingt-Treize)，林先生译之为双雄义死录，拿原文来一对，不知减少了多少。'), q('大家一向都知道林译删节原作，似乎没注意它也象上面所说的那样增补原作。')],
  'evidence_level':'research_criticism_plus_qian','formal_generation_allowed':True,'default_enabled_in':'adaptive_retelling','confidence':0.7,
  'source_claims_distinction':'郑振铎强调删节之失并讨论口译者/底本因素；钱锺书确认“删节原作”是已知现象并提醒同时存在增补。两说侧重点不同，保留分歧。'
 },
 {
  'rule_id':'RR-LIN-07','writer_key':'lin_shu','layer':'research_guidance','kind':'surface_language_register',
  'name':'弹性文言而非通篇古奥：容纳口语、隽语与外来词',
  'source':QIAN,
  'trigger':'第二阶段风格化选择词汇、虚词、语气词和译名时。',
  'action':'使用较通俗、自由、富于弹性的晚期文言/浅近文言节奏；可保留口语词、当时流行外来词和音译名；按场景调整雅俗，不做“的→之、了→矣”的全局替换。',
  'scope':'林纾包所有模式的表层文体；其他文言风格基线应与此区分。',
  'do_not_apply':'不能把林纾语料中的 OCR 错字、杜撰字、误译名当作必须模仿的特征；不用于现代杂文/书信等其他作家包。',
  'counterexample':'钱锺书同时记录林译匆忙草率产生“杜撰字”“别字”和译名误写（如“爪立支”），这些是缺陷而非风格规则。',
  'evidence_quotes':[q('林纾译书所用文体是他心目中认为较通俗、较随便、富于弹性的文言。它虽然保留若干“古文”成分，但比“古文”自由得多；在词汇和句法上，规矩不严密，收容量很宽大。')],
  'evidence_level':'research_summary','formal_generation_allowed':True,'default_enabled_in':'faithful_translation','confidence':0.78,
  'source_claims_distinction':'钱锺书对林译文体的概括；需与本次 19 部语料统计共同使用，冲突时以可复核原文为准。'
 },
 {
  'rule_id':'RR-LIN-08','writer_key':'lin_shu','layer':'research_guidance','kind':'dialogue_tag_variation',
  'name':'对话引语标记的变化与省略',
  'source':QIAN,
  'trigger':'连续对话话轮清晰、说话人可由上下文判断时。',
  'action':'可交替使用“曰/对曰/问/答”等引语标记，或在快速交锋中省略标记；若说话人省略会造成人物混淆，则保留称谓/姓名。不得改变对话内容和受话人。',
  'scope':'小说、戏剧叙事化对话；忠实与演述模式均可做句法层调整。',
  'do_not_apply':'多人对话且说话人不明；法律证词/严谨引文；省略后会改变责任归属时。',
  'counterexample':'外国小说原文刻意使用新鲜引语花样时，不应机械全部改成“曰”；钱锺书提醒有些花样可能纤巧做作，需按语境处理。',
  'evidence_quotes':[q('中国文言里报导对话也可以来些变化，只写“曰”、“对曰”、“问”、“答”而不写明是谁。更古雅的方式是连“曰”、“问”等都干脆省掉')],
  'evidence_level':'research_summary','formal_generation_allowed':True,'default_enabled_in':'faithful_translation','confidence':0.72,
  'source_claims_distinction':'钱锺书从文言叙事传统与林译对话标记归纳；属于研究指导规则，具体作品频次仍以语料统计为准。'
 },
 {
  'rule_id':'RR-LIN-09','writer_key':'lin_shu','layer':'research_guidance','kind':'error_distinction',
  'name':'区分“增改的讹”与误译/OCR/口授错误',
  'source':QIAN,
  'trigger':'从研究文章或林译例句中提取可模仿特征时；遇到译名、错字、史实改动时。',
  'action':'把有意识的文体增饰、评点、句法调整列为“译写策略候选”；把听错、写错、排印/OCR 错误、国籍/人名/地名误改列为“缺陷/风险”，不得作为生成规则。所有研究例句必须标注来源，不冒充本次原文逐句核验。',
  'scope':'规则治理、评估和生成审计；所有模式通用。',
  'do_not_apply':'不得用“林纾本来就会增补”为无依据新增人物、关键事件、数字或因果辩护；不得模仿已知误译。',
  'counterexample':'“爪立支”应为“瓜立支”一类草书/排印错误；“腕”字误增等例子说明部分增补是画蛇添足。',
  'evidence_quotes':[q('“讹”里最具特色的成分正出于林纾本人的明知故犯。也恰恰是这部分的“讹”起了一些抗腐作用'), q('最特出的例是《洪罕女郎传》的男主角 Quaritch，名字在全部译本里出现几百次，都作“爪立支”；“爪”字准是“瓜”字，草书形近致误。')],
  'evidence_level':'research_distinction','formal_generation_allowed':True,'default_enabled_in':'all','confidence':0.82,
  'source_claims_distinction':'钱锺书区分创造性增改与翻译错误；本轮 OCR 文本可能放大字形错误，需与原书影像/权威版本复核。'
 },
 {
  'rule_id':'RR-LIN-10','writer_key':'lin_shu','layer':'research_guidance','kind':'two_stage_context',
  'name':'口译—笔述合作模式支持两阶段流程',
  'source':ZHENG,
  'trigger':'处理外文→普通中文→林纾风格中文的两阶段任务；解释为何不能直接让风格模型读外文。',
  'action':'第一阶段负责源文理解与忠实现代中文；第二阶段只以普通中文为内容依据，调用林译表层规则与允许的演述策略。研究层不得替代源文理解，也不得凭空构造外文原句。',
  'scope':'林纾译者包默认 two_stage_required；其他译者包可复用两阶段架构。',
  'do_not_apply':'中文原创作者包（鲁迅、胡适、朱生豪情书）不使用外文翻译两阶段作为默认；不得把林纾口译模式套到书信/杂文生成。',
  'counterexample':'郑振铎指出口译者选择原本、口述内容与林纾笔述共同造成文类误判、删节和谬误；说明两阶段中的“理解/内容保真”与“文体改写”必须分责。',
  'evidence_quotes':[q('他不懂得任何的外国语，他的译书，乃由一个懂得原文的译者，口译给他听，他便依据了口译者的话写成了中文。')],
  'evidence_level':'research_context','formal_generation_allowed':True,'default_enabled_in':'faithful_translation','confidence':0.85,
  'source_claims_distinction':'郑振铎对林纾翻译生产方式的记述；属于研究/传记材料，不是本轮对每部作品译者分工的独立考证。'
 }
]

layer = {
 'layer_id':'lin_shu_research_qian_zheng_v1',
 'writer_key':'lin_shu','writer_name':'林纾','version':'1.0.0-research-v1','generated_at':datetime.datetime.now().isoformat(timespec='seconds'),
 'primary_research_article':'钱锺书《林纾的翻译》（同册含郑振铎《林琴南先生》、马泰来《林纾翻译作品全目》）',
 'source_file':SRC.name,
 'source_hierarchy_policy':['作者原文为主要语料；研究文章为可选规范/佐证层。','研究者概括、研究者转引他人（如李贽、沈雁冰）、后世书目考订分别标注，不混同为林纾自述。','研究规范与林译原文统计冲突时，以可复核的林译原文为准；研究者分歧保留。','研究例句来自研究文章时标注来源，不冒充本次独立逐句原文核验。'],
 'rules':rules,
 'rule_count':len(rules),
 'formal_generation_note':'只有 default_enabled_in 对应模式且通过内容保真检查时可进入生成提示；adaptive 增补必须写审计记录。'
}
out=QINNAN/'research/layers/lin_shu.json'
out.write_text(json.dumps(layer,ensure_ascii=False,indent=2),encoding='utf-8')
print('wrote',out,'rules',len(rules))
for r in rules:
 print(r['rule_id'], len(r['evidence_quotes']), 'quotes;', 'corpus hits first:', r['evidence_quotes'][0]['corpus_crosscheck']['core_files'][:3])
