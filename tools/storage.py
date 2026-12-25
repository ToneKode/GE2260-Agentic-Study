"""One append-only event stream, one deterministic plan, one private Git destination."""
import json
import os
import re
import subprocess
import tempfile
from contextlib import contextmanager
from pathlib import Path

import catalog
import engine
import evidence
import finance
import schedule
import sheet

ROOT = Path(__file__).resolve().parents[1]
PLAN = "study-plan.json"
LOG = "attempts.jsonl"
ALLOWED = {PLAN, LOG}
PUBLIC = "tonekode/ge2260-agentic-study"


def directory(path):
    dest = Path(path).expanduser().resolve()
    if dest == ROOT or ROOT in dest.parents or dest in ROOT.parents:
        raise ValueError("Use a separate student folder outside the teaching repository.")
    if any((dest / name).is_symlink() for name in ALLOWED):
        raise ValueError("Refusing symlinked progress files.")
    return dest


@contextmanager
def lock(dest):
    marker = dest / ".study-lock"
    try:
        marker.mkdir()
    except FileExistsError:
        raise ValueError("Study folder busy. Check other sessions before removing .study-lock.")
    try:
        yield
    finally:
        marker.rmdir()


def encode(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), allow_nan=False) + "\n"


def save(path, data):
    # Replace atomically so a stopped process cannot leave half a JSON record.
    with tempfile.NamedTemporaryFile("wb", dir=path.parent, delete=False) as f:
        f.write(data.encode() if isinstance(data, str) else data)
        f.flush()
        os.fsync(f.fileno())
    os.replace(f.name, path)


def append_event(dest, event):
    # Under the study lock, keep the exact bytes of the previously validated log.
    path = dest / LOG
    prior = path.read_bytes()
    separator = b"\n" if prior and not prior.endswith(b"\n") else b""
    save(path, prior + separator + encode(event).encode())


def valid_repo(name):
    return (isinstance(name, str) and re.fullmatch(r"[\w-]+/[\w.-]+", name, re.ASCII)
            and name.lower() != PUBLIC and name.split("/")[1] not in {".", ".."})


def check_plan(p):
    keys = {"version", "repo", "minutes", "days", "anchors"}
    version = p.get("version") if isinstance(p, dict) else None
    if version == 2:
        keys.update(("exam_date", "first"))
    elif version == 3:
        keys.update(("chapters", "exam_date", "first"))
    allowed_anchors = set(sheet.V3_ANCHORS) if version == 3 else {"pv", "fv"}
    if (not isinstance(p, dict) or set(p) != keys
            or type(p["version"]) is not int or p["version"] not in (1, 2, 3)
            or (p["repo"] is not None and not valid_repo(p["repo"]))
            or type(p["minutes"]) is not int or not 5 <= p["minutes"] <= 120
            or type(p["days"]) is not int or not 1 <= p["days"] <= 365
            or not isinstance(p["anchors"], dict)
            or not p["anchors"].keys() <= allowed_anchors
            or any(type(n) is not int or not 1 <= n <= 999 for n in p["anchors"].values())
            or len(set(p["anchors"].values())) != len(p["anchors"])):
        raise ValueError("Invalid study plan. Check folder, version, days and minutes.")
    if p["version"] == 2:
        if p["exam_date"] is not None:
            schedule.exam_day(p["exam_date"])
        schedule.validate_choice(p, {}, 0, p["first"])
    elif p["version"] == 3:
        if not isinstance(p["chapters"], list) or p["chapters"] != catalog.parse_chapters(p["chapters"]):
            raise ValueError("Invalid chapter scope in study plan.")
        if p["exam_date"] is not None:
            schedule.exam_day(p["exam_date"])
        engine.validate_choice(p, {}, 0, p["first"])


def load(dest):
    if not (dest / PLAN).exists():
        raise ValueError("No plan in this folder. Run init first.")
    p = json.loads((dest / PLAN).read_text())
    check_plan(p)
    rows = [json.loads(line) for line in (dest / LOG).read_text().splitlines()]
    if len(rows) > 3 * p["days"]:
        raise ValueError("Too many attempts for this plan.")
    groups = {}
    for i, event in enumerate(rows):
        if not isinstance(event, dict) or event.get("id") != f"b{i+1}":
            raise ValueError("Invalid event sequence. Check your private history.")
        keys = {"id", "errors", "v", "evidence"}
        if p["version"] == 3:
            choice = engine.choice_at(p, rows, i)
            if (set(event) != keys | {"question_id", "drill", "stage", "next"}
                    or type(event["v"]) is not int or event["v"] != 4
                    or not isinstance(event["errors"], list)
                    or not isinstance(event["evidence"], list)
                    or event["question_id"] != choice["question_id"]
                    or event["drill"] != choice["drill"]
                    or event["stage"] != choice["stage"]):
                raise ValueError("Invalid v3 adaptive attempt or question ID.")
            item = engine.problem(choice["question_id"])
            if not engine.valid_evidence(item, event["errors"], event["evidence"]):
                raise ValueError("Invalid v3 attempt errors or evidence. Check your private history.")
            _, topic_id, _, _ = engine.parse_qid(choice["question_id"])
            groups.setdefault(topic_id, []).append(event)
            engine.validate_choice(p, groups, i + 1, event["next"])
            continue
        if event.get("errors") not in ([], ["pin"], ["amount"], ["pin", "amount"]):
            raise ValueError("Invalid event sequence. Check your private history.")
        if p["version"] == 2:
            choice = schedule.choice_at(p, rows, i)
            if (set(event) != keys | {"question_id", "stage", "next"}
                    or type(event["v"]) is not int or event["v"] != 3
                    or event["question_id"] != choice["question_id"]
                    or event["stage"] != choice["stage"]):
                raise ValueError("Invalid adaptive attempt or question ID.")
            q = schedule.problem(choice["question_id"])
            groups.setdefault(q["kind"], []).append(event)
            schedule.validate_choice(p, groups, i+1, event["next"])
        elif set(event) == {"id", "errors"}:
            continue
        elif set(event) == keys and type(event["v"]) is int and event["v"] == 2:
            q = finance.problem(i)
        else:
            raise ValueError("Invalid attempt version. Check your private history.")
        if not evidence.valid(q, event["errors"], event["evidence"]):
            raise ValueError("Invalid attempt version or evidence. Check your private history.")
    return p, rows


def git(dest, *args):
    r = subprocess.run(["git", "-C", str(dest), *args], text=True, capture_output=True,
                       env={**os.environ, "GIT_TERMINAL_PROMPT": "0"}, timeout=35)
    if r.returncode:
        raise ValueError(f"Git {args[0]} failed. Check permissions and remote changes. "
                         "Keep this session open until sync succeeds.")
    return r.stdout.strip()


def private_owner(repo):
    # Never accept a user-provided privacy flag. Ask GitHub on every sync.
    try:
        def api(path):
            r = subprocess.run(["gh", "api", "--hostname", "github.com", path],
                               check=True, text=True, capture_output=True, timeout=20)
            return json.loads(r.stdout)
        meta = api("repos/" + repo)
        return (meta["full_name"].lower() == repo.lower() and meta["private"] is True
                and meta["visibility"] == "private" and meta["permissions"]["push"] is True
                and meta["owner"]["login"] == api("user")["login"])
    except (OSError, subprocess.SubprocessError, ValueError, KeyError, TypeError):
        return False


def local_tip(dest):
    # On an unborn main branch, this succeeds with no output.
    return git(dest, "for-each-ref", "--format=%(objectname)", "refs/heads/main") or None


def validate(dest, repo):
    if not valid_repo(repo) or Path(git(dest, "rev-parse", "--show-toplevel")).resolve() != dest:
        raise ValueError("Expected a separate student Git checkout at its root.")
    if git(dest, "branch", "--show-current") != "main":
        raise ValueError("Open the private main branch.")
    urls = {prefix+repo+suffix for prefix in ("https://github.com/", "git@github.com:")
            for suffix in ("", ".git")}
    for flags in ([], ["--push"]):
        if git(dest, "remote", "get-url", *flags, "--all", "origin") not in urls:
            raise ValueError("Unexpected origin. Check the private repository name and both URLs.")
    if not private_owner(repo):
        raise ValueError("Cannot verify personal private GitHub repo and push access via gh. "
                         "Check gh auth status or use a separate local demo folder.")
    if git(dest, "diff", "--cached", "--name-only"):
        raise ValueError("Existing staged changes. Review them separately.")
    # Only a successful listing with no refs qualifies for first sync.
    # An unreachable remote or one using a different branch must fail closed.
    refs = git(dest, "ls-remote", "--refs", "origin")
    if not refs:
        return None
    if not any(line.endswith("\trefs/heads/main") for line in refs.splitlines()):
        raise ValueError("Private origin is not empty but has no main. Check the selected repo.")
    if local_tip(dest) is None:
        raise ValueError("Remote main exists. Reopen the project with a fresh private checkout.")
    git(dest, "fetch", "--no-tags", "origin", "refs/heads/main")
    return git(dest, "rev-parse", "FETCH_HEAD")


def sync(dest, repo):
    plan, events = load(dest)
    if not repo or plan["repo"] != repo:
        raise ValueError("Sync needs the exact owner/repo registered at init.")
    tip = validate(dest, repo)
    tracked = tip and git(dest, "ls-tree", "--name-only", tip, "--", LOG)
    if tracked:
        old_plan = json.loads(git(dest, "show", f"{tip}:{PLAN}"))
        if old_plan["version"] in (2, 3) or plan["version"] in (2, 3):
            if old_plan | {"anchors": plan["anchors"]} != plan:
                raise ValueError("Cannot change a synced adaptive schedule.")
        prior = git(dest, "show", f"{tip}:{LOG}").splitlines()
        if prior != [encode(event).strip() for event in events[:len(prior)]]:
            raise ValueError("Diverged history. Earlier attempts must stay unchanged.")
    head = local_tip(dest)
    for name, data in [(PLAN, encode(plan)), (LOG, "".join(map(encode, events)))]:
        if (dest/name).read_bytes() != data.encode():
            raise ValueError("Unexpected progress contents. Refusing upload.")
    if tip == head:
        git(dest, "add", "--", PLAN, LOG)
        staged = set(git(dest, "diff", "--cached", "--name-only").splitlines())
        if staged:
            if not staged <= ALLOWED:
                raise ValueError("Unexpected staged paths.")
            git(dest, "commit", "-m", "Save GE2260 progress", "--only", "--", PLAN, LOG)
            head = git(dest, "rev-parse", "HEAD")
    if not head:
        raise ValueError("No local checkpoint created.")
    if head != tip:
        # Check new and retried commits alike. A first push must contain only
        # one parentless study commit with exactly the expected two files.
        parents = git(dest, "rev-list", "--parents", "-1", head).split()[1:]
        changed = (git(dest, "diff", "--name-only", tip, head) if tip else
                   git(dest, "ls-tree", "-r", "--name-only", head))
        if (parents != ([tip] if tip else [])
                or git(dest, "log", "-1", "--format=%s") != "Save GE2260 progress"
                or not set(changed.splitlines()) <= ALLOWED
                or git(dest, "status", "--porcelain", "--", PLAN, LOG)):
            raise ValueError("Diverged progress or unrelated commits. Reconcile before sync.")
    files = set(git(dest, "ls-tree", "--name-only", head, "--", PLAN, LOG).splitlines())
    if files != ALLOWED:
        raise ValueError("Progress files missing from checkpoint.")
    for name in ALLOWED:
        if git(dest, "rev-parse", f"{head}:{name}") != git(dest, "hash-object", "--no-filters", name):
            raise ValueError("Committed file differs from checkpoint. Check Git filters.")
    if tip != head:
        git(dest, "push", "--no-follow-tags", "origin", f"{head}:refs/heads/main")
    if git(dest, "ls-remote", "origin", "refs/heads/main").split() != [head, "refs/heads/main"]:
        raise ValueError("Could not confirm remote checkpoint.")
    return {"status": "verified on private main", "commit": head}
