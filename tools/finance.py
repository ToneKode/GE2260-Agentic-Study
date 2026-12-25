"""Chapter 3. Rates are decimal per period. Keep full precision until display."""
from decimal import Decimal as D, ROUND_HALF_UP


def money(x):
    return str(x.quantize(D("0.01"), rounding=ROUND_HALF_UP))


def stream(pmt, rate, count, first=1, target=0):
    """Value payments first ... first+count-1 at target, including rate zero."""
    r = D(str(rate))
    p = D(str(pmt))
    if not p.is_finite() or not r.is_finite() or r <= -1:
        raise ValueError("Need finite cash flows and a rate above -100%.")
    if any(type(x) is not int or not 0 <= x <= 1200 for x in (count, first, target)) or not count:
        raise ValueError("Need whole periods and at least one payment.")
    return sum(p * (1+r) ** (target-t) for t in range(first, first+count))


def payment(principal, rate, count):
    return D(str(principal)) / stream(1, rate, count)


def problem(i):
    # Stable across resumes. Vary the parameters in later rounds.
    p = D(300 + 50 * (i % 7))
    r = D(3 + i % 4) / 100
    n = 3 + (i + i//3) % 3
    kind = ("deferred", "due", "balance")[i % 3]
    return annuity(kind, p, r, n, 2)


def annuity(kind, p, r, n, offset):
    if kind == "deferred":
        first, target, pin = offset+1, 0, offset
        question = f"Receive HK${p} each year at t={first} through t={n+offset}. Find its value today."
    elif kind == "due":
        first, target, pin = 0, n, n-1
        question = f"Deposit HK${p} at t=0 through t={n-1} each year. Find the account value at t={n}."
    else:
        first, target, pin = offset+1, offset, offset
        question = (f"A loan has {n+offset} annual payments of HK${p} starting at t=1. "
                    f"What balance remains immediately after payment {offset}?")
    return dict(kind=kind, p=p, rate=r, n=n, first=first, target=target, pin=pin,
                question=f"{question} Effective annual rate {r*100:.0f}%. "
                         "Give the formula landing tick (before moving to the target) "
                         "and amount in HKD to two decimals.")


def solution(q):
    p, r, n = q["p"], q["rate"], q["n"]
    base = 1+r
    factor = D(n) if r == 0 else (base**n-1)/r
    if q["kind"] != "due":
        factor /= base**n
    subtotal = p*factor
    hop = q["target"]-q["pin"]
    total = subtotal * base**hop
    check = stream(p, r, n, q["first"], q["target"])
    if money(check) != money(total):
        raise ArithmeticError("Cash-flow cross-check failed. Do not grade.")
    return dict(first=q["first"], last=q["first"]+n-1, pin=q["pin"],
                subtotal=money(subtotal), hop=hop, target=q["target"], answer=money(total))


def grade(q, tick, answer):
    value = D(answer)
    if not value.is_finite() or abs(value) >= 10**12 or value != value.quantize(D("0.01")):
        raise ValueError("Enter a finite amount with at most two decimal places.")
    s = solution(q)
    errors = []
    if tick != s["pin"]:
        errors.append("pin")
    if value != D(s["answer"]):
        errors.append("amount")
    return errors
