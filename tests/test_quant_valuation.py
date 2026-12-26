"""Sprint 4 Worker B tests: Chapter 6 bond valuation & Chapter 7 ratios/DDM drills."""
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
import quant_valuation
import sheet
import timeline

VALUATION_TOPICS = (
    "ch06_bond_components_pricing",
    "ch06_zero_coupon",
    "ch06_ytm_coupon_relation",
    "ch07_performance_ratios",
    "ch07_stock_valuation_ddm",
)

TVM_TOPICS = (
    "ch06_bond_components_pricing",
    "ch06_zero_coupon",
    "ch06_ytm_coupon_relation",
    "ch07_stock_valuation_ddm",
)

PCT_INSTRUCTION = "Give the rate as a percentage to two decimals (e.g. 6.14 for 6.14%)."
SPOILER_RE = re.compile(
    r"(?i)#\d+|--pin|\blanding tick\b|\bsubtotal\b|\bpin tick\b|\bdiscount bond\b|\bpremium bond\b"
)


def _money(x):
    return str(D(str(x)).quantize(D("0.01"), rounding=ROUND_HALF_UP))


def _parse_svg(html):
    match = re.search(r"<svg.*?</svg>", html, re.S)
    if not match:
        raise AssertionError("No <svg> element found in rendered timeline HTML.")
    return ET.fromstring(match.group(0))


class QuantValuationContractTests(unittest.TestCase):
    def test_exports_and_quant_registration(self):
        self.assertEqual(set(quant_valuation.GENERATORS), set(VALUATION_TOPICS))
        for tid in VALUATION_TOPICS:
            self.assertTrue(quant.has_topic(tid), f"{tid} not registered in quant")
            self.assertIn(tid, catalog.TOPICS)
            self.assertIn("calc", catalog.topic(tid)["drills"])
        for code, entry in quant_valuation.OBS_CATALOGUE.items():
            self.assertIn(code, quant.OBS_CATALOGUE)
            self.assertEqual(len(entry), 3)
            self.assertTrue(all(isinstance(part, str) and part.strip() for part in entry))

    def test_import_order_independence(self):
        """Importing quant_valuation before quant must still register all 5 topics."""
        code = (
            f"import sys; sys.path.insert(0, {str(TOOLS_DIR)!r}); "
            "import quant_valuation, quant; "
            "topics = ('ch06_bond_components_pricing', 'ch06_zero_coupon', "
            "'ch06_ytm_coupon_relation', 'ch07_performance_ratios', 'ch07_stock_valuation_ddm'); "
            "assert all(quant.has_topic(t) for t in topics); "
            "assert all(c in quant.OBS_CATALOGUE for c in quant_valuation.OBS_CATALOGUE); "
            "item = quant.generate('ch07_stock_valuation_ddm', 4, short=False); "
            "assert item['topic_id'] == 'ch07_stock_valuation_ddm'"
        )
        proc = subprocess.run([sys.executable, "-B", "-c", code], capture_output=True, text=True, check=False)
        self.assertEqual(proc.returncode, 0, proc.stderr)

    def test_visits_1_to_30_all_topics_both_short_modes(self):
        for tid in VALUATION_TOPICS:
            meta = catalog.topic(tid)
            for short in (False, True):
                for visit in range(1, 31):
                    with self.subTest(topic=tid, short=short, visit=visit):
                        item = quant.generate(tid, visit, short=short)
                        # Determinism
                        self.assertEqual(item, quant.generate(tid, visit, short=short))
                        # Exact schema checks
                        self.assertEqual(item["topic_id"], tid)
                        self.assertEqual(item["drill"], "calc")
                        self.assertEqual(item["unlisted"], ())
                        self.assertTrue(item["formula_keys"])
                        for fkey in item["formula_keys"]:
                            self.assertIn(fkey, sheet.V3_ANCHORS)
                            self.assertIn(fkey, meta["formulas"])
                        self.assertIn(item["unit"], ("HKD", "%", "ratio"))
                        self.assertTrue(item["cue"].strip())

                        # Zero spoiler / answer / subtotal leaks
                        q = item["question"]
                        self.assertNotIn(item["answer"], q, f"Answer leaked in {tid} v{visit}")
                        self.assertIsNone(SPOILER_RE.search(q), f"Spoiler in {tid} v{visit}: {q}")
                        if item["unit"] == "%":
                            self.assertIn(PCT_INSTRUCTION, q)
                        elif item["unit"] == "HKD":
                            self.assertIn("Give the amount in HKD to two decimals.", q)
                        else:
                            self.assertIn("Give the ratio to two decimals.", q)

                        # Grading & evidence checks
                        self.assertEqual(quant.grade_amount(item, item["answer"]), ([], []))
                        self.assertTrue(quant.valid_evidence(item, [], []))
                        self.assertFalse(quant.valid_evidence(item, [], ["bond_omitted_par"]))

                        # Every alternative maps to valid OBS_CATALOGUE codes & passes valid_evidence
                        self.assertTrue(item["alternatives"], f"Empty alternatives on {tid} v{visit}")
                        for wrong_amt, codes in item["alternatives"].items():
                            self.assertNotEqual(wrong_amt, item["answer"])
                            self.assertTrue(codes)
                            errs, obs = quant.grade_amount(item, wrong_amt)
                            self.assertEqual(errs, ["amount"])
                            self.assertEqual(obs, codes)
                            self.assertTrue(quant.valid_evidence(item, errs, obs))
                            diags = quant.diagnostics(obs)
                            self.assertEqual(len(diags), len(obs))
                            for c in obs:
                                self.assertIn(c, quant.OBS_CATALOGUE)

                        # Uncatalogued wrong amount
                        uncat = _money(D(item["answer"]) + D("77777.77"))
                        self.assertNotIn(uncat, item["alternatives"])
                        self.assertEqual(quant.grade_amount(item, uncat), (["amount"], []))
                        self.assertTrue(quant.valid_evidence(item, ["amount"], []))
                        self.assertFalse(quant.valid_evidence(item, ["amount"], ["nonexistent_code"]))

                        # TVM walkthrough and SVG timeline checks
                        if meta["tvm"]:
                            wt = item["tvm_walkthrough"]
                            self.assertIsInstance(wt, dict)
                            for key in ("plot", "pin_tick", "pin_note", "subtotal", "hop", "hop_note", "target", "timeline_spec"):
                                self.assertIn(key, wt)
                            self.assertNotIn(wt["subtotal"], q, f"Subtotal leaked in {tid} v{visit}")
                            spec = wt["timeline_spec"]
                            ticks = [t for t, _ in spec["payments"]] + [spec["target"]]
                            if spec.get("pin") is not None:
                                ticks.append(spec["pin"][0])
                            self.assertLessEqual(max(ticks), 12, f"Too many timeline ticks on {tid} v{visit}")
                            if short:
                                self.assertLessEqual(max(ticks), 12)
                            html = timeline.render_spec(spec)
                            svg = _parse_svg(html)
                            self.assertEqual(svg.tag, "svg")
                            # Ensure no red trap styling in SVG
                            self.assertNotIn("#c", html.lower())
                            self.assertNotIn("trap", html.lower())
                        else:
                            self.assertIsNone(item["tvm_walkthrough"])

    def test_invalid_visit_rejected(self):
        for tid in VALUATION_TOPICS:
            for bad in (0, -1, "1", 1.5, True):
                with self.assertRaises(ValueError):
                    quant.generate(tid, bad, short=False)

    def test_engine_integration_and_timeline_rendering(self):
        anchors = {key: i + 810 for i, key in enumerate(sheet.V3_ANCHORS)}
        plan = {"version": 3, "days": 5, "minutes": 15, "chapters": [6, 7], "anchors": anchors}
        for tid in VALUATION_TOPICS:
            for bank in ("v3", "v3s"):
                qid = f"{bank}-{tid}-calc-1"
                item = engine.problem(qid)
                self.assertEqual(item["topic_id"], tid)
                event = {
                    "id": "b1", "v": 4, "question_id": qid, "drill": "calc",
                    "stage": "open_book", "errors": [], "evidence": [], "next": None,
                }
                deb = engine.debrief(plan, event, item)
                self.assertEqual(deb["answer"], item["answer"])
                self.assertTrue(all("unverified" not in ref for ref in deb["references"]))
                if catalog.topic(tid)["tvm"]:
                    self.assertIn("tvm_walkthrough", deb)
                    self.assertNotIn("timeline_spec", deb["tvm_walkthrough"])
                    html = engine.render_timeline({"question_id": qid})
                    _parse_svg(html)
                else:
                    self.assertNotIn("tvm_walkthrough", deb)
                    with self.assertRaises(ValueError):
                        engine.render_timeline({"question_id": qid})

    def test_cross_check_mismatch_raises_arithmetic_error(self):
        from unittest.mock import patch
        with patch.object(quant_valuation, "_bond_price_cf_sum", return_value=D("1.00")):
            with self.assertRaises(ArithmeticError):
                quant.generate("ch06_bond_components_pricing", 1, short=False)
            with self.assertRaises(ArithmeticError):
                quant.generate("ch06_ytm_coupon_relation", 1, short=False)


class AppliedTVMObservationAndMathTests(unittest.TestCase):
    def _all_obs_codes(self, item):
        return {c for bucket in item["alternatives"].values() for c in bucket}

    def test_ch06_bond_components_all_subtypes_and_observations(self):
        # Visit 1: annual, Visit 2: semiannual, Visit 3: after_issue (semiannual), Visit 6: after_issue (annual)
        v1 = quant.generate("ch06_bond_components_pricing", 1, short=False)
        v2 = quant.generate("ch06_bond_components_pricing", 2, short=False)
        v3 = quant.generate("ch06_bond_components_pricing", 3, short=False)
        v6 = quant.generate("ch06_bond_components_pricing", 6, short=False)

        self.assertIn("paid once per year", v1["question"])
        self.assertIn("semi-annually", v2["question"])
        self.assertIn("years ago", v3["question"])
        self.assertIn("semi-annually", v3["question"])
        self.assertIn("years ago", v6["question"])
        self.assertIn("paid once per year", v6["question"])

        # Independent hand verification of Visit 2 (semi-annual: j=1, k=0 -> par=1000, c=5%, spread=-1 -> ytm=4%, 3 yr -> N=6)
        # Wait: verify using exact formula extracted from visit 2 parameters
        # j=1, k=0: par=(1000,1000,2000,1000,5000)[1]=1000, c_pct=(4,5,6,7,8)[1]=5,
        # spread=(2,-2,1,-1,3)[2]=1 -> ytm_pct=6, rem_years=3, freq=2, n=6, C=25, r=0.03
        expected_v2 = sum(D(25) / (D("1.03") ** t) for t in range(1, 7)) + D(1000) / (D("1.03") ** 6)
        self.assertEqual(v2["answer"], _money(expected_v2))
        annual_wrong_v2 = sum(D(50) / (D("1.06") ** t) for t in range(1, 4)) + D(1000) / (D("1.06") ** 3)
        errs, codes = quant.grade_amount(v2, _money(annual_wrong_v2))
        self.assertEqual(errs, ["amount"])
        self.assertIn("bond_forgot_semiannual", codes)

        # Independent check of Visit 3 (after-issue semi-annual):
        # j=2, k=0: par=2000, c_pct=6%, spread=3 -> ytm_pct=9%, rem_years=3, elapsed=2, orig_years=5, freq=2
        expected_v3 = sum(D(60) / (D("1.045") ** t) for t in range(1, 7)) + D(2000) / (D("1.045") ** 6)
        self.assertEqual(v3["answer"], _money(expected_v3))
        orig_wrong_v3 = sum(D(60) / (D("1.045") ** t) for t in range(1, 11)) + D(2000) / (D("1.045") ** 10)
        errs3, codes3 = quant.grade_amount(v3, _money(orig_wrong_v3))
        self.assertEqual(errs3, ["amount"])
        self.assertIn("bond_wrong_remaining_periods", codes3)

        # Verify required observations across all 30 visits (both short modes)
        for short in (False, True):
            for visit in range(1, 31):
                item = quant.generate("ch06_bond_components_pricing", visit, short=short)
                codes = self._all_obs_codes(item)
                for req in ("bond_omitted_par", "bond_par_undiscounted", "tvm_one_payment_extra", "tvm_one_payment_missing"):
                    self.assertIn(req, codes, f"Missing {req} on visit {visit} short={short}")
                j = visit - 1
                if j % 3 == 1:
                    self.assertIn("bond_forgot_semiannual", codes)
                if j % 3 == 2:
                    self.assertIn("bond_wrong_remaining_periods", codes)
                    if (j // 3) % 2 == 0:
                        self.assertIn("bond_forgot_semiannual", codes)

    def test_ch06_zero_coupon_all_subtypes_and_observations(self):
        # Visit 1: semiannual price, Visit 2: annual price, Visit 3: implied interest (semiannual)
        v1 = quant.generate("ch06_zero_coupon", 1, short=False)
        v2 = quant.generate("ch06_zero_coupon", 2, short=False)
        v3 = quant.generate("ch06_zero_coupon", 3, short=False)

        # Visit 1: j=0, k=0 -> par=1000, ytm=6%, years=3, freq=2 -> n=6, r=3%
        expected_v1 = D(1000) / (D("1.03") ** 6)
        self.assertEqual(v1["answer"], _money(expected_v1))
        annual_wrong_v1 = D(1000) / (D("1.06") ** 3)
        self.assertIn("bond_forgot_semiannual", quant.grade_amount(v1, _money(annual_wrong_v1))[1])
        self.assertIn("tvm_hop_one_short", quant.grade_amount(v1, _money(D(1000) / (D("1.03") ** 5)))[1])
        self.assertIn("tvm_hop_one_extra", quant.grade_amount(v1, _money(D(1000) / (D("1.03") ** 7)))[1])
        self.assertIn("tvm_reverse_hop", quant.grade_amount(v1, _money(D(1000) * (D("1.03") ** 6)))[1])

        # Visit 2: j=1, k=0 -> par=2000, ytm=5%, years=4, freq=1
        self.assertEqual(v2["answer"], _money(D(2000) / (D("1.05") ** 4)))

        # Visit 3: j=2, k=0 -> implied interest, freq=2, years=4, yr_k=1, par=1000, ytm=8% (r=4%)
        p0 = D(1000) / (D("1.04") ** 8)
        p1 = D(1000) / (D("1.04") ** 6)
        self.assertEqual(v3["answer"], _money(p1 - p0))
        p0_ann = D(1000) / (D("1.08") ** 4)
        p1_ann = D(1000) / (D("1.08") ** 3)
        self.assertIn("bond_forgot_semiannual", quant.grade_amount(v3, _money(p1_ann - p0_ann))[1])

        for short in (False, True):
            for visit in range(1, 31):
                item = quant.generate("ch06_zero_coupon", visit, short=short)
                codes = self._all_obs_codes(item)
                for req in ("tvm_hop_one_short", "tvm_hop_one_extra", "tvm_reverse_hop"):
                    self.assertIn(req, codes, f"Missing {req} on zero-coupon v{visit} short={short}")
                if (visit - 1) % 3 == 0:
                    self.assertIn("bond_forgot_semiannual", codes)

    def test_ch06_ytm_coupon_relation_discount_premium_par_and_shift(self):
        # Visits 1..4 cycle ytm_above (< par), ytm_below (> par), ytm_equal (== par), ytm_shift
        v1 = quant.generate("ch06_ytm_coupon_relation", 1, short=False)
        v2 = quant.generate("ch06_ytm_coupon_relation", 2, short=False)
        v3 = quant.generate("ch06_ytm_coupon_relation", 3, short=False)
        v4 = quant.generate("ch06_ytm_coupon_relation", 4, short=False)

        # v1: par=1000, c=6%, ytm=8% -> discount (< 1000)
        self.assertLess(D(v1["answer"]), D(1000))
        self.assertIn("bond_forgot_semiannual", self._all_obs_codes(v1))
        # v2: par=1000, c=5%, ytm=3% -> premium (> 1000)
        self.assertGreater(D(v2["answer"]), D(1000))
        self.assertIn("bond_forgot_semiannual", self._all_obs_codes(v2))
        # v3: par=2000, c=7%, ytm=7% -> exactly at par (2000.00)
        self.assertEqual(v3["answer"], "2000.00")
        # v4: par=5000, c=8%, rises by 2pp to 10% -> below 5000
        self.assertLess(D(v4["answer"]), D(5000))
        self.assertIn("bond_wrong_ytm_direction", self._all_obs_codes(v4))

        for short in (False, True):
            for visit in range(1, 31):
                item = quant.generate("ch06_ytm_coupon_relation", visit, short=short)
                codes = self._all_obs_codes(item)
                for req in ("bond_omitted_par", "bond_par_undiscounted"):
                    self.assertIn(req, codes)
                if (visit - 1) % 4 != 2:
                    self.assertIn("bond_forgot_semiannual", codes)

    def test_ch07_performance_ratios_all_six_types(self):
        expected_order = [
            ("div_yield", "%"),
            ("bv_share", "HKD"),
            ("npm", "%"),
            ("roe", "%"),
            ("eps", "HKD"),
            ("pe_ratio", "ratio"),
        ]
        for idx, (fkey, unit) in enumerate(expected_order, start=1):
            item = quant.generate("ch07_performance_ratios", idx, short=False)
            self.assertEqual(item["formula_keys"], (fkey,))
            self.assertEqual(item["unit"], unit)
            self.assertIsNone(item["tvm_walkthrough"])
            codes = self._all_obs_codes(item)
            self.assertIn("ratio_inverted", codes)
            if unit == "%":
                self.assertIn("rate_decimal_instead_of_percent", codes)
                self.assertIn(PCT_INSTRUCTION, item["question"])

        # Hand-check visit 1 (div_yield: k=0 -> div=0.80, price=27 -> 2.96%)
        v1 = quant.generate("ch07_performance_ratios", 1, short=False)
        self.assertEqual(v1["answer"], _money(D("0.80") / D(27) * D(100)))
        self.assertIn("rate_decimal_instead_of_percent", quant.grade_amount(v1, _money(D("0.80") / D(27)))[1])
        self.assertIn("ratio_inverted", quant.grade_amount(v1, _money(D(27) / D("0.80")))[1])

        # Hand-check visit 6 (pe_ratio: k=0 -> eps=1.40, price=32 -> 22.86)
        v6 = quant.generate("ch07_performance_ratios", 6, short=False)
        self.assertEqual(v6["answer"], _money(D(32) / D("1.40")))
        self.assertIn("ratio_inverted", quant.grade_amount(v6, _money(D("1.40") / D(32)))[1])

    def test_ch07_stock_valuation_ddm_all_five_subtypes_and_observations(self):
        # Visit 1: finite, Visit 2: zero_growth, Visit 3: gordon, Visit 4: delayed, Visit 5: multistage
        v1 = quant.generate("ch07_stock_valuation_ddm", 1, short=False)
        v2 = quant.generate("ch07_stock_valuation_ddm", 2, short=False)
        v3 = quant.generate("ch07_stock_valuation_ddm", 3, short=False)
        v4 = quant.generate("ch07_stock_valuation_ddm", 4, short=False)
        v5 = quant.generate("ch07_stock_valuation_ddm", 5, short=False)

        # 1. Finite-horizon (visit 1: k=0, n=2, r=8%, D1=1.40, D2=1.60, P2=36)
        pv_divs_1 = D("1.40") / D("1.08") + D("1.60") / (D("1.08") ** 2)
        pv_pn_1 = D(36) / (D("1.08") ** 2)
        self.assertEqual(v1["answer"], _money(pv_divs_1 + pv_pn_1))
        self.assertIn("ddm_forgot_explicit_dividends", quant.grade_amount(v1, _money(pv_pn_1))[1])
        self.assertIn(
            "ddm_over_discounted_terminal",
            quant.grade_amount(v1, _money(pv_divs_1 + D(36) / (D("1.08") ** 3)))[1],
        )

        # 2. Zero-growth preferred stock (visit 2: j=1, k=0, D=1.80, r=6%)
        self.assertEqual(v2["answer"], _money(D("1.80") / D("0.06")))
        self.assertEqual(v2["formula_keys"], ("ddm_zero_growth",))

        # 3. Gordon constant growth from D0 (visit 3: j=2, k=0, D0=1.60, g=3%, spread=6% -> r=9%)
        d1_3 = D("1.60") * D("1.03")
        self.assertEqual(v3["answer"], _money(d1_3 / D("0.06")))
        # Forgot to grow D0 -> D1
        d0_wrong = D("1.60") / D("0.06")
        self.assertIn("ddm_used_d0_not_d1", quant.grade_amount(v3, _money(d0_wrong))[1])
        # Used r + g instead of r - g
        sum_wrong = d1_3 / D("0.12")
        self.assertIn("ddm_used_sum_r_plus_g", quant.grade_amount(v3, _money(sum_wrong))[1])

        # 4. Delayed constant-growth DDM (visit 4: j=3, k=0, pin_k=2, first_t=3, D3=1.80, g=3%, spread=7% -> r=10%)
        p2_4 = D("1.80") / D("0.07")
        p0_4 = p2_4 / (D("1.10") ** 2)
        self.assertEqual(v4["answer"], _money(p0_4))
        self.assertEqual(v4["tvm_walkthrough"]["pin_tick"], 2)
        self.assertEqual(v4["tvm_walkthrough"]["hop"], -2)
        # Over-discounted by k+1=3 instead of k=2
        self.assertIn("ddm_over_discounted_terminal", quant.grade_amount(v4, _money(p2_4 / (D("1.10") ** 3)))[1])
        # Stopped at terminal value P2
        self.assertIn("ddm_hop_omitted", quant.grade_amount(v4, _money(p2_4))[1])
        # Reversed hop
        self.assertIn("tvm_reverse_hop", quant.grade_amount(v4, _money(p2_4 * (D("1.10") ** 2)))[1])
        # Used r + g
        self.assertIn("ddm_used_sum_r_plus_g", quant.grade_amount(v4, _money((D("1.80") / D("0.13")) / (D("1.10") ** 2)))[1])

        # 5. Multi-stage DDM (visit 5: j=4, k=0, n=2, D1=1.50, D2=1.90, g=3%, spread=5% -> r=8%)
        d3_5 = D("1.90") * D("1.03")
        p2_5 = d3_5 / D("0.05")
        pv_divs_5 = D("1.50") / D("1.08") + D("1.90") / (D("1.08") ** 2)
        pv_p2_5 = p2_5 / (D("1.08") ** 2)
        self.assertEqual(v5["answer"], _money(pv_divs_5 + pv_p2_5))
        self.assertEqual(v5["tvm_walkthrough"]["pin_tick"], 2)
        self.assertEqual(v5["tvm_walkthrough"]["hop"], -2)
        # Over-discounted P2 by 3 instead of 2
        self.assertIn("ddm_over_discounted_terminal", quant.grade_amount(v5, _money(pv_divs_5 + p2_5 / (D("1.08") ** 3)))[1])
        # Omitted hop on P2 (both bare P2 and pv_divs + P2)
        self.assertIn("ddm_hop_omitted", quant.grade_amount(v5, _money(p2_5))[1])
        self.assertIn("ddm_hop_omitted", quant.grade_amount(v5, _money(pv_divs_5 + p2_5))[1])
        # Forgot explicit early dividends
        self.assertIn("ddm_forgot_explicit_dividends", quant.grade_amount(v5, _money(pv_p2_5))[1])
        # Used D2 instead of D3 = D2*(1+g)
        used_d2 = pv_divs_5 + (D("1.90") / D("0.05")) / (D("1.08") ** 2)
        self.assertIn("ddm_used_d0_not_d1", quant.grade_amount(v5, _money(used_d2))[1])

        # Verify all 30 visits (both short modes) carry all required DDM observations
        for short in (False, True):
            for visit in range(1, 31):
                item = quant.generate("ch07_stock_valuation_ddm", visit, short=short)
                codes = self._all_obs_codes(item)
                slot = (visit - 1) % 5
                if slot == 2:  # gordon
                    self.assertIn("ddm_used_d0_not_d1", codes)
                    self.assertIn("ddm_used_sum_r_plus_g", codes)
                elif slot == 3:  # delayed
                    for req in ("ddm_over_discounted_terminal", "ddm_hop_omitted", "tvm_reverse_hop", "ddm_used_sum_r_plus_g"):
                        self.assertIn(req, codes)
                elif slot == 4:  # multistage
                    for req in ("ddm_over_discounted_terminal", "ddm_hop_omitted", "ddm_forgot_explicit_dividends", "ddm_used_d0_not_d1"):
                        self.assertIn(req, codes)


if __name__ == "__main__":
    unittest.main()
