"""Sprint 3 tests: 9-chapter/40-topic catalog, full sheet import, Plan v3 & Attempt v4."""
import json
import re
import sys
import unittest
import xml.etree.ElementTree as ET
from datetime import date
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import catalog
import drills
import engine
import quant
import schedule
import sheet
import storage
import timeline
from test_study import GitFixture, Scratch


class CatalogAndSheetTests(unittest.TestCase):
    def test_nine_chapters_forty_topics_and_unlisted_formulas(self):
        self.assertEqual(len(catalog.CHAPTERS), 9)
        self.assertEqual(len(catalog.TOPIC_LIST), 40)
        self.assertEqual(len(catalog.TOPICS), 40)
        self.assertEqual(len(catalog.ASSESSED_IDS), 32)
        self.assertEqual(set(catalog.UNLISTED_FORMULAS), {"annuity_due", "margin_call", "real_fx"})
        for item in catalog.TOPIC_LIST:
            self.assertNotIn("-", item["id"])
            self.assertIn(item["chapter"], catalog.CHAPTERS)
            for fkey in item["formulas"]:
                self.assertIn(fkey, sheet.V3_ANCHORS)
            for ukey in item["unlisted"]:
                self.assertIn(ukey, catalog.UNLISTED_FORMULAS)

    def test_parse_chapters_and_formula_keys(self):
        self.assertEqual(catalog.parse_chapters("all"), list(range(1, 10)))
        self.assertEqual(catalog.parse_chapters("3,1,6-7,3"), [1, 3, 6, 7])
        for bad in ("", "0", "10", "7-5", "abc", "1-10"):
            with self.assertRaises(ValueError):
                catalog.parse_chapters(bad)
        ch3_keys = set(catalog.formula_keys_for([3]))
        self.assertEqual(ch3_keys, {"fv_lump", "pv_lump", "fv_annuity", "pv_annuity", "perpetuity"})

    def test_full_sheet_draft_and_v3_mapping(self):
        with Scratch().subTest():
            pass
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            raw = p / "raw.txt"
            raw.write_text("#1. FV\n#2. PV\n#3. Perpetuity\n")
            full_draft = sheet.draft(raw, full=True)
            self.assertIn("annuity_due, margin_call, real_fx", full_draft)
            self.assertIn("bond_price", full_draft)
            reviewed = p / "reviewed.md"
            lines = [f"- {i + 10} | {key} | synthetic formula {key}" for i, key in enumerate(sheet.V3_ANCHORS)]
            lines.append("- 99 | other | unrelated")
            reviewed.write_text("\n".join(lines) + "\n")
            mapped = sheet.mapping(reviewed, version=3)
            self.assertEqual(len(mapped), len(sheet.V3_ANCHORS))
            self.assertEqual(mapped["pv_annuity"], 10 + sheet.V3_ANCHORS.index("pv_annuity"))
            # Aliases pv/fv work on v3 too
            alias_md = p / "alias.md"
            alias_md.write_text("- 81 | pv | synthetic\n- 92 | fv | synthetic\n")
            self.assertEqual(sheet.mapping(alias_md, version=3), {"pv_annuity": 81, "fv_annuity": 92})
            # Rejects duplicate numbers or unknown labels
            bad = p / "bad.md"
            bad.write_text("- 81 | not_a_key | synthetic\n")
            with self.assertRaises(ValueError):
                sheet.mapping(bad, version=3)


class V3SessionTests(Scratch):
    def _write_ch3_sheet(self):
        md = self.base / "ch3_sheet.md"
        md.write_text("\n".join([
            "- 11 | fv_lump | C(1+r)^n",
            "- 12 | pv_lump | C/(1+r)^n",
            "- 13 | fv_annuity | C[(1+r)^n-1]/r",
            "- 14 | pv_annuity | C[1-(1+r)^(-n)]/r",
            "- 15 | perpetuity | C/r",
        ]) + "\n")
        return str(md)

    def test_v3_single_amount_calc_mcq_tf_and_tvm_walkthrough(self):
        # --chapters without --adaptive fails
        self.cli("init", "--local", "--chapters", "3", fail=True)
        init = json.loads(self.cli("init", "--local", "--adaptive", "--chapters", "3", "--days", "4"))
        self.assertEqual(init["version"], 3)
        self.assertEqual(init["chapters"], [3])
        # Course mode blocked until in-scope anchors are verified
        self.cli("next", fail=True)
        imp = json.loads(self.cli("import", self._write_ch3_sheet(), "--verified"))
        self.assertEqual(imp["missing_in_scope"], [])
        self.assertIn("annuity_due", imp["unlisted_to_memorise"])

        seen_drills = set()
        for step in range(9):
            ctx = json.loads(self.cli("next"))
            self.assertEqual(ctx, json.loads(self.cli("next")))
            self.assertNotIn("answer", ctx)
            self.assertNotIn("pin", ctx)
            self.assertNotIn("subtotal", ctx)
            self.assertNotIn("rubric_points", ctx)
            self.assertEqual(ctx["chapter"], 3)
            qid, drill = ctx["question_id"], ctx["drill"]
            seen_drills.add(drill)
            item = engine.problem(qid)

            if drill == "calc":
                # v3 calc rejects --pin
                self.cli("grade", ctx["id"], "--question-id", qid, "--pin", "2", "--amount", item["answer"], fail=True)
                # Deliberately submit a wrong TVM pin/hop amount on first annuities calc to verify diagnosis
                if ctx["topic"] == "ch03_annuities_perpetuity" and step < 3 and item["alternatives"]:
                    wrong_amt = next(iter(item["alternatives"]))
                    expected_codes = item["alternatives"][wrong_amt]
                    deb = json.loads(self.cli("grade", ctx["id"], "--question-id", qid, "--amount", wrong_amt))
                    self.assertEqual(deb["errors"], ["amount"])
                    self.assertEqual(deb["evidence"], expected_codes)
                    self.assertIn("tvm_walkthrough", deb)
                    self.assertTrue(deb["diagnostics"])
                else:
                    deb = json.loads(self.cli("grade", ctx["id"], "--question-id", qid, "--amount", item["answer"]))
                    self.assertEqual(deb["errors"], [])
                    self.assertIn("tvm_walkthrough", deb)
                # Timeline renders clean SVG for TVM calc
                html = self.cli("timeline", ctx["id"])
                ET.fromstring(re.search(r"<svg.*?</svg>", html, re.S)[0])
            elif drill == "mcq":
                self.cli("grade", ctx["id"], "--question-id", qid, "--amount", "100", fail=True)
                deb = json.loads(self.cli("grade", ctx["id"], "--question-id", qid, "--choice", item["answer"]))
                self.assertEqual(deb["errors"], [])
                self.cli("timeline", ctx["id"], fail=True)
            elif drill == "tf":
                # Test 3-mark rubric (e.g. correct verdict + length ok + mechanism miss -> 2/3)
                deb = json.loads(self.cli(
                    "grade", ctx["id"], "--question-id", qid,
                    "--verdict", item["answer"].lower(), "--length-ok", "yes", "--mechanism-ok", "no",
                ))
                self.assertEqual(deb["errors"], ["mechanism"])
                self.assertEqual(deb["marks"], 2)
                self.assertEqual(deb["evidence"], [item["trap_code"]])
                # Replay exact TF grade -> already recorded
                rep = json.loads(self.cli(
                    "grade", ctx["id"], "--question-id", qid,
                    "--verdict", item["answer"].lower(), "--length-ok", "yes", "--mechanism-ok", "no",
                ))
                self.assertEqual(rep["status"], "already recorded")

        self.assertEqual(seen_drills, {"calc", "mcq", "tf"})
        rev = json.loads(self.cli("review"))
        self.assertEqual(sum(r["attempts"] for r in rev), 9)

    def test_amount_only_deferred_detects_pin_at_first_payment(self):
        item = quant.generate("ch03_annuities_perpetuity", 1, short=False)
        # Visit 1 is deferred: HK$300 at t=3..5, r=3%, pin=2, subtotal=848.58, answer=799.87.
        # Pinning at t=3 (first payment) discounts 3 periods -> 776.57.
        self.assertEqual(item["answer"], "799.87")
        errs, codes = quant.grade_amount(item, "776.57")
        self.assertEqual(errs, ["amount"])
        self.assertIn("tvm_pin_at_first_payment", codes)
        errs2, codes2 = quant.grade_amount(item, "848.58")
        self.assertEqual(errs2, ["amount"])
        self.assertIn("tvm_at_subtotal", codes2)


class V3SyncTests(GitFixture):
    def setUp(self):
        super().setUp()
        engine.initialise(self.plan, "3", None)
        self.plan["anchors"] = {
            "fv_lump": 11, "pv_lump": 12, "fv_annuity": 13, "pv_annuity": 14, "perpetuity": 15,
        }
        storage.save(self.dest / storage.PLAN, storage.encode(self.plan))

    def test_v3_sync_fresh_clone_and_tamper_rejection(self):
        ctx = json.loads(self.cli("next"))
        item = engine.problem(ctx["question_id"])
        self.cli("grade", ctx["id"], "--question-id", ctx["question_id"], "--amount", item["answer"])
        storage.sync(self.dest, self.repo)
        # Fresh clone resumes cleanly at b2
        fresh = self.base / "fresh-v3"
        storage.git(self.base, "clone", str(self.remote), str(fresh))
        self.dest = fresh
        b2 = json.loads(self.cli("next"))
        self.assertEqual(b2["id"], "b2")
        # Tampering synced v3 chapters is rejected
        storage.save(self.dest / storage.PLAN, storage.encode(self.plan | {"chapters": [1, 3]}))
        with self.assertRaises(ValueError):
            storage.sync(self.dest, self.repo)
