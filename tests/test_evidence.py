"""Synthetic Chapter 3 observations and recovery. No model or network required."""
import json
import sys
import unittest
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import evidence
import finance
import study


class EvidenceTests(unittest.TestCase):
    def observe(self, q, tick, amount):
        errors = finance.grade(q, tick, amount)
        codes = evidence.observe(q, errors, tick, amount)
        self.assertTrue(evidence.valid(q, errors, codes))
        return codes

    def test_independent_examples(self):
        cases = [
            (0, 3, "799.87", ["pin_at_first_payment"]),
            (0, 0, "848.58", ["pin_at_target", "amount_at_subtotal"]),
            (0, 2, "900.26", ["amount_reverse_hop"]),
            (1, 3, "1486.26", ["amount_at_subtotal"]),
            (1, 3, "1429.10", ["amount_reverse_hop"]),
            (1, 3, "1895.71", ["amount_one_payment_extra"]),
            (1, 3, "1181.71", ["amount_one_payment_missing"]),
            (2, 2, "2131.79", ["amount_includes_paid"]),
            (2, 2, "2030.28", ["amount_one_payment_extra"]),
            (2, 2, "1418.38", ["amount_one_payment_missing"]),
            (1, 9, "1486.25", []),
            (0, 3, "800.00", ["pin_at_first_payment"]),
        ]
        for i, pin, amount, expected in cases:
            with self.subTest(i=i, amount=amount):
                self.assertEqual(self.observe(finance.problem(i), pin, amount), expected)

    def test_zero_rate_ambiguous_loan(self):
        q = dict(finance.problem(2), rate=Decimal(0))
        codes = self.observe(q, 2, "2400.00")
        self.assertEqual(codes, ["amount_one_payment_extra", "amount_includes_paid"])
        self.assertFalse(evidence.valid(q, ["amount"], codes[:1]))
        self.assertEqual(self.observe(q, 2, "2000.00"), [])
        self.assertEqual(len(evidence.questions({"evidence": codes})), 2)

    def test_no_false_matches_or_solution_leak_over_14_days(self):
        rows = []
        for i in range(42):
            q = finance.problem(i)
            s = finance.solution(q)
            self.assertEqual(self.observe(q, s["pin"], s["answer"]), [])
            self.assertEqual(self.observe(q, -1, "0"), [])
            ctx = study.context({"days": 14, "minutes": 15}, rows)
            self.assertEqual(ctx["id"], f"b{i+1}")
            self.assertLess(len(json.dumps(ctx)), 600)
            self.assertNotIn(s["answer"], json.dumps(ctx))
            self.assertNotIn(s["subtotal"], json.dumps(ctx))
            self.assertNotIn("ask", json.dumps(ctx))
            if i >= 3:
                self.assertEqual(ctx["history"]["focus"]["evidence"], "pin_at_first_payment")
            amount = s["subtotal"] if s["hop"] else "0"
            codes = self.observe(q, q["first"], amount)
            rows.append(dict(id=ctx["id"], v=2, errors=["pin", "amount"], evidence=codes))

    def test_recovery_and_new_failure(self):
        rows = []
        def record(errors, codes, expected):
            rows.append(dict(id=f"b{3*len(rows)+1}", errors=errors, v=2, evidence=codes))
            pattern = next(evidence.patterns(rows))
            self.assertEqual(pattern["status"], expected)
            return pattern
        hit = ["amount_at_subtotal"]
        record(["amount"], hit, "observed")
        record(["amount"], hit, "recurring")
        record([], [], "recovery_started")
        record([], [], "recovery_reinforced")
        result = record(["amount"], hit, "recurred")
        self.assertEqual(result["matches"], 3)
        self.assertEqual(result["last"], "b13")
        self.assertEqual(result["correct_streak"], 0)
        self.assertIn("b13", result["summary"])
        record([], [], "recovery_started")
        record(["pin"], [], "recurred")
        self.assertEqual(next(evidence.patterns(rows))["correct_streak"], 0)

    def test_latest_match_uses_saved_order_and_expires(self):
        rows = [dict(id=f"b{i}", errors=["amount"], v=2, evidence=[]) for i in range(1, 16)]
        rows[0]["evidence"] = ["amount_at_subtotal"]
        rows[3].update(errors=["pin", "amount"], evidence=["pin_at_target", "amount_at_subtotal"])
        plan = dict(days=14, minutes=15)
        self.assertEqual(study.context(plan, rows[:6])["history"]["focus"]["evidence"], "pin_at_target")
        self.assertNotIn("focus", study.context(plan, rows)["history"])

    def test_only_comparable_attempts_drive_focus(self):
        rows = [dict(id="b1", errors=["amount"], v=2, evidence=["amount_reverse_hop"])]
        plan = dict(days=14, minutes=15)
        for i in range(2, 11):
            history = study.context(plan, rows)["history"]
            if i in (4, 7):
                self.assertEqual(history["focus"]["status"],
                                 "observed" if i == 4 else "recovery_started")
            else:
                self.assertNotIn("focus", history)
            rows.append(dict(id=f"b{i}", errors=[], v=2, evidence=[]))
        self.assertEqual(next(evidence.patterns(study.by_topic(rows)["deferred"]))["correct_streak"], 3)
