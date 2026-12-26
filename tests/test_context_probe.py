"""Synthetic demos only. Harness isolation itself needs a live control."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TOOLS = Path(__file__).resolve().parents[1] / "tools"
sys.path.insert(0, str(TOOLS))
import context_probe as probe
import storage as db


class ProbeTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dest = Path(tmp.name)
        self.plan = self.dest / db.PLAN
        self.log = self.dest / db.LOG
        self.guard = self.dest / probe.FILE
        db.save(self.plan, db.encode(dict(version=1, days=4, minutes=15, repo=None, anchors={})))
        self.advance(0)

    def advance(self, count):
        db.save(self.log, "".join(db.encode({"id": f"b{i+1}", "errors": ["pin"] if i == 0 else []})
                                  for i in range(count)))

    def cli(self, *args, fail=False):
        cmd = [sys.executable, "-B", str(TOOLS / "context_probe.py"), *args, "--state", str(self.dest)]
        before = self.plan.read_bytes(), self.log.read_bytes()
        result = subprocess.run(cmd, text=True, capture_output=True)
        self.assertEqual(before, (self.plan.read_bytes(), self.log.read_bytes()))
        self.assertEqual(result.returncode, int(fail), result.stderr)
        if fail:
            self.assertNotIn("Traceback", result.stderr)
            self.assertEqual(result.stdout, "")
            return result.stderr
        return result.stdout

    def check(self, after, recall, burst, topic="deferred", fail=False):
        return self.cli("check", "--after", str(after), "--recall", recall,
                        "--next", burst, topic, fail=fail)

    def test_one_use_and_completion(self):
        cues = json.loads(self.cli("start"))["recall_after"]
        self.assertEqual(list(cues), ["3", "6", "9", "12"])
        self.assertEqual(len(set(cues.values())), 4)
        self.cli("start", fail=True)
        for key, code in cues.items():
            self.assertNotIn(code, self.guard.read_text())
            self.advance(int(key))
            burst, topic = ("complete", "review") if key == "12" else (f"b{int(key)+1}", "deferred")
            result = self.check(key, code, burst, topic)
            self.assertEqual(json.loads(result), dict(recall_match=True, state_match=True,
                                                       action="continue"))
            self.assertNotIn(code, result)
            self.check(key, code, burst, topic, fail=True)
        self.cli("packet", fail=True)

    def test_independent_signals(self):
        cues = json.loads(self.cli("start"))["recall_after"]
        self.check(3, "wrong", "b4", fail=True)
        self.advance(3)
        self.assertEqual(json.loads(self.check(3, "wrong", "b4"))["action"], "refresh_instructions")
        self.advance(6)
        self.assertEqual(json.loads(self.check(6, cues["3"], "b7"))["action"], "review_session")
        self.advance(9)
        self.assertEqual(json.loads(self.check(9, cues["9"], "b10", "due")),
                         dict(recall_match=True, state_match=False, action="reconcile_with_next"))
        self.advance(12)
        self.assertEqual(json.loads(self.check(12, "wrong", "complete", "review"))["action"],
                         "refresh_instructions")

    def test_packet_recovery(self):
        self.advance(3)
        self.cli("start", fail=True)
        message = self.cli("packet")
        self.assertEqual(message, self.cli("packet"))
        self.assertIn("No tools", message)
        swarm = self.cli("packet", "--swarm")
        self.assertIn("only post_message once", swarm)
        self.assertEqual(swarm.splitlines()[1:], message.splitlines()[1:])
        ctx = json.loads(message.split("\n", 1)[1])
        self.assertEqual(ctx["id"], "b4")
        self.assertEqual(ctx["history"]["recent_errors"], {"pin": 1})
        self.assertFalse(self.guard.exists())

    def test_excludes_private_or_unsafe_destinations(self):
        plan = json.loads(self.plan.read_text())
        for extra in ({"repo": "alice/study"}, {"anchors": {"pv": 801}}):
            db.save(self.plan, db.encode(plan | extra))
            self.cli("start", fail=True)
            self.assertFalse(self.guard.exists())
        db.save(self.plan, db.encode(plan))
        self.guard.symlink_to(self.plan)
        self.cli("start", fail=True)
        self.guard.unlink()
        (self.dest / ".git").mkdir()
        self.cli("start", fail=True)
        self.assertFalse(self.guard.exists())

    def test_evidence_baseline(self):
        messages = list(probe.baseline(with_evidence=True))
        self.assertEqual(len(messages), 84)
        for i, message in enumerate(messages):
            ctx = json.loads(message.split("\n", 1)[1])
            self.assertEqual("focus" in ctx["history"], i >= 45)
            self.assertLess(len(message.encode()), 800)

    def test_bounded_messages(self):
        messages = list(probe.baseline())
        self.assertEqual(len(messages), 84)
        for i, message in enumerate(messages):
            ctx = json.loads(message.split("\n", 1)[1])
            self.assertEqual(ctx["id"], f"b{i%42+1}")
            self.assertEqual(set(ctx), {"id", "day", "burst", "days_planned", "minutes",
                                        "topic", "history", "question"})
            self.assertLess(len(message.encode()), 800)
