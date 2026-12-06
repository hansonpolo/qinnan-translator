from __future__ import annotations

import math
import re
from collections import Counter
from typing import Any

from .features import CJK_RE, FUNCTION_WORDS, cjk_len, split_sentences


def text_metrics(text: str) -> dict[str, Any]:
    text = text or ""
    cjk_total = max(1, cjk_len(text))
    sentences = split_sentences(text)
    lengths = [cjk_len(s) for s in sentences if cjk_len(s)]
    punctuation = Counter(ch for ch in text if not CJK_RE.match(ch) and not ch.isalnum() and not ch.isspace())
    particles = {word: text.count(word) for word in FUNCTION_WORDS if text.count(word)}
    four_chars = re.findall(r"[\u4e00-\u9fff]{4}", text)
    dialogue_chars = sum(len(segment) for segment in re.findall(r"[“「『][^”」』]{2,}[”」』]", text))
    return {
        "char_count": len(re.sub(r"\s+", "", text)),
        "cjk_char_count": cjk_len(text),
        "sentence_count": len(sentences),
        "mean_sentence_length": round(sum(lengths) / len(lengths), 2) if lengths else 0,
        "sentence_length_std": round(_std(lengths), 2),
        "punctuation_per_1000": round(sum(punctuation.values()) * 1000 / cjk_total, 2),
        "particle_per_1000": round(sum(particles.values()) * 1000 / cjk_total, 2),
        "modern_particle_per_1000": round(
            sum(text.count(word) for word in ["的", "了", "吗", "呢", "吧", "啊", "我们", "你们", "他们", "这个", "那个"]) * 1000 / cjk_total,
            2,
        ),
        "classical_particle_per_1000": round(
            sum(text.count(word) for word in ["之", "乎", "者", "也", "矣", "焉", "哉", "弗", "勿", "其", "以", "于"]) * 1000 / cjk_total,
            2,
        ),
        "four_char_per_1000": round(len(four_chars) * 1000 / cjk_total, 2),
        "dialogue_ratio": round(dialogue_chars / max(1, len(re.sub(r"\s+", "", text))), 3),
    }


def _std(values: list[int]) -> float:
    if len(values) < 2:
        return 0.0
    mean = sum(values) / len(values)
    return math.sqrt(sum((value - mean) ** 2 for value in values) / len(values))


def char_ngrams(text: str, n: int = 2) -> Counter:
    normalized = "".join(CJK_RE.findall(text or ""))
    return Counter(normalized[i : i + n] for i in range(max(0, len(normalized) - n + 1)))


def ngram_f1(candidate: str, reference: str, n: int = 2) -> dict[str, float]:
    cand = char_ngrams(candidate, n)
    ref = char_ngrams(reference, n)
    if not cand or not ref:
        return {"precision": 0.0, "recall": 0.0, "f1": 0.0}
    overlap = sum((cand & ref).values())
    precision = overlap / max(1, sum(cand.values()))
    recall = overlap / max(1, sum(ref.values()))
    f1 = 2 * precision * recall / max(1e-9, precision + recall)
    return {"precision": round(precision, 4), "recall": round(recall, 4), "f1": round(f1, 4)}


def marker_vector(text: str) -> dict[str, float]:
    total = max(1, cjk_len(text))
    vector = {}
    for marker in FUNCTION_WORDS + ["“", "”", "；", "？", "！", "—", "【", "】"]:
        count = text.count(marker)
        if count:
            vector[marker] = count * 1000 / total
    return vector


def cosine_vectors(left: dict[str, float], right: dict[str, float]) -> float:
    if not left or not right:
        return 0.0
    common = set(left) & set(right)
    dot = sum(left[key] * right[key] for key in common)
    norm_left = math.sqrt(sum(value * value for value in left.values()))
    norm_right = math.sqrt(sum(value * value for value in right.values()))
    if norm_left == 0 or norm_right == 0:
        return 0.0
    return round(dot / (norm_left * norm_right), 4)


def forbidden_pattern_hits(text: str, pack_stats: dict[str, Any] | None = None) -> list[dict[str, Any]]:
    hits = []
    patterns = [
        ("mechanical_classical_stack", r"(?:之乎者也){2,}|[之乎者也矣焉哉]{5,}", "机械堆叠文言虚词"),
        ("modern_internet_tone", r"(?:点赞|打卡|赋能|闭环|情绪价值|绝绝子|yyds)", "出现与文学语料时代/文类不符的现代表达"),
        ("translationese_long_de", r"(?:[^。！？\n]{0,12}的){4,}[^。！？\n]{0,20}", "“的”字链过长，可能有现代翻译腔"),
    ]
    for code, pattern, message in patterns:
        matches = list(re.finditer(pattern, text or ""))
        if matches:
            hits.append(
                {
                    "code": code,
                    "message": message,
                    "count": len(matches),
                    "examples": [(text[max(0, m.start() - 15) : m.end() + 15])[:120] for m in matches[:3]],
                }
            )
    metrics = text_metrics(text)
    target_modern = None
    if pack_stats:
        target_modern = (
            pack_stats.get("modern_particle_per_1000")
            or pack_stats.get("function_words", {}).get("的", {}).get("per_1000_chars")
        )
    if metrics["modern_particle_per_1000"] >= 55 and (not target_modern or metrics["modern_particle_per_1000"] > target_modern * 1.5):
        hits.append(
            {
                "code": "modern_particle_density_high",
                "message": "现代虚词密度偏高，可能残留普通中文/翻译腔。",
                "count": metrics["modern_particle_per_1000"],
                "examples": [],
            }
        )
    target_four = (pack_stats or {}).get("four_character_density_per_1000")
    if target_four and metrics["four_char_per_1000"] > max(80, target_four * 1.8):
        hits.append(
            {
                "code": "four_character_overuse",
                "message": "四字串密度显著高于训练语料，可能存在过度四字化。",
                "count": metrics["four_char_per_1000"],
                "examples": [],
            }
        )
    return hits


def content_retention(input_text: str, output_text: str, glossary: dict[str, str] | list[dict] | None = None) -> dict[str, Any]:
    input_text = input_text or ""
    output_text = output_text or ""
    numbers_in = re.findall(r"\d+(?:[.,]\d+)*|[一二三四五六七八九十百千万零两]+(?:年|月|日|岁|人|里|步|次|回)", input_text)
    latin_in = set(re.findall(r"[A-Za-z][A-Za-z'’\-]+", input_text))
    missing_numbers = [item for item in numbers_in if item not in output_text]
    missing_latin = [item for item in latin_in if item not in output_text]

    terms = []
    if isinstance(glossary, dict):
        terms = [{"source": key, "target": value} for key, value in glossary.items()]
    elif isinstance(glossary, list):
        terms = glossary
    term_issues = []
    term_checked = 0
    for term in terms:
        source = str(term.get("source", "")).strip()
        target = str(term.get("target", "")).strip()
        if not source or not target:
            continue
        if source in input_text:
            term_checked += 1
            if target not in output_text:
                # The target may legitimately use a pronoun; flag only named entities/titles length >= 2.
                if len(target) >= 2:
                    term_issues.append({"source": source, "expected": target, "message": "术语/称谓未以已记录形式出现，需人工确认是否为代词或合理变体。"})
    number_recall = 1 - len(missing_numbers) / max(1, len(numbers_in))
    latin_recall = 1 - len(missing_latin) / max(1, len(latin_in))
    return {
        "number_recall": round(number_recall, 3),
        "latin_recall": round(latin_recall, 3),
        "missing_numbers": missing_numbers[:20],
        "missing_latin": missing_latin[:20],
        "term_checked": term_checked,
        "term_issues": term_issues[:20],
        "score": round(0.5 * number_recall + 0.3 * latin_recall + 0.2 * (1 - min(1, len(term_issues) / max(1, term_checked))), 3),
    }


def rule_evidence(
    input_text: str,
    output_text: str,
    rules: list[dict[str, Any]],
) -> dict[str, Any]:
    hits = []
    misses = []
    not_applicable = 0
    for rule in rules:
        evidence = rule.get("evidence")
        if isinstance(evidence, str):
            import json

            try:
                evidence = json.loads(evidence or "{}")
            except json.JSONDecodeError:
                evidence = {}
        evidence = evidence or {}
        trigger = str(evidence.get("modern_span") or "").strip()
        expected = str(evidence.get("target_span") or "").strip()
        if not trigger or not expected:
            not_applicable += 1
            continue
        if trigger in (input_text or ""):
            if expected in (output_text or ""):
                hits.append({"rule_code": rule.get("rule_code"), "trigger": trigger, "evidence": expected})
            else:
                misses.append(
                    {
                        "rule_code": rule.get("rule_code"),
                        "trigger": trigger,
                        "expected_evidence": expected,
                        "source": f"{rule.get('source_work','')} {rule.get('source_page','')}".strip(),
                        "note": "词形证据未出现；可能是合理的同义/句法变化，需人工复核，不能直接判定规则误用。",
                    }
                )
    return {
        "evidence_hits": hits[:30],
        "evidence_misses": misses[:30],
        "hit_count": len(hits),
        "miss_count": len(misses),
        "non_lexical_rules": not_applicable,
        "note": "词形命中只是规则被使用的弱证据；未命中不等于风格失败，需结合人工评分。",
    }


def evaluate_output(
    *,
    input_text: str,
    output_text: str,
    reference_text: str = "",
    rules: list[dict[str, Any]] | None = None,
    glossary: dict[str, str] | list[dict] | None = None,
    pack_stats: dict[str, Any] | None = None,
) -> dict[str, Any]:
    output_text = output_text or ""
    metrics = text_metrics(output_text)
    reference_metrics = text_metrics(reference_text) if reference_text else {}
    ngram = ngram_f1(output_text, reference_text, 2) if reference_text else {}
    marker_similarity = cosine_vectors(marker_vector(output_text), marker_vector(reference_text)) if reference_text else 0.0
    forbidden = forbidden_pattern_hits(output_text, pack_stats)
    retention = content_retention(input_text, output_text, glossary)
    rule_eval = rule_evidence(input_text, output_text, rules or [])

    length_ratio = round(len(output_text) / max(1, len(input_text or "")), 3)
    penalties = min(0.4, 0.08 * len(forbidden) + 0.05 * len(retention.get("missing_numbers", [])) + 0.03 * len(retention.get("term_issues", [])))
    automated_score = max(
        0,
        min(
            100,
            round(
                100
                * (
                    0.28 * marker_similarity
                    + 0.22 * ngram.get("f1", 0)
                    + 0.20 * retention.get("score", 0)
                    + 0.15 * min(1.0, length_ratio / 1.2 if length_ratio else 0)
                    + 0.15 * (1 - min(1, len(forbidden) / 4))
                    - penalties
                ),
                2,
            ),
        ),
    )
    return {
        "output_metrics": metrics,
        "reference_metrics": reference_metrics,
        "char_bigram_f1": ngram,
        "marker_cosine_to_reference": marker_similarity,
        "length_ratio_to_input": length_ratio,
        "forbidden_hits": forbidden,
        "content_retention": retention,
        "rule_evidence": rule_eval,
        "automated_score": automated_score,
        "automated_score_note": "仅为可复跑的辅助指标，不能替代人工盲评、规则回查和失败案例分析；分数不代表文学质量。",
    }
