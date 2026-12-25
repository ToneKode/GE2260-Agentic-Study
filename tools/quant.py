"""Single-amount Decimal calculation engine and observation registry for Plan v3.

All v3 calculation drills take only a single final numeric amount (--amount).
For TVM and applied-TVM topics (Ch 2, 3, 4, 6 Bonds, 7 DDM), Python diagnoses
pin-and-hop mistakes directly from the submitted amount and returns an explicit
Plot -> Pin -> Hop walkthrough for post-attempt debriefs.
"""
from decimal import Decimal as D, ROUND_HALF_UP

import finance
import scenarios

# Stable observation code -> (misconception_id, factual description, post-attempt question).
OBS_CATALOGUE = {
    # Core TVM & Applied-TVM amount-based pin/hop observations
    "tvm_at_subtotal": (
        "TVM.HOP.OMITTED",
        "The amount matched the formula value at the pin before hopping to the target date.",
        "Which tick did the formula land on, and how many periods separate that pin from the target?"),
    "tvm_pin_at_first_payment": (
        "TVM.PIN.FIRST_PAYMENT",
        "The amount matched pinning the ordinary PV formula at the first payment date and discounting one extra period.",
        "Where does the ordinary PV or constant-growth formula land relative to its first cash flow?"),
    "tvm_hop_one_short": (
        "TVM.HOP.COUNT",
        "The amount matched hopping one period too few between the pin and the target date.",
        "Count the exact intervals between the formula pin tick and the target date."),
    "tvm_hop_one_extra": (
        "TVM.HOP.COUNT",
        "The amount matched hopping one extra period beyond the target date.",
        "How many compounding or discounting steps move the pin to the target tick?"),
    "tvm_reverse_hop": (
        "TVM.HOP.DIRECTION",
        "The amount matched moving from the pin in the opposite direction (compounding vs discounting).",
        "Should the value grow or shrink as you move from the pin to the target date?"),
    "tvm_one_payment_extra": (
        "TVM.PLOT.COUNT",
        "The amount matched counting one extra payment in the stream.",
        "List the first and last payment ticks and count both endpoints."),
    "tvm_one_payment_missing": (
        "TVM.PLOT.COUNT",
        "The amount matched leaving out one payment from the stream.",
        "How many payment dates are in the series, including both endpoints?"),
    "tvm_includes_paid": (
        "TVM.LOAN.PAID_INCLUDED",
        "The balance matched including the payment just made.",
        "Which payments remain unpaid immediately after the stated payment?"),
    "tvm_discounted_to_zero": (
        "TVM.LOAN.TARGET_DATE",
        "The balance matched discounting the remaining payments back to t=0 instead of the payment date.",
        "Which date is the balance requested for, and where does the PV of remaining payments already land?"),
    "tvm_used_paid_count": (
        "TVM.LOAN.REMAINING_COUNT",
        "The balance matched valuing the payments already made rather than the remaining payments.",
        "How many payments are still unpaid after the stated payment date?"),
    "tvm_simple_instead_of_compound": (
        "TVM.LUMP.SIMPLE_INTEREST",
        "The amount matched simple interest instead of compound interest.",
        "Does interest earn interest in each compounding period here?"),
    "tvm_perpetuity_at_first": (
        "TVM.PERP.PIN",
        "The amount matched forgetting to discount a deferred perpetuity from its pin at t_first - 1.",
        "Where does C / r land when the first perpetuity payment is after t=1?"),
    # Interest rates, loans & inflation (Ch 4)
    "rate_decimal_instead_of_percent": (
        "RATE.UNIT.DECIMAL",
        "The value matched entering a decimal rate instead of a percentage.",
        "Was the answer requested in percentage points (e.g. 6.14 for 6.14%)?"),
    "rate_apr_not_ear": (
        "RATE.APR_EAR",
        "The value matched the nominal APR rather than the effective annual rate.",
        "How does intra-year compounding change the effective annual rate?"),
    "rate_linear_fisher": (
        "RATE.FISHER.APPROX",
        "The value matched the linear approximation (r_nom - inflation) instead of the exact Fisher formula.",
        "How does (1 + r_nom) / (1 + h) - 1 differ from subtracting inflation directly?"),
    "loan_wrong_addon_denom": (
        "LOAN.ADDON.DENOM",
        "The value matched dividing by N instead of (N + 1) in the approximate add-on APR formula.",
        "Why does the approximate add-on APR formula use (N + 1) in the denominator?"),
    "loan_simple_not_discount": (
        "LOAN.DISCOUNT.PROCEEDS",
        "The value matched dividing interest by face value instead of net proceeds received.",
        "On a discount loan, how much cash do you actually receive at t=0?"),
    # Margin trading (Ch 5)
    "margin_inverted_ratio": (
        "MARGIN.CALL.RATIO",
        "The value matched inverting (1 - IM) and (1 - MM) in the margin call price formula.",
        "When price falls toward a margin call, should P_call be below P0, and which margin sits in the numerator?"),
    "margin_used_im_not_1_minus": (
        "MARGIN.CALL.COMPLEMENT",
        "The value matched using IM / MM directly instead of (1 - IM) / (1 - MM).",
        "What fraction of P0 is the loan amount per share?"),
    # Applied TVM: Bonds (Ch 6)
    "bond_forgot_semiannual": (
        "BOND.SEMIANNUAL",
        "The price matched treating a semi-annual bond as annual (unadjusted coupon, YTM and periods).",
        "For semi-annual coupons, how do the coupon payment, periodic discount rate and period count change?"),
    "bond_omitted_par": (
        "BOND.PAR.OMITTED",
        "The value matched the PV of coupons alone without adding the discounted face value.",
        "What cash flow arrives at maturity alongside the final coupon?"),
    "bond_par_undiscounted": (
        "BOND.PAR.UNDISCOUNTED",
        "The value matched adding undiscounted face value to the PV of coupons.",
        "When is the par value paid, and how many periods must it be discounted?"),
    "bond_wrong_remaining_periods": (
        "BOND.REMAINING.PERIODS",
        "The price matched using original maturity instead of remaining periods after issue.",
        "How many coupon periods remain from the valuation date to maturity?"),
    # Applied TVM: Stocks & DDM (Ch 7)
    "ddm_used_d0_not_d1": (
        "DDM.D0_VS_D1",
        "The price matched using D0 directly in the Gordon model instead of growing it to D1 = D0(1 + g).",
        "Does the constant-growth formula take the dividend just paid or next period's dividend?"),
    "ddm_over_discounted_terminal": (
        "DDM.TERMINAL.PIN",
        "The price matched discounting the terminal value P_N by N+1 periods instead of N.",
        "If P_N = D_(N+1) / (r - g), which exact tick does P_N land on before hopping to t=0?"),
    "ddm_hop_omitted": (
        "DDM.TERMINAL.HOP_OMITTED",
        "The value matched stopping at the terminal value P_N without discounting back to t=0.",
        "After pinning P_N at year N, how many periods must you discount it to reach today?"),
    "ddm_forgot_explicit_dividends": (
        "DDM.EXPLICIT.OMITTED",
        "The price matched discounting only the terminal value and omitting the explicit early dividends.",
        "Which dividends occur before the constant-growth stage begins?"),
    "ddm_used_sum_r_plus_g": (
        "DDM.DENOM.SIGN",
        "The value matched dividing by (r + g) instead of (r - g).",
        "Does faster dividend growth increase or decrease the denominator (r - g)?"),
    "ratio_inverted": (
        "RATIO.INVERTED",
        "The value matched inverting the numerator and denominator of the ratio.",
        "Check which quantity belongs in the numerator versus the denominator."),
    # Risk, Return & Portfolio (Ch 8)
    "stat_used_t_not_t_minus_1": (
        "STAT.HIST_VAR.DENOM",
        "The volatility matched dividing by T instead of (T - 1) for historical sample variance.",
        "Does historical sample variance divide squared deviations by T or (T - 1)?"),
    "stat_arith_not_geom": (
        "STAT.MEAN.ARITH_GEOM",
        "The value matched the arithmetic mean instead of the geometric mean return.",
        "Which average compounds multi-period returns via (product of (1 + r_t))^(1/T) - 1?"),
    "stat_variance_not_std": (
        "STAT.VAR_VS_STD",
        "The value matched variance instead of taking the square root for standard deviation.",
        "Did you take the square root of variance to report standard deviation?"),
    "port_weighted_avg_std": (
        "PORT.NO_DIVERSIFICATION",
        "The volatility matched a simple weighted average of individual standard deviations (ignoring correlation < 1).",
        "How does correlation below +1 reduce portfolio variance relative to a weighted average of standard deviations?"),
    "port_omitted_cov_term": (
        "PORT.COV_OMITTED",
        "The volatility matched dropping the 2 * w1 * w2 * std1 * std2 * corr cross-term.",
        "What cross-term links the two assets in the two-asset portfolio variance formula?"),
    # International Finance (Ch 9)
    "fx_inverted_price_ratio": (
        "FX.REAL.INVERTED",
        "The real exchange rate matched multiplying by (P_foreign / P_domestic) instead of (P_domestic / P_foreign).",
        "In Real FX = e_nom * (P_domestic / P_foreign) with e_nom in foreign per domestic, which price level goes on top?"),
}


def money(x):
    return str(D(str(x)).quantize(D("0.01"), rounding=ROUND_HALF_UP))


def pct_str(x):
    """Format a decimal rate (e.g. 0.0614) as percentage points to 2 d.p. ('6.14')."""
    return money(D(str(x)) * D(100))


def add_alt(alternatives, correct_str, code, value):
    """Register a deterministic wrong-answer alternative if distinct from the correct answer."""
    rounded = money(value)
    if rounded != correct_str:
        bucket = alternatives.setdefault(rounded, [])
        if code not in bucket:
            bucket.append(code)


def _strip_pin_prompt(question):
    old = "Give the formula landing tick (before moving to the target) and amount in HKD to two decimals."
    new = "Give the amount in HKD to two decimals."
    return question.replace(old, new)


def _ch03_annuity_item(visit, short):
    """Chapter 3 annuities (deferred, annuity due) and perpetuities — single --amount."""
    j = visit - 1
    sub = ("deferred", "due", "perpetuity")[j % 3]
    if sub == "perpetuity":
        p = D(200 + (43 * j) % 601)
        rate = D(4 + (j % 5)) / 100
        offset = 0 if (j % 2 == 0) else (1 + (j % (2 if short else 3)))
        first = offset + 1
        subtotal = p / rate
        total = subtotal / ((1 + rate) ** offset)
        # Independent cross-check: value at t=offset equals p/r, discounted offset periods.
        check = (p * (1 + rate) ** (-offset)) / rate
        if money(check) != money(total):
            raise ArithmeticError("Perpetuity cross-check failed.")
        ans = money(total)
        alts = {}
        if offset > 0:
            add_alt(alts, ans, "tvm_perpetuity_at_first", subtotal)
            add_alt(alts, ans, "tvm_pin_at_first_payment", subtotal / ((1 + rate) ** first))
            add_alt(alts, ans, "tvm_reverse_hop", subtotal * ((1 + rate) ** offset))
            if offset >= 2:
                add_alt(alts, ans, "tvm_hop_one_short", subtotal / ((1 + rate) ** (offset - 1)))
        else:
            add_alt(alts, ans, "tvm_pin_at_first_payment", subtotal / (1 + rate))
        rate_s = scenarios._rate_pct(rate)
        if offset == 0:
            q_text = (f"An endowment pays HK${p} each year forever, with the first payment 1 year from today. "
                      f"What is this stream worth today? Effective annual rate {rate_s}%. "
                      "Give the amount in HKD to two decimals.")
            hop_note = "Already at t=0 (0 hops)."
            hop_label = "Already at target"
        else:
            q_text = (f"A campus fellowship pays HK${p} every year forever, starting at the end of year {first}. "
                      f"What is this stream worth today? Effective annual rate {rate_s}%. "
                      "Give the amount in HKD to two decimals.")
            hop_note = f"Discount {offset} period(s) from t={offset} to t=0: × {1+rate}^(-{offset})."
            hop_label = f"× {1+rate} ^ (-{offset})"
        payments = [(first + k, str(p)) for k in range(3)]
        return {
            "topic_id": "ch03_annuities_perpetuity",
            "drill": "calc",
            "question": q_text,
            "unit": "HKD",
            "answer": ans,
            "formula_keys": ("perpetuity", "pv_lump") if offset else ("perpetuity",),
            "unlisted": (),
            "cue": "A level perpetuity C / r lands one period before its first payment.",
            "alternatives": alts,
            "tvm_walkthrough": {
                "plot": f"Perpetual HK${p}/year starting at t={first}.",
                "pin_tick": offset,
                "pin_note": f"C / r = HK${money(subtotal)} lands at t={offset} (one period before t={first}).",
                "subtotal": money(subtotal),
                "hop": -offset,
                "hop_note": hop_note,
                "target": 0,
                "timeline_spec": {
                    "title": "GE2260 · Perpetuity timeline",
                    "unit": "HKD",
                    "payments": payments,
                    "pin": (offset, f"Pin · {money(subtotal)}"),
                    "target": 0,
                    "hop_label": hop_label,
                    "plot_text": f"Level payments of HK${p} starting at t={first} forever.",
                    "pin_text": f"HK${money(subtotal)} at t={offset}.",
                    "hop_text": f"{hop_label} → HK${ans} at t=0.",
                },
            },
        }

    # Deferred or annuity due using audited scenarios.py wording (stripped of --pin ask).
    index = 0 if sub == "deferred" else 1
    p = D(300 + (37 * j + 50 * index) % 701)
    rate = D(3 + (3 * j + index) % 4) / 100
    n = 3 + (j + index) % (2 if short else 3)
    offset = 1 + (j + 1) % (2 if short else 3)
    q = scenarios.apply(finance.annuity(sub, p, rate, n, offset), visit)
    sol = finance.solution(q)
    ans = sol["answer"]
    base = finance.stream(p, rate, n, q["first"], q["pin"])
    alts = {}
    add_alt(alts, ans, "tvm_at_subtotal", base)
    add_alt(alts, ans, "tvm_reverse_hop", base * ((1 + rate) ** (q["pin"] - q["target"])))
    add_alt(alts, ans, "tvm_one_payment_extra", finance.stream(p, rate, n + 1, q["first"], q["target"]))
    add_alt(alts, ans, "tvm_one_payment_missing", finance.stream(p, rate, n - 1, q["first"], q["target"]))
    if sub == "deferred":
        add_alt(alts, ans, "tvm_pin_at_first_payment", base * ((1 + rate) ** (-(offset + 1))))
        if offset >= 2:
            add_alt(alts, ans, "tvm_hop_one_short", base * ((1 + rate) ** (-(offset - 1))))
        fkeys, unlisted = ("pv_annuity", "pv_lump"), ()
        pin_note = f"Ordinary annuity PV lands at t={q['pin']} (one tick before t={q['first']})."
        hop_note = f"Discount {offset} period(s) from t={q['pin']} to t=0: × {1+rate}^(-{offset})."
        cue = "Pin ordinary annuity PV one tick before the first receipt, then discount to t=0."
    else:
        add_alt(alts, ans, "tvm_hop_one_extra", base * ((1 + rate) ** 2))
        fkeys, unlisted = ("fv_annuity",), ("annuity_due",)
        pin_note = f"Ordinary annuity FV lands on the final deposit at t={q['pin']}."
        hop_note = f"Compound 1 period from t={q['pin']} to t={q['target']}: × {1+rate}."
        cue = "Pin ordinary annuity FV on the last deposit, then hop +1 period (annuity due is UNLISTED)."
    hop = sol["hop"]
    hop_label = f"× {1+rate} ^ ({hop})" if hop else "Already at target"
    return {
        "topic_id": "ch03_annuities_perpetuity",
        "drill": "calc",
        "question": _strip_pin_prompt(q["question"]),
        "unit": "HKD",
        "answer": ans,
        "formula_keys": fkeys,
        "unlisted": unlisted,
        "cue": cue,
        "alternatives": alts,
        "tvm_walkthrough": {
            "plot": f"{n} payments of HK${p} at t={sol['first']} through t={sol['last']}.",
            "pin_tick": sol["pin"],
            "pin_note": pin_note,
            "subtotal": sol["subtotal"],
            "hop": hop,
            "hop_note": hop_note,
            "target": sol["target"],
            "timeline_spec": {
                "title": "GE2260 · Payment timeline",
                "unit": "HKD",
                "payments": [(t, str(p)) for t in range(sol["first"], sol["last"] + 1)],
                "pin": (sol["pin"], f"Pin · {sol['subtotal']}"),
                "target": sol["target"],
                "hop_label": hop_label,
                "plot_text": f"{n} payments from t={sol['first']} to t={sol['last']}.",
                "pin_text": f"HK${sol['subtotal']} at t={sol['pin']}.",
                "hop_text": f"{hop_label} → HK${ans} at t={sol['target']}.",
            },
        },
    }


def _ch03_loan_item(visit, short):
    """Chapter 3 outstanding loan balance — single --amount with pin/hop diagnostics."""
    j = visit - 1
    p = D(300 + (37 * j + 100) % 701)
    rate = D(3 + (3 * j + 2) % 4) / 100
    n = 3 + (j + 2) % (2 if short else 3)
    offset = 1 + (j + 1) % (2 if short else 3)
    q = scenarios.apply(finance.annuity("balance", p, rate, n, offset), visit)
    sol = finance.solution(q)
    ans = sol["answer"]
    total_val = finance.stream(p, rate, n, q["first"], q["target"])
    alts = {}
    add_alt(alts, ans, "tvm_includes_paid", total_val + p)
    add_alt(alts, ans, "tvm_discounted_to_zero", total_val / ((1 + rate) ** offset))
    add_alt(alts, ans, "tvm_one_payment_extra", finance.stream(p, rate, n + 1, q["first"], q["target"]))
    add_alt(alts, ans, "tvm_one_payment_missing", finance.stream(p, rate, n - 1, q["first"], q["target"]))
    if offset != n:
        add_alt(alts, ans, "tvm_used_paid_count", finance.stream(p, rate, offset, 1, 0))
    return {
        "topic_id": "ch03_loan_methods_amort",
        "drill": "calc",
        "question": _strip_pin_prompt(q["question"]),
        "unit": "HKD",
        "answer": ans,
        "formula_keys": ("pv_annuity",),
        "unlisted": (),
        "cue": "Value only the unpaid future payments; their ordinary PV lands directly on the payment date just made.",
        "alternatives": alts,
        "tvm_walkthrough": {
            "plot": f"{n} unpaid payments of HK${p} at t={sol['first']} through t={sol['last']}.",
            "pin_tick": sol["pin"],
            "pin_note": f"Ordinary PV of the {n} unpaid payments lands directly at t={sol['pin']}.",
            "subtotal": sol["subtotal"],
            "hop": 0,
            "hop_note": "Already at target (0 hops).",
            "target": sol["target"],
            "timeline_spec": {
                "title": "GE2260 · Loan balance timeline",
                "unit": "HKD",
                "payments": [(t, str(p)) for t in range(sol["first"], sol["last"] + 1)],
                "pin": (sol["pin"], f"Pin · {sol['subtotal']}"),
                "target": sol["target"],
                "hop_label": "Already at target",
                "plot_text": f"{n} unpaid payments from t={sol['first']} to t={sol['last']}.",
                "pin_text": f"HK${sol['subtotal']} at t={sol['pin']}.",
                "hop_text": f"Already at target → HK${ans} at t={sol['target']}.",
            },
        },
    }


def _ch03_uneven_cf_item(visit, short):
    """Chapter 3 uneven cash-flow stream PV or FV — single --amount with Plot->Pin->Hop."""
    j = visit - 1
    rate = D(4 + (j % 5)) / 100
    count = 3 if short else (3 + (j % 2))
    flows = [(t, D(150 + 50 * ((j + 2 * t) % 7))) for t in range(1, count + 1)]
    find_fv = (j % 2 == 1)
    target = count if find_fv else 0
    total = sum(cf * ((1 + rate) ** (target - t)) for t, cf in flows)
    # Independent iterative check
    if find_fv:
        acc = D(0)
        for _, cf in flows:
            acc = acc * (1 + rate) + cf
    else:
        acc = D(0)
        for _, cf in reversed(flows):
            acc = (acc + cf) / (1 + rate)
    if money(acc) != money(total):
        raise ArithmeticError("Uneven cash-flow cross-check failed.")
    ans = money(total)
    alts = {}
    # Common mistakes: un-discounted sum, off-by-1 shift (beginning vs end), reversed direction
    add_alt(alts, ans, "tvm_at_subtotal", sum(cf for _, cf in flows))
    add_alt(alts, ans, "tvm_hop_one_extra", total * ((1 + rate) ** (1 if find_fv else -1)))
    add_alt(alts, ans, "tvm_hop_one_short", total * ((1 + rate) ** (-1 if find_fv else 1)))
    add_alt(alts, ans, "tvm_reverse_hop", sum(cf * ((1 + rate) ** (t - target)) for t, cf in flows))
    cf_desc = ", ".join(f"HK${cf} at year {t}" for t, cf in flows)
    rate_s = scenarios._rate_pct(rate)
    if find_fv:
        q_text = (f"A project generates uneven annual deposits of {cf_desc}. "
                  f"What is their combined value at year {target}? Effective annual rate {rate_s}%. "
                  "Give the amount in HKD to two decimals.")
        hop_label = f"Compound each CF to t={target}"
        hop_note = f"Move each cash flow forward by ({target} - t) periods at {rate_s}% and sum."
        fkeys = ("fv_lump",)
    else:
        q_text = (f"A contract pays {cf_desc}. "
                  f"What is this uneven cash-flow stream worth today? Effective annual rate {rate_s}%. "
                  "Give the amount in HKD to two decimals.")
        hop_label = "Discount each CF to t=0"
        hop_note = f"Discount each cash flow by t periods at {rate_s}% and sum at t=0."
        fkeys = ("pv_lump",)
    return {
        "topic_id": "ch03_uneven_cf",
        "drill": "calc",
        "question": q_text,
        "unit": "HKD",
        "answer": ans,
        "formula_keys": fkeys,
        "unlisted": (),
        "cue": "Uneven cash flows have no single annuity pin; hop each cash flow individually to the target tick.",
        "alternatives": alts,
        "tvm_walkthrough": {
            "plot": cf_desc,
            "pin_tick": target,
            "pin_note": "Each uneven cash flow is valued individually rather than via one level-annuity pin.",
            "subtotal": ans,
            "hop": 0,
            "hop_note": hop_note,
            "target": target,
            "timeline_spec": {
                "title": "GE2260 · Uneven cash flows",
                "unit": "HKD",
                "payments": [(t, str(cf)) for t, cf in flows],
                "pin": None,
                "target": target,
                "hop_label": hop_label,
                "plot_text": cf_desc + ".",
                "pin_text": "",
                "hop_text": f"{hop_note} Total: HK${ans} at t={target}.",
            },
        },
    }


GENERATORS = {
    "ch03_uneven_cf": _ch03_uneven_cf_item,
    "ch03_annuities_perpetuity": _ch03_annuity_item,
    "ch03_loan_methods_amort": _ch03_loan_item,
}


def register(mapping):
    GENERATORS.update(mapping)


# Optional multi-chapter modules loaded automatically as Sprints 4 & 5 land.
for _mod_name in ("quant_tvm", "quant_valuation", "quant_markets"):
    try:
        _mod = __import__(_mod_name)
    except ImportError:
        continue
    if hasattr(_mod, "GENERATORS"):
        register(_mod.GENERATORS)
    if hasattr(_mod, "OBS_CATALOGUE"):
        OBS_CATALOGUE.update(_mod.OBS_CATALOGUE)


def has_topic(topic_id):
    return topic_id in GENERATORS


def generate(topic_id, visit, short=False):
    if topic_id not in GENERATORS:
        raise ValueError(f"No calculation generator registered for {topic_id}.")
    return GENERATORS[topic_id](visit, short)


def grade_amount(item, raw_amount):
    value = D(raw_amount)
    if not value.is_finite() or abs(value) >= 10**12 or value != value.quantize(D("0.01")):
        raise ValueError("Enter a finite amount with at most two decimal places.")
    rounded = money(value)
    if rounded == item["answer"]:
        return [], []
    return ["amount"], list(item["alternatives"].get(rounded, []))


def valid_evidence(item, errors, codes):
    if errors == []:
        return codes == []
    if errors != ["amount"]:
        return False
    if codes == []:
        return True
    return codes in item["alternatives"].values()


def diagnostics(codes):
    return [
        {"possible": OBS_CATALOGUE[c][0], "observation": OBS_CATALOGUE[c][1], "ask": OBS_CATALOGUE[c][2]}
        for c in codes if c in OBS_CATALOGUE
    ]
