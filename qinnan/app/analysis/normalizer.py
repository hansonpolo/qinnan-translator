from __future__ import annotations

import re


NORMALIZER_VERSION = "local-rule-normalizer-v1"

PHRASE_REPLACEMENTS = [
    ("岂不甚善", "那不是很好吗"),
    ("何至于是", "怎么会到这个地步"),
    ("无何", "不久"),
    ("未几", "不久"),
    ("既而", "不久以后"),
    ("已而", "随后"),
    ("俄而", "一会儿"),
    ("少时", "一会儿"),
    ("顷刻", "一会儿"),
    ("遂", "于是就"),
    ("乃", "于是就"),
    ("皆", "都"),
    ("弗", "不"),
    ("勿", "不要"),
    ("毋", "不要"),
    ("甚", "很"),
    ("颇", "比较"),
    ("此", "这"),
    ("彼", "那"),
    ("斯", "这"),
    ("何", "什么"),
    ("吾", "我"),
    ("余", "我"),
    ("汝", "你"),
    ("尔", "你"),
    ("曰", "说"),
    ("矣", "了"),
    ("焉", ""),
    ("哉", "啊"),
    ("乎", "吗"),
]


def local_modernize(text: str) -> str:
    """A deliberately simple, non-generative normalizer for offline pipeline tests.

    It is not an LLM and its output must be labelled as synthetic rule-based Chinese.
    Multi-meaning function words may be wrong; QC should flag these pairs.
    """
    output = text or ""
    # Longest/common patterns first.
    output = re.sub(r"何[以故]?", "为什么", output)
    output = re.sub(r"若[^，。！？\n]{0,4}则", "如果……就", output)
    for old, new in PHRASE_REPLACEMENTS:
        output = output.replace(old, new)
    output = re.sub(r"(?<=[\u4e00-\u9fff])之(?=[\u4e00-\u9fff])", "的", output)
    output = re.sub(r"者也", "的", output)
    output = re.sub(r"(?<![一-龥])也(?=[。！？])", "", output)
    output = re.sub(r"\s+", "", output)
    output = output.replace("。", "。\n")
    output = re.sub(r"\n+", "\n", output)
    return output.strip()


LU_XUN_REPLACEMENTS = [
    ("罢了", ""), ("也罢", "也好"), ("而已", ""), ("诚然", "的确"),
    ("横竖", "反正"), ("大抵", "大概"), ("委实", "确实"), ("即刻", "立刻"),
    ("登时", "立刻"), ("方才", "刚才"), ("晓得", "知道"), ("甚么", "什么"),
    ("那末", "那么"), ("倘使", "如果"), ("倘若", "如果"), ("倘然", "如果"),
    ("如斯", "这样"), ("如此", "这样"), ("莫非", "难道"), ("伊", "她"), ("哩", "呢"),
]


def neutralize_lu_xun(text: str) -> str:
    """Conservative early-baihua/Lu Xun marker neutralizer for synthetic pairs."""
    output = (text or "").replace("——", "，")
    protected = {}
    protect_terms = ["总而言之", "久而久之", "之所以", "总之", "之后", "之前", "之间", "之外", "之上", "之下", "之流", "之类", "反之", "加之", "换言之", "似乎", "几乎", "在乎", "于是乎"]
    for i, term in enumerate(protect_terms):
        token = f"\x00PROT{i}\x00"
        protected[token] = term
        output = output.replace(term, token)
    for old, new in LU_XUN_REPLACEMENTS:
        output = output.replace(old, new)
    output = output.replace("然而", "但是").replace("于是", "然后").replace("简直", "实在").replace("究竟", "到底")
    output = re.sub(r"(?<![忘冷却失推退])却(?=[一-鿿])", "倒", output)
    output = re.sub(r"若(?:使|夫|要|能|不|有|是|干)", "如果", output)
    output = re.sub(r"(?<![似几在])乎(?=[。！？?])", "吗", output)
    output = re.sub(r"矣(?=[。！？]|$)", "了", output)
    output = re.sub(r"也(?=[。！？；;，,])", "", output)
    output = re.sub(r"之(?=[一-鿿])", "的", output)
    for token, term in protected.items():
        output = output.replace(token, term)
    output = re.sub(r"(?<=[我你他她伊吾辈等])底(?=[一-鿿])", "的", output)
    output = re.sub(r"(?<![随方利稳即])便(?!宜)", "就", output)
    output = re.sub(r"倘(?=[是若使])?", "如果", output)
    output = output.replace("说道", "说")
    output = re.sub(r"(?<![知街道说云])道(?=[：:“\"])", "说", output)
    output = re.sub(r"(?<![什多那])么(?=[？?])", "吗", output)
    output = re.sub(r"罢(?=[。！？，,；;”\"]|$)", "吧", output)
    output = re.sub(r"[ \t]+", " ", output)
    output = re.sub(r"[，,]\s*([。！？])", r"\1", output)
    output = re.sub(r"\s*\n\s*", "\n", output)
    return output.strip()


def neutralize_for_writer(text: str, writer_key: str = "") -> str:
    if writer_key in {"lu_xun", "luxun", "lu-xun"}:
        return neutralize_lu_xun(text)
    if writer_key in {"hu_shi", "zhu_shenghao_translation", "zhu_shenghao_letters"}:
        return neutralize_lu_xun(text)
    return local_modernize(text)
