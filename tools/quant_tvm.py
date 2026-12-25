"""Chapter 2 & Chapter 4 calculation generators for Plan v3 (TVM, rates, loans, inflation).

Uses only Python standard library Decimal arithmetic (ROUND_HALF_UP to 2 d.p.)
with independent mathematical cross-checks that raise ArithmeticError on any
mismatch. Automatically registered by quant.py at import time.
"""
from decimal import Decimal as D, ROUND_HALF_UP

import finance
import scenarios

PCT_TAIL = "Give the rate as a percentage to two decimals (e.g. 6.14 for 6.14%)."
HKD_TAIL = "Give the amount in HKD to two decimals."
YEARS_TAIL = "Give the number of years to two decimals."

# Extra observation codes merged into quant.OBS_CATALOGUE (existing quant codes are preferred).
OBS_CATALOGUE = {
    "rate_ear_linear_div": (
        "RATE.APR_EAR",
        "The value matched dividing EAR by m instead of taking the m-th root (1 + EAR)^(1/m) - 1.",
        "Does an effective annual rate convert to a periodic rate by dividing by m or by inverting compounding?",
    ),
    "rate_missing_premium": (
        "RATE.DECOMP.COMPONENT",
        "The value matched omitting one or more interest rate premiums in the nominal rate decomposition.",
        "Which components (r*, IP, DP, MP) belong in the additive nominal interest rate equation?",
    ),
    "rate_sign_error": (
        "RATE.DECOMP.SIGN",
        "The value matched adding instead of subtracting when isolating a missing rate component.",
        "In r = r* + IP + DP + MP, should the known components be added to or subtracted from r?",
    ),
}


def _check_visit(visit):
    if type(visit) is not int or visit < 1:
        raise ValueError("Visit must be a positive integer.")


def _fmt_num(x):
    """Format an exact Decimal cleanly without trailing zeros (e.g. 450, 4.5)."""
    val = D(str(x)).normalize()
    return "0" if val == 0 else format(val, "f")


def _years_label(n):
    return "1 year" if n == 1 else f"{n} years"


def _ch02_lump_sum_item(visit, short=False):
    """Chapter 2 lump-sum 4-variable generator: FV, PV, solve for r, solve for n."""
    _check_visit(visit)
    j = visit - 1
    variant = ("fv", "pv", "rate", "periods")[j % 4]
    k = j // 4

    if variant == "fv":
        pv = D(1200 + 250 * ((3 * k + 1) % 15))
        rates = (D("0.04"), D("0.05"), D("0.055"), D("0.06"), D("0.065"), D("0.07"), D("0.08"))
        rate = rates[k % len(rates)]
        n = (3 + (k % 3)) if short else (4 + (k % 6))
        fv = pv * ((1 + rate) ** n)
        # Independent cross-check: iterative compounding + reverse discounting.
        acc = pv
        for _ in range(n):
            acc *= (1 + rate)
        pv_back = fv / ((1 + rate) ** n)
        if quant.money(acc) != quant.money(fv) or quant.money(pv_back) != quant.money(pv):
            raise ArithmeticError("Chapter 2 lump-sum FV cross-check failed.")
        ans = quant.money(fv)
        alts = {}
        quant.add_alt(alts, ans, "tvm_simple_instead_of_compound", pv * (1 + rate * n))
        quant.add_alt(alts, ans, "tvm_reverse_hop", pv / ((1 + rate) ** n))
        quant.add_alt(alts, ans, "tvm_hop_one_extra", pv * ((1 + rate) ** (n + 1)))
        quant.add_alt(alts, ans, "tvm_hop_one_short", pv * ((1 + rate) ** (n - 1)))
        quant.add_alt(alts, ans, "tvm_at_subtotal", pv)
        rate_s = scenarios._rate_pct(rate)
        stems = (
            f"You place HK${pv} in a fixed-term deposit today earning an effective annual rate of {rate_s}%. "
            f"What will the account balance be after {n} years?",
            f"A graduate invests a lump sum of HK${pv} today at an effective annual rate of {rate_s}%. "
            f"How much will this investment grow to at the end of year {n}?",
            f"A family sets aside HK${pv} today in an education reserve earning an effective annual rate of {rate_s}%. "
            f"What is the reserve worth {n} years from today?",
            f"A small firm deposits HK${pv} today into a treasury account paying an effective annual rate of {rate_s}%. "
            f"Find the accumulated value at year {n}.",
        )
        q_text = f"{stems[k % len(stems)]} {HKD_TAIL}"
        hop_label = f"× {1 + rate} ^ ({n})"
        return {
            "topic_id": "ch02_lump_sum_4vars",
            "drill": "calc",
            "question": q_text,
            "unit": "HKD",
            "answer": ans,
            "formula_keys": ("fv_lump",),
            "unlisted": (),
            "cue": "Pin the lump sum at t=0 and compound forward n periods: FV = PV × (1 + r)^n.",
            "alternatives": alts,
            "tvm_walkthrough": {
                "plot": f"Single deposit of HK${pv} at t=0.",
                "pin_tick": 0,
                "pin_note": f"Principal HK${quant.money(pv)} starts at t=0.",
                "subtotal": quant.money(pv),
                "hop": n,
                "hop_note": f"Compound {n} period(s) from t=0 to t={n}: × {1 + rate}^{n}.",
                "target": n,
                "timeline_spec": {
                    "title": "GE2260 · Lump-sum future value",
                    "unit": "HKD",
                    "payments": [(0, str(pv))],
                    "pin": (0, f"Pin · {quant.money(pv)}"),
                    "target": n,
                    "hop_label": hop_label,
                    "plot_text": f"Single lump sum of HK${pv} at t=0.",
                    "pin_text": f"HK${quant.money(pv)} pinned at t=0.",
                    "hop_text": f"{hop_label} → HK${ans} at t={n}.",
                },
            },
        }

    if variant == "pv":
        fv = D(2000 + 350 * ((3 * k + 2) % 15))
        rates = (D("0.04"), D("0.045"), D("0.05"), D("0.06"), D("0.07"), D("0.075"), D("0.08"))
        rate = rates[k % len(rates)]
        n = (3 + (k % 3)) if short else (4 + (k % 6))
        pv = fv / ((1 + rate) ** n)
        # Independent cross-check: iterative discounting + forward compounding.
        acc = fv
        for _ in range(n):
            acc /= (1 + rate)
        fv_back = pv * ((1 + rate) ** n)
        if quant.money(acc) != quant.money(pv) or quant.money(fv_back) != quant.money(fv):
            raise ArithmeticError("Chapter 2 lump-sum PV cross-check failed.")
        ans = quant.money(pv)
        alts = {}
        quant.add_alt(alts, ans, "tvm_simple_instead_of_compound", fv / (1 + rate * n))
        quant.add_alt(alts, ans, "tvm_reverse_hop", fv * ((1 + rate) ** n))
        quant.add_alt(alts, ans, "tvm_hop_one_extra", fv / ((1 + rate) ** (n + 1)))
        quant.add_alt(alts, ans, "tvm_hop_one_short", fv / ((1 + rate) ** (n - 1)))
        quant.add_alt(alts, ans, "tvm_at_subtotal", fv)
        rate_s = scenarios._rate_pct(rate)
        stems = (
            f"A contract promises a single payment of HK${fv} at the end of year {n}. "
            f"At an effective annual rate of {rate_s}%, what is that payment worth today?",
            f"You want to have HK${fv} in an account {n} years from today. "
            f"How much must you deposit today if the account earns an effective annual rate of {rate_s}%?",
            f"A studio expects to receive a lump-sum settlement of HK${fv} in {n} years. "
            f"Given an effective annual rate of {rate_s}%, find its value today.",
            f"An obligation of HK${fv} falls due {n} years from now. "
            f"At an effective annual rate of {rate_s}%, how much set aside today will cover it?",
        )
        q_text = f"{stems[k % len(stems)]} {HKD_TAIL}"
        hop_label = f"× {1 + rate} ^ (-{n})"
        return {
            "topic_id": "ch02_lump_sum_4vars",
            "drill": "calc",
            "question": q_text,
            "unit": "HKD",
            "answer": ans,
            "formula_keys": ("pv_lump",),
            "unlisted": (),
            "cue": "Pin the future lump sum at t=n and discount back n periods: PV = FV / (1 + r)^n.",
            "alternatives": alts,
            "tvm_walkthrough": {
                "plot": f"Single cash flow of HK${fv} at t={n}.",
                "pin_tick": n,
                "pin_note": f"Future lump sum HK${quant.money(fv)} sits at t={n}.",
                "subtotal": quant.money(fv),
                "hop": -n,
                "hop_note": f"Discount {n} period(s) from t={n} to t=0: × {1 + rate}^(-{n}).",
                "target": 0,
                "timeline_spec": {
                    "title": "GE2260 · Lump-sum present value",
                    "unit": "HKD",
                    "payments": [(n, str(fv))],
                    "pin": (n, f"Pin · {quant.money(fv)}"),
                    "target": 0,
                    "hop_label": hop_label,
                    "plot_text": f"Single cash flow of HK${fv} at t={n}.",
                    "pin_text": f"HK${quant.money(fv)} pinned at t={n}.",
                    "hop_text": f"{hop_label} → HK${ans} at t=0.",
                },
            },
        }

    if variant == "rate":
        pv = D(2000 + 500 * (k % 9))
        n = (3 + (k % 3)) if short else (4 + (k % 5))
        target_rate = D(45 + 7 * (k % 8)) / 1000
        fv = ((pv * ((1 + target_rate) ** n)) / 10).quantize(D("1"), rounding=ROUND_HALF_UP) * 10
        ratio = fv / pv
        r = (ratio.ln() / D(n)).exp() - 1
        # Independent cross-check: direct fractional power + reconstruct FV = PV*(1+r)^n.
        r_pow = ratio ** (D(1) / D(n)) - 1
        fv_check = pv * ((1 + r) ** n)
        if quant.pct_str(r) != quant.pct_str(r_pow) or quant.money(fv_check) != quant.money(fv):
            raise ArithmeticError("Chapter 2 solve-for-rate cross-check failed.")
        ans = quant.pct_str(r)
        alts = {}
        quant.add_alt(alts, ans, "tvm_simple_instead_of_compound", ((ratio - 1) / D(n)) * 100)
        quant.add_alt(alts, ans, "rate_decimal_instead_of_percent", r)
        quant.add_alt(alts, ans, "tvm_hop_one_extra", ((ratio.ln() / D(n + 1)).exp() - 1) * 100)
        quant.add_alt(alts, ans, "tvm_hop_one_short", ((ratio.ln() / D(n - 1)).exp() - 1) * 100)
        quant.add_alt(alts, ans, "tvm_reverse_hop", (((pv / fv).ln() / D(n)).exp() - 1) * 100)
        stems = (
            f"An investment of HK${pv} today grows to HK${fv} after {n} years with annual compounding. "
            f"What effective annual interest rate was earned?",
            f"You deposit HK${pv} in a savings certificate today and receive a single payout of HK${fv} "
            f"at the end of year {n}. Find the implied effective annual return.",
            f"A lump sum of HK${pv} invested today reaches HK${fv} in {n} years under annual compounding. "
            f"What annual rate of return does this represent?",
            f"A zero-income asset priced at HK${pv} today pays a single lump sum of HK${fv} in {n} years. "
            f"Calculate its effective annual growth rate.",
        )
        q_text = f"{stems[k % len(stems)]} {PCT_TAIL}"
        return {
            "topic_id": "ch02_lump_sum_4vars",
            "drill": "calc",
            "question": q_text,
            "unit": "%",
            "answer": ans,
            "formula_keys": ("fv_lump", "pv_lump"),
            "unlisted": (),
            "cue": "Rearrange FV = PV × (1 + r)^n to solve r = (FV / PV)^(1/n) - 1, then report as a percentage.",
            "alternatives": alts,
            "tvm_walkthrough": {
                "plot": f"Lump sum HK${pv} at t=0 grows to HK${fv} at t={n}.",
                "pin_tick": 0,
                "pin_note": f"Growth factor FV / PV = {quant.money(ratio)} spans {n} annual periods.",
                "subtotal": quant.money(ratio),
                "hop": n,
                "hop_note": f"Take the {n}-th root and subtract 1: ({fv} / {pv})^(1/{n}) - 1 = {ans}%.",
                "target": n,
                "timeline_spec": None,
            },
        }

    # variant == "periods"
    pv = D(1500 + 500 * (k % 8))
    rates = (D("0.04"), D("0.05"), D("0.06"), D("0.07"), D("0.08"), D("0.09"))
    rate = rates[k % len(rates)]
    mult = (D(125 + 10 * (k % 5)) / 100) if short else (D(140 + 15 * (k % 8)) / 100)
    fv = ((pv * mult) / 50).quantize(D("1"), rounding=ROUND_HALF_UP) * 50
    ratio = fv / pv
    n_val = ratio.ln() / (1 + rate).ln()
    # Independent cross-check: base-10 logs + reconstruct FV = PV * exp(n * ln(1 + r)).
    n_log10 = ratio.log10() / (1 + rate).log10()
    fv_check = pv * (n_val * (1 + rate).ln()).exp()
    if quant.money(n_val) != quant.money(n_log10) or quant.money(fv_check) != quant.money(fv):
        raise ArithmeticError("Chapter 2 solve-for-periods cross-check failed.")
    ans = quant.money(n_val)
    alts = {}
    quant.add_alt(alts, ans, "tvm_simple_instead_of_compound", (ratio - 1) / rate)
    quant.add_alt(alts, ans, "tvm_reverse_hop", (pv / fv).ln() / (1 + rate).ln())
    quant.add_alt(alts, ans, "tvm_hop_one_extra", n_val + 1)
    quant.add_alt(alts, ans, "tvm_hop_one_short", n_val - 1)
    rate_s = scenarios._rate_pct(rate)
    stems = (
        f"You invest HK${pv} today at an effective annual rate of {rate_s}%. "
        f"How many years will it take for the balance to reach HK${fv}?",
        f"A savings reserve starts at HK${pv} today and earns an effective annual rate of {rate_s}%. "
        f"In how many years will it grow to HK${fv}?",
        f"How many years does a lump sum of HK${pv} need to reach HK${fv} "
        f"if it earns an effective annual rate of {rate_s}%?",
        f"An endowment places HK${pv} today into an account yielding an effective annual rate of {rate_s}%. "
        f"Find the number of years needed to accumulate HK${fv}.",
    )
    q_text = f"{stems[k % len(stems)]} {YEARS_TAIL}"
    return {
        "topic_id": "ch02_lump_sum_4vars",
        "drill": "calc",
        "question": q_text,
        "unit": "years",
        "answer": ans,
        "formula_keys": ("fv_lump", "pv_lump"),
        "unlisted": (),
        "cue": "Solve FV = PV × (1 + r)^n with logarithms: n = ln(FV / PV) / ln(1 + r).",
        "alternatives": alts,
        "tvm_walkthrough": {
            "plot": f"Lump sum HK${pv} at t=0 growing at {rate_s}% per year to HK${fv}.",
            "pin_tick": 0,
            "pin_note": f"Target multiple FV / PV = {quant.money(ratio)}.",
            "subtotal": quant.money(ratio),
            "hop": ans,
            "hop_note": f"Solve n = ln({fv} / {pv}) / ln({1 + rate}) = {ans} years.",
            "target": ans,
            "timeline_spec": None,
        },
    }


def _ch04_apr_ear_item(visit, short=False):
    """Chapter 4 APR/EAR conversion, periodic rate, and intra-year compounded TVM."""
    _check_visit(visit)
    j = visit - 1
    variant = ("apr_to_ear", "periodic_rate", "intrayear_tvm")[j % 3]
    k = j // 3

    if variant == "apr_to_ear":
        freqs = (
            (12, "monthly", "month"),
            (4, "quarterly", "quarter"),
            (2, "semi-annually", "half-year"),
        )
        m, freq_word, _ = freqs[k % len(freqs)]
        aprs = (D("0.075"), D("0.08"), D("0.09"), D("0.10"), D("0.12"), D("0.072"), D("0.084"))
        apr = aprs[k % len(aprs)]
        r_p = apr / D(m)
        ear = (1 + r_p) ** m - 1
        # Independent cross-check: iterative compounding of HK$1 over m sub-periods.
        acc = D(1)
        for _ in range(m):
            acc *= (1 + r_p)
        ear_check = acc - 1
        if quant.pct_str(ear) != quant.pct_str(ear_check):
            raise ArithmeticError("Chapter 4 APR->EAR cross-check failed.")
        ans = quant.pct_str(ear)
        alts = {}
        quant.add_alt(alts, ans, "rate_apr_not_ear", apr * 100)
        quant.add_alt(alts, ans, "rate_decimal_instead_of_percent", ear)
        quant.add_alt(alts, ans, "tvm_hop_one_short", ((1 + r_p) ** (m - 1) - 1) * 100)
        quant.add_alt(alts, ans, "tvm_hop_one_extra", ((1 + r_p) ** (m + 1) - 1) * 100)
        apr_s = scenarios._rate_pct(apr)
        stems = (
            f"A bank advertises a savings account with a quoted APR of {apr_s}% compounded {freq_word}. "
            f"What is the effective annual rate (EAR)?",
            f"A credit facility charges a nominal annual rate (APR) of {apr_s}% with interest compounded {freq_word}. "
            f"Find the corresponding effective annual rate (EAR).",
            f"A fixed-income note quotes an APR of {apr_s}%, compounded {freq_word}. "
            f"Calculate its effective annual rate (EAR).",
        )
        q_text = f"{stems[(k // 3) % len(stems)]} {PCT_TAIL}"
        return {
            "topic_id": "ch04_apr_ear_compounding",
            "drill": "calc",
            "question": q_text,
            "unit": "%",
            "answer": ans,
            "formula_keys": ("periodic_rate", "ear"),
            "unlisted": (),
            "cue": "Divide APR by m to get the periodic rate, then compound m times: EAR = (1 + APR / m)^m - 1.",
            "alternatives": alts,
            "tvm_walkthrough": None,
        }

    if variant == "periodic_rate":
        freqs = (
            (4, "quarterly", "quarterly"),
            (12, "monthly", "monthly"),
            (2, "semi-annually", "semi-annual"),
        )
        m, freq_word, period_adj = freqs[k % len(freqs)]
        from_ear = (k % 2 == 0)
        sub_k = k // 2
        if from_ear:
            ears = (D("0.06"), D("0.08"), D("0.09"), D("0.10"), D("0.12"), D("0.075"), D("0.11"))
            ear = ears[sub_k % len(ears)]
            r_p = ((1 + ear).ln() / D(m)).exp() - 1
            # Independent cross-check: fractional power + compound back to EAR.
            r_p_pow = (1 + ear) ** (D(1) / D(m)) - 1
            ear_back = (1 + r_p) ** m - 1
            if quant.pct_str(r_p) != quant.pct_str(r_p_pow) or quant.pct_str(ear_back) != quant.pct_str(ear):
                raise ArithmeticError("Chapter 4 periodic-rate-from-EAR cross-check failed.")
            ans = quant.pct_str(r_p)
            alts = {}
            quant.add_alt(alts, ans, "rate_ear_linear_div", (ear / D(m)) * 100)
            quant.add_alt(alts, ans, "rate_apr_not_ear", ear * 100)
            quant.add_alt(alts, ans, "rate_decimal_instead_of_percent", r_p)
            ear_s = scenarios._rate_pct(ear)
            q_text = (
                f"An investment earns an effective annual rate (EAR) of {ear_s}%. "
                f"What is the equivalent {period_adj} periodic interest rate ({m} compounding periods per year)? "
                f"{PCT_TAIL}"
            )
            return {
                "topic_id": "ch04_apr_ear_compounding",
                "drill": "calc",
                "question": q_text,
                "unit": "%",
                "answer": ans,
                "formula_keys": ("ear", "periodic_rate"),
                "unlisted": (),
                "cue": "Invert EAR = (1 + r_p)^m via r_p = (1 + EAR)^(1/m) - 1 rather than dividing EAR by m.",
                "alternatives": alts,
                "tvm_walkthrough": None,
            }

        aprs = (D("0.072"), D("0.084"), D("0.09"), D("0.096"), D("0.105"), D("0.114"), D("0.066"))
        apr = aprs[sub_k % len(aprs)]
        r_p = apr / D(m)
        # Independent cross-check: multiply back by m to recover APR.
        apr_back = r_p * D(m)
        if quant.pct_str(apr_back) != quant.pct_str(apr):
            raise ArithmeticError("Chapter 4 periodic-rate-from-APR cross-check failed.")
        ans = quant.pct_str(r_p)
        alts = {}
        quant.add_alt(alts, ans, "rate_apr_not_ear", ((1 + r_p) ** m - 1) * 100)
        quant.add_alt(alts, ans, "rate_apr_not_ear", apr * 100)
        quant.add_alt(alts, ans, "rate_decimal_instead_of_percent", r_p)
        quant.add_alt(alts, ans, "rate_ear_linear_div", (((1 + apr).ln() / D(m)).exp() - 1) * 100)
        apr_s = scenarios._rate_pct(apr)
        q_text = (
            f"A loan quotes a nominal annual rate (APR) of {apr_s}% compounded {freq_word}. "
            f"What is the {period_adj} periodic interest rate? {PCT_TAIL}"
        )
        return {
            "topic_id": "ch04_apr_ear_compounding",
            "drill": "calc",
            "question": q_text,
            "unit": "%",
            "answer": ans,
            "formula_keys": ("periodic_rate",),
            "unlisted": (),
            "cue": "From a quoted APR compounded m times per year, divide directly: r_p = APR / m.",
            "alternatives": alts,
            "tvm_walkthrough": None,
        }

    # variant == "intrayear_tvm": alternate between intra-year lump-sum FV and intra-year deposits stream
    sub_k = k // 2
    if k % 2 == 0:
        # Intra-year compounded lump-sum FV using periodic rate APR/m and m*years periods.
        freqs = (
            (4, "quarterly", "quarter"),
            (2, "semi-annually", "half-year"),
            (12, "monthly", "month"),
        )
        m, freq_word, _ = freqs[sub_k % len(freqs)]
        pv = D(2000 + 400 * (sub_k % 8))
        aprs = (D("0.08"), D("0.06"), D("0.09"), D("0.12"), D("0.10"))
        apr = aprs[sub_k % len(aprs)]
        years = 2 if short else (2 + (sub_k % 3))
        total_periods = m * years
        r_p = apr / D(m)
        ear = (1 + r_p) ** m - 1
        fv = pv * ((1 + r_p) ** total_periods)
        # Independent cross-check: EAR annual compounding + iterative period-by-period compounding.
        fv_ear = pv * ((1 + ear) ** years)
        acc = pv
        for _ in range(total_periods):
            acc *= (1 + r_p)
        if quant.money(fv) != quant.money(fv_ear) or quant.money(fv) != quant.money(acc):
            raise ArithmeticError("Chapter 4 intra-year lump-sum cross-check failed.")
        ans = quant.money(fv)
        alts = {}
        quant.add_alt(alts, ans, "rate_apr_not_ear", pv * ((1 + apr) ** years))
        quant.add_alt(alts, ans, "tvm_at_subtotal", pv * ((1 + r_p) ** years))
        quant.add_alt(alts, ans, "tvm_at_subtotal", pv)
        quant.add_alt(alts, ans, "tvm_reverse_hop", pv / ((1 + r_p) ** total_periods))
        quant.add_alt(alts, ans, "tvm_simple_instead_of_compound", pv * (1 + apr * years))
        quant.add_alt(alts, ans, "tvm_hop_one_extra", pv * ((1 + r_p) ** (total_periods + 1)))
        quant.add_alt(alts, ans, "tvm_hop_one_short", pv * ((1 + r_p) ** (total_periods - 1)))
        apr_s = scenarios._rate_pct(apr)
        rp_s = quant.pct_str(r_p)
        q_text = (
            f"You deposit HK${pv} today into an account quoting an APR of {apr_s}% compounded {freq_word}. "
            f"What will the account balance be after {_years_label(years)}? {HKD_TAIL}"
        )
        hop_label = f"× (1 + {rp_s}%)^({total_periods})"
        return {
            "topic_id": "ch04_apr_ear_compounding",
            "drill": "calc",
            "question": q_text,
            "unit": "HKD",
            "answer": ans,
            "formula_keys": ("periodic_rate", "ear", "fv_lump"),
            "unlisted": (),
            "cue": "Match rate and period units: use r_p = APR / m for m × years periods (or EAR for years).",
            "alternatives": alts,
            "tvm_walkthrough": {
                "plot": f"Single deposit of HK${pv} at year 0 over {years} years ({total_periods} {freq_word} periods).",
                "pin_tick": 0,
                "pin_note": f"Principal HK${quant.money(pv)} starts at year 0; periodic rate r_p = {rp_s}%.",
                "subtotal": quant.money(pv),
                "hop": total_periods,
                "hop_note": (
                    f"Compound {total_periods} periods at r_p = {rp_s}% "
                    f"(equivalently {years} years at EAR = {quant.pct_str(ear)}%): → HK${ans}."
                ),
                "target": years,
                "timeline_spec": {
                    "title": "GE2260 · Intra-year compounding timeline (years)",
                    "unit": "HKD",
                    "payments": [(0, str(pv))],
                    "pin": (0, f"Pin · {quant.money(pv)}"),
                    "target": years,
                    "hop_label": hop_label,
                    "plot_text": f"HK${pv} at year 0, compounded {freq_word} for {years} years ({total_periods} periods).",
                    "pin_text": f"HK${quant.money(pv)} pinned at year 0.",
                    "hop_text": f"{hop_label} → HK${ans} at year {years}.",
                },
            },
        }

    # Intra-year equal deposits stream with post-deposit holding period (exact Pin -> Hop).
    if sub_k % 2 == 0:
        m, freq_word, unit_sg, unit_pl = 4, "quarterly", "quarter", "quarters"
    else:
        m, freq_word, unit_sg, unit_pl = 2, "semi-annually", "6-month period", "6-month periods"
    p = D(500 + 150 * (sub_k % 7))
    aprs = (D("0.08"), D("0.06"), D("0.10"), D("0.12"))
    apr = aprs[sub_k % len(aprs)]
    n = 3 if short else 4
    wait_p = 1 if short else 2
    target = n + wait_p
    r_p = apr / D(m)
    subtotal = p * (((1 + r_p) ** n - 1) / r_p)
    total = subtotal * ((1 + r_p) ** wait_p)
    # Independent cash-flow sum cross-check via finance.stream.
    check = finance.stream(p, r_p, n, first=1, target=target)
    if quant.money(check) != quant.money(total):
        raise ArithmeticError("Chapter 4 intra-year deposits cash-flow cross-check failed.")
    ans = quant.money(total)
    alts = {}
    quant.add_alt(alts, ans, "tvm_at_subtotal", subtotal)
    quant.add_alt(alts, ans, "tvm_reverse_hop", subtotal / ((1 + r_p) ** wait_p))
    quant.add_alt(alts, ans, "rate_apr_not_ear", finance.stream(p, apr, n, first=1, target=target))
    quant.add_alt(alts, ans, "tvm_hop_one_extra", subtotal * ((1 + r_p) ** (wait_p + 1)))
    if wait_p >= 2:
        quant.add_alt(alts, ans, "tvm_hop_one_short", subtotal * ((1 + r_p) ** (wait_p - 1)))
    quant.add_alt(alts, ans, "tvm_one_payment_extra", finance.stream(p, r_p, n + 1, first=1, target=target))
    quant.add_alt(alts, ans, "tvm_one_payment_missing", finance.stream(p, r_p, n - 1, first=1, target=target))
    apr_s = scenarios._rate_pct(apr)
    rp_s = scenarios._rate_pct(r_p)
    wait_word = unit_sg if wait_p == 1 else unit_pl
    if m == 4:
        q_text = (
            f"You deposit HK${p} at the end of each quarter for {n} quarters (quarters 1 through {n}) "
            f"into an account quoting an APR of {apr_s}% compounded quarterly, then leave the balance "
            f"untouched for {wait_p} more {wait_word}. What is the balance at quarter {target}? {HKD_TAIL}"
        )
    else:
        q_text = (
            f"You deposit HK${p} at the end of each 6-month period for {n} deposits (periods 1 through {n}) "
            f"into an account quoting an APR of {apr_s}% compounded semi-annually, then leave the balance "
            f"untouched for {wait_p} more {wait_word}. What is the balance at period {target}? {HKD_TAIL}"
        )
    hop_label = f"× {1 + r_p} ^ ({wait_p})"
    return {
        "topic_id": "ch04_apr_ear_compounding",
        "drill": "calc",
        "question": q_text,
        "unit": "HKD",
        "answer": ans,
        "formula_keys": ("periodic_rate", "fv_lump"),
        "unlisted": (),
        "cue": "Use the periodic rate r_p = APR / m, pin the stream at the last deposit, then hop to the target period.",
        "alternatives": alts,
        "tvm_walkthrough": {
            "plot": f"{n} deposits of HK${p} at periods 1 through {n} at periodic rate {rp_s}% ({freq_word}).",
            "pin_tick": n,
            "pin_note": f"Accumulated value of the {n} deposits lands at period t={n}: HK${quant.money(subtotal)}.",
            "subtotal": quant.money(subtotal),
            "hop": wait_p,
            "hop_note": f"Compound {wait_p} more period(s) from t={n} to t={target}: × {1 + r_p}^{wait_p}.",
            "target": target,
            "timeline_spec": {
                "title": f"GE2260 · Intra-year deposits ({freq_word})",
                "unit": "HKD",
                "payments": [(t, str(p)) for t in range(1, n + 1)],
                "pin": (n, f"Pin · {quant.money(subtotal)}"),
                "target": target,
                "hop_label": hop_label,
                "plot_text": f"{n} deposits of HK${p} at t=1..{n} (periodic rate {rp_s}%).",
                "pin_text": f"HK${quant.money(subtotal)} pinned at t={n}.",
                "hop_text": f"{hop_label} → HK${ans} at t={target}.",
            },
        },
    }


def _ch04_consumer_loans_item(visit, short=False):
    """Chapter 4 consumer loans: discount loan effective rate and add-on instalment APR."""
    _check_visit(visit)
    j = visit - 1
    variant = ("discount_loan", "addon_apr")[j % 2]
    k = j // 2

    if variant == "discount_loan":
        face = D(5000 + 1000 * (k % 10))
        stated_rates = (
            D("0.06"), D("0.07"), D("0.08"), D("0.09"), D("0.10"),
            D("0.11"), D("0.12"), D("0.075"), D("0.085"),
        )
        r_stated = stated_rates[k % len(stated_rates)]
        interest = face * r_stated
        proceeds = face - interest
        eff = interest / proceeds
        # Independent cross-check: algebraic form r / (1 - r) + repayment check.
        eff_alt = r_stated / (1 - r_stated)
        repay_check = proceeds * (1 + eff)
        if quant.pct_str(eff) != quant.pct_str(eff_alt) or quant.money(repay_check) != quant.money(face):
            raise ArithmeticError("Chapter 4 discount-loan cross-check failed.")
        ans = quant.pct_str(eff)
        alts = {}
        quant.add_alt(alts, ans, "loan_simple_not_discount", r_stated * 100)
        quant.add_alt(alts, ans, "rate_decimal_instead_of_percent", eff)
        stated_s = scenarios._rate_pct(r_stated)
        int_s = _fmt_num(interest)
        stems = (
            f"A finance company offers a 1-year discount loan with a face value of HK${face} and a stated "
            f"interest rate of {stated_s}%, with interest deducted upfront from the loan proceeds. "
            f"What is the effective interest rate on this loan?",
            f"A 1-year discount loan has a face value of HK${face}. The lender deducts HK${int_s} of interest "
            f"upfront so you receive the remaining net proceeds today and repay HK${face} in one year. "
            f"What is the effective interest rate?",
            f"You borrow under a 1-year single-payment discount loan of HK${face} at a stated rate of {stated_s}% "
            f"deducted in advance. Compared with a simple-interest loan, what effective annual interest rate do you actually pay?",
            f"A borrower signs a 1-year discount note with a HK${face} face value, from which HK${int_s} of "
            f"interest is withheld immediately. Find the effective interest rate on the net funds received.",
        )
        q_text = f"{stems[k % len(stems)]} {PCT_TAIL}"
        return {
            "topic_id": "ch04_consumer_loans",
            "drill": "calc",
            "question": q_text,
            "unit": "%",
            "answer": ans,
            "formula_keys": ("discount_loan", "simple_interest"),
            "unlisted": (),
            "cue": "On a discount loan, divide interest by net proceeds received (F - I), not by face value F.",
            "alternatives": alts,
            "tvm_walkthrough": None,
        }

    # variant == "addon_apr"
    principal = D(6000 + 2000 * (k % 8))
    m, freq_word = (12, "monthly") if (k % 2 == 0) else (4, "quarterly")
    years = 1 if short else (1 + (k % 3))
    total_payments = m * years
    addon_rates = (D("0.06"), D("0.07"), D("0.08"), D("0.09"), D("0.10"), D("0.12"))
    r_addon = addon_rates[k % len(addon_rates)]
    total_interest = principal * r_addon * D(years)
    apr = (D(2) * D(m) * total_interest) / (principal * D(total_payments + 1))
    # Independent algebraic cross-check: 2 * N * r_addon / (N + 1).
    apr_alt = (D(2) * D(total_payments) * r_addon) / D(total_payments + 1)
    if quant.pct_str(apr) != quant.pct_str(apr_alt):
        raise ArithmeticError("Chapter 4 add-on APR cross-check failed.")
    ans = quant.pct_str(apr)
    alts = {}
    quant.add_alt(
        alts, ans, "loan_wrong_addon_denom",
        (D(2) * D(m) * total_interest) / (principal * D(total_payments)) * 100,
    )
    quant.add_alt(alts, ans, "rate_decimal_instead_of_percent", apr)
    quant.add_alt(alts, ans, "rate_apr_not_ear", r_addon * 100)
    stated_s = scenarios._rate_pct(r_addon)
    int_s = _fmt_num(total_interest)
    yrs_s = _years_label(years)
    stems = (
        f"A retailer finances a HK${principal} purchase with a {years}-year add-on instalment loan at a stated "
        f"add-on rate of {stated_s}% per year, repaid in {total_payments} equal {freq_word} instalments. "
        f"Using the approximate add-on APR formula, what is the loan's APR?",
        f"A borrower takes a HK${principal} add-on instalment loan for {yrs_s} with total add-on interest of "
        f"HK${int_s}, repaid in {total_payments} equal {freq_word} payments. Find the approximate APR.",
        f"A consumer borrows HK${principal} for {yrs_s} under an add-on interest plan quoting {stated_s}% "
        f"per year, with {total_payments} equal {freq_word} repayments. Estimate the approximate APR.",
        f"An appliance loan of HK${principal} adds HK${int_s} of total interest and requires {total_payments} "
        f"equal {freq_word} instalments over {yrs_s}. Calculate the approximate APR.",
    )
    q_text = f"{stems[k % len(stems)]} {PCT_TAIL}"
    return {
        "topic_id": "ch04_consumer_loans",
        "drill": "calc",
        "question": q_text,
        "unit": "%",
        "answer": ans,
        "formula_keys": ("addon_apr", "simple_interest"),
        "unlisted": (),
        "cue": "Use approximate add-on APR = (2 × m × I) / (P × (N + 1)), with (N + 1) in the denominator.",
        "alternatives": alts,
        "tvm_walkthrough": None,
    }


def _ch04_fisher_item(visit, short=False):
    """Chapter 4 exact Fisher real rate and multi-year inflation-adjusted real-vs-nominal PV."""
    _check_visit(visit)
    j = visit - 1
    variant = ("fisher_rate", "real_vs_nominal_pv")[j % 2]
    k = j // 2

    if variant == "fisher_rate":
        nom_choices = (
            D("0.08"), D("0.09"), D("0.10"), D("0.11"),
            D("0.12"), D("0.085"), D("0.095"), D("0.105"),
        )
        inf_choices = (D("0.03"), D("0.04"), D("0.025"), D("0.035"), D("0.045"), D("0.05"))
        r_nom = nom_choices[k % len(nom_choices)]
        h = inf_choices[(k + (k // len(nom_choices))) % len(inf_choices)]
        r_real = (1 + r_nom) / (1 + h) - 1
        # Independent cross-check: (r_nom - h)/(1 + h) + recover r_nom = (1 + r_real)(1 + h) - 1.
        r_real_alt = (r_nom - h) / (1 + h)
        r_nom_back = (1 + r_real) * (1 + h) - 1
        if quant.pct_str(r_real) != quant.pct_str(r_real_alt) or quant.pct_str(r_nom_back) != quant.pct_str(r_nom):
            raise ArithmeticError("Chapter 4 exact Fisher rate cross-check failed.")
        ans = quant.pct_str(r_real)
        alts = {}
        quant.add_alt(alts, ans, "rate_linear_fisher", (r_nom - h) * 100)
        quant.add_alt(alts, ans, "rate_decimal_instead_of_percent", r_real)
        quant.add_alt(alts, ans, "tvm_reverse_hop", ((1 + h) / (1 + r_nom) - 1) * 100)
        nom_s = scenarios._rate_pct(r_nom)
        inf_s = scenarios._rate_pct(h)
        stems = (
            f"A Hong Kong bond yields a nominal return of {nom_s}% per year while annual inflation is {inf_s}%. "
            f"Using the exact Fisher relation, what is the real annual rate of return?",
            f"An investment earns a nominal annual rate of {nom_s}% when expected inflation is {inf_s}% per year. "
            f"Calculate the exact real rate of return.",
            f"If a savings portfolio delivers a nominal return of {nom_s}% over a year in which consumer prices "
            f"rise by {inf_s}%, what is the exact real rate of return?",
            f"Suppose the nominal interest rate is {nom_s}% per year and annual inflation is {inf_s}%. "
            f"Find the exact real interest rate.",
        )
        q_text = f"{stems[k % len(stems)]} {PCT_TAIL}"
        return {
            "topic_id": "ch04_nominal_real_fisher",
            "drill": "calc",
            "question": q_text,
            "unit": "%",
            "answer": ans,
            "formula_keys": ("fisher",),
            "unlisted": (),
            "cue": "Use the exact Fisher formula r_real = (1 + r_nom) / (1 + h) - 1, not the linear approximation r_nom - h.",
            "alternatives": alts,
            "tvm_walkthrough": None,
        }

    # variant == "real_vs_nominal_pv"
    c_real = D(5000 + 1500 * (k % 8))
    nom_choices = (D("0.08"), D("0.09"), D("0.10"), D("0.11"), D("0.12"), D("0.085"))
    inf_choices = (D("0.03"), D("0.035"), D("0.04"), D("0.025"), D("0.045"))
    r_nom = nom_choices[k % len(nom_choices)]
    h = inf_choices[k % len(inf_choices)]
    n = (3 + (k % 3)) if short else (4 + (k % 5))
    cf_nom = c_real * ((1 + h) ** n)
    pv_nom = cf_nom / ((1 + r_nom) ** n)
    # Independent cross-check: discount today's real cash flow at the exact Fisher real rate.
    r_real = (1 + r_nom) / (1 + h) - 1
    pv_real = c_real / ((1 + r_real) ** n)
    if quant.money(pv_nom) != quant.money(pv_real):
        raise ArithmeticError("Chapter 4 real-vs-nominal PV cross-check failed.")
    ans = quant.money(pv_nom)
    alts = {}
    quant.add_alt(alts, ans, "rate_linear_fisher", c_real / ((1 + (r_nom - h)) ** n))
    quant.add_alt(alts, ans, "tvm_at_subtotal", cf_nom)
    quant.add_alt(alts, ans, "tvm_reverse_hop", cf_nom * ((1 + r_nom) ** n))
    quant.add_alt(alts, ans, "tvm_reverse_hop", c_real * ((1 + r_real) ** n))
    quant.add_alt(alts, ans, "tvm_hop_one_extra", cf_nom / ((1 + r_nom) ** (n + 1)))
    quant.add_alt(alts, ans, "tvm_hop_one_extra", c_real / ((1 + r_real) ** (n + 1)))
    quant.add_alt(alts, ans, "tvm_hop_one_short", cf_nom / ((1 + r_nom) ** (n - 1)))
    quant.add_alt(alts, ans, "tvm_hop_one_short", c_real / ((1 + r_real) ** (n - 1)))
    nom_s = scenarios._rate_pct(r_nom)
    inf_s = scenarios._rate_pct(h)
    stems = (
        f"A lab upgrade costs HK${c_real} in today's dollars and is expected to grow with annual inflation of {inf_s}% "
        f"until it is paid as a single lump sum {n} years from today. If your investment account earns a nominal "
        f"annual rate of {nom_s}%, how much must you set aside today to cover the future cost?",
        f"An overseas course currently costs HK${c_real} in today's purchasing power and rises at the annual inflation "
        f"rate of {inf_s}%. You must pay the single inflated bill at the end of year {n}. At a nominal effective annual "
        f"rate of {nom_s}%, what lump sum deposited today will fund it?",
        f"A replacement machine priced at HK${c_real} today will increase in price at {inf_s}% inflation per year "
        f"until purchase at year {n}. Given a nominal annual discount rate of {nom_s}%, what is that future outlay worth today?",
        f"A family plans a single relocation expense valued at HK${c_real} in today's dollars, occurring {n} years "
        f"from now, with annual inflation of {inf_s}%. If funds earn a nominal annual rate of {nom_s}%, how much must be invested today?",
    )
    q_text = f"{stems[k % len(stems)]} {HKD_TAIL}"
    cf_nom_s = quant.money(cf_nom)
    r_real_s = quant.pct_str(r_real)
    hop_label = f"× {1 + r_nom} ^ (-{n})"
    return {
        "topic_id": "ch04_nominal_real_fisher",
        "drill": "calc",
        "question": q_text,
        "unit": "HKD",
        "answer": ans,
        "formula_keys": ("fisher", "fv_lump", "pv_lump"),
        "unlisted": (),
        "cue": "Keep units consistent: inflate today's cost at h to t=n and discount at r_nom, or discount today's real cost at the exact Fisher real rate.",
        "alternatives": alts,
        "tvm_walkthrough": {
            "plot": f"Real cost HK${c_real} inflated at {inf_s}% for {n} years gives nominal HK${cf_nom_s} at t={n}.",
            "pin_tick": n,
            "pin_note": f"Nominal future cash flow at t={n} is HK${cf_nom_s} (equivalently real HK${c_real} discounted at real rate {r_real_s}%).",
            "subtotal": cf_nom_s,
            "hop": -n,
            "hop_note": f"Discount {n} period(s) from t={n} to t=0 at nominal rate {nom_s}%: × {1 + r_nom}^(-{n}).",
            "target": 0,
            "timeline_spec": {
                "title": "GE2260 · Inflation-adjusted PV timeline",
                "unit": "HKD",
                "payments": [(n, cf_nom_s)],
                "pin": (n, f"Pin · {cf_nom_s}"),
                "target": 0,
                "hop_label": hop_label,
                "plot_text": f"Nominal cost HK${cf_nom_s} at t={n} (HK${c_real} grown {n} yrs at {inf_s}%).",
                "pin_text": f"HK${cf_nom_s} pinned at t={n}.",
                "hop_text": f"{hop_label} → HK${ans} at t=0 (matches real PV at {r_real_s}%).",
            },
        },
    }


def _ch04_risk_free_premiums_item(visit, short=False):
    """Chapter 4 nominal interest rate decomposition r = r* + IP + DP + MP."""
    _check_visit(visit)
    j = visit - 1
    variant = ("find_nominal", "solve_missing")[j % 2]
    k = j // 2

    r_star_pool = (D("0.0150"), D("0.0175"), D("0.0200"), D("0.0225"), D("0.0250"))
    ip_pool = (D("0.0210"), D("0.0240"), D("0.0275"), D("0.0300"), D("0.0320"), D("0.0260"))
    dp_pool = (D("0.0085"), D("0.0110"), D("0.0145"), D("0.0180"), D("0.0215"))
    mp_pool = (D("0.0040"), D("0.0065"), D("0.0090"), D("0.0120"), D("0.0155"))

    r_star = r_star_pool[k % len(r_star_pool)]
    ip = ip_pool[(k + 1) % len(ip_pool)]
    dp = dp_pool[(k + 2) % len(dp_pool)]
    mp = mp_pool[(k + 3) % len(mp_pool)]
    r_nom = r_star + ip + dp + mp

    rs_s = scenarios._rate_pct(r_star)
    ip_s = scenarios._rate_pct(ip)
    dp_s = scenarios._rate_pct(dp)
    mp_s = scenarios._rate_pct(mp)
    nom_s = scenarios._rate_pct(r_nom)

    if variant == "find_nominal":
        # Independent cross-check: sum of parts equals r_nom and subtracting 3 parts recovers MP.
        check_sum = sum((r_star, ip, dp, mp), D(0))
        if quant.pct_str(check_sum) != quant.pct_str(r_nom) or (r_nom - r_star - ip - dp) != mp:
            raise ArithmeticError("Chapter 4 nominal rate decomposition cross-check failed.")
        ans = quant.pct_str(r_nom)
        alts = {}
        quant.add_alt(alts, ans, "rate_decimal_instead_of_percent", r_nom)
        quant.add_alt(alts, ans, "rate_missing_premium", (r_star + ip) * 100)
        quant.add_alt(alts, ans, "rate_missing_premium", (r_star + ip + dp) * 100)
        quant.add_alt(alts, ans, "rate_missing_premium", (r_star + ip + mp) * 100)
        stems = (
            f"A corporate bond has a real risk-free rate of {rs_s}%, an inflation premium of {ip_s}%, "
            f"a default risk premium of {dp_s}%, and a maturity risk premium of {mp_s}%. "
            f"Using the additive nominal interest rate decomposition, what is the bond's nominal interest rate?",
            f"Given a real risk-free rate (r*) of {rs_s}%, expected inflation premium (IP) of {ip_s}%, "
            f"default risk premium (DP) of {dp_s}%, and maturity risk premium (MP) of {mp_s}%, "
            f"calculate the nominal interest rate.",
            f"An issuer's long-term note reflects a real risk-free rate of {rs_s}%, an inflation premium of {ip_s}%, "
            f"a default premium of {dp_s}%, and a maturity premium of {mp_s}%. Find the nominal annual interest rate.",
        )
        q_text = f"{stems[k % len(stems)]} {PCT_TAIL}"
        return {
            "topic_id": "ch04_risk_free_premiums",
            "drill": "calc",
            "question": q_text,
            "unit": "%",
            "answer": ans,
            "formula_keys": ("risk_free",),
            "unlisted": (),
            "cue": "Add all components in the nominal rate decomposition: r = r* + IP + DP + MP.",
            "alternatives": alts,
            "tvm_walkthrough": None,
        }

    # variant == "solve_missing": isolate one of DP, MP, IP, or r*
    slot = k % 4
    if slot == 0:
        missing, known = dp, (r_star, ip, mp)
        stem = (
            f"A corporate bond carries a nominal interest rate of {nom_s}%. If the real risk-free rate is {rs_s}%, "
            f"the inflation premium is {ip_s}%, and the maturity risk premium is {mp_s}%, "
            f"what is the bond's default risk premium?"
        )
    elif slot == 1:
        missing, known = mp, (r_star, ip, dp)
        stem = (
            f"A long-term bond yields a nominal rate of {nom_s}%. Given a real risk-free rate of {rs_s}%, "
            f"an inflation premium of {ip_s}%, and a default risk premium of {dp_s}%, "
            f"find the maturity risk premium."
        )
    elif slot == 2:
        missing, known = ip, (r_star, dp, mp)
        stem = (
            f"A corporate note has a nominal interest rate of {nom_s}%, a real risk-free rate of {rs_s}%, "
            f"a default risk premium of {dp_s}%, and a maturity risk premium of {mp_s}%. "
            f"What is the implied inflation premium?"
        )
    else:
        missing, known = r_star, (ip, dp, mp)
        stem = (
            f"A bond's nominal yield is {nom_s}%, composed of an inflation premium of {ip_s}%, "
            f"a default risk premium of {dp_s}%, a maturity risk premium of {mp_s}%, and the real risk-free rate. "
            f"What is the real risk-free rate?"
        )
    known_sum = sum(known, D(0))
    solved = r_nom - known_sum
    # Independent cross-check: adding solved component back to known terms reproduces r_nom.
    if solved <= 0 or quant.pct_str(solved) != quant.pct_str(missing) or (solved + known_sum) != r_nom:
        raise ArithmeticError("Chapter 4 missing-premium cross-check failed.")
    ans = quant.pct_str(solved)
    alts = {}
    quant.add_alt(alts, ans, "rate_decimal_instead_of_percent", solved)
    quant.add_alt(alts, ans, "rate_sign_error", (r_nom + known_sum) * 100)
    for term in known:
        quant.add_alt(alts, ans, "rate_missing_premium", (r_nom - (known_sum - term)) * 100)
    q_text = f"{stem} {PCT_TAIL}"
    return {
        "topic_id": "ch04_risk_free_premiums",
        "drill": "calc",
        "question": q_text,
        "unit": "%",
        "answer": ans,
        "formula_keys": ("risk_free",),
        "unlisted": (),
        "cue": "Start from r = r* + IP + DP + MP and subtract the three known components from the nominal rate.",
        "alternatives": alts,
        "tvm_walkthrough": None,
    }


GENERATORS = {
    "ch02_lump_sum_4vars": _ch02_lump_sum_item,
    "ch04_apr_ear_compounding": _ch04_apr_ear_item,
    "ch04_consumer_loans": _ch04_consumer_loans_item,
    "ch04_nominal_real_fisher": _ch04_fisher_item,
    "ch04_risk_free_premiums": _ch04_risk_free_premiums_item,
}

# Import after OBS_CATALOGUE and GENERATORS are bound so both import orders
# (`import quant` or `import quant_tvm; import quant`) register cleanly.
import quant
