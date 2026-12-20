"""Verify referenced bytes from real inventories and independently authored evidence."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from test_html import HTML_SKILL, REPOSITORY, run


PRINT = REPOSITORY / "pre-review-notes"


class PreviewMaterialTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.materials = self.root / "materials"
        self.materials.mkdir()
        self.reading = self.materials / "01-lesson.md"
        self.key = self.materials / "02-key.md"
        self.reading.write_bytes(b"Lesson 1. Water dispensed: 6 litres.\r\n")
        self.key.write_bytes(b"Key 2. Six litres over two hours gives 3 litres per hour.\n")
        self.unrelated = self.materials / "03-appendix.md"
        self.unrelated.write_bytes(b"Further exercises.\n")
        self.inventory = self.root / "inventory.json"
        result = run(PRINT / "scripts/inventory_materials.py", self.materials, "--output", self.inventory)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.unrelated.unlink()  # A chapter review only needs the cited sources.
        self.evidence = self.root / "evidence.md"
        self.evidence.write_text("## rate\nK01 [source:S002|Key 2, line 1]\n", encoding="utf-8")
        self.note = self.root / "note.md"
        self.note.write_text("6 litres in 2 hours. [source:S001|Lesson 1]\n", encoding="utf-8")
        self.report = self.root / "check.json"

    def check(self, *options, expected=0):
        result = run(PRINT / "scripts/validate_citations.py", self.note,
                     "--inventory", self.inventory, "--report", self.report, *options)
        self.assertEqual(result.returncode, expected, result.stderr)
        return json.loads(self.report.read_text(encoding="utf-8"))

    def test_same_path_same_size_changed_material_is_not_verified(self):
        args = ("--materials-root", self.materials, "--evidence", self.evidence)
        self.assertEqual(self.check(*args)["source_file_checks"], {"S001": "sha256", "S002": "sha256"})
        original = self.reading.read_bytes()
        self.reading.write_bytes(original.replace(b"6 litres", b"8 litres"))
        changed = self.check(*args, expected=1)
        self.assertEqual(changed["source_file_checks"], {"S001": "changed", "S002": "sha256"})
        self.assertEqual(changed["status"], "fail")
        self.reading.write_bytes(original)
        self.key.write_bytes(self.key.read_bytes().replace(b"3 litres", b"4 litres"))
        self.assertEqual(self.check(*args, expected=1)["source_file_checks"]["S002"], "changed")
        self.assertEqual(self.check("--materials-root", self.materials)["source_file_checks"], {"S001": "sha256"})

    def test_digest_absent_invalid_and_unchecked_are_distinct(self):
        self.inventory = self.root / "inventory.csv"
        actual = hashlib.sha256(self.reading.read_bytes()).hexdigest()
        for value, status, code in [("", "path-only", 0), (actual.upper(), "sha256", 0),
                                    ("x" * 64, "invalid-sha256", 1), ("abc", "invalid-sha256", 1)]:
            with self.subTest(value=value):
                self.inventory.write_text(f"id,filename,sha256\nS001,{self.reading.name},{value}\n", encoding="utf-8")
                report = self.check("--materials-root", self.materials, expected=code)
                self.assertEqual(report["source_file_checks"], {"S001": status})
        self.assertIsNone(self.check()["source_file_checks"])

    def test_companion_only_preview_build_and_changed_solution(self):
        config = json.loads((HTML_SKILL / "assets/note-configuration.json").read_text(encoding="utf-8"))
        config["preferences"]["note_configuration"].update(
            purpose="preview", scope="Lesson 1", confirmed=True, paper_enrichment="off",
        )
        settings = self.root / "config.json"
        settings.write_text(json.dumps(config), encoding="utf-8")
        fragment = self.root / "chapter.html"
        fragment.write_text('<h2 id="rate">Delivery</h2><p>The <dfn class="concept" id="mean">mean rate</dfn> '
                            'is 6 litres divided by 2 hours, or 3 litres per hour.</p>', encoding="utf-8")
        self.evidence.write_text("## rate\nK01 [source:S001|Lesson 1] [source:S002|Key 2]\n", encoding="utf-8")
        args = (HTML_SKILL / "scripts/build_html.py", "--content", fragment, "--configuration", settings,
                "--inventory", self.inventory, "--materials-root", self.materials, "--evidence", self.evidence,
                "--title", "Delivery", "--output-dir")
        target = self.root / "valid"
        result = run(*args, target)
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads((target / "build-report.json").read_text(encoding="utf-8"))
        self.assertEqual(report["source_file_checks"], {"S001": "sha256", "S002": "sha256"})
        self.assertEqual(report["question_count"], 0)
        self.assertEqual(report["teaching_depth_review"], "pending")
        self.assertNotIn("[source:", (target / "index.html").read_text(encoding="utf-8"))
        self.assertFalse((target / "evidence.md").exists())
        self.assertNotIn("evidence.md", report["artifacts"])
        self.assertEqual(report["inputs"]["evidence"], hashlib.sha256(self.evidence.read_bytes()).hexdigest())
        self.assertNotIn("Key 2", (target / "index.html").read_text(encoding="utf-8"))
        self.assertNotIn(self.evidence.name, json.dumps(report, ensure_ascii=False))
        self.key.write_bytes(b"A different edition\n")
        failed = self.root / "stale"
        result = run(*args, failed)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("SHA-256 mismatch for S002", result.stderr)
        self.assertFalse(failed.exists())
