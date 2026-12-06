from __future__ import annotations
import json, sqlite3, pathlib, datetime, sys, uuid, copy
sys.path.insert(0,'/mnt/tos/workspace/qinnan')
from app.analysis.metrics import evaluate_output
from app.translation.runtime import load_pack_bundle

DB=pathlib.Path('/mnt/tos/workspace/qinnan/data/qinnan.db')
ROOT=pathlib.Path('/mnt/tos/workspace/qinnan')
con=sqlite3.connect(DB); con.row_factory=sqlite3.Row
SRC_RUN='eval_d2ca7b586ca74b94908462907de9cf2c'
PACK_ID='pack_f634c5540f234e7f9b3b6e38fb5ad9d7'
JOB_ID='train_f7bd196aa5ce446abb6cb44b9529953c'
NOW=datetime.datetime.now().isoformat(timespec='seconds')
RUN_ID='eval_linres_'+datetime.datetime.now().strftime('%Y%m%d%H%M%S')

OUTPUTS={
1:("凡渡黑逞河者，与言加齿几而山，必能忆之。山为亚巴拉姜山之分支，矗然峙于河西，其高际天，实为河上镇山。四时代谢，旦晚阴晴，山容辄随物候而变；因之村中承家之妇，恒视此山若寒暑表焉。若晴稳时，则山色青紫驳露，接于蔚蓝之中，空翠爽肌；或天淡无云，则峰尖如被云巾，蓊然吐白气；斜日倒烛，片云幻为圆光，周转岩顶，恍如仙人现其圆明之相。山趺之下，村烟缕缕而上，树阴中辄露楼角瓦缝，隐隐若画。是村古矣，方美洲新立时，荷兰人尝殖民于此；年代既久，村人遂不尽为荷兰种，然荷人遗宅犹有存者。宅墙均砌小砖，砖盖得诸荷兰；窗眼作木格，古制触目。屋角四翘，屋顶置箭羽，随风信而转，用以表风色。外史氏曰：山能候气，屋能候风；村之古趣，正在此不言之表。",
   ["RR-LIN-03","RR-LIN-04","RR-LIN-07"],
   [{"rule_id":"RR-LIN-04","type":"narrator_commentary","scope":"段末新增一句评点式收束，未新增人物、事件或事实。"},{"rule_id":"RR-LIN-07","type":"surface_rhythm","scope":"虚词、语序与四字节奏调整，不作逐字文言替换。"}]),
2:("村中有李迫·樊·温格耳者，温驯而寡过，旧家子也。先烈恒以武功著，而勇质独不附于其身。其人匪特温驯已也，且睦邻而善事其妻；唯其惧内，故村中主妇咸谓李迫忠能事妇人，礼重如长者。天下人苟得阃教检束，无不扶服如鼠猬者；其出外接物，安能长王其气？是犹铁质入于洪炉，长短刚柔，一随锻者之命耳。可知密帐温帏中之教养，较之牧师之演说，其变化气质，为倍十也。由是观之，家有悍妻，转为男子之福；是果名福，则李迫之福，固已特异于常人矣。外史氏曰：阃令之严，甚于炉火；李迫之柔，亦适以成其福耳。",
   ["RR-LIN-01","RR-LIN-04","RR-LIN-07"],
   [{"rule_id":"RR-LIN-01","type":"comic_irony_intensification","scope":"强化既有惧内反讽，不改变人物关系。"},{"rule_id":"RR-LIN-04","type":"narrator_commentary","scope":"段末评点句，与叙事事实分层。"}]),
3:("李迫每出，遇邻妇，辄呜呜自鸣其苦趣；邻妇怜之，偶聚，亦诮其妻为过举。村中群儿见李迫驯而不忤，辄噪随其后，与之调诙。李迫之处儿曹中，亦水乳相融，百窘不见忤色；且助之戏，告以古红人事迹，小儿听者津津然。于是李迫每出，群儿即引襟随行，履迹相续；或直前趣其背，拈其须，虽狎之而不怒。至于狞狗见之，亦噤而不吠，似悦之者。儿曹益大喜，狗亦摇尾不去。李迫见重于村人如此，而独惰于治生。",
   ["RR-LIN-01","RR-LIN-02","RR-LIN-07"],
   [{"rule_id":"RR-LIN-01","type":"scene_liveliness","scope":"在既有儿童追随、狞狗不吠的情节内补一句群儿与狗的反应，不新增事件。"},{"rule_id":"RR-LIN-02","type":"reaction_balance","scope":"以短反应平衡群像场面。"}]),
4:("李迫之为人，固非惰。譬如垂竿钓鱼，竟日不得一鱼，李迫亦夷然无忤；有时荷枪登峰入谷，穷日至晚，得数松鼠，即以为足。我无〔输入片段至此中断；缺字不补，不代为续写〕",
   ["RR-LIN-07","RR-LIN-09"],
   [{"rule_id":"RR-LIN-09","type":"truncation_marker","scope":"输入在“我无”处截断；保留残字并加缺失标记，不猜测缺文。"}]),
5:("冀也。若邻居有事，则悉力助之；虽秽恶之役，及打稻编篱，均踊跃勉趋其事，无有所却。妇人苟授以笺柬，彼即为邮；凡其夫所不屑为者，苟以属李迫，李迫咸诺。要而言之，李迫忠于为人，而惰于为己。苟使自治其田，则推却退衄，引为大苦，自云：“我田硗瘠，举村田殆无逾我田者；虽力耕，岁获亦薄。”以故己田之篱，委于泥滓；所畜牛即自啮其园蔬，李迫无恤也。盖李迫之田，稂莠之长，若得人培植，日可增高。李迫有时亦奋迅将行田，而天雨适至，遂复中止。因之广田都荒，唯留二亩莳秣及薯蓣而已。外史氏曰：宁为他人竭力，不肯为己田一顾；李迫之惰，非不能也，意不在也。",
   ["RR-LIN-04","RR-LIN-07"],
   [{"rule_id":"RR-LIN-04","type":"narrator_commentary","scope":"段末评点收束，仅就本段助人而惰于治己的事实引申。"}]),
6:("李迫之子，褴缕如孤露。子曰小李迫，性质酷肖其父；袭其父之旧衣，宛然一李迫也。出辄随母之跟，服其父之敝裤；裤巨，则以手引之，犹贵妇人在雨中自引裙裾然。然李迫者，乐天人也，长日汶汶，似机轴上濡膏满溢，溃不能动；自谓人生度此世，平安即无患苦事。食辄不检，遇其贱而易得者，即取为日食；意谓受一辨尼之馁亦甘，若力一金镑之工，则惫甚矣。长日摇首噫气，悠悠然心安而理得；设非其妻日呶呶攻其耳，则李迫于人间初无忧烦之事。一举一动，其妻必丑诋之，习为故常。方其受诋时，李迫则耸肩举目，摇首而他顾，久遂成为恒性。然尚巧藏而诡笑；“不你”一语疑有讹脱，〔存疑，不擅改〕，亦时遭詈责。久之无术，遂潜出舍外而避之。所云舍外，盖直万古怕妇人之乐土也。才离户闼，已如赦囚出柙，耳目为之一宽。",
   ["RR-LIN-01","RR-LIN-03","RR-LIN-09"],
   [{"rule_id":"RR-LIN-03","type":"metaphor_extension","scope":"就原文“乐土”与避妻出门之意延展“赦囚出柙”比喻，不新增情节。"},{"rule_id":"RR-LIN-09","type":"ocr_uncertainty_marker","scope":"“不你”语义不完整，标记存疑，不沿用机械替换后的“弗汝”作为确定原文。"}]),
}

bundle=load_pack_bundle(PACK_ID)
rules=bundle.get('rules') or []
profile=bundle.get('profile') or {}
src_cases=[dict(r) for r in con.execute('select * from evaluation_cases where run_id=? order by case_index',(SRC_RUN,)).fetchall()]
if len(src_cases)!=6: raise SystemExit(f'expected 6 cases got {len(src_cases)}')
# create run row first
config=json.loads(con.execute('select config from evaluation_runs where id=?',(SRC_RUN,)).fetchone()['config'] or '{}')
config['research_layer']='lin_shu_research_qian_zheng_v1'
config['generation_modes']=['faithful_translation','strict_faithful','lin_adaptive_retelling']
summary_placeholder={'kind':'validation_research','split':'val','case_count':6,'research_calibration_only':True}
con.execute("""INSERT INTO evaluation_runs(id,job_id,translation_job_id,pack_id,kind,status,split,config,summary,report_path,test_set_reused,model_roles,created_at,finished_at)
VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",(RUN_ID,JOB_ID,'',PACK_ID,'validation_research','completed','val',json.dumps(config,ensure_ascii=False),json.dumps(summary_placeholder,ensure_ascii=False),'research/evaluations/lin-five-arm-validation.json',0,json.dumps({'note':'same-source agent authored research arm; local proxy baselines'},ensure_ascii=False),NOW,NOW))

arm_metrics={a:[] for a in ['plain','bare','generic','pack','research']}
report_cases=[]
for sc in src_cases:
    idx=sc['case_index']; new_case_id='case_linres_'+uuid.uuid4().hex[:16]
    con.execute("""INSERT INTO evaluation_cases(id,run_id,case_index,split,input_text,reference_text,source_segment_id,source_locator,metrics,created_at)
    VALUES(?,?,?,?,?,?,?,?,?,?)""",(new_case_id,RUN_ID,idx,sc['split'],sc['input_text'],sc['reference_text'],sc['source_segment_id'],sc['source_locator'],sc['metrics'],NOW))
    src_outs={r['arm']:dict(r) for r in con.execute('select * from evaluation_outputs where case_id=?',(sc['id'],)).fetchall()}
    case_report={'case_index':idx,'source_locator':json.loads(sc['source_locator'] or '{}'),'arms':{}}
    for arm in ['plain','bare','generic','pack']:
        o=src_outs.get(arm)
        if not o: continue
        oid='out_linres_'+uuid.uuid4().hex[:16]
        con.execute("""INSERT INTO evaluation_outputs(id,case_id,run_id,arm,text,model_config_id,model_name,pack_id,retrieved_rule_ids,retrieved_exemplar_ids,metrics,call_id,error,created_at)
        VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",(oid,new_case_id,RUN_ID,arm,o['text'],o.get('model_config_id',''),o.get('model_name',''),o.get('pack_id',''),o.get('retrieved_rule_ids','[]'),o.get('retrieved_exemplar_ids','[]'),o.get('metrics','{}'),o.get('call_id',''),o.get('error',''),NOW))
        m=json.loads(o.get('metrics') or '{}')
        arm_metrics[arm].append(m); case_report['arms'][arm]={'model':o.get('model_name'),'text':o['text'],'metrics':m}
    research_text, rr_ids, audit = OUTPUTS[idx]
    metrics=evaluate_output(input_text=sc['input_text'],output_text=research_text,reference_text=sc['reference_text'],rules=rules,glossary={},pack_stats=profile)
    metrics=json.loads(json.dumps(metrics,ensure_ascii=False,default=str))
    metrics['research_audit']=audit
    metrics['generation_method']='current_agent_authored_research_guided_calibration'
    metrics['research_layer']='lin_shu_research_qian_zheng_v1'
    rid='out_linres_'+uuid.uuid4().hex[:16]
    con.execute("""INSERT INTO evaluation_outputs(id,case_id,run_id,arm,text,model_config_id,model_name,pack_id,retrieved_rule_ids,retrieved_exemplar_ids,metrics,call_id,error,created_at)
    VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",(rid,new_case_id,RUN_ID,'research',research_text,'','current-agent-research-guided-v1',PACK_ID,json.dumps(rr_ids,ensure_ascii=False),'[]',json.dumps(metrics,ensure_ascii=False),'','',NOW))
    arm_metrics['research'].append(metrics)
    case_report['arms']['research']={'model':'current-agent-research-guided-v1','text':research_text,'metrics':metrics,'research_rule_ids':rr_ids,'audit':audit}
    report_cases.append(case_report)

def scalar(m,key):
    v=m.get(key) if isinstance(m,dict) else None
    if isinstance(v,dict):
        v=v.get('f1', v.get('score', v.get('value')))
    if key=='forbidden_hits' and isinstance(v,list):
        return len(v)
    return v

def avg(xs,key):
    vals=[]
    for x in xs:
        v=scalar(x,key)
        try:
            if v is not None: vals.append(float(v))
        except (TypeError,ValueError): pass
    return round(sum(vals)/len(vals),3) if vals else None
arm_stats={}
for arm,ms in arm_metrics.items():
    arm_stats[arm]={'case_count':len(ms),'successful_count':len(ms),'mean_automated_score':avg(ms,'automated_score'),'mean_char_bigram_f1':avg(ms,'char_bigram_f1'),'mean_content_retention':avg(ms,'content_retention'),'mean_forbidden_hits':avg(ms,'forbidden_hits'),'mean_length_ratio':avg(ms,'length_ratio_to_input') or avg(ms,'length_ratio')}
failure_cases=[
 {'case_index':4,'reason':'输入片段在“我无”处截断；研究臂保留残字并加缺失标记，不能验证完整篇章风格。'},
 {'case_index':6,'reason':'“不你”等 OCR/早期白话疑难点无法确解；研究臂标记存疑，未沿用机械替换生成的“弗汝”。'},
 {'case_index':1,'reason':'研究臂新增评点句属于演述模式操作，需人工判断是否越出忠实翻译边界；不能用自动分数证明文学质量。'}]
summary={'kind':'validation_research','split':'val','case_count':6,'arm_count':5,'arm_stats':arm_stats,
 'failure_case_count':len(failure_cases),'failure_cases':failure_cases,
 'research_layer':'lin_shu_research_qian_zheng_v1','research_rules_enabled_modes':{'faithful_translation':5,'lin_adaptive_retelling':10,'strict_faithful':5},
 'evaluation_model_configured':False,'independent_session':'同源自测：研究臂由当前代理直接撰写，四基线为本地规则代理输出；不是独立模型或人工盲评。',
 'test_used_for_tuning':False,'final_test_rerun':False,'research_calibration_only':True,
 'isolation':{'exemplar_count':100,'rule_count':88,'research_rules':10,'validation_only':True,'test_set_used':False},
 'generated_at':NOW,'run_id':RUN_ID,'pack_id':PACK_ID,'component_note':'研究层为冻结包外的新增审计/校准层；未改写原 rc1 终测 run。'}
con.execute('update evaluation_runs set summary=?, finished_at=? where id=?',(json.dumps(summary,ensure_ascii=False),NOW,RUN_ID))
con.commit(); con.close()
eval_dir=ROOT/'research/evaluations'; eval_dir.mkdir(parents=True,exist_ok=True)
(eval_dir/'lin-five-arm-validation.json').write_text(json.dumps({'run_id':RUN_ID,'summary':summary,'cases':report_cases},ensure_ascii=False,indent=2),encoding='utf-8')
md=['# 林纾包五臂验证校准（研究规范层）','',f'- run_id: `{RUN_ID}`','- 仅验证集 6 例；未重跑最终测试。','- 五臂：plain / bare / generic / pack（原文规则）/ research（钱锺书、郑振铎研究指导 + 当前代理撰写）。','', '## 均分', '```json', json.dumps(arm_stats,ensure_ascii=False,indent=2), '```','','## 失败与限制']
for f in failure_cases: md += [f"- 案例 {f['case_index']}：{f['reason']}"]
md += ['','完整逐例输出见 qinnan 数据库 evaluation_runs/cases/outputs 与同名 JSON。']
(eval_dir/'lin-five-arm-validation.md').write_text('\n'.join(md),encoding='utf-8')
print('RUN_ID',RUN_ID)
print(json.dumps(arm_stats,ensure_ascii=False,indent=2))
