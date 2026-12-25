"""Sprint 5 tests: full-course MCQ and Section B True/False banks (Chapters 1-9)."""
import json
import math
import re
import sys
import unittest
from collections import Counter
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import catalog
import drills
import drills_mcq
import drills_tf
import sheet

FORMULA_NUM_RE = re.compile(r"#\d+")
STABLE_ID_RE = re.compile(r"^[A-Z][A-Z0-9_]+(\.[A-Z0-9_]+)+$")
FORBIDDEN_TERMS = ("cityu", "slide ", "lecture ", "assignment ", "past exam", "past paper")


def _count_sentences(text):
    """Count sentences while ignoring decimal points inside numbers."""
    cleaned = re.sub(r"(?<=\d)\.(?=\d)", "_", text.strip())
    return len([part for part in re.split(r"[.!?]+", cleaned) if part.strip()])


def _assert_clean_text(test_case, text, label):
    test_case.assertIsInstance(text, str, label)
    test_case.assertTrue(text.strip(), f"Empty text in {label}")
    test_case.assertIsNone(FORMULA_NUM_RE.search(text), f"Formula-sheet number leak in {label}: {text}")
    lowered = text.lower()
    for term in FORBIDDEN_TERMS:
        test_case.assertNotIn(term, lowered, f"Forbidden provenance term '{term}' in {label}")


class CoverageAndCatalogueTests(unittest.TestCase):
    def test_100_percent_assessed_catalog_coverage_and_minimum_counts(self):
        expected_mcq = {
            t["id"]: t for t in catalog.TOPIC_LIST
            if t["status"] == "assessed" and "mcq" in t["drills"]
        }
        expected_tf = {
            t["id"]: t for t in catalog.TOPIC_LIST
            if t["status"] == "assessed" and "tf" in t["drills"]
        }

        self.assertEqual(set(drills_mcq.MCQ_BANKS), set(expected_mcq))
        self.assertEqual(set(drills.MCQ_BANKS), set(expected_mcq))
        self.assertEqual(set(drills_tf.TF_BANKS), set(expected_tf))
        self.assertEqual(set(drills.TF_BANKS), set(expected_tf))

        for tid, meta in expected_mcq.items():
            self.assertTrue(drills.has_drill(tid, "mcq"), tid)
            bank = drills.MCQ_BANKS[tid]
            min_required = 3 if "calc" not in meta["drills"] else 2
            self.assertGreaterEqual(len(bank), min_required, f"{tid} needs >= {min_required} MCQs")

        for tid, meta in expected_tf.items():
            self.assertTrue(drills.has_drill(tid, "tf"), tid)
            bank = drills.TF_BANKS[tid]
            self.assertGreaterEqual(len(bank), 2, f"{tid} needs >= 2 TF items")

        # Topics without mcq/tf must report False from has_drill
        for t in catalog.TOPIC_LIST:
            if t["status"] != "assessed" or "mcq" not in t["drills"]:
                self.assertFalse(drills.has_drill(t["id"], "mcq"))
            if t["status"] != "assessed" or "tf" not in t["drills"]:
                self.assertFalse(drills.has_drill(t["id"], "tf"))

    def test_obs_catalogue_integrity_disjoint_and_fully_used(self):
        mcq_codes = set(drills_mcq.OBS_CATALOGUE)
        tf_codes = set(drills_tf.OBS_CATALOGUE)
        self.assertEqual(mcq_codes & tf_codes, set(), "OBS_CATALOGUE key collision between MCQ and TF")
        self.assertTrue(mcq_codes <= set(drills.OBS_CATALOGUE))
        self.assertTrue(tf_codes <= set(drills.OBS_CATALOGUE))

        used_mcq = {
            code for bank in drills.MCQ_BANKS.values()
            for item in bank for code in item["distractors"].values()
        }
        used_tf = {
            item["trap_code"] for bank in drills.TF_BANKS.values() for item in bank
        }
        self.assertEqual(used_mcq, mcq_codes, "Every MCQ obs code must be used and registered")
        self.assertEqual(used_tf, tf_codes, "Every TF obs code must be used and registered")

        for code, entry in drills.OBS_CATALOGUE.items():
            self.assertIsInstance(entry, tuple, code)
            self.assertEqual(len(entry), 3, code)
            stable_id, observation, ask = entry
            self.assertRegex(stable_id, STABLE_ID_RE, f"Bad stable ID for {code}: {stable_id}")
            _assert_clean_text(self, observation, f"OBS[{code}].observation")
            _assert_clean_text(self, ask, f"OBS[{code}].ask")
            self.assertTrue(observation.endswith("."), f"Observation must end with period: {code}")
            self.assertTrue(ask.endswith("?"), f"Diagnostic prompt must end with '?': {code}")


class McqBankAuditTests(unittest.TestCase):
    def test_every_mcq_schema_anchors_unlisted_clean_text_and_compactness(self):
        seen_stems = set()
        answer_counts = Counter()
        valid_anchors = set(sheet.V3_ANCHORS)
        valid_unlisted = set(catalog.UNLISTED_FORMULAS)

        for tid, bank in drills.MCQ_BANKS.items():
            meta = catalog.topic(tid)
            for idx, raw in enumerate(bank, 1):
                label = f"MCQ {tid}[{idx}]"
                _assert_clean_text(self, raw["question"], f"{label}.question")
                _assert_clean_text(self, raw["explanation"], f"{label}.explanation")
                self.assertNotIn(raw["question"], seen_stems, f"Duplicate stem in {label}")
                seen_stems.add(raw["question"])

                choices = raw["choices"]
                self.assertEqual(set(choices), {"A", "B", "C", "D"}, label)
                choice_texts = []
                for k, text in choices.items():
                    _assert_clean_text(self, text, f"{label}.choices[{k}]")
                    choice_texts.append(text.strip().lower())
                self.assertEqual(len(set(choice_texts)), 4, f"Duplicate choice text in {label}")

                ans = raw["answer"]
                self.assertIn(ans, {"A", "B", "C", "D"}, label)
                answer_counts[ans] += 1

                distractors = raw["distractors"]
                self.assertEqual(set(distractors), {"A", "B", "C", "D"} - {ans}, label)
                for d_key, obs_code in distractors.items():
                    self.assertTrue(obs_code.startswith("mcq_"), f"{label}[{d_key}] -> {obs_code}")
                    self.assertIn(obs_code, drills.OBS_CATALOGUE, f"{label}[{d_key}] -> {obs_code}")

                fkeys = raw["formula_keys"]
                ukeys = raw["unlisted"]
                self.assertIsInstance(fkeys, tuple, label)
                self.assertIsInstance(ukeys, tuple, label)
                self.assertLessEqual(set(fkeys), valid_anchors, label)
                self.assertLessEqual(set(fkeys), set(meta["formulas"]), label)
                self.assertLessEqual(set(ukeys), valid_unlisted, label)
                self.assertLessEqual(set(ukeys), set(meta["unlisted"]), label)

                # Verify compact next-context JSON packet (< 950 bytes)
                generated = drills.generate(tid, "mcq", idx)
                ctx_packet = {
                    "id": "b12", "day": 4, "burst": 3,
                    "days_planned": 14, "minutes": 15,
                    "chapter": meta["chapter"], "topic": tid, "topic_title": meta["title"],
                    "question_id": f"v3-{tid}-mcq-{idx}", "drill": "mcq",
                    "stage": "open_book", "reason": "coverage",
                    "note": meta["note"], "section": meta["section"],
                    "history": {"attempts": 2, "recent_correct": 1, "recent_errors": {"choice": 1}},
                    "question": generated["question"],
                }
                packet_bytes = len(json.dumps(ctx_packet, sort_keys=True, separators=(",", ":")).encode("utf-8"))
                self.assertLess(packet_bytes, 950, f"{label} JSON packet too large: {packet_bytes} bytes")

        # Verify balanced A/B/C/D answer distribution
        total = sum(answer_counts.values())
        self.assertGreaterEqual(total, 75)
        for letter in ("A", "B", "C", "D"):
            self.assertGreaterEqual(answer_counts[letter], int(total * 0.15), f"Underrepresented answer {letter}: {answer_counts}")

    def test_unlisted_formula_tagging_for_three_memorise_topics(self):
        # Annuity due item in ch03_annuities_perpetuity
        ann_unlisted = [it["unlisted"] for it in drills.MCQ_BANKS["ch03_annuities_perpetuity"]]
        self.assertIn(("annuity_due",), ann_unlisted)
        # All margin call / margin trading MCQs tagged margin_call
        for it in drills.MCQ_BANKS["ch05_margin_trading"]:
            self.assertEqual(it["unlisted"], ("margin_call",))
        # All real FX MCQs tagged real_fx
        for it in drills.MCQ_BANKS["ch09_real_fx_rate"]:
            self.assertEqual(it["unlisted"], ("real_fx",))

    def test_grade_mcq_valid_evidence_and_diagnostics_on_every_item(self):
        for tid, bank in drills.MCQ_BANKS.items():
            for visit in range(1, len(bank) + 1):
                item = drills.generate(tid, "mcq", visit)
                # Visit wrap-around reproduces identical item
                self.assertEqual(item, drills.generate(tid, "mcq", visit + len(bank)))

                # Correct answer (including lowercase / whitespace normalization)
                errs, codes = drills.grade_mcq(item, f" {item['answer'].lower()} ")
                self.assertEqual(errs, [])
                self.assertEqual(codes, [])
                self.assertTrue(drills.valid_evidence(item, errs, codes))
                self.assertEqual(drills.diagnostics(codes), [])

                # Every wrong distractor choice
                for wrong_key, expected_code in item["distractors"].items():
                    w_errs, w_codes = drills.grade_mcq(item, wrong_key)
                    self.assertEqual(w_errs, ["choice"])
                    self.assertEqual(w_codes, [expected_code])
                    self.assertTrue(drills.valid_evidence(item, w_errs, w_codes))
                    diags = drills.diagnostics(w_codes)
                    self.assertEqual(len(diags), 1)
                    self.assertEqual(set(diags[0]), {"possible", "observation", "ask"})

                # Invalid choices and tampered evidence
                with self.assertRaises(ValueError):
                    drills.grade_mcq(item, "E")
                with self.assertRaises(ValueError):
                    drills.grade_mcq(item, 1)
                self.assertFalse(drills.valid_evidence(item, [], [next(iter(item["distractors"].values()))]))
                self.assertFalse(drills.valid_evidence(item, ["choice"], ["nonexistent_obs_code"]))
                self.assertFalse(drills.valid_evidence(item, ["verdict"], []))


class TfBankAuditTests(unittest.TestCase):
    def test_every_tf_schema_sentence_limit_balance_and_clean_text(self):
        seen_statements = set()
        verdict_counts = Counter()
        chapter_verdicts = {}
        valid_anchors = set(sheet.V3_ANCHORS)
        valid_unlisted = set(catalog.UNLISTED_FORMULAS)

        for tid, bank in drills.TF_BANKS.items():
            meta = catalog.topic(tid)
            ch = meta["chapter"]
            chapter_verdicts.setdefault(ch, Counter())
            for idx, raw in enumerate(bank, 1):
                label = f"TF {tid}[{idx}]"
                _assert_clean_text(self, raw["statement"], f"{label}.statement")
                _assert_clean_text(self, raw["explanation"], f"{label}.explanation")
                self.assertNotIn(raw["statement"], seen_statements, f"Duplicate statement in {label}")
                seen_statements.add(raw["statement"])

                ans = raw["answer"]
                self.assertIn(ans, {"True", "False"}, label)
                verdict_counts[ans] += 1
                chapter_verdicts[ch][ans] += 1

                # Explanation starts with verdict and has <= 3 sentences
                self.assertTrue(raw["explanation"].startswith(f"{ans}."), f"{label} explanation must start with '{ans}.'")
                n_sent = _count_sentences(raw["explanation"])
                self.assertLessEqual(n_sent, 3, f"{label} explanation exceeds 3 sentences ({n_sent})")
                self.assertGreaterEqual(n_sent, 2, f"{label} explanation needs verdict + rationale ({n_sent})")

                trap = raw["trap_code"]
                self.assertTrue(trap.startswith("tf_"), f"{label} trap_code must start with tf_")
                self.assertIn(trap, drills.OBS_CATALOGUE, f"{label} missing trap_code {trap}")

                rubric = raw["rubric_points"]
                self.assertIsInstance(rubric, tuple, label)
                self.assertGreaterEqual(len(rubric), 1, label)
                for pt in rubric:
                    _assert_clean_text(self, pt, f"{label}.rubric_points")

                fkeys = raw["formula_keys"]
                ukeys = raw["unlisted"]
                self.assertIsInstance(fkeys, tuple, label)
                self.assertIsInstance(ukeys, tuple, label)
                self.assertLessEqual(set(fkeys), valid_anchors, label)
                self.assertLessEqual(set(fkeys), set(meta["formulas"]), label)
                self.assertLessEqual(set(ukeys), valid_unlisted, label)
                self.assertLessEqual(set(ukeys), set(meta["unlisted"]), label)

        # Balanced True/False counts overall and within every chapter
        total = verdict_counts["True"] + verdict_counts["False"]
        self.assertGreaterEqual(total, 44)
        self.assertEqual(verdict_counts["True"], verdict_counts["False"], f"Unbalanced TF counts: {verdict_counts}")
        for ch, counts in chapter_verdicts.items():
            self.assertGreater(counts["True"], 0, f"Chapter {ch} has no True TF items")
            self.assertGreater(counts["False"], 0, f"Chapter {ch} has no False TF items")

        # Ch3 annuity-due TF item explicitly tags unlisted=("annuity_due",)
        ch3_unlisted = [it["unlisted"] for it in drills.TF_BANKS["ch03_annuities_perpetuity"]]
        self.assertIn(("annuity_due",), ch3_unlisted)

    def test_grade_tf_all_rubric_combinations_valid_evidence_and_diagnostics(self):
        for tid, bank in drills.TF_BANKS.items():
            for visit in range(1, len(bank) + 1):
                item = drills.generate(tid, "tf", visit)
                self.assertTrue(item["question"].startswith("True or False (justify in at most 3 sentences): "))
                self.assertEqual(item, drills.generate(tid, "tf", visit + len(bank)))

                right_v = item["answer"]
                wrong_v = "False" if right_v == "True" else "True"

                for v_ok in (True, False):
                    verdict_input = f" {right_v.lower()} " if v_ok else wrong_v.upper()
                    for l_ok in (True, False):
                        for m_ok in (True, False):
                            errs, codes = drills.grade_tf(item, verdict_input, l_ok, m_ok)
                            expected_errs = []
                            if not v_ok:
                                expected_errs.append("verdict")
                            if not l_ok:
                                expected_errs.append("length")
                            if not m_ok:
                                expected_errs.append("mechanism")
                            expected_codes = [item["trap_code"]] if (not v_ok or not m_ok) else []

                            self.assertEqual(errs, expected_errs)
                            self.assertEqual(codes, expected_codes)
                            self.assertTrue(drills.valid_evidence(item, errs, codes))
                            diags = drills.diagnostics(codes)
                            self.assertEqual(len(diags), len(expected_codes))
                            if diags:
                                self.assertEqual(set(diags[0]), {"possible", "observation", "ask"})

                # Invalid verdicts and tampered evidence
                with self.assertRaises(ValueError):
                    drills.grade_tf(item, "maybe", True, True)
                with self.assertRaises(ValueError):
                    drills.grade_tf(item, None, True, True)
                self.assertFalse(drills.valid_evidence(item, ["length"], [item["trap_code"]]))
                self.assertFalse(drills.valid_evidence(item, ["mechanism"], []))
                self.assertFalse(drills.valid_evidence(item, ["mechanism", "verdict"], [item["trap_code"]]))


class NumericalExamplesAuditTests(unittest.TestCase):
    def test_all_embedded_numerical_examples_are_mathematically_exact(self):
        # Ch 2: HK$1,000 at 10% for 2 years; doubling over 10 years
        self.assertEqual(Decimal("1000") * (1 + Decimal("0.10") * 2), Decimal("1200"))
        self.assertEqual(Decimal("1000") * (Decimal("1.10") ** 2), Decimal("1210"))
        self.assertAlmostEqual((2 ** (1 / 10) - 1) * 100, 7.18, places=2)

        # Ch 3: 5-yr HK$10,000 loans at 6%; 10-yr midpoint balance
        pure = 10000 * (1.06 ** 5)
        io = 10000 + 5 * 600
        pmt5 = 10000 / ((1 - 1.06 ** -5) / 0.06)
        amort = 5 * pmt5
        self.assertAlmostEqual(pure, 13382.26, places=2)
        self.assertAlmostEqual(io, 13000.00, places=2)
        self.assertAlmostEqual(amort, 11869.82, places=2)
        self.assertTrue(pure > io > amort)
        pmt10 = 1000 / ((1 - 1.06 ** -10) / 0.06)
        bal5 = pmt10 * ((1 - 1.06 ** -5) / 0.06)
        self.assertGreater(bal5, 500.0)

        # Ch 4: EAR, discount loan, add-on APR, exact Fisher
        self.assertAlmostEqual(((1 + 0.12 / 2) ** 2 - 1) * 100, 12.36, places=2)
        self.assertAlmostEqual(((1 + 0.12 / 12) ** 12 - 1) * 100, 12.68, places=2)
        self.assertAlmostEqual((1.1268 ** (1 / 12) - 1) * 100, 1.00, places=2)
        self.assertAlmostEqual((800 / 9200) * 100, 8.70, places=2)
        self.assertAlmostEqual((2 * 12 * 720) / (12000 * 13) * 100, 11.08, places=2)
        self.assertAlmostEqual((2 * 12 * 0.09) / 13 * 100, 16.62, places=2)
        self.assertAlmostEqual((0.09 / 0.91) * 100, 9.89, places=2)
        self.assertAlmostEqual((1.10 / 1.05 - 1) * 100, 4.76, places=2)
        self.assertAlmostEqual((1.06 / 1.08 - 1) * 100, -1.85, places=2)

        # Ch 5: Margin leverage & margin call price
        self.assertAlmostEqual(((85 - 50) - 50) / 50 * 100, -30.0, places=2)
        self.assertAlmostEqual(80 * (1 - 0.50) / (1 - 0.20), 50.0, places=6)

        # Ch 6: Zero-coupon implied interest (4-yr, 5%)
        p0 = 1000 / (1.05 ** 4)
        p1 = 1000 / (1.05 ** 3)
        self.assertAlmostEqual(p0, 822.70, places=2)
        self.assertAlmostEqual(p1, 863.84, places=2)
        self.assertAlmostEqual(p1 - p0, 41.14, places=2)
        self.assertAlmostEqual(p0 * 0.05, 41.14, places=2)

        # Ch 7: EPS & Gordon DDM
        self.assertAlmostEqual((50 - 10) / 20, 2.00, places=6)
        self.assertAlmostEqual(2.00 * 1.05 / (0.10 - 0.05), 42.00, places=6)

        # Ch 8: HPR, geometric mean, normal interval, two-asset portfolio sigma
        self.assertAlmostEqual((53 - 50 + 2) / 50 * 100, 10.00, places=2)
        self.assertAlmostEqual((math.sqrt(1.5 * 0.5) - 1) * 100, -13.40, places=2)
        self.assertEqual((8 - 2 * 12, 8 + 2 * 12), (-16, 32))
        sigma_p = math.sqrt(0.25 * 0.04 + 0.25 * 0.04 + 2 * 0.25 * 0.2 * 0.2 * 0.2)
        self.assertAlmostEqual(sigma_p * 100, 15.49, places=2)
        self.assertLess(sigma_p, 0.20)

        # Ch 9: Real FX = Nominal FX * (P_dom / P_for)
        self.assertAlmostEqual(100 * (4 / 500), 0.80, places=6)


if __name__ == "__main__":
    unittest.main()
