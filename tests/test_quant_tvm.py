"""Tests for Sprint 4 Worker A: tools/quant_tvm.py (Ch 2 & Ch 4 calculation engine)."""
import re
import subprocess
import sys
import unittest
import xml.etree.ElementTree as ET
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path

TOOLS_DIR = Path(__file__).resolve().parents[1] / "tools"
sys.path.insert(0, str(TOOLS_DIR))

import catalog
import engine
import quant
import quant_tvm
import sheet
import timeline

TOPICS = (
    "ch02_lump_sum_4vars",
    "ch04_apr_ear_compounding",
    "ch04_consumer_loans",
    "ch04_nominal_real_fisher",
    "ch04_risk_free_premiums",
)

EXPECTED_OBS_BY_TOPIC = {
    "ch02_lump_sum_4vars": {
        "tvm_simple_instead_of_compound",
        "tvm_reverse_hop",
        "tvm_hop_one_extra",
        "tvm_hop_one_short",
        "rate_decimal_instead_of_percent",
    },
    "ch04_apr_ear_compounding": {
        "rate_apr_not_ear",
        "rate_decimal_instead_of_percent",
        "tvm_at_subtotal",
        "tvm_reverse_hop",
        "rate_ear_linear_div",
    },
    "ch04_consumer_loans": {
        "loan_simple_not_discount",
        "loan_wrong_addon_denom",
        "rate_decimal_instead_of_percent",
    },
    "ch04_nominal_real_fisher": {
        "rate_linear_fisher",
        "rate_decimal_instead_of_percent",
        "tvm_reverse_hop",
        "tvm_hop_one_extra",
        "tvm_at_subtotal",
    },
    "ch04_risk_free_premiums": {
        "rate_decimal_instead_of_percent",
        "rate_missing_premium",
        "rate_sign_error",
    },
}

PCT_PROMPT = "Give the rate as a percentage to two decimals (e.g. 6.14 for 6.14%)."
FORMULA_NUM_RE = re.compile(r"#\d+")
PIN_PROMPT_RE = re.compile(r"(?i)landing tick|--pin")


class QuantTvmSweepTests(unittest.TestCase):
    def test_registration_and_exports(self):
        self.assertEqual(set(quant_tvm.GENERATORS), set(TOPICS))
        for tid in TOPICS:
            self.assertTrue(quant.has_topic(tid), f"{tid} not registered in quant")
            self.assertIs(quant.GENERATORS[tid], quant_tvm.GENERATORS[tid])
        for code, entry in quant_tvm.OBS_CATALOGUE.items():
            self.assertEqual(len(entry), 3)
            self.assertIn(code, quant.OBS_CATALOGUE)
            self.assertEqual(quant.OBS_CATALOGUE[code], entry)

    def test_import_order_quant_tvm_first_registers_cleanly(self):
        code = (
            f"import sys; sys.path.insert(0, {str(TOOLS_DIR)!r}); "
            "import quant_tvm, quant; "
            f"missing = [t for t in {TOPICS!r} if not quant.has_topic(t)]; "
            "assert not missing, missing; "
            "assert set(quant_tvm.OBS_CATALOGUE) <= set(quant.OBS_CATALOGUE)"
        )
        res = subprocess.run([sys.executable, "-B", "-c", code], capture_output=True, text=True)
        self.assertEqual(res.returncode, 0, res.stderr)

    def test_visits_1_to_30_short_and_full_invariants(self):
        anchors_set = set(sheet.V3_ANCHORS)
        for tid in TOPICS:
            meta = catalog.topic(tid)
            chapter_anchors = set(catalog.formula_keys_for([meta["chapter"]]))
            for short in (False, True):
                seen_codes = set()
                seen_units = set()
                svg_count = 0
                wt_count = 0
                for visit in range(1, 31):
                    with self.subTest(topic=tid, short=short, visit=visit):
                        item = quant.generate(tid, visit, short=short)
                        # Determinism
                        self.assertEqual(item, quant.generate(tid, visit, short=short))
                        self.assertEqual(item["topic_id"], tid)
                        self.assertEqual(item["drill"], "calc")
                        self.assertIn(item["unit"], ("HKD", "%", "years"))
                        seen_units.add(item["unit"])

                        # Formula keys & unlisted rules
                        self.assertTrue(item["formula_keys"], "formula_keys must be non-empty")
                        for fkey in item["formula_keys"]:
                            self.assertIn(fkey, anchors_set)
                            self.assertIn(fkey, chapter_anchors)
                        self.assertEqual(item["unlisted"], ())

                        # Question prose hygiene: no leaks, no formula numbers, no --pin ask
                        q_text = item["question"]
                        self.assertIsNone(FORMULA_NUM_RE.search(q_text), f"Formula # leak: {q_text}")
                        self.assertIsNone(PIN_PROMPT_RE.search(q_text), f"Pin prompt leak: {q_text}")
                        self.assertNotIn(item["answer"], q_text, f"Answer {item['answer']} leaked in: {q_text}")
                        if item["unit"] == "%":
                            self.assertIn(PCT_PROMPT, q_text)
                        elif item["unit"] == "HKD":
                            self.assertIn("Give the amount in HKD to two decimals.", q_text)
                        else:
                            self.assertIn("Give the number of years to two decimals.", q_text)

                        # Grade exact answer
                        errs, codes = quant.grade_amount(item, item["answer"])
                        self.assertEqual(errs, [])
                        self.assertEqual(codes, [])
                        self.assertTrue(quant.valid_evidence(item, errs, codes))

                        # Grade every registered alternative and verify evidence + diagnostics
                        self.assertTrue(item["alternatives"], "Expected at least one diagnostic alternative")
                        for alt_amt, expected_codes in item["alternatives"].items():
                            self.assertNotEqual(alt_amt, item["answer"])
                            a_errs, a_codes = quant.grade_amount(item, alt_amt)
                            self.assertEqual(a_errs, ["amount"])
                            self.assertEqual(a_codes, expected_codes)
                            self.assertTrue(quant.valid_evidence(item, a_errs, a_codes))
                            diags = quant.diagnostics(a_codes)
                            self.assertEqual(len(diags), len(a_codes))
                            for c in a_codes:
                                self.assertIn(c, quant.OBS_CATALOGUE)
                                seen_codes.add(c)

                        # Unmatched wrong answer is valid with empty evidence; bogus code rejected
                        u_errs, u_codes = quant.grade_amount(item, "9999999.99")
                        self.assertEqual(u_errs, ["amount"])
                        self.assertEqual(u_codes, [])
                        self.assertTrue(quant.valid_evidence(item, u_errs, u_codes))
                        self.assertFalse(quant.valid_evidence(item, ["amount"], ["nonexistent_obs_code"]))
                        self.assertFalse(quant.valid_evidence(item, [], ["rate_apr_not_ear"]))

                        # Walkthrough & SVG validation
                        wt = item["tvm_walkthrough"]
                        if tid in ("ch04_consumer_loans", "ch04_risk_free_premiums"):
                            self.assertIsNone(wt)
                        elif wt is not None:
                            wt_count += 1
                            for key in ("plot", "pin_tick", "pin_note", "subtotal", "hop", "hop_note", "target", "timeline_spec"):
                                self.assertIn(key, wt)
                            self.assertNotIn(
                                str(wt["subtotal"]), q_text,
                                f"Subtotal {wt['subtotal']} leaked in: {q_text}",
                            )
                            if wt["timeline_spec"] is not None:
                                svg_count += 1
                                html = timeline.render_spec(wt["timeline_spec"])
                                match = re.search(r"<svg.*?</svg>", html, re.S)
                                self.assertIsNotNone(match)
                                root = ET.fromstring(match[0])
                                self.assertTrue(root.tag.endswith("svg"))

                # Topic-level coverage assertions across visits 1..30
                self.assertTrue(
                    EXPECTED_OBS_BY_TOPIC[tid].issubset(seen_codes),
                    f"{tid} (short={short}) missing obs: {EXPECTED_OBS_BY_TOPIC[tid] - seen_codes}",
                )
                if tid == "ch02_lump_sum_4vars":
                    self.assertEqual(seen_units, {"HKD", "%", "years"})
                    self.assertEqual(wt_count, 30)  # concise Plot->Pin->Hop for all 4 variants
                    self.assertGreaterEqual(svg_count, 14)  # FV and PV visits have SVG timelines
                elif tid == "ch04_apr_ear_compounding":
                    self.assertEqual(seen_units, {"%", "HKD"})
                    self.assertEqual(wt_count, 10)  # 1/3 of 30 visits are intra-year TVM
                    self.assertEqual(svg_count, 10)
                elif tid == "ch04_nominal_real_fisher":
                    self.assertEqual(seen_units, {"%", "HKD"})
                    self.assertEqual(wt_count, 15)  # 1/2 of 30 visits are inflation-adjusted PV
                    self.assertEqual(svg_count, 15)
                else:
                    self.assertEqual(seen_units, {"%"})
                    self.assertEqual(wt_count, 0)
                    self.assertEqual(svg_count, 0)


class QuantTvmMathVerificationTests(unittest.TestCase):
    """Independent spot checks of exact financial mathematics and mistake triggers."""

    def test_ch02_all_four_variants_math_and_diagnostics(self):
        # Visit 1: FV (k=0 -> pv=1450, rate=4%, n=4)
        fv_item = quant.generate("ch02_lump_sum_4vars", 1, short=False)
        expected_fv = (D("1450") * (D("1.04") ** 4)).quantize(D("0.01"), rounding=ROUND_HALF_UP)
        self.assertEqual(fv_item["answer"], str(expected_fv))
        self.assertEqual(fv_item["unit"], "HKD")
        self.assertIsNotNone(fv_item["tvm_walkthrough"]["timeline_spec"])
        simple_fv = str((D("1450") * (1 + D("0.04") * 4)).quantize(D("0.01"), rounding=ROUND_HALF_UP))
        _, codes = quant.grade_amount(fv_item, simple_fv)
        self.assertIn("tvm_simple_instead_of_compound", codes)
        rev_fv = str((D("1450") / (D("1.04") ** 4)).quantize(D("0.01"), rounding=ROUND_HALF_UP))
        _, codes = quant.grade_amount(fv_item, rev_fv)
        self.assertIn("tvm_reverse_hop", codes)

        # Visit 2: PV (k=0 -> fv=2700, rate=4%, n=4)
        pv_item = quant.generate("ch02_lump_sum_4vars", 2, short=False)
        expected_pv = (D("2700") / (D("1.04") ** 4)).quantize(D("0.01"), rounding=ROUND_HALF_UP)
        self.assertEqual(pv_item["answer"], str(expected_pv))
        self.assertEqual(pv_item["unit"], "HKD")
        self.assertIsNotNone(pv_item["tvm_walkthrough"]["timeline_spec"])
        extra_pv = str((D("2700") / (D("1.04") ** 5)).quantize(D("0.01"), rounding=ROUND_HALF_UP))
        _, codes = quant.grade_amount(pv_item, extra_pv)
        self.assertIn("tvm_hop_one_extra", codes)

        # Visit 3: solve for r (k=0 -> pv=2000, n=4, target_rate=4.5% -> fv=2390)
        r_item = quant.generate("ch02_lump_sum_4vars", 3, short=False)
        self.assertEqual(r_item["unit"], "%")
        r_exact = ((D("2390") / D("2000")) ** (D(1) / D(4)) - 1) * 100
        self.assertEqual(r_item["answer"], str(r_exact.quantize(D("0.01"), rounding=ROUND_HALF_UP)))
        self.assertIsNotNone(r_item["tvm_walkthrough"])
        dec_r = str((r_exact / 100).quantize(D("0.01"), rounding=ROUND_HALF_UP))
        _, codes = quant.grade_amount(r_item, dec_r)
        self.assertIn("rate_decimal_instead_of_percent", codes)

        # Visit 4: solve for n (k=0 -> pv=1500, rate=4%, mult=1.40 -> fv=2100)
        n_item = quant.generate("ch02_lump_sum_4vars", 4, short=False)
        self.assertEqual(n_item["unit"], "years")
        n_exact = (D("2100") / D("1500")).ln() / D("1.04").ln()
        self.assertEqual(n_item["answer"], str(n_exact.quantize(D("0.01"), rounding=ROUND_HALF_UP)))
        simple_n = str(((D("2100") / D("1500") - 1) / D("0.04")).quantize(D("0.01"), rounding=ROUND_HALF_UP))
        _, codes = quant.grade_amount(n_item, simple_n)
        self.assertIn("tvm_simple_instead_of_compound", codes)

    def test_ch04_apr_ear_all_variants_math_and_diagnostics(self):
        # Visit 1: APR -> EAR (k=0 -> m=12, APR=7.5%) -> (1.00625)^12 - 1 = 7.76326% -> 7.76
        ear_item = quant.generate("ch04_apr_ear_compounding", 1, short=False)
        self.assertEqual(ear_item["answer"], "7.76")
        _, codes = quant.grade_amount(ear_item, "7.50")
        self.assertIn("rate_apr_not_ear", codes)
        _, codes = quant.grade_amount(ear_item, "0.08")
        self.assertIn("rate_decimal_instead_of_percent", codes)

        # Visit 2: Periodic rate from EAR (k=0 -> m=4, EAR=6%) -> 1.06^(1/4)-1 = 1.46738% -> 1.47
        per_ear = quant.generate("ch04_apr_ear_compounding", 2, short=False)
        self.assertEqual(per_ear["answer"], "1.47")
        _, codes = quant.grade_amount(per_ear, "1.50")
        self.assertIn("rate_ear_linear_div", codes)

        # Visit 5: Periodic rate from APR (j=4, k=1 -> m=12, APR=7.2%) -> 0.60%
        per_apr = quant.generate("ch04_apr_ear_compounding", 5, short=False)
        self.assertEqual(per_apr["answer"], "0.60")

        # Visit 3: Intra-year lump-sum FV (k=0 -> m=4, pv=2000, apr=8%, years=2 -> 2000 * 1.02^8 = 2343.32)
        lump = quant.generate("ch04_apr_ear_compounding", 3, short=False)
        self.assertEqual(lump["answer"], "2343.32")
        self.assertIsNotNone(lump["tvm_walkthrough"]["timeline_spec"])
        # Annual compounding at APR: 2000 * 1.08^2 = 2332.80
        _, codes = quant.grade_amount(lump, "2332.80")
        self.assertIn("rate_apr_not_ear", codes)

        # Visit 6: Intra-year quarterly deposits stream (j=5, k=1, sub_k=0 -> m=4, p=500, apr=8%, n=4, wait=2)
        stream_item = quant.generate("ch04_apr_ear_compounding", 6, short=False)
        r_p = D("0.02")
        sub = D("500") * (((1 + r_p) ** 4 - 1) / r_p)
        tot = sub * ((1 + r_p) ** 2)
        self.assertEqual(stream_item["answer"], quant.money(tot))
        _, codes = quant.grade_amount(stream_item, quant.money(sub))
        self.assertIn("tvm_at_subtotal", codes)
        rev = sub / ((1 + r_p) ** 2)
        _, codes = quant.grade_amount(stream_item, quant.money(rev))
        self.assertIn("tvm_reverse_hop", codes)

    def test_ch04_consumer_loans_math_and_diagnostics(self):
        # Visit 1: Discount loan (k=0 -> face=5000, stated=6%) -> 300 / 4700 = 6.38298% -> 6.38
        disc = quant.generate("ch04_consumer_loans", 1, short=False)
        self.assertEqual(disc["answer"], "6.38")
        self.assertIsNone(disc["tvm_walkthrough"])
        _, codes = quant.grade_amount(disc, "6.00")
        self.assertIn("loan_simple_not_discount", codes)
        _, codes = quant.grade_amount(disc, "0.06")
        self.assertIn("rate_decimal_instead_of_percent", codes)

        # Visit 2: Add-on APR (k=0 -> principal=6000, m=12, years=1, N=12, stated=6%, I=360)
        # 2 * 12 * 360 / (6000 * 13) = 8640 / 78000 = 11.07692% -> 11.08
        addon = quant.generate("ch04_consumer_loans", 2, short=False)
        self.assertEqual(addon["answer"], "11.08")
        self.assertIsNone(addon["tvm_walkthrough"])
        # Wrong denominator N instead of N+1: 2 * 12 * 360 / (6000 * 12) = 12.00
        _, codes = quant.grade_amount(addon, "12.00")
        self.assertIn("loan_wrong_addon_denom", codes)

    def test_ch04_fisher_and_inflation_pv_math_and_diagnostics(self):
        # Visit 1: Exact Fisher real rate (k=0 -> r_nom=8%, h=3%) -> 1.08 / 1.03 - 1 = 4.85437% -> 4.85
        fisher = quant.generate("ch04_nominal_real_fisher", 1, short=False)
        self.assertEqual(fisher["answer"], "4.85")
        self.assertIsNone(fisher["tvm_walkthrough"])
        _, codes = quant.grade_amount(fisher, "5.00")
        self.assertIn("rate_linear_fisher", codes)
        _, codes = quant.grade_amount(fisher, "0.05")
        self.assertIn("rate_decimal_instead_of_percent", codes)

        # Visit 2: Inflation-adjusted PV (k=0 -> c_real=5000, r_nom=8%, h=3%, n=4)
        # Nominal: 5000 * 1.03^4 / 1.08^4 = 4135.91; Real: 5000 / (1.08/1.03)^4 = 4135.91
        inf_pv = quant.generate("ch04_nominal_real_fisher", 2, short=False)
        expected = quant.money(D("5000") * (D("1.03") ** 4) / (D("1.08") ** 4))
        self.assertEqual(inf_pv["answer"], expected)
        self.assertIsNotNone(inf_pv["tvm_walkthrough"]["timeline_spec"])
        # Linear Fisher rate (5%): 5000 / 1.05^4 = 4113.51
        lin_pv = quant.money(D("5000") / (D("1.05") ** 4))
        _, codes = quant.grade_amount(inf_pv, lin_pv)
        self.assertIn("rate_linear_fisher", codes)
        # Stopping at nominal future cost without discounting
        cf_nom = quant.money(D("5000") * (D("1.03") ** 4))
        _, codes = quant.grade_amount(inf_pv, cf_nom)
        self.assertIn("tvm_at_subtotal", codes)

    def test_ch04_risk_free_premiums_math_and_diagnostics(self):
        # Visit 1: Find nominal (k=0 -> r*=1.50, IP=2.40, DP=1.45, MP=1.20 -> sum=6.55)
        nom = quant.generate("ch04_risk_free_premiums", 1, short=False)
        self.assertEqual(nom["answer"], "6.55")
        self.assertIsNone(nom["tvm_walkthrough"])
        _, codes = quant.grade_amount(nom, "0.07")
        self.assertIn("rate_decimal_instead_of_percent", codes)
        _, codes = quant.grade_amount(nom, "3.90")  # r* + IP only
        self.assertIn("rate_missing_premium", codes)

        # Visit 2: Solve missing DP (k=0 -> nom=6.55, r*=1.50, IP=2.40, MP=1.20 -> DP=1.45)
        miss = quant.generate("ch04_risk_free_premiums", 2, short=False)
        self.assertEqual(miss["answer"], "1.45")
        self.assertIsNone(miss["tvm_walkthrough"])
        _, codes = quant.grade_amount(miss, "0.01")
        self.assertIn("rate_decimal_instead_of_percent", codes)
        _, codes = quant.grade_amount(miss, "11.65")  # 6.55 + 5.10
        self.assertIn("rate_sign_error", codes)

    def test_engine_integration_and_invalid_visits(self):
        plan = {
            "version": 3, "days": 4, "minutes": 15, "repo": None,
            "chapters": [2, 4], "exam_date": None,
            "anchors": {key: idx + 801 for idx, key in enumerate(sheet.V3_ANCHORS)},
        }
        for tid in TOPICS:
            qid = f"v3-{tid}-calc-1"
            item = engine.problem(qid)
            self.assertEqual(item["topic_id"], tid)
            event = {
                "id": "b1", "v": 4, "question_id": qid, "drill": "calc",
                "stage": "open_book", "errors": [], "evidence": [], "next": None,
            }
            deb = engine.debrief(plan, event, item)
            self.assertEqual(deb["answer"], item["answer"])
            self.assertTrue(all("unverified" not in ref for ref in deb["references"]), deb["references"])
            if item["tvm_walkthrough"] and item["tvm_walkthrough"]["timeline_spec"]:
                html = engine.render_timeline(event)
                ET.fromstring(re.search(r"<svg.*?</svg>", html, re.S)[0])
            else:
                with self.assertRaises(ValueError):
                    engine.render_timeline(event)

        # Single-chapter scoped anchor plans resolve every formula_key without 'unverified'
        for ch in (2, 4):
            ch_plan = {
                "version": 3, "days": 4, "minutes": 15, "repo": None,
                "chapters": [ch], "exam_date": None,
                "anchors": {key: idx + 801 for idx, key in enumerate(catalog.formula_keys_for([ch]))},
            }
            for tid in TOPICS:
                if catalog.topic(tid)["chapter"] != ch:
                    continue
                for visit in range(1, 7):
                    qid = f"v3-{tid}-calc-{visit}"
                    item = engine.problem(qid)
                    ev = {
                        "id": "b1", "v": 4, "question_id": qid, "drill": "calc",
                        "stage": "open_book", "errors": [], "evidence": [], "next": None,
                    }
                    deb = engine.debrief(ch_plan, ev, item)
                    self.assertTrue(all("unverified" not in ref for ref in deb["references"]), deb["references"])

        for bad_visit in (0, -1, "1", 1.5, True):
            for tid in TOPICS:
                with self.assertRaises(ValueError):
                    quant.generate(tid, bad_visit)

    def test_crosscheck_mismatch_raises_arithmetic_error(self):
        from unittest.mock import patch

        with patch("finance.stream", return_value=D("0.01")):
            with self.assertRaises(ArithmeticError):
                quant.generate("ch04_apr_ear_compounding", 6, short=False)

        calls = {"n": 0}
        real_money = quant.money

        def _skew_first(x):
            calls["n"] += 1
            return "0.01" if calls["n"] == 1 else real_money(x)

        with patch("quant.money", side_effect=_skew_first):
            with self.assertRaises(ArithmeticError):
                quant.generate("ch02_lump_sum_4vars", 1, short=False)


if __name__ == "__main__":
    unittest.main()
