"""Full-course audited Section B True/False bank for GE2260 (Chapters 1-9, 22 assessed TF topics).

All items are 100% independently authored with strict <=3-sentence, 3-mark rubrics.
Never store official formula-sheet numbers, slide references, or copyrighted items here.
"""

OBS_CATALOGUE = {
    # Chapter 1
    "tf_corp_profit_vs_wealth": (
        "CORP.GOAL.PROFIT_LIMIT",
        "Missed why short-term accounting profit diverges from shareholder wealth maximization.",
        "Which key factors (cash-flow timing, risk, long-term value) does one-year net income omit?"),
    "tf_corp_cap_budgeting": (
        "CORP.DECISION.CAP_BUDGET",
        "Confused capital budgeting with capital structure or working capital management.",
        "Which corporate finance decision evaluates long-term projects and capital assets?"),
    "tf_corp_limited_liability": (
        "CORP.LEGAL.LIMITED_LIAB",
        "Missed how corporate separate legal personality protects shareholders' personal assets.",
        "When a corporation defaults on debts, what is the maximum amount a shareholder can lose?"),
    "tf_partnership_unlimited": (
        "CORP.LEGAL.GENERAL_PARTNER",
        "Understated general partners' unlimited personal liability for partnership debts.",
        "In a general partnership, are partners' personal assets shielded from unpaid business debts?"),
    "tf_agency_fixed_salary": (
        "CORP.AGENCY.FIXED_PAY",
        "Assumed a large fixed salary aligns managerial incentives with share value.",
        "Why might a fixed cash salary alone fail to motivate managers to maximize share price?"),
    "tf_agency_takeover_discipline": (
        "CORP.AGENCY.TAKEOVER",
        "Missed how the market for corporate control disciplines underperforming management.",
        "What can outside buyers or rival shareholders do if poor management depresses share price?"),
    "tf_money_m2_broader": (
        "MONEY.AGGREGATE.M2_SCOPE",
        "Missed how M2 extends M1 with less-liquid near-money deposits.",
        "Which deposit balances are added to M1 to form M2, and how does liquidity compare?"),
    "tf_money_credit_card": (
        "MONEY.PAYMENT.CREDIT_CARD",
        "Counted credit card balances or limits as part of the M1 money supply.",
        "Why is paying with a credit card a short-term loan rather than a transfer of M1 money?"),

    # Chapter 2
    "tf_lump_simple_vs_compound": (
        "TVM.LUMP.COMPOUND_ADV",
        "Reversed the comparison between simple and compound interest for n >= 2 and r > 0.",
        "When n > 1 and r > 0, why does compounding always beat simple interest?"),
    "tf_lump_rate_pv_inverse": (
        "TVM.LUMP.PV_DISCOUNT",
        "Missed the inverse link between the discount rate r and present value PV.",
        "In PV = FV / (1 + r)^n, how does raising r change the denominator and PV?"),

    # Chapter 3
    "tf_annuity_due_value": (
        "TVM.DUE.COMPARISON",
        "Missed why beginning-of-period payments earn one extra period of interest.",
        "With r > 0, why is an annuity due strictly worth more than an identical ordinary annuity?"),
    "tf_perpetuity_finite_pin": (
        "TVM.PERP.CONVERGENCE",
        "Missed why an infinite level payment stream has finite value C / r one period before payment 1.",
        "Why do distant perpetual payments shrink to a finite sum C / r, and at which date does C / r land?"),
    "tf_amort_interest_trend": (
        "TVM.LOAN.AMORT_TREND",
        "Missed how interest and principal shares evolve over an amortising loan.",
        "As outstanding principal falls after each payment, what happens to the interest portion?"),
    "tf_amort_midpoint_balance": (
        "TVM.LOAN.MIDPOINT",
        "Assumed half of the loan principal is repaid by the midpoint of an amortising loan.",
        "Because early payments carry heavier interest, is more or less than half the principal still unpaid at the midpoint?"),

    # Chapter 4
    "tf_apr_eq_ear_monthly": (
        "RATE.EAR.VS_APR",
        "Equated stated APR with EAR despite intra-year monthly compounding.",
        "When a positive APR compounds 12 times per year, why is EAR strictly greater than APR?"),
    "tf_ear_monthly_root": (
        "RATE.EAR.PERIODIC_ROOT",
        "Divided EAR by 12 instead of taking the twelfth root for monthly payments.",
        "Why does EAR / 12 overstate the true monthly effective rate when interest compounds monthly?"),
    "tf_fisher_pv_consistency": (
        "RATE.FISHER.PV_INVARIANCE",
        "Missed that matching nominal-to-nominal and real-to-real discounting produce identical PVs.",
        "Why does the inflation factor (1 + h)^t cancel out when you match nominal cash flows with the nominal rate?"),
    "tf_fisher_negative_real": (
        "RATE.FISHER.NEG_REAL",
        "Missed that real return is negative whenever inflation exceeds the nominal return.",
        "If prices rise 8% while your nominal balance grows only 6%, can your purchasing power increase?"),
    "tf_mrp_maturity_link": (
        "RATE.PREMIUM.MATURITY",
        "Missed why longer-maturity bonds demand a higher maturity risk premium.",
        "How does longer maturity affect a bond's price sensitivity to interest-rate changes?"),
    "tf_tbill_nonzero_nominal": (
        "RATE.RF.COMPONENTS",
        "Assumed zero default risk implies a zero nominal risk-free rate on T-bills.",
        "Even with zero default risk, which two base components make a T-bill's nominal yield positive?"),

    # Chapter 5
    "tf_money_market_maturity": (
        "MKT.CLASS.MONEY_TERM",
        "Confused short-term money-market debt with long-term capital-market securities.",
        "What is the maximum maturity of money-market instruments compared with capital-market bonds and stocks?"),
    "tf_derivatives_hedge_spec": (
        "MKT.CLASS.DERIV_DUAL_USE",
        "Assumed derivatives can only be used for speculation rather than hedging.",
        "How can a producer or investor use a futures or options contract to lock in a price and reduce risk?"),
    "tf_dealer_vs_broker": (
        "MKT.MECHANICS.DEALER_BROKER",
        "Confused a dealer's inventory bid-ask spread with a broker's agency commission.",
        "Which intermediary trades from its own inventory on the bid-ask spread, and which matches client orders for a commission?"),
    "tf_secondary_no_issuer_cash": (
        "MKT.SECONDARY.PROCEEDS",
        "Assumed the issuing corporation receives cash from secondary-market stock trades.",
        "When existing shares trade on an exchange, who receives the buyer's payment?"),
    "tf_risk_averse_holds_stocks": (
        "BEHAV.RISK_AVERSION",
        "Confused being risk-averse with refusing to hold any risky assets at all.",
        "Under what condition will a risk-averse investor willingly invest in risky equities?"),
    "tf_diversification_single_stock": (
        "BEHAV.DIVERSIFY.UNSYSTEMATIC",
        "Missed that concentrating in one company's stock leaves avoidable firm-specific risk.",
        "What type of risk can an investor reduce by spreading savings across imperfectly correlated assets?"),

    # Chapter 6
    "tf_bond_discount_condition": (
        "BOND.YTM.DISCOUNT_RULE",
        "Reversed the relationship between coupon rate, YTM, and trading below par.",
        "When market YTM exceeds a bond's fixed coupon rate, must price sit below or above par?"),
    "tf_bond_premium_cy_ytm": (
        "BOND.YTM.PREMIUM_CY",
        "Missed that negative pull-to-par makes a premium bond's YTM lower than its current yield.",
        "Because a premium bond's price falls toward par at maturity, is its capital gains yield positive or negative?"),
    "tf_bond_coupon_duration": (
        "BOND.RISK.COUPON_EFFECT",
        "Reversed how coupon size affects a bond's interest-rate price sensitivity.",
        "Does receiving larger coupons earlier shorten or lengthen how long investors wait for their cash flows?"),
    "tf_bond_convertible_value": (
        "BOND.FEATURE.CONVERTIBLE",
        "Missed that an investor-held conversion option raises bond price and lowers required coupon.",
        "Who owns the conversion option in a convertible bond, and why are buyers willing to pay more for it?"),

    # Chapter 7
    "tf_pref_no_bankruptcy": (
        "STOCK.PREF.NO_DEFAULT",
        "Treated a missed preferred dividend as a legal debt default triggering bankruptcy.",
        "Why can preferred shareholders not force bankruptcy when a dividend is omitted, unlike bondholders?"),
    "tf_pref_hybrid_nature": (
        "STOCK.PREF.HYBRID",
        "Missed which features make preferred stock part debt-like and part equity-like.",
        "Which features of preferred stock resemble bonds, and which resemble equity?"),
    "tf_ddm_g_ge_r_fails": (
        "STOCK.DDM.G_GE_R",
        "Missed why the Gordon formula fails mathematically when g >= r.",
        "What happens to D1 / (r - g) when the perpetual growth rate g equals or exceeds r?"),
    "tf_ddm_zero_div_value": (
        "STOCK.DDM.ZERO_DIV",
        "Assumed a firm paying zero current dividends must have zero intrinsic equity value.",
        "How do retained earnings, future buybacks, or future payouts give value to a zero-dividend growth stock?"),
    "tf_emh_price_fluctuation": (
        "EMH.SURPRISE_AND_RISK",
        "Equated an efficient market with flat prices or zero expected returns.",
        "In an efficient market, why do stock prices still jump on unexpected news and earn positive average returns?"),
    "tf_emh_nested_forms": (
        "EMH.NESTED_FORMS",
        "Missed that semi-strong efficiency automatically implies weak-form efficiency.",
        "If current prices already reflect all public information, can past price charts still beat the market?"),

    # Chapter 8
    "tf_normal_68_rule": (
        "RISK.NORMAL.ONE_SIGMA",
        "Misapplied the 68% one-standard-deviation interval of the normal empirical rule.",
        "For mean 10% and standard deviation 15%, what interval equals mean +/- 1 sigma and what probability does it cover?"),
    "tf_hist_var_denom_bias": (
        "RISK.VAR.DENOM_SIZE",
        "Reversed how dividing by T versus T - 1 changes the size of sample variance.",
        "Does dividing the same sum of squared deviations by a larger denominator T produce a larger or smaller number?"),
    "tf_port_sigma_weighted_avg": (
        "RISK.PORT.SIGMA_LINEAR",
        "Assumed portfolio standard deviation always equals the weighted average of asset sigmas.",
        "For which single correlation value does portfolio sigma equal the weighted average, and what happens when rho < 1?"),
    "tf_port_diversify_lt_one": (
        "RISK.PORT.CORR_LT_ONE",
        "Missed that any correlation strictly below +1 produces a diversification benefit.",
        "In two-asset portfolio variance, how does rho < +1 compare to the perfect-correlation benchmark (wA*sigmaA + wB*sigmaB)^2?"),

    # Chapter 9
    "tf_fx_peg_intervention": (
        "FX.REGIME.RESERVE_SALE",
        "Missed how central-bank foreign-reserve sales defend a pegged domestic currency.",
        "To eliminate excess supply of an overvalued domestic currency, must the central bank sell or buy foreign reserves?"),
    "tf_fx_depreciation_trade": (
        "FX.TRADE.DEPRECIATION",
        "Reversed how a domestic currency depreciation affects export prices and import prices.",
        "When the domestic currency weakens, do domestic exports become cheaper or costlier for foreign buyers?"),
    "tf_ppp_short_run_limits": (
        "FX.PPP.SHORT_RUN_FAIL",
        "Treated Purchasing Power Parity as an exact day-to-day exchange rate predictor.",
        "Why do non-tradables, transport costs, tariffs, and capital flows cause large short-run deviations from PPP?"),
    "tf_ppp_high_inflation_depr": (
        "FX.PPP.INFLATION_DEPR",
        "Reversed the long-run relative PPP link between persistently higher inflation and currency depreciation.",
        "Under relative PPP, how must the nominal exchange rate adjust when domestic inflation stays higher than foreign inflation?"),
}

TF_BANKS = {
    # ------------------------------------------------------------------
    # Chapter 1 (4 pure topics x 2 = 8: 4 True, 4 False)
    # ------------------------------------------------------------------
    "ch01_finance_areas_corp_goal": (
        {
            "statement": "Maximizing current-year accounting net income is equivalent to maximizing shareholder wealth.",
            "answer": "False",
            "trap_code": "tf_corp_profit_vs_wealth",
            "rubric_points": (
                "State False; note accounting net income ignores cash-flow timing, risk, and long-term value, and can be inflated short-term at shareholders' expense.",
            ),
            "explanation": "False. Accounting profit ignores cash-flow timing and risk, and managers can boost one-year net income by cutting valuable R&D or taking excessive risk that lowers share value.",
            "formula_keys": (),
            "unlisted": (),
        },
        {
            "statement": "Capital budgeting deals with identifying and selecting long-term investments whose expected cash flows exceed their cost.",
            "answer": "True",
            "trap_code": "tf_corp_cap_budgeting",
            "rubric_points": (
                "State True; explain that capital budgeting evaluates long-term projects by weighing cash-flow size, timing, and risk against investment cost.",
            ),
            "explanation": "True. Capital budgeting is the corporate finance process of planning and selecting long-term assets and projects whose future cash flows justify their cost.",
            "formula_keys": (),
            "unlisted": (),
        },
    ),
    "ch01_legal_forms": (
        {
            "statement": (
                "In a corporation, shareholders' personal assets are protected from the firm's business creditors, "
                "limiting their maximum loss to the amount invested in the shares."
            ),
            "answer": "True",
            "trap_code": "tf_corp_limited_liability",
            "rubric_points": (
                "State True; explain that a corporation is a separate legal entity, so shareholders have limited liability capped at their equity investment.",
            ),
            "explanation": "True. Because a corporation is a separate legal entity, creditors can claim only corporate assets and shareholders' losses are capped at their invested capital.",
            "formula_keys": (),
            "unlisted": (),
        },
        {
            "statement": "In a general partnership, each partner's liability for partnership debts is strictly limited to their own percentage ownership share.",
            "answer": "False",
            "trap_code": "tf_partnership_unlimited",
            "rubric_points": (
                "State False; note general partners face unlimited (and joint-and-several) personal liability, exposing their personal assets to unpaid partnership debts.",
            ),
            "explanation": "False. General partners bear unlimited personal liability for all partnership obligations, so creditors can pursue any general partner's personal assets if the firm cannot pay.",
            "formula_keys": (),
            "unlisted": (),
        },
    ),
    "ch01_principal_agent": (
        {
            "statement": "Paying corporate executives a large fixed cash salary with no equity component eliminates the principal-agent problem.",
            "answer": "False",
            "trap_code": "tf_agency_fixed_salary",
            "rubric_points": (
                "State False; explain that fixed pay gives managers no upside from higher share value and may encourage shirking or excessive risk aversion.",
            ),
            "explanation": "False. A fixed cash salary gives managers little direct incentive to raise share value and can encourage perks or overly conservative choices; equity-linked pay and board oversight help align interests.",
            "formula_keys": (),
            "unlisted": (),
        },
        {
            "statement": "The threat of a hostile takeover or proxy fight can discipline corporate managers to focus on shareholder value.",
            "answer": "True",
            "trap_code": "tf_agency_takeover_discipline",
            "rubric_points": (
                "State True; explain that poor management depresses share price, inviting outside buyers or rival shareholder slates to seize control and replace executives.",
            ),
            "explanation": "True. When poor management depresses a firm's stock price, outside acquirers or activist shareholders can launch a takeover or proxy fight to replace underperforming executives.",
            "formula_keys": (),
            "unlisted": (),
        },
    ),
    "ch01_money_basics": (
        {
            "statement": "M2 is strictly broader and less liquid overall than M1 because it adds savings deposits, small time deposits, and retail money market funds to M1.",
            "answer": "True",
            "trap_code": "tf_money_m2_broader",
            "rubric_points": (
                "State True; explain that M2 includes all of M1 plus near-money balances that require an extra step before spending as a medium of exchange.",
            ),
            "explanation": "True. M2 contains all currency and checkable deposits in M1 plus less-liquid near-money assets such as savings, small time deposits, and retail money market funds.",
            "formula_keys": (),
            "unlisted": (),
        },
        {
            "statement": "Credit card balances and unused credit limits are counted inside M1 because cards are widely accepted at shops.",
            "answer": "False",
            "trap_code": "tf_money_credit_card",
            "rubric_points": (
                "State False; note credit cards represent short-term borrowing from the card issuer rather than money, so they are excluded from M1 and M2.",
            ),
            "explanation": "False. Paying by credit card creates a short-term loan rather than transferring an existing monetary asset, so credit cards are excluded from M1 and M2.",
            "formula_keys": (),
            "unlisted": (),
        },
    ),

    # ------------------------------------------------------------------
    # Chapter 2 (1 mixed topic x 2 = 2: 1 True, 1 False)
    # ------------------------------------------------------------------
    "ch02_lump_sum_4vars": (
        {
            "statement": "At any positive interest rate and any horizon of two or more years, simple interest produces a higher future value than annual compound interest.",
            "answer": "False",
            "trap_code": "tf_lump_simple_vs_compound",
            "rubric_points": (
                "State False; explain that for r > 0 and n > 1, compound interest earns interest on prior interest, so PV(1+r)^n always exceeds PV(1+rn).",
            ),
            "explanation": "False. Whenever r > 0 and n > 1, compound interest beats simple interest because earned interest generates additional interest each subsequent period.",
            "formula_keys": ("fv_lump",),
            "unlisted": (),
        },
        {
            "statement": "Holding the future cash flow and positive maturity constant, a higher discount rate reduces the present value today.",
            "answer": "True",
            "trap_code": "tf_lump_rate_pv_inverse",
            "rubric_points": (
                "State True; cite PV = FV / (1 + r)^n and explain that raising r increases the discount factor in the denominator, lowering PV.",
            ),
            "explanation": "True. Because PV = FV / (1 + r)^n, a higher discount rate enlarges the denominator (1 + r)^n and therefore reduces present value today.",
            "formula_keys": ("pv_lump",),
            "unlisted": (),
        },
    ),

    # ------------------------------------------------------------------
    # Chapter 3 (2 mixed topics x 2 = 4: 2 True, 2 False)
    # ------------------------------------------------------------------
    "ch03_annuities_perpetuity": (
        {
            "statement": (
                "With a positive interest rate, an ordinary annuity always has a higher present value "
                "than an otherwise identical annuity due."
            ),
            "answer": "False",
            "trap_code": "tf_annuity_due_value",
            "rubric_points": (
                "State False; note each annuity-due cash flow arrives one period earlier (or PV_due = PV_ord × (1+r)), so with r > 0 annuity due has higher PV.",
            ),
            "explanation": "False. Every annuity-due payment occurs one period earlier, so PV_due = PV_ord × (1 + r) > PV_ord whenever r > 0.",
            "formula_keys": ("pv_annuity",),
            "unlisted": ("annuity_due",),
        },
        {
            "statement": "A level perpetuity paying C > 0 every year forever at a positive discount rate r > 0 has a finite value equal to C / r one period before its first payment.",
            "answer": "True",
            "trap_code": "tf_perpetuity_finite_pin",
            "rubric_points": (
                "State True; note discounting distant cash flows by (1+r)^t makes the infinite series converge to C / r, pinned one period prior to the first payment.",
            ),
            "explanation": "True. Because distant payments shrink rapidly when discounted at r > 0, the infinite stream converges to C / r, which lands one period before the first payment.",
            "formula_keys": ("perpetuity",),
            "unlisted": (),
        },
    ),
    "ch03_loan_methods_amort": (
        {
            "statement": (
                "In a fixed-rate fully amortising loan with equal periodic payments, the interest portion "
                "of each payment decreases over time while the principal repayment portion increases."
            ),
            "answer": "True",
            "trap_code": "tf_amort_interest_trend",
            "rubric_points": (
                "State True; explain that each payment reduces the remaining balance, lowering next period's interest so a larger share of the fixed payment repays principal.",
            ),
            "explanation": "True. Because principal declines after each payment, interest on the remaining balance falls each period and more of the fixed payment reduces principal.",
            "formula_keys": ("pv_annuity",),
            "unlisted": (),
        },
        {
            "statement": "Immediately after the midpoint payment of a 10-year fixed-rate fully amortising loan (after year 5), exactly half of the original principal has been repaid.",
            "answer": "False",
            "trap_code": "tf_amort_midpoint_balance",
            "rubric_points": (
                "State False; explain that early equal payments go mostly toward interest on the large initial balance, so less than half of principal is repaid by year 5.",
            ),
            "explanation": "False. Because interest absorbs a larger share of early payments when the balance is highest, less than half of the principal is retired by the midpoint when r > 0.",
            "formula_keys": ("pv_annuity",),
            "unlisted": (),
        },
    ),

    # ------------------------------------------------------------------
    # Chapter 4 (3 mixed topics x 2 = 6: 3 True, 3 False)
    # ------------------------------------------------------------------
    "ch04_apr_ear_compounding": (
        {
            "statement": "For a positive stated APR compounded monthly, the Effective Annual Rate (EAR) equals the APR because both are quoted per year.",
            "answer": "False",
            "trap_code": "tf_apr_eq_ear_monthly",
            "rubric_points": (
                "State False; cite EAR = (1 + APR/12)^12 - 1 and note intra-year compounding makes EAR strictly higher than APR whenever APR > 0 and m > 1.",
            ),
            "explanation": "False. With monthly compounding (m = 12) and APR > 0, interest earns interest within the year, so EAR = (1 + APR/12)^12 - 1 is strictly greater than APR.",
            "formula_keys": ("periodic_rate", "ear"),
            "unlisted": (),
        },
        {
            "statement": "When cash flows occur monthly and you are given an Effective Annual Rate (EAR), the matching monthly rate is (1 + EAR)^(1/12) - 1 rather than EAR / 12.",
            "answer": "True",
            "trap_code": "tf_ear_monthly_root",
            "rubric_points": (
                "State True; explain that EAR already includes monthly compounding, so converting back requires taking the twelfth root rather than dividing linearly by 12.",
            ),
            "explanation": "True. Because EAR already reflects compounding over 12 months, finding the equivalent monthly rate requires (1 + EAR)^(1/12) - 1; dividing EAR by 12 overstates the periodic rate.",
            "formula_keys": ("ear",),
            "unlisted": (),
        },
    ),
    "ch04_nominal_real_fisher": (
        {
            "statement": "Discounting nominal future cash flows at the nominal interest rate gives the exact same present value as discounting the equivalent real cash flows at the exact real rate.",
            "answer": "True",
            "trap_code": "tf_fisher_pv_consistency",
            "rubric_points": (
                "State True; invoke the exact Fisher relation (1 + r_nom) = (1 + r_real)(1 + h) and note the inflation factor (1 + h)^t cancels out.",
            ),
            "explanation": "True. By the exact Fisher equation (1 + r_nom) = (1 + r_real)(1 + h), dividing both cash flows and discount factors by (1 + h)^t leaves present value unchanged.",
            "formula_keys": ("fisher", "pv_lump"),
            "unlisted": (),
        },
        {
            "statement": "If an investment earns a 6% nominal return during a year when inflation is 8%, the investor's purchasing power rises by about 2%.",
            "answer": "False",
            "trap_code": "tf_fisher_negative_real",
            "rubric_points": (
                "State False; note that when inflation exceeds the nominal return, the real return is negative (1.06/1.08 - 1 = -1.85%), so purchasing power falls.",
            ),
            "explanation": "False. When inflation (8%) exceeds the nominal return (6%), the exact real return is 1.06 / 1.08 - 1 = -1.85%, meaning purchasing power declines.",
            "formula_keys": ("fisher",),
            "unlisted": (),
        },
    ),
    "ch04_risk_free_premiums": (
        {
            "statement": "Holding credit quality and liquidity constant, a 20-year bond normally carries a higher maturity risk premium than a 1-year note.",
            "answer": "True",
            "trap_code": "tf_mrp_maturity_link",
            "rubric_points": (
                "State True; explain that longer-term bonds suffer larger price swings when interest rates change, so investors require a larger maturity risk premium.",
            ),
            "explanation": "True. Longer-maturity bonds experience greater price volatility when market yields shift, so investors demand a higher maturity risk premium to hold them.",
            "formula_keys": ("risk_free",),
            "unlisted": (),
        },
        {
            "statement": "Short-term domestic Treasury bills carry a zero nominal risk-free rate because they have zero default risk.",
            "answer": "False",
            "trap_code": "tf_tbill_nonzero_nominal",
            "rubric_points": (
                "State False; explain that nominal risk-free yield still includes the real risk-free rate r* plus an expected inflation premium even without default risk.",
            ),
            "explanation": "False. Although domestic T-bills have negligible default risk, their nominal yield still compensates investors for the real risk-free rate and expected inflation.",
            "formula_keys": ("risk_free",),
            "unlisted": (),
        },
    ),

    # ------------------------------------------------------------------
    # Chapter 5 (3 pure topics x 2 = 6: 3 True, 3 False)
    # ------------------------------------------------------------------
    "ch05_invest_vs_spec_types": (
        {
            "statement": "Money market securities consist primarily of long-term corporate bonds and common stocks issued to finance multi-year factories.",
            "answer": "False",
            "trap_code": "tf_money_market_maturity",
            "rubric_points": (
                "State False; note the money market trades short-term liquid debt maturing in one year or less, whereas long-term bonds and stocks trade in the capital market.",
            ),
            "explanation": "False. The money market trades short-term, highly liquid debt securities maturing in one year or less (such as Treasury bills); long-term bonds and stocks trade in the capital market.",
            "formula_keys": (),
            "unlisted": (),
        },
        {
            "statement": "Derivative contracts such as futures and options can be used to reduce existing price risk (hedging) as well as to take directional bets (speculating).",
            "answer": "True",
            "trap_code": "tf_derivatives_hedge_spec",
            "rubric_points": (
                "State True; explain that derivatives allow hedgers to lock in prices to offset underlying exposure while speculators take unhedged positions for profit.",
            ),
            "explanation": "True. Producers and investors use futures or options to lock in prices and hedge underlying exposure, whereas speculators use the same contracts to bet on price moves.",
            "formula_keys": (),
            "unlisted": (),
        },
    ),
    "ch05_markets_mechanics": (
        {
            "statement": "A dealer profits primarily from the bid-ask spread by trading from inventory, whereas a broker acts as an agent earning a commission.",
            "answer": "True",
            "trap_code": "tf_dealer_vs_broker",
            "rubric_points": (
                "State True; explain that dealers hold inventory to buy at the bid and sell at the higher ask, while brokers match client orders as agents for a fee.",
            ),
            "explanation": "True. Dealers trade on their own account and earn the spread between lower bid prices and higher ask prices, whereas brokers match buyers and sellers for a commission.",
            "formula_keys": (),
            "unlisted": (),
        },
        {
            "statement": "When shares of an already-listed company trade on a stock exchange, the company raises fresh equity capital from every purchase.",
            "answer": "False",
            "trap_code": "tf_secondary_no_issuer_cash",
            "rubric_points": (
                "State False; explain that exchange trades of existing shares occur in the secondary market between investors, so the selling investor—not the firm—gets the cash.",
            ),
            "explanation": "False. Trading existing shares on a stock exchange is a secondary-market transaction between investors, so the selling investor receives the proceeds and the company receives nothing.",
            "formula_keys": (),
            "unlisted": (),
        },
    ),
    "ch05_risk_attitude_biases": (
        {
            "statement": "A risk-averse investor will never invest in risky assets such as common stocks.",
            "answer": "False",
            "trap_code": "tf_risk_averse_holds_stocks",
            "rubric_points": (
                "State False; note risk-averse investors willingly hold risky assets when expected returns offer an adequate risk premium to compensate for extra risk.",
            ),
            "explanation": "False. Risk aversion means demanding extra expected return for extra risk, not avoiding risk completely; risk-averse investors hold stocks when the risk premium is sufficient.",
            "formula_keys": (),
            "unlisted": (),
        },
        {
            "statement": "Holding a single employer's stock for most of your savings exposes you to avoidable firm-specific risk that diversification can reduce.",
            "answer": "True",
            "trap_code": "tf_diversification_single_stock",
            "rubric_points": (
                "State True; explain that spreading wealth across imperfectly correlated securities diversifies away company-specific (unsystematic) risk.",
            ),
            "explanation": "True. Concentrating savings in one firm leaves an investor exposed to unsystematic risk, which diversification across imperfectly correlated assets can reduce without sacrificing expected return.",
            "formula_keys": (),
            "unlisted": (),
        },
    ),

    # ------------------------------------------------------------------
    # Chapter 6 (1 mixed + 1 pure = 4: 2 True, 2 False)
    # ------------------------------------------------------------------
    "ch06_ytm_coupon_relation": (
        {
            "statement": "When a bond's market yield to maturity exceeds its coupon rate, the bond trades at a discount below par value.",
            "answer": "True",
            "trap_code": "tf_bond_discount_condition",
            "rubric_points": (
                "State True; explain that fixed coupons pay less than the required YTM, so price must fall below par to deliver extra capital appreciation toward maturity.",
            ),
            "explanation": "True. Because fixed coupons fall short of the market-required yield, investors pay below par so that price appreciation toward face value makes up the difference.",
            "formula_keys": ("bond_price",),
            "unlisted": (),
        },
        {
            "statement": "For a bond trading at a premium above par value, its yield to maturity is higher than its current yield.",
            "answer": "False",
            "trap_code": "tf_bond_premium_cy_ytm",
            "rubric_points": (
                "State False; note a premium bond pulls down toward par (negative capital gains yield), so YTM = current yield + capital gains yield is below current yield.",
            ),
            "explanation": "False. A premium bond declines toward par as maturity approaches, creating a negative capital gains yield that makes YTM lower than current yield.",
            "formula_keys": ("bond_price",),
            "unlisted": (),
        },
    ),
    "ch06_risks_ratings_features": (
        {
            "statement": "All else equal, a bond with a higher coupon rate has greater interest-rate (price) sensitivity than a lower-coupon bond of the same maturity.",
            "answer": "False",
            "trap_code": "tf_bond_coupon_duration",
            "rubric_points": (
                "State False; explain that higher coupons return cash sooner, lowering duration and price sensitivity, whereas lower-coupon bonds are more sensitive to YTM changes.",
            ),
            "explanation": "False. Higher coupons pay back more of the bond's value earlier, reducing interest-rate sensitivity; lower-coupon and zero-coupon bonds suffer larger percentage price swings.",
            "formula_keys": (),
            "unlisted": (),
        },
        {
            "statement": "Adding a conversion feature that lets bondholders swap a bond for a fixed number of shares raises the bond's price compared with an otherwise identical straight bond.",
            "answer": "True",
            "trap_code": "tf_bond_convertible_value",
            "rubric_points": (
                "State True; explain that the conversion option benefits investors with equity upside while retaining bond downside protection, so buyers pay a higher price.",
            ),
            "explanation": "True. Because the conversion option belongs to bondholders and gives equity upside alongside bond protection, investors pay more (and accept a lower coupon) than for a straight bond.",
            "formula_keys": (),
            "unlisted": (),
        },
    ),

    # ------------------------------------------------------------------
    # Chapter 7 (3 pure topics x 2 = 6: 3 True, 3 False)
    # ------------------------------------------------------------------
    "ch07_stock_characteristics": (
        {
            "statement": "If a corporation skips a scheduled preferred stock dividend, preferred shareholders can immediately force the company into bankruptcy just like bondholders.",
            "answer": "False",
            "trap_code": "tf_pref_no_bankruptcy",
            "rubric_points": (
                "State False; note preferred dividends are not a contractual debt obligation, so omitting them does not trigger default or bankruptcy (though cumulative arrears block common dividends).",
            ),
            "explanation": "False. Preferred dividends are equity distributions rather than contractual debt payments, so skipping them does not cause bankruptcy, though cumulative arrears must be paid before common dividends.",
            "formula_keys": (),
            "unlisted": (),
        },
        {
            "statement": "Preferred stock is considered a hybrid security because it pays a fixed stated dividend like a bond yet has no maturity date and ranks behind debt like equity.",
            "answer": "True",
            "trap_code": "tf_pref_hybrid_nature",
            "rubric_points": (
                "State True; link the fixed stated payout to bonds and the perpetual life, non-defaultable dividend, and junior liquidation claim to equity.",
            ),
            "explanation": "True. Preferred stock blends bond-like fixed periodic dividends with equity-like features such as no fixed maturity date and subordination to all creditors in liquidation.",
            "formula_keys": (),
            "unlisted": (),
        },
    ),
    "ch07_ddm_shortcomings": (
        {
            "statement": "The constant-growth dividend discount model breaks down mathematically whenever the assumed perpetual dividend growth rate equals or exceeds the required return.",
            "answer": "True",
            "trap_code": "tf_ddm_g_ge_r_fails",
            "rubric_points": (
                "State True; note that when g >= r, the denominator (r - g) is zero or negative, producing an infinite or negative share price.",
            ),
            "explanation": "True. In P0 = D1 / (r - g), setting g >= r makes the denominator zero or negative, yielding an undefined or meaningless negative price because perpetual growth cannot outpace r.",
            "formula_keys": (),
            "unlisted": (),
        },
        {
            "statement": "A profitable company that pays no current dividends and reinvests all earnings must have a stock value of zero under financial theory.",
            "answer": "False",
            "trap_code": "tf_ddm_zero_div_value",
            "rubric_points": (
                "State False; explain that share value reflects future dividends, share buybacks, or takeover proceeds from reinvested profits, so zero current dividends only limit simple DDM.",
            ),
            "explanation": "False. Retained profits invested in positive-NPV projects build future earnings that can eventually be returned via dividends, share buybacks, or acquisition, giving the stock positive value.",
            "formula_keys": (),
            "unlisted": (),
        },
    ),
    "ch07_emh": (
        {
            "statement": "Informational market efficiency does not mean stock prices stay flat or investors earn zero returns; prices still react to unexpected news and compensate investors for risk.",
            "answer": "True",
            "trap_code": "tf_emh_price_fluctuation",
            "rubric_points": (
                "State True; explain that efficient prices absorb current information, so genuine surprises still move prices and investors still earn fair risk-adjusted expected returns.",
            ),
            "explanation": "True. Efficient markets reflect currently available information, meaning prices fluctuate whenever genuinely new surprises arrive while investors continue earning fair expected returns for bearing risk.",
            "formula_keys": (),
            "unlisted": (),
        },
        {
            "statement": "If a market is semi-strong form efficient, investors can still earn consistent abnormal returns using technical chart patterns from historical prices.",
            "answer": "False",
            "trap_code": "tf_emh_nested_forms",
            "rubric_points": (
                "State False; explain that EMH forms are nested—semi-strong efficiency implies weak-form efficiency—so past price patterns are already reflected in prices.",
            ),
            "explanation": "False. Because EMH forms are nested, semi-strong efficiency implies weak-form efficiency, meaning historical price and volume patterns are already impounded in current share prices.",
            "formula_keys": (),
            "unlisted": (),
        },
    ),

    # ------------------------------------------------------------------
    # Chapter 8 (2 mixed topics x 2 = 4: 2 True, 2 False)
    # ------------------------------------------------------------------
    "ch08_hist_risk_normal": (
        {
            "statement": "For normally distributed returns with a mean of 10% and a standard deviation of 15%, roughly 68% of annual outcomes are expected to lie between -5% and +25%.",
            "answer": "True",
            "trap_code": "tf_normal_68_rule",
            "rubric_points": (
                "State True; note that under the empirical rule for a normal distribution, roughly 68% of outcomes fall within one standard deviation of the mean (10% +/- 15%).",
            ),
            "explanation": "True. The range from -5% to +25% spans exactly one standard deviation around the 10% mean, which captures approximately 68% of normally distributed outcomes.",
            "formula_keys": ("hist_var",),
            "unlisted": (),
        },
        {
            "statement": "When computing historical sample variance from T observed annual returns, dividing the sum of squared deviations by T instead of T - 1 produces a larger variance estimate.",
            "answer": "False",
            "trap_code": "tf_hist_var_denom_bias",
            "rubric_points": (
                "State False; explain that dividing by the larger denominator T produces a smaller (downward-biased) estimate, whereas T - 1 corrects for the lost degree of freedom.",
            ),
            "explanation": "False. Dividing by the larger number T yields a smaller, downward-biased variance; dividing by T - 1 adjusts for estimating the sample mean and gives an unbiased estimator.",
            "formula_keys": ("hist_var",),
            "unlisted": (),
        },
    ),
    "ch08_portfolio_diversification": (
        {
            "statement": "A portfolio's standard deviation always equals the weighted average of the individual assets' standard deviations.",
            "answer": "False",
            "trap_code": "tf_port_sigma_weighted_avg",
            "rubric_points": (
                "State False; explain that equality holds only when correlation rho = +1, while for any rho < +1 diversification lowers portfolio sigma below the weighted average.",
            ),
            "explanation": "False. Portfolio standard deviation equals the weighted average only when assets are perfectly positively correlated (rho = +1); for any rho < +1, diversification makes portfolio risk strictly smaller.",
            "formula_keys": ("corr_ab", "port_var"),
            "unlisted": (),
        },
        {
            "statement": "Combining two risky assets with any correlation strictly less than +1 reduces portfolio standard deviation below the weighted average of their individual standard deviations.",
            "answer": "True",
            "trap_code": "tf_port_diversify_lt_one",
            "rubric_points": (
                "State True; cite portfolio variance wA^2*sA^2 + wB^2*sB^2 + 2*wA*wB*rho*sA*sB and show rho < +1 makes it strictly less than (wA*sA + wB*sB)^2.",
            ),
            "explanation": "True. Whenever rho < +1, the cross-term 2*wA*wB*rho*sigmaA*sigmaB is smaller than 2*wA*wB*sigmaA*sigmaB, so portfolio standard deviation stays strictly below the weighted average.",
            "formula_keys": ("corr_ab", "port_var"),
            "unlisted": (),
        },
    ),

    # ------------------------------------------------------------------
    # Chapter 9 (2 pure topics x 2 = 4: 2 True, 2 False)
    # ------------------------------------------------------------------
    "ch09_fx_systems_equilibrium": (
        {
            "statement": "Under a fixed exchange rate peg, defending an overvalued domestic currency requires the monetary authority to sell foreign-exchange reserves and buy domestic currency.",
            "answer": "True",
            "trap_code": "tf_fx_peg_intervention",
            "rubric_points": (
                "State True; explain that selling foreign reserves in exchange for domestic currency absorbs excess domestic currency supply and supports the pegged rate.",
            ),
            "explanation": "True. When market pressure pushes a pegged domestic currency downward, the monetary authority sells foreign reserves and buys domestic currency to absorb excess supply and hold the peg.",
            "formula_keys": (),
            "unlisted": (),
        },
        {
            "statement": "When a country's currency depreciates, its exports become more expensive for foreign buyers and its imports become cheaper for domestic residents.",
            "answer": "False",
            "trap_code": "tf_fx_depreciation_trade",
            "rubric_points": (
                "State False; explain that depreciation makes domestic exports cheaper in foreign currency (boosting competitiveness) and foreign imports costlier in domestic currency.",
            ),
            "explanation": "False. A currency depreciation lowers the foreign-currency price of domestic exports (making exports cheaper abroad) while raising the domestic-currency cost of foreign imports.",
            "formula_keys": (),
            "unlisted": (),
        },
    ),
    "ch09_ppp_long_run": (
        {
            "statement": "Purchasing Power Parity accurately predicts day-to-day exchange rate movements because all goods and services are costlessly tradable across borders.",
            "answer": "False",
            "trap_code": "tf_ppp_short_run_limits",
            "rubric_points": (
                "State False; note PPP is a long-run benchmark that fails in the short run due to non-tradables, transport costs, tariffs, sticky prices, and short-term capital flows.",
            ),
            "explanation": "False. PPP is a long-run theory that regularly deviates from short-run exchange rates because of non-tradable services, shipping costs, trade barriers, and capital flows.",
            "formula_keys": (),
            "unlisted": (),
        },
        {
            "statement": "According to relative Purchasing Power Parity, a country with persistently higher inflation than its trading partner will experience a long-run nominal depreciation of its currency.",
            "answer": "True",
            "trap_code": "tf_ppp_high_inflation_depr",
            "rubric_points": (
                "State True; explain that higher domestic inflation raises domestic prices relative to foreign prices, so the domestic currency must depreciate to maintain purchasing power.",
            ),
            "explanation": "True. Under relative PPP, persistent excess domestic inflation erodes local purchasing power, causing the nominal exchange rate to depreciate by roughly the inflation differential over the long run.",
            "formula_keys": (),
            "unlisted": (),
        },
    ),
}
