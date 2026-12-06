from __future__ import annotations

import difflib
import hashlib
import re
import shutil
from pathlib import Path
from typing import Any

from ..config import PROJECT_ROOT


SHARED_REFERENCE_ROOT = PROJECT_ROOT / "research" / "writer_references"
PACK_REFERENCE_DIRNAME = "references"
SUPPORTED_WRITERS = {"lin_shu"}

# The order is intentional: private emotional/persona context first, craft second.
DOCUMENT_SPECS = (
    ("soul_summary", "linshu_soul_summary.md", "林纾灵魂摘要"),
    ("soul_full", "linshu_soul.md", "林纾灵魂全文"),
    ("translation_manual", "linshu_translation_manual.md", "林纾译法参考：原文与林译对照手册"),
)


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _load_documents(directory: Path) -> tuple[dict[str, str], list[dict[str, Any]]]:
    documents: dict[str, str] = {}
    files: list[dict[str, Any]] = []
    for role, filename, label in DOCUMENT_SPECS:
        path = directory / filename
        if not path.is_file():
            return {}, []
        raw = path.read_bytes()
        text = raw.decode("utf-8-sig").strip()
        if not text:
            raise RuntimeError(f"林纾参考层文件为空：{label}（{filename}）。")
        documents[role] = text
        files.append({
            "role": role,
            "label": label,
            "path": f"{PACK_REFERENCE_DIRNAME}/{filename}",
            "chars": len(text),
            "sha256": _sha256(raw),
        })
    return documents, files


def _candidate_directories(writer_key: str, pack_root: Path | None = None):
    if pack_root is not None:
        yield "style_pack", Path(pack_root) / PACK_REFERENCE_DIRNAME
    yield "shared", SHARED_REFERENCE_ROOT / writer_key


def load_reference_layer(writer_key: str, pack_root: Path | None = None) -> dict[str, Any]:
    """Load the complete additive reference layer; never applies it to other writers."""
    if writer_key not in SUPPORTED_WRITERS:
        return {"enabled": False, "required": False, "writer_key": writer_key, "documents": {}, "files": []}

    missing_from_pack: list[str] = []
    for source, directory in _candidate_directories(writer_key, pack_root):
        if source == "style_pack" and not directory.exists():
            continue
        try:
            documents, files = _load_documents(directory)
        except UnicodeDecodeError as exc:
            raise RuntimeError(f"林纾参考层必须使用 UTF-8 编码：{directory}") from exc
        if documents:
            return {
                "enabled": True,
                "required": True,
                "writer_key": writer_key,
                "source": source,
                "documents": documents,
                "files": files,
                "_directory": directory,
            }
        if source == "style_pack":
            missing_from_pack = [filename for _, filename, _ in DOCUMENT_SPECS if not (directory / filename).is_file()]

    detail = f"；风格包内缺少：{'、'.join(missing_from_pack)}" if missing_from_pack else ""
    raise RuntimeError(
        "林纾风格化必须完整读取两份灵魂文件和译法对照手册，但参考层未找到或不完整"
        f"{detail}。请检查 research/writer_references/lin_shu 或风格包 references/ 目录。"
    )


def reference_summary(layer: dict[str, Any] | None) -> dict[str, Any]:
    layer = layer or {}
    return {
        "enabled": bool(layer.get("enabled")),
        "required": bool(layer.get("required")),
        "writer_key": layer.get("writer_key", ""),
        "source": layer.get("source", ""),
        "reading_order": [role for role, _, _ in DOCUMENT_SPECS] if layer.get("enabled") else [],
        "files": list(layer.get("files") or []),
        "output_policy": "灵魂文件仅作内在情感与人格底色，禁止在译文中复述；手册例句不得冒充本次待译原文。",
    }


def reference_system_directive(layer: dict[str, Any] | None) -> str:
    if not (layer or {}).get("enabled"):
        return ""
    return (
        "\n\n【林纾专用参考层硬性约定】\n"
        "用户消息前部依次完整给出灵魂摘要、灵魂全文和译法对照手册。你必须先静默读完三层资料，"
        "再阅读风格包规则，最后处理普通中文输入。灵魂资料只是内在人格与情感底色，不是待译文本，"
        "也不是可添加到译文中的人物经历或事实。最终只输出本段译文及既有标签，不输出阅读心得、"
        "生平、参考资料标题、引用说明或手册例句。"
    )


def build_reference_prompt(layer: dict[str, Any] | None, contract: dict[str, Any] | None = None) -> str:
    if not (layer or {}).get("enabled"):
        return ""
    documents = layer["documents"]
    adaptive = (contract or {}).get("id") == "lin_adaptive_retelling"
    if adaptive:
        mode_rule = (
            "当前为林译式译写/演述模式。手册中的比喻增益、沉默人物台词补足、议论或评点、"
            "场面润饰和有限压缩可以作为主动译法；不得把“有限”理解为一律不做。遇到合适触发点时，"
            "应选择最自然的一种手法使场面活起来，但每段以一处主要增益为度，须合人物、情境与原作情绪。"
            "仍不得新增关键人物、关键事件、数字、因果或结局，不得把古文义法变成现代网文式插科打诨。"
        )
    else:
        mode_rule = (
            "当前为忠实或严格忠实模式。手册只用于句法、虚词、称谓、节奏、场景组织和文体弹性；"
            "不得新增比喻、台词、评点、事实、人物、事件、数字或因果，不得借灵魂资料进行实质增补。"
        )

    parts = [
        "【林纾专用参考层：必须先完整静默阅读，禁止作为译文内容输出】",
        "阅读顺序不可调换：先灵魂摘要，再灵魂全文，再译法对照手册；读完后才阅读后面的风格包资料。",
        "灵魂文件只形成理解人物、节制情感和叙事态度的内在背景。凄惋、血性、孤愤必须与本次文本相合，"
        "不得把每段都写成悲怆，不得把林纾生平、政治立场或自我评价塞进译文。",
        "手册中的“原文”“林译”全部是参考例句，不是本次待译原文；不得照抄、拼接或回答这些例句。",
        mode_rule,
        "无论采用何种模式，都不得输出“我是林纾”“你是林纾”、阅读总结、灵魂文件标题、文件名、"
        "参考层说明或对资料来源的评述。",
        "\n【第一层：林纾灵魂摘要（仅内在底色，禁止复述）】\n" + documents["soul_summary"],
        "\n【第二层：林纾灵魂全文（仅内在底色，禁止复述）】\n" + documents["soul_full"],
        "\n【第三层：林纾译法参考手册（指导译法，例句不是本次输入）】\n" + documents["translation_manual"],
        "\n【三层参考资料已完整列毕。现在才进入风格包规则与本次普通中文输入；不要复述上述资料。】\n",
    ]
    return "\n\n".join(parts)


def _normalized_cjk(text: str) -> str:
    return "".join(re.findall(r"[\u4e00-\u9fffA-Za-z0-9]", text or ""))


def audit_reference_leakage(text: str, layer: dict[str, Any] | None, input_text: str = "") -> dict[str, Any]:
    """Detect reference discussion/reuse, without flagging text genuinely present in the input."""
    if not (layer or {}).get("enabled"):
        return {"checked": False, "passed": True, "violations": []}
    output = text or ""
    source_input = input_text or ""
    violations: list[dict[str, Any]] = []
    markers = (
        "你是林纾", "我是林纾", "林纾灵魂", "灵魂文件", "linshu_soul",
        "林纾译法参考", "原文与林译对照手册", "先读灵魂", "参考层",
        "读书则生，不则入棺", "先让这个人的一生在你心里过一遍",
    )
    for marker in markers:
        if marker.lower() in output.lower() and marker.lower() not in source_input.lower():
            violations.append({"code": "explicit_reference_discussion", "match_length": len(marker)})
            break

    normalized_output = _normalized_cjk(output)
    normalized_input = _normalized_cjk(source_input)
    if normalized_output:
        for role in ("soul_summary", "soul_full"):
            source = _normalized_cjk(layer["documents"].get(role, ""))
            if not source:
                continue
            match = difflib.SequenceMatcher(None, normalized_output, source, autojunk=False).find_longest_match()
            matched_text = normalized_output[match.a:match.a + match.size]
            if match.size >= 18 and matched_text not in normalized_input:
                violations.append({"code": f"{role}_verbatim_overlap", "match_length": match.size})
    # Deduplicate by code while retaining the strongest match.
    strongest: dict[str, dict[str, Any]] = {}
    for item in violations:
        old = strongest.get(item["code"])
        if not old or item["match_length"] > old["match_length"]:
            strongest[item["code"]] = item
    return {"checked": True, "passed": not strongest, "violations": list(strongest.values())}


def reference_files_for_export(writer_key: str, pack_root: Path) -> list[tuple[str, Path]]:
    """Return pack-local files, or shared files for legacy packs, without modifying the old pack."""
    if writer_key not in SUPPORTED_WRITERS:
        return []
    layer = load_reference_layer(writer_key, pack_root)
    directory = layer["_directory"]
    return [(item["path"], directory / Path(item["path"]).name) for item in layer["files"]]


def materialize_reference_layer(writer_key: str, pack_root: Path) -> dict[str, Any]:
    """Copy the shared layer into newly generated packs so future exports are self-contained."""
    if writer_key not in SUPPORTED_WRITERS:
        return reference_summary(None)
    shared = SHARED_REFERENCE_ROOT / writer_key
    documents, _ = _load_documents(shared)
    if not documents:
        raise RuntimeError(f"无法生成林纾风格包：共享参考层不完整（{shared}）。")
    target = Path(pack_root) / PACK_REFERENCE_DIRNAME
    target.mkdir(parents=True, exist_ok=True)
    for _, filename, _ in DOCUMENT_SPECS:
        shutil.copyfile(shared / filename, target / filename)
    return reference_summary(load_reference_layer(writer_key, pack_root))
