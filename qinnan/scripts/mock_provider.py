from __future__ import annotations

import hashlib
import json
import re
import sys
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from app.analysis.normalizer import local_modernize  # noqa: E402


B_MODERNIZE = {
    "我记得": "我想起",
    "便是": "就是",
    "此刻": "现在",
    "沉默": "安静",
    "须臾": "一会儿",
}


def mock_modernize(text: str) -> str:
    output = text or ""
    for old, new in B_MODERNIZE.items():
        output = output.replace(old, new)
    return local_modernize(output)


def extract_between(text: str, start_marker: str, end_marker: str = "") -> str:
    start = text.find(start_marker)
    if start < 0:
        return ""
    start += len(start_marker)
    if end_marker:
        end = text.find(end_marker, start)
        if end >= 0:
            return text[start:end].strip()
    return text[start:].strip()


def extract_rule_mappings(prompt: str) -> list[tuple[str, str]]:
    mappings = re.findall(r"[“\"]([^”\"]{1,24})[”\"]\s*(?:→|->)\s*[“\"]([^”\"]{1,32})[”\"]", prompt)
    # Deduplicate and prefer longer source spans.
    seen = set()
    result = []
    for source, target in mappings:
        source = source.strip()
        target = target.strip()
        if not source or source == target or (source, target) in seen:
            continue
        seen.add((source, target))
        result.append((source, target))
    result.sort(key=lambda item: len(item[0]), reverse=True)
    return result[:40]


def apply_mappings(text: str, mappings: list[tuple[str, str]]) -> str:
    output = text
    for source, target in mappings:
        if source in output:
            output = output.replace(source, target)
    return output


def generic_style(text: str) -> str:
    mappings = [
        ("我们", "吾等"), ("我", "吾"), ("他", "彼"), ("她", "伊"), ("说", "曰"),
        ("很", "甚"), ("非常", "甚"), ("现在", "此时"), ("就是", "即"), ("不要", "勿"),
        ("害怕", "惧"), ("已经", "既"), ("知道", "知"), ("朋友", "友"), ("女人", "妇人"),
        ("孩子", "稚子"), ("河", "河"), ("雨", "雨"), ("灯", "灯"), ("夜", "夜"),
        ("。", "。"),
    ]
    return apply_mappings(text, mappings)


def pack_style(prompt: str, text: str) -> str:
    mappings = extract_rule_mappings(prompt)
    output = apply_mappings(text, mappings)
    # Ensure pack-specific evidence is visibly used even when rule spans are contextual.
    if "沈澜" in prompt:
        for source, target in [("我想起", "我记得"), ("就是", "便是"), ("现在", "此刻")]:
            output = output.replace(source, target)
    elif "林纾" in prompt or "lin_shu" in prompt:
        output = generic_style(output)
    return output


def first_pair_evidence(prompt: str) -> dict[str, str]:
    pair_id = re.search(r'"pair_id":\s*"([^"]+)"', prompt)
    segment_id = re.search(r'"segment_id":\s*"([^"]+)"', prompt)
    work = re.search(r'"work":\s*"([^"]*)"', prompt)
    chapter = re.search(r'"chapter":\s*"([^"]*)"', prompt)
    page = re.search(r'"page":\s*"?([^",}]+)"?', prompt)
    modern = re.search(r'"modern_input":\s*"(.*?)",\s*"real_target"', prompt, re.DOTALL)
    target = re.search(r'"real_target":\s*"(.*?)"\s*}\s*,?\s*(?:\{|\])', prompt, re.DOTALL)

    def unescape(value: str) -> str:
        try:
            return json.loads('"' + value + '"')
        except Exception:
            return value.replace("\\n", "\n").replace('\\"', '"')

    return {
        "pair_id": pair_id.group(1) if pair_id else "mock-pair",
        "segment_id": segment_id.group(1) if segment_id else "mock-segment",
        "work": work.group(1) if work else "测试作品",
        "chapter": chapter.group(1) if chapter else "测试章节",
        "page": (page.group(1).strip() if page else "1"),
        "modern": unescape(modern.group(1)) if modern else "普通中文例句",
        "target": unescape(target.group(1)) if target else "作家风格例句",
    }


STAGE1_TRANSLATION = """老人望着河水，对朋友说道：“不要害怕。我想起我们现在就是应当回去的时候，在大雨来之前。”
妇人从门口答道：“我已经知道这份悲伤很久了。让孩子留在我身边。”
他们慢慢走过潮湿的街道。一盏灯在窗里亮着，夜于是安静下来。"""


class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt: str, *args) -> None:
        # Keep test server output quiet; never log Authorization headers.
        return

    def _send(self, status: int, payload: dict | list) -> None:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:  # noqa: N802
        if self.path.endswith("/health"):
            self._send(200, {"ok": True, "mock": True})
        else:
            self._send(404, {"error": "not found"})

    def do_POST(self) -> None:  # noqa: N802
        if not (self.path.endswith("/chat/completions") or self.path.endswith("/embeddings")):
            self._send(404, {"error": {"message": "mock endpoint not found", "type": "not_found"}})
            return
        auth = self.headers.get("Authorization", "")
        if not auth.startswith("Bearer "):
            self._send(401, {"error": {"message": "missing bearer key (mock)"}})
            return
        length = int(self.headers.get("Content-Length") or 0)
        raw = self.rfile.read(length) if length else b"{}"
        try:
            payload = json.loads(raw.decode("utf-8") or "{}")
        except json.JSONDecodeError:
            self._send(400, {"error": {"message": "invalid JSON"}})
            return
        model = payload.get("model") or "mock-model"

        if self.path.endswith("/embeddings"):
            texts = payload.get("input") or []
            if isinstance(texts, str):
                texts = [texts]
            vectors = []
            for index, text in enumerate(texts):
                digest = hashlib.sha256((text or "").encode("utf-8")).digest()
                vector = [((digest[i % len(digest)] / 255.0) * 2 - 1) for i in range(32)]
                vectors.append({"object": "embedding", "index": index, "embedding": vector})
            self._send(200, {"object": "list", "data": vectors, "model": model, "usage": {"total_tokens": sum(len(t) for t in texts)}})
            return

        messages = payload.get("messages") or []
        system = "\n".join(m.get("content", "") for m in messages if m.get("role") == "system")
        user = "\n".join(m.get("content", "") for m in messages if m.get("role") == "user")
        content = self._compose(system, user + "\n" + system)
        prompt_tokens = max(1, len(system + user) // 2)
        completion_tokens = max(1, len(content) // 2)
        self._send(200, {
            "id": "chatcmpl-mock-" + hashlib.md5(str(time.time_ns()).encode()).hexdigest()[:10],
            "object": "chat.completion",
            "created": int(time.time()),
            "model": model,
            "choices": [{"index": 0, "message": {"role": "assistant", "content": content}, "finish_reason": "stop"}],
            "usage": {"prompt_tokens": prompt_tokens, "completion_tokens": completion_tokens, "total_tokens": prompt_tokens + completion_tokens},
        })

    def _compose(self, system: str, combined: str) -> str:
        if "规则提取助手" in combined or "候选规则" in combined:
            evidence = first_pair_evidence(combined)
            rule = {
                "rule_code": "LLM-MOCK-001",
                "name": "模型候选：对话与叙述表达重组（Mock 证据回查）",
                "trigger_scene": "对话/叙述",
                "input_features": "普通中文中出现对话标记、常用代词或语气词时。",
                "action": "在不改变信息的前提下，按训练样例的句法节奏、称谓和语气重组；必须回查所给真实例句。",
                "positive_example": evidence["target"][:500],
                "modern_example": evidence["modern"][:500],
                "source_work": evidence["work"],
                "source_chapter": evidence["chapter"],
                "source_page": evidence["page"],
                "source_segment_id": evidence["segment_id"],
                "support_count": 1,
                "period_scope": "未标注",
                "genre_scope": "测试夹具",
                "exclusions": "不得改变人物、事件、数字和因果；孤立样本仅作案例。",
                "counter_examples": [],
                "evidence_level": "case_only",
                "confidence": 0.3,
            }
            return "```json\n" + json.dumps({"rules": [rule]}, ensure_ascii=False) + "\n```"

        if "普通中文转写" in combined or "伪平行" in combined:
            source = extract_between(combined, "作家原文：", "请转写为普通现代中文")
            modern = mock_modernize(source)
            return f"<现代中文>\n{modern}\n</现代中文>\n<警告>Mock 转写：仅用于自动化测试。</警告>"

        if "第一阶段普通翻译模型" in combined:
            return (
                "<翻译>\n" + STAGE1_TRANSLATION + "\n</翻译>\n"
                "<术语>\nold man=老人\nwoman=妇人\nchild=孩子\n</术语>\n"
                "<摘要>老人与朋友在河边担心下雨；妇人带孩子留在门口；三人经过湿街，夜灯亮起。</摘要>\n"
                "<警告>Mock 普通翻译，仅用于端到端测试。</警告>"
            )

        if "第二阶段风格化翻译模型" in combined:
            input_text = extract_between(
                combined,
                "普通中文输入（唯一内容依据）】",
                "\n\n生成要求",
            )
            styled = pack_style(combined, input_text)
            return (
                "<译文>\n" + styled + "\n</译文>\n"
                "<称谓>\n老人=老者\n妇人=妇人\n孩子=稚子\n</称谓>\n"
                "<一致性说明>Mock 已读取并应用请求中的规则与样例编号；仅用于集成测试。</一致性说明>"
            )

        if "直接模仿作家" in combined:
            input_text = combined
            return generic_style(input_text)

        if "通用的文学化" in combined:
            return generic_style(combined)

        if "独立评价模型" in combined:
            return json.dumps({
                "scores": {
                    "A": {"style": 3, "fidelity": 4, "scene_fit": 3, "consistency": 4, "reason": "mock A"},
                    "B": {"style": 4, "fidelity": 4, "scene_fit": 4, "consistency": 4, "reason": "mock B"},
                    "C": {"style": 2, "fidelity": 4, "scene_fit": 3, "consistency": 3, "reason": "mock C"},
                    "D": {"style": 5, "fidelity": 4, "scene_fit": 5, "consistency": 4, "reason": "mock D"},
                },
                "reason": "Mock 评价仅用于测试评价链路，不能作为真实文学判断。",
                "failure_cases": [],
            }, ensure_ascii=False)

        return "Mock provider received an unrecognized role. " + combined[:200]


def main() -> None:
    port = int(sys.argv[1] if len(sys.argv) > 1 else __import__("os").environ.get("MOCK_PORT", "8911"))
    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print(f"mock provider listening on http://127.0.0.1:{port}/v1", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()
