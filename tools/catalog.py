"""Nine-chapter, 40-topic GE2260 course catalog (original academic taxonomy only).

Never store official slide numbers, assignment identifiers, exam questions or
semester-specific formula-sheet numbering here.
"""

UNLISTED_FORMULAS = {
    "annuity_due": "UNLISTED — MEMORIZE: multiply ordinary annuity PV/FV by (1+r), or hop +1 period.",
    "margin_call": "UNLISTED — MEMORIZE: P_call = P0 * (1 - IM) / (1 - MM).",
    "real_fx": "UNLISTED — MEMORIZE: Real FX = Nominal FX * (P_domestic / P_foreign).",
}

CHAPTERS = {
    1: ("Financial Management and Money", "notes/01-financial-management.md"),
    2: ("Time Value of Money: Lump Sums", "notes/02-tvm-lump-sums.md"),
    3: ("Time Value of Money: Multiple Cash Flows and Loans", "notes/03-time-value-of-money.md"),
    4: ("Interest Rates, Consumer Loans and Inflation", "notes/04-interest-rates-and-loans.md"),
    5: ("Financial Markets, Margin Trading and Investor Behaviour", "notes/05-financial-markets-and-margin.md"),
    6: ("Bond Valuation and Interest Rate Risk", "notes/06-bonds.md"),
    7: ("Stock Valuation, Ratios and Market Efficiency", "notes/07-stock-valuation-and-emh.md"),
    8: ("Risk, Return and Portfolio Diversification", "notes/08-risk-and-returns.md"),
    9: ("International Finance and Exchange Rates", "notes/09-international-finance-and-fx.md"),
}


def _topic(tid, chapter, title, status, drills=(), tvm=False, formulas=(), unlisted=(), section=""):
    return {
        "id": tid,
        "chapter": chapter,
        "title": title,
        "status": status,
        "drills": tuple(drills),
        "tvm": tvm,
        "formulas": tuple(formulas),
        "unlisted": tuple(unlisted),
        "note": CHAPTERS[chapter][1],
        "section": section or title,
    }


# 9 chapters, 40 topics total: 32 assessed, 5 buildup prerequisites, 3 excluded.
TOPIC_LIST = (
    # Chapter 1 (6 topics: 4 assessed, 2 prereq)
    _topic("ch01_intro_why_study", 1, "Definition of finance and purpose", "prereq",
           section="What finance studies"),
    _topic("ch01_finance_areas_corp_goal", 1, "Four finance areas and corporate goal", "assessed",
           drills=("mcq", "tf"), section="Finance areas and corporate goal"),
    _topic("ch01_legal_forms", 1, "Legal forms of business and limited liability", "assessed",
           drills=("mcq", "tf"), section="Legal forms of business"),
    _topic("ch01_principal_agent", 1, "Principal-agent problem and governance", "assessed",
           drills=("mcq", "tf"), section="Principal-agent problem"),
    _topic("ch01_money_basics", 1, "Functions of money, M1 vs M2 and payment tools", "assessed",
           drills=("mcq", "tf"), section="Money, M1 and M2"),
    _topic("ch01_bitcoin_merchants", 1, "Evaluating digital tokens against money functions", "prereq",
           section="Money, M1 and M2"),

    # Chapter 2 (2 topics: 1 assessed, 1 prereq)
    _topic("ch02_intuition_timelines", 2, "Simple vs compound interest and timelines", "prereq",
           tvm=True, section="Simple vs compound interest"),
    _topic("ch02_lump_sum_4vars", 2, "Lump-sum FV, PV, solving for rate and periods", "assessed",
           drills=("calc", "mcq", "tf"), tvm=True, formulas=("fv_lump", "pv_lump"),
           section="Lump-sum equation and four variables"),

    # Chapter 3 (5 topics: 3 assessed, 1 prereq, 1 excluded)
    _topic("ch03_uneven_cf", 3, "Future and present value of uneven cash-flow streams", "assessed",
           drills=("calc",), tvm=True, formulas=("fv_lump", "pv_lump"),
           section="Uneven cash flows"),
    _topic("ch03_annuities_perpetuity", 3, "Ordinary annuities, deferred annuities, annuities due and perpetuities", "assessed",
           drills=("calc", "mcq", "tf"), tvm=True,
           formulas=("fv_annuity", "pv_annuity", "perpetuity"), unlisted=("annuity_due",),
           section="Plot → Pin → Hop"),
    _topic("ch03_loan_methods_amort", 3, "Loan payment methods, outstanding balance and amortisation", "assessed",
           drills=("calc", "mcq", "tf"), tvm=True,
           formulas=("pv_annuity", "pv_lump"), section="Outstanding loan balance"),
    _topic("ch03_lottery_problem", 3, "Implied return on multi-year payout games", "excluded",
           section="Plot → Pin → Hop"),
    _topic("ch03_ten_tvm_points", 3, "Core TVM timeline rules and sign conventions", "prereq",
           tvm=True, section="Plot → Pin → Hop"),

    # Chapter 4 (6 topics: 4 assessed, 1 prereq, 1 excluded)
    _topic("ch04_apr_ear_compounding", 4, "APR vs EAR, periodic rates and compounding frequency", "assessed",
           drills=("calc", "mcq", "tf"), tvm=True, formulas=("periodic_rate", "ear"),
           section="APR, periodic rate and EAR"),
    _topic("ch04_consumer_loans", 4, "Single-payment discount loans and add-on instalment APR", "assessed",
           drills=("calc", "mcq"), tvm=False,
           formulas=("simple_interest", "discount_loan", "addon_apr"),
           section="Consumer loans and add-on APR"),
    _topic("ch04_opportunity_cost", 4, "Opportunity cost as the discount rate", "prereq",
           formulas=("perpetuity",), section="APR, periodic rate and EAR"),
    _topic("ch04_nominal_real_fisher", 4, "Inflation, Fisher effect and nominal vs real cash flows", "assessed",
           drills=("calc", "mcq", "tf"), tvm=True, formulas=("fisher", "pv_lump", "fv_lump"),
           section="Inflation and the Fisher effect"),
    _topic("ch04_risk_free_premiums", 4, "Nominal risk-free rate and interest rate premiums", "assessed",
           drills=("calc", "mcq", "tf"), tvm=False, formulas=("risk_free",),
           section="Nominal rates and risk premiums"),
    _topic("ch04_us_history_charts", 4, "Historical interest rate and inflation charts", "excluded",
           section="Inflation and the Fisher effect"),

    # Chapter 5 (5 topics: 4 assessed, 1 excluded)
    _topic("ch05_invest_vs_spec_types", 5, "Investing vs speculating and asset classes", "assessed",
           drills=("mcq", "tf"), section="Investing, speculating and securities"),
    _topic("ch05_markets_mechanics", 5, "Primary/secondary markets, dealers, orders and short selling", "assessed",
           drills=("mcq", "tf"), section="Market structure and orders"),
    _topic("ch05_margin_trading", 5, "Buying on margin and margin call price", "assessed",
           drills=("calc", "mcq"), tvm=False, unlisted=("margin_call",),
           section="Buying on margin"),
    _topic("ch05_risk_attitude_biases", 5, "Risk attitude, diversification concept and behavioural biases", "assessed",
           drills=("mcq", "tf"), section="Risk attitude and behavioural biases"),
    _topic("ch05_info_sources", 5, "Public financial information portals and reports", "excluded",
           section="Market structure and orders"),

    # Chapter 6 (4 topics: 4 assessed)
    _topic("ch06_bond_components_pricing", 6, "Coupon bond pricing (annual, semi-annual and after issue)", "assessed",
           drills=("calc", "mcq"), tvm=True, formulas=("bond_price", "pv_annuity", "pv_lump"),
           section="Coupon bond pricing"),
    _topic("ch06_zero_coupon", 6, "Zero-coupon bond pricing and implied interest amortisation", "assessed",
           drills=("calc", "mcq"), tvm=True, formulas=("zero_coupon", "pv_lump"),
           section="Zero-coupon bonds"),
    _topic("ch06_ytm_coupon_relation", 6, "YTM vs coupon rate and discount, par and premium bonds", "assessed",
           drills=("mcq", "tf", "calc"), tvm=True, formulas=("bond_price",),
           section="YTM, coupon rate and price"),
    _topic("ch06_risks_ratings_features", 6, "Bond risks, credit ratings and embedded features", "assessed",
           drills=("mcq", "tf"), section="Bond risks, ratings and features"),

    # Chapter 7 (5 topics: 5 assessed)
    _topic("ch07_stock_characteristics", 7, "Common stock rights and preferred stock features", "assessed",
           drills=("mcq", "tf"), section="Common and preferred stock"),
    _topic("ch07_performance_ratios", 7, "Stock performance measures (yield, BV/share, NPM, ROE, EPS, P/E)", "assessed",
           drills=("calc", "mcq"), tvm=False,
           formulas=("div_yield", "bv_share", "npm", "roe", "eps", "pe_ratio"),
           section="Key performance ratios"),
    _topic("ch07_stock_valuation_ddm", 7, "Dividend discount models (finite, zero-growth, Gordon, delayed, multi-stage)", "assessed",
           drills=("calc", "mcq"), tvm=True,
           formulas=("ddm_finite", "ddm_zero_growth", "gordon", "ear", "pv_lump"),
           section="Dividend discount models"),
    _topic("ch07_ddm_shortcomings", 7, "Limits of dividend valuation and disappearing dividends", "assessed",
           drills=("tf", "mcq"), section="DDM limitations"),
    _topic("ch07_emh", 7, "Efficient markets (operational vs informational, weak/semi-strong/strong)", "assessed",
           drills=("mcq", "tf"), section="Efficient market hypothesis"),

    # Chapter 8 (4 topics: 4 assessed)
    _topic("ch08_hpr_ear_averages", 8, "Holding period return, annualisation and arithmetic vs geometric mean", "assessed",
           drills=("calc", "mcq"), tvm=False, formulas=("hpr", "ear", "arith_mean", "geom_mean"),
           section="Returns and mean return"),
    _topic("ch08_hist_risk_normal", 8, "Historical variance (T-1), standard deviation and empirical rule", "assessed",
           drills=("calc", "mcq", "tf"), tvm=False, formulas=("hist_var",),
           section="Historical volatility and normal rule"),
    _topic("ch08_prob_expected_return_risk", 8, "Probability distributions, expected return, risk and dominance", "assessed",
           drills=("calc", "mcq"), tvm=False, formulas=("prob_er", "prob_var"),
           section="Expected return from scenarios"),
    _topic("ch08_portfolio_diversification", 8, "Two-asset portfolio return, covariance, correlation, risk and diversification", "assessed",
           drills=("calc", "mcq", "tf"), tvm=False,
           formulas=("port_er", "cov_ab", "corr_ab", "port_var"),
           section="Two-asset portfolios"),

    # Chapter 9 (3 topics: 3 assessed)
    _topic("ch09_fx_systems_equilibrium", 9, "FX markets, floating vs fixed regimes and supply/demand", "assessed",
           drills=("mcq", "tf"), section="FX markets and regimes"),
    _topic("ch09_real_fx_rate", 9, "Real exchange rate formula and competitiveness", "assessed",
           drills=("calc", "mcq"), tvm=False, unlisted=("real_fx",),
           section="Real exchange rate"),
    _topic("ch09_ppp_long_run", 9, "Purchasing power parity and short-run vs long-run FX drivers", "assessed",
           drills=("mcq", "tf"), section="PPP and FX determinants"),
)

TOPICS = {item["id"]: item for item in TOPIC_LIST}
ASSESSED_IDS = tuple(item["id"] for item in TOPIC_LIST if item["status"] == "assessed")


def topic(topic_id):
    if topic_id not in TOPICS:
        raise ValueError(f"Unknown GE2260 topic: {topic_id}")
    return TOPICS[topic_id]


def parse_chapters(spec):
    """Parse 'all' or comma/range specs like '2,3,6-7' into sorted chapter ints 1..9."""
    if isinstance(spec, list):
        nums = spec
    elif isinstance(spec, str):
        text = spec.strip().lower()
        if not text:
            raise ValueError("Specify chapters such as 'all' or '2,3,6-7'.")
        if text == "all":
            return list(CHAPTERS)
        nums = []
        for part in text.split(","):
            piece = part.strip()
            if "-" in piece:
                pieces = piece.split("-")
                if len(pieces) != 2 or not all(p.strip().isdigit() for p in pieces):
                    raise ValueError(f"Invalid chapter range: {piece}")
                lo, hi = int(pieces[0]), int(pieces[1])
                if lo > hi or lo < 1 or hi > 9:
                    raise ValueError(f"Chapter range out of bounds (1-9): {piece}")
                nums.extend(range(lo, hi + 1))
            elif piece.isdigit():
                nums.append(int(piece))
            else:
                raise ValueError(f"Invalid chapter number: {piece}")
    else:
        raise ValueError("Chapters must be 'all' or a comma-separated list of 1-9.")
    if not nums or any(type(c) is not int or c not in CHAPTERS for c in nums):
        raise ValueError("Chapters must be integers from 1 to 9.")
    return sorted(set(nums))


def in_scope_topics(chapters):
    allowed = set(parse_chapters(chapters))
    return tuple(item for item in TOPIC_LIST if item["status"] == "assessed" and item["chapter"] in allowed)


def formula_keys_for(chapters):
    """Return ordered canonical listed formula keys referenced by assessed topics in scope."""
    seen = []
    for item in in_scope_topics(chapters):
        for key in item["formulas"]:
            if key not in seen:
                seen.append(key)
    return tuple(seen)
