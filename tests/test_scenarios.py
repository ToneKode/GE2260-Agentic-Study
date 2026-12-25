"""Audited English scenario bank, non-spoiler checks and t2/t3 bank isolation."""
import json
import re
import sys
import unittest
import xml.etree.ElementTree as ET
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import evidence
import finance
import scenarios
import schedule
import storage
import study
import timeline
from test_schedule import simulate
from test_study import GitFixture

FORBIDDEN = re.compile(
    r"(?i)\b(?:deferred|annuity|due|ordinary|perpetuity|discount|compound|subtotal|"
    r"hop|pin|present value|future value|pv|fv|beginning of|monthly|quarterly|"
    r"semi-?annual|weekly|daily|apr|nominal)\b|#\d+"
)


class ScenarioBankTests(unittest.TestCase):
    def test_all_3288_t3_variants_preserve_math_and_hide_spoilers(self):
        numeric_keys = ("kind", "p", "rate", "n", "first", "target", "pin")
        for bank in ("t3", "t3s"):
            legacy_bank = bank.replace("t3", "t2")
            for kind in schedule.TOPICS:
                for visit in range(1, 549):
                    q3 = schedule.problem(f"{bank}-{kind}-{visit}")
                    q2 = schedule.problem(f"{legacy_bank}-{kind}-{visit}")
                    for key in numeric_keys:
                        self.assertEqual(q3[key], q2[key])
                    s = finance.solution(q3)
                    text = q3["question"]
                    self.assertNotEqual(text, q2["question"])
                    self.assertIn(f"HK${q3['p']}", text)
                    self.assertIn(f"Effective annual rate {scenarios._rate_pct(q3['rate'])}%.", text)
                    self.assertNotIn(s["answer"], text)
                    self.assertNotIn(s["subtotal"], text)
                    self.assertIsNone(FORBIDDEN.search(text), f"Spoiler in {bank}-{kind}-{visit}: {text}")
            # Timeline renders only numeric fields, independent of scenario text.
            sample = schedule.problem(f"{bank}-deferred-1")
            legacy = schedule.problem(f"{legacy_bank}-deferred-1")
            html = timeline.render(sample)
            self.assertEqual(html, timeline.render(legacy))
            ET.fromstring(re.search(r"<svg.*?</svg>", html, re.S)[0])

    def test_template_diversity_determinism_and_uniqueness(self):
        for kind in schedule.TOPICS:
            self.assertEqual(len(scenarios.TEMPLATES[kind]), 8)
            ids = [scenarios.template_id(kind, v) for v in range(1, 10)]
            self.assertEqual(len(set(ids[:8])), 8)
            self.assertEqual(ids[0], ids[8])
            stems = [schedule.problem(f"t3-{kind}-{v}")["question"].split(" Effective ")[0]
                     for v in range(1, 9)]
            self.assertEqual(len(set(stems)), 8)
            self.assertEqual(schedule.problem(f"t3-{kind}-3"), schedule.problem(f"t3-{kind}-3"))

    def test_legacy_v1_and_t2_remain_frozen(self):
        prefixes = ("Receive HK$", "Deposit HK$", "A loan has ")
        for i in range(1095):
            q = finance.problem(i)
            finance.solution(q)
            self.assertTrue(q["question"].startswith(prefixes[i % 3]))
        for kind, prefix in zip(schedule.TOPICS, prefixes):
            self.assertTrue(schedule.problem(f"t2-{kind}-1")["question"].startswith(prefix))
            self.assertTrue(schedule.problem(f"t2s-{kind}-1")["question"].startswith(prefix))

    def test_rate_formatting_ordinals_and_invalid_inputs(self):
        self.assertEqual(scenarios._rate_pct(Decimal("0")), "0")
        self.assertEqual(scenarios._rate_pct(Decimal("0.045")), "4.5")
        self.assertEqual(scenarios._rate_pct(Decimal("0.10")), "10")
        self.assertEqual([scenarios._ordinal(k) for k in (1, 2, 3, 4, 11, 12, 13, 21, 22, 23)],
                         ["1st", "2nd", "3rd", "4th", "11th", "12th", "13th", "21st", "22nd", "23rd"])
        for bad in ("t9-deferred-1", "t3ss-deferred-1", "t3-deferred-0", "t3-deferred-01",
                    "t3-other-1", "t3-deferred", "s-deferred-1", "t3-deferred-²", 123):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    schedule.problem(bad)
        with self.assertRaises(ValueError):
            scenarios.render(dict(kind="deferred", p=Decimal(300), rate=Decimal("0.03"),
                                  n=1, first=2, target=0, pin=1), 1)
        with self.assertRaises(ValueError):
            scenarios.render(dict(kind="due", p=Decimal(300), rate=Decimal("0.03"),
                                  n=2, first=0, target=2, pin=1), 1)
        with self.assertRaises(ValueError):
            scenarios.render(dict(kind="balance", p=Decimal(300), rate=Decimal("0.03"),
                                  n=3, first=2, target=0, pin=0), 1)
        with self.assertRaises(ValueError):
            schedule.initialise(dict(days=14, minutes=15), None, family="t9")

    def test_adaptive_t3_next_json_stays_compact_and_spoiler_free(self):
        for minutes in (5, 15):
            plan = dict(days=14, minutes=minutes, repo=None, anchors={})
            schedule.initialise(plan, None)
            self.assertTrue(plan["first"]["question_id"].startswith("t3s-" if minutes == 5 else "t3-"))
            rows = []
            for i in range(42):
                ctx = study.context(plan, rows)
                payload = json.dumps(ctx, ensure_ascii=False)
                self.assertLess(len(payload), 640, payload)
                q = schedule.problem(ctx["question_id"])
                s = finance.solution(q)
                self.assertNotIn("pin", ctx)
                self.assertNotIn("answer", ctx)
                self.assertNotIn("subtotal", ctx)
                self.assertNotIn(s["answer"], payload)
                self.assertNotIn(s["subtotal"], payload)
                self.assertNotIn("ask", payload)
                extra = finance.stream(q["p"], q["rate"], q["n"] + 1, q["first"], q["target"])
                errs = finance.grade(q, q["first"], finance.money(extra))
                ev = dict(id=ctx["id"], v=3, question_id=ctx["question_id"], stage=ctx["stage"],
                          errors=errs, evidence=evidence.observe(q, errs, q["first"], finance.money(extra)))
                ev["next"] = schedule.choose(plan, schedule.group(rows + [ev]), i + 1, schedule.today())
                rows.append(ev)


class LegacyT2CompatibilitySync(GitFixture):
    def setUp(self):
        super().setUp()
        schedule.initialise(self.plan, None, family="t2")
        self.plan["anchors"] = {"pv": 81, "fv": 92}
        storage.save(self.dest / storage.PLAN, storage.encode(self.plan))
        self.rows = simulate(self.plan, "due")[:3]
        storage.save(self.dest / storage.LOG, "".join(map(storage.encode, self.rows)))

    def test_existing_t2_plan_replays_advances_and_syncs_without_switching_bank(self):
        ctx = json.loads(self.cli("next"))
        self.assertEqual(ctx["question_id"], "t2-due-2")
        self.assertTrue(ctx["question"].startswith("Deposit HK$"))
        storage.sync(self.dest, self.repo)
        q = schedule.problem("t2-due-2")
        s = finance.solution(q)
        res = json.loads(self.cli("grade", "b4", "--question-id", "t2-due-2",
                                  "--pin", str(s["pin"]), "--amount", s["answer"]))
        self.assertEqual(res["errors"], [])
        after = json.loads(self.cli("next"))
        self.assertTrue(after["question_id"].startswith("t2-"))
        storage.sync(self.dest, self.repo)
        # Fresh clone preserves exact t2 state.
        clone = self.base / "clone-t2"
        storage.git(self.base, "clone", str(self.remote), str(clone))
        self.dest = clone
        self.assertEqual(json.loads(self.cli("next")), after)

    def test_reject_cross_bank_tampering_between_t2_and_t3(self):
        bad_next = self.rows[-1] | {"next": self.rows[-1]["next"] | {"question_id": "t3-due-2"}}
        storage.save(self.dest / storage.LOG, "".join(map(storage.encode, self.rows[:-1] + [bad_next])))
        with self.assertRaises(ValueError):
            storage.sync(self.dest, self.repo)
        storage.private_owner.assert_not_called()
        # With existing t2 rows, switching plan.first to t3 fails load validation before network access.
        storage.save(self.dest / storage.LOG, "".join(map(storage.encode, self.rows)))
        switched = self.plan | {"first": self.plan["first"] | {"question_id": "t3-deferred-1"}}
        storage.save(self.dest / storage.PLAN, storage.encode(switched))
        with self.assertRaisesRegex(ValueError, "Invalid adaptive attempt"):
            storage.sync(self.dest, self.repo)
        storage.private_owner.assert_not_called()
        # With an empty log already synced on t2, switching plan.first to t3 is rejected against remote.
        storage.save(self.dest / storage.PLAN, storage.encode(self.plan))
        storage.save(self.dest / storage.LOG, "")
        storage.sync(self.dest, self.repo)
        storage.save(self.dest / storage.PLAN, storage.encode(switched))
        with self.assertRaisesRegex(ValueError, "synced adaptive"):
            storage.sync(self.dest, self.repo)
