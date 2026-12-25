"""Audited English course-style scenarios for versioned Chapter 3 banks.

Every template preserves the exact cash-flow timing, payment count, rate and
valuation target defined by finance.annuity without exposing formula labels,
topic names or intermediate pins.
"""

TAIL = (
    "Effective annual rate {rate}%. "
    "Give the formula landing tick (before moving to the target) "
    "and amount in HKD to two decimals."
)

# Eight original, audited English exam-style stems per Chapter 3 topic.
TEMPLATES = {
    "deferred": (
        "A scholarship pays HK${p} at the end of each year from year {first} through year {last}. "
        "What are these receipts worth today?",
        "A shop lease yields {n} annual rent receipts of HK${p}, with the first received {first_years} from today. "
        "Find the lease's value today.",
        "A service contract delivers HK${p} per year at years {first} through {last}. "
        "How much is this cash-flow stream worth today?",
        "A family trust distributes {n} equal annual payouts of HK${p}, starting at the end of year {first}. "
        "What are these payouts worth today?",
        "A software licence generates HK${p} annually from the end of year {first} to the end of year {last}. "
        "Find its fair value today.",
        "A structured note pays HK${p} each year for {n} years, with the first payment {first_years} from today. "
        "What is its price today?",
        "A campus kiosk produces {n} annual net inflows of HK${p}, with the first at year {first}. "
        "Find the value of these inflows today.",
        "A policy settlement pays HK${p} at each of years {first} through {last}. "
        "What lump sum today equals these future payouts?",
    ),
    "due": (
        "You deposit HK${p} into an exchange fund today and at each of years 1 through {last}. "
        "What is the account balance at year {target}?",
        "A parent makes {n} equal annual tuition deposits of HK${p} starting today (year 0). "
        "Find the accumulated balance at the end of year {target}.",
        "A firm sets aside HK${p} per year at years 0 through {last} for equipment upgrades. "
        "How much is in the reserve at year {target}?",
        "Starting today, you make {n} equal annual contributions of HK${p} to a savings plan. "
        "What is the account worth at year {target}?",
        "A company puts HK${p} in a reserve today and at the end of each year through year {last}. "
        "Find the balance at the end of year {target}.",
        "An employee invests HK${p} annually at t=0 through t={last} in a retirement account. "
        "What is the balance at t={target}?",
        "A student club invests {n} equal annual contributions of HK${p}, with the first today. "
        "Find the portfolio value at year {target}.",
        "You pay HK${p} into a fixed-rate fund today and every year until {n} payments are made. "
        "What is the fund value at year {target}?",
    ),
    "balance": (
        "A personal loan takes {total} annual payments of HK${p} from year 1. "
        "What balance remains immediately after the {paid_ord} payment?",
        "A car loan has {total} annual instalments of HK${p}, first paid one year from today. "
        "Find the balance immediately after payment {paid}.",
        "A renovation loan is amortised over {total} annual payments of HK${p} from year 1. "
        "What balance remains immediately after payment {paid}?",
        "A studio finances gear with {total} annual payments of HK${p} at years 1 through {total}. "
        "What principal remains immediately after payment {paid}?",
        "An education loan has {total} annual repayments of HK${p}, first paid at year 1. "
        "Find the balance immediately after the {paid_ord} payment.",
        "A cafe repays a business loan via {total} annual payments of HK${p} at t=1 through t={total}. "
        "What principal remains immediately after payment {paid}?",
        "An instalment plan has {total} annual payments of HK${p} from year 1. "
        "You just made the {paid_ord} payment; what balance remains?",
        "A property loan has {total} annual payments of HK${p} starting at year 1. "
        "Find the unpaid balance immediately after the {paid_ord} payment.",
    ),
}


def _ordinal(number):
    if 10 <= number % 100 <= 20:
        suffix = "th"
    else:
        suffix = {1: "st", 2: "nd", 3: "rd"}.get(number % 10, "th")
    return f"{number}{suffix}"


def _years(count):
    return "1 year" if count == 1 else f"{count} years"


def _rate_pct(rate):
    pct = (rate * 100).normalize()
    return "0" if pct == 0 else format(pct, "f")


def template_id(kind, visit):
    if kind not in TEMPLATES or type(visit) is not int or visit < 1:
        raise ValueError("Invalid scenario topic or visit number.")
    slot = (visit - 1) % len(TEMPLATES[kind]) + 1
    return f"s1-{kind}-{slot}"


def render(q, visit):
    """Render an audited English scenario prompt matching q's exact specification."""
    kind = q["kind"]
    if kind not in TEMPLATES or type(visit) is not int or visit < 1:
        raise ValueError("Invalid scenario topic or visit number.")
    first, n, target = q["first"], q["n"], q["target"]
    last = first + n - 1
    if kind == "deferred" and (first < 1 or n < 2 or target != 0):
        raise ValueError("Deferred scenario expects first >= 1, n >= 2 and target == 0.")
    if kind == "due" and (first != 0 or target != n or n < 3):
        raise ValueError("Deposits-starting-today scenario expects first == 0, n >= 3, target == n.")
    if kind == "balance" and (first != target + 1 or target < 1 or n < 1):
        raise ValueError("Loan-balance scenario expects paid >= 1, n >= 1 and first == target + 1.")
    fields = dict(
        p=q["p"],
        rate=_rate_pct(q["rate"]),
        n=n,
        first=first,
        first_years=_years(first),
        last=last,
        target=target,
        paid=target,
        paid_ord=_ordinal(target),
        total=last,
    )
    stem = TEMPLATES[kind][(visit - 1) % len(TEMPLATES[kind])].format(**fields)
    return f"{stem} {TAIL.format(**fields)}"


def apply(q, visit):
    """Return a copy of exercise q with audited course-style English wording."""
    return dict(q, question=render(q, visit))
