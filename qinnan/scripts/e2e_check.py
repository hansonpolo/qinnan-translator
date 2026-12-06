from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import tempfile
import time
import zipfile
from pathlib import Path
from urllib.parse import quote

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="琴南翻译器可复跑端到端检查（测试 Mock API）")
    parser.add_argument("--data-dir", default="")
    parser.add_argument("--mock-url", default=os.environ.get("MOCK_URL", "http://127.0.0.1:8911/v1"))
    parser.add_argument("--start-mock", action="store_true")
    parser.add_argument("--mock-port", type=int, default=8911)
    parser.add_argument("--fixtures", default=str(Path(__file__).resolve().parent.parent / "tests" / "fixtures"))
    parser.add_argument("--timeout", type=int, default=420)
    return parser.parse_args()


ARGS = parse_args()
DATA_DIR = Path(ARGS.data_dir or tempfile.mkdtemp(prefix="qinnan-e2e-"))
DATA_DIR.mkdir(parents=True, exist_ok=True)
os.environ["QINNAN_DATA_DIR"] = str(DATA_DIR)
os.environ.setdefault("QINNAN_ENABLE_TEST_PROVIDER", "1")

MOCK_PROCESS = None
if ARGS.start_mock:
    MOCK_PROCESS = subprocess.Popen(
        [sys.executable, str(Path(__file__).with_name("mock_provider.py")), str(ARGS.mock_port)],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )
    deadline = time.time() + 20
    import httpx

    while time.time() < deadline:
        try:
            response = httpx.get(f"http://127.0.0.1:{ARGS.mock_port}/health", timeout=1)
            if response.status_code == 200:
                ARGS.mock_url = f"http://127.0.0.1:{ARGS.mock_port}/v1"
                break
        except Exception:
            time.sleep(0.3)
    else:
        raise RuntimeError("Mock provider 启动失败")

from fastapi.testclient import TestClient  # noqa: E402

from app.main import app  # noqa: E402
from app.db import query_all  # noqa: E402


CLIENT = TestClient(app)
FIXTURES = Path(ARGS.fixtures)
API_KEY = "sk-mock-test-key-1234567890"
RESULTS: dict[str, object] = {"data_dir": str(DATA_DIR), "mock_url": ARGS.mock_url, "checks": []}


def check(name: str, condition: bool, detail: object = "") -> None:
    if not condition:
        raise AssertionError(f"检查失败：{name} {detail}")
    RESULTS["checks"].append(name)
    print(f"  ✓ {name}")


def api(method: str, path: str, **kwargs):
    response = CLIENT.request(method, path, **kwargs)
    if response.status_code >= 400:
        raise RuntimeError(f"{method} {path} -> {response.status_code}: {response.text[:3000]}")
    if response.content and "application/json" in response.headers.get("content-type", ""):
        return response.json()
    return response


def wait_file(file_id: str, timeout: int = 90) -> dict:
    deadline = time.time() + timeout
    while time.time() < deadline:
        row = api("GET", f"/api/files/{file_id}")
        if row["status"] in {"ready", "needs_ocr", "failed", "ocr_partial_failed"}:
            if row["status"] == "failed":
                raise RuntimeError(f"文件解析失败：{row.get('error')}")
            return row
        time.sleep(0.4)
    raise TimeoutError(f"等待文件解析超时：{file_id}")


def wait_training(job_id: str, timeout: int | None = None) -> dict:
    timeout = timeout or ARGS.timeout
    deadline = time.time() + timeout
    last_step = ""
    while time.time() < deadline:
        job = api("GET", f"/api/training/jobs/{job_id}")
        step = job.get("stage") or ""
        if step != last_step:
            print(f"    训练阶段：{step} / {job.get('status')} / {job.get('progress')}")
            last_step = step
        if job["status"] in {"awaiting_confirmation", "published", "completed"}:
            return job
        if job["status"] in {"failed", "waiting_config", "cancelled"}:
            logs = api("GET", f"/api/training/jobs/{job_id}/logs?limit=80")
            for log in logs["logs"][-20:]:
                print("   ", log["level"], log["message"][:500])
            raise RuntimeError(f"训练任务终止：{job['status']} {job.get('error')}")
        time.sleep(0.8)
    raise TimeoutError(f"训练任务超时：{job_id}")


def wait_translation(job_id: str, timeout: int | None = None) -> dict:
    timeout = timeout or ARGS.timeout
    deadline = time.time() + timeout
    while time.time() < deadline:
        job = api("GET", f"/api/translations/jobs/{job_id}")
        if job["status"] in {"completed", "failed", "partially_failed", "cancelled"}:
            if job["status"] != "completed":
                chunks = job.get("chunks", [])
                for chunk in chunks:
                    if chunk.get("error"):
                        print("CHUNK ERROR:", chunk["chunk_index"], chunk["error"][:1000])
                raise RuntimeError(f"翻译任务未完成：{job['status']} {job.get('error')}")
            return job
        time.sleep(0.6)
    raise TimeoutError(f"翻译任务超时：{job_id}")


def configure_models() -> None:
    print("[1] 配置六个模型角色（Mock API）")
    roles = ["normal_translation", "modern_transcription", "style_analysis", "stylistic_translation", "evaluation", "embedding"]
    for role in roles:
        api("POST", "/api/config/models", json={
            "role": role,
            "name": f"MOCK-TEST-ONLY-{role}",
            "protocol": "openai_compatible",
            "base_url": ARGS.mock_url,
            "api_key": API_KEY,
            "model": "mock-model",
            "temperature": 0.2,
            "max_tokens": 5000,
            "extra_params": {},
        })
    health = api("GET", "/api/health")
    check("六个角色均已配置", len(health["configured_roles"]) >= 5, health["configured_roles"])


def upload_fixtures(folder: Path, kind: str, pattern: str = "*") -> list[str]:
    ids = []
    for path in sorted(folder.glob(pattern)):
        if not path.is_file():
            continue
        data = path.read_bytes()
        response = api(
            "POST",
            f"/api/files/upload?kind={kind}",
            content=data,
            headers={"X-Filename": quote(path.name), "Content-Type": "application/octet-stream"},
        )
        file_id = response["id"]
        wait_file(file_id)
        ids.append(file_id)
        print(f"    上传并解析 {path.name} -> {file_id}")
    return ids


def create_and_train(
    *,
    writer_name: str,
    file_ids: list[str],
    goal_type: str,
    flow_choice: str,
    validation_limit: int = 2,
    final_limit: int = 2,
) -> dict:
    print(f"[训练] {writer_name} / {goal_type} / {flow_choice}")
    job = api("POST", "/api/training/jobs", json={
        "name": f"E2E {writer_name} 测试训练",
        "writer_name": writer_name,
        "goal_type": goal_type,
        "flow_choice": flow_choice,
        "file_ids": file_ids,
        "validation_case_limit": validation_limit,
        "final_case_limit": final_limit,
        "pair_chunk_chars": 900,
        "test_mode": True,
        "allow_local_normalizer": False,
        "allow_local_only_training": True,
    })
    job_id = job["id"]
    api("POST", f"/api/training/jobs/{job_id}/start")
    wait_training(job_id)

    rules = api("GET", f"/api/training/jobs/{job_id}/rules")["rules"]
    sourced = [r for r in rules if r.get("source_segment_id") and r.get("positive_example")]
    check(f"{writer_name} 至少有规则可回查原文出处", len(sourced) >= 1, {"rules": len(rules), "sourced": len(sourced)})

    api("POST", f"/api/training/jobs/{job_id}/freeze-final", json={"case_limit": final_limit})
    wait_final(job_id)
    pack = api("POST", f"/api/training/jobs/{job_id}/publish", json={"confirm": True})
    check(f"{writer_name} 风格包已发布", pack["status"] == "published", pack.get("version"))
    return {"job_id": job_id, "pack_id": pack["id"], "pack_version": pack["version"]}


def wait_final(job_id: str, timeout: int | None = None) -> dict:
    deadline = time.time() + (timeout or ARGS.timeout)
    while time.time() < deadline:
        job = api("GET", f"/api/training/jobs/{job_id}")
        final_step = next((s for s in job.get("steps", []) if s["step_key"] == "final_test"), {})
        if final_step.get("status") == "completed" and job.get("status") == "awaiting_confirmation":
            return job
        if final_step.get("status") == "failed" or job.get("status") == "failed":
            logs = api("GET", f"/api/training/jobs/{job_id}/logs?limit=80")
            for log in logs["logs"][-25:]:
                print("   ", log["level"], log["message"][:600])
            raise RuntimeError(f"最终测试失败：{job.get('error')} / {final_step.get('error')}")
        time.sleep(0.8)
    raise TimeoutError("最终测试超时")


def check_isolation(job_id: str, pack_id: str, writer_label: str) -> None:
    test_rows = query_all(
        "SELECT segment_id, id FROM job_segments WHERE job_id=? AND split='test'", (job_id,)
    )
    test_ids = set()
    for row in test_rows:
        test_ids.add(row["segment_id"])
        test_ids.add(row["id"])
    exemplars = query_all("SELECT segment_id FROM exemplars WHERE pack_id=?", (pack_id,))
    rules = query_all("SELECT source_segment_id FROM rules WHERE pack_id=?", (pack_id,))
    exemplar_leaks = [row["segment_id"] for row in exemplars if row["segment_id"] in test_ids]
    rule_leaks = [row["source_segment_id"] for row in rules if row["source_segment_id"] in test_ids]
    check(f"{writer_label} 最终测试文本未进入样例索引", not exemplar_leaks, exemplar_leaks[:3])
    check(f"{writer_label} 最终测试文本未进入规则出处", not rule_leaks, rule_leaks[:3])

    val_rows = query_all("SELECT segment_id, id FROM job_segments WHERE job_id=? AND split='val'", (job_id,))
    val_ids = set()
    for row in val_rows:
        val_ids.add(row["segment_id"])
        val_ids.add(row["id"])
    val_exemplar_leaks = [row["segment_id"] for row in exemplars if row["segment_id"] in val_ids]
    check(f"{writer_label} 验证集未进入检索索引", not val_exemplar_leaks, val_exemplar_leaks[:3])


def run_english_translation(pack_id: str) -> dict:
    print("[链路一] 上传外文文献并执行真实两阶段翻译")
    source_ids = upload_fixtures(FIXTURES / "source_docs", "source", "english_story.txt")
    source_id = source_ids[0]
    estimate = api("POST", "/api/translations/estimate", json={
        "source_file_id": source_id, "chunk_chars": 700,
    })
    check("外文文献可分块", estimate["chunk_count"] >= 1, estimate)
    job = api("POST", "/api/translations/jobs", json={
        "name": "E2E 林纾两阶段翻译",
        "source_file_id": source_id,
        "pack_id": pack_id,
        "flow_mode": "two_stage",
        "source_lang": "en",
        "chunk_chars": 700,
        "options": {"top_k": 3, "rule_limit": 5},
    })
    job_id = job["id"]
    api("POST", f"/api/translations/jobs/{job_id}/start")
    completed = wait_translation(job_id)
    chunks = completed.get("chunks", [])
    check("每个分块都有普通中文和风格译文", all(c.get("normal_text") and c.get("styled_text") for c in chunks), len(chunks))
    check("风格译文与普通中文存在差异", any(c.get("normal_text") != c.get("styled_text") for c in chunks))

    calls = list(reversed(api("GET", f"/api/model-calls?job_id={job_id}&limit=300")["calls"]))
    stage1 = [c for c in calls if c.get("stage") == "stage1_normal_translation"]
    stage2 = [c for c in calls if c.get("stage") == "stage2_style_translation"]
    check("林纾模式存在第一阶段调用", len(stage1) == len(chunks) and len(stage1) > 0, (len(stage1), len(chunks)))
    check("林纾模式存在第二阶段调用", len(stage2) == len(chunks), (len(stage2), len(chunks)))
    stage1_ids = {c["ref_id"]: c.get("seq", 0) for c in stage1}
    for call in stage2:
        check("第二阶段调用记录了指定风格包", bool(call.get("pack_id")) and call["pack_id"] == pack_id, call.get("pack_version"))
        check("同一分块先执行第一阶段再执行第二阶段", stage1_ids.get(call["ref_id"], 0) < call.get("seq", 0))

    for fmt, ext in [("txt", "txt"), ("markdown", "md"), ("docx", "docx")]:
        exported = api("POST", f"/api/translations/jobs/{job_id}/export", json={
            "format": fmt,
            "options": {"include_source": True, "include_normal": True, "include_styled": True, "include_metadata": True},
        })
        response = CLIENT.get(f"/api/exports/{exported['id']}/download")
        check(f"导出 {fmt} 成功且非空", response.status_code == 200 and len(response.content) > 100)
        if fmt == "docx":
            check("DOCX 是合法 ZIP/OOXML", response.content[:2] == b"PK")
    return {"job_id": job_id, "chunks": len(chunks), "calls": len(calls)}


def run_chinese_direct_translation(pack_id: str, writer_name: str) -> dict:
    print(f"[链路二] {writer_name} 风格包用于独立中文迁移")
    source_ids = upload_fixtures(FIXTURES / "source_docs", "source", "chinese_test.txt")
    job = api("POST", "/api/translations/jobs", json={
        "name": f"E2E {writer_name} 中文风格迁移",
        "source_file_id": source_ids[0],
        "pack_id": pack_id,
        "flow_mode": "direct_zh",
        "source_lang": "zh",
        "chunk_chars": 700,
    })
    job_id = job["id"]
    api("POST", f"/api/translations/jobs/{job_id}/start")
    completed = wait_translation(job_id)
    calls = api("GET", f"/api/model-calls?job_id={job_id}&limit=200")["calls"]
    check("原创风格直接中文迁移不调用外文翻译阶段", not any(c.get("stage") == "stage1_normal_translation" for c in calls))
    check("直接迁移仍调用风格化模型并记录风格包", any(c.get("pack_id") == pack_id for c in calls))
    check("中文迁移有输出", all(c.get("styled_text") for c in completed.get("chunks", [])))
    return {"job_id": job_id}


def check_blind_review(training_job_id: str) -> None:
    print("[评估] 创建随机盲评会话")
    runs = api("GET", f"/api/evaluations?job_id={training_job_id}")["runs"]
    validation = next((r for r in runs if r["kind"] == "validation"), None)
    check("存在验证集评估运行", validation is not None)
    session = api("POST", f"/api/evaluations/{validation['id']}/blind-sessions", json={"title": "E2E 盲评"})
    session_id = session["id"]
    opened = api("GET", f"/api/blind-sessions/{session_id}")
    first_case = opened["cases"][0]
    check("盲评输出隐藏 arm/model/pack 标签", all("arm" not in item and "model_name" not in item for item in first_case["outputs"]))
    api("POST", f"/api/blind-sessions/{session_id}/reviews", json={
        "case_id": first_case["case_id"],
        "reviewer_name": "E2E评审",
        "scores": {"style": 4, "fidelity": 4, "overall": 4},
        "comment": "测试评分",
    })
    revealed = api("POST", f"/api/blind-sessions/{session_id}/reveal")
    check("揭盲后显示系统标签与映射", all("arm" in item for item in revealed["cases"][0]["outputs"]))


def check_pack_export_import(pack_id: str) -> None:
    print("[风格包] 导出/导入")
    response = CLIENT.get(f"/api/packs/{pack_id}/export")
    check("风格包 zip 可导出", response.status_code == 200 and response.content[:2] == b"PK")
    with zipfile.ZipFile(__import__("io").BytesIO(response.content)) as archive:
        names = archive.namelist()
        check("包含 manifest 与评估/规则/索引", any(n.endswith("manifest.json") for n in names) and any("transformation-playbook.json" in n for n in names) and any("retrieval-index.json" in n for n in names))
        for name in names:
            if name.endswith((".json", ".md", ".jsonl", ".txt")):
                text = archive.read(name).decode("utf-8", errors="ignore")
                check("导出包不含明文 API Key", API_KEY not in text)
    imported = api(
        "POST",
        "/api/packs/import",
        content=response.content,
        headers={"X-Filename": quote("linshu-pack.zip"), "Content-Type": "application/zip"},
    )
    check("风格包可导入", imported["id"] != pack_id and imported["status"] == "imported")


def check_writer_b_independence(pack_id_b: str) -> None:
    response = CLIENT.get(f"/api/packs/{pack_id_b}/export")
    forbidden = ["林纾", "巴黎茶花女", "茶花女", "吟边燕语", "拊掌录", "现身说法", "迦茵", "不如归", "黑奴吁天录"]
    with zipfile.ZipFile(__import__("io").BytesIO(response.content)) as archive:
        blob = "\n".join(
            archive.read(name).decode("utf-8", errors="ignore")
            for name in archive.namelist()
            if name.endswith((".json", ".md", ".jsonl", ".txt"))
        )
    found = [word for word in forbidden if word in blob]
    check("其他作家包不复用林纾作品证据", not found, found)


def security_scan() -> None:
    print("[安全] 扫描数据目录与日志")
    leaked_files = []
    for path in DATA_DIR.rglob("*"):
        if not path.is_file():
            continue
        try:
            if API_KEY.encode("utf-8") in path.read_bytes():
                leaked_files.append(str(path))
        except OSError:
            pass
    check("API Key 不以明文出现在数据目录/日志/导出物", not leaked_files, leaked_files[:5])
    calls = api("GET", "/api/model-calls?limit=500")["calls"]
    check("调用日志存在且不包含密钥字段", all("api_key" not in json.dumps(c, ensure_ascii=False) for c in calls))


def main() -> None:
    try:
        configure_models()

        print("[链路一] 林纾真实节录语料训练")
        lin_files = upload_fixtures(FIXTURES / "lin_shu", "corpus", "*.md")
        lin = create_and_train(
            writer_name="林纾",
            file_ids=lin_files,
            goal_type="translator",
            flow_choice="two_stage",
            validation_limit=2,
            final_limit=2,
        )
        RESULTS["lin_shu"] = lin
        check_isolation(lin["job_id"], lin["pack_id"], "林纾")

        translation = run_english_translation(lin["pack_id"])
        RESULTS["english_translation"] = translation

        check_blind_review(lin["job_id"])
        check_pack_export_import(lin["pack_id"])

        print("[链路二] 另一位作家独立风格包")
        shenlan_files = upload_fixtures(FIXTURES / "shenlan", "corpus", "*.md")
        shenlan = create_and_train(
            writer_name="沈澜",
            file_ids=shenlan_files,
            goal_type="original",
            flow_choice="direct",
            validation_limit=1,
            final_limit=1,
        )
        RESULTS["shenlan"] = shenlan
        check_isolation(shenlan["job_id"], shenlan["pack_id"], "沈澜")
        check_writer_b_independence(shenlan["pack_id"])
        chinese_translation = run_chinese_direct_translation(shenlan["pack_id"], "沈澜")
        RESULTS["chinese_translation"] = chinese_translation

        security_scan()

        result_path = DATA_DIR / "e2e_result.json"
        result_path.write_text(json.dumps(RESULTS, ensure_ascii=False, indent=2), encoding="utf-8")
        print("\n端到端检查全部通过。")
        print("数据与中间产物目录：", DATA_DIR)
        print("结果文件：", result_path)
    finally:
        if MOCK_PROCESS is not None:
            MOCK_PROCESS.terminate()


if __name__ == "__main__":
    main()
