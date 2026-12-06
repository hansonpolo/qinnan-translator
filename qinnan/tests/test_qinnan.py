from __future__ import annotations

import io
import json
import os
import socket
import subprocess
import sys
import tempfile
import time
import unittest
import zipfile
from pathlib import Path
from unittest import mock
from urllib.parse import quote

import fitz
from PIL import Image, ImageDraw


ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = Path(tempfile.mkdtemp(prefix="qinnan-test-data-"))
os.environ["QINNAN_DATA_DIR"] = str(DATA_DIR)
os.environ["QINNAN_ENABLE_TEST_PROVIDER"] = "1"
sys.path.insert(0, str(ROOT))

from fastapi.testclient import TestClient  # noqa: E402

from app.main import app  # noqa: E402
from app.db import query_all, transaction  # noqa: E402
from app.parsers.ocr import OCRStatus  # noqa: E402
from app.parsers.service import ocr_file_pages  # noqa: E402
from app.analysis.splitting import assign_dataset, check_leakage  # noqa: E402
from app.training import runner  # noqa: E402


CLIENT = TestClient(app)
FIXTURES = ROOT / "tests" / "fixtures"
API_KEY = "sk-test-secret-key-0123456789"


def free_port() -> int:
    sock = socket.socket()
    sock.bind(("127.0.0.1", 0))
    port = sock.getsockname()[1]
    sock.close()
    return port


MOCK_PORT = free_port()
MOCK_PROCESS = subprocess.Popen(
    [sys.executable, str(ROOT / "scripts" / "mock_provider.py"), str(MOCK_PORT)],
    stdout=open(DATA_DIR / "mock.log", "w", encoding="utf-8"),
    stderr=subprocess.STDOUT,
)
MOCK_URL = f"http://127.0.0.1:{MOCK_PORT}/v1"


def wait_mock() -> None:
    import httpx

    deadline = time.time() + 20
    while time.time() < deadline:
        try:
            if httpx.get(f"http://127.0.0.1:{MOCK_PORT}/health", timeout=1).status_code == 200:
                return
        except Exception:
            time.sleep(0.3)
    raise RuntimeError("mock provider failed to start")


wait_mock()


def api(method: str, path: str, **kwargs):
    response = CLIENT.request(method, path, **kwargs)
    if response.status_code >= 400:
        raise AssertionError(f"{method} {path} -> {response.status_code}: {response.text[:2000]}")
    if response.content and "application/json" in response.headers.get("content-type", ""):
        return response.json()
    return response


def upload(filename: str, data: bytes, kind: str = "corpus") -> dict:
    response = CLIENT.post(
        f"/api/files/upload?kind={kind}&filename={quote(filename)}",
        content=data,
        headers={"X-Filename": quote(filename), "Content-Type": "application/octet-stream"},
    )
    if response.status_code >= 400:
        raise AssertionError(f"upload {filename}: {response.status_code} {response.text}")
    return response.json()


def wait_file(file_id: str, timeout: int = 60, allow_failed: bool = False) -> dict:
    deadline = time.time() + timeout
    while time.time() < deadline:
        row = api("GET", f"/api/files/{file_id}")
        if row["status"] in {"ready", "needs_ocr", "ocr_partial_failed"}:
            return row
        if row["status"] == "failed":
            if allow_failed:
                return row
            raise AssertionError(f"file failed: {row.get('error')}")
        time.sleep(0.3)
    raise TimeoutError(file_id)


def configure_role(role: str) -> dict:
    return api("POST", "/api/config/models", json={
        "role": role,
        "name": f"TEST-MOCK-{role}",
        "base_url": MOCK_URL,
        "api_key": API_KEY,
        "model": "mock-model",
        "temperature": 0.2,
        "max_tokens": 4000,
        "extra_params": {},
    })


for _role in ("normal_translation", "modern_transcription", "style_analysis", "stylistic_translation", "evaluation", "embedding"):
    configure_role(_role)


def make_docx_bytes(paragraphs: list[str]) -> bytes:
    body = "".join(
        f'<w:p><w:r><w:t xml:space="preserve">{p}</w:t></w:r></w:p>'
        for p in paragraphs
    )
    document = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
        f"<w:body>{body}<w:p><w:r><w:br w:type=\"page\"/></w:r></w:p>{body}</w:body></w:document>"
    )
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("[Content_Types].xml", '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="xml" ContentType="application/xml"/><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/></Types>')
        archive.writestr("_rels/.rels", '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/></Relationships>')
        archive.writestr("word/document.xml", document)
    return buffer.getvalue()


def make_text_pdf() -> bytes:
    document = fitz.open()
    page = document.new_page()
    page.insert_text((72, 72), "The old man looked at the river and spoke to his friend. " * 8, fontsize=12)
    buffer = io.BytesIO(document.tobytes())
    document.close()
    return buffer.getvalue()


def make_scanned_pdf(pages: int = 2) -> bytes:
    document = fitz.open()
    for index in range(pages):
        image = Image.new("RGB", (900, 1200), "white")
        draw = ImageDraw.Draw(image)
        draw.rectangle((80, 80, 820, 1120), outline="black", width=4)
        draw.text((120, 160), f"Scanned page {index + 1} Chinese text placeholder", fill="black")
        image_buffer = io.BytesIO()
        image.save(image_buffer, format="PNG")
        page = document.new_page(width=612, height=792)
        page.insert_image(page.rect, stream=image_buffer.getvalue())
    buffer = io.BytesIO(document.tobytes())
    document.close()
    return buffer.getvalue()


class Test01FileParsing(unittest.TestCase):
    def test_text_duplicate_and_markdown_heading(self):
        content = "# 测试作品甲\n\n## 第一章节录（来源：测试 PDF 第1–2页）\n\n吾曰：此测试段落包含完整句式与人物事件。友人弗信，遂往河干。\n\n他说道：我们应当回去，雨已经来了。\n".encode("utf-8")
        first = upload("work_a.md", content, "corpus")
        row = wait_file(first["id"])
        self.assertEqual(row["status"], "ready")
        self.assertGreater(row["metadata"]["segmentation_report"]["included_segment_count"], 0)
        second = upload("work_a_copy.md", content, "corpus")
        self.assertTrue(second["duplicate_of"])

    def test_docx_disguised_as_txt(self):
        data = make_docx_bytes(["这是 DOCX 正文第一段，包含人物与事件。", "这是第二段，对话说道：不要害怕。"])
        row = upload("disguised.txt", data, "corpus")
        result = wait_file(row["id"])
        self.assertEqual(result["detected_type"], "docx")
        report = result["metadata"]["segmentation_report"]
        self.assertGreater(report["included_segment_count"] + report["segment_count"], 0)

    def test_text_pdf_path(self):
        row = upload("text.pdf", make_text_pdf(), "source")
        result = wait_file(row["id"])
        self.assertEqual(result["detected_type"], "pdf_text")
        page = api("GET", f"/api/files/{row['id']}/pages/1")
        self.assertIn("river", page["effective_text"])

    def test_scanned_pdf_manual_correction(self):
        row = upload("scanned.pdf", make_scanned_pdf(1), "source")
        result = wait_file(row["id"])
        self.assertIn(result["status"], {"needs_ocr", "ready"})
        page = api("GET", f"/api/files/{row['id']}/pages/1")
        self.assertEqual(page["effective_text"].strip(), "")
        updated = api("PUT", f"/api/files/{row['id']}/pages/1", json={"text": "人工校订：老者立于河边，与友人言雨将至。"})
        self.assertEqual(updated["status"], "ready")
        segments = query_all("SELECT text_clean FROM segments WHERE file_id=? AND include=1", (row["id"],))
        self.assertTrue(any("人工校订" in s["text_clean"] for s in segments))

    def test_ocr_partial_failure_then_retry(self):
        row = upload("scanned_two.pdf", make_scanned_pdf(2), "corpus")
        wait_file(row["id"])
        available = OCRStatus(True, "mock_engine", ["chi_tra"], "mock")
        with mock.patch("app.parsers.service.ocr_status", return_value=available), \
             mock.patch("app.parsers.service.ocr_image_bytes", side_effect=[RuntimeError("page one failed"), "第二页 OCR 文本：河上有船。"]):
            result = ocr_file_pages(row["id"], only_missing=True)
        self.assertEqual(result["failed"], 1)
        self.assertEqual(result["succeeded"], 1)
        with mock.patch("app.parsers.service.ocr_status", return_value=available), \
             mock.patch("app.parsers.service.ocr_image_bytes", return_value="重试成功：老者曰可归。"):
            retry = ocr_file_pages(row["id"], only_missing=True)
        self.assertEqual(retry["failed"], 0)
        self.assertGreaterEqual(retry["succeeded"], 1)
        pages = query_all("SELECT ocr_status, ocr_text FROM pages WHERE file_id=? ORDER BY page_index", (row["id"],))
        self.assertTrue(any(p["ocr_status"] == "ocr_done" and p["ocr_text"] for p in pages))

    def test_empty_ole_and_corrupt_pdf(self):
        with self.assertRaises(AssertionError):
            upload("empty.txt", b"", "source")
        with self.assertRaises(AssertionError):
            upload("old.doc", b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1rest", "source")
        corrupt = upload("corrupt.pdf", b"%PDF-1.7 broken content", "source")
        row = wait_file(corrupt["id"], allow_failed=True)
        self.assertEqual(row["status"], "failed")

    def test_oversize_limit(self):
        from app import config

        original = config.MAX_UPLOAD_BYTES
        config.MAX_UPLOAD_BYTES = 20
        try:
            response = CLIENT.post(
                "/api/files/upload?kind=source&filename=big.txt",
                content=b"x" * 100,
                headers={"X-Filename": "big.txt"},
            )
            self.assertEqual(response.status_code, 413)
        finally:
            config.MAX_UPLOAD_BYTES = original


LIN_WORKS = {
    "河畔": [
        "吾与友人立于河干，观水波东去。友人曰：日暮矣，盍归乎。吾弗应，默念城中旧事。",
        "有妇人抱子而至，言其夫远行未归。吾甚怜之，遂命从者取金以赠。妇人谢而去。",
        "须臾风雨大作，舟子缆船于柳下。众人皆入亭中，唯老者犹望河面，若有所待。",
    ],
    "灯影": [
        "夜分灯暗，主人剪烛而坐。客问京师风物，吾举所知以告，客甚叹异。",
        "童子捧茶至，器虽旧而洁。窗外有屐声，俄而寂然。吾曰：此巷深而人静，宜读书。",
        "谈次及译文，友人谓其意可通而辞未雅。吾以为然，遂录数语于册，将质之识者。",
    ],
    "山程": [
        "晨起登山，雾塞谷口。舆夫指前村曰：过此则路平。吾强步随之，衣袂尽湿。",
        "道旁有祠，壁间题诗半剥。老僧出迎，具汤饼。食已，雨复至，遂宿祠中。",
        "夜半闻松涛如潮，吾不能寐。念平生所历，悲欢相寻，乃起坐视灯。",
    ],
    "市声": [
        "朝市既开，贩者列肆于街。鱼盐之气，杂以果香。吾与友人行人群中，相失者再。",
        "有胡商陈器，状貌殊异，索价甚昂。译者以土语往复，久之乃成交易。",
        "日暮散市，遗芥满路。群儿逐犬而笑，老妇闭门呼孙。此中情味，正可入文。",
    ],
    "归舟": [
        "归舟甚轻，顺流而下。两岸树色后退如奔马。舟子歌短曲，声入烟水。",
        "友人出酒共酌，论文章法度。吾曰：叙事当有起伏，接笋处不可率。友人颔之。",
        "及岸，月已东升。家人候于门，稚子牵衣问途中所见。吾略述山程，笑语达户内。",
    ],
}


def upload_lin_corpus() -> list[str]:
    ids = []
    for index, (work, paragraphs) in enumerate(LIN_WORKS.items(), start=1):
        text = f"# {work}（林纾风格测试夹具{index}）\n\n## 节录（测试 PDF 第{10 + index}页）\n\n" + "\n\n".join(paragraphs) + "\n"
        row = upload(f"lin_test_{index}_{work}.md", text.encode("utf-8"), "corpus")
        wait_file(row["id"])
        ids.append(row["id"])
    return ids


def create_job(file_ids: list[str], **overrides) -> str:
    payload = {
        "name": overrides.pop("name", "测试训练任务"),
        "writer_name": overrides.pop("writer_name", "林纾"),
        "goal_type": overrides.pop("goal_type", "translator"),
        "flow_choice": overrides.pop("flow_choice", "two_stage"),
        "file_ids": file_ids,
        "validation_case_limit": 1,
        "final_case_limit": 1,
        "pair_chunk_chars": 500,
        "test_mode": True,
    }
    payload.update(overrides)
    job = api("POST", "/api/training/jobs", json=payload)
    return job["id"]


def poll_job(job_id: str, terminal: set[str], timeout: int = 180) -> dict:
    deadline = time.time() + timeout
    last = None
    while time.time() < deadline:
        job = api("GET", f"/api/training/jobs/{job_id}")
        signature = (job["status"], job.get("stage"))
        if signature != last:
            print("job", job["status"], job.get("stage"), job.get("progress"))
            last = signature
        if job["status"] in terminal:
            return job
        time.sleep(0.5)
    raise TimeoutError(f"job {job_id} did not reach {terminal}")


def wait_final(job_id: str, timeout: int = 180) -> dict:
    deadline = time.time() + timeout
    while time.time() < deadline:
        job = api("GET", f"/api/training/jobs/{job_id}")
        step = next((s for s in job["steps"] if s["step_key"] == "final_test"), {})
        if step.get("status") == "completed" and job["status"] == "awaiting_confirmation":
            return job
        if step.get("status") == "failed" or job["status"] == "failed":
            raise AssertionError(f"final failed: {job.get('error')} / {step.get('error')}")
        time.sleep(0.5)
    raise TimeoutError("final test timeout")


class Test02SplitAndLeakage(unittest.TestCase):
    def test_work_split_and_exact_leakage_detection(self):
        segments = []
        for work_index in range(4):
            for para in range(3):
                seg_id = f"s_{work_index}_{para}"
                segments.append({
                    "id": seg_id,
                    "work_id": f"w{work_index}",
                    "work_title": f"作品{work_index}",
                    "chapter": f"第{para + 1}章",
                    "page_start": para,
                    "page_end": para,
                    "para_index": para,
                    "clean_text": f"这是作品{work_index}第{para}段的独特内容，包含人物与事件。" * 2,
                    "fingerprint": f"fp-{work_index}-{para}",
                    "include": 1,
                })
        assignments, units, summary = assign_dataset(segments)
        self.assertEqual(sum(summary["unit_counts"].values()), 4)
        test_works = {u["work_id"] for u in units if u["split"] == "test"}
        train_works = {u["work_id"] for u in units if u["split"] == "train"}
        self.assertTrue(test_works and train_works and test_works.isdisjoint(train_works))
        leakage = check_leakage(segments, {**assignments, "s_0_0": "train", "s_1_0": "test"})
        # Force an exact cross-split duplicate fingerprint.
        segments[1]["fingerprint"] = segments[0]["fingerprint"]
        leakage = check_leakage(segments, {**assignments, "s_0_0": "train", "s_1_0": "test"})
        self.assertGreaterEqual(leakage["exact_violation_count"], 1)


class Test03LinTrainingAndTranslation(unittest.TestCase):
    job_id = ""
    pack_id = ""

    @classmethod
    def setUpClass(cls):
        cls.file_ids = upload_lin_corpus()

    def test_a_pause_for_missing_style_model_then_resume(self):
        roles = api("GET", "/api/config/roles")["roles"]
        style_role = next(r for r in roles if r["role"] == "style_analysis")
        config_id = style_role["config"]["id"]
        api("DELETE", f"/api/config/models/{config_id}")
        self.__class__.job_id = create_job(self.file_ids)
        api("POST", f"/api/training/jobs/{self.job_id}/start")
        job = poll_job(self.job_id, {"waiting_config", "failed"}, timeout=120)
        self.assertEqual(job["status"], "waiting_config", job.get("error"))
        configure_role("style_analysis")
        api("POST", f"/api/training/jobs/{self.job_id}/start")
        job = poll_job(self.job_id, {"awaiting_confirmation", "failed"}, timeout=240)
        self.assertEqual(job["status"], "awaiting_confirmation", job.get("error"))

    def test_b_pairs_rules_and_isolation_records(self):
        pairs = api("GET", f"/api/training/jobs/{self.job_id}/pairs")["pairs"]
        self.assertGreater(len(pairs), 0)
        for pair in pairs:
            self.assertIn("synthetic", pair["metadata"]["input_nature"])
            self.assertEqual(pair["metadata"]["target_nature"], "real_writer_text")
            self.assertTrue(pair["target_text"])
        rules = api("GET", f"/api/training/jobs/{self.job_id}/rules")["rules"]
        sourced = [r for r in rules if r["source_segment_id"] and r["positive_example"] and r["source_work"]]
        self.assertGreater(len(sourced), 0)
        rule = sourced[0]
        self.assertTrue(rule["source_page"] or rule["source_chapter"])
        test_rows = query_all("SELECT segment_id,id FROM job_segments WHERE job_id=? AND split='test'", (self.job_id,))
        test_ids = {row["segment_id"] for row in test_rows} | {row["id"] for row in test_rows}
        exemplars = query_all("SELECT segment_id FROM exemplars WHERE job_id=? AND COALESCE(pack_id,'')=''", (self.job_id,))
        self.assertFalse(any(e["segment_id"] in test_ids for e in exemplars))
        units = api("GET", f"/api/training/jobs/{self.job_id}/units")["units"]
        self.assertTrue(any(u["split"] == "test" and u["fingerprint"] for u in units))

    def test_c_freeze_final_publish_and_block_second_final(self):
        api("POST", f"/api/training/jobs/{self.job_id}/freeze-final", json={"case_limit": 1})
        wait_final(self.job_id)
        published = api("POST", f"/api/training/jobs/{self.job_id}/publish", json={"confirm": True})
        self.__class__.pack_id = published["id"]
        self.assertEqual(published["status"], "published")
        response = CLIENT.post(f"/api/training/jobs/{self.job_id}/freeze-final", json={"case_limit": 1})
        self.assertGreaterEqual(response.status_code, 400)

    def test_d_two_stage_long_text_export_and_order(self):
        long_text = "\n\n".join([
            "The old man stood by the river and spoke to his friend about rain and memory. " * 4,
            "A woman waited at the door with a child while the lamp burned in the wet street. " * 4,
            "They walked slowly past the market where boats rested under the grey evening sky. " * 4,
            "At last they found the house and closed the wooden gate against the rising wind. " * 4,
        ])
        source = upload("long_story.txt", long_text.encode(), "source")
        wait_file(source["id"])
        job = api("POST", "/api/translations/jobs", json={
            "source_file_id": source["id"], "pack_id": self.pack_id,
            "flow_mode": "two_stage", "source_lang": "en", "chunk_chars": 450,
        })
        translation_id = job["id"]
        api("POST", f"/api/translations/jobs/{translation_id}/start")
        deadline = time.time() + 180
        while time.time() < deadline:
            current = api("GET", f"/api/translations/jobs/{translation_id}")
            if current["status"] in {"completed", "failed", "partially_failed"}:
                break
            time.sleep(0.5)
        self.assertEqual(current["status"], "completed", current.get("error"))
        chunks = query_all("SELECT id,chunk_index,normal_text,styled_text FROM translation_chunks WHERE job_id=? ORDER BY chunk_index", (translation_id,))
        self.assertGreaterEqual(len(chunks), 2)
        self.assertTrue(all(c["normal_text"] and c["styled_text"] for c in chunks))
        calls = query_all("SELECT stage,ref_id,pack_id,rowid AS seq FROM model_calls WHERE job_id=? ORDER BY rowid", (translation_id,))
        stage1 = [c for c in calls if c["stage"] == "stage1_normal_translation"]
        stage2 = [c for c in calls if c["stage"] == "stage2_style_translation"]
        self.assertEqual(len(stage1), len(chunks))
        self.assertEqual(len(stage2), len(chunks))
        seq_by_chunk = {c["ref_id"]: c["seq"] for c in stage1}
        for call in stage2:
            self.assertEqual(call["pack_id"], self.pack_id)
            self.assertLess(seq_by_chunk[call["ref_id"]], call["seq"])

        for fmt in ("txt", "markdown", "docx"):
            exported = api("POST", f"/api/translations/jobs/{translation_id}/export", json={
                "format": fmt,
                "options": {"include_source": True, "include_normal": True, "include_styled": True, "include_metadata": True},
            })
            response = CLIENT.get(f"/api/exports/{exported['id']}/download")
            self.assertEqual(response.status_code, 200)
            self.assertGreater(len(response.content), 200)
            if fmt == "docx":
                with zipfile.ZipFile(io.BytesIO(response.content)) as archive:
                    xml = archive.read("word/document.xml").decode("utf-8")
                    self.assertIn("风格译文", xml)
            else:
                text = response.content.decode("utf-8")
                self.assertIn("普通中文", text)

    def test_e_pack_export_import_and_rollback(self):
        response = CLIENT.get(f"/api/packs/{self.pack_id}/export")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content[:2], b"PK")
        imported = api("POST", "/api/packs/import", content=response.content, headers={
            "X-Filename": "pack.zip", "Content-Type": "application/zip",
        })
        self.assertEqual(imported["status"], "imported")
        api("POST", f"/api/packs/{imported['id']}/status", json={"status": "published", "confirm": True})
        packs = api("GET", "/api/packs?writer_key=lin_shu")["packs"]
        self.assertEqual(next(p for p in packs if p["id"] == self.pack_id)["status"], "deprecated")
        api("POST", f"/api/packs/{self.pack_id}/status", json={"status": "published", "confirm": True})
        packs = api("GET", "/api/packs?writer_key=lin_shu")["packs"]
        self.assertEqual(next(p for p in packs if p["id"] == self.pack_id)["status"], "published")

    def test_f_cancel_check(self):
        with transaction() as conn:
            conn.execute("UPDATE training_jobs SET status='cancelling' WHERE id=?", (self.job_id,))
        with self.assertRaises(runner.JobCancelled):
            runner._check_cancel(self.job_id)
        with transaction() as conn:
            conn.execute("UPDATE training_jobs SET status='published' WHERE id=?", (self.job_id,))


class Test04OtherWriterIndependent(unittest.TestCase):
    job_id = ""
    pack_id = ""

    @classmethod
    def setUpClass(cls):
        ids = []
        for path in sorted((FIXTURES / "shenlan").glob("*.md")):
            row = upload(path.name, path.read_bytes(), "corpus")
            wait_file(row["id"])
            ids.append(row["id"])
        cls.file_ids = ids

    def test_a_train_other_writer_and_publish(self):
        self.__class__.job_id = create_job(
            self.file_ids,
            writer_name="沈澜",
            goal_type="original",
            flow_choice="direct",
            name="其他作家独立测试",
        )
        api("POST", f"/api/training/jobs/{self.job_id}/start")
        job = poll_job(self.job_id, {"awaiting_confirmation", "failed"}, timeout=240)
        self.assertEqual(job["status"], "awaiting_confirmation", job.get("error"))
        api("POST", f"/api/training/jobs/{self.job_id}/freeze-final", json={"case_limit": 1})
        wait_final(self.job_id)
        pack = api("POST", f"/api/training/jobs/{self.job_id}/publish", json={"confirm": True})
        self.__class__.pack_id = pack["id"]
        self.assertNotEqual(pack["writer_key"], "lin_shu")

    def test_b_pack_has_independent_evidence_and_changes_output(self):
        response = CLIENT.get(f"/api/packs/{self.pack_id}/export")
        self.assertEqual(response.status_code, 200)
        forbidden = ["林纾", "巴黎茶花女", "茶花女", "吟边燕语", "拊掌录", "迦茵", "黑奴吁天录"]
        with zipfile.ZipFile(io.BytesIO(response.content)) as archive:
            blob = "\n".join(
                archive.read(name).decode("utf-8", errors="ignore")
                for name in archive.namelist()
                if name.endswith((".json", ".md", ".jsonl", ".txt"))
            )
        found = [word for word in forbidden if word in blob]
        self.assertFalse(found, found)

        source = upload("chinese_test.txt", (FIXTURES / "source_docs" / "chinese_test.txt").read_bytes(), "source")
        wait_file(source["id"])
        job = api("POST", "/api/translations/jobs", json={
            "source_file_id": source["id"], "pack_id": self.pack_id,
            "flow_mode": "direct_zh", "source_lang": "zh",
        })
        translation_id = job["id"]
        api("POST", f"/api/translations/jobs/{translation_id}/start")
        deadline = time.time() + 120
        current = {}
        while time.time() < deadline:
            current = api("GET", f"/api/translations/jobs/{translation_id}")
            if current["status"] in {"completed", "failed", "partially_failed"}:
                break
            time.sleep(0.5)
        self.assertEqual(current["status"], "completed", current.get("error"))
        calls = query_all("SELECT stage FROM model_calls WHERE job_id=?", (translation_id,))
        self.assertFalse(any(c["stage"] == "stage1_normal_translation" for c in calls))
        self.assertTrue(any(c["stage"] == "direct_style_transfer" for c in calls))
        chunks = query_all("SELECT styled_text FROM translation_chunks WHERE job_id=?", (translation_id,))
        self.assertTrue(all(c["styled_text"] for c in chunks))

        runs = api("GET", f"/api/evaluations?job_id={self.job_id}")["runs"]
        validation = next(r for r in runs if r["kind"] == "validation")
        detail = api("GET", f"/api/evaluations/{validation['id']}")
        differences = []
        for case in detail["cases"]:
            texts = {o["arm"]: o.get("text", "") for o in case["outputs"]}
            if texts.get("pack") and texts.get("plain"):
                differences.append(texts["pack"] != texts["plain"])
        self.assertTrue(any(differences))


class Test05SecurityAndProviderErrors(unittest.TestCase):
    def test_a_api_key_never_plaintext_in_data_dir(self):
        leaked = []
        for path in DATA_DIR.rglob("*"):
            if path.is_file():
                try:
                    if API_KEY.encode() in path.read_bytes():
                        leaked.append(str(path))
                except OSError:
                    pass
        self.assertFalse(leaked, leaked[:5])
        calls = api("GET", "/api/model-calls?limit=500")["calls"]
        self.assertTrue(calls)
        self.assertFalse(any("api_key" in json.dumps(c, ensure_ascii=False).lower() for c in calls))

    def test_b_provider_401_429_timeout_and_missing_role(self):
        from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
        from app.providers.client import chat_completion
        from app.providers.errors import ModelNotConfiguredError, ProviderCallError

        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *args):
                return

            def do_POST(self):  # noqa: N802
                length = int(self.headers.get("Content-Length") or 0)
                self.rfile.read(length)
                if self.path.startswith("/unauth"):
                    code, message = 401, "invalid api key"
                elif self.path.startswith("/limit"):
                    code, message = 429, "rate limited"
                elif self.path.startswith("/slow"):
                    time.sleep(1.2)
                    code, message = 200, "{}"
                else:
                    code, message = 200, "{}"
                body = json.dumps({"error": {"message": message}}).encode() if code != 200 else b'{"choices":[{"message":{"content":"ok"}}]}'
                self.send_response(code)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(body)

        server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        port = server.server_address[1]
        import threading

        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            for prefix, expected in (("/unauth/v1", "401"), ("/limit/v1", "429")):
                config = api("POST", "/api/config/models", json={
                    "role": "evaluation", "name": f"error-{prefix}", "base_url": f"http://127.0.0.1:{port}{prefix}",
                    "api_key": API_KEY, "model": "mock-model",
                })
                with self.assertRaises(ProviderCallError):
                    chat_completion("evaluation", [{"role": "user", "content": "ping"}], config_id=config["id"], timeout=10)
            slow_config = api("POST", "/api/config/models", json={
                "role": "evaluation", "name": "slow", "base_url": f"http://127.0.0.1:{port}/slow/v1",
                "api_key": API_KEY, "model": "mock-model",
            })
            with self.assertRaises(ProviderCallError):
                chat_completion("evaluation", [{"role": "user", "content": "ping"}], config_id=slow_config["id"], timeout=0.2)
        finally:
            server.shutdown()

        roles = api("GET", "/api/config/roles")["roles"]
        normal = next(r for r in roles if r["role"] == "normal_translation")
        if normal.get("config"):
            api("DELETE", f"/api/config/models/{normal['config']['id']}")
        with self.assertRaises(ModelNotConfiguredError):
            chat_completion("normal_translation", [{"role": "user", "content": "ping"}])
