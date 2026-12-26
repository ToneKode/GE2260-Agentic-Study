"""Tests for Sprint 5 Worker D: tools/quant_markets.py (Ch 5, Ch 8 & Ch 9 drills)."""
import re
import subprocess
import sys
import unittest
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path
from unittest.mock import patch

TOOLS_DIR = Path(__file__).resolve().parents[1] / "tools"
sys.path.insert(0, str(TOOLS_DIR))

import catalog
import engine
import quant
import quant_markets
import sheet

TOPICS = (
    "ch05_margin_trading",
    "ch08_hpr_ear_averages",
    "ch08_hist_risk_normal",
    "ch08_prob_expected_return_risk",
    "ch08_portfolio_diversification",
    "ch09_real_fx_rate",
)

EXPECTED_OBS_BY_TOPIC = {
    "ch05_margin_trading": {
        "margin_inverted_ratio",
        "margin_used_im_not_1_minus",
        "margin_used_equity_not_loan",
    },
    "ch08_hpr_ear_averages": {
        "stat_arith_not_geom",
        "rate_apr_not_ear",
        "rate_decimal_instead_of_percent",
        "ret_omitted_dividend",
        "ret_divided_by_ending_price",
        "stat_geom_not_arith",
    },
    "ch08_hist_risk_normal": {
        "stat_used_t_not_t_minus_1",
        "stat_variance_not_std",
        "rate_decimal_instead_of_percent",
        "stat_wrong_sigma_multiple",
        "stat_wrong_bound_side",
    },
    "ch08_prob_expected_return_risk": {
        "stat_variance_not_std",
        "rate_decimal_instead_of_percent",
        "prob_equal_weights",
    },
    "ch08_portfolio_diversification": {
        "port_weighted_avg_std",
        "port_omitted_cov_term",
        "stat_variance_not_std",
        "rate_decimal_instead_of_percent",
        "port_equal_weights",
        "port_weight_sign_or_swap",
    },
    "ch09_real_fx_rate": {
        "fx_inverted_price_ratio",
        "fx_omitted_nominal_rate",
        "fx_ignored_price_change",
    },
}

EXPECTED_UNIT_BY_TOPIC = {
    "ch05_margin_trading": "HKD",
    "ch08_hpr_ear_averages": "%",
    "ch08_hist_risk_normal": "%",
    "ch08_prob_expected_return_risk": "%",
    "ch08_portfolio_diversification": "%",
    "ch09_real_fx_rate": "FX",
}

EXPECTED_UNLISTED_BY_TOPIC = {
    "ch05_margin_trading": ("margin_call",),
    "ch08_hpr_ear_averages": (),
    "ch08_hist_risk_normal": (),
    "ch08_prob_expected_return_risk": (),
    "ch08_portfolio_diversification": (),
    "ch09_real_fx_rate": ("real_fx",),
}

PCT_PROMPT = "Give the rate as a percentage to two decimals (e.g. 6.14 for 6.14%)."
HKD_PROMPT = "Give the amount in HKD to two decimals."
FX_PROMPT = "Give the real exchange rate to two decimals."
FORMULA_NUM_RE = re.compile(r"#\d+")
PIN_PROMPT_RE = re.compile(r"(?i)landing tick|--pin")


def _r2(val):
    return str(D(str(val)).quantize(D("0.01"), rounding=ROUND_HALF_UP))


class QuantMarketsSweepTests(unittest.TestCase):
    def test_registration_and_exports(self):
        self.assertEqual(set(quant_markets.GENERATORS), set(TOPICS))
        for tid in TOPICS:
            self.assertTrue(quant.has_topic(tid), f"{tid} not registered in quant")
            self.assertIs(quant.GENERATORS[tid], quant_markets.GENERATORS[tid])
            meta = catalog.topic(tid)
            self.assertFalse(meta["tvm"])
            self.assertIn("calc", meta["drills"])
            self.assertEqual(meta["unlisted"], EXPECTED_UNLISTED_BY_TOPIC[tid])
        for code, entry in quant_markets.OBS_CATALOGUE.items():
            self.assertEqual(len(entry), 3)
            self.assertTrue(all(isinstance(part, str) and part.strip() for part in entry))
            self.assertIn(code, quant.OBS_CATALOGUE)
            self.assertEqual(quant.OBS_CATALOGUE[code], entry)

    def test_import_order_quant_markets_first_registers_cleanly(self):
        code = (
            f"import sys; sys.path.insert(0, {str(TOOLS_DIR)!r}); "
            "import quant_markets, quant; "
            f"missing = [t for t in {TOPICS!r} if not quant.has_topic(t)]; "
            "assert not missing, missing; "
            "assert set(quant_markets.OBS_CATALOGUE) <= set(quant.OBS_CATALOGUE); "
            "item = quant.generate('ch05_margin_trading', 1, short=False); "
            "assert item['unlisted'] == ('margin_call',)"
        )
        res = subprocess.run([sys.executable, "-B", "-c", code], capture_output=True, text=True, check=False)
        self.assertEqual(res.returncode, 0, res.stderr)

    def test_visits_1_to_30_short_and_full_invariants(self):
        anchors_set = set(sheet.V3_ANCHORS)
        for tid in TOPICS:
            meta = catalog.topic(tid)
            topic_anchors = set(meta["formulas"])
            expected_unit = EXPECTED_UNIT_BY_TOPIC[tid]
            expected_unlisted = EXPECTED_UNLISTED_BY_TOPIC[tid]

            for short in (False, True):
                seen_codes = set()
                seen_formula_keys = set()
                seen_questions = set()

                for visit in range(1, 31):
                    with self.subTest(topic=tid, short=short, visit=visit):
                        item = quant.generate(tid, visit, short=short)
                        # Determinism
                        self.assertEqual(item, quant.generate(tid, visit, short=short))
                        self.assertEqual(item["topic_id"], tid)
                        self.assertEqual(item["drill"], "calc")
                        self.assertEqual(item["unit"], expected_unit)
                        self.assertIsNone(item["tvm_walkthrough"])
                        self.assertTrue(item["cue"].strip())

                        # Formula keys & unlisted rules match catalog.py and sheet.V3_ANCHORS
                        self.assertEqual(item["unlisted"], expected_unlisted)
                        if expected_unlisted:
                            self.assertEqual(item["formula_keys"], ())
                        else:
                            self.assertTrue(item["formula_keys"], f"{tid} must specify formula_keys")
                            for fkey in item["formula_keys"]:
                                self.assertIn(fkey, anchors_set)
                                self.assertIn(fkey, topic_anchors)
                                seen_formula_keys.add(fkey)

                        # Question prose hygiene: zero answer leaks, zero semester labels, no --pin ask
                        q_text = item["question"]
                        seen_questions.add(q_text)
                        self.assertIsNone(FORMULA_NUM_RE.search(q_text), f"Formula # leak: {q_text}")
                        self.assertIsNone(PIN_PROMPT_RE.search(q_text), f"Pin prompt leak: {q_text}")
                        self.assertNotIn(item["answer"], q_text, f"Answer {item['answer']} leaked in: {q_text}")
                        if expected_unit == "%":
                            self.assertNotEqual(item["answer"], "6.14")
                            self.assertIn(PCT_PROMPT, q_text)
                        elif expected_unit == "HKD":
                            self.assertIn(HKD_PROMPT, q_text)
                        else:
                            self.assertIn(FX_PROMPT, q_text)

                        # Grade exact answer
                        errs, codes = quant.grade_amount(item, item["answer"])
                        self.assertEqual(errs, [])
                        self.assertEqual(codes, [])
                        self.assertTrue(quant.valid_evidence(item, errs, codes))

                        # Grade every registered alternative and verify evidence + diagnostics
                        self.assertTrue(item["alternatives"], f"Empty alternatives on {tid} v{visit}")
                        for alt_amt, expected_codes in item["alternatives"].items():
                            self.assertNotEqual(alt_amt, item["answer"])
                            self.assertTrue(expected_codes)
                            a_errs, a_codes = quant.grade_amount(item, alt_amt)
                            self.assertEqual(a_errs, ["amount"])
                            self.assertEqual(a_codes, expected_codes)
                            self.assertTrue(quant.valid_evidence(item, a_errs, a_codes))
                            diags = quant.diagnostics(a_codes)
                            self.assertEqual(len(diags), len(a_codes))
                            for diag in diags:
                                self.assertTrue(diag["possible"])
                                self.assertTrue(diag["observation"])
                                self.assertTrue(diag["ask"])
                            for c in a_codes:
                                self.assertIn(c, quant.OBS_CATALOGUE)
                                seen_codes.add(c)

                        # Unmatched wrong answer is valid with empty evidence; bogus codes rejected
                        u_errs, u_codes = quant.grade_amount(item, "9999999.99")
                        self.assertEqual(u_errs, ["amount"])
                        self.assertEqual(u_codes, [])
                        self.assertTrue(quant.valid_evidence(item, u_errs, u_codes))
                        self.assertFalse(quant.valid_evidence(item, ["amount"], ["nonexistent_obs_code"]))
                        self.assertFalse(quant.valid_evidence(item, [], ["margin_inverted_ratio"]))

                # Topic-level coverage across visits 1..30
                self.assertTrue(
                    EXPECTED_OBS_BY_TOPIC[tid].issubset(seen_codes),
                    f"{tid} (short={short}) missing obs: {EXPECTED_OBS_BY_TOPIC[tid] - seen_codes}",
                )
                if not expected_unlisted:
                    self.assertEqual(
                        seen_formula_keys, topic_anchors,
                        f"{tid} (short={short}) unused catalog formula keys: {topic_anchors - seen_formula_keys}",
                    )
                self.assertGreaterEqual(len(seen_questions), 8, f"{tid} (short={short}) lacked question variety")


class QuantMarketsMathAndTrapsTests(unittest.TestCase):
    """Independent financial math spot checks and explicit misconception-trap tests."""

    def test_ch05_margin_trading_math_and_traps(self):
        # Visit 1: p_call_rate (j=0, k=0 -> IM=60%, MM=30%, P0=64)
        item1 = quant.generate("ch05_margin_trading", 1, short=False)
        p0, im, mm = D("64"), D("0.60"), D("0.30")
        p_call = p0 * (1 - im) / (1 - mm)  # 64 * 0.40 / 0.70 = 36.5714... -> 36.57
        self.assertEqual(item1["answer"], _r2(p_call))
        self.assertEqual(item1["formula_keys"], ())
        self.assertEqual(item1["unlisted"], ("margin_call",))
        # Algebraic verification: (P_call - loan_per_share) / P_call == MM
        self.assertAlmostEqual(float((p_call - p0 * (1 - im)) / p_call), float(mm), places=10)

        # Trap: inverted ratio P0 * (1 - MM) / (1 - IM) = 64 * 0.70 / 0.40 = 112.00
        _, codes = quant.grade_amount(item1, _r2(p0 * (1 - mm) / (1 - im)))
        self.assertIn("margin_inverted_ratio", codes)
        # Trap: IM / MM directly = 64 * 0.60 / 0.30 = 128.00
        _, codes = quant.grade_amount(item1, _r2(p0 * im / mm))
        self.assertIn("margin_used_im_not_1_minus", codes)

        # Visit 2: p_call_loan (j=1, k=0 -> shares=100, P0=64, IM=60%, MM=30%, loan=2560)
        item2 = quant.generate("ch05_margin_trading", 2, short=False)
        self.assertIn("100 shares", item2["question"])
        self.assertIn("2,560", item2["question"])
        self.assertEqual(item2["answer"], _r2((D("2560") / D("100")) / D("0.70")))
        # Trap: equity per share / (1 - MM) = 38.40 / 0.70 = 54.86
        _, codes = quant.grade_amount(item2, _r2((D("64") * D("0.60")) / D("0.70")))
        self.assertIn("margin_used_equity_not_loan", codes)

        # Visit 3: p_call_equity (j=2, k=0, idx=3 -> shares=400, P0=136, IM=60%, MM=25%)
        item3 = quant.generate("ch05_margin_trading", 3, short=False)
        self.assertIn("400 shares", item3["question"])
        p_call3 = D("136") * D("0.40") / D("0.75")
        self.assertEqual(item3["answer"], _r2(p_call3))
        _, codes = quant.grade_amount(item3, _r2(D("136") * D("0.75") / D("0.40")))
        self.assertIn("margin_inverted_ratio", codes)

    def test_ch08_hpr_ear_averages_math_and_traps(self):
        # Visit 1: HPR (k=0 -> P0=32, P1=35.20, Div=1.60 -> (3.20 + 1.60)/32 = 15.00%)
        hpr_item = quant.generate("ch08_hpr_ear_averages", 1, short=False)
        self.assertEqual(hpr_item["answer"], "15.00")
        _, codes = quant.grade_amount(hpr_item, "10.00")  # omitted dividend
        self.assertIn("ret_omitted_dividend", codes)
        _, codes = quant.grade_amount(hpr_item, _r2((D("4.80") / D("35.20")) * 100))
        self.assertIn("ret_divided_by_ending_price", codes)
        _, codes = quant.grade_amount(hpr_item, "0.15")
        self.assertIn("rate_decimal_instead_of_percent", codes)

        # Visit 2: EAR from multi-year HPR (k=0 -> years=2, HPR=22% -> 1.22^(1/2) - 1 = 10.45%)
        ear_item = quant.generate("ch08_hpr_ear_averages", 2, short=False)
        expected_ear = ((D("1.22").ln() / D("2")).exp() - 1) * 100
        self.assertEqual(ear_item["answer"], _r2(expected_ear))
        _, codes = quant.grade_amount(ear_item, "11.00")  # HPR / 2 (APR trap)
        self.assertIn("rate_apr_not_ear", codes)
        _, codes = quant.grade_amount(ear_item, "0.10")
        self.assertIn("rate_decimal_instead_of_percent", codes)

        # Visit 3: Arithmetic mean (k=0 -> +18%, -9%, +15% -> 8.00%)
        arith_item = quant.generate("ch08_hpr_ear_averages", 3, short=False)
        self.assertEqual(arith_item["answer"], "8.00")
        geom_3 = ((D("1.18") * D("0.91") * D("1.15")) ** (D(1) / D(3)) - 1) * 100
        _, codes = quant.grade_amount(arith_item, _r2(geom_3))
        self.assertIn("stat_geom_not_arith", codes)

        # Visit 4: Geometric mean (k=0, idx=3 -> +26%, -14%, +12%)
        geom_item = quant.generate("ch08_hpr_ear_averages", 4, short=False)
        rets = (D("0.26"), D("-0.14"), D("0.12"))
        geom_exact = ((sum((1 + r).ln() for r in rets) / D(3)).exp() - 1) * 100
        arith_trap = (sum(rets) / D(3)) * 100
        self.assertEqual(geom_item["answer"], _r2(geom_exact))
        _, codes = quant.grade_amount(geom_item, _r2(arith_trap))
        self.assertIn("stat_arith_not_geom", codes)
        _, codes = quant.grade_amount(geom_item, _r2(geom_exact / 100))
        self.assertIn("rate_decimal_instead_of_percent", codes)

    def test_ch08_hist_risk_normal_math_and_traps(self):
        # Visit 1: Historical sample std dev (k=0 -> +18%, -6%, +12%; mean=8%)
        # Deviations: +10%, -14%, +4% -> SS = 0.01 + 0.0196 + 0.0016 = 0.0312
        # Sample var (T-1=2) = 0.0156 -> std = 12.489996% -> 12.49
        # Pop var (T=3) = 0.0104 -> std = 10.198039% -> 10.20
        hist_item = quant.generate("ch08_hist_risk_normal", 1, short=False)
        self.assertEqual(hist_item["answer"], "12.49")
        _, codes = quant.grade_amount(hist_item, "10.20")
        self.assertIn("stat_used_t_not_t_minus_1", codes)
        _, codes = quant.grade_amount(hist_item, "1.56")
        self.assertIn("stat_variance_not_std", codes)
        _, codes = quant.grade_amount(hist_item, "156.00")
        self.assertIn("stat_variance_not_std", codes)
        _, codes = quant.grade_amount(hist_item, "0.12")
        self.assertIn("rate_decimal_instead_of_percent", codes)

        # Visit 2: Empirical rule upper 95% bound (k=0 -> mean=8.5%, std=14.5% -> 8.5 + 2*14.5 = 37.50)
        emp_item = quant.generate("ch08_hist_risk_normal", 2, short=False)
        self.assertEqual(emp_item["answer"], "37.50")
        _, codes = quant.grade_amount(emp_item, "23.00")  # +1 sigma instead of +2
        self.assertIn("stat_wrong_sigma_multiple", codes)
        _, codes = quant.grade_amount(emp_item, "-20.50")  # lower 95% bound instead of upper
        self.assertIn("stat_wrong_bound_side", codes)
        _, codes = quant.grade_amount(emp_item, "0.38")
        self.assertIn("rate_decimal_instead_of_percent", codes)

        # Visit 4: Empirical rule lower 95% bound (k=1 -> mean=10.5%, std=16.5% -> 10.5 - 33 = -22.50)
        emp_low = quant.generate("ch08_hist_risk_normal", 4, short=False)
        self.assertEqual(emp_low["answer"], "-22.50")
        self.assertEqual(quant.grade_amount(emp_low, "-22.50"), ([], []))

    def test_ch08_prob_expected_return_risk_math_and_traps(self):
        # Visit 1: Scenario E(r) (k=0 -> 0.25*22% + 0.50*9% + 0.25*(-10%) = 7.50%)
        er_item = quant.generate("ch08_prob_expected_return_risk", 1, short=False)
        self.assertEqual(er_item["answer"], "7.50")
        # Equal-weight trap: (22 + 9 - 10) / 3 = 7.00%
        _, codes = quant.grade_amount(er_item, "7.00")
        self.assertIn("prob_equal_weights", codes)
        _, codes = quant.grade_amount(er_item, "0.08")
        self.assertIn("rate_decimal_instead_of_percent", codes)

        # Visit 2: Scenario std dev (k=0, idx=2 -> (0.20, 28%), (0.55, 12%), (0.25, -12%))
        # E(r) = 5.6 + 6.6 - 3.0 = 9.20%; E(r^2) = 0.20*0.0784 + 0.55*0.0144 + 0.25*0.0144 = 0.0272
        # Var = 0.0272 - 0.092^2 = 0.0272 - 0.008464 = 0.018736 -> std = 13.68795% -> 13.69
        std_item = quant.generate("ch08_prob_expected_return_risk", 2, short=False)
        self.assertEqual(std_item["answer"], "13.69")
        _, codes = quant.grade_amount(std_item, "1.87")  # decimal variance * 100
        self.assertIn("stat_variance_not_std", codes)
        _, codes = quant.grade_amount(std_item, "187.36")  # pct-squared variance
        self.assertIn("stat_variance_not_std", codes)
        _, codes = quant.grade_amount(std_item, "0.14")
        self.assertIn("rate_decimal_instead_of_percent", codes)

    def test_ch08_portfolio_diversification_math_and_traps(self):
        # Visit 1: Standard 2-asset E(r) (k=0 -> 60%*12.5% + 40%*6.5% = 10.10%)
        er_item = quant.generate("ch08_portfolio_diversification", 1, short=False)
        self.assertEqual(er_item["answer"], "10.10")
        _, codes = quant.grade_amount(er_item, "9.50")  # equal 50/50 average
        self.assertIn("port_equal_weights", codes)
        _, codes = quant.grade_amount(er_item, "8.90")  # swapped weights 40%*12.5% + 60%*6.5%
        self.assertIn("port_weight_sign_or_swap", codes)

        # Visit 5: Leveraged 2-asset E(r) (j=4, k=2 -> 125%*11.2% - 25%*3.6% = 14.00 - 0.90 = 13.10%)
        lev_item = quant.generate("ch08_portfolio_diversification", 5, short=False)
        self.assertEqual(lev_item["answer"], "13.10")
        _, codes = quant.grade_amount(lev_item, "14.90")  # added +25%*3.6% instead of subtracting
        self.assertIn("port_weight_sign_or_swap", codes)

        # Visit 2: 2-asset portfolio std dev (j=1, k=0 -> w1=0.65, w2=0.35, s1=18%, s2=14%, corr=-0.40)
        std_item = quant.generate("ch08_portfolio_diversification", 2, short=False)
        w1, w2, s1, s2, corr = D("0.65"), D("0.35"), D("0.18"), D("0.14"), D("-0.40")
        var_p = (w1 * s1) ** 2 + (w2 * s2) ** 2 + 2 * w1 * w2 * s1 * s2 * corr
        std_p = var_p.sqrt() * 100
        self.assertEqual(std_item["answer"], _r2(std_p))

        # Trap: weighted average of std devs (ignoring diversification)
        wavg = (w1 * s1 + w2 * s2) * 100
        _, codes = quant.grade_amount(std_item, _r2(wavg))
        self.assertIn("port_weighted_avg_std", codes)

        # Trap: omitted covariance cross-term
        no_cov = ((w1 * s1) ** 2 + (w2 * s2) ** 2).sqrt() * 100
        _, codes = quant.grade_amount(std_item, _r2(no_cov))
        self.assertIn("port_omitted_cov_term", codes)

        # Trap: forgot square root (variance)
        _, codes = quant.grade_amount(std_item, _r2(var_p * 100))
        self.assertIn("stat_variance_not_std", codes)
        _, codes = quant.grade_amount(std_item, _r2(var_p * 10000))
        self.assertIn("stat_variance_not_std", codes)

        # Trap: decimal instead of percentage
        _, codes = quant.grade_amount(std_item, _r2(var_p.sqrt()))
        self.assertIn("rate_decimal_instead_of_percent", codes)

    def test_ch09_real_fx_rate_math_and_traps(self):
        # Visit 1: direct_basket (k=0 -> Tokyo JPY 19.50/HKD, P_dom=70, P_for=1250)
        # e_real = 19.50 * (70 / 1250) = 1.092 -> 1.09
        fx1 = quant.generate("ch09_real_fx_rate", 1, short=False)
        self.assertEqual(fx1["answer"], "1.09")
        self.assertEqual(fx1["unit"], "FX")
        self.assertEqual(fx1["formula_keys"], ())
        self.assertEqual(fx1["unlisted"], ("real_fx",))
        self.assertIn("per HKD 1", fx1["question"])
        self.assertIn("domestic", fx1["question"].lower())
        self.assertIn("foreign", fx1["question"].lower())
        # Trap: inverted price ratio 19.50 * (1250 / 70) = 348.21
        _, codes = quant.grade_amount(fx1, _r2(D("19.50") * D("1250") / D("70")))
        self.assertIn("fx_inverted_price_ratio", codes)
        # Trap: omitted nominal rate 70 / 1250 = 0.06
        _, codes = quant.grade_amount(fx1, _r2(D("70") / D("1250")))
        self.assertIn("fx_omitted_nominal_rate", codes)

        # Visit 2: inflation_basket (k=0, idx=3 -> Singapore SGD 0.17/HKD, P_dom0=240, P_for=36, inf=5%)
        # P_dom = 240 * 1.05 = 252 -> e_real = 0.17 * (252 / 36) = 1.19
        fx2 = quant.generate("ch09_real_fx_rate", 2, short=False)
        self.assertEqual(fx2["answer"], "1.19")
        # Trap: inverted price ratio 0.17 * (36 / 252) = 0.02428 -> 0.02
        _, codes = quant.grade_amount(fx2, _r2(D("0.17") * D("36") / D("252")))
        self.assertIn("fx_inverted_price_ratio", codes)
        # Trap: ignored domestic inflation 0.17 * (240 / 36) = 1.13
        _, codes = quant.grade_amount(fx2, _r2(D("0.17") * D("240") / D("36")))
        self.assertIn("fx_ignored_price_change", codes)


class QuantMarketsEngineIntegrationTests(unittest.TestCase):
    def test_debrief_unlisted_reminders_and_scoped_anchors(self):
        plan_all = {
            "version": 3, "days": 6, "minutes": 15, "repo": None,
            "chapters": [5, 8, 9], "exam_date": None,
            "anchors": {key: idx + 801 for idx, key in enumerate(catalog.formula_keys_for([5, 8, 9]))},
        }
        for tid in TOPICS:
            qid = f"v3-{tid}-calc-1"
            item = engine.problem(qid)
            self.assertEqual(item["topic_id"], tid)
            event = {
                "id": "b1", "v": 4, "question_id": qid, "drill": "calc",
                "stage": "open_book", "errors": [], "evidence": [], "next": None,
            }
            deb = engine.debrief(plan_all, event, item)
            self.assertEqual(deb["answer"], item["answer"])
            self.assertEqual(deb["unit"], item["unit"])
            self.assertNotIn("tvm_walkthrough", deb)
            self.assertTrue(all("unverified" not in ref for ref in deb["references"]), deb["references"])

            if tid == "ch05_margin_trading":
                self.assertEqual(deb["references"], [catalog.UNLISTED_FORMULAS["margin_call"]])
                self.assertIn("UNLISTED — MEMORIZE", deb["references"][0])
            elif tid == "ch09_real_fx_rate":
                self.assertEqual(deb["references"], [catalog.UNLISTED_FORMULAS["real_fx"]])
                self.assertIn("UNLISTED — MEMORIZE", deb["references"][0])
            else:
                self.assertTrue(deb["references"])
                self.assertTrue(all("UNLISTED" not in ref for ref in deb["references"]))

            # Non-TVM drills must reject payment timeline rendering
            with self.assertRaises(ValueError):
                engine.render_timeline(event)

        # Also verify debrief with wrong trap answer surfaces diagnostics cleanly
        fx_qid = "v3-ch09_real_fx_rate-calc-1"
        fx_item = engine.problem(fx_qid)
        wrong_fx = _r2(D("19.50") * D("1250") / D("70"))
        errs, ev_codes = quant.grade_amount(fx_item, wrong_fx)
        self.assertEqual(errs, ["amount"])
        self.assertEqual(ev_codes, ["fx_inverted_price_ratio"])
        deb_wrong = engine.debrief(
            plan_all,
            {
                "id": "b2", "v": 4, "question_id": fx_qid, "drill": "calc",
                "stage": "open_book", "errors": errs, "evidence": ev_codes, "next": None,
            },
            fx_item,
        )
        self.assertEqual(deb_wrong["diagnostics"][0]["possible"], "FX.REAL.INVERTED")
        self.assertIn("UNLISTED — MEMORIZE", deb_wrong["references"][0])

    def test_invalid_visits_and_crosscheck_arithmetic_error(self):
        for bad_visit in (0, -1, "1", 1.5, True):
            for tid in TOPICS:
                with self.assertRaises(ValueError):
                    quant.generate(tid, bad_visit)

        # Force cross-check failure on quant.money / quant.pct_str to confirm ArithmeticError
        real_money = quant.money
        calls = {"n": 0}

        def _skew_first_money(x):
            calls["n"] += 1
            return "0.01" if calls["n"] == 1 else real_money(x)

        with patch("quant.money", side_effect=_skew_first_money):
            with self.assertRaises(ArithmeticError):
                quant.generate("ch09_real_fx_rate", 1, short=False)

        real_pct = quant.pct_str
        pct_calls = {"n": 0}

        def _skew_first_pct(x):
            pct_calls["n"] += 1
            return "99.99" if pct_calls["n"] == 1 else real_pct(x)

        with patch("quant.pct_str", side_effect=_skew_first_pct):
            with self.assertRaises(ArithmeticError):
                quant.generate("ch08_hist_risk_normal", 1, short=False)


if __name__ == "__main__":
    unittest.main()
