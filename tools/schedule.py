"""Frozen rules for opt-in v2 plans. Only new selections consult the Hong Kong date."""
from datetime import date, datetime, timedelta, timezone
from decimal import Decimal

import finance
import scenarios

TOPICS = ("deferred", "due", "balance")
FAMILIES = ("t2", "t3")
DEFAULT_FAMILY = "t3"


def today():
    return datetime.now(timezone(timedelta(hours=8))).date()


def exam_day(value):
    if not isinstance(value, str) or date.fromisoformat(value).isoformat() != value:
        raise ValueError("Use YYYY-MM-DD for the exam date.")
    return date.fromisoformat(value)


def family_of(key):
    if not isinstance(key, str) or key.count("-") != 2:
        raise ValueError("Invalid adaptive question ID.")
    bank, kind, visit = key.split("-")
    family = bank[:-1] if bank.endswith("s") else bank
    if (family not in FAMILIES or kind not in TOPICS
            or not visit.isascii() or not visit.isdigit()
            or visit != str(int(visit)) or int(visit) < 1):
        raise ValueError("Invalid adaptive question ID.")
    return family


def plan_family(plan):
    first = plan.get("first")
    if isinstance(first, dict) and "question_id" in first:
        return family_of(first["question_id"])
    return DEFAULT_FAMILY


def initialise(plan, exam_date, family=DEFAULT_FAMILY):
    if family not in FAMILIES:
        raise ValueError("Unknown adaptive question bank.")
    plan.update(version=2, exam_date=exam_date)
    now = today()
    if exam_date is not None:
        days_left = (exam_day(exam_date) - now).days
        if days_left < 0:
            raise ValueError("The exam date has passed in Hong Kong.")
        plan["days"] = min(plan["days"], max(1, days_left))
    plan["first"] = choose(plan, {}, 0, now, family)


def problem(key):
    """Resolve a validated exercise ID. The visit number is local to one topic."""
    family = family_of(key)
    bank, kind, visit = key.split("-")
    j = int(visit) - 1
    index = TOPICS.index(kind)
    short = bank.endswith("s")
    p = Decimal(300 + (37*j + 50*index) % 701)
    rate = Decimal(3 + (3*j + index) % 4) / 100
    n = 3 + (j + index) % (2 if short else 3)
    offset = 1 + (j + 1) % (2 if short else 3)
    q = finance.annuity(kind, p, rate, n, offset)
    return scenarios.apply(q, int(visit)) if family == "t3" else q


def recorded(row):
    if "question_id" in row:
        return problem(row["question_id"])
    return finance.problem(int(row["id"][1:])-1)


def group(rows):
    groups = {}
    for row in rows:
        groups.setdefault(recorded(row)["kind"], []).append(row)
    return groups


def choice_at(plan, rows, i):
    return plan["first"] if i == 0 else rows[i-1]["next"]


def priority(previous, completed, final):
    """Larger ranks win. Give every topic a turn within five slots."""
    if not previous:
        return 6, 0, "coverage"
    last = previous[-1]
    gap = completed + 1 - int(last["id"][1:])
    if gap == 1:
        return 0, gap, "spacing"
    if gap >= 5:
        return 5, gap, "coverage"
    if last["errors"]:
        if any(set(last["evidence"]).intersection(row["evidence"]) for row in previous[-3:-1]):
            return 4, gap, "recurrence"
        return 3, gap, "retry"
    if len(previous) > 1 and previous[-2]["errors"]:
        return 2, gap, "check_recovery"
    if final and last["stage"] == "open_book":
        return 2, gap, "blind_check"
    return 1, gap, "spacing"


def select(plan, groups, completed, final, family=None):
    if completed >= 3 * plan["days"]:
        return None
    ranks = {kind: priority(groups.get(kind, []), completed, final) for kind in TOPICS}
    kind = max(TOPICS, key=lambda k: ranks[k][:2])
    previous = groups.get(kind, [])
    prefix = family or plan_family(plan)
    bank = f"{prefix}s" if plan["minutes"] < 10 else prefix
    blind = final or (bool(previous) and not previous[-1]["errors"])
    return {"question_id": f"{bank}-{kind}-{len(previous)+1}",
            "stage": "blind" if blind else "open_book", "reason": ranks[kind][2]}


def choose(plan, groups, completed, now, family=None):
    final = completed >= 3 * (plan["days"] - 1)
    if plan["exam_date"]:
        final = final or (exam_day(plan["exam_date"]) - now).days <= 2
    return select(plan, groups, completed, final, family)


def validate_choice(plan, groups, completed, choice):
    # Validate both legal date windows without consulting today's clock on replay.
    final = completed >= 3 * (plan["days"] - 1)
    families = FAMILIES if completed == 0 else (plan_family(plan),)
    for family in families:
        if choice == select(plan, groups, completed, final, family):
            return
        if plan["exam_date"] and choice == select(plan, groups, completed, True, family):
            return
    raise ValueError("Invalid adaptive exercise selection.")
