"""Chapters 5, 8 & 9 non-TVM calculation drills for Plan v3.

Covers margin trading (Ch 5), returns/averages, historical volatility & normal
empirical rule, scenario probability distributions, two-asset portfolios (Ch 8),
and real exchange rates (Ch 9).

Uses only Python standard-library Decimal arithmetic (ROUND_HALF_UP to 2 d.p.)
with independent mathematical cross-checks that raise ArithmeticError on any
mismatch. Automatically registered by quant.py at import time.
"""
from decimal import Decimal as D, ROUND_HALF_UP

import scenarios

PCT_TAIL = "Give the rate as a percentage to two decimals (e.g. 6.14 for 6.14%)."
HKD_TAIL = "Give the amount in HKD to two decimals."
FX_TAIL = "Give the real exchange rate to two decimals."

EPS = D("1e-12")

# Extra targeted observation codes merged into quant.OBS_CATALOGUE
# (existing quant.OBS_CATALOGUE codes are always preferred where applicable).
OBS_CATALOGUE = {
    "margin_used_equity_not_loan": (
        "MARGIN.CALL.EQUITY_VS_LOAN",
        "The price matched using initial equity per share instead of the borrowed loan per share.",
        "Which amount stays fixed as the share price moves: the broker loan or your equity?",
    ),
    "ret_omitted_dividend": (
        "RET.HPR.DIVIDEND",
        "The return matched capital gain alone and omitted the cash dividend from holding period return.",
        "What two cash components belong in the numerator of holding period return?",
    ),
    "ret_divided_by_ending_price": (
        "RET.HPR.BASE",
        "The return matched dividing dollar return by the ending price P1 instead of the beginning price P0.",
        "Which price represents the initial capital invested in the denominator of HPR?",
    ),
    "stat_geom_not_arith": (
        "STAT.MEAN.ARITH_GEOM",
        "The value matched the geometric mean instead of the requested arithmetic mean return.",
        "Which mean sums the T periodic returns and divides by T without compounding?",
    ),
    "stat_wrong_sigma_multiple": (
        "STAT.NORMAL.SIGMA",
        "The bound matched using a different standard-deviation multiple than the stated empirical-rule range.",
        "Under the normal empirical rule, roughly 68% lies within +/-1 sigma and 95% within +/-2 sigma.",
    ),
    "stat_wrong_bound_side": (
        "STAT.NORMAL.DIRECTION",
        "The bound matched the opposite side of the interval (adding instead of subtracting, or vice versa).",
        "Does the requested bound sit above or below the mean return?",
    ),
    "prob_equal_weights": (
        "STAT.PROB.UNWEIGHTED",
        "The value matched weighting all economic states equally instead of by their stated probabilities.",
        "Should each scenario return be weighted by 1/S or by its state probability p_i?",
    ),
    "port_equal_weights": (
        "PORT.WEIGHTS.EQUAL",
        "The expected return matched averaging the two assets equally instead of using the portfolio weights.",
        "Are the two assets held 50/50, or must you weight each expected return by w1 and w2?",
    ),
    "port_weight_sign_or_swap": (
        "PORT.WEIGHTS.ORDER_SIGN",
        "The expected return matched swapping the portfolio weights or using the wrong sign on the borrowed weight.",
        "Check which weight belongs to each asset and confirm that the weights sum to 1 (negative for borrowing).",
    ),
    "fx_omitted_nominal_rate": (
        "FX.REAL.OMITTED_NOMINAL",
        "The value matched taking the raw basket price ratio without multiplying by the nominal exchange rate.",
        "Why must you convert the domestic basket into foreign currency using e_nom before dividing by P_foreign?",
    ),
    "fx_ignored_price_change": (
        "FX.REAL.PRICE_CHANGE",
        "The real exchange rate matched using the initial basket price before applying the stated price change.",
        "How did domestic inflation change P_domestic before computing e_nom * (P_domestic / P_foreign)?",
    ),
}

MARGIN_STOCKS = (
    "Harbour Peak Holdings",
    "Kowloon Container Corp",
    "Silver Bay Pharma Ltd",
    "Victoria Metro Group",
    "Pacific Optics Ltd",
    "Lantau Marine Holdings",
    "Summit Electronics Ltd",
    "Emerald Cloud Tech Ltd",
)

FUND_NAMES = (
    "Harbour Equity Fund",
    "East Asia Growth ETF",
    "Pearl River Dividend Fund",
    "Southern Cross Balanced Fund",
    "Beacon Select Equities",
    "Meridian Asia Opportunities",
    "Jade Coast Income Trust",
    "Clearwater Industrials Fund",
)

PORT_PAIRS = (
    ("Asia Equity Fund", "Global Bond Fund"),
    ("Pacific Tech ETF", "Sovereign Debt Fund"),
    ("Greater Bay Equities", "Investment-Grade Bond Trust"),
    ("Regional Infrastructure Fund", "Short-Duration Bond ETF"),
    ("Consumer Leaders Fund", "Treasury Income Fund"),
    ("Clean Energy Equities", "High-Grade Corporate Bond Fund"),
)


def _check_visit(visit):
    if type(visit) is not int or visit < 1:
        raise ValueError("Visit must be a positive integer.")


def _fmt_num(x):
    """Format an exact Decimal cleanly without trailing zeros (e.g. 450, 4.5)."""
    val = D(str(x)).normalize()
    return "0" if val == 0 else format(val, "f")


def _fmt_int(x):
    return f"{int(x):,}"


def _fmt_signed_pct(rate):
    if rate > 0:
        return f"+{scenarios._rate_pct(rate)}%"
    if rate < 0:
        return f"-{scenarios._rate_pct(-rate)}%"
    return "0%"


def _fmt_prob(p):
    return str(D(str(p)).quantize(D("0.01"), rounding=ROUND_HALF_UP))


def _fmt_corr(c):
    return str(D(str(c)).quantize(D("0.01"), rounding=ROUND_HALF_UP))


def _join_list(parts):
    if len(parts) == 1:
        return parts[0]
    return ", ".join(parts[:-1]) + f", and {parts[-1]}"


def _ch05_margin_trading(visit, short=False):
    """Chapter 5 buying on margin: margin call price (direct rate & explicit shares/loan/equity)."""
    _check_visit(visit)
    j = visit - 1
    variant = ("p_call_rate", "p_call_loan", "p_call_equity")[j % 3]
    k = j // 3

    stock = MARGIN_STOCKS[(j * 3 + k) % len(MARGIN_STOCKS)]

    if variant == "p_call_rate":
        # Pairs with IM > MM, IM - MM >= 0.20, and IM + MM != 1 so traps stay distinct.
        pairs = (
            (D("0.60"), D("0.30")),
            (D("0.50"), D("0.25")),
            (D("0.55"), D("0.30")),
            (D("0.65"), D("0.30")),
            (D("0.50"), D("0.30")),
            (D("0.60"), D("0.25")),
            (D("0.70"), D("0.35")),
            (D("0.55"), D("0.25")),
        )
        prices = (
            (D(50), D(60), D(70), D(90), D(100), D(110), D(130), D(140))
            if short
            else (D(48), D(64), D(72), D(85), D(92), D(108), D(116), D(135), D(144), D(160))
        )
        im, mm = pairs[k % len(pairs)]
        p0 = prices[(k * 3 + 1) % len(prices)]

        loan_per_share = p0 * (D(1) - im)
        p_call = p0 * (D(1) - im) / (D(1) - mm)
        # Independent algebraic check: actual margin at P_call must equal MM.
        actual_mm = (p_call - loan_per_share) / p_call
        p_call_from_loan = loan_per_share / (D(1) - mm)
        if (
            abs(actual_mm - mm) > EPS
            or quant.pct_str(actual_mm) != quant.pct_str(mm)
            or quant.money(p_call) != quant.money(p_call_from_loan)
        ):
            raise ArithmeticError("Chapter 5 margin call price cross-check failed.")

        ans = quant.money(p_call)
        alts = {}
        quant.add_alt(alts, ans, "margin_inverted_ratio", p0 * (D(1) - mm) / (D(1) - im))
        quant.add_alt(alts, ans, "margin_used_im_not_1_minus", p0 * im / mm)
        if im != D("0.50"):
            quant.add_alt(alts, ans, "margin_used_equity_not_loan", p0 * im / (D(1) - mm))

        im_s = scenarios._rate_pct(im)
        mm_s = scenarios._rate_pct(mm)
        p0_s = _fmt_num(p0)
        stems = (
            f"You purchase shares of {stock} on margin at HK${p0_s} per share. Your broker sets an initial "
            f"margin requirement of {im_s}% and a maintenance margin of {mm_s}%. Ignoring interest and "
            f"commissions, at what share price will you first receive a margin call?",
            f"An investor buys {stock} on margin at HK${p0_s} per share under a {im_s}% initial margin "
            f"and a {mm_s}% maintenance margin. Ignoring borrowing costs and fees, find the share price "
            f"that triggers a margin call.",
            f"Shares of {stock} are bought on margin at HK${p0_s} each with an initial margin of {im_s}% "
            f"and a maintenance margin of {mm_s}%. Ignoring interest and commissions, how low can the "
            f"price fall before a margin call is issued?",
        )
        q_text = f"{stems[k % len(stems)]} {HKD_TAIL}"
        return {
            "topic_id": "ch05_margin_trading",
            "drill": "calc",
            "question": q_text,
            "unit": "HKD",
            "answer": ans,
            "formula_keys": (),
            "unlisted": ("margin_call",),
            "cue": "UNLISTED — MEMORIZE: P_call = P0 × (1 - IM) / (1 - MM), where (1 - IM)P0 is the loan per share.",
            "alternatives": alts,
            "tvm_walkthrough": None,
        }

    # Share-based purchase variants (p_call_loan or p_call_equity): IM != 0.50 and IM + MM != 1.
    pairs_shares = (
        (D("0.60"), D("0.30")),
        (D("0.55"), D("0.30")),
        (D("0.65"), D("0.30")),
        (D("0.60"), D("0.25")),
        (D("0.70"), D("0.35")),
        (D("0.55"), D("0.25")),
        (D("0.65"), D("0.25")),
        (D("0.65"), D("0.40")),
    )
    prices = (
        (D(60), D(70), D(90), D(100), D(110), D(130), D(140))
        if short
        else (D(48), D(64), D(72), D(86), D(94), D(108), D(118), D(136), D(148))
    )
    shares_pool = (100, 200) if short else (100, 200, 300, 400)

    idx = k if variant == "p_call_loan" else (k + 3)
    im, mm = pairs_shares[idx % len(pairs_shares)]
    p0 = prices[(idx * 2 + 1) % len(prices)]
    shares = shares_pool[idx % len(shares_pool)]

    total_cost = p0 * D(shares)
    equity = total_cost * im
    loan = total_cost - equity
    loan_per_share = loan / D(shares)
    p_call = loan_per_share / (D(1) - mm)

    # Independent cross-check: both formula P0*(1-IM)/(1-MM) and position-level actual margin == MM.
    p_call_formula = p0 * (D(1) - im) / (D(1) - mm)
    actual_mm_share = (p_call - loan_per_share) / p_call
    actual_mm_total = (p_call * D(shares) - loan) / (p_call * D(shares))
    if (
        quant.money(p_call) != quant.money(p_call_formula)
        or abs(actual_mm_share - mm) > EPS
        or abs(actual_mm_total - mm) > EPS
        or quant.pct_str(actual_mm_share) != quant.pct_str(mm)
    ):
        raise ArithmeticError("Chapter 5 share-based margin call cross-check failed.")

    ans = quant.money(p_call)
    alts = {}
    quant.add_alt(alts, ans, "margin_inverted_ratio", p0 * (D(1) - mm) / (D(1) - im))
    quant.add_alt(alts, ans, "margin_used_im_not_1_minus", p0 * im / mm)
    quant.add_alt(alts, ans, "margin_used_equity_not_loan", (equity / D(shares)) / (D(1) - mm))

    mm_s = scenarios._rate_pct(mm)
    p0_s = _fmt_num(p0)
    if variant == "p_call_loan":
        loan_s = _fmt_int(loan)
        stems = (
            f"An investor buys {shares} shares of {stock} at HK${p0_s} per share on margin, borrowing "
            f"HK${loan_s} from the broker and funding the remainder with own cash. The broker enforces a "
            f"maintenance margin of {mm_s}%. Ignoring interest and commissions, at what share price will "
            f"a margin call occur?",
            f"You purchase {shares} shares of {stock} at HK${p0_s} each using a margin loan of HK${loan_s} "
            f"plus your own equity. If the maintenance margin is {mm_s}%, ignoring interest and fees, "
            f"at what price per share will the broker issue a margin call?",
        )
        cue = (
            "UNLISTED — MEMORIZE: find loan per share = Loan / Shares = P0 × (1 - IM), "
            "then P_call = (Loan / Shares) / (1 - MM)."
        )
    else:
        equity_s = _fmt_int(equity)
        cost_s = _fmt_int(total_cost)
        stems = (
            f"An investor buys {shares} shares of {stock} at HK${p0_s} per share (total purchase cost "
            f"HK${cost_s}), paying HK${equity_s} from own cash and borrowing the rest from the broker. "
            f"With a maintenance margin of {mm_s}% and ignoring interest and commissions, at what share "
            f"price will a margin call be triggered?",
            f"You invest HK${equity_s} of your own cash and borrow the balance on margin to buy {shares} "
            f"shares of {stock} at HK${p0_s} per share (total HK${cost_s}). If the maintenance margin "
            f"is {mm_s}%, ignoring interest and fees, find the margin call price per share.",
        )
        cue = (
            "UNLISTED — MEMORIZE: subtract own equity from total cost to get the loan, "
            "then divide loan per share by (1 - MM): P_call = P0 × (1 - IM) / (1 - MM)."
        )
    q_text = f"{stems[k % len(stems)]} {HKD_TAIL}"
    return {
        "topic_id": "ch05_margin_trading",
        "drill": "calc",
        "question": q_text,
        "unit": "HKD",
        "answer": ans,
        "formula_keys": (),
        "unlisted": ("margin_call",),
        "cue": cue,
        "alternatives": alts,
        "tvm_walkthrough": None,
    }


def _ch08_hpr_ear_averages(visit, short=False):
    """Chapter 8 HPR, multi-year annualised EAR, arithmetic mean and geometric mean."""
    _check_visit(visit)
    j = visit - 1
    variant = ("hpr", "ear_from_hpr", "arith_mean", "geom_mean")[j % 4]
    k = j // 4

    fund = FUND_NAMES[(j * 2 + k) % len(FUND_NAMES)]
    stock = MARGIN_STOCKS[(j * 3 + k) % len(MARGIN_STOCKS)]

    if variant == "hpr":
        # Synthetic (P0, P1, Div) tuples with non-zero capital change & positive dividend; none yield 6.14%.
        cases = (
            (D("32"), D("35.20"), D("1.60")),
            (D("45"), D("49.50"), D("2.25")),
            (D("50"), D("46.50"), D("2.50")),
            (D("64"), D("70.40"), D("2.56")),
            (D("75"), D("82.50"), D("3.00")),
            (D("80"), D("75.20"), D("3.20")),
            (D("96"), D("105.60"), D("3.84")),
            (D("120"), D("129.60"), D("4.20")),
            (D("55"), D("59.95"), D("1.98")),
        )
        p0, p1, div = cases[k % len(cases)]
        if not short and k >= len(cases):
            # Shift price cleanly in the direction of the capital change so HPR never hits 0.00%.
            step = D("0.40") * D((k // len(cases)) % 3)
            p1 = p1 + (step if p1 >= p0 else -step)
        dollar_ret = (p1 - p0) + div
        hpr = dollar_ret / p0
        # Independent cross-check: dividend yield + capital gain yield, and ending wealth identity.
        hpr_parts = (div / p0) + ((p1 - p0) / p0)
        end_wealth = p0 * (D(1) + hpr)
        if (
            abs(hpr - hpr_parts) > EPS
            or quant.pct_str(hpr) != quant.pct_str(hpr_parts)
            or quant.money(end_wealth) != quant.money(p1 + div)
        ):
            raise ArithmeticError("Chapter 8 HPR cross-check failed.")

        ans = quant.pct_str(hpr)
        alts = {}
        quant.add_alt(alts, ans, "ret_omitted_dividend", ((p1 - p0) / p0) * 100)
        quant.add_alt(alts, ans, "ret_divided_by_ending_price", (dollar_ret / p1) * 100)
        quant.add_alt(alts, ans, "rate_decimal_instead_of_percent", hpr)

        p0_s = quant.money(p0)
        p1_s = quant.money(p1)
        div_s = quant.money(div)
        stems = (
            f"You buy one share of {stock} for HK${p0_s}. One year later you collect a cash dividend of "
            f"HK${div_s} and sell the share for HK${p1_s}. What is your holding period return (HPR)?",
            f"An investor purchases {stock} at HK${p0_s} per share, receives a HK${div_s} dividend over "
            f"the holding period, and sells at HK${p1_s}. Calculate the holding period return (HPR).",
            f"At the start of the year, {stock} traded at HK${p0_s}. During the year it paid a HK${div_s} "
            f"dividend and finished at HK${p1_s}. Find the total holding period return (HPR).",
        )
        q_text = f"{stems[k % len(stems)]} {PCT_TAIL}"
        return {
            "topic_id": "ch08_hpr_ear_averages",
            "drill": "calc",
            "question": q_text,
            "unit": "%",
            "answer": ans,
            "formula_keys": ("hpr",),
            "unlisted": (),
            "cue": "Include both cash income and capital gain over beginning price: HPR = (P1 - P0 + Div) / P0.",
            "alternatives": alts,
            "tvm_walkthrough": None,
        }

    if variant == "ear_from_hpr":
        years_pool = (2, 3) if short else (2, 3, 4)
        years = years_pool[k % len(years_pool)]
        if k % 2 == 0:
            hpr_pool = (D("0.22"), D("0.32"), D("0.38"), D("0.28"), D("0.44"), D("0.35"), D("0.26"), D("0.46"))
            hpr = hpr_pool[(k // 2) % len(hpr_pool)]
            ear = ((D(1) + hpr).ln() / D(years)).exp() - D(1)
            ear_pow = (D(1) + hpr) ** (D(1) / D(years)) - D(1)
            hpr_back = (D(1) + ear) ** years - D(1)
            if (
                abs(ear - ear_pow) > EPS
                or quant.pct_str(ear) != quant.pct_str(ear_pow)
                or quant.pct_str(hpr_back) != quant.pct_str(hpr)
            ):
                raise ArithmeticError("Chapter 8 EAR-from-HPR cross-check failed.")

            ans = quant.pct_str(ear)
            alts = {}
            quant.add_alt(alts, ans, "rate_apr_not_ear", (hpr / D(years)) * 100)
            quant.add_alt(alts, ans, "rate_decimal_instead_of_percent", ear)

            hpr_s = scenarios._rate_pct(hpr)
            stems = (
                f"Over a {years}-year investment horizon, {fund} achieved a cumulative holding period return "
                f"(HPR) of {hpr_s}%. What is the fund's annualised effective annual rate (EAR)?",
                f"An investor held units of {fund} for {years} years and earned a total multi-year HPR of "
                f"{hpr_s}%. Calculate the compounded annualised return (EAR).",
            )
            q_text = f"{stems[(k // 2) % len(stems)]} {PCT_TAIL}"
        else:
            # Compute multi-year HPR from P0, P1 and final payout at exit, then annualise to EAR.
            price_cases = (
                (D("50"), D("62"), D("4")),
                (D("80"), D("102"), D("6")),
                (D("60"), D("75"), D("3")),
                (D("100"), D("124"), D("8")),
                (D("75"), D("96"), D("6")),
                (D("40"), D("51"), D("3")),
            )
            p0, p1, div = price_cases[(k // 2) % len(price_cases)]
            hpr = (p1 - p0 + div) / p0
            ear = ((D(1) + hpr).ln() / D(years)).exp() - D(1)
            ear_pow = (D(1) + hpr) ** (D(1) / D(years)) - D(1)
            end_check = p0 * ((D(1) + ear) ** years)
            if (
                abs(ear - ear_pow) > EPS
                or quant.pct_str(ear) != quant.pct_str(ear_pow)
                or quant.money(end_check) != quant.money(p1 + div)
            ):
                raise ArithmeticError("Chapter 8 price-to-EAR cross-check failed.")

            ans = quant.pct_str(ear)
            alts = {}
            quant.add_alt(alts, ans, "rate_apr_not_ear", (hpr / D(years)) * 100)
            quant.add_alt(alts, ans, "rate_decimal_instead_of_percent", ear)
            hpr_no_div = (p1 - p0) / p0
            ear_no_div = ((D(1) + hpr_no_div).ln() / D(years)).exp() - D(1)
            quant.add_alt(alts, ans, "ret_omitted_dividend", ear_no_div * 100)

            q_text = (
                f"You buy a unit of {fund} today at HK${quant.money(p0)}. At the end of year {years}, "
                f"you receive a single final cash distribution of HK${quant.money(div)} and sell the unit "
                f"for HK${quant.money(p1)}. Find the investment's annualised effective annual rate (EAR) "
                f"from its {years}-year holding period return. {PCT_TAIL}"
            )
        return {
            "topic_id": "ch08_hpr_ear_averages",
            "drill": "calc",
            "question": q_text,
            "unit": "%",
            "answer": ans,
            "formula_keys": ("hpr", "ear"),
            "unlisted": (),
            "cue": "Annualise a multi-year HPR with compounding: EAR = (1 + HPR)^(1 / years) - 1, not HPR / years.",
            "alternatives": alts,
            "tvm_walkthrough": None,
        }

    # Annual return series pools (distinct from notes; each has negative year & clear arith/geom spread).
    series_3 = (
        (D("0.18"), D("-0.09"), D("0.15")),
        (D("0.22"), D("-0.12"), D("0.17")),
        (D("0.16"), D("-0.08"), D("0.25")),
        (D("0.26"), D("-0.14"), D("0.12")),
        (D("0.19"), D("-0.10"), D("0.21")),
        (D("0.24"), D("-0.15"), D("0.18")),
        (D("0.14"), D("-0.07"), D("0.23")),
        (D("0.28"), D("-0.11"), D("0.10")),
    )
    series_4 = (
        (D("0.20"), D("-0.10"), D("0.14"), D("0.12")),
        (D("0.24"), D("-0.12"), D("0.18"), D("0.08")),
        (D("0.16"), D("-0.08"), D("0.22"), D("0.10")),
        (D("0.28"), D("-0.15"), D("0.11"), D("0.16")),
        (D("0.15"), D("-0.11"), D("0.25"), D("0.09")),
        (D("0.22"), D("-0.09"), D("0.13"), D("0.18")),
        (D("0.18"), D("-0.14"), D("0.20"), D("0.14")),
        (D("0.25"), D("-0.13"), D("0.17"), D("0.07")),
    )

    if variant == "arith_mean":
        use_4 = (not short) and (k % 2 == 1)
        returns = series_4[k % len(series_4)] if use_4 else series_3[k % len(series_3)]
        t_count = len(returns)
        r_bar = sum(returns, D(0)) / D(t_count)
        # Independent cross-check: Welford sequential mean + sum identity.
        running = D(0)
        for idx, r in enumerate(returns, 1):
            running += (r - running) / D(idx)
        if (
            abs(r_bar - running) > EPS
            or quant.pct_str(r_bar) != quant.pct_str(running)
            or abs(r_bar * D(t_count) - sum(returns, D(0))) > EPS
        ):
            raise ArithmeticError("Chapter 8 arithmetic mean cross-check failed.")

        geom = (sum(((D(1) + r).ln() for r in returns), D(0)) / D(t_count)).exp() - D(1)
        ans = quant.pct_str(r_bar)
        alts = {}
        quant.add_alt(alts, ans, "stat_geom_not_arith", geom * 100)
        quant.add_alt(alts, ans, "rate_decimal_instead_of_percent", r_bar)

        ret_desc = _join_list([_fmt_signed_pct(r) for r in returns])
        stems = (
            f"Over the past {t_count} years, {fund} posted annual returns of {ret_desc}. "
            f"What is the fund's arithmetic mean annual return?",
            f"A stock portfolio delivered annual returns of {ret_desc} over {t_count} consecutive years. "
            f"Calculate the arithmetic average annual return.",
        )
        q_text = f"{stems[k % len(stems)]} {PCT_TAIL}"
        return {
            "topic_id": "ch08_hpr_ear_averages",
            "drill": "calc",
            "question": q_text,
            "unit": "%",
            "answer": ans,
            "formula_keys": ("arith_mean",),
            "unlisted": (),
            "cue": "Arithmetic mean adds the T periodic returns and divides by T: (1 / T) × sum(r_t).",
            "alternatives": alts,
            "tvm_walkthrough": None,
        }

    # variant == "geom_mean"
    use_4 = (not short) and (k % 2 == 1)
    returns = series_4[(k + 2) % len(series_4)] if use_4 else series_3[(k + 3) % len(series_3)]
    t_count = len(returns)

    prod = D(1)
    for r in returns:
        prod *= (D(1) + r)
    g_prod = prod ** (D(1) / D(t_count)) - D(1)
    # Independent cross-check via exp(sum(ln(1 + r_t)) / T) - 1 and reconstructing wealth product.
    g_log = (sum(((D(1) + r).ln() for r in returns), D(0)) / D(t_count)).exp() - D(1)
    prod_back = (D(1) + g_log) ** t_count
    if (
        abs(g_prod - g_log) > EPS
        or quant.pct_str(g_prod) != quant.pct_str(g_log)
        or abs(prod_back - prod) > EPS
    ):
        raise ArithmeticError("Chapter 8 geometric mean cross-check failed.")

    arith = sum(returns, D(0)) / D(t_count)
    ans = quant.pct_str(g_log)
    alts = {}
    quant.add_alt(alts, ans, "stat_arith_not_geom", arith * 100)
    quant.add_alt(alts, ans, "rate_apr_not_ear", ((prod - D(1)) / D(t_count)) * 100)
    quant.add_alt(alts, ans, "rate_decimal_instead_of_percent", g_log)

    ret_desc = _join_list([_fmt_signed_pct(r) for r in returns])
    stems = (
        f"Over the past {t_count} years, {fund} recorded annual returns of {ret_desc}. "
        f"What is the fund's geometric mean (compounded average) annual return?",
        f"An equity portfolio generated annual returns of {ret_desc} across {t_count} years. "
        f"Find the geometric mean annual return.",
    )
    q_text = f"{stems[k % len(stems)]} {PCT_TAIL}"
    return {
        "topic_id": "ch08_hpr_ear_averages",
        "drill": "calc",
        "question": q_text,
        "unit": "%",
        "answer": ans,
        "formula_keys": ("geom_mean",),
        "unlisted": (),
        "cue": "Compound the gross returns and take the T-th root: r_g = [product(1 + r_t)]^(1/T) - 1.",
        "alternatives": alts,
        "tvm_walkthrough": None,
    }


def _ch08_hist_risk_normal(visit, short=False):
    """Chapter 8 historical sample standard deviation (T-1) and normal empirical rule."""
    _check_visit(visit)
    j = visit - 1
    variant = ("hist_std", "empirical_rule")[j % 2]
    k = j // 2

    fund = FUND_NAMES[(j * 3 + k) % len(FUND_NAMES)]

    if variant == "hist_std":
        # Curated series with exact integer % means so manual exam steps avoid intermediate rounding.
        series_3 = (
            (D("0.18"), D("-0.06"), D("0.12")),
            (D("0.24"), D("-0.12"), D("0.15")),
            (D("0.16"), D("-0.08"), D("0.22")),
            (D("0.28"), D("-0.14"), D("0.10")),
            (D("0.15"), D("-0.15"), D("0.21")),
            (D("0.30"), D("-0.09"), D("0.12")),
            (D("0.22"), D("-0.10"), D("0.09")),
            (D("0.19"), D("-0.05"), D("0.16")),
        )
        series_4 = (
            (D("0.20"), D("-0.08"), D("0.12"), D("0.16")),
            (D("0.26"), D("-0.14"), D("0.10"), D("0.14")),
            (D("0.18"), D("-0.10"), D("0.24"), D("0.04")),
            (D("0.22"), D("-0.12"), D("0.06"), D("0.16")),
            (D("0.30"), D("-0.16"), D("0.14"), D("0.04")),
            (D("0.15"), D("-0.09"), D("0.21"), D("0.13")),
            (D("0.24"), D("-0.06"), D("0.18"), D("-0.04")),
            (D("0.28"), D("-0.12"), D("0.08"), D("0.20")),
        )
        use_4 = (not short) and (k % 2 == 1)
        returns = series_4[k % len(series_4)] if use_4 else series_3[k % len(series_3)]
        t_count = len(returns)

        r_bar = sum(returns, D(0)) / D(t_count)
        ss_dev = sum(((r - r_bar) ** 2 for r in returns), D(0))
        var_sample = ss_dev / D(t_count - 1)
        std_sample = var_sample.sqrt()

        # Independent cross-check via algebraic variance identity: [sum(r^2) - (sum r)^2 / T] / (T - 1).
        sum_r = sum(returns, D(0))
        sum_r2 = sum((r * r for r in returns), D(0))
        var_id = (sum_r2 - (sum_r * sum_r) / D(t_count)) / D(t_count - 1)
        std_id = var_id.sqrt()
        if (
            abs(var_sample - var_id) > EPS
            or abs(std_sample * std_sample - var_sample) > EPS
            or quant.pct_str(std_sample) != quant.pct_str(std_id)
        ):
            raise ArithmeticError("Chapter 8 historical sample std dev cross-check failed.")

        std_pop = (ss_dev / D(t_count)).sqrt()
        ans = quant.pct_str(std_sample)
        alts = {}
        quant.add_alt(alts, ans, "stat_used_t_not_t_minus_1", std_pop * 100)
        quant.add_alt(alts, ans, "stat_variance_not_std", var_sample * 100)
        quant.add_alt(alts, ans, "stat_variance_not_std", var_sample * 10000)
        if quant.money(var_sample) != quant.money(std_sample):
            quant.add_alt(alts, ans, "stat_variance_not_std", var_sample)
        quant.add_alt(alts, ans, "rate_decimal_instead_of_percent", std_sample)

        ret_desc = _join_list([_fmt_signed_pct(r) for r in returns])
        stems = (
            f"Over the last {t_count} years, {fund} delivered historical annual returns of {ret_desc}. "
            f"Calculate the historical sample standard deviation of annual returns.",
            f"A stock index recorded historical annual returns of {ret_desc} over {t_count} years. "
            f"Find the historical sample standard deviation.",
        )
        q_text = f"{stems[k % len(stems)]} {PCT_TAIL}"
        return {
            "topic_id": "ch08_hist_risk_normal",
            "drill": "calc",
            "question": q_text,
            "unit": "%",
            "answer": ans,
            "formula_keys": ("hist_var",),
            "unlisted": (),
            "cue": "For historical sample risk, divide squared deviations by (T - 1) — never T — then take the square root.",
            "alternatives": alts,
            "tvm_walkthrough": None,
        }

    # variant == "empirical_rule": 95% (+/-2 sigma) or 68% (+/-1 sigma), upper or lower bound.
    specs = (
        (95, 2, 1, "upper"),
        (95, 2, -1, "lower"),
        (68, 1, 1, "upper"),
        (68, 1, -1, "lower"),
    )
    pct_band, z, sign, side_word = specs[k % len(specs)]
    if short:
        means = (D("0.08"), D("0.10"), D("0.07"), D("0.11"), D("0.09"), D("0.12"))
        stds = (D("0.14"), D("0.16"), D("0.12"), D("0.18"), D("0.13"), D("0.17"))
    else:
        means = (D("0.085"), D("0.105"), D("0.075"), D("0.115"), D("0.095"), D("0.125"), D("0.08"), D("0.11"))
        stds = (D("0.145"), D("0.165"), D("0.125"), D("0.175"), D("0.135"), D("0.16"), D("0.14"), D("0.185"))
    mean = means[k % len(means)]
    std = stds[(k + (k // len(means))) % len(stds)]

    bound = mean + D(sign * z) * std
    # Independent cross-check: z-score recovery and mean recovery.
    z_back = (bound - mean) / std
    mean_back = bound - D(sign * z) * std
    if abs(z_back - D(sign * z)) > EPS or quant.pct_str(mean_back) != quant.pct_str(mean):
        raise ArithmeticError("Chapter 8 empirical-rule bound cross-check failed.")

    ans = quant.pct_str(bound)
    alts = {}
    other_z = 1 if z == 2 else 2
    quant.add_alt(alts, ans, "stat_wrong_sigma_multiple", (mean + D(sign * other_z) * std) * 100)
    quant.add_alt(alts, ans, "stat_wrong_sigma_multiple", (mean + D(sign * 3) * std) * 100)
    quant.add_alt(alts, ans, "stat_wrong_bound_side", (mean - D(sign * z) * std) * 100)
    quant.add_alt(alts, ans, "rate_decimal_instead_of_percent", bound)

    mean_s = scenarios._rate_pct(mean)
    std_s = scenarios._rate_pct(std)
    stems = (
        f"Annual returns on {fund} are approximately normally distributed with a historical mean of "
        f"{mean_s}% and a standard deviation of {std_s}%. Using the normal empirical rule, what is the "
        f"{side_word} bound of the central {pct_band}% return range?",
        f"Suppose returns on a diversified equity portfolio follow a normal distribution with mean "
        f"{mean_s}% and standard deviation {std_s}%. According to the empirical rule, find the "
        f"{side_word} limit of the approximate {pct_band}% return interval.",
    )
    q_text = f"{stems[(k // 4) % len(stems)]} {PCT_TAIL}"
    return {
        "topic_id": "ch08_hist_risk_normal",
        "drill": "calc",
        "question": q_text,
        "unit": "%",
        "answer": ans,
        "formula_keys": ("hist_var",),
        "unlisted": (),
        "cue": f"Under the normal empirical rule, the {pct_band}% range is mean +/- {z} × standard deviation.",
        "alternatives": alts,
        "tvm_walkthrough": None,
    }


def _ch08_prob_expected_return_risk(visit, short=False):
    """Chapter 8 scenario probability distribution: E(r) and standard deviation."""
    _check_visit(visit)
    j = visit - 1
    variant = ("prob_er", "prob_std")[j % 2]
    k = j // 2

    stock = MARGIN_STOCKS[(j * 2 + k) % len(MARGIN_STOCKS)]

    # 3-state (Boom, Normal, Recession) distributions: sum(p) == 1, clean E(r),
    # and E(r) / sigma strictly distinct from equal-weight unweighted values.
    short_pool = (
        ((D("0.25"), D("0.22")), (D("0.50"), D("0.09")), (D("0.25"), D("-0.10"))),
        ((D("0.30"), D("0.20")), (D("0.50"), D("0.08")), (D("0.20"), D("-0.14"))),
        ((D("0.20"), D("0.25")), (D("0.50"), D("0.11")), (D("0.30"), D("-0.09"))),
        ((D("0.25"), D("0.30")), (D("0.55"), D("0.10")), (D("0.20"), D("-0.15"))),
        ((D("0.30"), D("0.26")), (D("0.50"), D("0.10")), (D("0.20"), D("-0.12"))),
        ((D("0.20"), D("0.28")), (D("0.60"), D("0.08")), (D("0.20"), D("-0.16"))),
    )
    full_pool = (
        ((D("0.25"), D("0.22")), (D("0.50"), D("0.09")), (D("0.25"), D("-0.10"))),
        ((D("0.30"), D("0.26")), (D("0.45"), D("0.10")), (D("0.25"), D("-0.14"))),
        ((D("0.20"), D("0.28")), (D("0.55"), D("0.12")), (D("0.25"), D("-0.12"))),
        ((D("0.35"), D("0.24")), (D("0.45"), D("0.08")), (D("0.20"), D("-0.16"))),
        ((D("0.25"), D("0.30")), (D("0.55"), D("0.10")), (D("0.20"), D("-0.15"))),
        ((D("0.30"), D("0.20")), (D("0.50"), D("0.08")), (D("0.20"), D("-0.14"))),
        ((D("0.20"), D("0.25")), (D("0.50"), D("0.11")), (D("0.30"), D("-0.09"))),
        ((D("0.35"), D("0.22")), (D("0.40"), D("0.10")), (D("0.25"), D("-0.12"))),
    )
    pool = short_pool if short else full_pool
    idx = k if variant == "prob_er" else (k + 2)
    states = pool[idx % len(pool)]

    prob_sum = sum((p for p, _ in states), D(0))
    if prob_sum != D(1):
        raise ArithmeticError("Scenario probabilities do not sum to 1.00.")

    er = sum((p * r for p, r in states), D(0))
    labels = ("Boom", "Normal", "Recession")
    state_desc = "; ".join(
        f"{label} (probability {_fmt_prob(p)}): {_fmt_signed_pct(r)}"
        for label, (p, r) in zip(labels, states)
    )

    if variant == "prob_er":
        # Independent cross-check via shift-invariance identity: E(r) = c + sum(p_i * (r_i - c)).
        pivot = states[1][1]
        er_shift = pivot + sum((p * (r - pivot) for p, r in states), D(0))
        if abs(er - er_shift) > EPS or quant.pct_str(er) != quant.pct_str(er_shift):
            raise ArithmeticError("Chapter 8 scenario expected return cross-check failed.")

        unweighted = sum((r for _, r in states), D(0)) / D(len(states))
        ans = quant.pct_str(er)
        alts = {}
        quant.add_alt(alts, ans, "prob_equal_weights", unweighted * 100)
        quant.add_alt(alts, ans, "rate_decimal_instead_of_percent", er)

        stems = (
            f"An analyst forecasts next year's return on {stock} across three economic states — "
            f"{state_desc}. What is the stock's expected return E(r)?",
            f"The projected return distribution for {stock} is {state_desc}. "
            f"Calculate the expected return E(r).",
        )
        q_text = f"{stems[k % len(stems)]} {PCT_TAIL}"
        return {
            "topic_id": "ch08_prob_expected_return_risk",
            "drill": "calc",
            "question": q_text,
            "unit": "%",
            "answer": ans,
            "formula_keys": ("prob_er",),
            "unlisted": (),
            "cue": "Weight each state's return by its probability: E(r) = sum(p_i × r_i), not an equal-weight average.",
            "alternatives": alts,
            "tvm_walkthrough": None,
        }

    # variant == "prob_std"
    var_dev = sum((p * ((r - er) ** 2) for p, r in states), D(0))
    std_dev = var_dev.sqrt()
    # Independent cross-check via E(r^2) - [E(r)]^2.
    er_sq = sum((p * (r * r) for p, r in states), D(0))
    var_id = er_sq - (er * er)
    std_id = var_id.sqrt()
    if (
        abs(var_dev - var_id) > EPS
        or abs(std_dev * std_dev - var_dev) > EPS
        or quant.pct_str(std_dev) != quant.pct_str(std_id)
    ):
        raise ArithmeticError("Chapter 8 scenario std dev cross-check failed.")

    unw_mean = sum((r for _, r in states), D(0)) / D(len(states))
    unw_ss = sum(((r - unw_mean) ** 2 for _, r in states), D(0))
    unw_std_pop = (unw_ss / D(len(states))).sqrt()
    unw_std_sample = (unw_ss / D(len(states) - 1)).sqrt()

    ans = quant.pct_str(std_dev)
    alts = {}
    quant.add_alt(alts, ans, "stat_variance_not_std", var_dev * 100)
    quant.add_alt(alts, ans, "stat_variance_not_std", var_dev * 10000)
    if quant.money(var_dev) != quant.money(std_dev):
        quant.add_alt(alts, ans, "stat_variance_not_std", var_dev)
    quant.add_alt(alts, ans, "prob_equal_weights", unw_std_pop * 100)
    quant.add_alt(alts, ans, "prob_equal_weights", unw_std_sample * 100)
    quant.add_alt(alts, ans, "rate_decimal_instead_of_percent", std_dev)

    stems = (
        f"Shares of {stock} have the following projected return distribution — {state_desc}. "
        f"Calculate the standard deviation of the stock's return.",
        f"Given the scenario forecasts for {stock} — {state_desc} — "
        f"find the probability-weighted standard deviation of return.",
    )
    q_text = f"{stems[k % len(stems)]} {PCT_TAIL}"
    return {
        "topic_id": "ch08_prob_expected_return_risk",
        "drill": "calc",
        "question": q_text,
        "unit": "%",
        "answer": ans,
        "formula_keys": ("prob_er", "prob_var"),
        "unlisted": (),
        "cue": "Compute E(r) = sum(p_i × r_i), then sigma = sqrt(sum(p_i × (r_i - E(r))^2)) with no (T - 1) divisor.",
        "alternatives": alts,
        "tvm_walkthrough": None,
    }


def _ch08_portfolio_diversification(visit, short=False):
    """Chapter 8 two-asset portfolio expected return (incl. leveraged) and portfolio std dev."""
    _check_visit(visit)
    j = visit - 1
    variant = ("port_er", "port_std")[j % 2]
    k = j // 2

    asset_a, asset_b = PORT_PAIRS[(j + k) % len(PORT_PAIRS)]

    if variant == "port_er":
        sub = ("pct_weights", "hkd_weights", "leveraged")[k % 3]
        sub_k = k // 3

        if sub == "leveraged":
            lev_cases = (
                (D("1.25"), D("0.112"), D("0.036")),
                (D("1.40"), D("0.105"), D("0.035")),
                (D("1.20"), D("0.125"), D("0.040")),
                (D("1.30"), D("0.118"), D("0.038")),
                (D("1.50"), D("0.108"), D("0.032")),
            )
            w1, r1, rf = lev_cases[sub_k % len(lev_cases)]
            w2 = D(1) - w1
            er_p = w1 * r1 + w2 * rf
            # Independent cross-check: rf + w1 * (r1 - rf) and w1 + w2 == 1.
            er_alt = rf + w1 * (r1 - rf)
            if (w1 + w2) != D(1) or abs(er_p - er_alt) > EPS or quant.pct_str(er_p) != quant.pct_str(er_alt):
                raise ArithmeticError("Chapter 8 leveraged portfolio E(r) cross-check failed.")

            ans = quant.pct_str(er_p)
            alts = {}
            quant.add_alt(alts, ans, "port_weight_sign_or_swap", (w1 * r1 + abs(w2) * rf) * 100)
            quant.add_alt(alts, ans, "port_equal_weights", ((r1 + rf) / D(2)) * 100)
            quant.add_alt(alts, ans, "rate_decimal_instead_of_percent", er_p)

            w1_pct = scenarios._rate_pct(w1)
            w2_pct = scenarios._rate_pct(-w2)
            r1_s = scenarios._rate_pct(r1)
            rf_s = scenarios._rate_pct(rf)
            q_text = (
                f"An investor builds a leveraged portfolio by borrowing at a risk-free rate of {rf_s}% "
                f"to invest in {asset_a} (expected return {r1_s}%), setting weights of {w1_pct}% in "
                f"{asset_a} and -{w2_pct}% in the risk-free borrowing (weights sum to 100%). "
                f"What is the leveraged portfolio's expected return? {PCT_TAIL}"
            )
        elif sub == "pct_weights":
            cases = (
                (D("0.60"), D("0.125"), D("0.065")),
                (D("0.35"), D("0.130"), D("0.058")),
                (D("0.70"), D("0.114"), D("0.052")),
                (D("0.25"), D("0.140"), D("0.064")),
                (D("0.65"), D("0.118"), D("0.054")),
            )
            w1, r1, r2 = cases[sub_k % len(cases)]
            w2 = D(1) - w1
            er_p = w1 * r1 + w2 * r2
            er_alt = r2 + w1 * (r1 - r2)
            if (w1 + w2) != D(1) or abs(er_p - er_alt) > EPS or quant.pct_str(er_p) != quant.pct_str(er_alt):
                raise ArithmeticError("Chapter 8 portfolio E(r) cross-check failed.")

            ans = quant.pct_str(er_p)
            alts = {}
            quant.add_alt(alts, ans, "port_equal_weights", ((r1 + r2) / D(2)) * 100)
            quant.add_alt(alts, ans, "port_weight_sign_or_swap", (w2 * r1 + w1 * r2) * 100)
            quant.add_alt(alts, ans, "rate_decimal_instead_of_percent", er_p)

            q_text = (
                f"A portfolio allocates {scenarios._rate_pct(w1)}% to {asset_a} (expected return "
                f"{scenarios._rate_pct(r1)}%) and {scenarios._rate_pct(w2)}% to {asset_b} (expected "
                f"return {scenarios._rate_pct(r2)}%). What is the portfolio's expected return? {PCT_TAIL}"
            )
        else:
            # sub == "hkd_weights": derive weights from HKD allocations first.
            cases = (
                (D("140000"), D("60000"), D("0.115"), D("0.055")),
                (D("60000"), D("140000"), D("0.132"), D("0.062")),
                (D("150000"), D("100000"), D("0.120"), D("0.050")),
                (D("90000"), D("150000"), D("0.128"), D("0.060")),
                (D("180000"), D("60000"), D("0.112"), D("0.048")),
            )
            amt1, amt2, r1, r2 = cases[sub_k % len(cases)]
            total_amt = amt1 + amt2
            w1, w2 = amt1 / total_amt, amt2 / total_amt
            er_p = w1 * r1 + w2 * r2
            er_dollar = (amt1 * r1 + amt2 * r2) / total_amt
            if (
                (w1 + w2) != D(1)
                or abs(er_p - er_dollar) > EPS
                or quant.pct_str(er_p) != quant.pct_str(er_dollar)
            ):
                raise ArithmeticError("Chapter 8 HKD-weighted portfolio E(r) cross-check failed.")

            ans = quant.pct_str(er_p)
            alts = {}
            quant.add_alt(alts, ans, "port_equal_weights", ((r1 + r2) / D(2)) * 100)
            quant.add_alt(alts, ans, "port_weight_sign_or_swap", (w2 * r1 + w1 * r2) * 100)
            quant.add_alt(alts, ans, "rate_decimal_instead_of_percent", er_p)

            q_text = (
                f"An investor puts HK${_fmt_int(amt1)} into {asset_a} (expected return "
                f"{scenarios._rate_pct(r1)}%) and HK${_fmt_int(amt2)} into {asset_b} (expected return "
                f"{scenarios._rate_pct(r2)}%). Find the portfolio's expected return. {PCT_TAIL}"
            )

        return {
            "topic_id": "ch08_portfolio_diversification",
            "drill": "calc",
            "question": q_text,
            "unit": "%",
            "answer": ans,
            "formula_keys": ("port_er",),
            "unlisted": (),
            "cue": "Weight each asset's expected return by its portfolio weight (summing to 1): E(r_p) = w1×E(r1) + w2×E(r2).",
            "alternatives": alts,
            "tvm_walkthrough": None,
        }

    # variant == "port_std": 2-asset portfolio standard deviation with non-zero correlation in [-0.5, 0.8].
    w1_pool = (
        (D("0.60"), D("0.40"), D("0.50"), D("0.30"), D("0.70"))
        if short
        else (D("0.65"), D("0.35"), D("0.55"), D("0.40"), D("0.70"), D("0.25"), D("0.60"), D("0.45"))
    )
    s1_pool = (D("0.18"), D("0.22"), D("0.24"), D("0.16"), D("0.26"), D("0.20"))
    s2_pool = (D("0.12"), D("0.14"), D("0.10"), D("0.15"), D("0.11"), D("0.13"))
    corr_pool = (
        D("-0.40"), D("0.30"), D("-0.20"), D("0.50"), D("-0.50"),
        D("0.60"), D("0.20"), D("0.80"), D("-0.30"), D("0.40"),
    )

    w1 = w1_pool[k % len(w1_pool)]
    w2 = D(1) - w1
    s1 = s1_pool[(k + (k // len(w1_pool))) % len(s1_pool)]
    s2 = s2_pool[(k * 2 + 1) % len(s2_pool)]
    corr = corr_pool[k % len(corr_pool)]

    var_corr = (w1 * s1) ** 2 + (w2 * s2) ** 2 + D(2) * w1 * w2 * s1 * s2 * corr
    std_corr = var_corr.sqrt()

    # Independent cross-check via covariance cov = corr * s1 * s2 and diversification bound.
    cov = corr * s1 * s2
    var_cov = (w1 * w1) * (s1 * s1) + (w2 * w2) * (s2 * s2) + D(2) * w1 * w2 * cov
    std_cov = var_cov.sqrt()
    weighted_avg_std = w1 * s1 + w2 * s2
    if (
        (w1 + w2) != D(1)
        or var_corr <= 0
        or abs(var_corr - var_cov) > EPS
        or abs(cov / (s1 * s2) - corr) > EPS
        or quant.pct_str(std_corr) != quant.pct_str(std_cov)
        or not (std_corr < weighted_avg_std)
    ):
        raise ArithmeticError("Chapter 8 portfolio std dev covariance cross-check failed.")

    omitted_cov_std = ((w1 * s1) ** 2 + (w2 * s2) ** 2).sqrt()
    ans = quant.pct_str(std_corr)
    alts = {}
    quant.add_alt(alts, ans, "port_weighted_avg_std", weighted_avg_std * 100)
    quant.add_alt(alts, ans, "port_omitted_cov_term", omitted_cov_std * 100)
    quant.add_alt(alts, ans, "stat_variance_not_std", var_corr * 100)
    quant.add_alt(alts, ans, "stat_variance_not_std", var_corr * 10000)
    if quant.money(var_corr) != quant.money(std_corr):
        quant.add_alt(alts, ans, "stat_variance_not_std", var_corr)
    quant.add_alt(alts, ans, "rate_decimal_instead_of_percent", std_corr)

    w1_s = scenarios._rate_pct(w1)
    w2_s = scenarios._rate_pct(w2)
    s1_s = scenarios._rate_pct(s1)
    s2_s = scenarios._rate_pct(s2)
    corr_s = _fmt_corr(corr)
    stems = (
        f"A portfolio invests {w1_s}% in {asset_a} (standard deviation {s1_s}%) and {w2_s}% in "
        f"{asset_b} (standard deviation {s2_s}%). The correlation between the two assets' returns is "
        f"{corr_s}. What is the portfolio's standard deviation?",
        f"You hold {w1_s}% of your wealth in {asset_a} (volatility {s1_s}%) and {w2_s}% in {asset_b} "
        f"(volatility {s2_s}%), with a return correlation of {corr_s}. Calculate the two-asset "
        f"portfolio standard deviation.",
    )
    q_text = f"{stems[k % len(stems)]} {PCT_TAIL}"
    return {
        "topic_id": "ch08_portfolio_diversification",
        "drill": "calc",
        "question": q_text,
        "unit": "%",
        "answer": ans,
        "formula_keys": ("port_var", "cov_ab", "corr_ab"),
        "unlisted": (),
        "cue": "Use sigma_p = sqrt(w1^2×s1^2 + w2^2×s2^2 + 2×w1×w2×s1×s2×corr); never average standard deviations directly when corr < 1.",
        "alternatives": alts,
        "tvm_walkthrough": None,
    }


def _ch09_real_fx_rate(visit, short=False):
    """Chapter 9 real exchange rate e_real = e_nom * (P_domestic / P_foreign)."""
    _check_visit(visit)
    j = visit - 1
    variant = ("direct_basket", "inflation_basket")[j % 2]
    k = j // 2

    # Curated synthetic HKD (domestic) vs foreign currency scenarios (distinct from notes).
    # Each e_nom is quoted strictly as foreign currency per 1 HKD.
    fx_pool = (
        ("Tokyo", "JPY", D("19.50"), "commuter lunch basket", D("70"), D("1250")),
        ("Frankfurt", "EUR", D("0.12"), "artisan coffee pack", D("180"), D("25")),
        ("London", "GBP", D("0.10"), "standard grocery basket", D("400"), D("48")),
        ("Singapore", "SGD", D("0.17"), "household pantry set", D("240"), D("36")),
        ("Sydney", "AUD", D("0.20"), "weekend breakfast bundle", D("160"), D("28")),
        ("Toronto", "CAD", D("0.18"), "winter apparel kit", D("540"), D("90")),
        ("Zurich", "CHF", D("0.11"), "bakery gift box", D("280"), D("35")),
        ("Seoul", "KRW", D("175.00"), "street-food tasting set", D("90"), D("14500")),
    )
    idx = k if variant == "direct_basket" else (k + 3)
    city, ccy, e_nom, basket, p_dom_base, p_for_base = fx_pool[idx % len(fx_pool)]
    cycle = (idx // len(fx_pool)) % 5

    if variant == "direct_basket":
        # Mild deterministic variation on higher cycles while preserving clean integer prices.
        p_dom = p_dom_base + D(cycle) * (D("10") if p_dom_base >= 150 else D("4"))
        p_for = p_for_base + D(cycle) * (D("50") if p_for_base >= 1000 else D("2"))
        e_real = e_nom * (p_dom / p_for)

        # Independent cross-check via currency conversion & ratio identity.
        e_real_conv = (e_nom * p_dom) / p_for
        e_real_dom = p_dom / (p_for / e_nom)
        e_nom_back = e_real * (p_for / p_dom)
        if (
            abs(e_real - e_real_conv) > EPS
            or abs(e_real - e_real_dom) > EPS
            or abs(e_nom_back - e_nom) > EPS
            or quant.money(e_real) != quant.money(e_real_conv)
            or quant.money(e_real) != quant.money(e_real_dom)
        ):
            raise ArithmeticError("Chapter 9 real FX ratio identity cross-check failed.")

        ans = quant.money(e_real)
        alts = {}
        quant.add_alt(alts, ans, "fx_inverted_price_ratio", e_nom * (p_for / p_dom))
        quant.add_alt(alts, ans, "fx_omitted_nominal_rate", p_dom / p_for)

        e_nom_s = quant.money(e_nom)
        p_dom_s = _fmt_int(p_dom)
        p_for_s = _fmt_int(p_for)
        stems = (
            f"Take Hong Kong (HKD) as the domestic economy and {city} ({ccy}) as the foreign economy. "
            f"The nominal exchange rate is quoted as {ccy} {e_nom_s} per HKD 1. An identical {basket} "
            f"costs HK${p_dom_s} in Hong Kong and {ccy} {p_for_s} in {city}. What is the real exchange "
            f"rate (foreign baskets per domestic basket)?",
            f"With Hong Kong (HKD) as the domestic market and {city} ({ccy}) as the foreign market, "
            f"the nominal exchange rate stands at {ccy} {e_nom_s} per HKD 1. If a standard {basket} "
            f"is priced at HK${p_dom_s} in Hong Kong and {ccy} {p_for_s} in {city}, calculate the "
            f"real exchange rate (foreign baskets per 1 domestic basket).",
        )
        q_text = f"{stems[k % len(stems)]} {FX_TAIL}"
        return {
            "topic_id": "ch09_real_fx_rate",
            "drill": "calc",
            "question": q_text,
            "unit": "FX",
            "answer": ans,
            "formula_keys": (),
            "unlisted": ("real_fx",),
            "cue": "UNLISTED — MEMORIZE: with e_nom in foreign per domestic, Real FX = e_nom × (P_domestic / P_foreign).",
            "alternatives": alts,
            "tvm_walkthrough": None,
        }

    # variant == "inflation_basket": domestic basket rises by clean inflation while e_nom & P_foreign stay fixed.
    inf_pool = (D("0.05"), D("0.10")) if short else (D("0.05"), D("0.06"), D("0.08"), D("0.10"), D("0.04"))
    inf_dom = inf_pool[k % len(inf_pool)]
    p_dom0 = p_dom_base
    p_for = p_for_base
    p_dom = p_dom0 * (D(1) + inf_dom)

    e_real = e_nom * (p_dom / p_for)
    # Independent cross-check: initial Real FX grown by domestic inflation + ratio identity.
    e_real_0 = e_nom * (p_dom0 / p_for)
    e_real_grown = e_real_0 * (D(1) + inf_dom)
    e_nom_back = e_real * (p_for / p_dom)
    if (
        abs(e_real - e_real_grown) > EPS
        or abs(e_nom_back - e_nom) > EPS
        or quant.money(e_real) != quant.money(e_real_grown)
    ):
        raise ArithmeticError("Chapter 9 inflation-adjusted real FX cross-check failed.")

    ans = quant.money(e_real)
    alts = {}
    quant.add_alt(alts, ans, "fx_inverted_price_ratio", e_nom * (p_for / p_dom))
    quant.add_alt(alts, ans, "fx_inverted_price_ratio", e_nom * (p_for / p_dom0))
    quant.add_alt(alts, ans, "fx_omitted_nominal_rate", p_dom / p_for)
    quant.add_alt(alts, ans, "fx_ignored_price_change", e_real_0)

    e_nom_s = quant.money(e_nom)
    p_dom0_s = _fmt_int(p_dom0)
    p_for_s = _fmt_int(p_for)
    inf_s = scenarios._rate_pct(inf_dom)
    stems = (
        f"Take Hong Kong (HKD) as the domestic economy and {city} ({ccy}) as the foreign economy, "
        f"with a fixed nominal exchange rate of {ccy} {e_nom_s} per HKD 1. A standard {basket} "
        f"initially costs HK${p_dom0_s} in Hong Kong and {ccy} {p_for_s} in {city}. After domestic "
        f"inflation raises the Hong Kong price by {inf_s}% while the {city} price and nominal rate "
        f"remain unchanged, what is the new real exchange rate (foreign baskets per domestic basket)?",
        f"With Hong Kong (HKD) as the domestic economy and {city} ({ccy}) as the foreign economy, "
        f"the nominal exchange rate stays at {ccy} {e_nom_s} per HKD 1. A {basket} originally sells "
        f"for HK${p_dom0_s} in Hong Kong and {ccy} {p_for_s} in {city}. If the Hong Kong basket "
        f"price increases by {inf_s}% while the {city} price does not change, find the resulting "
        f"real exchange rate (foreign baskets per 1 domestic basket).",
    )
    q_text = f"{stems[k % len(stems)]} {FX_TAIL}"
    return {
        "topic_id": "ch09_real_fx_rate",
        "drill": "calc",
        "question": q_text,
        "unit": "FX",
        "answer": ans,
        "formula_keys": (),
        "unlisted": ("real_fx",),
        "cue": "UNLISTED — MEMORIZE: update P_domestic for domestic inflation, then compute Real FX = e_nom × (P_domestic / P_foreign).",
        "alternatives": alts,
        "tvm_walkthrough": None,
    }


GENERATORS = {
    "ch05_margin_trading": _ch05_margin_trading,
    "ch08_hpr_ear_averages": _ch08_hpr_ear_averages,
    "ch08_hist_risk_normal": _ch08_hist_risk_normal,
    "ch08_prob_expected_return_risk": _ch08_prob_expected_return_risk,
    "ch08_portfolio_diversification": _ch08_portfolio_diversification,
    "ch09_real_fx_rate": _ch09_real_fx_rate,
}

# Import after OBS_CATALOGUE and GENERATORS are bound so both import orders
# (`import quant` or `import quant_markets; import quant`) register cleanly.
import quant
