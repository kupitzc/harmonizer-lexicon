"""Unit tests for the Harmonizer Semantic Lexicon (pure stdlib unittest)."""

from __future__ import annotations

import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import lexicon as lx


class TestHarmonizerLexicon(unittest.TestCase):
    def test_live_lexicon_validates_and_matches_rendered_markdown(self) -> None:
        raw = (ROOT / "lexicon.json").read_text(encoding="utf-8")
        data = json.loads(raw)
        self.assertEqual(lx.validate_lexicon(data, raw), [])
        self.assertGreaterEqual(len(data["terms"]), 20)
        self.assertEqual(lx.main(["check"]), 0)

    def test_core_operational_terms_lookup_and_aliases(self) -> None:
        data = lx.load_lexicon()
        for query, expected_id in (
            ("seat", "seat"),
            ("delta", "delta"),
            ("kappa", "kappa"),
            ("kappas", "kappa"),
            ("lease", "freeze"),
            ("matrix_freeze", "freeze"),
            ("gsd", "mode"),
            ("do-it-right", "mode"),
            ("c3", "tier"),
            ("viz", "visualizer"),
            ("audit_lane", "zone"),
            ("contradoxy", "contradoxy"),
        ):
            match = lx.lookup_term(data, query)
            self.assertIsNotNone(match, f"Expected match for {query}")
            assert match is not None
            self.assertEqual(match["id"], expected_id)
        self.assertIsNone(lx.lookup_term(data, "nonexistent_term_xyz"))

    def test_brief_contains_boot_sequence_and_dense_terms(self) -> None:
        data = lx.load_lexicon()
        brief = lx.render_brief(data)
        self.assertIn("BOOT SEQUENCE:", brief)
        self.assertIn("kappa:", brief)
        self.assertIn("delta:", brief)
        self.assertIn("seat:", brief)
        self.assertIn("!= ", brief)

    def test_brief_terse_is_compact_and_covers_all_terms(self) -> None:
        data = lx.load_lexicon()
        full = lx.render_brief(data)
        terse = lx.render_brief_terse(data)
        self.assertLess(len(terse.encode("utf-8")), 2800)
        self.assertLess(len(terse), len(full) // 3)
        self.assertIn("BOOT:", terse)
        for entry in data["terms"]:
            self.assertIn(f"  {entry['id']}: ", terse)
        self.assertEqual(lx.main(["brief", "--terse"]), 0)

    def test_validator_rejects_alias_collision_and_private_leaks(self) -> None:
        data = copy.deepcopy(lx.load_lexicon())
        # Inject alias collision
        data["terms"][1]["aliases"].append(data["terms"][0]["id"])
        errors = lx.validate_lexicon(data)
        self.assertTrue(any("collision" in e.lower() for e in errors), errors)

        # Inject forbidden private path token
        leaked = copy.deepcopy(lx.load_lexicon())
        leaked["terms"][0]["enforced_by"] = "C:\\Users\\example\\secret"
        leak_errors = lx.validate_lexicon(leaked)
        self.assertTrue(any("forbidden" in e.lower() for e in leak_errors), leak_errors)

    def test_check_detects_markdown_drift(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            stale = Path(tmp) / "LEXICON.md"
            stale.write_text("# Outdated\n", encoding="utf-8")
            rc = lx.main(["check", "--markdown", str(stale)])
            self.assertEqual(rc, 1)

    def test_schema_file_is_valid_json(self) -> None:
        schema = json.loads((ROOT / "schemas" / "lexicon.v1.schema.json").read_text(encoding="utf-8"))
        self.assertEqual(schema["properties"]["schema_version"]["const"], "harmonizer.lexicon.v1")


if __name__ == "__main__":
    unittest.main()
