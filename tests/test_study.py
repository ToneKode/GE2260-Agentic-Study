"""Only disposable data. The sync suite uses local Git and no network."""
import json
import re
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
import xml.etree.ElementTree as ET
from decimal import Decimal as D
from pathlib import Path
from unittest.mock import patch

TOOLS = Path(__file__).resolve().parents[1] / "tools"
sys.path.insert(0, str(TOOLS))
import finance
import sheet
import storage
import study
import timeline


class MathTests(unittest.TestCase):
    def test_independent_fixtures(self):
        for i, (pin, expected) in enumerate([(2, "799.87"), (3, "1545.71"), (2, "1731.79")]):
            q = finance.problem(i)
            self.assertEqual(finance.grade(q, pin, expected), [])
            self.assertEqual(finance.grade(q, pin+1, expected), ["pin"])
            self.assertEqual(finance.grade(q, pin, "0"), ["amount"])

    def test_edge_cases(self):
        self.assertEqual(finance.payment(300, 0, 3), 100)
        self.assertEqual(finance.stream(100, 0, 3, 0, 3), 300)
        self.assertEqual(finance.stream(100, ".1", 2, 0, 2), D("231"))
        for rate, n in [(-1, 1), (".03", 0), ("NaN", 5), ("inf", 3), (0, 2.5)]:
            with self.assertRaises(ValueError):
                finance.stream(1, rate, n)
        for value in ["NaN", "Infinity", "1.005"]:
            with self.assertRaises(ValueError):
                finance.grade(finance.problem(0), 2, value)

    def test_all_14_days(self):
        for i in range(42):
            q = finance.problem(i)
            s = finance.solution(q)
            svg = re.search(r"<svg.*?</svg>", timeline.render(q), re.S)[0]
            ET.fromstring(svg)
            self.assertIn(s["subtotal"], svg)
            self.assertIn(f't={q["target"]}', svg)

    def test_crosscheck(self):
        with patch.object(finance, "stream", return_value=D("1")):
            with self.assertRaises(ArithmeticError):
                finance.solution(finance.problem(0))


class IdentityTests(unittest.TestCase):
    def test_only_private_writable_personal_repositories(self):
        base = {"full_name": "alice/study", "private": True, "visibility": "private",
                "permissions": {"push": True}, "owner": {"login": "alice"}}
        for override in [{}, {"private": False}, {"visibility": "public"},
                         {"permissions": {"push": False}}, {"owner": {"login": "bob"}},
                         {"full_name": "alice/other"}]:
            def response(obj):
                return subprocess.CompletedProcess([], 0, stdout=json.dumps(obj))
            with patch.object(storage.subprocess, "run",
                              side_effect=[response(base | override), response({"login": "alice"})]):
                self.assertEqual(storage.private_owner("alice/study"), not override)

    def test_missing_gh_fails_closed(self):
        with patch.object(storage.subprocess, "run", side_effect=FileNotFoundError()):
            self.assertFalse(storage.private_owner("alice/study"))


class Scratch(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        self.dest = self.base / "my-study"

    def cli(self, *args, fail=False):
        res = subprocess.run([sys.executable, str(TOOLS/"study.py"), "--state",
                              str(self.dest), *args], capture_output=True, text=True)
        if fail:
            self.assertNotEqual(res.returncode, 0)
            self.assertNotIn("Traceback", res.stderr)
            return res.stderr
        self.assertEqual(res.returncode, 0, res.stderr)
        return res.stdout


class SessionTests(Scratch):
    def test_three_fresh_processes_and_next_day(self):
        self.cli("init", "--local")
        self.cli("init", "--local", fail=True)
        self.cli("next", fail=True)
        self.cli("timeline", "b1", fail=True)
        for i, answer in enumerate(["0", "1545.71", "1731.79"]):
            ctx = json.loads(self.cli("next", "--demo"))
            self.assertEqual(ctx["burst"], i+1)
            self.assertNotIn("answer", ctx)
            self.assertLess(len(json.dumps(ctx)), 600)
            self.assertEqual(ctx["history"]["attempts"], 0)
            command = ("grade", ctx["id"], "--pin", str((2, 3, 2)[i]),
                       "--amount", answer, "--demo")
            self.cli(*command)
            self.assertIn("already recorded", self.cli(*command))
        self.assertIn("799.87", self.cli("timeline", "b1"))
        self.cli("grade", "b1", "--pin", "2", "--amount", "799.87", "--demo", fail=True)
        self.cli("grade", "b5", "--pin", "2", "--amount", "0", "--demo", fail=True)
        next_day = json.loads(self.cli("next", "--demo"))
        self.assertEqual(next_day["day"], 2)
        self.assertEqual(next_day["history"]["recent_errors"], {"amount": 1})
        self.assertEqual(sum(r["correct"] for r in json.loads(self.cli("review"))), 2)
        self.assertEqual(len(storage.load(self.dest)[1]), 3)

    def test_v1_replay_then_new_observation(self):
        self.cli("init", "--local")
        log = self.dest / storage.LOG
        prefix = b'{"errors":["pin","amount"],"id":"b1"}\n'
        log.write_bytes(prefix)
        replay = json.loads(self.cli("grade", "b1", "--pin", "3", "--amount", "800", "--demo"))
        self.assertEqual(replay["diagnostics"], [])
        self.assertEqual(log.read_bytes(), prefix)
        command = ("grade", "b2", "--pin", "3", "--amount", "1486.26", "--demo")
        grade = json.loads(self.cli(*command))
        self.assertEqual(grade["diagnostics"][0]["possible"], "TVM.HOP.OMITTED")
        self.assertTrue(grade["diagnostics"][0]["ask"].endswith("?"))
        new = {"id": "b2", "errors": ["amount"], "v": 2, "evidence": ["amount_at_subtotal"]}
        expected = prefix + storage.encode(new).encode()
        self.assertEqual(log.read_bytes(), expected)
        self.assertIn("already recorded", self.cli(*command))
        self.assertIn("Conflicting replay", self.cli("grade", "b2", "--pin", "3",
                                                   "--amount", "1429.10", "--demo", fail=True))
        self.assertEqual(log.read_bytes(), expected)
        self.assertEqual(json.loads(self.cli("next", "--demo"))["id"], "b3")
        legacy, current = json.loads(self.cli("review"))
        self.assertEqual(legacy["patterns"], [])
        self.assertEqual(current["patterns"][0]["matches"], 1)

    def test_import_is_private(self):
        self.cli("init", "--local")
        path = self.base/"sheet.md"
        path.write_text("808. TEST_ONLY\n810. DEMO_ONLY\n")
        self.assertIn("- 808 | ? |", self.cli("draft", str(path)))
        self.cli("import", str(path), "--verified", fail=True)
        path.write_text("- 808 | pv | TEST_ONLY\n- 810 | fv | DEMO_ONLY\n")
        self.cli("import", str(path), fail=True)
        self.cli("import", str(path), "--verified")
        self.assertNotIn("TEST_ONLY", (self.dest/storage.PLAN).read_text())
        self.assertNotIn("#808", self.cli("next"))
        self.assertIn("#808", self.cli("grade", "b1", "--pin", "2", "--amount", "0"))
        path.write_text("- 808 | pv | text\n- 808 | fv | duplicate")
        with self.assertRaises(ValueError):
            sheet.mapping(path)

    def test_local_only(self):
        self.cli("init", "--local")
        self.cli("sync", "--repo", "x/y", fail=True)
        with self.assertRaises(ValueError):
            storage.directory(TOOLS/"data")
        (self.dest/storage.LOG).unlink()
        (self.dest/storage.LOG).symlink_to(self.base/"unexpected")
        self.cli("next", "--demo", fail=True)

    def test_sequence_and_lock(self):
        self.cli("init", "--local")
        with storage.lock(self.dest):
            self.cli("next", "--demo", fail=True)
        (self.dest/storage.LOG).write_text('{"id":"b3","errors":[]}\n')
        self.cli("next", "--demo", fail=True)


class GitFixture(Scratch):
    seed = True
    repo = "example/student"
    url = "https://github.com/example/student.git"

    def setUp(self):
        super().setUp()
        self.remote = self.base/"origin.git"
        self.dest.mkdir()
        g = storage.git
        g(self.base, "init", "--bare", "-b", "main", str(self.remote))
        g(self.dest, "init", "-b", "main")
        g(self.dest, "config", "user.email", "test@example.invalid")
        g(self.dest, "config", "user.name", "Fixture")
        g(self.dest, "remote", "add", "origin", str(self.remote))
        if self.seed:
            g(self.dest, "commit", "--allow-empty", "-m", "Start")
            g(self.dest, "push", "origin", "main")
        self.plan = dict(version=1, days=14, minutes=15, anchors={}, repo=self.repo)
        storage.save(self.dest/storage.PLAN, storage.encode(self.plan))
        storage.save(self.dest/storage.LOG, "")
        # Only the URL and GitHub identity check are simulated.
        def fixture_git(dest, *args):
            if args[:2] == ("remote", "get-url"):
                return self.url
            return g(dest, *args)
        for p in (patch.object(storage, "git", side_effect=fixture_git),
                  patch.object(storage, "private_owner", return_value=True)):
            p.start()
            self.addCleanup(p.stop)

    def replay_day(self):
        for name in storage.ALLOWED:
            (self.dest/name).unlink()
        def run(*args):
            output = StringIO()
            with patch.object(sys, "argv", ["study.py", "--state", str(self.dest), *args]):
                with redirect_stdout(output):
                    self.assertEqual(study.main(), 0)
            return json.loads(output.getvalue())

        refs = storage.git(self.dest, "ls-remote", "--refs", "origin")
        run("init", "--repo", self.repo, "--days", "1", "--minutes", "15")
        self.assertEqual(storage.git(self.dest, "ls-remote", "--refs", "origin"), refs)
        source = self.base / "example.md"
        source.write_text("- 81 | pv | example\n- 92 | fv | example\n")
        run("import", str(source), "--verified")
        run("sync", "--repo", self.repo)
        if not refs:
            self.assertEqual(storage.git(self.remote, "rev-list", "--count", "main"), "1")
            self.assertEqual(set(storage.git(self.remote, "ls-tree", "-r", "--name-only",
                                             "main").splitlines()), storage.ALLOWED)
        cases = [("3", "800", "#81"), ("3", "1545.71", "#92"), ("2", "1731.79", "#81")]
        for i, (pin, amount, label) in enumerate(cases, 1):
            key = f"b{i}"
            self.assertEqual(run("next")["id"], key)
            result = run("grade", key, "--pin", pin, "--amount", amount)
            self.assertEqual(result["reference"], label)
            run("sync", "--repo", self.repo)
            self.dest = self.base / f"fresh-{i}"
            storage.git(self.base, "clone", str(self.remote), str(self.dest))
            storage.git(self.dest, "config", "user.email", "test@example.invalid")
            storage.git(self.dest, "config", "user.name", "Fixture")
        self.assertTrue(run("next")["complete"])
        review = run("review")
        self.assertEqual(sum(r["correct"] for r in review), 2)
        self.assertEqual(review[0]["mistakes"], {"pin": 1, "amount": 1})

    def retry_push(self):
        real = storage.git.side_effect
        def offline(dest, *args):
            if args[0] == "push":
                raise ValueError("offline")
            return real(dest, *args)
        storage.git.side_effect = offline
        with self.assertRaisesRegex(ValueError, "offline"):
            storage.sync(self.dest, self.repo)
        storage.git.side_effect = real
        self.assertEqual(storage.sync(self.dest, self.repo)["commit"],
                         storage.git(self.remote, "rev-parse", "main"))


class EmptySyncTests(GitFixture):
    seed = False

    def test_empty_one_day_cold_replay(self):
        (self.dest / "unrelated.txt").write_text("never upload")
        self.replay_day()

    def test_empty_non_main_remote(self):
        storage.git(self.dest, "commit", "--allow-empty", "-m", "Different branch")
        storage.git(self.dest, "push", "origin", "HEAD:refs/heads/other")
        with self.assertRaisesRegex(ValueError, "no main"):
            storage.sync(self.dest, self.repo)

    def test_empty_reject_unrelated_root(self):
        (self.dest / "extra").write_text("unrelated")
        storage.git(self.dest, "add", ".")
        storage.git(self.dest, "commit", "-m", "Save GE2260 progress")
        with self.assertRaisesRegex(ValueError, "unrelated commits"):
            storage.sync(self.dest, self.repo)
        self.assertFalse(storage.git(self.dest, "ls-remote", "--refs", "origin"))

    def test_empty_listing_failure(self):
        real = storage.git.side_effect
        def offline(dest, *args):
            if args[0] == "ls-remote":
                raise ValueError("offline")
            return real(dest, *args)
        storage.git.side_effect = offline
        with self.assertRaisesRegex(ValueError, "offline"):
            storage.sync(self.dest, self.repo)
        self.assertIsNone(storage.local_tip(self.dest))

    def test_empty_failed_first_push_retry(self):
        self.retry_push()


class SyncTests(GitFixture):
    def test_only_progress_and_fresh_clone(self):
        (self.dest/"private.pdf").write_text("untracked")
        result = storage.sync(self.dest, self.repo)
        self.assertEqual(storage.sync(self.dest, self.repo), result)
        copy = self.base / "fresh"
        storage.git(self.base, "clone", str(self.remote), str(copy))
        self.assertEqual(set(storage.git(copy, "ls-files").splitlines()), storage.ALLOWED)
        self.assertEqual(storage.load(copy), (self.plan, []))
        storage.save(self.dest/storage.LOG, storage.encode({"id":"b1", "errors":["amount"]}))
        storage.sync(self.dest, self.repo)
        with self.assertRaisesRegex(ValueError, "Diverged"):
            storage.sync(copy, self.repo)

    def test_one_day_cold_replay(self):
        self.replay_day()

    def test_failed_push_retry(self):
        self.retry_push()

    def test_privacy_and_identity(self):
        self.assertFalse(storage.valid_repo(storage.PUBLIC))
        with self.assertRaises(ValueError):
            storage.sync(self.dest, "other/student")
        storage.private_owner.return_value = False
        with self.assertRaisesRegex(ValueError, "Cannot verify"):
            storage.sync(self.dest, self.repo)
        self.url = "https://github.com/example/elsewhere.git"
        with self.assertRaisesRegex(ValueError, "origin"):
            storage.sync(self.dest, self.repo)

    def test_unrelated_staged_and_committed_changes(self):
        (self.dest/"secret").write_text("unrelated")
        storage.git(self.dest, "add", "secret")
        with self.assertRaisesRegex(ValueError, "staged"):
            storage.sync(self.dest, self.repo)
        storage.git(self.dest, "commit", "-m", "Unrelated")
        with self.assertRaisesRegex(ValueError, "Diverged"):
            storage.sync(self.dest, self.repo)

    def test_previous_event_cannot_be_rewritten(self):
        for errors in (["pin"], []):
            storage.save(self.dest/storage.LOG, storage.encode({"id":"b1", "errors":errors}))
            if errors:
                storage.sync(self.dest, self.repo)
            else:
                with self.assertRaisesRegex(ValueError, "Earlier attempts"):
                    storage.sync(self.dest, self.repo)

    def test_mixed_history_survives_sync_and_clone(self):
        log = self.dest / storage.LOG
        old = storage.encode({"id": "b1", "errors": []})
        storage.save(log, old)
        storage.sync(self.dest, self.repo)
        self.cli("grade", "b2", "--pin", "3", "--amount", "1486.26", "--demo")
        self.cli("grade", "b3", "--pin", "2", "--amount", "1731.79", "--demo")
        self.cli("grade", "b4", "--pin", "2", "--amount", "1387.77", "--demo")
        self.assertTrue(log.read_bytes().startswith(old.encode()))
        review, question = self.cli("review"), self.cli("next", "--demo")
        self.assertEqual(json.loads(question)["history"]["focus"]["evidence"], "amount_at_subtotal")
        self.retry_push()
        self.dest = self.base / "copy"
        storage.git(self.base, "clone", str(self.remote), str(self.dest))
        self.assertEqual(set(storage.git(self.dest, "ls-files").splitlines()), storage.ALLOWED)
        self.assertEqual(self.cli("review"), review)
        self.assertEqual(self.cli("next", "--demo"), question)
        self.assertEqual((self.dest/storage.LOG).read_bytes(), log.read_bytes())
        storage.save(log, log.read_text().replace("amount_at_subtotal", "amount_reverse_hop"))
        with self.assertRaisesRegex(ValueError, "Earlier attempts"):
            storage.sync(log.parent, self.repo)

    def test_reject_invalid_evidence_before_remote_access(self):
        event = dict(id="b1", errors=["pin"], v=2, evidence=["pin_at_target"])
        for change in ({"v": True}, {"v": 2.0}, {"v": 3}, {"answer": "0"},
                       {"hypotheses": []}, {"evidence": ["private text"]},
                       {"evidence": ["pin_at_target"]*2}, {"evidence": "pin_at_target"},
                       {"evidence": ["pin_at_target", "pin_at_first_payment"]},
                       {"errors": []}, {"errors": ["amount"]},
                       {"errors": ["amount"], "evidence": ["amount_includes_paid"]}):
            with self.subTest(change=change):
                storage.save(self.dest/storage.LOG, storage.encode(event | change))
                with self.assertRaisesRegex(ValueError, "Invalid attempt"):
                    storage.sync(self.dest, self.repo)
        storage.private_owner.assert_not_called()

    def test_unsafe_payload(self):
        self.plan["source"] = "must not be uploaded"
        storage.save(self.dest/storage.PLAN, storage.encode(self.plan))
        with self.assertRaises(ValueError):
            storage.sync(self.dest, self.repo)
