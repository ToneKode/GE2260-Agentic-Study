"""Plan v3 / Attempt v4 multi-chapter adaptive engine for GE2260.

Supports all 9 chapters, exam-scope routing (--chapters), single-amount
calculation grading with TVM/applied-TVM pin-and-hop diagnostics, MCQ drills,
and Section B True/False 3-mark rubric drills while preserving the two-file
private state contract.
"""
from collections import Counter

import catalog
import drills
import quant
import schedule
import timeline

BANKS = ("v3", "v3s")
DRILLS = ("calc", "mcq", "tf")


def parse_qid(key):
    if not isinstance(key, str) or key.count("-") != 3:
        raise ValueError("Invalid v3 adaptive question ID.")
    bank, topic_id, drill, visit = key.split("-")
    if (bank not in BANKS or topic_id not in catalog.TOPICS or drill not in DRILLS
            or not visit.isascii() or not visit.isdigit()
            or visit != str(int(visit)) or int(visit) < 1):
        raise ValueError("Invalid v3 adaptive question ID.")
    if drill not in catalog.topic(topic_id)["drills"]:
        raise ValueError(f"Drill '{drill}' is not configured for {topic_id}.")
    return bank, topic_id, drill, int(visit)


def has_drill(topic_id, drill):
    if drill == "calc":
        return quant.has_topic(topic_id)
    return drills.has_drill(topic_id, drill)


def available_drills(topic_id):
    return tuple(d for d in catalog.topic(topic_id)["drills"] if has_drill(topic_id, d))


def scope_topics(plan):
    topics = [t for t in catalog.in_scope_topics(plan["chapters"]) if available_drills(t["id"])]
    if not topics:
        raise ValueError("No implemented drills found for the selected chapters.")
    return tuple(topics)


def problem(key):
    bank, topic_id, drill, visit = parse_qid(key)
    short = bank == "v3s"
    if drill == "calc":
        return quant.generate(topic_id, visit, short=short)
    return drills.generate(topic_id, drill, visit)


def group(rows):
    groups = {}
    for row in rows:
        _, topic_id, _, _ = parse_qid(row["question_id"])
        groups.setdefault(topic_id, []).append(row)
    return groups


def choice_at(plan, rows, i):
    return plan["first"] if i == 0 else rows[i - 1]["next"]


def _priority(previous, completed, final, stale_gap, single_topic):
    if not previous:
        return 6, 0, "coverage"
    last = previous[-1]
    gap = completed + 1 - int(last["id"][1:])
    if gap == 1 and not single_topic:
        return 0, gap, "spacing"
    if last["errors"]:
        if any(set(last["evidence"]).intersection(row["evidence"]) for row in previous[-3:-1]):
            return 7, gap, "recurrence"
        if gap >= stale_gap:
            return 5, gap, "coverage"
        return 4, gap, "retry"
    if gap >= stale_gap:
        return 5, gap, "coverage"
    if len(previous) > 1 and previous[-2]["errors"]:
        return 3, gap, "check_recovery"
    if final and last["stage"] == "open_book":
        return 3, gap, "blind_check"
    return 1, gap, "spacing"


def _pick_drill(topic_id, previous):
    supported = available_drills(topic_id)
    if previous and previous[-1]["errors"] and previous[-1]["drill"] in supported:
        return previous[-1]["drill"]
    return supported[len(previous) % len(supported)]


def select(plan, groups, completed, final):
    if completed >= 3 * plan["days"]:
        return None
    topics = scope_topics(plan)
    stale_gap = min(max(5, len(topics)), 12)
    single = len(topics) == 1
    ranks = {
        t["id"]: _priority(groups.get(t["id"], []), completed, final, stale_gap, single)
        for t in topics
    }
    topic_id = max((t["id"] for t in topics), key=lambda tid: ranks[tid][:2])
    previous = groups.get(topic_id, [])
    drill = _pick_drill(topic_id, previous)
    visit = sum(1 for r in previous if r["drill"] == drill) + 1
    bank = "v3s" if plan["minutes"] < 10 else "v3"
    blind = final or (bool(previous) and not previous[-1]["errors"])
    return {
        "question_id": f"{bank}-{topic_id}-{drill}-{visit}",
        "drill": drill,
        "stage": "blind" if blind else "open_book",
        "reason": ranks[topic_id][2],
    }


def choose(plan, groups, completed, now):
    final = completed >= 3 * (plan["days"] - 1)
    if plan["exam_date"]:
        final = final or (schedule.exam_day(plan["exam_date"]) - now).days <= 2
    return select(plan, groups, completed, final)


def initialise(plan, chapters, exam_date):
    parsed = catalog.parse_chapters(chapters)
    plan.update(version=3, chapters=parsed, exam_date=exam_date)
    now = schedule.today()
    if exam_date is not None:
        days_left = (schedule.exam_day(exam_date) - now).days
        if days_left < 0:
            raise ValueError("The exam date has passed in Hong Kong.")
        plan["days"] = min(plan["days"], max(1, days_left))
    plan["first"] = choose(plan, {}, 0, now)


def validate_choice(plan, groups, completed, choice):
    final = completed >= 3 * (plan["days"] - 1)
    if choice == select(plan, groups, completed, final):
        return
    if plan["exam_date"] and choice == select(plan, groups, completed, True):
        return
    raise ValueError("Invalid v3 adaptive exercise selection.")


def _obs_description(code):
    if code in quant.OBS_CATALOGUE:
        return quant.OBS_CATALOGUE[code][1]
    if code in drills.OBS_CATALOGUE:
        return drills.OBS_CATALOGUE[code][1]
    return f"Observed pattern {code}."


def patterns(events):
    streak = 0
    for event in reversed(events):
        if event["errors"]:
            break
        streak += 1
    matches = {}
    for i in reversed(range(len(events))):
        for code in events[i].get("evidence", []):
            matches.setdefault(code, []).append(i)
    for code, hits in matches.items():
        last = events[hits[0]]["id"]
        if streak >= 2:
            status = "recovery_reinforced"
        elif streak:
            status = "recovery_started"
        elif len(hits) == 1:
            status = "observed"
        elif any(not e["errors"] for e in events[hits[1] + 1:hits[0]]):
            status = "recurred"
        else:
            status = "recurring"
        freq = f"once on {last}" if len(hits) == 1 else f"{len(hits)} times, latest on {last}"
        summary = f"{_obs_description(code)} This happened {freq}."
        if streak == 1:
            summary += " The latest attempt on this topic was correct."
        elif streak > 1:
            summary += f" The last {streak} attempts on this topic were correct."
        yield {
            "evidence": code, "matches": len(hits), "last": last,
            "status": status, "correct_streak": streak, "summary": summary,
        }


def context(plan, rows):
    i = len(rows)
    choice = choice_at(plan, rows, i)
    _, topic_id, drill, _ = parse_qid(choice["question_id"])
    meta = catalog.topic(topic_id)
    item = problem(choice["question_id"])
    prior = group(rows).get(topic_id, [])
    recent = prior[-3:]
    history = {
        "attempts": len(prior),
        "recent_correct": sum(not e["errors"] for e in recent),
        "recent_errors": dict(Counter(tag for e in recent for tag in e["errors"])),
    }
    focus = next(patterns(prior), None)
    if focus and focus["last"] in {e["id"] for e in recent} and focus["status"] != "recovery_reinforced":
        history["focus"] = {key: focus[key] for key in ("evidence", "status")}
    out = {
        "id": f"b{i + 1}", "day": i // 3 + 1, "burst": i % 3 + 1,
        "days_planned": plan["days"], "minutes": plan["minutes"],
        "chapter": meta["chapter"], "topic": topic_id, "topic_title": meta["title"],
        **choice, "note": meta["note"], "section": meta["section"],
        "history": history, "question": item["question"],
    }
    if drill == "calc":
        out["unit"] = item["unit"]
    elif drill == "tf":
        out["rubric"] = "True/False + <=3 sentences + mechanism/counterexample (3 marks)"
    return out


def grade_attempt(item, args):
    drill = item["drill"]
    if drill != "tf" and (args.length_ok is not None or args.mechanism_ok is not None):
        raise ValueError("Justification checks apply only to True/False drills.")
    if drill == "calc":
        if args.pin is not None:
            raise ValueError("Plan v3 calculations take --amount only (no --pin).")
        if args.choice is not None or args.verdict is not None:
            raise ValueError("Calculation drill expects --amount only.")
        if args.amount is None:
            raise ValueError("Calculation drill requires --amount.")
        return quant.grade_amount(item, args.amount)
    if drill == "mcq":
        if args.amount is not None or args.pin is not None or args.verdict is not None:
            raise ValueError("MCQ drill expects --choice only.")
        return drills.grade_mcq(item, args.choice)
    if drill == "tf":
        if args.amount is not None or args.pin is not None or args.choice is not None:
            raise ValueError("True/False drill expects --verdict, --length-ok and --mechanism-ok.")
        if args.length_ok is None or args.mechanism_ok is None:
            raise ValueError("True/False drill requires --verdict, --length-ok and --mechanism-ok.")
        return drills.grade_tf(item, args.verdict, args.length_ok == "yes", args.mechanism_ok == "yes")
    raise ValueError(f"Unsupported drill: {drill}")


def valid_evidence(item, errors, codes):
    if item["drill"] == "calc":
        return quant.valid_evidence(item, errors, codes)
    return drills.valid_evidence(item, errors, codes)


def _references(plan, item):
    refs = []
    for key in item.get("formula_keys", ()):
        num = plan["anchors"].get(key)
        refs.append(f"{key}: #{num}" if num else f"{key}: unverified")
    for ukey in item.get("unlisted", ()):
        refs.append(catalog.UNLISTED_FORMULAS[ukey])
    return refs or ["Conceptual (no formula-sheet entry)"]


def debrief(plan, event, item):
    outcome = {k: v for k, v in event.items() if k != "next"}
    diags = quant.diagnostics(event["evidence"]) if item["drill"] == "calc" else drills.diagnostics(event["evidence"])
    out = dict(
        outcome,
        answer=item["answer"],
        references=_references(plan, item),
        diagnostics=diags,
    )
    if item["drill"] == "calc":
        out["unit"] = item["unit"]
        out["cue"] = item["cue"]
        if item.get("tvm_walkthrough"):
            wt = item["tvm_walkthrough"]
            out["tvm_walkthrough"] = {k: v for k, v in wt.items() if k != "timeline_spec"}
    elif item["drill"] == "mcq":
        out["explanation"] = item["explanation"]
    elif item["drill"] == "tf":
        out["marks"] = 3 - len(event["errors"])
        out["rubric_points"] = list(item["rubric_points"])
        out["explanation"] = item["explanation"]
    return out


def render_timeline(row):
    item = problem(row["question_id"])
    wt = item.get("tvm_walkthrough") if item["drill"] == "calc" else None
    if not wt or not wt.get("timeline_spec"):
        raise ValueError("No payment timeline is available for this non-TVM exercise.")
    return timeline.render_spec(wt["timeline_spec"])


def review(rows):
    reports = []
    for topic_id, events in group(rows).items():
        meta = catalog.topic(topic_id)
        blind = [r for r in events if r["stage"] == "blind"]
        reports.append({
            "chapter": meta["chapter"],
            "topic": topic_id,
            "title": meta["title"],
            "correct": sum(not r["errors"] for r in events),
            "attempts": len(events),
            "mistakes": dict(Counter(t for r in events for t in r["errors"])),
            "patterns": list(patterns(events)),
            "blind": {"attempts": len(blind), "correct": sum(not r["errors"] for r in blind)},
        })
    return reports
