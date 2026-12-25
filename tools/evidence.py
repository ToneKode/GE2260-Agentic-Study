"""Chapter 3 numerical observations. Possible explanations stay in conversation."""
from decimal import Decimal

import finance

# Stable observation -> possible misconception, factual description, post-attempt question.
CATALOGUE = {
    "pin_at_first_payment": (
        "TVM.PIN.FIRST_PAYMENT", "The pin matched the first payment date.",
        "Where does the ordinary formula place the value relative to the payments?"),
    "pin_at_target": (
        "TVM.PIN.TARGET", "The pin matched the requested valuation date.",
        "Which date does the formula give before you move the value?"),
    "amount_at_subtotal": (
        "TVM.HOP.OMITTED", "The amount matched the value at the formula pin.",
        "How many periods separate the formula date and the requested date?"),
    "amount_reverse_hop": (
        "TVM.HOP.DIRECTION", "The amount matched moving in the opposite direction.",
        "Should the value grow or shrink as you move to the target?"),
    "amount_one_payment_extra": (
        "TVM.PLOT.COUNT", "The amount matched adding one payment after the last.",
        "Which date did you use for the last payment?"),
    "amount_one_payment_missing": (
        "TVM.PLOT.COUNT", "The amount matched leaving out the last payment.",
        "How many payment dates do you count, including both endpoints?"),
    "amount_includes_paid": (
        "TVM.LOAN.PAID_INCLUDED", "The balance matched including the payment just made.",
        "Which payments remain immediately after the payment date?"),
}


def alternatives(q, errors):
    """Map each possible wrong field value to every matching observation, in order."""
    pins, amounts = {}, {}
    if "pin" in errors:
        for date, code in ((q["first"], "pin_at_first_payment"), (q["target"], "pin_at_target")):
            if date != q["pin"]:
                pins.setdefault(date, []).append(code)
    if "amount" in errors:
        p, r, n = q["p"], q["rate"], q["n"]
        first, target, pin = q["first"], q["target"], q["pin"]
        total = finance.stream(p, r, n, first, target)
        correct = finance.money(total)

        def add(code, value):
            rounded = finance.money(value)
            if rounded != correct:
                amounts.setdefault(rounded, []).append(code)

        if pin != target:
            base = finance.stream(p, r, n, first, pin)
            add("amount_at_subtotal", base)
            add("amount_reverse_hop", base * (1+r) ** (pin-target))
        add("amount_one_payment_extra", finance.stream(p, r, n+1, first, target))
        if n > 1:
            add("amount_one_payment_missing", finance.stream(p, r, n-1, first, target))
        if q["kind"] == "balance" and first == target + 1:
            add("amount_includes_paid", total + p)
    return pins, amounts


def observe(q, errors, tick, answer):
    # finance.grade has already validated the answer and cross-checked the result.
    pins, amounts = alternatives(q, errors)
    return pins.get(tick, []) + amounts.get(finance.money(Decimal(answer)), [])


def valid(q, errors, codes):
    """Allow only complete, achievable sets of matches for the reported wrong fields."""
    if codes == []:
        return True  # A wrong field can have no recognised match.
    pins, amounts = alternatives(q, errors)
    return any(codes == p + a for p in [[], *pins.values()] for a in [[], *amounts.values()])


def questions(event):
    return [{"possible": CATALOGUE[code][0], "observation": CATALOGUE[code][1],
             "ask": CATALOGUE[code][2]} for code in event.get("evidence", [])]


def patterns(events):
    """Derive trends from comparable attempts only. Latest observations come first."""
    streak = 0
    for event in reversed(events):
        if event["errors"]:
            break
        streak += 1

    # Visit the latest match first. Within one attempt use the saved code order.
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
        elif any(not e["errors"] for e in events[hits[1]+1:hits[0]]):
            status = "recurred"
        else:
            status = "recurring"
        frequency = f"once on {last}" if len(hits) == 1 else f"{len(hits)} times, latest on {last}"
        summary = f"{CATALOGUE[code][1]} This happened {frequency}."
        if streak == 1:
            summary += " The latest attempt on this topic was correct."
        elif streak > 1:
            summary += f" The last {streak} attempts on this topic were correct."
        yield {"evidence": code, "matches": len(hits), "last": last, "status": status,
               "correct_streak": streak, "summary": summary}
