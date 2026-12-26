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
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            raw = p / "raw.txt"
            raw.write_text("#801. FV\n#802. PV\n#803. Perpetuity\n")
            full_draft = sheet.draft(raw, full=True)
            self.assertIn("annuity_due, margin_call, real_fx", full_draft)
            self.assertIn("bond_price", full_draft)
            reviewed = p / "reviewed.md"
            lines = [f"- {i + 810} | {key} | synthetic formula {key}" for i, key in enumerate(sheet.V3_ANCHORS)]
            lines.append("- 99 | other | unrelated")
            reviewed.write_text("\n".join(lines) + "\n")
            mapped = sheet.mapping(reviewed, version=3)
            self.assertEqual(len(mapped), len(sheet.V3_ANCHORS))
            self.assertEqual(mapped["pv_annuity"], 810 + sheet.V3_ANCHORS.index("pv_annuity"))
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
    def test_full_import_guidance_and_atomic_reimport(self):
        self.cli("init", "--local", "--adaptive", "--chapters", "all")
        error = self.cli("next", fail=True)
        self.assertIn("33 formulas", error)
        self.assertNotIn("fv_lump", error)
        raw = self.base / "practice.txt"
        raw.write_text("".join(f"{i}. PRIVATE_EXAMPLE_{i}\n" for i in range(801, 834)))
        draft = self.cli("draft", str(raw), "--full")
        self.assertIn("Present value of one sum", draft)
        self.assertEqual(draft.count(" | ? | "), 33)
        for key in sheet.V3_ANCHORS:
            draft = draft.replace(" | ? | ", f" | {key} | ", 1)
        reviewed = self.base / "reviewed.md"
        reviewed.write_text(draft)
        self.cli("import", str(reviewed), fail=True)
        self.assertEqual(storage.load(self.dest)[0]["anchors"], {})
        self.cli("import", str(reviewed), "--verified")
        plan = (self.dest/storage.PLAN).read_bytes()
        self.assertNotIn(b"PRIVATE_EXAMPLE", plan)
        reviewed.write_text("- 801 | fv_lump | synthetic\n")
        self.assertIn("Missing 32", self.cli("import", str(reviewed), "--verified", fail=True))
        self.assertEqual((self.dest/storage.PLAN).read_bytes(), plan)
        self.assertEqual(json.loads(self.cli("next"))["id"], "b1")

    def test_mixed_drill_flags_rejected_without_grading(self):
        for chapter, flags in [("1", ("--choice", "A")), ("3", ("--amount", "1"))]:
            self.dest = self.base / f"local-{chapter}"
            self.cli("init", "--local", "--adaptive", "--chapters", chapter)
            ctx = json.loads(self.cli("next", "--demo"))
            self.cli("grade", ctx["id"], "--question-id", ctx["question_id"], "--demo",
                     *flags, "--mechanism-ok", "yes", fail=True)
            self.assertEqual(storage.load(self.dest)[1], [])

    def _write_ch3_sheet(self):
        md = self.base / "ch3_sheet.md"
        md.write_text("\n".join([
            "- 811 | fv_lump | C(1+r)^n",
            "- 812 | pv_lump | C/(1+r)^n",
            "- 813 | fv_annuity | C[(1+r)^n-1]/r",
            "- 814 | pv_annuity | C[1-(1+r)^(-n)]/r",
            "- 815 | perpetuity | C/r",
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
            "fv_lump": 811, "pv_lump": 812, "fv_annuity": 813, "pv_annuity": 814, "perpetuity": 815,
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

    def test_full_nine_chapter_coverage_notes_and_14_day_simulation(self):
        root = Path(__file__).resolve().parents[1]
        # 1. Every assessed topic & declared drill across all 9 chapters is implemented.
        for t in catalog.TOPIC_LIST:
            if t["status"] == "assessed":
                self.assertTrue(t["drills"])
                for d in t["drills"]:
                    self.assertTrue(engine.has_drill(t["id"], d), f"Missing {t['id']} {d}")
        # 2. All 9 chapter notes exist, match every catalog section, and have zero #N formula leaks.
        for ch, (_, rel) in catalog.CHAPTERS.items():
            txt = (root / rel).read_text()
            headings = {m.group(1).strip() for m in re.finditer(r"^##\s+(.+)$", txt, re.M)}
            for t in catalog.TOPIC_LIST:
                if t["chapter"] == ch:
                    self.assertIn(t["section"], headings)
            self.assertIsNone(re.search(r"#\d+", txt), rel)
        # 3. Simulate a full 14-day (42-burst) all-chapters course run with full verified sheet import.
        plan = dict(version=1, days=14, minutes=15, repo=self.repo, anchors={})
        engine.initialise(plan, "all", None)
        plan["anchors"] = {k: 810 + i for i, k in enumerate(sheet.V3_ANCHORS)}
        storage.check_plan(plan)
        rows, chapters_seen, drills_seen, unlisted_seen = [], set(), set(), set()
        for i in range(42):
            ctx = engine.context(plan, rows)
            chapters_seen.add(ctx["chapter"])
            drills_seen.add(ctx["drill"])
            item = engine.problem(ctx["question_id"])
            if ctx["drill"] == "calc":
                if ctx["topic"] == "ch07_stock_valuation_ddm" and i < 32 and item["alternatives"]:
                    wrong = next(iter(item["alternatives"]))
                    errs, codes = quant.grade_amount(item, wrong)
                else:
                    errs, codes = quant.grade_amount(item, item["answer"])
            elif ctx["drill"] == "mcq":
                errs, codes = drills.grade_mcq(item, item["answer"])
            else:
                errs, codes = drills.grade_tf(item, item["answer"], True, True)
            ev = {
                "id": ctx["id"], "v": 4, "question_id": ctx["question_id"],
                "drill": ctx["drill"], "stage": ctx["stage"],
                "errors": errs, "evidence": codes,
            }
            ev["next"] = engine.choose(plan, engine.group(rows + [ev]), i + 1, date(2030, 1, 1))
            deb = engine.debrief(plan, ev, item)
            for ref in deb["references"]:
                if ref.startswith("UNLISTED"):
                    unlisted_seen.add(ctx["topic"])
            if ctx["drill"] == "calc" and (
                ctx["topic"].startswith(("ch02_", "ch03_", "ch06_"))
                or ctx["topic"] == "ch07_stock_valuation_ddm"
                or item.get("tvm_walkthrough")
            ):
                self.assertIn("tvm_walkthrough", deb)
            rows.append(ev)
        self.assertEqual(chapters_seen, set(range(1, 10)))
        self.assertEqual(drills_seen, {"calc", "mcq", "tf"})
        self.assertTrue({"ch05_margin_trading", "ch09_real_fx_rate"} <= unlisted_seen)
        self.assertIsNone(rows[-1]["next"])
        self.assertTrue(all(r["stage"] == "blind" for r in rows[-3:]))
        storage.save(self.dest / storage.PLAN, storage.encode(plan))
        storage.save(self.dest / storage.LOG, "".join(map(storage.encode, rows)))
        loaded_plan, loaded_rows = storage.load(self.dest)
        self.assertEqual(len(loaded_rows), 42)
        self.assertEqual(loaded_plan["chapters"], list(range(1, 10)))
        self.assertEqual(len(engine.review(loaded_rows)), 32)
