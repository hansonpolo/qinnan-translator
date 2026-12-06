from __future__ import annotations

import re
from collections import Counter, defaultdict
from statistics import mean, median, pstdev
from typing import Any


CJK_RE = re.compile(r"[\u4e00-\u9fff]")
SENTENCE_RE = re.compile(r"[^。！？!?；;\n]+[。！？!?；;]?")
FOUR_CHAR_RE = re.compile(r"[\u4e00-\u9fff]{4}")
LATIN_RE = re.compile(r"[A-Za-z][A-Za-z'’\-]+")
DIGIT_RE = re.compile(r"\d+(?:[.,]\d+)*")

FUNCTION_WORDS = [
    "之", "乎", "者", "也", "矣", "焉", "哉", "耳", "耶", "欤", "夫", "盖", "故", "遂", "乃", "其",
    "以", "于", "则", "而", "若", "如", "为", "所", "何", "孰", "勿", "弗", "毋", "未", "皆", "甚",
    "的", "了", "吗", "呢", "吧", "啊", "呀", "嘛", "呗", "这", "那", "他", "她", "它", "们", "是",
    "在", "和", "与", "着", "过", "就", "都", "很", "非常", "因为", "所以", "但是", "然后", "现在",
]
APPELLATION_RE = re.compile(
    r"[一-龥]{1,5}(?:先生|夫人|女郎|小姐|姑娘|公子|先生|君|翁|客|氏|伯|侯|公|卿|奴|儿|者|僧|道|将|王|妃|太子|伯爵|男爵|子爵|老爷|少爷|太太|婆婆|娘子|官人)"
)


def cjk_len(text: str) -> int:
    return len(CJK_RE.findall(text or ""))


def split_sentences(text: str) -> list[str]:
    sentences = [item.strip() for item in SENTENCE_RE.findall(text or "") if cjk_len(item) >= 2 or len(item.strip()) >= 3]
    return sentences or ([text.strip()] if text and text.strip() else [])


def locator(segment: dict[str, Any]) -> dict[str, Any]:
    metadata = segment.get("metadata")
    if isinstance(metadata, str):
        import json

        try:
            metadata = json.loads(metadata or "{}")
        except json.JSONDecodeError:
            metadata = {}
    return {
        "segment_id": segment.get("segment_id") or segment.get("id", ""),
        "job_segment_id": segment.get("id", ""),
        "file_id": segment.get("file_id", ""),
        "work_id": segment.get("work_id", ""),
        "work": segment.get("work_title", ""),
        "chapter": segment.get("chapter", ""),
        "page_start": segment.get("page_start", 0),
        "page_end": segment.get("page_end", 0),
        "source_mode": (metadata or {}).get("source_mode", ""),
    }


def _quantiles(values: list[float]) -> dict[str, float]:
    if not values:
        return {"mean": 0, "median": 0, "stdev": 0, "p10": 0, "p90": 0}
    ordered = sorted(values)
    def quantile(q: float) -> float:
        index = min(len(ordered) - 1, max(0, int(round((len(ordered) - 1) * q))))
        return ordered[index]
    return {
        "mean": round(mean(values), 2),
        "median": round(median(values), 2),
        "stdev": round(pstdev(values), 2) if len(values) > 1 else 0,
        "p10": round(quantile(0.1), 2),
        "p90": round(quantile(0.9), 2),
    }


def _ngrams(sequences: list[str], n: int) -> Counter:
    counter: Counter = Counter()
    for sequence in sequences:
        if len(sequence) < n:
            continue
        for index in range(len(sequence) - n + 1):
            gram = sequence[index : index + n]
            if CJK_RE.fullmatch(gram):
                counter[gram] += 1
    return counter


def _example_for_term(term: str, segments: list[dict[str, Any]], limit: int = 100) -> dict[str, Any]:
    for segment in segments[: max(1, limit)]:
        text = segment.get("clean_text") or segment.get("text_clean") or ""
        position = text.find(term)
        if position >= 0:
            start = max(0, position - 24)
            end = min(len(text), position + len(term) + 36)
            return {"text": text[start:end], "locator": locator(segment)}
    return {}


def _distribution(segments: list[dict[str, Any]], key: str) -> dict[str, int]:
    counter: Counter = Counter()
    for segment in segments:
        value = segment.get(key) or "未标注"
        counter[str(value)] += 1
    return dict(counter.most_common())


def compute_feature_block(segments: list[dict[str, Any]], *, include_ngrams: bool = True) -> dict[str, Any]:
    texts = [segment.get("clean_text") or segment.get("text_clean") or "" for segment in segments]
    joined = "\n".join(texts)
    total_cjk = max(1, cjk_len(joined))
    sentences: list[str] = []
    sentence_lengths: list[int] = []
    paragraph_lengths: list[int] = []
    punctuation: Counter = Counter()
    scene_counts: Counter = Counter()
    appellations: Counter = Counter()
    latin_tokens: Counter = Counter()
    digit_tokens: Counter = Counter()
    source_modes: Counter = Counter()

    for segment, text in zip(segments, texts):
        paragraph_lengths.append(cjk_len(text))
        segment_sentences = split_sentences(text)
        sentences.extend(segment_sentences)
        sentence_lengths.extend(cjk_len(sentence) for sentence in segment_sentences if cjk_len(sentence) > 0)
        for char in text:
            if not CJK_RE.match(char) and not char.isalnum() and not char.isspace():
                punctuation[char] += 1
        for tag in _scene_tags(segment):
            scene_counts[tag] += 1
        for match in APPELLATION_RE.findall(text):
            appellations[match] += 1
        for token in LATIN_RE.findall(text):
            latin_tokens[token] += 1
        for token in DIGIT_RE.findall(text):
            digit_tokens[token] += 1
        source_modes[locator(segment).get("source_mode") or "unknown"] += 1

    function_freq = {}
    for word in FUNCTION_WORDS:
        count = joined.count(word)
        if count:
            function_freq[word] = {
                "count": count,
                "per_1000_chars": round(count * 1000 / total_cjk, 3),
                "example": _example_for_term(word, segments),
            }

    result: dict[str, Any] = {
        "segment_count": len(segments),
        "char_count": len(re.sub(r"\s+", "", joined)),
        "cjk_char_count": total_cjk if joined.strip() else 0,
        "sentence_count": len(sentences),
        "sentence_length": _quantiles(sentence_lengths),
        "paragraph_length": _quantiles([length for length in paragraph_lengths if length > 0]),
        "punctuation_per_1000_chars": {
            char: round(count * 1000 / total_cjk, 2)
            for char, count in punctuation.most_common(30)
        },
        "punctuation_counts": dict(punctuation.most_common(40)),
        "function_words": dict(sorted(function_freq.items(), key=lambda item: item[1]["count"], reverse=True)[:40]),
        "scene_distribution": dict(scene_counts.most_common()),
        "appellations": [
            {"term": term, "count": count, "example": _example_for_term(term, segments)}
            for term, count in appellations.most_common(25)
        ],
        "latin_tokens": dict(latin_tokens.most_common(20)),
        "number_forms": dict(digit_tokens.most_common(20)),
        "source_mode_distribution": dict(source_modes),
    }

    if include_ngrams:
        sequences = ["".join(CJK_RE.findall(text)) for text in texts]
        bigrams = _ngrams(sequences, 2)
        trigrams = _ngrams(sequences, 3)
        four_grams = _ngrams(sequences, 4)
        repeated_four = Counter({gram: count for gram, count in four_grams.items() if count >= 2})
        result["top_bigrams"] = [
            {"term": term, "count": count, "example": _example_for_term(term, segments)}
            for term, count in bigrams.most_common(25)
        ]
        result["top_trigrams"] = [
            {"term": term, "count": count, "example": _example_for_term(term, segments)}
            for term, count in trigrams.most_common(20)
        ]
        result["four_character_density_per_1000"] = round(
            sum(len(FOUR_CHAR_RE.findall(text)) for text in texts) * 1000 / total_cjk, 2
        )
        result["repeated_four_grams"] = [
            {"term": term, "count": count, "example": _example_for_term(term, segments)}
            for term, count in repeated_four.most_common(25)
        ]
    return result


def _scene_tags(segment: dict[str, Any]) -> list[str]:
    raw = segment.get("scene_tags") or "[]"
    if isinstance(raw, list):
        return raw
    import json

    try:
        value = json.loads(raw or "[]")
        return value if isinstance(value, list) else []
    except json.JSONDecodeError:
        return []


def chapter_edges(segments: list[dict[str, Any]], limit: int = 30) -> dict[str, list[dict[str, Any]]]:
    ordered = sorted(
        segments,
        key=lambda item: (
            str(item.get("file_id", "")),
            int(item.get("page_start", 0) or 0),
            int(item.get("para_index", 0) or 0),
        ),
    )
    openings = []
    endings = []
    current_chapter = None
    current_segments: list[dict] = []

    def flush(chapter: str, items: list[dict]) -> None:
        if not items:
            return
        first = items[0]
        last = items[-1]
        first_sentences = split_sentences(first.get("clean_text") or "")
        last_sentences = split_sentences(last.get("clean_text") or "")
        openings.append(
            {
                "chapter": chapter or first.get("chapter", ""),
                "text": (first_sentences[0] if first_sentences else "")[:220],
                "locator": locator(first),
            }
        )
        endings.append(
            {
                "chapter": chapter or last.get("chapter", ""),
                "text": (last_sentences[-1] if last_sentences else "")[:220],
                "locator": locator(last),
            }
        )

    for segment in ordered:
        chapter = segment.get("chapter") or "未分章"
        if current_chapter is None:
            current_chapter = chapter
        if chapter != current_chapter:
            flush(current_chapter, current_segments)
            current_chapter = chapter
            current_segments = []
        current_segments.append(segment)
    flush(current_chapter, current_segments)
    return {"openings": openings[:limit], "endings": endings[:limit]}


def confidence_guidance(total_chars: int, work_count: int, segment_count: int) -> dict[str, Any]:
    warnings = []
    if total_chars < 30000:
        level = "low"
        label = "低置信度/试验性"
        warnings.append("有效语料少于约 3 万字，通常只适合试验和人工校准；这些字数阈值仅为经验提示，不是科学门槛。")
    elif total_chars < 200000:
        level = "medium"
        label = "基础可用"
        warnings.append("约 5–20 万字，可验证规则提取与检索式生成是否有效；仍需检查作品与文类覆盖。")
    elif total_chars <= 500000:
        level = "high"
        label = "相对稳定候选"
        warnings.append("约 20–50 万字且覆盖若干部同类型作品时，更适合形成稳定的提示词/检索式风格包。")
    else:
        level = "large_corpus_review"
        label = "大体量，优先检查均衡性"
        warnings.append("超过 50 万字不应单纯追求数量；请优先检查版本、OCR、文类、时期和作品覆盖是否均衡。")
    if work_count < 2:
        level = "low"
        label = "低置信度/作品覆盖不足"
        warnings.append("可识别作品数量少于 2，规则可能来自单部作品题材，不能声称跨作品普遍适用。")
    if segment_count < 20:
        warnings.append("有效段落数量较少，统计分布可能不稳定。")
    return {"level": level, "label": label, "warnings": warnings, "threshold_note": "经验性产品引导，不是普遍适用的科学阈值或硬性训练门槛。"}


def compute_statistics(segments: list[dict[str, Any]], *, reference_segments: list[dict[str, Any]] | None = None) -> dict[str, Any]:
    segments = [segment for segment in segments if (segment.get("clean_text") or "").strip()]
    overall = compute_feature_block(segments)
    overall["confidence"] = confidence_guidance(
        overall["cjk_char_count"],
        len({segment.get("work_id") or segment.get("work_title") for segment in segments}),
        len(segments),
    )
    overall["work_distribution"] = _distribution(segments, "work_title")
    overall["chapter_distribution"] = _distribution(segments, "chapter")
    overall["period_distribution"] = _distribution(segments, "period") if any(segment.get("period") for segment in segments) else {"未标注时期": len(segments)}
    overall["genre_distribution"] = _distribution(segments, "genre") if any(segment.get("genre") for segment in segments) else {"未标注文类": len(segments)}
    overall["chapter_edges"] = chapter_edges(segments)

    scene_profiles = {}
    for scene in sorted({tag for segment in segments for tag in _scene_tags(segment)}):
        subset = [segment for segment in segments if scene in _scene_tags(segment)]
        if len(subset) >= 3:
            block = compute_feature_block(subset, include_ngrams=False)
            block["segment_count"] = len(subset)
            scene_profiles[scene] = block
    overall["scene_profiles"] = scene_profiles

    work_profiles = {}
    by_work: dict[str, list[dict]] = defaultdict(list)
    for segment in segments:
        by_work[segment.get("work_title") or "未命名作品"].append(segment)
    for work, subset in by_work.items():
        if len(subset) >= 3:
            work_profiles[work] = {
                **compute_feature_block(subset, include_ngrams=False),
                "locator_example": locator(subset[0]),
            }
    overall["work_profiles"] = work_profiles

    if reference_segments:
        overall["distinctiveness_vs_reference"] = compare_reference(segments, reference_segments)
    else:
        overall["distinctiveness_vs_reference"] = {
            "available": False,
            "note": "未提供其他译者、通用文言或同期作家对照语料；当前高频词只能说明语料内部特征，不能单独证明其区别于通用文言或其他近代译者。",
        }
    return overall


def compare_reference(target_segments: list[dict[str, Any]], reference_segments: list[dict[str, Any]]) -> dict[str, Any]:
    markers = FUNCTION_WORDS + [
        "吾", "余", "汝", "尔", "彼", "此", "弗", "勿", "毋", "焉", "哉", "耶", "欤",
        "我们", "你们", "他们", "这个", "那个", "已经", "可以", "应该", "非常", "觉得",
    ]
    target_text = "\n".join(s.get("clean_text") or "" for s in target_segments)
    ref_text = "\n".join(s.get("clean_text") or "" for s in reference_segments)
    target_total = max(1, cjk_len(target_text))
    ref_total = max(1, cjk_len(ref_text))
    rows = []
    for marker in dict.fromkeys(markers):
        target_count = target_text.count(marker)
        ref_count = ref_text.count(marker)
        target_rate = target_count * 1000 / target_total
        ref_rate = ref_count * 1000 / ref_total
        if target_count + ref_count >= 3:
            rows.append(
                {
                    "marker": marker,
                    "target_per_1000": round(target_rate, 3),
                    "reference_per_1000": round(ref_rate, 3),
                    "log_rate_ratio": round(__import__("math").log((target_rate + 0.1) / (ref_rate + 0.1)), 3),
                    "target_example": _example_for_term(marker, target_segments),
                }
            )
    rows.sort(key=lambda row: abs(row["log_rate_ratio"]), reverse=True)
    return {
        "available": True,
        "reference_segment_count": len(reference_segments),
        "markers": rows[:40],
        "note": "频率差异仅说明相对对照语料的显著标记，仍需结合原文例句与规则回查。",
    }
