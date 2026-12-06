from __future__ import annotations

import hashlib
import json
import shutil
import zipfile
from pathlib import Path
from typing import Any

from ..config import PACK_DIR
from ..db import transaction
from ..analysis.retrieval import build_index_manifest
from ..translation.reference_layers import materialize_reference_layer
from ..util import new_id, redact_secrets, utc_now, write_json, write_text
from . import prompts
from .store import get_job, job_dir, load_job_json_artifact, log


RULE_COLUMNS = [
    "writer_key",
    "rule_code", "name", "trigger_scene", "input_features", "action", "positive_example",
    "modern_example", "source_work", "source_chapter", "source_page", "source_segment_id",
    "support_count", "distinct_works", "period_scope", "genre_scope", "exclusions",
    "counter_examples", "evidence_level", "confidence", "status", "extraction_method",
    "evidence", "created_at", "updated_at",
]
EXEMPLAR_COLUMNS = [
    "segment_id", "pair_id", "modern_text", "target_text", "context_text", "work_title",
    "chapter", "page_start", "page_end", "scene_tags", "period", "genre", "fingerprint", "created_at",
]


def _json_load(value: Any, default: Any) -> Any:
    if isinstance(value, (dict, list)):
        return value
    try:
        return json.loads(value or json.dumps(default, ensure_ascii=False))
    except Exception:
        return default


def _markdown_table(rows: list[dict[str, Any]], columns: list[tuple[str, str]]) -> str:
    if not rows:
        return "（无记录）\n"
    header = "| " + " | ".join(label for _, label in columns) + " |\n"
    sep = "| " + " | ".join("---" for _ in columns) + " |\n"
    lines = [header, sep]
    for row in rows:
        values = []
        for key, _ in columns:
            value = row.get(key, "")
            if isinstance(value, (list, dict)):
                value = json.dumps(value, ensure_ascii=False)
            value = str(value) if value is not None else ""
            value = value.replace("|", "\\|").replace("\n", "<br>")
            values.append(value[:500])
        lines.append("| " + " | ".join(values) + " |")
    return "\n".join(lines) + "\n"


def anti_patterns_for(writer_key: str, writer_name: str, stats: dict[str, Any] | None = None) -> list[dict[str, Any]]:
    patterns = [
        {
            "code": "AP-001",
            "category": "机械文言腔",
            "description": "不得机械堆叠“之乎者也矣焉哉”或四字短语；节奏应来自训练语料的句法证据。",
            "detection": "连续虚词组、四字密度显著高于风格档案时提示。",
            "severity": "high",
        },
        {
            "code": "AP-002",
            "category": "现代翻译腔残留",
            "description": "避免过长“的”字链、欧式从句、空泛连接词和不符合目标语料的现代语气词。",
            "detection": "现代虚词密度、长定语链和句长分布对照风格档案。",
            "severity": "high",
        },
        {
            "code": "AP-003",
            "category": "称谓与术语漂移",
            "description": "同一人物的姓名、字号、称谓、地名和音译形式必须保持前后一致；不得无依据换成现代标准译名。",
            "detection": "术语表、称谓表和跨块一致性检查。",
            "severity": "high",
        },
        {
            "code": "AP-004",
            "category": "无依据增删",
            "description": "不得新增情节、人物、典故、评论或数字，也不得删除影响人物、事件、因果的信息。",
            "detection": "数字/拉丁词保留、内容重叠、人工盲评与失败案例复核。",
            "severity": "blocking",
        },
        {
            "code": "AP-005",
            "category": "通用风格塌缩",
            "description": f"不得只生成任何古典/文艺腔都适用的泛化文本；应使用{writer_name}风格包中的场景规则与样例。",
            "detection": "规则命中率、样例引用、与其他作家包对照评估。",
            "severity": "medium",
        },
        {
            "code": "AP-006",
            "category": "来源污染",
            "description": "不得把编辑注释、后世评论、最终测试文本或未授权待翻译文献加入样例与规则上下文。",
            "detection": "数据隔离、指纹/近重复检查、来源标签与索引构建范围审计。",
            "severity": "blocking",
        },
    ]
    if writer_key == "lin_shu" or writer_name == "林纾":
        patterns.extend(
            [
                {
                    "code": "AP-LIN-001",
                    "category": "林译特征表面化",
                    "description": "不得把林纾模式简化为替换古词；需学习句读重组、对话/叙述处理、称谓、接榫与有语料依据的增删方式。",
                    "detection": "规则必须回查到林译作品、章节/页码与真实例句。",
                    "severity": "high",
                },
                {
                    "code": "AP-LIN-002",
                    "category": "研究评论替代证据",
                    "description": "钱锺书等研究观点只能作为研究假设或评论来源，不能替代林译原文例证。",
                    "detection": "假设与已验证规则分栏；规则卡片必须含原文出处。",
                    "severity": "medium",
                },
            ]
        )
    return patterns


def _next_version(conn, pack_key: str, *, release: bool = False, requested: str = "") -> str:
    if requested:
        return requested
    rows = conn.execute(
        "SELECT version FROM packs WHERE pack_key=? ORDER BY created_at DESC", (pack_key,)
    ).fetchall()
    existing = {row["version"] for row in rows}
    if release:
        for patch in range(0, 100):
            candidate = f"1.0.{patch}" if patch else "1.0.0"
            if candidate not in existing:
                return candidate
    count = len(existing)
    for minor in range(count + 1, count + 100):
        candidate = f"0.{minor}.0"
        if candidate not in existing:
            return candidate
    return new_id("v")


def _copy_rules(conn, job_id: str, pack_id: str) -> list[dict[str, Any]]:
    rows = conn.execute(
        "SELECT * FROM rules WHERE job_id=? AND COALESCE(pack_id,'')='' ORDER BY rule_code",
        (job_id,),
    ).fetchall()
    copied = []
    for row in rows:
        data = dict(row)
        new_rule_id = new_id("rule")
        values = [new_rule_id, job_id, pack_id]
        placeholders = ["?", "?", "?"]
        for column in RULE_COLUMNS:
            values.append(data.get(column))
            placeholders.append("?")
        conn.execute(
            f"INSERT INTO rules(id,job_id,pack_id,{', '.join(RULE_COLUMNS)}) VALUES({', '.join(placeholders)})",
            values,
        )
        new_row = dict(data)
        new_row["id"] = new_rule_id
        new_row["pack_id"] = pack_id
        copied.append(new_row)
    return copied


def _copy_exemplars(conn, job_id: str, pack_id: str) -> list[dict[str, Any]]:
    rows = conn.execute(
        "SELECT * FROM exemplars WHERE job_id=? AND COALESCE(pack_id,'')='' ORDER BY created_at, id",
        (job_id,),
    ).fetchall()
    copied = []
    id_map = {}
    for row in rows:
        data = dict(row)
        new_id_value = new_id("ex")
        id_map[data["id"]] = new_id_value
        values = [new_id_value, job_id, pack_id]
        placeholders = ["?", "?", "?"]
        for column in EXEMPLAR_COLUMNS:
            values.append(data.get(column))
            placeholders.append("?")
        conn.execute(
            f"INSERT INTO exemplars(id,job_id,pack_id,{', '.join(EXEMPLAR_COLUMNS)}) VALUES({', '.join(placeholders)})",
            values,
        )
        new_row = dict(data)
        new_row["id"] = new_id_value
        new_row["pack_id"] = pack_id
        copied.append(new_row)
    return copied


def _model_summary(conn, job_id: str) -> dict[str, Any]:
    rows = conn.execute(
        """SELECT purpose, stage, model, provider_name, protocol, status, COUNT(*) AS calls,
                  SUM(total_tokens) AS tokens, MAX(created_at) AS last_used
           FROM model_calls WHERE job_id=? GROUP BY purpose, stage, model, provider_name, status
           ORDER BY purpose, stage""",
        (job_id,),
    ).fetchall()
    return [dict(row) for row in rows]


def _hash_tree(root: Path, exclude: set[str] | None = None) -> str:
    digest = hashlib.sha256()
    exclude = exclude or set()
    for path in sorted(p for p in root.rglob("*") if p.is_file()):
        rel = path.relative_to(root).as_posix()
        if rel in exclude:
            continue
        digest.update(rel.encode("utf-8"))
        digest.update(path.read_bytes())
    return digest.hexdigest()


def _rule_to_dict(row: dict[str, Any]) -> dict[str, Any]:
    data = dict(row)
    for key in ("evidence",):
        data[key] = _json_load(data.get(key), {})
    data["counter_examples"] = _json_load(data.get("counter_examples"), [])
    return data


def _exemplar_to_dict(row: dict[str, Any]) -> dict[str, Any]:
    data = dict(row)
    data["scene_tags"] = _json_load(data.get("scene_tags"), [])
    return data


def _rules_markdown(rules: list[dict[str, Any]]) -> str:
    lines = ["# 转换规则手册", "", "每条规则均保留语料出处、支持数、反例与证据等级。研究假设不进入核心提示词。", ""]
    ordered = sorted(rules, key=lambda r: (str(r.get("status")), -float(r.get("confidence") or 0), r.get("rule_code", "")))
    for rule in ordered:
        lines.extend(
            [
                f"## {rule.get('rule_code', '')} {rule.get('name', '')}",
                "",
                f"- 状态/证据：`{rule.get('status')}` / `{rule.get('evidence_level')}`；置信度 {rule.get('confidence')}；支持样本 {rule.get('support_count')}，作品 {rule.get('distinct_works')}",
                f"- 触发场景：{rule.get('trigger_scene')}",
                f"- 输入特征：{rule.get('input_features')}",
                f"- 转换动作：{rule.get('action')}",
                f"- 普通中文例：{rule.get('modern_example')}",
                f"- 目标作家原例：{rule.get('positive_example')}",
                f"- 出处：{rule.get('source_work')} {rule.get('source_chapter')} 第 {rule.get('source_page') or '?'} 页；segment_id=`{rule.get('source_segment_id')}`",
                f"- 适用时期/文类：{rule.get('period_scope')} / {rule.get('genre_scope')}",
                f"- 不适用条件：{rule.get('exclusions')}",
                f"- 反例：{json.dumps(rule.get('counter_examples') or [], ensure_ascii=False)[:1200]}",
                f"- 提取方式：{rule.get('extraction_method')}",
                "",
            ]
        )
    return "\n".join(lines)


def _profile_markdown(stats: dict[str, Any], writer_name: str) -> str:
    confidence = stats.get("confidence") or {}
    lines = [
        f"# {writer_name}风格档案（训练集统计）",
        "",
        f"- 有效段落：{stats.get('segment_count', 0)}；中文字数：{stats.get('cjk_char_count', 0)}；句数：{stats.get('sentence_count', 0)}",
        f"- 置信度：{confidence.get('label', '')}（{confidence.get('level', '')}）",
        f"- 句长分布：{json.dumps(stats.get('sentence_length', {}), ensure_ascii=False)}",
        f"- 段长分布：{json.dumps(stats.get('paragraph_length', {}), ensure_ascii=False)}",
        f"- 场景分布：{json.dumps(stats.get('scene_distribution', {}), ensure_ascii=False)}",
        f"- 作品分布：{json.dumps(stats.get('work_distribution', {}), ensure_ascii=False)}",
        "",
        "## 置信度提示",
    ]
    lines.extend(f"- {warning}" for warning in confidence.get("warnings", []))
    distinct = stats.get("distinctiveness_vs_reference") or {}
    lines.extend(["", "## 区别性说明", distinct.get("note", "未提供对照语料。")])
    lines.extend(["", "## 高频特征词（含例句）", ""])
    for item in (stats.get("top_bigrams") or [])[:15]:
        example = item.get("example") or {}
        loc = example.get("locator") or {}
        lines.append(
            f"- `{item.get('term')}` × {item.get('count')}；例：{example.get('text', '')[:120]} "
            f"（{loc.get('work', '')} 第{(loc.get('page_start') or 0) + 1}页）"
        )
    return "\n".join(lines)


def _corpus_markdown(corpus_report: dict[str, Any], split_data: dict[str, Any], leakage: dict[str, Any]) -> str:
    lines = ["# 语料报告与数据隔离", "", "## 总览"]
    for key in ("total_files", "total_raw_chars", "valid_chars", "work_count", "ocr_anomaly_ratio", "excluded_segment_count"):
        lines.append(f"- {key}: {corpus_report.get(key, '')}")
    lines.extend(["", "## 数据划分", json.dumps(split_data.get("summary", {}), ensure_ascii=False, indent=2)])
    lines.extend(["", "## 泄漏检查", json.dumps({k: v for k, v in leakage.items() if k not in {"exact_violations", "near_violations"}}, ensure_ascii=False, indent=2)])
    if leakage.get("exact_violations"):
        lines.extend(["", "### 完全重复", json.dumps(leakage["exact_violations"][:20], ensure_ascii=False, indent=2)])
    if leakage.get("near_violations"):
        lines.extend(["", "### 近重复", json.dumps(leakage["near_violations"][:20], ensure_ascii=False, indent=2)])
    lines.extend(["", "## 文件清单", _markdown_table(corpus_report.get("files", []), [
        ("original_name", "文件"), ("detected_type", "类型"), ("page_count", "页数"),
        ("sha256", "SHA256"), ("status", "状态"), ("duplicate_of", "重复于"),
    ])])
    lines.extend(["", "## 排除内容与理由", _markdown_table(corpus_report.get("excluded_items", [])[:200], [
        ("work_title", "作品"), ("chapter", "章节"), ("page_start", "页"),
        ("content_class", "分类"), ("exclude_reason", "理由"),
    ])])
    return "\n".join(lines)


def build_pack(
    job_id: str,
    *,
    status: str = "candidate",
    version: str = "",
    set_current: bool = True,
    include_reports: bool = True,
) -> dict[str, Any]:
    job = get_job(job_id)
    if not job:
        raise FileNotFoundError(job_id)
    config = json.loads(job.get("config") or "{}")
    pack_key = job.get("writer_key") or f"writer_{new_id('x')[:8]}"
    writer_name = job.get("writer_name") or pack_key

    corpus_report = load_job_json_artifact(job_id, "snapshot_clean", "corpus-report.json", {}) or {}
    split_data = load_job_json_artifact(job_id, "split_leakage", "dataset-split.json", {}) or {}
    leakage = load_job_json_artifact(job_id, "split_leakage", "leakage-report.json", {}) or {}
    stats = load_job_json_artifact(job_id, "statistics", "style-statistics.json", {}) or {}
    qc_report = load_job_json_artifact(job_id, "pseudo_pairs", "pair-qc-report.json", {}) or {}
    verification = load_job_json_artifact(job_id, "rule_verification", "rule-verification-report.json", {}) or {}
    validation_report = load_job_json_artifact(job_id, "validation_calibration", "validation-report.json", None)
    final_report = load_job_json_artifact(job_id, "final_test", "final-test-report.json", None)

    with transaction() as conn:
        pack_version = _next_version(conn, pack_key, release=(status == "published"), requested=version)
        pack_id = new_id("pack")
        root = PACK_DIR / pack_id
        root.mkdir(parents=True, exist_ok=True)
        conn.execute(
            """INSERT INTO packs(id,pack_key,writer_name,writer_key,version,status,root_path,manifest,
               job_id,parent_pack_id,flow_type,generation_mode,test_locked,is_test_artifact,created_at)
               VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            (
                pack_id,
                pack_key,
                writer_name,
                job.get("writer_key", ""),
                pack_version,
                status,
                str(root),
                "{}",
                job_id,
                job.get("current_pack_id", ""),
                job.get("flow_type", ""),
                "{}",
                int(job.get("test_locked") or 0),
                1 if config.get("test_mode") else 0,
                utc_now(),
            ),
        )
        rules = [_rule_to_dict(row) for row in _copy_rules(conn, job_id, pack_id)]
        exemplars = [_exemplar_to_dict(row) for row in _copy_exemplars(conn, job_id, pack_id)]
        model_summary = _model_summary(conn, job_id)
        job_files = [dict(row) for row in conn.execute(
            "SELECT jf.*, f.sha256, f.detected_type, f.page_count, f.status AS file_status FROM job_files jf LEFT JOIN files f ON f.id=jf.file_id WHERE jf.job_id=?",
            (job_id,),
        ).fetchall()]

    # Exemplars and retrieval index.
    exemplar_records = []
    for exemplar in exemplars:
        record = {k: exemplar.get(k) for k in (
            "id", "segment_id", "pair_id", "modern_text", "target_text", "context_text",
            "work_title", "chapter", "page_start", "page_end", "scene_tags", "period", "genre", "fingerprint"
        )}
        exemplar_records.append(record)
    with (root / "exemplars.jsonl").open("w", encoding="utf-8") as handle:
        for record in exemplar_records:
            handle.write(json.dumps(record, ensure_ascii=False) + "\n")

    index_manifest = build_index_manifest(
        exemplar_records,
        backend="local_lexical_v1",
        extra={
            "source_job_id": job_id,
            "note": "索引仅由训练集样例构建；验证集与最终测试集不得进入。",
            "embedding_disclosure": "未配置嵌入模型时使用本地 BM25/字符 n-gram；配置云端嵌入时请求将发送至用户指定服务商。",
        },
    )
    write_json(root / "retrieval-index.json", index_manifest)

    # Rules and profile.
    core_codes = [
        rule["rule_code"]
        for rule in rules
        if rule.get("status") == "verified" and float(rule.get("confidence") or 0) >= float(config.get("rule_min_confidence", 0.55))
    ]
    max_rules = int(config.get("max_rules") or 0)
    if max_rules and len(core_codes) > max_rules:
        ranked = sorted(
            (rule for rule in rules if rule.get("rule_code") in set(core_codes)),
            key=lambda r: (float(r.get("confidence") or 0), int(r.get("support_count") or 0)),
            reverse=True,
        )
        core_codes = [rule["rule_code"] for rule in ranked[:max_rules]]
    playbook = {
        "writer": writer_name,
        "writer_key": pack_key,
        "selection_defaults": {
            "top_k": int(config.get("top_k", 5)),
            "rule_limit": int(config.get("rule_limit", 10)),
            "min_confidence": float(config.get("rule_min_confidence", 0.55)),
            "core_rule_codes": core_codes,
        },
        "rules": rules,
        "research_hypotheses": [rule for rule in rules if rule.get("status") == "hypothesis"],
    }
    write_json(root / "transformation-playbook.json", playbook)
    write_text(root / "transformation-playbook.md", _rules_markdown(rules))
    write_json(root / "rules.json", rules)

    write_json(root / "style-profile.json", stats)
    write_json(root / "style-statistics.json", stats)
    write_text(root / "style-profile.md", _profile_markdown(stats, writer_name))

    combined_corpus = {
        **corpus_report,
        "dataset_split": split_data,
        "leakage_check": leakage,
        "pair_qc_report": qc_report,
        "rule_verification_summary": verification,
        "job_files": job_files,
    }
    write_json(root / "corpus-report.json", combined_corpus)
    write_text(root / "corpus-report.md", _corpus_markdown(corpus_report, split_data, leakage))

    anti_patterns = anti_patterns_for(pack_key, writer_name, stats)
    write_json(root / "anti-patterns.json", anti_patterns)
    write_text(root / "anti-patterns.md", "# 反面约束\n\n" + "\n".join(
        f"## {item['code']} {item['category']}\n- {item['description']}\n- 检测：{item['detection']}\n- 级别：{item['severity']}"
        for item in anti_patterns
    ))

    # Optional writer-specific reference layer. It is additive to the original
    # rules/exemplars/statistics and is materialized only for supported writers.
    reference_layer_summary = materialize_reference_layer(pack_key, root)

    # Prompt templates.
    prompt_dir = root / "prompts"
    prompt_dir.mkdir(exist_ok=True)
    write_text(prompt_dir / "stage1_normal_translation.md", prompts.STAGE1_SYSTEM + "\n\n" + prompts.stage1_user_prompt(source_text="{{SOURCE_TEXT}}"))
    write_text(prompt_dir / "stage2_style_transfer.md", prompts.STAGE2_TEMPLATE)
    write_text(prompt_dir / "modern_transcription.md", prompts.TRANSCRIPTION_SYSTEM + "\n\n" + prompts.transcription_user_prompt("{{WRITER_TEXT}}"))
    write_text(prompt_dir / "rule_extraction.md", prompts.RULE_EXTRACTION_SYSTEM + "\n\n" + prompts.rule_extraction_user_prompt(
        writer_name=writer_name, goal_type=job.get("goal_type", ""), stats_summary={}, pairs=[]
    ))
    write_text(prompt_dir / "evaluation_judge.md", prompts.EVALUATION_JUDGE_SYSTEM)
    write_json(root / "runtime-config.json", {
        "flow_type": job.get("flow_type"),
        "goal_type": job.get("goal_type"),
        "retrieval_top_k": int(config.get("top_k", 5)),
        "rule_limit": int(config.get("rule_limit", 10)),
        "rule_min_confidence": float(config.get("rule_min_confidence", 0.55)),
        "requires_stage1_for_lin": pack_key == "lin_shu",
        "reference_layers": reference_layer_summary,
        "selection_note": "运行时按场景、置信度和检索分数选择规则与样例，不全量塞入上下文。" + ("林纾专用灵魂与译法参考资料例外，必须完整读取。" if pack_key == "lin_shu" else ""),
    })

    # Evaluation reports.
    eval_dir = root / "evaluation"
    eval_dir.mkdir(exist_ok=True)
    if validation_report:
        write_json(eval_dir / "validation-report.json", validation_report)
        write_text(eval_dir / "validation-report.md", _evaluation_markdown("验证集校准报告", validation_report))
    if final_report:
        write_json(eval_dir / "final-test-report.json", final_report)
        write_text(eval_dir / "final-test-report.md", _evaluation_markdown("最终测试报告", final_report))
    if not validation_report and not final_report:
        write_text(eval_dir / "README.md", "评估尚未完成。候选包不得直接视为已发布风格包；需完成验证集校准、冻结后最终测试和人工确认。\n")

    lineage = {
        "training_job_id": job_id,
        "parent_pack_id": job.get("current_pack_id", ""),
        "created_at": utc_now(),
        "training_method": "语料治理、统计、伪平行样本、规则挖掘/模型提取、检索索引与提示词包；不包含模型权重微调。",
        "fine_tuning_performed": False,
        "model_calls": model_summary,
        "job_config_without_secrets": config,
        "steps": [],
        "test_locked": bool(job.get("test_locked")),
        "test_used_for_tuning": bool(job.get("test_used_for_tuning")),
        "source_files": job_files,
    }
    steps = []
    with transaction() as conn:
        for row in conn.execute("SELECT step_key,status,attempts,stats,artifacts,started_at,finished_at FROM job_steps WHERE job_id=? ORDER BY step_order", (job_id,)):
            item = dict(row)
            item["stats"] = _json_load(item.get("stats"), {})
            item["artifacts"] = _json_load(item.get("artifacts"), {})
            steps.append(item)
    lineage["steps"] = steps
    write_json(root / "lineage.json", lineage)

    readme = f"""# {writer_name}风格包 {pack_version}

- pack_key: `{pack_key}`
- 状态: `{status}`
- 流程: `{job.get('flow_type')}`
- 训练任务: `{job_id}`
- 权重微调: 未执行；本包是语料证据、规则、样例索引和提示词的可移植集合。
- API Key: 不包含；导入后需使用自己的模型配置。

## 目录
- `manifest.json`: 版本、语料版本、模型角色、数据划分与组件哈希
- `corpus-report.*`: 清洗、排除、作品清单、隔离与泄漏检查
- `style-profile.*`: 可复跑统计与子风格
- `transformation-playbook.*`: 已验证/候选/案例/假设规则
- `exemplars.jsonl`, `retrieval-index.json`: 仅训练集样例与本地索引
- `anti-patterns.*`: 反面约束
- `prompts/`: 两阶段与训练提示词模板
- `evaluation/`: 验证、最终测试与失败案例
- `lineage.json`: 任务、模型用途、步骤和来源血缘

导入其他琴南翻译器实例后，需检查 manifest 并配置模型。
"""
    write_text(root / "README.md", readme)

    offline_disclosure = bool(config.get("offline_agent_generation"))
    if offline_disclosure:
        write_text(root / "GENERATION_DISCLOSURE.md", """# 生成方式与同源评价披露

- 本轮未配置外部 chat 模型 API，未启动 Mock HTTP 服务器。
- 伪平行转写使用项目内置本地规则转写器（`local-rule-normalizer-v1`），属于合成输入构造工具，不是历史原文。
- 验证/最终测试的四类输出由本轮在项目内构建的本地代理生成器（`offline-agent-rule-v1`、`offline-agent-direct-v1`、`offline-agent-generic-v1`）依据已回查规则证据与本地检索样例生成；`model_calls` 表中没有外部 API 调用记录。
- 这些输出属于**同源自测**：生成、规则归纳、自动指标和报告均来自同一本地环境/代理流程，不构成独立模型评价，也不能替代人工盲评。
- 未进行 SFT、LoRA 或任何模型权重修改。
- 最终测试集未进入规则提取、样例索引或检索库；评估前执行了隔离断言。
""")

    component_hash = _hash_tree(root, exclude={"manifest.json"})
    files_manifest = []
    for path in sorted(p for p in root.rglob("*") if p.is_file() and p.name != "manifest.json"):
        rel = path.relative_to(root).as_posix()
        files_manifest.append({
            "path": rel,
            "size": path.stat().st_size,
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        })
    manifest = {
        "schema": "qinnan-style-pack/v1",
        "pack_id": pack_id,
        "pack_key": pack_key,
        "writer_name": writer_name,
        "writer_key": job.get("writer_key", ""),
        "version": pack_version,
        "status": status,
        "created_at": utc_now(),
        "training_job_id": job_id,
        "parent_pack_id": job.get("current_pack_id", ""),
        "training_method": lineage["training_method"],
        "fine_tuning_performed": False,
        "flow_type": job.get("flow_type"),
        "goal_type": job.get("goal_type"),
        "applicable_scope": config.get("applicable_scope") or "依据语料时期、文类与场景标签；超出范围需人工评估。",
        "corpus_version": {
            "job_id": job_id,
            "files": [
                {k: item.get(k) for k in ("file_id", "original_name", "sha256", "scope")}
                for item in job_files
            ],
            "dataset_summary": split_data.get("summary", {}),
            "dataset_units": split_data.get("units", []),
            "leakage_status": leakage.get("status", ""),
        },
        "models_used": model_summary,
        "offline_agent_generation": offline_disclosure,
        "counts": json.loads(job.get("counts") or "{}"),
        "selection_defaults": playbook["selection_defaults"],
        "reference_layers": reference_layer_summary,
        "core_rule_codes": core_codes,
        "retrieval": {k: v for k, v in index_manifest.items() if k != "document_frequency"},
        "evaluation": {
            "has_validation": bool(validation_report),
            "has_final_test": bool(final_report),
            "validation_summary": (validation_report or {}).get("summary", {}),
            "final_summary": (final_report or {}).get("summary", {}),
        },
        "lineage_path": "lineage.json",
        "files": files_manifest,
        "component_hash": component_hash,
        "secrets_included": False,
        "api_keys_included": False,
        "privacy_note": "本包不包含 API Key、模型服务商凭证或用户账户信息；可能包含用户选择导出的语料摘录与任务元数据。",
    }
    write_json(root / "manifest.json", manifest)
    generation_mode = {
        "fine_tuning_performed": False,
        "model_assisted": bool(model_summary),
        "local_only_training": bool(config.get("allow_local_only_training")),
        "local_normalizer_allowed": bool(config.get("allow_local_normalizer")),
        "explicit_test_mode": bool(config.get("test_mode")),
    }
    with transaction() as conn:
        conn.execute(
            "UPDATE packs SET manifest=?, component_hash=?, generation_mode=? WHERE id=?",
            (json.dumps(manifest, ensure_ascii=False), component_hash, json.dumps(generation_mode, ensure_ascii=False), pack_id),
        )
        if set_current:
            conn.execute(
                "UPDATE training_jobs SET current_pack_id=?, current_pack_version=?, updated_at=? WHERE id=?",
                (pack_id, pack_version, utc_now(), job_id),
            )
    log(job_id, f"生成风格包 {pack_key}@{pack_version}（{status}）：{root}")
    with transaction() as conn:
        row = conn.execute("SELECT * FROM packs WHERE id=?", (pack_id,)).fetchone()
        return dict(row)


def _evaluation_markdown(title: str, report: dict[str, Any]) -> str:
    lines = [f"# {title}", "", json.dumps(report.get("summary", {}), ensure_ascii=False, indent=2), ""]
    for case in (report.get("cases") or [])[:100]:
        lines.extend([
            f"## 案例 {case.get('case_index', '')} / {case.get('source_locator', {})}",
            f"- 输入：{(case.get('input_text') or '')[:500]}",
            f"- 参考译文：{(case.get('reference_text') or '')[:500]}",
        ])
        for output in case.get("outputs", []):
            lines.append(f"### {output.get('arm')} / {output.get('model_name')} / pack={output.get('pack_version')}")
            lines.append((output.get("text") or "")[:1000])
            lines.append(f"指标：{json.dumps(output.get('metrics', {}), ensure_ascii=False)[:1200]}")
        lines.append("")
    failures = report.get("failure_cases") or []
    if failures:
        lines.extend(["# 失败案例", json.dumps(failures[:50], ensure_ascii=False, indent=2)])
    return "\n".join(lines)


REQUIRED_PACK_FILES = [
    "manifest.json",
    "corpus-report.json",
    "style-profile.json",
    "transformation-playbook.json",
    "exemplars.jsonl",
    "retrieval-index.json",
    "anti-patterns.json",
    "prompts/stage2_style_transfer.md",
]


def _safe_extract_zip(zip_path: Path, target_dir: Path) -> None:
    target_dir.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zip_path) as archive:
        for member in archive.namelist():
            normalized = member.replace("\\", "/")
            if normalized.startswith("/") or ".." in Path(normalized).parts:
                raise ValueError(f"非法风格包路径：{member}")
        archive.extractall(target_dir)
    roots = [p for p in target_dir.iterdir() if p.is_dir()]
    if len(roots) == 1 and (roots[0] / "manifest.json").exists():
        nested = roots[0]
        for item in nested.iterdir():
            shutil.move(str(item), str(target_dir / item.name))
        nested.rmdir()


def import_pack(zip_bytes: bytes, filename: str = "pack.zip") -> dict[str, Any]:
    if not zip_bytes:
        raise ValueError("风格包文件为空。")
    import_id = new_id("imp")
    staging = PACK_DIR / f"import_{import_id}"
    staging.mkdir(parents=True, exist_ok=True)
    pack_id = None
    final_root = None
    zip_path = staging / "upload.zip"
    zip_path.write_bytes(zip_bytes)
    try:
        _safe_extract_zip(zip_path, staging)
        manifest_path = staging / "manifest.json"
        if not manifest_path.exists():
            raise ValueError("缺少 manifest.json，不是有效的琴南风格包。")
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        missing = [name for name in REQUIRED_PACK_FILES if not (staging / name).exists()]
        if missing:
            raise ValueError("风格包缺少必要文件：" + "、".join(missing))

        secret_hits = []
        for path in staging.rglob("*"):
            if not path.is_file() or path.suffix.lower() not in {".json", ".md", ".txt", ".jsonl", ".yaml", ".yml"}:
                continue
            text = path.read_text(encoding="utf-8", errors="ignore")
            redacted = redact_secrets(text)
            if redacted != text and ("sk-" in text or "Bearer " in text or "api_key_encrypted" in text):
                secret_hits.append(path.relative_to(staging).as_posix())
        if secret_hits:
            raise ValueError("风格包文本中疑似包含 API Key/凭证字段，已拒绝导入：" + "、".join(secret_hits[:5]))

        pack_key = str(manifest.get("pack_key") or manifest.get("writer_key") or "imported_writer")
        writer_name = str(manifest.get("writer_name") or pack_key)
        writer_key = str(manifest.get("writer_key") or pack_key)
        version = str(manifest.get("version") or "0.0.0-imported")
        pack_id = new_id("pack")
        final_root = PACK_DIR / pack_id
        shutil.move(str(staging), str(final_root))
        # staging directory itself was moved including upload.zip; remove zip from pack root.
        uploaded_zip = final_root / "upload.zip"
        if uploaded_zip.exists():
            uploaded_zip.unlink()

        with transaction() as conn:
            existing = conn.execute(
                "SELECT 1 FROM packs WHERE pack_key=? AND version=?", (pack_key, version)
            ).fetchone()
            if existing:
                version = f"{version}+imp{pack_id[:6]}"
            conn.execute(
                """INSERT INTO packs(id,pack_key,writer_name,writer_key,version,status,root_path,manifest,
                   job_id,parent_pack_id,flow_type,generation_mode,test_locked,is_test_artifact,created_at)
                   VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                (
                    pack_id, pack_key, writer_name, writer_key, version, "imported", str(final_root),
                    json.dumps(manifest, ensure_ascii=False), str(manifest.get("training_job_id") or "imported"),
                    str(manifest.get("pack_id") or ""), manifest.get("flow_type", ""),
                    json.dumps({"imported": True}, ensure_ascii=False), 1 if manifest.get("evaluation", {}).get("has_final_test") else 0,
                    1 if "test" in str(manifest.get("schema", "")) else 0, utc_now(),
                ),
            )
            rules = json.loads((final_root / "rules.json").read_text(encoding="utf-8")) if (final_root / "rules.json").exists() else []
            for rule in rules:
                rule_id = new_id("rule")
                values = [rule_id, "imported", pack_id]
                placeholders = ["?", "?", "?"]
                now = utc_now()
                for column in RULE_COLUMNS:
                    if column in {"created_at", "updated_at"}:
                        value = rule.get(column) or now
                    elif column in {"evidence", "counter_examples"}:
                        raw = rule.get(column)
                        value = raw if isinstance(raw, str) else json.dumps(raw if raw is not None else {}, ensure_ascii=False)
                    else:
                        value = rule.get(column, "")
                    values.append(value)
                    placeholders.append("?")
                conn.execute(
                    f"INSERT INTO rules(id,job_id,pack_id,{', '.join(RULE_COLUMNS)}) VALUES({', '.join(placeholders)})",
                    values,
                )
            exemplar_path = final_root / "exemplars.jsonl"
            if exemplar_path.exists():
                for line in exemplar_path.read_text(encoding="utf-8").splitlines():
                    if not line.strip():
                        continue
                    item = json.loads(line)
                    exemplar_id = new_id("ex")
                    values = [exemplar_id, "imported", pack_id]
                    placeholders = ["?", "?", "?"]
                    for column in EXEMPLAR_COLUMNS:
                        if column == "created_at":
                            value = item.get(column) or utc_now()
                        elif column == "scene_tags":
                            raw = item.get(column) or []
                            value = raw if isinstance(raw, str) else json.dumps(raw, ensure_ascii=False)
                        else:
                            value = item.get(column, "")
                        values.append(value)
                        placeholders.append("?")
                    conn.execute(
                        f"INSERT INTO exemplars(id,job_id,pack_id,{', '.join(EXEMPLAR_COLUMNS)}) VALUES({', '.join(placeholders)})",
                        values,
                    )
            row = conn.execute("SELECT * FROM packs WHERE id=?", (pack_id,)).fetchone()
        from ..translation.runtime import clear_cache

        clear_cache()
        return dict(row)
    except Exception:
        shutil.rmtree(staging, ignore_errors=True)
        if final_root is not None:
            shutil.rmtree(final_root, ignore_errors=True)
        raise
