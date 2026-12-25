"""Applied-TVM bond valuation, stock ratios and DDM calculation drills (Chapters 6 & 7).

All calculations use Python standard-library Decimal arithmetic (ROUND_HALF_UP to 2 d.p.)
with independent cash-flow / algebraic cross-checks that raise ArithmeticError on mismatch.
Single-amount grading only (no --pin prompt); TVM topics expose a Plot -> Pin -> Hop
walkthrough and compact SVG timeline_spec.
"""
from decimal import Decimal as D, ROUND_HALF_UP

import scenarios

OBS_CATALOGUE = {
    "bond_wrong_ytm_direction": (
        "BOND.YTM_SHIFT.DIRECTION",
        "The price matched shifting the yield to maturity in the opposite direction of the stated change.",
        "Did the required yield rise or fall, and how do bond prices move relative to YTM?",
    ),
    "ddm_omitted_selling_price": (
        "DDM.FINITE.SELLING_PRICE_OMITTED",
        "The price matched discounting only the dividends and omitting the expected selling price at the horizon.",
        "What cash flow do you receive when you sell the share at the end of the holding period?",
    ),
}

BOND_ISSUERS = (
    "Harbour Grid Holdings",
    "Kowloon Logistics Ltd",
    "Pacific Ferry Corp",
    "Victoria Telecom Ltd",
    "Lantau Energy Group",
    "Emerald Transit Ltd",
    "Beacon Properties Ltd",
    "Meridian Port Corp",
)

EQUITY_ISSUERS = (
    "Pearl Harbour Retail Ltd",
    "Eastern Cloud Systems Ltd",
    "Golden Peak Utilities Ltd",
    "Starlight Foods Group",
    "Dragonfly Logistics Ltd",
    "Clearwater Medical Ltd",
    "Apex Precision Holdings",
    "Jade Coast Hospitality Ltd",
)


def _check_visit(visit):
    if type(visit) is not int or visit < 1:
        raise ValueError("Visit must be a positive integer.")


def _fmt_int(value):
    return f"{int(value):,}"


def _fmt_dec(value):
    return str(D(str(value)).quantize(D("0.01"), rounding=ROUND_HALF_UP))


def _compact_amount(value):
    d = D(str(value))
    return str(int(d)) if d == int(d) else _fmt_dec(d)


def _bond_price_closed(par, coupon, r, n):
    """Return (pv_coupons, pv_par, total) using closed-form ordinary annuity + lump sum."""
    par, coupon, r = D(par), D(coupon), D(r)
    base = D(1) + r
    pv_coupons = coupon * D(n) if r == 0 else coupon * (D(1) - base ** (-n)) / r
    pv_par = par / (base ** n)
    return pv_coupons, pv_par, pv_coupons + pv_par


def _bond_price_cf_sum(par, coupon, r, n):
    """Independent period-by-period discounted cash-flow sum for a coupon bond."""
    par, coupon, r = D(par), D(coupon), D(r)
    base = D(1) + r
    return sum(
        (coupon + (par if t == n else D(0))) / (base ** t)
        for t in range(1, n + 1)
    )


def _ch06_bond_components_pricing(visit, short):
    """Ch 6 coupon bond pricing: annual, semi-annual, and after original issue."""
    _check_visit(visit)
    j = visit - 1
    sub = ("annual", "semiannual", "after_issue")[j % 3]
    k = j // 3

    issuer = BOND_ISSUERS[(j * 3 + k) % len(BOND_ISSUERS)]
    par = (D(1000), D(1000), D(2000), D(1000), D(5000))[(k + j) % 5]
    c_pct = (D(4), D(5), D(6), D(7), D(8))[(k * 2 + j) % 5]
    spread = (D(2), D(-2), D(1), D(-1), D(3))[(k + 2 * j) % 5]
    ytm_pct = c_pct + spread
    if ytm_pct < D(2):
        ytm_pct = c_pct + abs(spread)

    c_rate = c_pct / D(100)
    ytm = ytm_pct / D(100)

    if sub == "annual":
        freq = 1
        rem_years = (3 + (k % 3)) if short else (4 + (k % 5))
        orig_years = rem_years
        elapsed = 0
    elif sub == "semiannual":
        freq = 2
        rem_years = (2 + (k % 3)) if short else (3 + (k % 4))
        orig_years = rem_years
        elapsed = 0
    else:
        freq = 2 if (k % 2 == 0) else 1
        rem_years = (2 + (k % 3)) if short else (3 + (k % 4))
        elapsed = 2 + (k % 4)
        if elapsed == rem_years:
            elapsed += 1
        orig_years = rem_years + elapsed

    n = rem_years * freq
    c_per = par * c_rate / D(freq)
    r = ytm / D(freq)

    pv_c, pv_p, total = _bond_price_closed(par, c_per, r, n)
    cf_check = _bond_price_cf_sum(par, c_per, r, n)
    if quant.money(total) != quant.money(cf_check):
        raise ArithmeticError("Bond cash-flow cross-check failed.")

    ans = quant.money(total)
    alts = {}
    if freq == 2:
        _, _, annual_wrong = _bond_price_closed(par, par * c_rate, ytm, rem_years)
        quant.add_alt(alts, ans, "bond_forgot_semiannual", annual_wrong)
    quant.add_alt(alts, ans, "bond_omitted_par", pv_c)
    quant.add_alt(alts, ans, "bond_par_undiscounted", pv_c + par)
    if sub == "after_issue":
        _, _, orig_wrong = _bond_price_closed(par, c_per, r, orig_years * freq)
        quant.add_alt(alts, ans, "bond_wrong_remaining_periods", orig_wrong)
        if freq == 2:
            _, _, orig_ann_wrong = _bond_price_closed(par, par * c_rate, ytm, orig_years)
            quant.add_alt(alts, ans, "bond_wrong_remaining_periods", orig_ann_wrong)
            quant.add_alt(alts, ans, "bond_forgot_semiannual", orig_ann_wrong)
    pv_c_plus1, _, total_plus1 = _bond_price_closed(par, c_per, r, n + 1)
    pv_c_minus1, _, total_minus1 = _bond_price_closed(par, c_per, r, n - 1)
    quant.add_alt(alts, ans, "tvm_one_payment_extra", total_plus1)
    quant.add_alt(alts, ans, "tvm_one_payment_extra", pv_c_plus1 + pv_p)
    quant.add_alt(alts, ans, "tvm_one_payment_missing", total_minus1)
    quant.add_alt(alts, ans, "tvm_one_payment_missing", pv_c_minus1 + pv_p)

    par_s = _fmt_int(par)
    c_s = scenarios._rate_pct(c_rate)
    y_s = scenarios._rate_pct(ytm)
    r_s = scenarios._rate_pct(r)
    c_per_s = _compact_amount(c_per)

    if sub == "annual":
        q_text = (
            f"{issuer} has a {rem_years}-year bond with a face value of HK${par_s} and an annual coupon rate "
            f"of {c_s}%, paid once per year. If the market yield to maturity is {y_s}% per year, "
            "what is the bond's fair price today? Give the amount in HKD to two decimals."
        )
    elif sub == "semiannual":
        q_text = (
            f"{issuer} has a {rem_years}-year bond with a face value of HK${par_s} and a coupon rate "
            f"of {c_s}% paid semi-annually. If the quoted yield to maturity is {y_s}% APR compounded "
            "semi-annually, what is the bond's fair price today? Give the amount in HKD to two decimals."
        )
    elif freq == 2:
        q_text = (
            f"Exactly {elapsed} years ago, {issuer} issued a {orig_years}-year bond with a face value "
            f"of HK${par_s} and a coupon rate of {c_s}% paid semi-annually. Today, immediately after a "
            f"coupon date, the quoted yield to maturity is {y_s}% APR compounded semi-annually. "
            "What is the bond's fair price today? Give the amount in HKD to two decimals."
        )
    else:
        q_text = (
            f"Exactly {elapsed} years ago, {issuer} issued a {orig_years}-year bond with a face value "
            f"of HK${par_s} and an annual coupon rate of {c_s}%, paid once per year. Today, immediately "
            f"after a coupon date, the market yield to maturity is {y_s}% per year. "
            "What is the bond's fair price today? Give the amount in HKD to two decimals."
        )

    period_word = "semi-annual periods" if freq == 2 else "annual periods"
    pv_c_s = quant.money(pv_c)
    pv_p_s = quant.money(pv_p)
    payments = [(t, c_per_s) for t in range(1, n)] + [(n, f"{c_per_s}+{int(par)}")]

    return {
        "topic_id": "ch06_bond_components_pricing",
        "drill": "calc",
        "question": q_text,
        "unit": "HKD",
        "answer": ans,
        "formula_keys": ("bond_price", "pv_annuity", "pv_lump"),
        "unlisted": (),
        "cue": (
            "Match coupon payment, periodic discount rate and remaining period count to the coupon frequency, "
            "then add PV(coupons) and PV(par) pinned at t=0."
        ),
        "alternatives": alts,
        "tvm_walkthrough": {
            "plot": (
                f"{n} remaining {period_word} ({rem_years} yr): HK${c_per_s} coupon at t=1..{n} "
                f"plus HK${par_s} par at t={n} (periodic rate {r_s}%)."
            ),
            "pin_tick": 0,
            "pin_note": (
                f"Ordinary annuity PV of {n} coupons (HK${pv_c_s}) and PV of HK${par_s} par "
                f"(HK${pv_p_s}) both pin at t=0."
            ),
            "subtotal": ans,
            "hop": 0,
            "hop_note": (
                f"Already at t=0 (0 hops): coupons valued over {n} remaining {period_word} "
                f"and par discounted {n} periods at {r_s}%."
            ),
            "target": 0,
            "timeline_spec": {
                "title": f"GE2260 · {'Semi-annual' if freq == 2 else 'Annual'} bond timeline",
                "unit": "HKD",
                "payments": payments,
                "pin": (0, f"Pin · {ans}"),
                "target": 0,
                "hop_label": f"PV(c) {pv_c_s} + PV(par) {pv_p_s}",
                "plot_text": f"{n} {period_word}: HK${c_per_s} at t=1..{n}, plus HK${par_s} par at t={n}.",
                "pin_text": f"PV(coupons) HK${pv_c_s} + PV(par) HK${pv_p_s} = HK${ans} at t=0.",
                "hop_text": f"Both components pin at t=0 at {r_s}%/period → HK${ans}.",
            },
        },
    }


def _ch06_zero_coupon(visit, short):
    """Ch 6 zero-coupon bond pricing (semi-annual & annual) and implied interest amortisation."""
    _check_visit(visit)
    j = visit - 1
    sub = ("semiannual_price", "annual_price", "implied_interest")[j % 3]
    k = j // 3

    issuer = BOND_ISSUERS[(j * 2 + k + 1) % len(BOND_ISSUERS)]
    par = (D(1000), D(2000), D(1000), D(5000))[(k + j) % 4]
    ytm_pct = (D(6), D(5), D(8), D(7), D(4), D(9))[(k * 2 + j) % 6]
    ytm = ytm_pct / D(100)
    par_s = _fmt_int(par)
    y_s = scenarios._rate_pct(ytm)

    if sub in ("semiannual_price", "annual_price"):
        freq = 2 if sub == "semiannual_price" else 1
        if freq == 2:
            years = (2 + (k % 3)) if short else (3 + (k % 4))
        else:
            years = (3 + (k % 3)) if short else (4 + (k % 6))
        n = years * freq
        r = ytm / D(freq)
        base = D(1) + r
        price = par / (base ** n)

        # Independent iterative one-period-at-a-time discounting cross-check.
        acc = par
        for _ in range(n):
            acc = acc / base
        if quant.money(acc) != quant.money(price):
            raise ArithmeticError("Zero-coupon bond cross-check failed.")

        ans = quant.money(price)
        alts = {}
        if freq == 2:
            quant.add_alt(alts, ans, "bond_forgot_semiannual", par / ((D(1) + ytm) ** years))
        else:
            quant.add_alt(alts, ans, "tvm_simple_instead_of_compound", par / (D(1) + r * D(n)))
        quant.add_alt(alts, ans, "tvm_hop_one_short", par / (base ** (n - 1)))
        quant.add_alt(alts, ans, "tvm_hop_one_extra", par / (base ** (n + 1)))
        quant.add_alt(alts, ans, "tvm_reverse_hop", par * (base ** n))

        r_s = scenarios._rate_pct(r)
        period_word = "semi-annual periods" if freq == 2 else "annual periods"
        if freq == 2:
            q_text = (
                f"{issuer} issues a {years}-year zero-coupon bond with a face value of HK${par_s}. "
                f"If the quoted yield to maturity is {y_s}% APR compounded semi-annually, "
                "what is the bond's fair price today? Give the amount in HKD to two decimals."
            )
        else:
            q_text = (
                f"{issuer} issues a {years}-year zero-coupon bond with a face value of HK${par_s}. "
                f"If the market yield to maturity is {y_s}% compounded annually, "
                "what is the bond's fair price today? Give the amount in HKD to two decimals."
            )

        return {
            "topic_id": "ch06_zero_coupon",
            "drill": "calc",
            "question": q_text,
            "unit": "HKD",
            "answer": ans,
            "formula_keys": ("zero_coupon", "pv_lump"),
            "unlisted": (),
            "cue": "A zero-coupon bond has only one cash flow (par at maturity); discount it by all compounding periods to t=0.",
            "alternatives": alts,
            "tvm_walkthrough": {
                "plot": f"Single HK${par_s} face-value payment at maturity t={n} ({period_word}); zero interim coupons.",
                "pin_tick": n,
                "pin_note": f"Single lump sum of HK${par_s} sits at t={n}.",
                "subtotal": quant.money(par),
                "hop": -n,
                "hop_note": f"Discount {n} {period_word} from t={n} to t=0 at {r_s}%/period: × {base}^(-{n}).",
                "target": 0,
                "timeline_spec": {
                    "title": "GE2260 · Zero-coupon bond timeline",
                    "unit": "HKD",
                    "payments": [(n, str(int(par)))],
                    "pin": (n, f"Par · {quant.money(par)}"),
                    "target": 0,
                    "hop_label": f"× {base} ^ (-{n})",
                    "plot_text": f"Zero coupons; HK${par_s} face value at t={n} ({years} yr).",
                    "pin_text": f"HK${quant.money(par)} maturity payment at t={n}.",
                    "hop_text": f"× {base} ^ (-{n}) → HK${ans} at t=0.",
                },
            },
        }

    # Implied interest (amortisation) in a given year: P_k - P_{k-1}
    freq = 2 if (k % 2 == 0) else 1
    years = (3 + (k % 2)) if short else (4 + (k % 3))
    yr_k = 1 if (k % 2 == 0) else (2 if years >= 3 else 1)
    if not short and k % 3 == 2 and years >= 4:
        yr_k = 3

    n_total = years * freq
    t_start = (yr_k - 1) * freq
    t_end = yr_k * freq
    rem_start = n_total - t_start
    rem_end = n_total - t_end
    r = ytm / D(freq)
    base = D(1) + r

    p_start = par / (base ** rem_start)
    p_end = par / (base ** rem_end)
    implied = p_end - p_start

    # Independent cross-check via EAR applied to beginning-of-year carrying price.
    ear = (base ** freq) - D(1)
    implied_check = p_start * ear
    if quant.money(implied) != quant.money(implied_check):
        raise ArithmeticError("Zero-coupon implied interest cross-check failed.")

    ans = quant.money(implied)
    p_start_s = quant.money(p_start)
    p_end_s = quant.money(p_end)
    alts = {}
    if freq == 2:
        p_start_ann = par / ((D(1) + ytm) ** (years - yr_k + 1))
        p_end_ann = par / ((D(1) + ytm) ** (years - yr_k))
        quant.add_alt(alts, ans, "bond_forgot_semiannual", p_end_ann - p_start_ann)
        quant.add_alt(alts, ans, "rate_apr_not_ear", p_start * ytm)
    # Shift both endpoints 1 period shorter / longer
    if rem_end >= 1:
        quant.add_alt(alts, ans, "tvm_hop_one_short", par / (base ** (rem_end - 1)) - par / (base ** (rem_start - 1)))
    quant.add_alt(alts, ans, "tvm_hop_one_extra", par / (base ** (rem_end + 1)) - par / (base ** (rem_start + 1)))
    quant.add_alt(alts, ans, "tvm_reverse_hop", par * (base ** rem_start) - par * (base ** rem_end))
    quant.add_alt(alts, ans, "tvm_at_subtotal", p_start)
    quant.add_alt(alts, ans, "tvm_at_subtotal", p_end)

    r_s = scenarios._rate_pct(r)
    period_word = "semi-annual periods" if freq == 2 else "annual periods"
    yr_label = f"year {yr_k}"
    if freq == 2:
        q_text = (
            f"{issuer} issues a {years}-year zero-coupon bond (face value HK${par_s}) priced to yield "
            f"{y_s}% APR compounded semi-annually. Assuming the yield remains unchanged, what is the "
            f"bond's implied interest (price amortisation) during {yr_label}? "
            "Give the amount in HKD to two decimals."
        )
    else:
        q_text = (
            f"{issuer} issues a {years}-year zero-coupon bond (face value HK${par_s}) priced to yield "
            f"{y_s}% compounded annually. Assuming the yield remains unchanged, what is the "
            f"bond's implied interest (price amortisation) during {yr_label}? "
            "Give the amount in HKD to two decimals."
        )

    return {
        "topic_id": "ch06_zero_coupon",
        "drill": "calc",
        "question": q_text,
        "unit": "HKD",
        "answer": ans,
        "formula_keys": ("zero_coupon", "pv_lump"),
        "unlisted": (),
        "cue": "Implied interest in year k equals the rise in carrying value P_k − P_(k−1) as maturity draws one year closer.",
        "alternatives": alts,
        "tvm_walkthrough": {
            "plot": (
                f"Single HK${par_s} par at t={n_total} ({period_word}); carrying values at "
                f"t={t_start} (HK${p_start_s}) and t={t_end} (HK${p_end_s})."
            ),
            "pin_tick": n_total,
            "pin_note": (
                f"Par HK${par_s} sits at t={n_total}; discounting {rem_start} periods gives HK${p_start_s} at t={t_start}, "
                f"and discounting {rem_end} periods gives HK${p_end_s} at t={t_end}."
            ),
            "subtotal": p_start_s,
            "hop": -rem_end,
            "hop_note": (
                f"Discount par at {r_s}%/period to t={t_start} and t={t_end}; "
                f"Year {yr_k} implied interest = HK${p_end_s} − HK${p_start_s} = HK${ans}."
            ),
            "target": t_end,
            "timeline_spec": {
                "title": "GE2260 · Zero-coupon implied interest",
                "unit": "HKD",
                "payments": [(n_total, str(int(par)))],
                "pin": (n_total, f"Par · {quant.money(par)}"),
                "target": t_end,
                "hop_label": f"P(t={t_end}) − P(t={t_start}) = {ans}",
                "plot_text": f"HK${par_s} par at t={n_total} ({years} yr, {period_word}).",
                "pin_text": f"P(t={t_start}) = HK${p_start_s}; P(t={t_end}) = HK${p_end_s}.",
                "hop_text": f"Year {yr_k} implied interest = HK${p_end_s} − HK${p_start_s} = HK${ans}.",
            },
        },
    }


def _ch06_ytm_coupon_relation(visit, short):
    """Ch 6 YTM vs coupon rate: discount, premium, par and YTM-shift repricing."""
    _check_visit(visit)
    j = visit - 1
    sub = ("ytm_above", "ytm_below", "ytm_equal", "ytm_shift")[j % 4]
    k = j // 4

    issuer = BOND_ISSUERS[(j * 5 + k) % len(BOND_ISSUERS)]
    par = (D(1000), D(1000), D(2000), D(5000))[(k + j) % 4]
    years = (2 + (k % 3)) if short else (3 + (k % 4))
    freq = 2
    n = years * freq
    c_pct = (D(6), D(5), D(7), D(8), D(4))[(k + j) % 5]
    c_rate = c_pct / D(100)
    c_per = par * c_rate / D(freq)

    shift_dir = None
    shift_delta = None
    y0_pct = c_pct
    if sub == "ytm_above":
        delta = (D(2), D(3), D(1), D(4))[k % 4]
        ytm_pct = c_pct + delta
        relation_note = "YTM > coupon rate, so the bond trades below par."
    elif sub == "ytm_below":
        delta = (D(2), D(1), D(3))[k % 3]
        ytm_pct = max(D(2), c_pct - delta)
        if ytm_pct >= c_pct:
            ytm_pct = c_pct - D(1)
        relation_note = "YTM < coupon rate, so the bond trades above par."
    elif sub == "ytm_equal":
        ytm_pct = c_pct
        relation_note = "YTM = coupon rate, so the bond trades exactly at par."
    else:
        shift_delta = (D(2), D(1), D(3))[k % 3]
        if k % 2 == 0:
            shift_dir = "rises"
            ytm_pct = y0_pct + shift_delta
            relation_note = "Higher YTM lowers the PV of fixed cash flows, pushing price below par."
        else:
            shift_dir = "falls"
            ytm_pct = max(D(2), y0_pct - shift_delta)
            if ytm_pct >= y0_pct:
                ytm_pct = y0_pct - D(1)
            shift_delta = y0_pct - ytm_pct
            relation_note = "Lower YTM raises the PV of fixed cash flows, pushing price above par."

    ytm = ytm_pct / D(100)
    r = ytm / D(freq)
    pv_c, pv_p, total = _bond_price_closed(par, c_per, r, n)
    cf_check = _bond_price_cf_sum(par, c_per, r, n)
    if quant.money(total) != quant.money(cf_check):
        raise ArithmeticError("YTM-coupon bond cross-check failed.")

    # Quantitative sanity check on YTM vs coupon relationship.
    if ytm > c_rate and not (total < par):
        raise ArithmeticError("Discount bond relation check failed.")
    if ytm < c_rate and not (total > par):
        raise ArithmeticError("Premium bond relation check failed.")
    if ytm == c_rate and quant.money(total) != quant.money(par):
        raise ArithmeticError("Par bond relation check failed.")

    ans = quant.money(total)
    alts = {}
    if ytm != c_rate:
        _, _, annual_wrong = _bond_price_closed(par, par * c_rate, ytm, years)
        quant.add_alt(alts, ans, "bond_forgot_semiannual", annual_wrong)
    quant.add_alt(alts, ans, "bond_omitted_par", pv_c)
    quant.add_alt(alts, ans, "bond_par_undiscounted", pv_c + par)
    pv_c_p1, _, tot_p1 = _bond_price_closed(par, c_per, r, n + 1)
    pv_c_m1, _, tot_m1 = _bond_price_closed(par, c_per, r, n - 1)
    quant.add_alt(alts, ans, "tvm_one_payment_extra", tot_p1)
    quant.add_alt(alts, ans, "tvm_one_payment_extra", pv_c_p1 + pv_p)
    quant.add_alt(alts, ans, "tvm_one_payment_missing", tot_m1)
    quant.add_alt(alts, ans, "tvm_one_payment_missing", pv_c_m1 + pv_p)
    if sub == "ytm_shift":
        wrong_y_pct = (y0_pct - shift_delta) if shift_dir == "rises" else (y0_pct + shift_delta)
        if wrong_y_pct > D(0):
            _, _, wrong_dir_price = _bond_price_closed(par, c_per, (wrong_y_pct / D(100)) / D(freq), n)
            quant.add_alt(alts, ans, "bond_wrong_ytm_direction", wrong_dir_price)

    par_s = _fmt_int(par)
    c_s = scenarios._rate_pct(c_rate)
    y_s = scenarios._rate_pct(ytm)
    r_s = scenarios._rate_pct(r)
    c_per_s = _compact_amount(c_per)

    if sub == "ytm_above":
        q_text = (
            f"A {years}-year {issuer} bond has a face value of HK${par_s} and a {c_s}% coupon rate "
            f"paid semi-annually. Market yields have moved higher so investors now require {y_s}% APR "
            "compounded semi-annually. Calculate the bond's fair price today. "
            "Give the amount in HKD to two decimals."
        )
    elif sub == "ytm_below":
        q_text = (
            f"A {years}-year {issuer} bond has a face value of HK${par_s} and a {c_s}% coupon rate "
            f"paid semi-annually. Market yields have declined so investors now require {y_s}% APR "
            "compounded semi-annually. Calculate the bond's fair price today. "
            "Give the amount in HKD to two decimals."
        )
    elif sub == "ytm_equal":
        q_text = (
            f"A {years}-year {issuer} bond has a face value of HK${par_s} and a {c_s}% coupon rate "
            f"paid semi-annually. Its required yield to maturity is exactly {y_s}% APR compounded "
            "semi-annually. Calculate the bond's fair price today. "
            "Give the amount in HKD to two decimals."
        )
    else:
        y0_s = scenarios._rate_pct(y0_pct / D(100))
        d_s = scenarios._rate_pct(shift_delta / D(100))
        pts_word = "percentage point" if shift_delta == D(1) else "percentage points"
        q_text = (
            f"A {years}-year {issuer} bond (face value HK${par_s}, {c_s}% coupon rate paid semi-annually) "
            f"initially traded at a yield to maturity of {y0_s}% APR compounded semi-annually. "
            f"Immediately afterwards, the required yield {shift_dir} by {d_s} {pts_word} to {y_s}% APR "
            "compounded semi-annually. What is the bond's new fair price? "
            "Give the amount in HKD to two decimals."
        )

    pv_c_s = quant.money(pv_c)
    pv_p_s = quant.money(pv_p)
    payments = [(t, c_per_s) for t in range(1, n)] + [(n, f"{c_per_s}+{int(par)}")]

    return {
        "topic_id": "ch06_ytm_coupon_relation",
        "drill": "calc",
        "question": q_text,
        "unit": "HKD",
        "answer": ans,
        "formula_keys": ("bond_price",),
        "unlisted": (),
        "cue": f"Bond price moves inversely with YTM: {relation_note}",
        "alternatives": alts,
        "tvm_walkthrough": {
            "plot": (
                f"{n} semi-annual periods ({years} yr): HK${c_per_s} coupon at t=1..{n} "
                f"plus HK${par_s} par at t={n} discounted at {r_s}%/period."
            ),
            "pin_tick": 0,
            "pin_note": (
                f"PV(coupons) HK${pv_c_s} + PV(par) HK${pv_p_s} = HK${ans} pinned at t=0. {relation_note}"
            ),
            "subtotal": ans,
            "hop": 0,
            "hop_note": f"Already at t=0 (0 hops) using periodic rate {r_s}% over {n} semi-annual periods.",
            "target": 0,
            "timeline_spec": {
                "title": "GE2260 · Bond price & YTM timeline",
                "unit": "HKD",
                "payments": payments,
                "pin": (0, f"Pin · {ans}"),
                "target": 0,
                "hop_label": f"PV(c) {pv_c_s} + PV(par) {pv_p_s}",
                "plot_text": f"{n} semi-annual periods: HK${c_per_s} at t=1..{n} and HK${par_s} par at t={n}.",
                "pin_text": f"HK${pv_c_s} + HK${pv_p_s} = HK${ans} at t=0 ({relation_note.rstrip('.')}).",
                "hop_text": f"Valued at {r_s}% per semi-annual period → HK${ans}.",
            },
        },
    }


def _ch07_performance_ratios(visit, short):
    """Ch 7 stock performance ratios: Dividend Yield, BV/share, NPM, ROE, EPS, P/E."""
    _check_visit(visit)
    j = visit - 1
    sub = ("div_yield", "bv_share", "npm", "roe", "eps", "pe_ratio")[j % 6]
    k = j // 6
    company = EQUITY_ISSUERS[(j * 3 + k) % len(EQUITY_ISSUERS)]
    pct_tail = "Give the rate as a percentage to two decimals (e.g. 6.14 for 6.14%)."

    alts = {}
    if sub == "div_yield":
        div = D("0.80") + D("0.20") * (k % 9)
        price = D(22 + 5 * ((k * 3 + 1) % 9))
        ratio = div / price
        ans_dec = ratio * D(100)
        check = (div * D(100)) / price
        if quant.money(ans_dec) != quant.money(check):
            raise ArithmeticError("Dividend yield cross-check failed.")
        ans = quant.pct_str(ratio)
        quant.add_alt(alts, ans, "rate_decimal_instead_of_percent", ratio)
        quant.add_alt(alts, ans, "ratio_inverted", price / div)
        quant.add_alt(alts, ans, "ratio_inverted", (price / div) * D(100))
        q_text = (
            f"{company} pays an annual dividend of HK${_fmt_dec(div)} per share and currently trades at "
            f"HK${_fmt_dec(price)} per share. What is the stock's dividend yield? {pct_tail}"
        )
        unit = "%"
        fkeys = ("div_yield",)
        cue = "Dividend Yield = Annual Dividend per Share / Share Price (express as a percentage)."

    elif sub == "bv_share":
        equity_m = D(140 + 37 * (k % 11))
        shares_m = D(7 + ((k * 3 + 2) % 13))
        from_bs = (not short) and (k % 2 == 0)
        if from_bs:
            liab_m = D(90 + 25 * (k % 7))
            assets_m = equity_m + liab_m
            bv = (assets_m - liab_m) / shares_m
            check = assets_m / shares_m - liab_m / shares_m
            q_text = (
                f"{company} reports total assets of HK${_fmt_int(assets_m)} million, total liabilities of "
                f"HK${_fmt_int(liab_m)} million and no preferred stock, with {int(shares_m)} million common "
                "shares outstanding. What is its book value per share? Give the amount in HKD to two decimals."
            )
        else:
            bv = equity_m / shares_m
            check = (equity_m * D(1000)) / (shares_m * D(1000))
            q_text = (
                f"{company} has common shareholders' equity of HK${_fmt_int(equity_m)} million and "
                f"{int(shares_m)} million common shares outstanding. What is its book value per share? "
                "Give the amount in HKD to two decimals."
            )
        if quant.money(bv) != quant.money(check):
            raise ArithmeticError("Book value per share cross-check failed.")
        ans = quant.money(bv)
        quant.add_alt(alts, ans, "ratio_inverted", shares_m / equity_m)
        unit = "HKD"
        fkeys = ("bv_share",)
        cue = "Book Value per Share = Common Shareholders' Equity (Assets − Liabilities) / Common Shares Outstanding."

    elif sub == "npm":
        sales_m = D(320 + 65 * (k % 9))
        ni_m = D(28 + 11 * ((k * 2 + 1) % 11))
        ratio = ni_m / sales_m
        check = (ni_m * D(100)) / sales_m
        if quant.money(ratio * D(100)) != quant.money(check):
            raise ArithmeticError("Net profit margin cross-check failed.")
        ans = quant.pct_str(ratio)
        quant.add_alt(alts, ans, "rate_decimal_instead_of_percent", ratio)
        quant.add_alt(alts, ans, "ratio_inverted", sales_m / ni_m)
        quant.add_alt(alts, ans, "ratio_inverted", (sales_m / ni_m) * D(100))
        q_text = (
            f"Over the past fiscal year, {company} recorded sales revenue of HK${_fmt_int(sales_m)} million "
            f"and net income of HK${_fmt_int(ni_m)} million. What is its net profit margin? {pct_tail}"
        )
        unit = "%"
        fkeys = ("npm",)
        cue = "Net Profit Margin = Net Income / Sales Revenue (express as a percentage)."

    elif sub == "roe":
        equity_m = D(210 + 45 * (k % 9))
        ni_m = D(25 + 9 * ((k * 3 + 1) % 10))
        ratio = ni_m / equity_m
        check = (ni_m * D(100)) / equity_m
        if quant.money(ratio * D(100)) != quant.money(check):
            raise ArithmeticError("ROE cross-check failed.")
        ans = quant.pct_str(ratio)
        quant.add_alt(alts, ans, "rate_decimal_instead_of_percent", ratio)
        quant.add_alt(alts, ans, "ratio_inverted", equity_m / ni_m)
        quant.add_alt(alts, ans, "ratio_inverted", (equity_m / ni_m) * D(100))
        q_text = (
            f"{company} generated net income of HK${_fmt_int(ni_m)} million on common shareholders' equity "
            f"of HK${_fmt_int(equity_m)} million. What is its return on equity (ROE)? {pct_tail}"
        )
        unit = "%"
        fkeys = ("roe",)
        cue = "Return on Equity (ROE) = Net Income / Common Shareholders' Equity (express as a percentage)."

    elif sub == "eps":
        has_pref = (not short) and (k % 2 == 1)
        shares_m = D(12 + 3 * (k % 9))
        pref_m = D(6 + 2 * (k % 5)) if has_pref else D(0)
        avail_m = D(45 + 13 * ((k * 2 + 1) % 10))
        ni_m = avail_m + pref_m
        eps = (ni_m - pref_m) / shares_m
        check = ni_m / shares_m - pref_m / shares_m
        if quant.money(eps) != quant.money(check):
            raise ArithmeticError("EPS cross-check failed.")
        ans = quant.money(eps)
        quant.add_alt(alts, ans, "ratio_inverted", shares_m / avail_m)
        if has_pref:
            q_text = (
                f"{company} reported net income of HK${_fmt_int(ni_m)} million, paid preferred stock "
                f"dividends of HK${_fmt_int(pref_m)} million, and has {int(shares_m)} million common "
                "shares outstanding. What are its earnings per share (EPS)? "
                "Give the amount in HKD to two decimals."
            )
        else:
            q_text = (
                f"{company} reported net income of HK${_fmt_int(ni_m)} million, has no preferred stock, "
                f"and has {int(shares_m)} million common shares outstanding. What are its earnings per share "
                "(EPS)? Give the amount in HKD to two decimals."
            )
        unit = "HKD"
        fkeys = ("eps",)
        cue = "EPS = (Net Income − Preferred Dividends) / Common Shares Outstanding."

    else:
        from_totals = (not short) and (k % 2 == 1)
        if from_totals:
            shares_m = D(10 + 4 * (k % 7))
            ni_m = D(32 + 11 * ((k * 2 + 3) % 8))
            price = D(28 + 6 * ((k * 3 + 1) % 9))
            eps = ni_m / shares_m
            pe = price / eps
            check = (price * shares_m) / ni_m
            q_text = (
                f"{company} trades at HK${_fmt_dec(price)} per share, reported net income of "
                f"HK${_fmt_int(ni_m)} million with no preferred stock, and has {int(shares_m)} million "
                "common shares outstanding. What is its price-to-earnings (P/E) ratio? "
                "Give the ratio to two decimals."
            )
        else:
            eps = D("1.40") + D("0.35") * (k % 9)
            price = D(18 + 7 * ((k * 3 + 2) % 9))
            pe = price / eps
            check = (price * D(100)) / (eps * D(100))
            q_text = (
                f"{company} trades at HK${_fmt_dec(price)} per share and reports earnings per share (EPS) "
                f"of HK${_fmt_dec(eps)}. What is its price-to-earnings (P/E) ratio? "
                "Give the ratio to two decimals."
            )
        if quant.money(pe) != quant.money(check):
            raise ArithmeticError("P/E ratio cross-check failed.")
        ans = quant.money(pe)
        quant.add_alt(alts, ans, "ratio_inverted", eps / price)
        quant.add_alt(alts, ans, "ratio_inverted", (eps / price) * D(100))
        unit = "ratio"
        fkeys = ("pe_ratio",)
        cue = "P/E Ratio = Market Price per Share / Earnings per Share (price in numerator, EPS in denominator)."

    return {
        "topic_id": "ch07_performance_ratios",
        "drill": "calc",
        "question": q_text,
        "unit": unit,
        "answer": ans,
        "formula_keys": fkeys,
        "unlisted": (),
        "cue": cue,
        "alternatives": alts,
        "tvm_walkthrough": None,
    }


def _ch07_stock_valuation_ddm(visit, short):
    """Ch 7 DDM: finite-horizon, zero-growth, Gordon (from D0), delayed, and multi-stage."""
    _check_visit(visit)
    j = visit - 1
    sub = ("finite", "zero_growth", "gordon", "delayed", "multistage")[j % 5]
    k = j // 5
    company = EQUITY_ISSUERS[(j * 5 + k) % len(EQUITY_ISSUERS)]

    if sub == "finite":
        n = (2 + (k % 2)) if short else (2 + (k % 3))
        r_pct = (D(8), D(9), D(10), D(11), D(12))[(k + j) % 5]
        r = r_pct / D(100)
        base = D(1) + r
        d1 = D("1.40") + D("0.25") * (k % 6)
        step = D("0.20") + D("0.10") * (k % 3)
        divs = [d1 + step * D(i) for i in range(n)]
        pn = D(30 + 6 * ((k * 3 + 1) % 8))

        pv_divs = sum(d_t / (base ** t) for t, d_t in enumerate(divs, 1))
        pv_pn = pn / (base ** n)
        total = pv_divs + pv_pn

        # Independent backwards Horner cross-check.
        acc = pn
        for d_t in reversed(divs):
            acc = (acc + d_t) / base
        if quant.money(acc) != quant.money(total):
            raise ArithmeticError("Finite-horizon DDM cross-check failed.")

        ans = quant.money(total)
        alts = {}
        quant.add_alt(alts, ans, "ddm_forgot_explicit_dividends", pv_pn)
        quant.add_alt(alts, ans, "ddm_omitted_selling_price", pv_divs)
        quant.add_alt(alts, ans, "ddm_over_discounted_terminal", pv_divs + pn / (base ** (n + 1)))
        quant.add_alt(alts, ans, "tvm_at_subtotal", sum(divs) + pn)
        quant.add_alt(alts, ans, "tvm_hop_one_extra", total / base)
        quant.add_alt(alts, ans, "tvm_hop_one_short", total * base)
        quant.add_alt(
            alts,
            ans,
            "tvm_reverse_hop",
            sum(d_t * (base ** t) for t, d_t in enumerate(divs, 1)) + pn * (base ** n),
        )

        r_s = scenarios._rate_pct(r)
        div_parts = [f"HK${_fmt_dec(d_t)} at year {t}" for t, d_t in enumerate(divs, 1)]
        div_prose = (
            f"{', '.join(div_parts[:-1])} and {div_parts[-1]}"
            if len(div_parts) > 1 else div_parts[0]
        )
        q_text = (
            f"You plan to buy {company} shares today and hold them for {n} years. Expected annual "
            f"dividends are {div_prose}, and you expect to sell the share at the end of year {n} for "
            f"HK${_fmt_dec(pn)}. If your required annual return is {r_s}%, what is the share worth today? "
            "Give the amount in HKD to two decimals."
        )
        pv_divs_s = quant.money(pv_divs)
        pv_pn_s = quant.money(pv_pn)
        payments = [(t, _fmt_dec(d_t)) for t, d_t in enumerate(divs[:-1], 1)] + [
            (n, f"{_fmt_dec(divs[-1])}+{int(pn)}")
        ]
        return {
            "topic_id": "ch07_stock_valuation_ddm",
            "drill": "calc",
            "question": q_text,
            "unit": "HKD",
            "answer": ans,
            "formula_keys": ("ddm_finite", "pv_lump"),
            "unlisted": (),
            "cue": "Discount every dividend D_1..D_N and the horizon selling price P_N individually to t=0.",
            "alternatives": alts,
            "tvm_walkthrough": {
                "plot": f"Dividends {div_prose}, plus selling price HK${_fmt_dec(pn)} at t={n}.",
                "pin_tick": 0,
                "pin_note": (
                    f"No single growth pin; discount each dividend (PV HK${pv_divs_s}) and "
                    f"P_{n} (PV HK${pv_pn_s}) to t=0."
                ),
                "subtotal": ans,
                "hop": 0,
                "hop_note": f"Hop each cash flow back t periods at {r_s}% and sum at t=0 → HK${ans}.",
                "target": 0,
                "timeline_spec": {
                    "title": "GE2260 · Finite-horizon DDM timeline",
                    "unit": "HKD",
                    "payments": payments,
                    "pin": None,
                    "target": 0,
                    "hop_label": f"Discount each CF at {r_s}% to t=0",
                    "plot_text": f"Dividends {div_prose}; selling price HK${_fmt_dec(pn)} at t={n}.",
                    "pin_text": f"PV(dividends) HK${pv_divs_s} + PV(P_{n}) HK${pv_pn_s}.",
                    "hop_text": f"Sum of discounted cash flows at t=0 → HK${ans}.",
                },
            },
        }

    if sub == "zero_growth":
        div = D("1.80") + D("0.30") * (k % 9)
        r_pct = (D(5), D(6), D(7), D(8), D(9), D(10))[(k + j) % 6]
        r = r_pct / D(100)
        base = D(1) + r
        total = div / r

        # Independent Bellman / one-step perpetuity identity: P_0 = (D + P_0) / (1 + r).
        check = (div + total) / base
        if quant.money(check) != quant.money(total):
            raise ArithmeticError("Zero-growth DDM cross-check failed.")

        ans = quant.money(total)
        alts = {}
        quant.add_alt(alts, ans, "tvm_pin_at_first_payment", total / base)
        quant.add_alt(alts, ans, "tvm_hop_one_short", total * base)
        quant.add_alt(alts, ans, "tvm_reverse_hop", div * r)

        div_s = _fmt_dec(div)
        r_s = scenarios._rate_pct(r)
        q_text = (
            f"{company} preferred stock pays a fixed annual dividend of HK${div_s} per share forever, "
            f"with the next dividend arriving 1 year from today. If investors require an annual return "
            f"of {r_s}%, what is the preferred stock's fair price today? Give the amount in HKD to two decimals."
        )
        return {
            "topic_id": "ch07_stock_valuation_ddm",
            "drill": "calc",
            "question": q_text,
            "unit": "HKD",
            "answer": ans,
            "formula_keys": ("ddm_zero_growth",),
            "unlisted": (),
            "cue": "Zero-growth / preferred stock is a level perpetuity: P_0 = D / r lands at t=0 (one tick before t=1).",
            "alternatives": alts,
            "tvm_walkthrough": {
                "plot": f"Constant perpetual dividend of HK${div_s}/year starting at t=1 (g = 0%).",
                "pin_tick": 0,
                "pin_note": f"P_0 = D / r = HK${div_s} / {r} = HK${ans} pins at t=0 (one tick before t=1).",
                "subtotal": ans,
                "hop": 0,
                "hop_note": "Already at t=0 (0 hops).",
                "target": 0,
                "timeline_spec": {
                    "title": "GE2260 · Zero-growth stock timeline",
                    "unit": "HKD",
                    "payments": [(1, div_s), (2, div_s), (3, div_s)],
                    "pin": (0, f"Pin · {ans}"),
                    "target": 0,
                    "hop_label": "Already at target",
                    "plot_text": f"Fixed HK${div_s} annual dividend starting at t=1 forever.",
                    "pin_text": f"D / r = HK${ans} pins at t=0.",
                    "hop_text": f"Already at t=0 → HK${ans}.",
                },
            },
        }

    if sub == "gordon":
        d0 = D("1.60") + D("0.30") * (k % 8)
        g_pct = (D(3), D(4), D(5), D(2), D(6))[k % 5]
        spread = (D(5), D(6), D(4), D(7), D(5))[(k + 1) % 5]
        r_pct = g_pct + spread
        g = g_pct / D(100)
        r = r_pct / D(100)
        base = D(1) + r

        d1 = d0 * (D(1) + g)
        total = d1 / (r - g)

        # Independent Bellman cross-check: P_0 = (D_1 + P_1) / (1 + r) with P_1 = D_2 / (r - g).
        d2 = d1 * (D(1) + g)
        p1 = d2 / (r - g)
        check = (d1 + p1) / base
        if quant.money(check) != quant.money(total):
            raise ArithmeticError("Gordon DDM cross-check failed.")

        ans = quant.money(total)
        alts = {}
        quant.add_alt(alts, ans, "ddm_used_d0_not_d1", d0 / (r - g))
        quant.add_alt(alts, ans, "ddm_used_sum_r_plus_g", d1 / (r + g))
        quant.add_alt(alts, ans, "ddm_used_d0_not_d1", d0 / (r + g))
        quant.add_alt(alts, ans, "ddm_used_sum_r_plus_g", d0 / (r + g))
        quant.add_alt(alts, ans, "tvm_pin_at_first_payment", total / base)

        d0_s = _fmt_dec(d0)
        d1_s = quant.money(d1)
        d2_s = quant.money(d2)
        d3_s = quant.money(d2 * (D(1) + g))
        g_s = scenarios._rate_pct(g)
        r_s = scenarios._rate_pct(r)
        q_text = (
            f"{company} just paid an annual dividend of HK${d0_s} per share. Dividends are expected "
            f"to grow forever at {g_s}% per year. If investors require an annual return of {r_s}%, "
            "what is the stock's fair price today? Give the amount in HKD to two decimals."
        )
        return {
            "topic_id": "ch07_stock_valuation_ddm",
            "drill": "calc",
            "question": q_text,
            "unit": "HKD",
            "answer": ans,
            "formula_keys": ("gordon",),
            "unlisted": (),
            "cue": "When given D_0 just paid, first grow it to D_1 = D_0(1+g); P_0 = D_1 / (r − g) pins at t=0.",
            "alternatives": alts,
            "tvm_walkthrough": {
                "plot": f"D_0 = HK${d0_s} just paid; growing stream starts at t=1 with D_1 = HK${d1_s} (g = {g_s}%).",
                "pin_tick": 0,
                "pin_note": (
                    f"Compute D_1 = D_0(1+g) = HK${d1_s}; Gordon P_0 = D_1 / (r − g) = HK${ans} "
                    "pins at t=0 (one tick before t=1)."
                ),
                "subtotal": ans,
                "hop": 0,
                "hop_note": "Already at t=0 (0 hops).",
                "target": 0,
                "timeline_spec": {
                    "title": "GE2260 · Constant-growth DDM timeline",
                    "unit": "HKD",
                    "payments": [(1, d1_s), (2, d2_s), (3, d3_s)],
                    "pin": (0, f"Pin · {ans}"),
                    "target": 0,
                    "hop_label": "Already at target",
                    "plot_text": f"D_1 = HK${d1_s} at t=1 growing at {g_s}%/yr forever (from D_0 = HK${d0_s}).",
                    "pin_text": f"P_0 = D_1/(r−g) = HK${ans} pins at t=0.",
                    "hop_text": f"Already at t=0 → HK${ans}.",
                },
            },
        }

    if sub == "delayed":
        pin_k = (2 + (k % 2)) if short else (2 + (k % 3))
        first_t = pin_k + 1
        d_first = D("1.80") + D("0.40") * (k % 7)
        g_pct = (D(3), D(4), D(5), D(2))[k % 4]
        spread = (D(5), D(6), D(7), D(5))[(k + 2) % 4]
        r_pct = g_pct + spread
        g = g_pct / D(100)
        r = r_pct / D(100)
        base = D(1) + r

        p_pin = d_first / (r - g)
        total = p_pin / (base ** pin_k)

        # Independent cross-check: pin at t = first_t via (D_first + P_first) and discount first_t periods.
        p_first = (d_first * (D(1) + g)) / (r - g)
        check = (d_first + p_first) / (base ** first_t)
        if quant.money(check) != quant.money(total):
            raise ArithmeticError("Delayed DDM cross-check failed.")

        ans = quant.money(total)
        p_pin_s = quant.money(p_pin)
        alts = {}
        quant.add_alt(alts, ans, "ddm_over_discounted_terminal", p_pin / (base ** first_t))
        quant.add_alt(alts, ans, "ddm_hop_omitted", p_pin)
        quant.add_alt(alts, ans, "tvm_reverse_hop", p_pin * (base ** pin_k))
        quant.add_alt(alts, ans, "ddm_used_sum_r_plus_g", (d_first / (r + g)) / (base ** pin_k))
        quant.add_alt(alts, ans, "tvm_hop_one_short", p_pin / (base ** (pin_k - 1)))

        d_first_s = _fmt_dec(d_first)
        d_next_s = quant.money(d_first * (D(1) + g))
        g_s = scenarios._rate_pct(g)
        r_s = scenarios._rate_pct(r)
        q_text = (
            f"{company} will pay no dividends for the next {pin_k} years. It plans to pay its first "
            f"annual dividend of HK${d_first_s} per share at the end of year {first_t}, after which "
            f"dividends are expected to grow forever at {g_s}% per year. If the required annual return "
            f"is {r_s}%, what is the stock's fair price today? Give the amount in HKD to two decimals."
        )
        return {
            "topic_id": "ch07_stock_valuation_ddm",
            "drill": "calc",
            "question": q_text,
            "unit": "HKD",
            "answer": ans,
            "formula_keys": ("gordon", "pv_lump"),
            "unlisted": (),
            "cue": f"Gordon P_{pin_k} = D_{first_t} / (r − g) pins at t={pin_k} (one tick before t={first_t}); hop -{pin_k} periods to t=0.",
            "alternatives": alts,
            "tvm_walkthrough": {
                "plot": (
                    f"No dividends at t=1..{pin_k}; growing stream starts at t={first_t} with "
                    f"D_{first_t} = HK${d_first_s} (g = {g_s}%)."
                ),
                "pin_tick": pin_k,
                "pin_note": (
                    f"Terminal value P_{pin_k} = D_{first_t} / (r − g) = HK${p_pin_s} "
                    f"pins at t={pin_k} (one period before t={first_t})."
                ),
                "subtotal": p_pin_s,
                "hop": -pin_k,
                "hop_note": f"Hop -{pin_k} periods from t={pin_k} to t=0 at {r_s}%: × {base}^(-{pin_k}) → HK${ans}.",
                "target": 0,
                "timeline_spec": {
                    "title": "GE2260 · Delayed constant-growth DDM",
                    "unit": "HKD",
                    "payments": [(first_t, d_first_s), (first_t + 1, d_next_s)],
                    "pin": (pin_k, f"Pin P{pin_k} · {p_pin_s}"),
                    "target": 0,
                    "hop_label": f"× {base} ^ (-{pin_k})",
                    "plot_text": f"No dividends t=1..{pin_k}; D_{first_t} = HK${d_first_s} at t={first_t}, growing at {g_s}% forever.",
                    "pin_text": f"P_{pin_k} = D_{first_t}/(r−g) = HK${p_pin_s} pins at t={pin_k}.",
                    "hop_text": f"× {base} ^ (-{pin_k}) → HK${ans} at t=0.",
                },
            },
        }

    # Multi-stage DDM: explicit D_1..D_N, then constant growth g from D_{N+1} = D_N*(1+g).
    n = 2 if short else (2 + (k % 2))
    d1 = D("1.50") + D("0.30") * (k % 6)
    step = D("0.40") + D("0.10") * (k % 3)
    divs = [d1 + step * D(i) for i in range(n)]
    g_pct = (D(3), D(4), D(5), D(2))[k % 4]
    spread = (D(6), D(5), D(7), D(6))[(k + 1) % 4]
    r_pct = g_pct + spread
    g = g_pct / D(100)
    r = r_pct / D(100)
    base = D(1) + r

    d_next = divs[-1] * (D(1) + g)
    p_n = d_next / (r - g)
    pv_divs = sum(d_t / (base ** t) for t, d_t in enumerate(divs, 1))
    pv_pn = p_n / (base ** n)
    total = pv_divs + pv_pn

    # Independent cross-check: expand one additional explicit dividend D_{N+1} and pin P_{N+1} at t=N+1.
    p_n_plus_1 = (d_next * (D(1) + g)) / (r - g)
    acc = p_n_plus_1
    for d_t in reversed(list(divs) + [d_next]):
        acc = (acc + d_t) / base
    if quant.money(acc) != quant.money(total):
        raise ArithmeticError("Multi-stage DDM cross-check failed.")

    ans = quant.money(total)
    p_n_s = quant.money(p_n)
    pv_divs_s = quant.money(pv_divs)
    pv_pn_s = quant.money(pv_pn)
    d_next_s = quant.money(d_next)

    alts = {}
    quant.add_alt(alts, ans, "ddm_over_discounted_terminal", pv_divs + p_n / (base ** (n + 1)))
    quant.add_alt(alts, ans, "ddm_hop_omitted", p_n)
    quant.add_alt(alts, ans, "ddm_hop_omitted", pv_divs + p_n)
    quant.add_alt(alts, ans, "ddm_forgot_explicit_dividends", pv_pn)
    quant.add_alt(alts, ans, "ddm_used_d0_not_d1", pv_divs + (divs[-1] / (r - g)) / (base ** n))
    quant.add_alt(alts, ans, "ddm_used_sum_r_plus_g", pv_divs + (d_next / (r + g)) / (base ** n))
    quant.add_alt(alts, ans, "tvm_hop_one_short", pv_divs + p_n / (base ** (n - 1)))

    g_s = scenarios._rate_pct(g)
    r_s = scenarios._rate_pct(r)
    div_parts = [f"HK${_fmt_dec(d_t)} at year {t}" for t, d_t in enumerate(divs, 1)]
    div_prose = f"{', '.join(div_parts[:-1])} and {div_parts[-1]}"
    q_text = (
        f"{company} is expected to pay annual dividends of {div_prose}. After year {n}, dividends are "
        f"expected to grow forever at a constant rate of {g_s}% per year. If investors require an annual "
        f"return of {r_s}%, what is the stock's fair price today? Give the amount in HKD to two decimals."
    )
    payments = [(t, _fmt_dec(d_t)) for t, d_t in enumerate(divs, 1)] + [(n + 1, d_next_s)]

    return {
        "topic_id": "ch07_stock_valuation_ddm",
        "drill": "calc",
        "question": q_text,
        "unit": "HKD",
        "answer": ans,
        "formula_keys": ("gordon", "pv_lump"),
        "unlisted": (),
        "cue": (
            f"Plot explicit D_1..D_{n}, pin terminal value P_{n} = D_{n+1} / (r − g) at t={n}, "
            f"then hop P_{n} by -{n} periods and add PV(D_1..D_{n})."
        ),
        "alternatives": alts,
        "tvm_walkthrough": {
            "plot": (
                f"Explicit dividends {div_prose}; constant {g_s}% growth starts with "
                f"D_{n+1} = D_{n}(1+g) = HK${d_next_s} at t={n+1}."
            ),
            "pin_tick": n,
            "pin_note": (
                f"Terminal value P_{n} = D_{n+1} / (r − g) = HK${p_n_s} "
                f"pins at t={n} (one tick before D_{n+1} at t={n+1})."
            ),
            "subtotal": p_n_s,
            "hop": -n,
            "hop_note": (
                f"Hop P_{n} by -{n} periods (HK${pv_pn_s}) and discount explicit dividends "
                f"D_1..D_{n} (HK${pv_divs_s}) to t=0 → HK${ans}."
            ),
            "target": 0,
            "timeline_spec": {
                "title": "GE2260 · Multi-stage DDM timeline",
                "unit": "HKD",
                "payments": payments,
                "pin": (n, f"Pin P{n} · {p_n_s}"),
                "target": 0,
                "hop_label": f"× {base}^(-{n}) + PV(D1..D{n})",
                "plot_text": f"Explicit {div_prose}; constant {g_s}% growth from D_{n+1} = HK${d_next_s} at t={n+1}.",
                "pin_text": f"P_{n} = D_{n+1}/(r−g) = HK${p_n_s} pins at t={n}.",
                "hop_text": f"PV(D1..D{n}) HK${pv_divs_s} + PV(P_{n}) HK${pv_pn_s} = HK${ans} at t=0.",
            },
        },
    }


GENERATORS = {
    "ch06_bond_components_pricing": _ch06_bond_components_pricing,
    "ch06_zero_coupon": _ch06_zero_coupon,
    "ch06_ytm_coupon_relation": _ch06_ytm_coupon_relation,
    "ch07_performance_ratios": _ch07_performance_ratios,
    "ch07_stock_valuation_ddm": _ch07_stock_valuation_ddm,
}

# Import after GENERATORS and OBS_CATALOGUE exist so importing either module first registers cleanly.
import quant  # noqa: E402
