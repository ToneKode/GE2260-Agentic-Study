"""Reproducible local adaptive plans, including interrupted and cross-device sessions."""
import json
import sys
import unittest
from argparse import Namespace
from datetime import date, timedelta
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import evidence
import finance
import schedule
import storage
import study
from test_study import GitFixture, Scratch


def plan_for(days=14, minutes=15):
    plan = dict(days=days, minutes=minutes, repo=None, anchors={})
    schedule.initialise(plan, None)
    return plan


def simulate(plan, weak=None):
    groups, rows = {}, []
    for i in range(plan["days"] * 3):
        choice = schedule.choice_at(plan, rows, i)
        q = schedule.problem(choice["question_id"])
        solution = finance.solution(q)
        wrong = q["kind"] == weak
        pin = q["first"] if wrong else q["pin"]
        errors = finance.grade(q, pin, solution["answer"])
        event = dict(id=f"b{i+1}", v=3, question_id=choice["question_id"], stage=choice["stage"],
                     errors=errors, evidence=evidence.observe(q, errors, pin, solution["answer"]))
        groups.setdefault(q["kind"], []).append(event)
        event["next"] = schedule.choose(plan, groups, i+1, date(2030, 1, 1))
        rows.append(event)
    return rows


class RuleTests(unittest.TestCase):
    def test_coverage_and_spacing(self):
        plan = plan_for()
        balanced = simulate(plan)
        self.assertEqual([len(v) for v in schedule.group(balanced).values()], [14]*3)
        for weak in schedule.TOPICS:
            rows = simulate(plan, weak)
            topics = [schedule.recorded(row)["kind"] for row in rows]
            self.assertEqual(tuple(topics[:3]), schedule.TOPICS)
            self.assertGreater(topics.count(weak), 14)
            self.assertFalse(any(a == b for a, b in zip(topics, topics[1:])))
            for i in range(38):
                self.assertEqual(set(topics[i:i+5]), set(schedule.TOPICS))
            self.assertIsNone(rows[-1]["next"])
            self.assertTrue(all(r["stage"] == "blind" for r in rows[-3:]))

    def test_recurring_match_then_recovery(self):
        def event(i, codes):
            return dict(id=f"b{i}", errors=["amount"] if codes else [],
                        stage="open_book", evidence=codes)
        prior = [event(1, ["amount_reverse_hop"]), event(4, ["amount_reverse_hop"])]
        groups = {"deferred": prior, "due": [event(2, [])],
                  "balance": [event(3, ["amount_at_subtotal"]), event(5, [])]}
        plan = plan_for()
        self.assertEqual(schedule.select(plan, groups, 5, False),
                         dict(question_id="t3-deferred-3", reason="recurrence", stage="open_book"))
        prior.append(event(6, []))
        groups["due"].append(event(7, []))
        # Both topics are recovering. The older balance attempt wins the tie.
        self.assertEqual(schedule.select(plan, groups, 7, False),
                         dict(question_id="t3-balance-3", reason="check_recovery", stage="blind"))
        groups["balance"].append(event(8, []))
        self.assertEqual(schedule.select(plan, groups, 8, False),
                         dict(question_id="t3-deferred-4", reason="check_recovery", stage="blind"))
        prior.append(event(9, []))
        self.assertEqual(schedule.priority(prior, 10, False)[2], "spacing")

    def test_extended_bank_and_short_sessions(self):
        for minutes in (5, 15):
            rows = simulate(plan_for(365, minutes), "due")
            questions = [schedule.recorded(row) for row in rows]
            self.assertEqual(len({r["question_id"] for r in rows}), 1095)
            self.assertEqual(len({q["question"] for q in questions}), 1095)
            self.assertEqual(max(q["n"] for q in questions), 4 if minutes == 5 else 5)
            for topic in schedule.TOPICS:
                self.assertGreater(len({q["pin"] for q in questions if q["kind"] == topic}), 1)

    def test_deadline_caps_days_and_freezes_first_selection(self):
        now = date(2030, 1, 1)
        with patch.object(schedule, "today", return_value=now):
            for distance in (0, 1, 2, 3, 20):
                plan = dict(days=14, minutes=15, repo=None, anchors={})
                schedule.initialise(plan, (now + timedelta(days=distance)).isoformat())
                storage.check_plan(plan)
                self.assertEqual(plan["days"], max(1, min(distance, 14)))
                self.assertEqual(plan["first"]["stage"], "blind" if distance <= 2 else "open_book")
            for invalid in ("2029-12-31", "2030-02-30", "20300105", ""):
                with self.assertRaises(ValueError):
                    schedule.initialise(dict(days=14, minutes=15), invalid)


class AdaptiveSessions(Scratch):
    def test_identity_and_replay_after_reordering(self):
        self.cli("init", "--local", "--adaptive", "--days", "2")
        for i, pin, amount in ((1, 2, "799.87"), (2, 3, "1486.26"), (3, 2, "1731.79")):
            ctx = json.loads(self.cli("next", "--demo"))
            self.assertTrue(ctx["question_id"].startswith("t3-"))
            self.assertEqual(ctx["question"], schedule.problem(ctx["question_id"])["question"])
            self.assertEqual(finance.solution(schedule.problem(ctx["question_id"])),
                             finance.solution(finance.problem(i-1)))
            self.cli("grade", ctx["id"], "--question-id", ctx["question_id"],
                     "--pin", str(pin), "--amount", amount, "--demo")
        log = self.dest/storage.LOG
        before = log.read_bytes()
        ctx = json.loads(self.cli("next", "--demo"))
        self.assertEqual(ctx, json.loads(self.cli("next", "--demo")))
        self.assertEqual(ctx["id"], "b4")
        self.assertEqual(ctx["question_id"], "t3-due-2")
        self.assertEqual(ctx["history"]["focus"]["evidence"], "amount_at_subtotal")
        self.assertEqual(ctx["reason"], "retry")
        self.assertNotIn("answer", ctx)
        self.assertNotIn("subtotal", ctx)
        self.assertNotIn("pin", ctx)
        self.cli("timeline", "b4", fail=True)
        q = schedule.problem(ctx["question_id"])
        s = finance.solution(q)
        grade = ("grade", "b4", "--demo", "--pin", str(s["pin"]), "--amount", s["answer"])
        self.cli(*grade, fail=True)
        self.cli(*grade, "--question-id", "t3-deferred-2", fail=True)
        self.cli(*grade, "--question-id", "t2-due-2", fail=True)
        self.assertEqual(log.read_bytes(), before)
        grade += ("--question-id", ctx["question_id"])
        result = json.loads(self.cli(*grade))
        self.assertEqual(result["errors"], [])
        self.assertNotIn("next", result)
        self.assertIn(s["answer"], self.cli("timeline", "b4"))
        for i in range(2):
            ctx = json.loads(self.cli("next", "--demo"))
            self.cli("grade", ctx["id"], "--question-id", ctx["question_id"],
                     "--pin", "0", "--amount", "0", "--demo")
        last = log.read_bytes()
        self.assertIn("already recorded", self.cli(*grade))
        self.cli("grade", "b4", "--demo", "--pin", "0", "--amount", "0",
                 "--question-id", "t3-due-2", fail=True)
        self.assertEqual(log.read_bytes(), last)
        self.assertTrue(json.loads(self.cli("next", "--demo"))["complete"])
        report = json.loads(self.cli("review"))
        self.assertEqual(sum(r["attempts"] for r in report), 6)
        self.assertEqual(sum(r["blind"]["attempts"] for r in report), 3)
        self.assertIn(s["answer"], self.cli("timeline", "b4"))

    def test_fixed_plan_rejects_adaptive_options(self):
        self.cli("init", "--local", "--exam-date", "2099-01-01", fail=True)
        self.cli("init", "--local")
        self.cli("grade", "b1", "--question-id", "t3-deferred-1", "--demo",
                 "--pin", "2", "--amount", "799.87", fail=True)
        self.assertNotIn("question_id", json.loads(self.cli("next", "--demo")))

    def test_deadline_crossing_cannot_replace_pending_question(self):
        init = Namespace(state=self.dest, command="init", adaptive=True, local=True, repo=None,
                         days=14, minutes=15, exam_date="2030-01-11")
        with patch.object(schedule, "today", return_value=date(2030, 1, 1)):
            self.assertEqual(study.run(init)["days"], 10)
        plan, rows = storage.load(self.dest)
        shown = study.context(plan, rows)
        self.assertEqual(shown["stage"], "open_book")
        args = Namespace(command="grade", state=self.dest, id="b1", demo=True,
                         pin=2, amount="799.87", question_id=shown["question_id"])
        with patch.object(schedule, "today", return_value=date(2030, 1, 10)):
            self.assertEqual(shown, study.context(*storage.load(self.dest)))
            self.assertEqual(study.run(args)["stage"], "open_book")
        with patch.object(schedule, "today", side_effect=AssertionError("clock accessed on replay")):
            self.assertEqual(study.run(args)["status"], "already recorded")
            self.assertEqual(study.context(*storage.load(self.dest))["stage"], "blind")

    def test_interrupted_atomic_grade(self):
        self.cli("init", "--local", "--adaptive")
        before = self.cli("next", "--demo")
        args = Namespace(command="grade", state=self.dest, id="b1", demo=True,
                         pin=2, amount="799.87", question_id=json.loads(before)["question_id"])
        with patch.object(storage.os, "replace", side_effect=OSError("interrupted")):
            with self.assertRaises(OSError):
                study.run(args)
        self.assertEqual(self.cli("next", "--demo"), before)
        self.assertEqual((self.dest/storage.LOG).read_bytes(), b"")
        self.assertEqual(study.run(args)["status"], "saved locally")
        self.assertEqual(json.loads(self.cli("next", "--demo"))["id"], "b2")


class AdaptiveSync(GitFixture):
    def setUp(self):
        super().setUp()
        schedule.initialise(self.plan, None)
        self.plan["anchors"] = {"pv": 81, "fv": 92}
        storage.save(self.dest/storage.PLAN, storage.encode(self.plan))
        self.rows = simulate(self.plan, "due")[:3]
        storage.save(self.dest/storage.LOG, "".join(map(storage.encode, self.rows)))

    def test_reordered_question_survives_push_retry_clone_and_import(self):
        before = self.cli("next")
        self.assertEqual(json.loads(before)["question_id"], "t3-due-2")
        self.retry_push()
        self.dest = self.base / "fresh"
        storage.git(self.base, "clone", str(self.remote), str(self.dest))
        self.assertEqual(set(storage.git(self.dest, "ls-files").splitlines()), storage.ALLOWED)
        self.assertEqual(before, self.cli("next"))
        labels = self.base/"sheet.md"
        labels.write_text("- 812 | pv | synthetic\n- 815 | fv | synthetic\n")
        self.cli("import", str(labels), "--verified")
        self.assertEqual(before, self.cli("next"))
        q = schedule.problem("t3-due-2")
        result = json.loads(self.cli("grade", "b4", "--question-id", "t3-due-2",
                                     "--pin", "0", "--amount", "0"))
        self.assertEqual(result["reference"], "#815")
        self.assertEqual(result["answer"], finance.solution(q)["answer"])
        storage.git(self.dest, "config", "user.email", "test@example.invalid")
        storage.git(self.dest, "config", "user.name", "Fixture")
        storage.sync(self.dest, self.repo)
        self.assertEqual(storage.git(self.remote, "rev-parse", "main"), storage.local_tip(self.dest))

    def test_reject_tampering_before_sync(self):
        row = self.rows[-1]
        for change in ({"next": None}, {"next": row["next"] | {"answer": "private"}},
                       {"next": row["next"] | {"question_id": "t3-deferred-2"}},
                       {"next": row["next"] | {"question_id": "t2-due-2"}},
                       {"question_id": "t3-balance-2"}, {"stage": "blind"},
                       {"v": 2}, {"v": 3.0}, {"notes": "private"}):
            with self.subTest(change=change):
                storage.save(self.dest/storage.LOG, "".join(map(storage.encode,
                                                               self.rows[:-1] + [row | change])))
                with self.assertRaises(ValueError):
                    storage.sync(self.dest, self.repo)
        for change in ({"exam_date": "private"}, {"first": None},
                       {"first": self.plan["first"] | {"question_id": "t9-deferred-1"}},
                       {"first": self.plan["first"] | {"stage": "blind"}}):
            with self.assertRaises(ValueError):
                storage.check_plan(self.plan | change)
        storage.private_owner.assert_not_called()

    def test_disallow_rewriting_synced_plan(self):
        storage.sync(self.dest, self.repo)
        storage.save(self.dest/storage.PLAN, storage.encode(self.plan | {"days": 10}))
        with self.assertRaisesRegex(ValueError, "synced adaptive"):
            storage.sync(self.dest, self.repo)
