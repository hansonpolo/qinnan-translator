import json, pathlib, datetime
ROOT=pathlib.Path('/mnt/tos/workspace')
HU=ROOT/'epub_prepared/hushi/excluded/03_导_言.md'
ZT=ROOT/'epub_prepared/zhu_trans/excluded/02_前_言.md'
NOW=datetime.datetime.now().isoformat(timespec='seconds')

def src(path, researcher, article, section, lines):
    text=path.read_text(encoding='utf-8')
    def q(s):
        idx=text.find(s)
        if idx<0: raise ValueError('not found: '+s[:60])
        ln=text[:idx].count('\n')+1
        return {'quote':s,'source_file':path.name,'line_start':ln,'line_end':ln+s.count('\n'),'source_type':'研究性导言原文（编者/研究者）'}
    return {'researcher':researcher,'article':article,'article_section':section,'source_file':path.name,'source_line_range':lines,'source_kind':'editorial_research_introduction'}, q

hu_src,qhu = src(HU,'《胡适卷》导言作者（原书编者廖七一等；具体署名需以版权页/文内署名复核）','《胡适卷》导言','白话文体与翻译策略','?')
hu_rules=[
 {'rule_id':'HS-RR-01','writer_key':'hu_shi','layer':'research_guidance','kind':'register_period_genre','name':'文类与时期决定文白比例','source':hu_src,'trigger':'处理胡适卷中的译诗、文言短篇、白话小说、戏剧或讲演/论说文本时。','action':'按具体时期和文类选择语体：早期短章/诗歌可保留文言形式，后期白话译文与讲演使用明白流畅的白话；不得把全部语料压成同一种“胡适腔”或通篇文言。','scope':'胡适包所有生成模式的语体分层。','do_not_apply':'私人书信/日记语料不足时不得外推；不得把译者导言中的概括当成胡适本人逐句规则。','counterexample':'将《关不住了！》之后的白话译文或教育讲演全部改成先秦文言，会违反导言指出的语体演变。','evidence_quotes':[qhu('早期的诗歌翻译、《短篇小说》第一集中一些小说仍然采用文言。到诗歌《关不住了！》（1919）发表之后，胡适所有的翻译，不论文体都改用白话。')],'evidence_level':'editorial_research_summary','formal_generation_allowed':True,'default_enabled_in':'faithful_translation','confidence':0.68},
 {'rule_id':'HS-RR-02','writer_key':'hu_shi','layer':'research_guidance','kind':'vernacular_audience','name':'白话普及与表达明晰度','source':hu_src,'trigger':'普通中文改写为胡适卷白话/讲演风格，尤其论说、教育、演讲场景。','action':'优先保持条理清楚、读者可懂，使用白话连接、举例和设问推进；可调整句读和语气，但不堆砌僻典或机械虚字。','scope':'讲演/论说子风格；小说对话按人物身份处理。','do_not_apply':'译诗和早期文言小说可保留较强文言节奏；不能把普及性原则误用于所有文类。','counterexample':'以“之乎者也”密度冒充胡适风格，却破坏论证清晰和口语讲演节奏。','evidence_quotes':[qhu('既然翻译是“文艺复兴”和再造文明的利器，翻译必然以普通民众为旨归，白话自然成为翻译语言的正宗。')],'evidence_level':'editorial_research_summary','formal_generation_allowed':True,'default_enabled_in':'faithful_translation','confidence':0.66},
 {'rule_id':'HS-RR-03','writer_key':'hu_shi','layer':'research_guidance','kind':'literary_method_import','name':'借鉴西洋文学方法而非只换古词','source':hu_src,'trigger':'小说、戏剧等叙事类文本的结构、描写和对话处理。','action':'关注原作的结构布置、短篇/独幕剧形式和描写方法；风格迁移应落实到叙述顺序、场景和对话组织，而不是只做词汇替换。','scope':'翻译小说/戏剧子风格；讲演体另用论证结构规则。','do_not_apply':'不得据此新增情节或把研究文章中的文学史判断当作原文例句。','counterexample':'只把“的”换成“之”，却不处理场景、对话和篇章节奏，不算结构层面的风格迁移。','evidence_quotes':[qhu('西洋文学的方法，“实在完备得多……我们如果真要研究文学的方法，不可不赶紧翻译西洋的文学名著，做我们的模范”')],'evidence_level':'editorial_research_summary','formal_generation_allowed':True,'default_enabled_in':'faithful_translation','confidence':0.62}
]
hu_layer={'layer_id':'hu_shi_editorial_intro_v1','writer_key':'hu_shi','writer_name':'胡适','version':'1.0.0-research-v1','generated_at':NOW,'primary_research_article':'《中华翻译家代表性译文库·胡适卷》导言（编者研究性文字）','source_file':HU.name,'source_hierarchy_policy':['导言为编者/研究者概括，不是胡适原文。','具体作者署名需以原书版权页和文内署名复核；不得张冠李戴。','研究层为可选增强，冲突时以可复核的胡适卷正文为准。'],'rules':hu_rules,'rule_count':len(hu_rules)}
(pathlib.Path('/mnt/tos/workspace/qinnan/research/layers/hu_shi.json')).write_text(json.dumps(hu_layer,ensure_ascii=False,indent=2),encoding='utf-8')

zt_src,qzt = src(ZT,'朱生豪卷《前言》（编者/研究者文字；其中转引罗新璋评价需分层）','《朱生豪卷》前言','朱译莎剧成就、版本与风格评价','?')
zt_rules=[
 {'rule_id':'ZT-RR-01','writer_key':'zhu_shenghao_translation','layer':'research_guidance','kind':'style_aim','name':'流畅华赡与莎剧气派（研究评价层）','source':zt_src,'trigger':'戏剧译文第二阶段风格化；处理对白、独白和抒情段。','action':'以流畅、明爽、富有戏剧气派为目标，注意节奏和人物身份；但不得每句排比、每段抒情或堆砌辞藻。该条来自前言转引罗新璋等研究评价，不声称本次完成了原文对齐验证。','scope':'朱生豪译文包；中文译笔风格，不证明翻译忠实度。','do_not_apply':'短篇小说译文和舞台说明应更克制；情书模式不得借用戏剧台词规则。','counterexample':'把所有角色都写成华丽诗朗诵，会破坏喜剧机锋、散文小说口语和舞台提示的简短性。','evidence_quotes':[qzt('朱生豪译笔流畅，文辞华赡，善于保持原作的神韵，传达莎剧的气派')],'evidence_level':'research_evaluation_transcribed_in_preface','formal_generation_allowed':True,'default_enabled_in':'faithful_translation','confidence':0.7},
 {'rule_id':'ZT-RR-02','writer_key':'zhu_shenghao_translation','layer':'research_guidance','kind':'genre_contrast','name':'喜剧节奏中嵌入悲剧性格的文类对照','source':zt_src,'trigger':'《威尼斯商人》等悲喜交织场景，或其他喜剧/悲剧风格转换处。','action':'保留轻快明朗的喜剧节奏与悲剧性格/冲突之间的反差；对白机锋、抒情独白和舞台说明分层处理，不压成同一种“华丽翻译腔”。','scope':'戏剧译文内部的文类/场景差异。','do_not_apply':'不得把喜剧规则用于情书；不得凭空创造双关或典故。','counterexample':'将夏洛克段落纯化为轻松笑话，或把喜剧对白全部写成悲剧独白，都会破坏文类张力。','evidence_quotes':[qzt('在轻快明朗的喜剧节奏里，插入了犹太人夏洛克这一个悲剧的性格，格外加强了戏剧的效果。')],'evidence_level':'editorial_research_summary','formal_generation_allowed':True,'default_enabled_in':'faithful_translation','confidence':0.66},
 {'rule_id':'ZT-RR-03','writer_key':'zhu_shenghao_translation','layer':'research_guidance','kind':'edition_version_caution','name':'版本修订与异文需分层记录','source':zt_src,'trigger':'引用朱译版本、译名、校订或后续补译内容时。','action':'区分朱生豪原译、世界书局版、后来校订/补译版和本轮 EPUB 所选文本；不得把后世修订或补译文字当作朱生豪原译证据。','scope':'语料治理、规则出处和报告引用。','do_not_apply':'不用于生成时改写人物情节；不得声称有外文原文对齐。','counterexample':'把 1954/1978 年后校订补译本的措辞与本轮 EPUB 文本混为同一版本。','evidence_quotes':[qzt('20世纪60年代，人民文学出版社组织了一批专家对朱译莎剧进行了全面“校订”并补译了朱生豪未及译出的6个剧本和莎士比亚的全部诗作')],'evidence_level':'edition_history_research','formal_generation_allowed':True,'default_enabled_in':'all','confidence':0.72}
]
zt_layer={'layer_id':'zhu_trans_editorial_preface_v1','writer_key':'zhu_shenghao_translation','writer_name':'朱生豪译文','version':'1.0.0-research-v1','generated_at':NOW,'primary_research_article':'《中华翻译家代表性译文库·朱生豪卷》前言（含罗新璋评价转引）','source_file':ZT.name,'source_hierarchy_policy':['前言为编者/研究性文字；其中转引罗新璋等学者评价时保留转引层级。','无外文原文，不做句级忠实度/BLEU 结论。','与情书包物理和规则隔离。'],'rules':zt_rules,'rule_count':len(zt_rules)}
(pathlib.Path('/mnt/tos/workspace/qinnan/research/layers/zhu_shenghao_translation.json')).write_text(json.dumps(zt_layer,ensure_ascii=False,indent=2),encoding='utf-8')

# update registry statuses
regp=pathlib.Path('/mnt/tos/workspace/qinnan/research/source_registry.json')
reg=json.loads(regp.read_text())
for s in reg['sources']:
 if s['writer_key']=='hu_shi': s['status']='optional_rules_extracted'; s['layer']='research/layers/hu_shi.json'; s['extracted_rules']=3
 if s['writer_key']=='zhu_shenghao_translation': s['status']='optional_rules_extracted'; s['layer']='research/layers/zhu_shenghao_translation.json'; s['extracted_rules']=3
regp.write_text(json.dumps(reg,ensure_ascii=False,indent=2),encoding='utf-8')
print('wrote optional layers', len(hu_rules), len(zt_rules))
