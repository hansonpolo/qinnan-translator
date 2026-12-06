from __future__ import annotations

import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock


TEST_DATA = Path(tempfile.mkdtemp(prefix="qinnan-reference-layer-test-"))
os.environ["QINNAN_DATA_DIR"] = str(TEST_DATA)
os.environ["QINNAN_ENABLE_TEST_PROVIDER"] = "0"

from app.config import PACK_DIR  # noqa: E402
from app.db import init_db, transaction  # noqa: E402
from app.translation import runtime  # noqa: E402
from app.translation.reference_layers import (  # noqa: E402
    DOCUMENT_SPECS,
    SHARED_REFERENCE_ROOT,
    audit_reference_leakage,
    build_reference_prompt,
    load_reference_layer,
    materialize_reference_layer,
    reference_files_for_export,
)


init_db()


def make_pack(writer_key: str, label: str, legacy_linux_path: bool = False) -> str:
    pack_id = f"pack_reference_{label}"
    root = PACK_DIR / pack_id
    root.mkdir(parents=True, exist_ok=True)
    (root / "transformation-playbook.json").write_text(json.dumps({"rules": [], "selection_defaults": {}}), encoding="utf-8")
    (root / "anti-patterns.json").write_text("[]", encoding="utf-8")
    (root / "style-profile.json").write_text("{}", encoding="utf-8")
    (root / "style-profile.md").write_text("# test profile", encoding="utf-8")
    (root / "retrieval-index.json").write_text("{}", encoding="utf-8")
    writer_name = "林纾" if writer_key == "lin_shu" else "测试作家"
    stored_root = "/mnt/definitely-not-on-windows/" + pack_id if legacy_linux_path else str(root)
    with transaction() as conn:
        conn.execute(
            """INSERT INTO packs(id,pack_key,writer_name,writer_key,version,status,root_path,manifest,job_id,flow_type,created_at)
               VALUES(?,?,?,?,?,?,?,?,?,?,?)""",
            (pack_id, writer_key, writer_name, writer_key, f"test-{label}", "published", stored_root, "{}", "imported-test", "two_stage_required" if writer_key == "lin_shu" else "direct_available", "2026-12-06"),
        )
    runtime.clear_cache(pack_id)
    return pack_id


class ReferenceLayerTests(unittest.TestCase):
    def test_shared_documents_complete_and_ordered(self):
        layer = load_reference_layer("lin_shu")
        self.assertTrue(layer["enabled"])
        self.assertEqual(len(layer["files"]), 3)
        prompt = build_reference_prompt(layer, {"id": "lin_adaptive_retelling"})
        positions = [prompt.index(layer["documents"][role]) for role, _, _ in DOCUMENT_SPECS]
        self.assertEqual(positions, sorted(positions))
        self.assertIn("不得把“有限”理解为一律不做", prompt)
        faithful = build_reference_prompt(layer, {"id": "faithful_translation"})
        self.assertIn("不得新增比喻、台词、评点", faithful)

    def test_leakage_audit(self):
        layer = load_reference_layer("lin_shu")
        leaking = "<译文>你生于1852年11月8日，福建闽县一个小商人家里。</译文>"
        clean = "<译文>老者临河而立，曰：雨将至矣，盍归乎？</译文>"
        self.assertFalse(audit_reference_leakage(leaking, layer)["passed"])
        self.assertTrue(audit_reference_leakage(clean, layer)["passed"])
        self.assertTrue(audit_reference_leakage(leaking, layer, input_text=leaking)["passed"])

    def test_style_call_reads_full_layer_and_uses_legacy_pack_fallback(self):
        pack_id = make_pack("lin_shu", "lin_full", legacy_linux_path=True)
        captured = []

        def fake_chat(role, messages, **kwargs):
            captured.append(messages)
            return {
                "text": "<译文>老者曰：雨将至矣，盍归乎？</译文><称谓></称谓><一致性说明>ok</一致性说明>",
                "call_id": "call-lin", "model": "mock", "config_id": "cfg", "provider_name": "mock",
            }

        with mock.patch.object(runtime, "chat_completion", side_effect=fake_chat):
            result = runtime.style_transfer(
                pack_id=pack_id, modern_text="老人说，快要下雨了，我们回去吧。",
                job_id="", ref_id="case-lin", generation_mode="lin_adaptive_retelling",
            )
        self.assertEqual(len(captured), 1)
        messages = captured[0]
        user = next(m["content"] for m in messages if m["role"] == "user")
        system = next(m["content"] for m in messages if m["role"] == "system")
        layer = load_reference_layer("lin_shu")
        for role, _, _ in DOCUMENT_SPECS:
            self.assertIn(layer["documents"][role], user)
        self.assertLess(user.index(layer["documents"]["soul_full"]), user.index(layer["documents"]["translation_manual"]))
        self.assertLess(user.index(layer["documents"]["translation_manual"]), user.index("老人说，快要下雨了，我们回去吧。"))
        self.assertIn("林纾专用参考层硬性约定", system)
        self.assertTrue(result["reference_layer"]["enabled"])
        self.assertEqual(len(result["reference_layer"]["files"]), 3)
        self.assertTrue(result["reference_audit"]["passed"])
        self.assertEqual(result["reference_audit"]["retry_count"], 0)

    def test_other_writer_unchanged(self):
        pack_id = make_pack("writer_other", "other")
        captured = []

        def fake_chat(role, messages, **kwargs):
            captured.append(messages)
            return {
                "text": "<译文>老者说，雨要来了。</译文>", "call_id": "call-other",
                "model": "mock", "config_id": "cfg", "provider_name": "mock",
            }

        with mock.patch.object(runtime, "chat_completion", side_effect=fake_chat):
            result = runtime.style_transfer(
                pack_id=pack_id, modern_text="老人说，快要下雨了。", job_id="", ref_id="case-other",
            )
        user = next(m["content"] for m in captured[0] if m["role"] == "user")
        self.assertNotIn("林纾灵魂", user)
        self.assertNotIn("你生于1852", user)
        self.assertFalse(result["reference_layer"]["enabled"])
        self.assertFalse(result["reference_audit"]["checked"])

    def test_leaking_answer_is_retried_once(self):
        pack_id = make_pack("lin_shu", "lin_retry")
        answers = iter([
            "<译文>你生于1852年11月8日，福建闽县一个小商人家里。</译文>",
            "<译文>老者曰：雨将至矣，盍归乎？</译文>",
        ])
        calls = []

        def fake_chat(role, messages, **kwargs):
            calls.append(messages)
            return {
                "text": next(answers), "call_id": f"call-{len(calls)}",
                "model": "mock", "config_id": "cfg", "provider_name": "mock",
            }

        with mock.patch.object(runtime, "chat_completion", side_effect=fake_chat):
            result = runtime.style_transfer(
                pack_id=pack_id, modern_text="老人说，快要下雨了，我们回去吧。", job_id="", ref_id="case-retry",
            )
        self.assertEqual(len(calls), 2)
        self.assertEqual(result["text"], "老者曰：雨将至矣，盍归乎？")
        self.assertEqual(result["reference_audit"]["retry_count"], 1)
        self.assertTrue(result["reference_audit"]["passed"])

    def test_new_pack_materialization_and_legacy_export(self):
        pack_id = make_pack("lin_shu", "lin_export", legacy_linux_path=True)
        root = PACK_DIR / pack_id
        summary = materialize_reference_layer("lin_shu", root)
        self.assertTrue(summary["enabled"])
        for _, filename, _ in DOCUMENT_SPECS:
            self.assertTrue((root / "references" / filename).is_file())
        files = reference_files_for_export("lin_shu", root)
        self.assertEqual(len(files), 3)
        self.assertTrue(all(path.is_file() for _, path in files))
        self.assertEqual(SHARED_REFERENCE_ROOT.joinpath("lin_shu").is_dir(), True)


if __name__ == "__main__":
    unittest.main()
