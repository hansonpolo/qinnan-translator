from __future__ import annotations
import os, tempfile, pathlib, unittest, json

DATA = pathlib.Path(tempfile.mkdtemp(prefix="qinnan-research-test-"))
os.environ["QINNAN_DATA_DIR"] = str(DATA)
os.environ["QINNAN_ENABLE_TEST_PROVIDER"] = "0"

from fastapi.testclient import TestClient  # noqa: E402
from app.main import app  # noqa: E402
from app.db import init_db, transaction  # noqa: E402
from app.config import PACK_DIR  # noqa: E402

init_db()
CLIENT = TestClient(app)

class ResearchApiTests(unittest.TestCase):
    def test_linshu_research_layer_and_modes(self):
        r = CLIENT.get("/api/research", params={"writer_key": "lin_shu", "generation_mode": "adaptive"})
        self.assertEqual(r.status_code, 200, r.text)
        data = r.json()
        self.assertTrue(data["available"])
        self.assertGreaterEqual(len(data["layer"]["rules"]), 10)
        rule = data["layer"]["rules"][0]
        self.assertTrue(rule["evidence_quotes"][0]["quote"])
        self.assertIn("line_start", rule["evidence_quotes"][0])
        self.assertEqual(data["mode_contract"]["id"], "lin_adaptive_retelling")
        self.assertIn("RR-LIN-01", data["mode_contract"]["enabled_research_rule_ids"])

    def test_other_writer_optional_layer(self):
        r = CLIENT.get("/api/research", params={"writer_key": "lu_xun"})
        self.assertEqual(r.status_code, 200)
        data = r.json()
        self.assertFalse(data["available"])
        self.assertTrue(data["sources"])

    def test_generation_modes(self):
        r = CLIENT.get("/api/research/generation-modes", params={"writer_key": "lin_shu"})
        self.assertEqual(r.status_code, 200)
        ids = {m["id"] for m in r.json()["modes"]}
        self.assertIn("faithful_translation", ids)
        self.assertIn("lin_adaptive_retelling", ids)

    def test_pack_file_content_and_traversal(self):
        pack_id = "pack_test_research_file"
        root = PACK_DIR / pack_id
        (root / "evaluation").mkdir(parents=True, exist_ok=True)
        (root / "evaluation" / "report.md").write_text("# report\nok", encoding="utf-8")
        with transaction() as conn:
            conn.execute(
                """INSERT INTO packs(id,pack_key,writer_name,writer_key,version,status,root_path,manifest,job_id,created_at)
                   VALUES(?,?,?,?,?,?,?,?,?,?)""",
                (pack_id, "lin_shu", "林纾", "lin_shu", "test", "candidate", str(root), "{}", "imported-test", "2026-11-21"),
            )
        ok = CLIENT.get(f"/api/packs/{pack_id}/file-content", params={"path": "evaluation/report.md"})
        self.assertEqual(ok.status_code, 200, ok.text)
        self.assertIn("ok", ok.json()["content"])
        bad = CLIENT.get(f"/api/packs/{pack_id}/file-content", params={"path": "../../../../etc/passwd"})
        self.assertIn(bad.status_code, (400, 404))

if __name__ == "__main__":
    unittest.main()
