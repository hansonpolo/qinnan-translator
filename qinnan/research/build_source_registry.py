import json, pathlib, hashlib, datetime, re
ROOT=pathlib.Path('/mnt/tos/workspace')
items=[
 {'writer_key':'lin_shu','writer_name':'林纾','source_id':'qian-zheng-linshu-research','kind':'research_collection','title':'《林纾的翻译》（钱钟书等著；含郑振铎《林琴南先生》、钱锺书《林纾的翻译》、马泰来《林纾翻译作品全目》）','path':'202611/ad6d2e83-林纾的翻译_钱钟书__z-library.sk_1lib.sk_z-lib.sk_.pdf_by_PaddleOCR-VL-1.6.md','status':'deep_extracted','layer':'research/layers/lin_shu.json','usage':'已抽取 10 条研究指导规则；钱锺书、郑振铎、马泰来观点分层标注。'},
 {'writer_key':'hu_shi','writer_name':'胡适','source_id':'hushi-epub-introduction','kind':'editorial_research_intro','title':'胡适卷《导言》（编者/研究者导言；作者署名需以原书版权页与文内署名复核）','path':'epub_prepared/hushi/excluded/03_导_言.md','status':'registered_optional','usage':'可作为胡适翻译活动、白话规范和文类判断的可选研究层；本轮未把其中研究概述冒充原文统计规则。'},
 {'writer_key':'zhu_shenghao_translation','writer_name':'朱生豪译文','source_id':'zhutrans-epub-preface','kind':'editorial_research_preface','title':'朱生豪卷《前言》及丛书《总序》（编者前言/研究性文字；署名需复核）','path':'epub_prepared/zhu_trans/excluded/02_前_言.md','extra_paths':['epub_prepared/zhu_trans/excluded/01_总_序.md'],'status':'registered_optional','usage':'可作为翻译家与版本背景的可选规范层；不得当作朱生豪译文正文或翻译忠实度证据。'},
 {'writer_key':'zhu_shenghao_letters','writer_name':'朱生豪情书','source_id':'no-letters-research-supplied','kind':'none','title':'本轮 EPUB 仅含书信批次，未提供独立研究文章','path':'','status':'not_supplied','usage':'仅依据 14 卷书信原文训练；不虚构研究观点。'},
 {'writer_key':'lu_xun','writer_name':'鲁迅','source_id':'no-luxun-research-supplied','kind':'none','title':'工作区为 25 部鲁迅作品 TXT，未提供独立研究论文','path':'','status':'not_supplied','usage':'仅依据原文统计与规则；既有报告中的模型自评不算研究者观点。'}
]
for it in items:
 p=ROOT/it['path'] if it['path'] else None
 if p and p.exists():
  txt=p.read_text(encoding='utf-8',errors='ignore')
  it.update({'exists':True,'size_bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'cjk_chars':len(re.findall(r'[\u4e00-\u9fff]',txt)),'first_heading':next((l.strip('# ').strip() for l in txt.splitlines() if l.startswith('# ')), '')})
 else:
  it.update({'exists':bool(p) and p.exists() if p else False})
out={'generated_at':datetime.datetime.now().isoformat(timespec='seconds'),'policy':'研究文章是可选规范层；有则提取并标注来源层级，无则仅用原文，不阻塞训练。','sources':items}
path=ROOT/'qinnan/research/source_registry.json'
path.write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
print(path)
for it in items: print(it['writer_key'],it['status'],it.get('cjk_chars',''))
