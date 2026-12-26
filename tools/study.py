"""Run from the teaching checkout. All writable study data lives elsewhere."""
import argparse
import json
import subprocess
import sys
from collections import Counter
from decimal import InvalidOperation

import catalog
import engine
import evidence
import finance
import schedule
import sheet
import storage as db
from timeline import render


by_topic = schedule.group


def context(plan, rows):
    if plan.get("version") == 3:
        return engine.context(plan, rows)
    i = len(rows)
    choice = schedule.choice_at(plan, rows, i) if plan.get("version") == 2 else {}
    q = schedule.problem(choice["question_id"]) if choice else finance.problem(i)
    kind = q["kind"]
    # Only bring forward evidence from comparable attempts. Never show the key.
    prior = by_topic(rows).get(kind, [])
    recent = prior[-3:]
    history = {"attempts": len(prior), "recent_correct": sum(not e["errors"] for e in recent),
               "recent_errors": dict(Counter(tag for e in recent for tag in e["errors"]))}
    focus = next(evidence.patterns(prior), None)
    if (focus and focus["last"] in {e["id"] for e in recent}
            and focus["status"] != "recovery_reinforced"):
        history["focus"] = {key: focus[key] for key in ("evidence", "status")}
    return {
        "id": f"b{i+1}", "day": i//3+1, "burst": i%3+1,
        "days_planned": plan["days"], "minutes": plan["minutes"], "topic": kind,
        **choice, "history": history,
        "question": q["question"],
    }


def debrief(plan, event, q):
    anchor, cue = sheet.TOPICS[q["kind"]]
    label = plan["anchors"].get(anchor)
    outcome = {key: value for key, value in event.items() if key != "next"}
    return dict(outcome, **finance.solution(q), cue=cue, diagnostics=evidence.questions(event),
                reference=f"#{label}" if label else "No verified sheet anchor")


def review(rows):
    if rows and rows[0].get("v") == 4:
        return engine.review(rows)
    reports = []
    for kind, events in by_topic(rows).items():
        report = {"topic": kind, "correct": sum(not r["errors"] for r in events),
                  "attempts": len(events),
                  "mistakes": dict(Counter(t for r in events for t in r["errors"])),
                  "patterns": list(evidence.patterns(events))}
        if "stage" in events[0]:
            blind = [r for r in events if r["stage"] == "blind"]
            report["blind"] = {"attempts": len(blind), "correct": sum(not r["errors"] for r in blind)}
        reports.append(report)
    return reports


def _require_v3_anchors(plan, *, importing=False):
    needed = catalog.formula_keys_for(plan["chapters"])
    missing = [key for key in needed if key not in plan["anchors"]]
    if missing:
        if not importing and not plan["anchors"]:
            raise ValueError(
                f"Ask the tutor to match {len(needed)} formulas to your sheet, then check the "
                "names and numbers before import. For practice without a sheet, use --demo."
            )
        names = ", ".join(sheet.V3_NAMES[key] for key in missing[:3])
        more = f" and {len(missing)-3} more" if len(missing) > 3 else ""
        raise ValueError(f"Missing {len(missing)} formula reference(s) including {names}{more}. "
                         "Check the draft and import the full map. No progress changed.")


def run(args):
    if args.command == "draft":
        return sheet.draft(args.source, full=getattr(args, "full", False))
    dest = db.directory(args.state)
    if args.command == "init":
        chapters = getattr(args, "chapters", None)
        if args.exam_date is not None and not args.adaptive:
            raise ValueError("Use --adaptive with --exam-date.")
        if chapters is not None and not args.adaptive:
            raise ValueError("Use --adaptive with --chapters.")
        if args.local:
            if any((d / ".git").exists() for d in (dest, *dest.parents)):
                raise ValueError("Local demo must be outside Git. Use init --repo for sync.")
            dest.mkdir(mode=0o700, parents=True, exist_ok=True)
        elif db.validate(dest, args.repo) != db.local_tip(dest):
            raise ValueError("Start with an up-to-date private checkout.")
        with db.lock(dest):
            if any((dest / f).exists() for f in db.ALLOWED):
                raise ValueError("Already initialised. Use next to resume.")
            plan = dict(version=1, days=args.days, minutes=args.minutes, repo=args.repo, anchors={})
            db.check_plan(plan)
            if chapters is not None:
                engine.initialise(plan, chapters, args.exam_date)
                db.check_plan(plan)
            elif args.adaptive:
                schedule.initialise(plan, args.exam_date)
                db.check_plan(plan)
            db.save(dest / db.PLAN, db.encode(plan))
            db.save(dest / db.LOG, "")
            result = {"mode": "demo until import", "storage": args.repo or "local", "synced": False}
            if chapters is not None:
                result.update(schedule="adaptive", version=3, chapters=plan["chapters"], days=plan["days"])
            elif args.adaptive:
                result.update(schedule="adaptive", days=plan["days"])
            return result
    with db.lock(dest):
        plan, rows = db.load(dest)
        if args.command == "sync":
            return db.sync(dest, args.repo)
        if args.command == "import":
            plan["anchors"] = sheet.mapping(args.source, version=plan["version"])
            if plan["version"] == 3:
                _require_v3_anchors(plan, importing=True)
            db.save(dest / db.PLAN, db.encode(plan))
            out = {"verified_by_student": plan["anchors"], "synced": False}
            if plan["version"] == 3:
                out["missing_in_scope"] = []
                out["unlisted_to_memorise"] = list(catalog.UNLISTED_FORMULAS)
            return out
        if args.command == "review":
            return engine.review(rows) if plan["version"] == 3 else review(rows)
        if args.command == "timeline":
            row = next((r for r in rows if r["id"] == args.id), None)
            if row is None:
                raise ValueError("Grade that burst before showing its timeline.")
            if plan["version"] == 3:
                return engine.render_timeline(row)
            return render(schedule.recorded(row))
        if not args.demo:
            if plan["version"] == 3:
                _require_v3_anchors(plan)
            elif not plan["anchors"]:
                raise ValueError("Import a reviewed sheet before course mode, or pass --demo for practice.")
        if args.command == "next":
            if len(rows) >= plan["days"] * 3:
                return {"complete": True, "action": "review"}
            return context(plan, rows)
        i = next((i for i, row in enumerate(rows) if row["id"] == args.id), len(rows))
        if args.id != f"b{i+1}" or i >= plan["days"]*3:
            raise ValueError("Unexpected burst ID. Run next.")
        if plan["version"] == 3:
            choice = engine.choice_at(plan, rows, i)
            if args.question_id != choice["question_id"]:
                raise ValueError("Adaptive grade needs the matching --question-id from next.")
            item = engine.problem(choice["question_id"])
            errors, codes = engine.grade_attempt(item, args)
            event = {
                "id": args.id, "v": 4, "question_id": choice["question_id"],
                "drill": choice["drill"], "stage": choice["stage"],
                "errors": errors, "evidence": codes,
            }
            if i < len(rows):
                event["next"] = rows[i]["next"]
                if event != rows[i]:
                    raise ValueError("Conflicting replay. Existing grade preserved.")
                return dict(engine.debrief(plan, event, item), status="already recorded")
            event["next"] = engine.choose(plan, engine.group(rows + [event]), i + 1, schedule.today())
            db.append_event(dest, event)
            return dict(engine.debrief(plan, event, item), status="saved locally", synced=False)
        if (getattr(args, "choice", None) is not None or getattr(args, "verdict", None) is not None
                or getattr(args, "length_ok", None) is not None or getattr(args, "mechanism_ok", None) is not None):
            raise ValueError("Choice and True/False options require a v3 multi-chapter plan.")
        if args.pin is None or args.amount is None:
            raise ValueError("This plan requires both --pin and --amount.")
        choice = None
        if plan["version"] == 2:
            choice = schedule.choice_at(plan, rows, i)
            if args.question_id != choice["question_id"]:
                raise ValueError("Adaptive grade needs the matching --question-id from next.")
            q = schedule.problem(choice["question_id"])
        else:
            if args.question_id is not None:
                raise ValueError("Fixed plans use only the burst ID.")
            q = finance.problem(i)
        errors = finance.grade(q, args.pin, args.amount)
        event = {"id": args.id, "errors": errors}
        # Replays use exactly the evidence schema available at the original attempt.
        if i == len(rows) or "v" in rows[i]:
            event.update(v=2, evidence=evidence.observe(q, errors, args.pin, args.amount))
        if choice:
            event.update(v=3, question_id=choice["question_id"], stage=choice["stage"])
            if i < len(rows):
                event["next"] = rows[i]["next"]
            else:
                event["next"] = schedule.choose(plan, by_topic(rows + [event]), i+1, schedule.today())
        if i < len(rows):
            if event != rows[i]:
                raise ValueError("Conflicting replay. Existing grade preserved.")
            return dict(debrief(plan, event, q), status="already recorded")
        db.append_event(dest, event)
        return dict(debrief(plan, event, q), status="saved locally", synced=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--state", default=str(db.ROOT.parent / "my-study"),
                        help="private checkout root (default sibling my-study)")
    commands = parser.add_subparsers(required=True, dest="command")
    init = commands.add_parser("init")
    mode = init.add_mutually_exclusive_group(required=True)
    mode.add_argument("--local", action="store_true")
    mode.add_argument("--repo", metavar="OWNER/NAME")
    init.add_argument("--days", type=int, default=14)
    init.add_argument("--minutes", type=int, default=15, help="minutes per burst")
    init.add_argument("--adaptive", action="store_true", help="Schedule from past grades in a new plan")
    init.add_argument("--chapters", help="Chapter scope for Plan v3 (e.g. 'all', '3', '2,3,6-7'); requires --adaptive")
    init.add_argument("--exam-date", help="Optional Hong Kong exam date YYYY-MM-DD for --adaptive")
    draft = commands.add_parser("draft")
    draft.add_argument("source")
    draft.add_argument("--full", action="store_true", help="List all v3 canonical formula keys and unlisted formulas")
    imp = commands.add_parser("import")
    imp.add_argument("source")
    imp.add_argument("--verified", required=True, action="store_true")
    commands.add_parser("review")
    commands.add_parser("sync").add_argument("--repo", required=True)
    commands.add_parser("timeline").add_argument("id")
    commands.add_parser("next").add_argument("--demo", action="store_true")
    grade = commands.add_parser("grade")
    grade.add_argument("id")
    grade.add_argument("--question-id", help="Required for adaptive plans. Copy question_id from next.")
    grade.add_argument("--pin", type=int, help="Required for v1/v2 plans only; omitted on v3 plans.")
    grade.add_argument("--amount", help="Numeric answer to two decimals (calc drills).")
    grade.add_argument("--choice", help="Option A-D for v3 MCQ drills.")
    grade.add_argument("--verdict", choices=("true", "false"), help="True/False verdict for v3 TF drills.")
    grade.add_argument("--length-ok", choices=("yes", "no"), help="Whether TF justification is <=3 sentences.")
    grade.add_argument("--mechanism-ok", choices=("yes", "no"), help="Whether TF mechanism/counterexample is accurate.")
    grade.add_argument("--demo", action="store_true")
    try:
        output = run(parser.parse_args())
        print(output if isinstance(output, str) else json.dumps(output, ensure_ascii=False))
    except (ValueError, OSError, InvalidOperation, ArithmeticError, subprocess.SubprocessError,
            KeyError, TypeError, IndexError) as exc:
        print(f"Study stopped. {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
