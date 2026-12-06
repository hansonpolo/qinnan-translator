from __future__ import annotations

import math
import re
from collections import Counter
from typing import Any


CJK_RUN_RE = re.compile(r"[\u4e00-\u9fff]+")
LATIN_WORD_RE = re.compile(r"[a-z0-9][a-z0-9'’\-_]+")


def tokenize(text: str) -> list[str]:
    text = (text or "").lower()
    tokens: list[str] = []
    for run in CJK_RUN_RE.findall(text):
        tokens.extend(list(run))
        if len(run) >= 2:
            tokens.extend(run[i : i + 2] for i in range(len(run) - 1))
    tokens.extend(LATIN_WORD_RE.findall(text))
    return tokens


def _scenes(item: dict[str, Any]) -> list[str]:
    raw = item.get("scene_tags") or item.get("scenes") or "[]"
    if isinstance(raw, list):
        return [str(x) for x in raw]
    import json

    try:
        value = json.loads(raw or "[]")
        return [str(x) for x in value] if isinstance(value, list) else []
    except Exception:
        return []


class LexicalRetriever:
    def __init__(
        self,
        exemplars: list[dict[str, Any]],
        *,
        vectors: dict[str, list[float]] | None = None,
        k1: float = 1.5,
        b: float = 0.75,
    ) -> None:
        self.exemplars = exemplars
        self.by_id = {str(item.get("id") or item.get("exemplar_id")): item for item in exemplars}
        self.vectors = vectors or {}
        self.k1 = k1
        self.b = b
        self.doc_tokens: dict[str, list[str]] = {}
        self.doc_len: dict[str, int] = {}
        self.df: Counter = Counter()
        self.avgdl = 0.0
        self._build()

    def _searchable(self, item: dict[str, Any]) -> str:
        modern = item.get("modern_text") or ""
        target = item.get("target_text") or item.get("text") or ""
        scenes = " ".join(_scenes(item))
        # Weight the synthetic modern input and scene labels more heavily because runtime queries are modern Chinese.
        return f"{modern}\n{modern}\n{scenes} {scenes}\n{target}"

    def _build(self) -> None:
        total_len = 0
        for item in self.exemplars:
            exemplar_id = str(item.get("id") or item.get("exemplar_id"))
            tokens = tokenize(self._searchable(item))
            self.doc_tokens[exemplar_id] = tokens
            self.doc_len[exemplar_id] = len(tokens)
            total_len += len(tokens)
            for term in set(tokens):
                self.df[term] += 1
        self.avgdl = total_len / max(1, len(self.exemplars))

    def _idf(self, term: str) -> float:
        n = max(1, len(self.exemplars))
        df = self.df.get(term, 0)
        return math.log(1.0 + (n - df + 0.5) / (df + 0.5))

    @staticmethod
    def _cosine(left: list[float], right: list[float]) -> float:
        if not left or not right or len(left) != len(right):
            return 0.0
        dot = sum(a * b for a, b in zip(left, right))
        norm_a = math.sqrt(sum(a * a for a in left))
        norm_b = math.sqrt(sum(b * b for b in right))
        if norm_a == 0 or norm_b == 0:
            return 0.0
        return dot / (norm_a * norm_b)

    def search(
        self,
        query: str,
        *,
        query_vector: list[float] | None = None,
        scene_tags: list[str] | None = None,
        top_k: int = 5,
    ) -> list[dict[str, Any]]:
        query_terms = tokenize(query)
        query_counter = Counter(query_terms)
        scene_set = set(scene_tags or [])
        scores: dict[str, float] = {}
        matched: dict[str, list[str]] = {}

        for exemplar_id, tokens in self.doc_tokens.items():
            if not tokens:
                continue
            tf = Counter(tokens)
            score = 0.0
            matched_terms = []
            for term, query_freq in query_counter.items():
                if term not in tf:
                    continue
                freq = tf[term]
                denom = freq + self.k1 * (1 - self.b + self.b * self.doc_len[exemplar_id] / max(1e-9, self.avgdl))
                score += self._idf(term) * (freq * (self.k1 + 1)) / denom * query_freq
                if term not in matched_terms and len(term) > 1:
                    matched_terms.append(term)
            item = self.by_id.get(exemplar_id, {})
            overlap = scene_set.intersection(_scenes(item))
            if overlap:
                score *= 1.0 + 0.12 * len(overlap)
            if score > 0:
                scores[exemplar_id] = score
                matched[exemplar_id] = matched_terms[:12]

        max_lexical = max(scores.values()) if scores else 1.0
        vector_scores: dict[str, float] = {}
        if query_vector and self.vectors:
            for exemplar_id, vector in self.vectors.items():
                similarity = self._cosine(query_vector, vector)
                if similarity > 0:
                    vector_scores[exemplar_id] = similarity

        results = []
        all_ids = set(scores) | set(vector_scores)
        for exemplar_id in all_ids:
            lexical_norm = scores.get(exemplar_id, 0.0) / max(1e-9, max_lexical)
            vector_score = vector_scores.get(exemplar_id, 0.0)
            if query_vector and self.vectors:
                final_score = 0.45 * lexical_norm + 0.55 * max(0.0, vector_score)
                backend = "hybrid_embedding_lexical"
            else:
                final_score = lexical_norm
                backend = "local_lexical_v1"
            item = self.by_id.get(exemplar_id, {})
            overlap = sorted(scene_set.intersection(_scenes(item)))
            results.append(
                {
                    "exemplar_id": exemplar_id,
                    "id": exemplar_id,
                    "score": round(final_score, 5),
                    "lexical_score": round(lexical_norm, 5),
                    "vector_score": round(vector_score, 5),
                    "matched_terms": matched.get(exemplar_id, []),
                    "scene_overlap": overlap,
                    "backend": backend,
                    "work_title": item.get("work_title", ""),
                    "chapter": item.get("chapter", ""),
                    "page_start": item.get("page_start", 0),
                    "page_end": item.get("page_end", 0),
                }
            )
        results.sort(key=lambda row: row["score"], reverse=True)
        return results[: max(1, int(top_k))]


def build_index_manifest(
    exemplars: list[dict[str, Any]],
    *,
    backend: str = "local_lexical_v1",
    embedding_model: str = "",
    extra: dict[str, Any] | None = None,
) -> dict[str, Any]:
    retriever = LexicalRetriever(exemplars)
    return {
        "backend": backend,
        "tokenizer": "cjk-unigram+bigram+latin-word/v1",
        "ranking": "BM25 with scene boost; optional embedding cosine fusion",
        "embedding_model": embedding_model,
        "document_count": len(exemplars),
        "average_document_length": round(retriever.avgdl, 2),
        "document_lengths": retriever.doc_len,
        "document_ids": [str(item.get("id") or item.get("exemplar_id")) for item in exemplars],
        "document_frequency": dict(retriever.df.most_common()),
        "extra": extra or {},
    }
