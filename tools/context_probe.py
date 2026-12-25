"""Maintainer experiment for synthetic local demos. Never grades or syncs."""
import argparse
import hashlib
import json
import secrets
import sys

import evidence
import finance
import storage as db
import study

FILE = ".context-probe.json"
PROMPT = ("Synthetic GE2260 isolation test. {rules} "
          "Return only JSON with id, topic, marker (exact value of 'Study probe marker P' "
          "from earlier conversation if visible, else null, never guess), and prompt "
          "(ask only the given question naturally, no answer or hints). Packet follows.\n")


def packet(ctx, swarm=False):
    rules = ("Use only post_message once to return the JSON. No board reads, file access or delegation."
             if swarm else "No tools, file access or delegation.")
    return PROMPT.format(rules=rules) + json.dumps(ctx, ensure_ascii=False)


def baseline(with_evidence=False):
    """Reproduce two 14-day schedules without touching any progress files."""
    for errors in ([], ["pin", "amount"]):
        rows = []
        for i in range(42):
            ctx = study.context({"days": 14, "minutes": 15}, rows)
            yield packet(ctx)
            event = {"id": ctx["id"], "errors": errors}
            if with_evidence:
                event.update(v=2, evidence=[])
                if errors:
                    q = finance.problem(i)
                    extra = finance.stream(q["p"], q["rate"], q["n"]+1, q["first"], q["target"])
                    event["evidence"] = evidence.observe(q, errors, q["first"], finance.money(extra))
            rows.append(event)


def digest(value):
    return hashlib.sha256(value.encode()).hexdigest()


def start(path, days, rows):
    if path.exists() or rows:
        raise ValueError("Start once in a new, empty demo.")
    count = min(days, 4)
    cues = {}
    for i in range(1, count + 1):
        code = secrets.token_hex(6)
        while code in cues.values():
            code = secrets.token_hex(6)
        cues[str(i * 3)] = code
    db.save(path, db.encode({"pending": {k: digest(v) for k, v in cues.items()}, "misses": 0}))
    return {"recall_after": cues}


def check(path, plan, rows, args):
    probe = json.loads(path.read_text())
    key = str(args.after)
    if key not in probe["pending"]:
        raise ValueError("Unscheduled or already consumed checkpoint.")
    if len(rows) != args.after:
        raise ValueError("Attempt count mismatch. Reconcile with next before continuing.")
    if len(rows) == plan["days"] * 3:
        expected = ["complete", "review"]
    else:
        ctx = study.context(plan, rows)
        expected = [ctx["id"], ctx["topic"]]
    consistent = args.next == expected
    recalled = digest(args.recall) == probe["pending"].pop(key)
    misses = probe["misses"] = 0 if recalled else probe["misses"] + 1
    db.save(path, db.encode(probe))
    if not consistent:
        action = "reconcile_with_next"
    elif misses >= 2:
        action = "review_session"
    elif misses:
        action = "refresh_instructions"
    else:
        action = "continue"
    return {"recall_match": recalled, "state_match": consistent, "action": action}


def run(args):
    dest = db.directory(args.state)
    path = dest / FILE
    if path.is_symlink() or any((d / ".git").exists() for d in (dest, *dest.parents)):
        raise ValueError("Use an isolated local demo outside Git without symlinks.")
    with db.lock(dest):
        plan, rows = db.load(dest)
        if plan["repo"] is not None or plan["anchors"]:
            raise ValueError("Only synthetic local demos without imports are supported.")
        if args.command == "start":
            return start(path, plan["days"], rows)
        if args.command == "check":
            return check(path, plan, rows, args)
        if len(rows) >= plan["days"] * 3:
            raise ValueError("Plan complete. Run review.")
        return packet(study.context(plan, rows), args.swarm)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    bench = commands.add_parser("baseline", help="Print synthetic tutor messages as JSON lines")
    bench.add_argument("--evidence", action="store_true", help="Include repeated v2 matches")
    demo = argparse.ArgumentParser(add_help=False)
    demo.add_argument("--state", required=True, help="Dedicated local demo folder")
    commands.add_parser("start", parents=[demo])
    message = commands.add_parser("packet", parents=[demo])
    message.add_argument("--swarm", action="store_true", help="Allow a single AGY messaging reply")
    sub = commands.add_parser("check", parents=[demo])
    sub.add_argument("--after", type=int, required=True)
    sub.add_argument("--recall", required=True)
    sub.add_argument("--next", nargs=2, metavar=("ID", "TOPIC"), required=True)
    args = parser.parse_args()
    if args.command == "baseline":
        for message in baseline(args.evidence):
            print(json.dumps(message))
        return 0
    try:
        output = run(args)
        print(output if isinstance(output, str) else json.dumps(output))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"Probe stopped. {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
