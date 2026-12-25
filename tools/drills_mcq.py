"""Full-course audited English MCQ bank for GE2260 (Chapters 1-9, 31 assessed MCQ topics).

All items are 100% independently authored with original synthetic examples.
Never store official formula-sheet numbers, slide references, or copyrighted items here.
"""

OBS_CATALOGUE = {
    # Chapter 1: Financial management, legal forms, agency, money
    "mcq_corp_goal_profit": (
        "CORP.GOAL.PROFIT",
        "The choice equated the corporate goal with short-term profit or sales rather than share value.",
        "Why can maximizing this year's net income or sales conflict with maximizing current share value?"),
    "mcq_corp_goal_zero_risk": (
        "CORP.GOAL.RISK_ELIMINATION",
        "The choice treated eliminating all risk as the goal of financial management.",
        "If a firm avoided all risk, what would happen to its positive-NPV growth opportunities?"),
    "mcq_finance_area_mismatch": (
        "CORP.AREA.CLASSIFICATION",
        "The choice assigned a corporate investment/financing decision to another finance area.",
        "Which finance area focuses on a firm's capital budgeting, capital structure, and working capital?"),
    "mcq_legal_liability_confusion": (
        "CORP.LEGAL.LIABILITY",
        "The choice confused unlimited personal liability with corporate limited liability.",
        "Which business form creates a separate legal entity that caps owner losses at invested capital?"),
    "mcq_legal_lp_management": (
        "CORP.LEGAL.LIMITED_PARTNER",
        "The choice misstated the liability or management role of limited versus general partners.",
        "In a limited partnership, who bears unlimited liability and who stays out of daily management?"),
    "mcq_legal_corp_drawback": (
        "CORP.LEGAL.DOUBLE_TAX",
        "The choice misidentified the main drawback of the corporate form versus a sole proprietorship.",
        "What tax and governance drawbacks accompany corporate limited liability and perpetual life?"),
    "mcq_agency_conflict_id": (
        "CORP.AGENCY.CONFLICT",
        "The choice did not identify a decision where managerial self-interest conflicts with shareholders.",
        "Which action prioritizes a manager's personal comfort or job security over shareholder wealth?"),
    "mcq_agency_cost_type": (
        "CORP.AGENCY.COST_TYPE",
        "The choice confused direct agency expenditures with indirect lost-opportunity agency costs.",
        "How does a forgone positive-NPV project differ from a direct perk or audit expense?"),
    "mcq_agency_governance": (
        "CORP.AGENCY.ALIGNMENT",
        "The choice picked a measure that weakens rather than aligns managerial incentives.",
        "Which governance and pay mechanisms tie executive rewards to long-term share value?"),
    "mcq_money_function": (
        "MONEY.FUNCTION.ROLE",
        "The choice confused the three core functions of money (medium of exchange, unit of account, store of value).",
        "Which function of money provides a common yardstick for quoting and comparing prices?"),
    "mcq_money_m1_m2": (
        "MONEY.AGGREGATE.M1_M2",
        "The choice confused M1 transaction balances with near-money items added in M2.",
        "Which liquid deposit types sit in M2 beyond the currency and checkable deposits in M1?"),
    "mcq_money_credit_card": (
        "MONEY.PAYMENT.CREDIT_CARD",
        "The choice treated a credit card as part of M1 or M2 money supply.",
        "When you pay with a credit card, are you transferring money or taking a short-term loan?"),

    # Chapter 2: Lump-sum TVM
    "mcq_lump_rate_direction": (
        "TVM.LUMP.DIRECTION",
        "The choice reversed how a higher interest rate affects future value versus present value.",
        "In FV = PV(1+r)^n and PV = FV/(1+r)^n, what happens to each when r rises?"),
    "mcq_lump_compound_gap": (
        "TVM.LUMP.INTEREST_ON_INTEREST",
        "The choice did not attribute the gap between compound and simple interest to interest on interest.",
        "Where does the extra HK$10 come from in year 2 when HK$1,000 compounds at 10% annually?"),
    "mcq_lump_simple_vs_cagr": (
        "TVM.LUMP.CAGR_RATE",
        "The choice confused the simple average annual gain with the geometric compound rate.",
        "Because earned interest also compounds, is the annual compound rate needed to double lower or higher than 100%/n?"),

    # Chapter 3: Annuities, perpetuities, loans
    "mcq_annuity_due_pin": (
        "TVM.DUE.TIMING",
        "The choice confused ordinary-annuity timing with beginning-of-period payments.",
        "When payments start today (t=0), how does each payment's compounding period shift?"),
    "mcq_perpetuity_timing": (
        "TVM.PERP.PIN",
        "The choice placed C / r at the first payment date instead of one period earlier.",
        "Where does C / r land relative to the first perpetual payment?"),
    "mcq_deferred_annuity_pin": (
        "TVM.DEFERRED.PIN_HOP",
        "The choice misplaced the ordinary annuity PV pin or hop count for deferred payments.",
        "If equal payments start at t=5, where does the ordinary PV pin land and how many periods back is t=0?"),
    "mcq_loan_balance_includes_paid": (
        "TVM.LOAN.PAID_INCLUDED",
        "The choice included already-paid instalments in the outstanding loan balance.",
        "Which cash flows remain unpaid immediately after a loan payment?"),
    "mcq_loan_methods_compare": (
        "TVM.LOAN.METHODS",
        "The choice misranked cumulative cash outflows across pure discount, interest-only, and amortising loans.",
        "Which loan delays both principal and interest repayment until maturity, letting interest compound longest?"),

    # Chapter 4: APR/EAR, consumer loans, Fisher, risk premiums
    "mcq_ear_frequency": (
        "RATE.EAR.FREQUENCY",
        "The choice misstated how compounding frequency changes EAR for a fixed positive APR.",
        "When APR is fixed and positive, how does compounding more often per year affect EAR?"),
    "mcq_ear_to_periodic": (
        "RATE.EAR.PERIODIC_CONV",
        "The choice divided EAR by m or compounded instead of taking the m-th root.",
        "How do you convert an effective annual rate into an equivalent monthly periodic rate?"),
    "mcq_ear_continuous_bound": (
        "RATE.EAR.CONTINUOUS_LIMIT",
        "The choice assumed EAR grows without bound or stays equal to APR as m increases.",
        "As compounding frequency m grows very large, what finite limit does (1 + APR/m)^m - 1 approach?"),
    "mcq_discount_loan_base": (
        "LOAN.DISCOUNT.PROCEEDS",
        "The choice divided discount-loan interest by face value rather than net cash proceeds received.",
        "When interest is deducted upfront, how much cash do you actually receive to use during the year?"),
    "mcq_addon_balance": (
        "LOAN.ADDON.AVG_BALANCE",
        "The choice ignored that monthly repayments cut the average outstanding balance roughly in half.",
        "Why does paying interest on the full original principal while repaying monthly nearly double the true APR?"),
    "mcq_consumer_loan_rank": (
        "LOAN.CONSUMER.RANK",
        "The choice misranked effective borrowing costs across simple, discount, and add-on loans at the same quoted rate.",
        "At the same headline rate, how do upfront deductions and falling balances affect the effective cost?"),
    "mcq_fisher_exact_vs_linear": (
        "RATE.FISHER.EXACT",
        "The choice used the linear approximation or reversed the sign of the cross-term error.",
        "When r_nom and h are both positive, is (1 + r_nom)/(1 + h) - 1 smaller or larger than r_nom - h?"),
    "mcq_nominal_real_match": (
        "RATE.FISHER.CONSISTENCY",
        "The choice mixed nominal cash flows with a real discount rate or vice versa.",
        "To obtain the same PV today, which rate must discount nominal cash flows and which must discount real cash flows?"),
    "mcq_risk_premium_components": (
        "RATE.PREMIUM.COMPONENTS",
        "The choice confused risk premiums absent from T-bills with base components shared by all bonds.",
        "Which premiums are zero on short-term domestic T-bills but positive on long-term illiquid corporate bonds?"),
    "mcq_inflation_premium_role": (
        "RATE.PREMIUM.INFLATION",
        "The choice misidentified which yield component compensates for expected purchasing-power loss.",
        "Which component of nominal yield offsets expected inflation over the bond's life?"),

    # Chapter 5: Financial markets, mechanics, margin, behavioural finance
    "mcq_money_vs_capital_mkt": (
        "MKT.CLASS.MONEY_CAPITAL",
        "The choice confused short-term money-market debt with long-term capital-market securities.",
        "Which market trades debt maturing in one year or less, such as Treasury bills and commercial paper?"),
    "mcq_invest_vs_speculate": (
        "MKT.STYLE.INVEST_SPEC",
        "The choice confused long-term fundamental investing with short-term high-risk speculating.",
        "Which approach focuses on short-term price swings rather than long-term cash flows and fundamentals?"),
    "mcq_derivative_definition": (
        "MKT.CLASS.DERIVATIVE",
        "The choice misdefined how derivatives are valued or used.",
        "Where does an option or futures contract get its value, and can it be used for hedging?"),
    "mcq_primary_vs_secondary": (
        "MKT.PRIMARY_SECONDARY",
        "The choice assumed the issuing firm receives cash from secondary-market share trades.",
        "Who receives the buyer's cash when existing shares trade between investors on an exchange?"),
    "mcq_order_type_stop": (
        "MKT.ORDER.STOP_LOSS",
        "The choice confused a stop-loss order with a limit order or market order.",
        "Which order stays inactive until price drops to a trigger level and then submits a sell order?"),
    "mcq_short_selling_risk": (
        "MKT.SHORT.UNLIMITED_LOSS",
        "The choice capped a short seller's maximum loss or reversed which price move profits a short.",
        "Is there an upper limit on how high a borrowed share's price can climb before you buy it back?"),
    "mcq_margin_leverage": (
        "MKT.MARGIN.LEVERAGE",
        "The choice forgot that margin borrowing magnifies percentage losses on investor equity.",
        "With 50% initial margin, if the stock falls 15% while the loan stays fixed, what percentage of your equity is lost?"),
    "mcq_margin_call_statics": (
        "MKT.MARGIN.MM_EFFECT",
        "The choice reversed how a higher maintenance margin affects the margin call trigger price.",
        "In P_call = P0 * (1 - IM) / (1 - MM), what happens to P_call when MM rises?"),
    "mcq_margin_call_formula": (
        "MKT.MARGIN.CALL_PRICE",
        "The choice misapplied P_call = P0 * (1 - IM) / (1 - MM) when finding the call price.",
        "At P_call, equity (P - loan) must equal MM * P; what does solving P(1 - MM) = P0(1 - IM) give?"),
    "mcq_risk_attitude_class": (
        "BEHAV.RISK.ATTITUDE",
        "The choice misclassified risk-averse, risk-neutral, and risk-seeking preferences.",
        "What do we call an investor who prefers a guaranteed sum over a fair gamble with the same expected payoff?"),
    "mcq_disposition_bias": (
        "BEHAV.BIAS.DISPOSITION",
        "The choice confused the disposition effect (loss aversion) with another behavioural bias.",
        "Which bias describes selling winners too early while holding losers too long to avoid realizing losses?"),
    "mcq_overconfidence_bias": (
        "BEHAV.BIAS.OVERCONFIDENCE",
        "The choice misidentified the typical portfolio consequence of investor overconfidence.",
        "How does overestimating one's stock-picking skill affect trading frequency and net returns?"),

    # Chapter 6: Bonds
    "mcq_bond_semiannual_scale": (
        "BOND.PRICE.SEMIANNUAL",
        "The choice failed to scale coupon C, yield r, and periods N consistently to semi-annual intervals.",
        "For semi-annual coupons, how must annual coupon, annual YTM, and years to maturity each be adjusted?"),
    "mcq_bond_remaining_periods": (
        "BOND.PRICE.REMAINING_N",
        "The choice used original or elapsed maturity instead of remaining coupon periods.",
        "After a bond has already been outstanding for several years, which periods remain to be discounted?"),
    "mcq_bond_decomp": (
        "BOND.PRICE.DECOMP",
        "The choice misstated the cash flows or discount rate used to price a coupon bond.",
        "Which two Chapter 3 building blocks form a coupon bond's price, and which rate discounts them?"),
    "mcq_zero_discount_reason": (
        "BOND.ZERO.DISCOUNT",
        "The choice misstated why zero-coupon bonds sell below par when YTM is positive.",
        "With zero periodic coupons, how does a zero-coupon bondholder earn a positive yield?"),
    "mcq_zero_implied_interest": (
        "BOND.ZERO.IMPLIED_INT",
        "The choice misidentified the annual price accretion on a zero-coupon bond.",
        "When a zero-coupon bond's value rises from P0 to P1 at constant YTM, what is P1 - P0 called?"),
    "mcq_bond_discount_ordering": (
        "BOND.YTM.ORDERING",
        "The choice reversed the relationship among coupon rate, current yield, and YTM for a discount bond.",
        "For a bond priced below par, is YTM higher or lower than both current yield and coupon rate?"),
    "mcq_bond_pull_to_par": (
        "BOND.YTM.PULL_TO_PAR",
        "The choice misstated how a premium bond's price moves toward maturity at constant YTM.",
        "If a bond trades above par today and pays par at maturity, must its price fall or rise over time?"),
    "mcq_bond_inverse_yield": (
        "BOND.YTM.INVERSE",
        "The choice assumed fixed coupon rates change after issue or move in the same direction as price.",
        "When market YTM jumps after issuance, does a fixed-rate bond's contractual coupon change, or its market price?"),
    "mcq_bond_ir_sensitivity": (
        "BOND.RISK.DURATION_DRIVERS",
        "The choice picked shorter maturity or higher coupon as having greater interest-rate sensitivity.",
        "Which combination of maturity and coupon rate pushes cash flows furthest into the future, maximizing price risk?"),
    "mcq_bond_callable_effect": (
        "BOND.FEATURE.CALLABLE",
        "The choice treated a call provision as benefiting the investor rather than the issuer.",
        "Who holds the option in a callable bond, and how does that affect its price and required yield?"),
    "mcq_bond_credit_rating": (
        "BOND.RATING.GRADES",
        "The choice misidentified the boundary between investment-grade and high-yield (junk) ratings.",
        "Where is the cutoff between investment-grade ratings and speculative-grade (high-yield) bonds?"),

    # Chapter 7: Stocks, ratios, DDM, EMH
    "mcq_stock_liquidation_order": (
        "STOCK.CLAIMS.PRIORITY",
        "The choice misordered creditor, preferred, and common shareholder claims in liquidation.",
        "Who is paid first in liquidation, and who holds the residual claim?"),
    "mcq_stock_cumulative_pref": (
        "STOCK.PREF.CUMULATIVE",
        "The choice confused cumulative preferred arrears with debt default or voting control.",
        "What happens to unpaid cumulative preferred dividends before common dividends can be paid?"),
    "mcq_stock_preemptive_right": (
        "STOCK.COMMON.PREEMPTIVE",
        "The choice confused preemptive rights with guaranteed dividends or liquidation seniority.",
        "How does a preemptive right protect existing common shareholders when new shares are issued?"),
    "mcq_ratio_eps_pref": (
        "STOCK.RATIO.EPS",
        "The choice forgot to subtract preferred dividends before dividing by common shares.",
        "Whose earnings does EPS measure—all shareholders or common shareholders after preferred dividends?"),
    "mcq_ratio_pe_meaning": (
        "STOCK.RATIO.PE_INTERP",
        "The choice misinterpreted what drives a higher price-to-earnings multiple.",
        "Why might investors pay more per dollar of current earnings for one firm than a peer?"),
    "mcq_ratio_roe_id": (
        "STOCK.RATIO.ROE",
        "The choice confused ROE with net profit margin, dividend yield, or book value per share.",
        "Which ratio divides net income by shareholders' equity?"),
    "mcq_ddm_d0_vs_d1": (
        "STOCK.DDM.D0_VS_D1",
        "The choice plugged D0 directly into Gordon, divided by (r+g), or ignored dividend growth.",
        "When a dividend was 'just paid', what must you do before dividing by (r - g)?"),
    "mcq_ddm_terminal_pin": (
        "STOCK.DDM.TERMINAL_PIN",
        "The choice pinned P3 = D4/(r-g) at t=4 or t=0 instead of one period before D4.",
        "Just like a perpetuity, where does D4/(r - g) land relative to the first constant-growth dividend D4?"),
    "mcq_ddm_return_decomp": (
        "STOCK.DDM.RETURN_SPLIT",
        "The choice misidentified the two return components in r = D1/P0 + g.",
        "In the rearranged Gordon formula r = D1/P0 + g, what do D1/P0 and g each represent?"),
    "mcq_ddm_r_gt_g": (
        "STOCK.DDM.R_GT_G",
        "The choice overlooked that Gordon requires r > g and fails for perpetual supernormal growth.",
        "What happens to D1/(r - g) if the assumed constant growth rate g exceeds or equals r?"),
    "mcq_ddm_buybacks": (
        "STOCK.DDM.NO_DIVIDENDS",
        "The choice assumed zero-dividend firms are worthless or that DDM handles buybacks automatically.",
        "How can a non-dividend-paying company still create equity value for shareholders?"),
    "mcq_ddm_sensitivity": (
        "STOCK.DDM.SENSITIVITY",
        "The choice missed why small shifts in r or g cause large Gordon price swings.",
        "Because (r - g) sits in the denominator of D1/(r - g), how sensitive is P0 to small errors in r or g?"),
    "mcq_emh_op_vs_info": (
        "EMH.OP_VS_INFO",
        "The choice confused operational efficiency (low trading costs) with informational efficiency.",
        "Which efficiency refers to fast, low-cost execution versus prices reflecting available information?"),
    "mcq_emh_form_violation": (
        "EMH.FORM.VIOLATION",
        "The choice misidentified which EMH forms are violated by abnormal profits from public financial reports.",
        "Public earnings reports are public information beyond past prices—which EMH forms do they test?"),
    "mcq_emh_weak_implication": (
        "EMH.WEAK.TECHNICAL",
        "The choice misidentified which strategy weak-form efficiency rules out.",
        "If past prices and volume are already in current prices, which trading approach loses its edge?"),

    # Chapter 8: Risk, return, portfolios
    "mcq_hpr_components": (
        "RISK.HPR.COMPONENTS",
        "The choice omitted the dividend, omitted capital gain, or divided by ending price.",
        "In HPR = (P1 - P0 + D1) / P0, which price sits in the denominator and which cash flows sit in the numerator?"),
    "mcq_arith_vs_geom_calc": (
        "RISK.MEAN.ARITH_GEOM",
        "The choice equated geometric mean with arithmetic mean despite volatile returns.",
        "After +50% then -50%, does HK$100 end at HK$100 or HK$75, and what does that mean for geometric return?"),
    "mcq_arith_vs_geom_use": (
        "RISK.MEAN.USAGE",
        "The choice confused when to use geometric mean (past multi-year compounding) versus arithmetic mean.",
        "Which average measures the actual compounded annual wealth growth rate over past years?"),
    "mcq_hist_var_t_minus_1": (
        "RISK.VAR.T_MINUS_1",
        "The choice misstated why sample historical variance divides by T - 1 rather than T.",
        "What happens to degrees of freedom when you estimate the sample mean from the same T returns?"),
    "mcq_normal_empirical": (
        "RISK.NORMAL.EMPIRICAL",
        "The choice confused the 68%, 95%, and 99.7% normal-distribution intervals.",
        "How many standard deviations away from 8% are -16% and +32% when sigma is 12%?"),
    "mcq_prob_var_weights": (
        "RISK.PROB.NO_N_MINUS_1",
        "The choice applied a sample T - 1 divisor to a probability-weighted scenario distribution.",
        "Why don't you divide by N - 1 when each scenario is already multiplied by its probability p_i?"),
    "mcq_mean_var_dominance": (
        "RISK.DOMINANCE.MV",
        "The choice did not apply mean-variance dominance (higher expected return with lower risk).",
        "Between two standalone assets, why does a risk-averse investor strictly prefer higher E[R] and lower sigma?"),
    "mcq_port_risk_vs_avg": (
        "RISK.PORT.DIVERSIFICATION",
        "The choice treated portfolio standard deviation as a simple weighted average when correlation is below +1.",
        "Does portfolio expected return equal the weighted average of asset returns, and what about portfolio sigma when rho < 1?"),
    "mcq_port_corr_min_risk": (
        "RISK.PORT.CORR_MIN",
        "The choice picked zero or positive correlation instead of -1 for maximum diversification.",
        "Which correlation value minimizes 2*wA*wB*rho*sigmaA*sigmaB in portfolio variance?"),
    "mcq_cov_vs_corr": (
        "RISK.PORT.COV_VS_CORR",
        "The choice misstated how correlation standardizes covariance onto [-1, +1].",
        "Why is correlation unit-free and bounded between -1 and +1 while covariance is not?"),

    # Chapter 9: International finance and FX
    "mcq_fx_appreciation": (
        "FX.QUOTE.APPRECIATION",
        "The choice reversed which currency appreciated when the quote fell from 150 to 135 JPY/USD.",
        "If 1 USD now buys fewer yen (135 instead of 150), did the USD strengthen or weaken against the JPY?"),
    "mcq_fx_interest_demand": (
        "FX.EQ.INTEREST_RATE",
        "The choice reversed the FX demand shift caused by higher domestic real interest rates.",
        "When domestic interest rates jump, do foreign investors demand more or less domestic currency?"),
    "mcq_fx_peg_defense": (
        "FX.REGIME.PEG_DEFENSE",
        "The choice picked the wrong central-bank intervention to defend a weak domestic currency peg.",
        "To support a domestic currency falling toward its lower band, should the central bank sell or buy foreign reserves?"),
    "mcq_real_fx_calc": (
        "FX.REAL.FORMULA",
        "The choice inverted the price ratio or misapplied Real FX = Nominal FX * (P_dom / P_for).",
        "With Nominal FX in foreign currency per domestic unit, what units result from Nominal FX * (P_dom / P_for)?"),
    "mcq_real_fx_competitiveness": (
        "FX.REAL.COMPETITIVENESS",
        "The choice reversed how a rise in Real FX affects domestic export competitiveness.",
        "If one domestic basket now buys more foreign baskets (higher Real FX), are domestic goods cheaper or dearer?"),
    "mcq_real_fx_fixed_inflation": (
        "FX.REAL.PEG_INFLATION",
        "The choice ignored that high domestic inflation under a fixed peg still causes real appreciation.",
        "If Nominal FX is fixed while P_dom grows faster than P_for, which way does Real FX move?"),
    "mcq_ppp_inflation_diff": (
        "FX.PPP.RELATIVE",
        "The choice reversed which currency depreciates under relative Purchasing Power Parity.",
        "Under PPP, if Country A has higher inflation than Country B, must Country A's currency appreciate or depreciate?"),
    "mcq_ppp_failure_reason": (
        "FX.PPP.LIMITATIONS",
        "The choice missed real-world frictions (non-tradables, transport costs, tariffs) that break short-run PPP.",
        "Why can international arbitrage not equalize the prices of local haircuts or housing across borders?"),
    "mcq_fx_long_run_prod": (
        "FX.LONG_RUN.PRODUCTIVITY",
        "The choice reversed the long-run exchange-rate effect of higher domestic tradable productivity.",
        "When higher domestic productivity makes exports more attractive globally, what happens to long-run currency demand?"),
}

MCQ_BANKS = {
    # ------------------------------------------------------------------
    # Chapter 1: Financial Management and Money (4 pure topics x 3 = 12)
    # ------------------------------------------------------------------
    "ch01_finance_areas_corp_goal": (
        {
            "question": "What is the primary goal of financial management in a publicly listed corporation?",
            "choices": {
                "A": "Maximize the current market value per share of existing stock.",
                "B": "Maximize this year's accounting net income.",
                "C": "Maximize total annual sales revenue and market share.",
                "D": "Eliminate all financial and business risk.",
            },
            "answer": "A",
            "distractors": {
                "B": "mcq_corp_goal_profit",
                "C": "mcq_corp_goal_profit",
                "D": "mcq_corp_goal_zero_risk",
            },
            "explanation": "Maximizing current share value accounts for the timing, magnitude, and risk of all future cash flows to owners.",
            "formula_keys": (),
            "unlisted": (),
        },
        {
            "question": (
                "Deciding whether to build an automated logistics hub and choosing the firm's "
                "long-term debt-to-equity mix belong to which area of finance?"
            ),
            "choices": {
                "A": "Investments",
                "B": "Financial institutions",
                "C": "Corporate finance",
                "D": "International finance",
            },
            "answer": "C",
            "distractors": {
                "A": "mcq_finance_area_mismatch",
                "B": "mcq_finance_area_mismatch",
                "D": "mcq_finance_area_mismatch",
            },
            "explanation": "Capital budgeting (long-term projects) and capital structure (debt-equity mix) are core decisions of corporate finance.",
            "formula_keys": (),
            "unlisted": (),
        },
        {
            "question": "Why is 'maximizing current-year net profit' inferior to maximizing shareholder wealth?",
            "choices": {
                "A": "Accounting profit cannot be measured for listed firms.",
                "B": "It ignores cash-flow timing, risk, and long-term value creation.",
                "C": "Shareholders prefer lower net income to reduce sales growth.",
                "D": "It forces the firm to hold zero debt on its balance sheet.",
            },
            "answer": "B",
            "distractors": {
                "A": "mcq_corp_goal_profit",
                "C": "mcq_corp_goal_profit",
                "D": "mcq_corp_goal_zero_risk",
            },
            "explanation": "Short-term profit ignores when cash arrives and how risky it is, and can be inflated by cutting valuable long-term maintenance or R&D.",
            "formula_keys": (),
            "unlisted": (),
        },
    ),
    "ch01_legal_forms": (
        {
            "question": "Which business form provides limited liability for all owners, unlimited life, and easy transfer of ownership?",
            "choices": {
                "A": "Sole proprietorship",
                "B": "General partnership",
                "C": "Limited partnership",
                "D": "Corporation",
            },
            "answer": "D",
            "distractors": {
                "A": "mcq_legal_liability_confusion",
                "B": "mcq_legal_liability_confusion",
                "C": "mcq_legal_lp_management",
            },
            "explanation": "A corporation is a separate legal entity with limited liability for every shareholder, perpetual life, and transferable shares.",
            "formula_keys": (),
            "unlisted": (),
        },
        {
            "question": "Which statement correctly describes a limited partnership?",
            "choices": {
                "A": "Every partner enjoys limited liability regardless of management role.",
                "B": "At least one general partner has unlimited liability, while passive limited partners cap losses at their stake.",
                "C": "Limited partners run daily operations while general partners have capped liability.",
                "D": "Its profits are always taxed twice like a standard corporation.",
            },
            "answer": "B",
            "distractors": {
                "A": "mcq_legal_lp_management",
                "C": "mcq_legal_lp_management",
                "D": "mcq_legal_corp_drawback",
            },
            "explanation": "A limited partnership requires at least one general partner with unlimited liability; limited partners keep limited liability by not actively managing.",
            "formula_keys": (),
            "unlisted": (),
        },
        {
            "question": "Compared with a sole proprietorship, what is a classic disadvantage of organizing as a standard corporation?",
            "choices": {
                "A": "Double taxation of distributed profits and agency costs from separating ownership and control.",
                "B": "Unlimited personal liability for shareholders when business debts go unpaid.",
                "C": "Automatic dissolution of the firm whenever a shareholder dies or sells shares.",
                "D": "Inability to raise external equity capital from outside investors.",
            },
            "answer": "A",
            "distractors": {
                "B": "mcq_legal_liability_confusion",
                "C": "mcq_legal_corp_drawback",
                "D": "mcq_legal_corp_drawback",
            },
            "explanation": "Classic corporate drawbacks include double taxation of earnings paid as dividends and agency costs, whereas limited liability and capital access are advantages.",
            "formula_keys": (),
            "unlisted": (),
        },
    ),
    "ch01_principal_agent": (
        {
            "question": "Which situation best illustrates the principal-agent conflict in a publicly traded firm?",
            "choices": {
                "A": "Managers issue bonds to finance a factory with a high positive NPV.",
                "B": "Shareholders elect independent directors to oversee audit committees.",
                "C": "A CEO opposes a value-increasing takeover bid mainly to protect their own executive job.",
                "D": "A firm pays a cash dividend after completing a profitable expansion.",
            },
            "answer": "C",
            "distractors": {
                "A": "mcq_agency_conflict_id",
                "B": "mcq_agency_conflict_id",
                "D": "mcq_agency_conflict_id",
            },
            "explanation": "Rejecting a takeover that benefits shareholders just to keep managerial control puts the agent's interest ahead of the principals'.",
            "formula_keys": (),
            "unlisted": (),
        },
        {
            "question": "A risk-averse manager skips a risky project with a large positive NPV to avoid any chance of being fired. This is an example of:",
            "choices": {
                "A": "A direct monitoring cost.",
                "B": "An indirect agency cost.",
                "C": "Double taxation of corporate income.",
                "D": "Operational market efficiency.",
            },
            "answer": "B",
            "distractors": {
                "A": "mcq_agency_cost_type",
                "C": "mcq_agency_cost_type",
                "D": "mcq_agency_cost_type",
            },
            "explanation": "Lost value from forgone positive-NPV investments is an indirect agency cost, whereas perks and audit fees are direct agency costs.",
            "formula_keys": (),
            "unlisted": (),
        },
        {
            "question": "Which governance package most effectively mitigates the principal-agent problem?",
            "choices": {
                "A": "Guaranteed lifetime CEO tenure with a purely fixed cash salary.",
                "B": "Removing independent directors so senior executives supervise themselves.",
                "C": "Eliminating shareholder voting rights and blocking all outside takeovers.",
                "D": "Long-term stock-based pay, an independent board, and the threat of proxy fights or takeovers.",
            },
            "answer": "D",
            "distractors": {
                "A": "mcq_agency_governance",
                "B": "mcq_agency_governance",
                "C": "mcq_agency_governance",
            },
            "explanation": "Equity-linked incentives, independent board oversight, and the market for corporate control align managers with shareholders.",
            "formula_keys": (),
            "unlisted": (),
        },
    ),
    "ch01_money_basics": (
        {
            "question": "Listing rent, groceries, and university tuition all in Hong Kong dollars best illustrates money serving as a:",
            "choices": {
                "A": "Unit of account",
                "B": "Store of value",
                "C": "Medium of barter",
                "D": "Commodity reserve",
            },
            "answer": "A",
            "distractors": {
                "B": "mcq_money_function",
                "C": "mcq_money_function",
                "D": "mcq_money_function",
            },
            "explanation": "As a unit of account, money provides a common yardstick for quoting and comparing the prices of diverse goods and services.",
            "formula_keys": (),
            "unlisted": (),
        },
        {
            "question": "Under standard monetary aggregates, which asset is counted in M2 but NOT in M1?",
            "choices": {
                "A": "Banknotes and coins held by the public",
                "B": "Demand (checking) deposits at commercial banks",
                "C": "Small-denomination time deposits and retail money market funds",
                "D": "Unused personal credit card spending limits",
            },
            "answer": "C",
            "distractors": {
                "A": "mcq_money_m1_m2",
                "B": "mcq_money_m1_m2",
                "D": "mcq_money_credit_card",
            },
            "explanation": "M1 holds currency and checkable deposits; M2 adds near-money balances such as savings, small time deposits, and retail money market funds.",
            "formula_keys": (),
            "unlisted": (),
        },
        {
            "question": "Why are credit cards excluded from both M1 and M2 measures of the money supply?",
            "choices": {
                "A": "Credit cards can only be used for international transactions.",
                "B": "Paying by credit card creates a short-term loan rather than transferring an existing monetary asset.",
                "C": "Credit cards are backed by gold reserves held at the central bank.",
                "D": "Credit card balances are counted exclusively in M3 instead of M1 or M2.",
            },
            "answer": "B",
            "distractors": {
                "A": "mcq_money_credit_card",
                "C": "mcq_money_credit_card",
                "D": "mcq_money_m1_m2",
            },
            "explanation": "A credit card defers payment by borrowing from the card issuer; money is transferred only later when you settle the bill from a deposit.",
            "formula_keys": (),
            "unlisted": (),
        },
    ),

    # ------------------------------------------------------------------
    # Chapter 2: Time Value of Money: Lump Sums (1 mixed topic x 3 = 3)
    # ------------------------------------------------------------------
    "ch02_lump_sum_4vars": (
        {
            "question": "Holding the cash flow and positive horizon n > 0 constant, what happens when the interest rate r increases?",
            "choices": {
                "A": "Both FV and PV increase.",
                "B": "Both FV and PV decrease.",
                "C": "FV decreases and PV increases.",
                "D": "FV increases and PV decreases.",
            },
            "answer": "D",
            "distractors": {
                "A": "mcq_lump_rate_direction",
                "B": "mcq_lump_rate_direction",
                "C": "mcq_lump_rate_direction",
            },
            "explanation": "Raising r makes (1+r)^n larger, which boosts FV = PV(1+r)^n and shrinks PV = FV/(1+r)^n.",
            "formula_keys": ("fv_lump", "pv_lump"),
            "unlisted": (),
        },
        {
            "question": (
                "HK$1,000 invested at 10% annually for 2 years grows to HK$1,200 under simple interest "
                "and HK$1,210 under compound interest. What causes the extra HK$10?"
            ),
            "choices": {
                "A": "Interest earned in year 2 on the HK$100 interest from year 1.",
                "B": "A higher stated annual interest rate in year 2.",
                "C": "An extra deposit of HK$10 made at the start of year 2.",
                "D": "Compounding applies only to the original HK$1,000 principal.",
            },
            "answer": "A",
            "distractors": {
                "B": "mcq_lump_compound_gap",
                "C": "mcq_lump_compound_gap",
                "D": "mcq_lump_compound_gap",
            },
            "explanation": "Compound interest earns interest on prior interest: 10% on year 1's HK$100 interest yields the extra HK$10.",
            "formula_keys": ("fv_lump",),
            "unlisted": (),
        },
        {
            "question": (
                "An investment doubles from HK$500 to HK$1,000 over 10 years. "
                "Why is its annual compound growth rate (7.18%) lower than 10%?"
            ),
            "choices": {
                "A": "Because doubling requires a negative discount factor.",
                "B": "Because 10% is the simple annual rate, whereas compounding earns interest on interest.",
                "C": "Because FV must be divided by PV after subtracting 10 years.",
                "D": "Because compound interest always grows slower than simple interest.",
            },
            "answer": "B",
            "distractors": {
                "A": "mcq_lump_simple_vs_cagr",
                "C": "mcq_lump_simple_vs_cagr",
                "D": "mcq_lump_compound_gap",
            },
            "explanation": "With compounding, a lower rate of 2^(1/10) - 1 = 7.18% doubles money in 10 years because interest accumulates on prior interest.",
            "formula_keys": ("fv_lump",),
            "unlisted": (),
        },
    ),

    # ------------------------------------------------------------------
    # Chapter 3: Multiple Cash Flows and Loans (2 mixed topics = 5)
    # ------------------------------------------------------------------
    "ch03_annuities_perpetuity": (
        {
            "question": (
                "An annuity pays HK$500 annually for 5 years starting today (t=0) at r = 6%. "
                "Which statement about using the ordinary annuity FV formula is correct?"
            ),
            "choices": {
                "A": "The ordinary FV lands at t=5 directly with no further adjustment.",
                "B": "The ordinary FV lands at t=4 and must be multiplied by 1.06 to reach t=5.",
                "C": "The ordinary FV lands at t=4 and must be divided by 1.06 to reach t=5.",
                "D": "You must change n from 5 to 6 in the ordinary FV formula.",
            },
            "answer": "B",
            "distractors": {
                "A": "mcq_annuity_due_pin",
                "C": "mcq_annuity_due_pin",
                "D": "mcq_annuity_due_pin",
            },
            "explanation": "Five payments at t=0..4 pin ordinary FV on the final deposit at t=4; multiply by (1+r) once to reach t=5.",
            "formula_keys": ("fv_annuity",),
            "unlisted": ("annuity_due",),
        },
        {
            "question": (
                "A level perpetuity pays HK$100 per year forever, with the first payment at t=4, at r = 5%. "
                "At which date does C / r = HK$2,000 land?"
            ),
            "choices": {
                "A": "t=0",
                "B": "t=3",
                "C": "t=4",
                "D": "t=5",
            },
            "answer": "B",
            "distractors": {
                "A": "mcq_perpetuity_timing",
                "C": "mcq_perpetuity_timing",
                "D": "mcq_perpetuity_timing",
            },
            "explanation": "C / r always lands one period before the first payment, so a first payment at t=4 pins at t=3.",
            "formula_keys": ("perpetuity",),
            "unlisted": (),
        },
        {
            "question": (
                "Equal receipts of HK$400 occur at t=5, t=6, t=7, and t=8 at r = 7%. "
                "Using ordinary annuity PV with n=4, where does it land and how do you reach t=0?"
            ),
            "choices": {
                "A": "Lands at t=5; discount by 5 periods.",
                "B": "Lands at t=4; no further discounting needed.",
                "C": "Lands at t=4; discount by 4 periods.",
                "D": "Lands at t=8; discount by 8 periods.",
            },
            "answer": "C",
            "distractors": {
                "A": "mcq_deferred_annuity_pin",
                "B": "mcq_deferred_annuity_pin",
                "D": "mcq_deferred_annuity_pin",
            },
            "explanation": "Ordinary PV lands one period before the first receipt (at t=4); hop back 4 periods by dividing by 1.07^4 to reach t=0.",
            "formula_keys": ("pv_annuity",),
            "unlisted": (),
        },
    ),
    "ch03_loan_methods_amort": (
        {
            "question": (
                "A 10-year fully amortising loan has equal annual payments starting at t=1. "
                "Immediately after the 4th payment, the remaining principal equals the PV of:"
            ),
            "choices": {
                "A": "The 4 payments already made, discounted to t=0.",
                "B": "The 6 remaining payments, valued at t=4.",
                "C": "The 7 payments from t=4 through t=10, valued at t=4.",
                "D": "All 10 payments, valued at t=4.",
            },
            "answer": "B",
            "distractors": {
                "A": "mcq_loan_balance_includes_paid",
                "C": "mcq_loan_balance_includes_paid",
                "D": "mcq_loan_balance_includes_paid",
            },
            "explanation": "Immediately after payment 4, only the 6 unpaid payments at t=5..10 remain, and their ordinary PV lands at t=4.",
            "formula_keys": ("pv_annuity",),
            "unlisted": (),
        },
        {
            "question": (
                "Three 5-year loans each borrow HK$10,000 at 6% annually: pure discount, interest-only, "
                "and equal-payment fully amortising. Which requires the largest total cash outflow?"
            ),
            "choices": {
                "A": "Pure discount loan",
                "B": "Interest-only loan",
                "C": "Fully amortising equal-payment loan",
                "D": "All three have the exact same total cash outflow",
            },
            "answer": "A",
            "distractors": {
                "B": "mcq_loan_methods_compare",
                "C": "mcq_loan_methods_compare",
                "D": "mcq_loan_methods_compare",
            },
            "explanation": "A pure discount loan delays all principal and interest until t=5 (HK$13,382.26), exceeding interest-only (HK$13,000) and amortising (HK$11,869.82).",
            "formula_keys": ("pv_annuity", "pv_lump"),
            "unlisted": (),
        },
    ),

    # ------------------------------------------------------------------
    # Chapter 4: Interest Rates, Consumer Loans and Inflation (4 mixed = 10)
    # ------------------------------------------------------------------
    "ch04_apr_ear_compounding": (
        {
            "question": (
                "Bank A quotes 12% APR compounded semi-annually; Bank B quotes 12% APR compounded monthly. "
                "Which loan has the higher Effective Annual Rate (EAR)?"
            ),
            "choices": {
                "A": "Bank A, because each periodic rate (6%) is larger.",
                "B": "Bank B, because interest compounds 12 times per year (12.68% vs 12.36%).",
                "C": "Both have the exact same EAR of 12%.",
                "D": "Bank A, because semi-annual compounding doubles the APR.",
            },
            "answer": "B",
            "distractors": {
                "A": "mcq_ear_frequency",
                "C": "mcq_ear_frequency",
                "D": "mcq_ear_frequency",
            },
            "explanation": "For a fixed positive APR, more frequent compounding raises EAR: (1.01)^12 - 1 = 12.68% > (1.06)^2 - 1 = 12.36%.",
            "formula_keys": ("periodic_rate", "ear"),
            "unlisted": (),
        },
        {
            "question": "You are given an Effective Annual Rate (EAR) of 12.68% and need the monthly periodic rate for a monthly annuity. Which formula is right?",
            "choices": {
                "A": "0.1268 / 12",
                "B": "(1.1268)^12 - 1",
                "C": "(1.1268)^(1/12) - 1",
                "D": "0.1268 * 12",
            },
            "answer": "C",
            "distractors": {
                "A": "mcq_ear_to_periodic",
                "B": "mcq_ear_to_periodic",
                "D": "mcq_ear_to_periodic",
            },
            "explanation": "Because EAR already embeds intra-year compounding, convert to a monthly rate using (1 + EAR)^(1/12) - 1 = 1.00%.",
            "formula_keys": ("ear",),
            "unlisted": (),
        },
        {
            "question": "Holding a positive APR fixed, what happens to EAR as the compounding frequency m increases toward infinity?",
            "choices": {
                "A": "EAR rises without bound toward infinity.",
                "B": "EAR remains permanently equal to the stated APR.",
                "C": "EAR decreases as each periodic rate APR/m gets smaller.",
                "D": "EAR rises at a diminishing rate and approaches the finite limit e^APR - 1.",
            },
            "answer": "D",
            "distractors": {
                "A": "mcq_ear_continuous_bound",
                "B": "mcq_ear_continuous_bound",
                "C": "mcq_ear_frequency",
            },
            "explanation": "As m approaches infinity, (1 + APR/m)^m - 1 converges upward to the finite continuous-compounding limit e^APR - 1.",
            "formula_keys": ("periodic_rate", "ear"),
            "unlisted": (),
        },
    ),
    "ch04_consumer_loans": (
        {
            "question": (
                "A 1-year HK$10,000 single-payment discount loan has an 8% stated discount rate (HK$800 deducted upfront). "
                "Why is its effective annual rate 8.70% rather than 8.00%?"
            ),
            "choices": {
                "A": "Because interest is paid on HK$9,200 of net proceeds actually received at t=0.",
                "B": "Because discount loans compound interest monthly by law.",
                "C": "Because the borrower repays HK$10,800 at maturity.",
                "D": "Because 8% is multiplied by 1.087 for inflation.",
            },
            "answer": "A",
            "distractors": {
                "B": "mcq_discount_loan_base",
                "C": "mcq_discount_loan_base",
                "D": "mcq_discount_loan_base",
            },
            "explanation": "Deducting HK$800 upfront leaves HK$9,200 in net proceeds, so the effective cost is 800 / 9,200 = 8.70%.",
            "formula_keys": ("discount_loan",),
            "unlisted": (),
        },
        {
            "question": "A 1-year monthly add-on loan quotes 6% on HK$12,000, yet its approximate APR is 11.08%. Why is the true APR nearly double?",
            "choices": {
                "A": "The lender charges two years of interest in one year.",
                "B": "Add-on loans deduct all interest upfront from proceeds.",
                "C": "Interest is charged on full HK$12,000 while repayments halve the average balance.",
                "D": "The borrower receives HK$12,720 in cash at t=0.",
            },
            "answer": "C",
            "distractors": {
                "A": "mcq_addon_balance",
                "B": "mcq_discount_loan_base",
                "D": "mcq_addon_balance",
            },
            "explanation": "Add-on interest uses the initial principal all year while repayments shrink the balance, giving APR_approx = 2mI / [P(N+1)] = 11.08%.",
            "formula_keys": ("addon_apr",),
            "unlisted": (),
        },
        {
            "question": (
                "Three 1-year consumer loans all quote a 9% headline rate: a simple-interest lump-sum loan, "
                "a single-payment discount loan, and a monthly add-on instalment loan. Which has the highest effective cost?"
            ),
            "choices": {
                "A": "Simple-interest lump-sum loan",
                "B": "Single-payment discount loan",
                "C": "Monthly add-on instalment loan",
                "D": "All three have the exact same 9% effective cost",
            },
            "answer": "C",
            "distractors": {
                "A": "mcq_consumer_loan_rank",
                "B": "mcq_consumer_loan_rank",
                "D": "mcq_consumer_loan_rank",
            },
            "explanation": "At a 9% headline rate, add-on monthly (~16.62% APR) costs most, followed by discount (9.89%), then simple interest (9.00%).",
            "formula_keys": ("simple_interest", "discount_loan", "addon_apr"),
            "unlisted": (),
        },
    ),
    "ch04_nominal_real_fisher": (
        {
            "question": "With 10% nominal return and 5% inflation, how does the exact Fisher real rate compare to 10% - 5% = 5%?",
            "choices": {
                "A": "Higher (5.25%), as the cross-term adds to the real rate.",
                "B": "Identical (5.00%), as Fisher is exact subtraction.",
                "C": "Negative (-4.55%), as inflation turns real returns negative.",
                "D": "Lower (4.76%), from (1.10 / 1.05) - 1.",
            },
            "answer": "D",
            "distractors": {
                "A": "mcq_fisher_exact_vs_linear",
                "B": "mcq_fisher_exact_vs_linear",
                "C": "mcq_fisher_exact_vs_linear",
            },
            "explanation": "Exact Fisher gives r_real = 1.10 / 1.05 - 1 = 4.76%, below 5% because the linear rule omits the cross-term r_real * h.",
            "formula_keys": ("fisher",),
            "unlisted": (),
        },
        {
            "question": "To compute the exact present value today of future cash flows under inflation, which rule is always consistent?",
            "choices": {
                "A": "Discount nominal cash flows at the real rate.",
                "B": "Discount real cash flows at the nominal rate.",
                "C": "Discount nominal cash flows at the inflation rate alone.",
                "D": "Discount nominal cash flows at the nominal rate, or real cash flows at the real rate.",
            },
            "answer": "D",
            "distractors": {
                "A": "mcq_nominal_real_match",
                "B": "mcq_nominal_real_match",
                "C": "mcq_nominal_real_match",
            },
            "explanation": "Matching nominal-with-nominal or real-with-real yields the exact same PV today; mixing them biases PV by the inflation factor.",
            "formula_keys": ("fisher", "pv_lump"),
            "unlisted": (),
        },
    ),
    "ch04_risk_free_premiums": (
        {
            "question": (
                "Compared with a 3-month domestic Treasury bill, which risk premiums are added to the yield "
                "of a 10-year thinly traded corporate bond?"
            ),
            "choices": {
                "A": "Real risk-free rate and inflation premium only.",
                "B": "Default risk, liquidity, and maturity risk premiums.",
                "C": "Inflation premium and real risk-free rate, minus default risk.",
                "D": "Maturity risk premium only, since corporate bonds have no liquidity risk.",
            },
            "answer": "B",
            "distractors": {
                "A": "mcq_risk_premium_components",
                "C": "mcq_risk_premium_components",
                "D": "mcq_risk_premium_components",
            },
            "explanation": "Short-term T-bills already embed r* and expected inflation; the long-term illiquid corporate bond adds DRP, LP, and MRP.",
            "formula_keys": ("risk_free",),
            "unlisted": (),
        },
        {
            "question": "Which component of a bond's nominal yield compensates investors specifically for expected erosion of purchasing power?",
            "choices": {
                "A": "Default risk premium (DRP)",
                "B": "Liquidity premium (LP)",
                "C": "Inflation premium (IP)",
                "D": "Maturity risk premium (MRP)",
            },
            "answer": "C",
            "distractors": {
                "A": "mcq_inflation_premium_role",
                "B": "mcq_inflation_premium_role",
                "D": "mcq_inflation_premium_role",
            },
            "explanation": "The inflation premium offsets expected price-level increases over the security's life so investors preserve real purchasing power.",
            "formula_keys": ("risk_free",),
            "unlisted": (),
        },
    ),

    # ------------------------------------------------------------------
    # Chapter 5: Financial Markets, Margin & Behaviour (3 pure + 1 mixed = 12)
    # ------------------------------------------------------------------
    "ch05_invest_vs_spec_types": (
        {
            "question": "Which financial instrument trades in the money market rather than the capital market?",
            "choices": {
                "A": "90-day Treasury bills and commercial paper",
                "B": "20-year corporate debentures",
                "C": "Common shares of a listed utility",
                "D": "Perpetual cumulative preferred stock",
            },
            "answer": "A",
            "distractors": {
                "B": "mcq_money_vs_capital_mkt",
                "C": "mcq_money_vs_capital_mkt",
                "D": "mcq_money_vs_capital_mkt",
            },
            "explanation": "The money market trades short-term, liquid debt maturing within one year; long-term bonds and equities belong to the capital market.",
            "formula_keys": (),
            "unlisted": (),
        },
        {
            "question": "Which action best represents speculating rather than investing?",
            "choices": {
                "A": "Holding a broad equity index fund over 20 years for retirement.",
                "B": "Buying investment-grade bonds to collect steady semi-annual coupons.",
                "C": "Buying weekly out-of-the-money call options to bet on an overnight earnings jump.",
                "D": "Reinvesting dividends from mature utilities into a diversified portfolio.",
            },
            "answer": "C",
            "distractors": {
                "A": "mcq_invest_vs_speculate",
                "B": "mcq_invest_vs_speculate",
                "D": "mcq_invest_vs_speculate",
            },
            "explanation": "Speculating targets rapid, uncertain short-term price swings with high downside risk rather than long-term fundamental cash flows.",
            "formula_keys": (),
            "unlisted": (),
        },
        {
            "question": "What defines a derivative security such as a stock option or commodity futures contract?",
            "choices": {
                "A": "It always represents direct ownership voting rights in a corporation.",
                "B": "Its value derives from an underlying asset, and it can be used for hedging or speculation.",
                "C": "It is a risk-free government security maturing in under 90 days.",
                "D": "It can legally be used only by speculators, never to hedge risk.",
            },
            "answer": "B",
            "distractors": {
                "A": "mcq_derivative_definition",
                "C": "mcq_money_vs_capital_mkt",
                "D": "mcq_derivative_definition",
            },
            "explanation": "Derivatives derive their payoff from an underlying asset or rate and serve both hedgers reducing risk and speculators seeking exposure.",
            "formula_keys": (),
            "unlisted": (),
        },
    ),
    "ch05_markets_mechanics": (
        {
            "question": (
                "An investor buys 500 existing shares of a listed firm on a stock exchange from another investor. "
                "Who receives the purchase proceeds?"
            ),
            "choices": {
                "A": "The issuing corporation, as fresh paid-in equity.",
                "B": "The investment bank that led the original IPO years ago.",
                "C": "The selling investor, because it is a secondary-market trade.",
                "D": "The stock exchange, which keeps the entire principal.",
            },
            "answer": "C",
            "distractors": {
                "A": "mcq_primary_vs_secondary",
                "B": "mcq_primary_vs_secondary",
                "D": "mcq_primary_vs_secondary",
            },
            "explanation": "Only primary-market issues send proceeds to the firm; in secondary markets, cash transfers solely from the buyer to the seller.",
            "formula_keys": (),
            "unlisted": (),
        },
        {
            "question": (
                "You own shares currently trading at HK$50 and want to trigger an automatic sell order "
                "only if the price falls to HK$45. Which order should you place?"
            ),
            "choices": {
                "A": "A market sell order now.",
                "B": "A sell limit order at HK$45.",
                "C": "A buy limit order at HK$45.",
                "D": "A stop-loss (stop-sell) order at HK$45.",
            },
            "answer": "D",
            "distractors": {
                "A": "mcq_order_type_stop",
                "B": "mcq_order_type_stop",
                "C": "mcq_order_type_stop",
            },
            "explanation": "A stop-loss order stays dormant until price drops to HK$45; a sell limit at HK$45 would sell immediately at HK$50.",
            "formula_keys": (),
            "unlisted": (),
        },
        {
            "question": "Why does a short seller of common stock face theoretically unlimited potential loss?",
            "choices": {
                "A": "A stock's price has no upper ceiling, so buying back borrowed shares can cost an unbounded amount.",
                "B": "A stock's price can fall below zero without limit.",
                "C": "Short sellers profit only when the share price rises.",
                "D": "Brokers charge a 100% commission on every short sale.",
            },
            "answer": "A",
            "distractors": {
                "B": "mcq_short_selling_risk",
                "C": "mcq_short_selling_risk",
                "D": "mcq_short_selling_risk",
            },
            "explanation": "A short seller profits if price falls (max gain capped at the initial sale proceeds), but loses without bound if price keeps rising.",
            "formula_keys": (),
            "unlisted": (),
        },
    ),
    "ch05_margin_trading": (
        {
            "question": (
                "You buy shares on margin with a 50% initial margin (ignoring interest and fees). "
                "If the stock price drops 15%, what is your percentage return on equity?"
            ),
            "choices": {
                "A": "-7.5%",
                "B": "-15.0%",
                "C": "-30.0%",
                "D": "+30.0%",
            },
            "answer": "C",
            "distractors": {
                "A": "mcq_margin_leverage",
                "B": "mcq_margin_leverage",
                "D": "mcq_margin_leverage",
            },
            "explanation": "At 50% initial margin (2x leverage), equity absorbs the entire dollar price drop while the loan is fixed: -15% x 2 = -30%.",
            "formula_keys": (),
            "unlisted": ("margin_call",),
        },
        {
            "question": (
                "Holding purchase price P0 and initial margin IM constant, what happens to the margin call price "
                "if the broker raises the maintenance margin requirement MM?"
            ),
            "choices": {
                "A": "The margin call price rises, triggering a call after a smaller price drop.",
                "B": "The margin call price falls, giving the investor more downside cushion.",
                "C": "The margin call price stays unchanged because it depends only on IM.",
                "D": "Margin calls are eliminated once MM exceeds 25%.",
            },
            "answer": "A",
            "distractors": {
                "B": "mcq_margin_call_statics",
                "C": "mcq_margin_call_statics",
                "D": "mcq_margin_call_statics",
            },
            "explanation": "In P_call = P0 * (1 - IM) / (1 - MM), a higher MM shrinks (1 - MM) in the denominator, raising P_call.",
            "formula_keys": (),
            "unlisted": ("margin_call",),
        },
        {
            "question": "You buy stock at HK$80 with 50% initial margin and 20% maintenance margin. At what price is a margin call first triggered?",
            "choices": {
                "A": "HK$32.00",
                "B": "HK$40.00",
                "C": "HK$50.00",
                "D": "HK$64.00",
            },
            "answer": "C",
            "distractors": {
                "A": "mcq_margin_call_formula",
                "B": "mcq_margin_call_formula",
                "D": "mcq_margin_call_formula",
            },
            "explanation": "Using the unlisted formula P_call = P0 * (1 - IM) / (1 - MM) = 80 * 0.50 / 0.80 = HK$50.00.",
            "formula_keys": (),
            "unlisted": ("margin_call",),
        },
    ),
    "ch05_risk_attitude_biases": (
        {
            "question": (
                "An investor strictly prefers a guaranteed HK$1,000 over a 50/50 gamble paying HK$2,000 or HK$0 "
                "(expected value HK$1,000). This investor is:"
            ),
            "choices": {
                "A": "Risk-seeking",
                "B": "Risk-averse",
                "C": "Risk-neutral",
                "D": "Overconfident",
            },
            "answer": "B",
            "distractors": {
                "A": "mcq_risk_attitude_class",
                "C": "mcq_risk_attitude_class",
                "D": "mcq_overconfidence_bias",
            },
            "explanation": "A risk-averse investor dislikes uncertainty and rejects a fair gamble in favor of the certain equivalent expected payoff.",
            "formula_keys": (),
            "unlisted": (),
        },
        {
            "question": (
                "Repeatedly selling winning stocks quickly to lock in small gains while refusing to sell losing stocks "
                "in hopes of breaking even illustrates:"
            ),
            "choices": {
                "A": "Herd behaviour",
                "B": "Confirmation bias",
                "C": "Operational efficiency",
                "D": "The disposition effect (driven by loss aversion)",
            },
            "answer": "D",
            "distractors": {
                "A": "mcq_disposition_bias",
                "B": "mcq_disposition_bias",
                "C": "mcq_disposition_bias",
            },
            "explanation": "Loss aversion makes realizing paper losses painful, driving the disposition effect: selling winners too soon and holding losers too long.",
            "formula_keys": (),
            "unlisted": (),
        },
        {
            "question": "In behavioural finance, investor overconfidence most directly leads to which costly mistake?",
            "choices": {
                "A": "Excessive trading that drags down net returns through transaction costs and poor timing.",
                "B": "Holding 100% of wealth in short-term Treasury bills.",
                "C": "Over-diversifying across low-cost global index funds.",
                "D": "Refusing to ever invest in common stocks.",
            },
            "answer": "A",
            "distractors": {
                "B": "mcq_overconfidence_bias",
                "C": "mcq_overconfidence_bias",
                "D": "mcq_risk_attitude_class",
            },
            "explanation": "Overconfident investors overestimate their private judgment, leading to frequent trading, higher fees, and under-diversified bets.",
            "formula_keys": (),
            "unlisted": (),
        },
    ),

    # ------------------------------------------------------------------
    # Chapter 6: Bond Valuation and Interest Rate Risk (3 mixed + 1 pure = 11)
    # ------------------------------------------------------------------
    "ch06_bond_components_pricing": (
        {
            "question": (
                "A 10-year, HK$1,000 par bond pays an 8% annual coupon semi-annually and yields 6% APR "
                "(compounded semi-annually). Which inputs (C, r, N) belong in the bond formula?"
            ),
            "choices": {
                "A": "C = HK$80, r = 6%, N = 10",
                "B": "C = HK$40, r = 6%, N = 20",
                "C": "C = HK$40, r = 3%, N = 20",
                "D": "C = HK$80, r = 3%, N = 20",
            },
            "answer": "C",
            "distractors": {
                "A": "mcq_bond_semiannual_scale",
                "B": "mcq_bond_semiannual_scale",
                "D": "mcq_bond_semiannual_scale",
            },
            "explanation": "For semi-annual coupons, halve the annual coupon (HK$40), halve the annual YTM (3%), and double years to maturity (20).",
            "formula_keys": ("bond_price",),
            "unlisted": (),
        },
        {
            "question": "A 15-year semi-annual coupon bond was issued 4 years ago. How many coupon periods N remain for pricing it today?",
            "choices": {
                "A": "11",
                "B": "22",
                "C": "30",
                "D": "8",
            },
            "answer": "B",
            "distractors": {
                "A": "mcq_bond_semiannual_scale",
                "C": "mcq_bond_remaining_periods",
                "D": "mcq_bond_remaining_periods",
            },
            "explanation": "Only the 11 remaining years matter for valuation today, giving N = 11 x 2 = 22 remaining semi-annual coupon periods.",
            "formula_keys": ("bond_price",),
            "unlisted": (),
        },
        {
            "question": "The market price of a standard fixed-rate coupon bond equals the sum of:",
            "choices": {
                "A": "PV of remaining coupons plus PV of par value, both discounted at the market periodic YTM.",
                "B": "PV of remaining coupons plus undiscounted par value, discounted at the coupon rate.",
                "C": "FV of past coupons plus PV of par value, discounted at the coupon rate.",
                "D": "PV of an annuity due of coupons plus PV of par value, discounted at inflation.",
            },
            "answer": "A",
            "distractors": {
                "B": "mcq_bond_decomp",
                "C": "mcq_bond_decomp",
                "D": "mcq_bond_decomp",
            },
            "explanation": "A coupon bond splits into an ordinary coupon annuity plus a par lump sum at maturity, both discounted at the periodic YTM.",
            "formula_keys": ("bond_price", "pv_annuity", "pv_lump"),
            "unlisted": (),
        },
    ),
    "ch06_zero_coupon": (
        {
            "question": "Why does a zero-coupon bond always trade below its face value whenever its YTM is positive?",
            "choices": {
                "A": "Because zero-coupon bonds carry higher default risk than all coupon bonds.",
                "B": "Because it pays no periodic coupons, so buying below par is the only source of positive return.",
                "C": "Because face value is paid only if the issuer earns net profit.",
                "D": "Because its maturity is always shorter than one year.",
            },
            "answer": "B",
            "distractors": {
                "A": "mcq_zero_discount_reason",
                "C": "mcq_zero_discount_reason",
                "D": "mcq_zero_discount_reason",
            },
            "explanation": "With C = 0 and r > 0, P = F / (1 + r)^N < F; the investor earns return purely through price accretion up to par.",
            "formula_keys": ("zero_coupon", "pv_lump"),
            "unlisted": (),
        },
        {
            "question": (
                "A 4-year HK$1,000 zero-coupon bond priced at 5% annual YTM rises from HK$822.70 today "
                "to HK$863.84 one year later at unchanged YTM. What is the HK$41.14 increase?"
            ),
            "choices": {
                "A": "A cash coupon paid into the investor's bank account.",
                "B": "An unexpected windfall caused by falling market yields.",
                "C": "Year 1 implied (accrued) interest equal to 5% of opening price.",
                "D": "A default risk penalty charged by the bond trustee.",
            },
            "answer": "C",
            "distractors": {
                "A": "mcq_zero_implied_interest",
                "B": "mcq_zero_implied_interest",
                "D": "mcq_zero_implied_interest",
            },
            "explanation": "Even without cash coupons, a zero-coupon bond accretes toward par each year; P1 - P0 = 0.05 x 822.70 = HK$41.14 is implied interest.",
            "formula_keys": ("zero_coupon",),
            "unlisted": (),
        },
    ),
    "ch06_ytm_coupon_relation": (
        {
            "question": "A HK$1,000 par bond with a 5% annual coupon currently trades at HK$940. Which ordering of yields is correct?",
            "choices": {
                "A": "Coupon rate (5%) > Current yield > YTM",
                "B": "YTM = Current yield = Coupon rate (5%)",
                "C": "Current yield > YTM > Coupon rate (5%)",
                "D": "YTM > Current yield > Coupon rate (5%)",
            },
            "answer": "D",
            "distractors": {
                "A": "mcq_bond_discount_ordering",
                "B": "mcq_bond_discount_ordering",
                "C": "mcq_bond_discount_ordering",
            },
            "explanation": "For a discount bond (P < F), current yield exceeds coupon rate and positive pull-to-par makes YTM exceed current yield.",
            "formula_keys": ("bond_price",),
            "unlisted": (),
        },
        {
            "question": (
                "A 10-year bond sells at a premium (P > F) today. Assuming market YTM stays constant until maturity, "
                "how does the bond's price move over time?"
            ),
            "choices": {
                "A": "It falls steadily toward par value F, generating a negative capital gains yield.",
                "B": "It rises steadily further above par value F each year.",
                "C": "It stays frozen at today's premium price until the maturity date.",
                "D": "It immediately drops to par after the first coupon is paid.",
            },
            "answer": "A",
            "distractors": {
                "B": "mcq_bond_pull_to_par",
                "C": "mcq_bond_pull_to_par",
                "D": "mcq_bond_pull_to_par",
            },
            "explanation": "At constant YTM, a premium bond pulls downward toward par as maturity approaches, creating a negative capital gains yield.",
            "formula_keys": ("bond_price",),
            "unlisted": (),
        },
        {
            "question": (
                "Immediately after a 5% fixed-coupon bond is issued at par, market YTM jumps to 7%. "
                "What happens to the bond's coupon rate and market price?"
            ),
            "choices": {
                "A": "Coupon rate rises to 7% and market price stays at par.",
                "B": "Coupon rate stays fixed at 5% and market price falls below par.",
                "C": "Coupon rate stays fixed at 5% and market price rises above par.",
                "D": "Both coupon rate and market price fall below par.",
            },
            "answer": "B",
            "distractors": {
                "A": "mcq_bond_inverse_yield",
                "C": "mcq_bond_inverse_yield",
                "D": "mcq_bond_inverse_yield",
            },
            "explanation": "Fixed coupons are set by contract; when market YTM rises above 5%, price must drop below par so buyers earn 7%.",
            "formula_keys": ("bond_price",),
            "unlisted": (),
        },
    ),
    "ch06_risks_ratings_features": (
        {
            "question": "Four default-free bonds all yield 6% YTM. Which suffers the largest percentage price drop if YTM rises to 7%?",
            "choices": {
                "A": "5-year, 8% coupon bond",
                "B": "5-year zero-coupon bond",
                "C": "20-year, 8% coupon bond",
                "D": "20-year zero-coupon bond",
            },
            "answer": "D",
            "distractors": {
                "A": "mcq_bond_ir_sensitivity",
                "B": "mcq_bond_ir_sensitivity",
                "C": "mcq_bond_ir_sensitivity",
            },
            "explanation": "Interest-rate sensitivity increases with longer maturity and lower coupon rate; a 20-year zero-coupon bond maximizes both.",
            "formula_keys": (),
            "unlisted": (),
        },
        {
            "question": "Compared with an otherwise identical non-callable bond, how does a call provision affect a bond's price and yield?",
            "choices": {
                "A": "Higher price and lower yield, because the call option helps investors.",
                "B": "Lower price and higher yield, because the issuer can redeem early when rates fall.",
                "C": "No effect on price or yield, because call options are rarely used.",
                "D": "Higher price and higher yield due to lower reinvestment risk.",
            },
            "answer": "B",
            "distractors": {
                "A": "mcq_bond_callable_effect",
                "C": "mcq_bond_callable_effect",
                "D": "mcq_bond_callable_effect",
            },
            "explanation": "A call option favors the issuer (who calls when rates drop), exposing investors to reinvestment risk, so they demand a lower price and higher yield.",
            "formula_keys": (),
            "unlisted": (),
        },
        {
            "question": "Which statement accurately describes bond credit ratings?",
            "choices": {
                "A": "Bonds rated BBB- (Baa3) or higher are investment-grade; BB+ (Ba1) or lower are speculative high-yield ('junk').",
                "B": "Only AAA-rated bonds are classified as investment-grade.",
                "C": "High-yield ('junk') bonds carry lower yields than Treasury bonds.",
                "D": "Credit ratings measure interest-rate duration rather than default risk.",
            },
            "answer": "A",
            "distractors": {
                "B": "mcq_bond_credit_rating",
                "C": "mcq_bond_credit_rating",
                "D": "mcq_bond_credit_rating",
            },
            "explanation": "Investment-grade spans AAA to BBB- (Aaa to Baa3); ratings below that cutoff are speculative-grade ('junk') requiring higher yields.",
            "formula_keys": (),
            "unlisted": (),
        },
    ),

    # ------------------------------------------------------------------
    # Chapter 7: Stock Valuation, Ratios and EMH (3 pure + 2 mixed = 15)
    # ------------------------------------------------------------------
    "ch07_stock_characteristics": (
        {
            "question": "If a corporation is liquidated, in what order are financial claims paid from remaining assets?",
            "choices": {
                "A": "Common shareholders, preferred shareholders, then bondholders.",
                "B": "Preferred shareholders, bondholders, then common shareholders.",
                "C": "Bondholders/creditors first, preferred shareholders second, common shareholders last.",
                "D": "All three classes share proceeds equally on a pro-rata basis.",
            },
            "answer": "C",
            "distractors": {
                "A": "mcq_stock_liquidation_order",
                "B": "mcq_stock_liquidation_order",
                "D": "mcq_stock_liquidation_order",
            },
            "explanation": "Creditors have senior priority, followed by preferred stockholders; common stockholders are residual claimants paid last.",
            "formula_keys": (),
            "unlisted": (),
        },
        {
            "question": "What does the 'cumulative' feature on preferred stock provide?",
            "choices": {
                "A": "Skipped preferred dividends accumulate in arrears and must be paid before any common dividends.",
                "B": "Skipping one preferred dividend automatically forces the firm into bankruptcy.",
                "C": "Preferred shareholders gain double voting rights at every annual meeting.",
                "D": "Preferred dividends automatically grow at the same rate as net income.",
            },
            "answer": "A",
            "distractors": {
                "B": "mcq_stock_cumulative_pref",
                "C": "mcq_stock_cumulative_pref",
                "D": "mcq_stock_cumulative_pref",
            },
            "explanation": "Cumulative arrears must be cleared before common stockholders receive dividends, though omission still does not trigger debt default.",
            "formula_keys": (),
            "unlisted": (),
        },
        {
            "question": "What does a common shareholder's preemptive right allow?",
            "choices": {
                "A": "Demanding cash dividends ahead of bond coupon payments.",
                "B": "Buying newly issued shares proportionally first to preserve their ownership percentage.",
                "C": "Forcing management to buy back their shares at book value.",
                "D": "Converting common shares into senior secured bonds at any time.",
            },
            "answer": "B",
            "distractors": {
                "A": "mcq_stock_preemptive_right",
                "C": "mcq_stock_preemptive_right",
                "D": "mcq_stock_preemptive_right",
            },
            "explanation": "A preemptive right lets existing common stockholders purchase new shares first in proportion to their stake to prevent dilution.",
            "formula_keys": (),
            "unlisted": (),
        },
    ),
    "ch07_performance_ratios": (
        {
            "question": (
                "A firm reports HK$50m net income, HK$10m in preferred dividends, and 20m common shares outstanding. "
                "What is its Earnings Per Share (EPS)?"
            ),
            "choices": {
                "A": "HK$2.50",
                "B": "HK$3.00",
                "C": "HK$0.50",
                "D": "HK$2.00",
            },
            "answer": "D",
            "distractors": {
                "A": "mcq_ratio_eps_pref",
                "B": "mcq_ratio_eps_pref",
                "C": "mcq_ratio_eps_pref",
            },
            "explanation": "EPS deducts preferred dividends first: (HK$50m - HK$10m) / 20m = HK$2.00 per common share.",
            "formula_keys": ("eps",),
            "unlisted": (),
        },
        {
            "question": (
                "Two peers both report EPS of HK$2.00, yet Firm X trades at a P/E of 22x while Firm Y trades at 11x. "
                "What best explains Firm X's higher P/E?"
            ),
            "choices": {
                "A": "Investors expect stronger future earnings growth or lower risk for Firm X.",
                "B": "Firm X is guaranteed to pay twice Firm Y's cash dividend.",
                "C": "Firm X must have half as many common shares outstanding.",
                "D": "Firm X's historical accounting book value is lower.",
            },
            "answer": "A",
            "distractors": {
                "B": "mcq_ratio_pe_meaning",
                "C": "mcq_ratio_pe_meaning",
                "D": "mcq_ratio_pe_meaning",
            },
            "explanation": "P/E reflects how much investors pay per dollar of current earnings; faster expected growth or lower risk supports a higher multiple.",
            "formula_keys": ("pe_ratio",),
            "unlisted": (),
        },
        {
            "question": "Which ratio measures net income earned per dollar of shareholders' equity?",
            "choices": {
                "A": "Net profit margin (NPM)",
                "B": "Return on equity (ROE)",
                "C": "Dividend yield",
                "D": "Book value per share",
            },
            "answer": "B",
            "distractors": {
                "A": "mcq_ratio_roe_id",
                "C": "mcq_ratio_roe_id",
                "D": "mcq_ratio_roe_id",
            },
            "explanation": "ROE = Net income / Shareholders' equity, whereas NPM divides by sales, dividend yield is D1/P0, and BV/share is equity/shares.",
            "formula_keys": ("roe", "npm", "div_yield", "bv_share"),
            "unlisted": (),
        },
    ),
    "ch07_stock_valuation_ddm": (
        {
            "question": (
                "A firm just paid an annual dividend of HK$2.00. Dividends grow at 5% forever and required return is 10%. "
                "What is the stock's intrinsic value P0?"
            ),
            "choices": {
                "A": "HK$40.00",
                "B": "HK$14.00",
                "C": "HK$42.00",
                "D": "HK$20.00",
            },
            "answer": "C",
            "distractors": {
                "A": "mcq_ddm_d0_vs_d1",
                "B": "mcq_ddm_d0_vs_d1",
                "D": "mcq_ddm_d0_vs_d1",
            },
            "explanation": "Grow the just-paid dividend D0 once to D1 = 2.00(1.05) = HK$2.10, then P0 = 2.10 / (0.10 - 0.05) = HK$42.00.",
            "formula_keys": ("gordon",),
            "unlisted": (),
        },
        {
            "question": (
                "In a multi-stage DDM, dividends grow rapidly through D3 and then grow at constant rate g starting with D4. "
                "Where does P3 = D4 / (r - g) land and how far is it discounted to t=0?"
            ),
            "choices": {
                "A": "Lands at t=4; discount by 4 periods.",
                "B": "Lands at t=3; discount by 3 periods.",
                "C": "Lands at t=0; no discounting needed.",
                "D": "Lands at t=2; discount by 2 periods.",
            },
            "answer": "B",
            "distractors": {
                "A": "mcq_ddm_terminal_pin",
                "C": "mcq_ddm_terminal_pin",
                "D": "mcq_ddm_terminal_pin",
            },
            "explanation": "Gordon pins one period before its first constant-growth dividend D4—at t=3—so hop P3 back 3 periods to t=0.",
            "formula_keys": ("gordon", "pv_lump"),
            "unlisted": (),
        },
        {
            "question": "Rearranging the constant-growth model gives r = D1 / P0 + g. What do the two terms on the right represent?",
            "choices": {
                "A": "Expected dividend yield plus expected capital gains yield.",
                "B": "Net profit margin plus inflation rate.",
                "C": "Historical dividend yield minus book value growth.",
                "D": "Current bond yield plus default risk premium.",
            },
            "answer": "A",
            "distractors": {
                "B": "mcq_ddm_return_decomp",
                "C": "mcq_ddm_return_decomp",
                "D": "mcq_ddm_return_decomp",
            },
            "explanation": "Total required stock return splits into next year's dividend yield (D1/P0) and expected price growth rate (capital gains yield g).",
            "formula_keys": ("gordon",),
            "unlisted": (),
        },
    ),
    "ch07_ddm_shortcomings": (
        {
            "question": "Why cannot the constant-growth formula P0 = D1/(r - g) be applied directly to a startup growing at 18% when r = 12%?",
            "choices": {
                "A": "Because startup stocks never have a required return r.",
                "B": "Because g >= r produces a negative or infinite denominator; supernormal growth cannot last forever.",
                "C": "Because Gordon requires g to be strictly negative.",
                "D": "Because Gordon works only for preferred stocks with g = 0.",
            },
            "answer": "B",
            "distractors": {
                "A": "mcq_ddm_r_gt_g",
                "C": "mcq_ddm_r_gt_g",
                "D": "mcq_ddm_r_gt_g",
            },
            "explanation": "The Gordon model requires r > g; temporary rapid growth must be valued with a multi-stage model transitioning to g < r.",
            "formula_keys": (),
            "unlisted": (),
        },
        {
            "question": "Why do many profitable listed companies pay zero cash dividends yet trade at high share prices?",
            "choices": {
                "A": "They reinvest profits in positive-NPV growth or return cash via share buybacks.",
                "B": "Because zero-dividend stocks are guaranteed to be risk-free.",
                "C": "Because dividend payments permanently destroy corporate assets.",
                "D": "Because the constant-growth DDM assigns infinite value when D1 = 0.",
            },
            "answer": "A",
            "distractors": {
                "B": "mcq_ddm_buybacks",
                "C": "mcq_ddm_buybacks",
                "D": "mcq_ddm_buybacks",
            },
            "explanation": "Firms create shareholder value through profitable reinvestment and share repurchases ('disappearing dividends'), limiting plain DDM.",
            "formula_keys": (),
            "unlisted": (),
        },
        {
            "question": "Why is the constant-growth DDM valuation highly sensitive to tiny estimation errors in r or g?",
            "choices": {
                "A": "Because r and g are multiplied together in the numerator.",
                "B": "Because D1 is ignored once r exceeds g.",
                "C": "Because dividends are guaranteed like government bond coupons.",
                "D": "Because the small difference (r - g) sits in the denominator, amplifying small shifts.",
            },
            "answer": "D",
            "distractors": {
                "A": "mcq_ddm_sensitivity",
                "B": "mcq_ddm_sensitivity",
                "C": "mcq_ddm_sensitivity",
            },
            "explanation": "When (r - g) is small, shifting either estimate by 1% dramatically alters the multiplier 1 / (r - g) and estimated share value.",
            "formula_keys": (),
            "unlisted": (),
        },
    ),
    "ch07_emh": (
        {
            "question": "How does operational efficiency differ from informational efficiency?",
            "choices": {
                "A": "Operational means zero volatility; informational means guaranteed gains.",
                "B": "Operational applies only to bonds; informational only to stocks.",
                "C": "Operational legalizes insider trades; informational bans fees.",
                "D": "Operational means low costs and fast execution; informational means prices rapidly reflect information.",
            },
            "answer": "D",
            "distractors": {
                "A": "mcq_emh_op_vs_info",
                "B": "mcq_emh_op_vs_info",
                "C": "mcq_emh_op_vs_info",
            },
            "explanation": "Operational efficiency measures low transaction friction, whereas informational efficiency (EMH) measures how quickly prices absorb news.",
            "formula_keys": (),
            "unlisted": (),
        },
        {
            "question": (
                "An analyst earns consistent abnormal risk-adjusted profits solely by trading on public annual "
                "financial statements one day after release. Which EMH forms are violated?"
            ),
            "choices": {
                "A": "Weak form only",
                "B": "Strong form only",
                "C": "Semi-strong and strong forms",
                "D": "None of the EMH forms",
            },
            "answer": "C",
            "distractors": {
                "A": "mcq_emh_form_violation",
                "B": "mcq_emh_form_violation",
                "D": "mcq_emh_form_violation",
            },
            "explanation": "Beating the market using public accounting reports violates semi-strong form and therefore also strong form, while weak form may still hold.",
            "formula_keys": (),
            "unlisted": (),
        },
        {
            "question": "If a stock market is weak-form efficient, which approach should fail to consistently earn abnormal risk-adjusted returns?",
            "choices": {
                "A": "Trading on confidential, non-public takeover bids.",
                "B": "Technical analysis using past price charts and historical trading volume.",
                "C": "Holding a diversified index fund to earn the market risk premium.",
                "D": "Investing in Treasury bills to earn the risk-free rate.",
            },
            "answer": "B",
            "distractors": {
                "A": "mcq_emh_weak_implication",
                "C": "mcq_emh_weak_implication",
                "D": "mcq_emh_weak_implication",
            },
            "explanation": "Weak-form efficiency states that current prices already reflect all historical price and volume data, negating technical chart patterns.",
            "formula_keys": (),
            "unlisted": (),
        },
    ),

    # ------------------------------------------------------------------
    # Chapter 8: Risk, Return and Portfolio Diversification (4 mixed = 10)
    # ------------------------------------------------------------------
    "ch08_hpr_ear_averages": (
        {
            "question": "You buy a stock for HK$50, collect a HK$2 dividend, and sell it for HK$53. What is your Holding Period Return (HPR)?",
            "choices": {
                "A": "6.00%",
                "B": "4.00%",
                "C": "9.43%",
                "D": "10.00%",
            },
            "answer": "D",
            "distractors": {
                "A": "mcq_hpr_components",
                "B": "mcq_hpr_components",
                "C": "mcq_hpr_components",
            },
            "explanation": "HPR = (53 - 50 + 2) / 50 = 5 / 50 = 10.00% (4% dividend yield plus 6% capital gains yield).",
            "formula_keys": ("hpr",),
            "unlisted": (),
        },
        {
            "question": "A stock returns +50% in Year 1 and -50% in Year 2. What are its arithmetic mean and geometric mean returns?",
            "choices": {
                "A": "Arithmetic 0.00%; geometric -13.40%.",
                "B": "Arithmetic 0.00%; geometric 0.00%.",
                "C": "Arithmetic -13.40%; geometric 0.00%.",
                "D": "Arithmetic +13.40%; geometric -13.40%.",
            },
            "answer": "A",
            "distractors": {
                "B": "mcq_arith_vs_geom_calc",
                "C": "mcq_arith_vs_geom_calc",
                "D": "mcq_arith_vs_geom_calc",
            },
            "explanation": "Arithmetic mean is (50% - 50%)/2 = 0%; compound wealth factor is 1.5 x 0.5 = 0.75, giving geometric mean sqrt(0.75) - 1 = -13.40%.",
            "formula_keys": ("arith_mean", "geom_mean"),
            "unlisted": (),
        },
        {
            "question": "Which return average accurately reports the actual compound annual growth rate of investor wealth over a past multi-year period?",
            "choices": {
                "A": "Arithmetic mean return",
                "B": "Geometric mean return",
                "C": "Simple average of dividend yields",
                "D": "Unweighted sum of annual returns",
            },
            "answer": "B",
            "distractors": {
                "A": "mcq_arith_vs_geom_use",
                "C": "mcq_arith_vs_geom_use",
                "D": "mcq_arith_vs_geom_use",
            },
            "explanation": "The geometric mean captures multi-period compounding, whereas the arithmetic mean overstates compounded wealth growth when returns fluctuate.",
            "formula_keys": ("arith_mean", "geom_mean"),
            "unlisted": (),
        },
    ),
    "ch08_hist_risk_normal": (
        {
            "question": "When computing historical sample variance from T past annual returns, why do we divide the sum of squared deviations by T - 1?",
            "choices": {
                "A": "Because using the sample mean consumes one degree of freedom, making T - 1 unbiased.",
                "B": "Because the first year's return is always zero.",
                "C": "Because dividing by T - 1 makes variance smaller than dividing by T.",
                "D": "Because sample returns always sum to exactly 1.",
            },
            "answer": "A",
            "distractors": {
                "B": "mcq_hist_var_t_minus_1",
                "C": "mcq_hist_var_t_minus_1",
                "D": "mcq_hist_var_t_minus_1",
            },
            "explanation": "Estimating the mean from the same T observations uses one degree of freedom; dividing by T - 1 yields an unbiased variance estimate.",
            "formula_keys": ("hist_var",),
            "unlisted": (),
        },
        {
            "question": (
                "A fund's annual returns are approximately normal with mean 8% and standard deviation 12%. "
                "Roughly what share of annual returns falls between -16% and +32%?"
            ),
            "choices": {
                "A": "50%",
                "B": "68%",
                "C": "95%",
                "D": "99.7%",
            },
            "answer": "C",
            "distractors": {
                "A": "mcq_normal_empirical",
                "B": "mcq_normal_empirical",
                "D": "mcq_normal_empirical",
            },
            "explanation": "The interval [-16%, +32%] equals 8% +/- 2(12%), which spans two standard deviations around the mean (~95% under the empirical rule).",
            "formula_keys": ("hist_var",),
            "unlisted": (),
        },
    ),
    "ch08_prob_expected_return_risk": (
        {
            "question": "Why does scenario variance sigma^2 = sum[p_i * (R_i - E[R])^2] NOT divide by N - 1?",
            "choices": {
                "A": "Because scenario returns are never squared.",
                "B": "Because each state is already weighted by its probability p_i summing to 1.",
                "C": "Because probability distributions always have zero variance.",
                "D": "Because expected return is always larger than every scenario return.",
            },
            "answer": "B",
            "distractors": {
                "A": "mcq_prob_var_weights",
                "C": "mcq_prob_var_weights",
                "D": "mcq_prob_var_weights",
            },
            "explanation": "A probability distribution computes an exact probability-weighted expectation directly using probabilities that sum to 1.",
            "formula_keys": ("prob_er", "prob_var"),
            "unlisted": (),
        },
        {
            "question": "Asset A has E[R] = 11%, sigma = 14%; Asset B has E[R] = 9%, sigma = 18%. For a risk-averse investor picking one asset:",
            "choices": {
                "A": "B dominates A because B has higher volatility.",
                "B": "Neither dominates since both are risky.",
                "C": "A and B are equally attractive.",
                "D": "A dominates B with higher return and lower risk.",
            },
            "answer": "D",
            "distractors": {
                "A": "mcq_mean_var_dominance",
                "B": "mcq_mean_var_dominance",
                "C": "mcq_mean_var_dominance",
            },
            "explanation": "By mean-variance dominance, any risk-averse investor strictly prefers an asset offering both higher expected return and lower standard deviation.",
            "formula_keys": ("prob_er", "prob_var"),
            "unlisted": (),
        },
    ),
    "ch08_portfolio_diversification": (
        {
            "question": (
                "You invest 50% in Stock A (E[R]=10%, sigma=20%) and 50% in Stock B (E[R]=14%, sigma=20%) "
                "with correlation rho = 0.2. What is true of the portfolio?"
            ),
            "choices": {
                "A": "E[Rp] = 12%, and portfolio sigma is strictly below 20%.",
                "B": "E[Rp] = 12%, and portfolio sigma equals exactly 20%.",
                "C": "E[Rp] is below 12%, and portfolio sigma is above 20%.",
                "D": "E[Rp] = 24%, and portfolio sigma equals 40%.",
            },
            "answer": "A",
            "distractors": {
                "B": "mcq_port_risk_vs_avg",
                "C": "mcq_port_risk_vs_avg",
                "D": "mcq_port_risk_vs_avg",
            },
            "explanation": "Portfolio expected return is the weighted average (12%), while rho = 0.2 < 1 cuts portfolio sigma to 15.49% < 20%.",
            "formula_keys": ("port_er", "port_var"),
            "unlisted": (),
        },
        {
            "question": "Which correlation coefficient rho between two risky stocks provides the greatest diversification risk reduction?",
            "choices": {
                "A": "rho = +1.0",
                "B": "rho = +0.5",
                "C": "rho = 0.0",
                "D": "rho = -1.0",
            },
            "answer": "D",
            "distractors": {
                "A": "mcq_port_corr_min_risk",
                "B": "mcq_port_corr_min_risk",
                "C": "mcq_port_corr_min_risk",
            },
            "explanation": "Lower correlation reduces the covariance term 2*wA*wB*rho*sigmaA*sigmaB; perfect negative correlation (-1.0) maximizes risk reduction.",
            "formula_keys": ("corr_ab", "port_var"),
            "unlisted": (),
        },
        {
            "question": "Why is correlation rho = Cov(A, B) / (sigmaA * sigmaB) easier to interpret than covariance alone?",
            "choices": {
                "A": "Correlation is always positive regardless of co-movement.",
                "B": "Correlation scales co-movement onto a unit-free range from -1 to +1.",
                "C": "Covariance can only be computed for risk-free assets.",
                "D": "Correlation equals portfolio expected return divided by variance.",
            },
            "answer": "B",
            "distractors": {
                "A": "mcq_cov_vs_corr",
                "C": "mcq_cov_vs_corr",
                "D": "mcq_cov_vs_corr",
            },
            "explanation": "Covariance carries squared-return units and depends on asset volatilities, whereas correlation standardizes co-movement to [-1, +1].",
            "formula_keys": ("cov_ab", "corr_ab"),
            "unlisted": (),
        },
    ),

    # ------------------------------------------------------------------
    # Chapter 9: International Finance and Exchange Rates (2 pure + 1 mixed = 9)
    # ------------------------------------------------------------------
    "ch09_fx_systems_equilibrium": (
        {
            "question": "The spot exchange rate moves from 150 JPY per 1 USD to 135 JPY per 1 USD. Which statement is correct?",
            "choices": {
                "A": "The USD appreciated, making US goods dearer in Japan.",
                "B": "The JPY depreciated, making Japanese goods dearer in the US.",
                "C": "The JPY appreciated and the USD depreciated, making US goods cheaper in JPY.",
                "D": "Neither currency changed value because both stayed positive.",
            },
            "answer": "C",
            "distractors": {
                "A": "mcq_fx_appreciation",
                "B": "mcq_fx_appreciation",
                "D": "mcq_fx_appreciation",
            },
            "explanation": "One USD now buys 135 JPY instead of 150 JPY, so the USD depreciated and the JPY appreciated, lowering JPY prices of US exports.",
            "formula_keys": (),
            "unlisted": (),
        },
        {
            "question": (
                "Under a floating exchange rate, if domestic real interest rates rise sharply above foreign rates "
                "(all else equal), what happens in the FX market?"
            ),
            "choices": {
                "A": "Demand for domestic currency rises, causing it to appreciate.",
                "B": "Demand for domestic currency falls, causing it to depreciate.",
                "C": "Supply of domestic currency shifts right with zero rate change.",
                "D": "The central bank must immediately abolish floating rates.",
            },
            "answer": "A",
            "distractors": {
                "B": "mcq_fx_interest_demand",
                "C": "mcq_fx_interest_demand",
                "D": "mcq_fx_interest_demand",
            },
            "explanation": "Higher domestic yields attract foreign capital inflows, increasing demand for domestic currency and pushing its exchange rate up.",
            "formula_keys": (),
            "unlisted": (),
        },
        {
            "question": (
                "Under a fixed exchange rate peg, market selling pushes a domestic currency toward the weak edge of its band. "
                "How does the central bank defend the peg?"
            ),
            "choices": {
                "A": "Print domestic currency to buy more foreign currency.",
                "B": "Sell foreign currency reserves and buy domestic currency.",
                "C": "Cut domestic interest rates to zero.",
                "D": "Forbid all foreign tourists from holding domestic banknotes.",
            },
            "answer": "B",
            "distractors": {
                "A": "mcq_fx_peg_defense",
                "C": "mcq_fx_peg_defense",
                "D": "mcq_fx_peg_defense",
            },
            "explanation": "Selling foreign reserves to purchase domestic currency absorbs excess domestic currency supply and supports the pegged rate.",
            "formula_keys": (),
            "unlisted": (),
        },
    ),
    "ch09_real_fx_rate": (
        {
            "question": (
                "Nominal FX is 100 JPY per 1 USD. A coffee costs USD 4 in the US and JPY 500 in Japan. "
                "Using Real FX = Nominal FX * (P_dom / P_for), what is the real exchange rate?"
            ),
            "choices": {
                "A": "0.80 Japanese coffees per US coffee",
                "B": "1.25 Japanese coffees per US coffee",
                "C": "0.008 Japanese coffees per US coffee",
                "D": "80.00 Japanese coffees per US coffee",
            },
            "answer": "A",
            "distractors": {
                "B": "mcq_real_fx_calc",
                "C": "mcq_real_fx_calc",
                "D": "mcq_real_fx_calc",
            },
            "explanation": "Real FX = 100 * (4 / 500) = 400 / 500 = 0.80 Japanese coffees per US coffee (US coffee is cheaper in common currency).",
            "formula_keys": (),
            "unlisted": ("real_fx",),
        },
        {
            "question": "With nominal FX in foreign per domestic unit, what does a higher Real FX = Nominal FX * (P_dom / P_for) signal?",
            "choices": {
                "A": "Domestic goods became cheaper, boosting exports.",
                "B": "Foreign goods became costlier, cutting imports.",
                "C": "Trade competitiveness never changes.",
                "D": "Domestic goods became relatively costlier (real appreciation), hurting exports.",
            },
            "answer": "D",
            "distractors": {
                "A": "mcq_real_fx_competitiveness",
                "B": "mcq_real_fx_competitiveness",
                "C": "mcq_real_fx_competitiveness",
            },
            "explanation": "A higher Real FX means one domestic basket buys more foreign baskets—domestic goods are relatively pricier, hurting exports.",
            "formula_keys": (),
            "unlisted": ("real_fx",),
        },
        {
            "question": (
                "Suppose nominal FX (foreign per domestic unit) is pegged at 10, while domestic inflation is 8% "
                "and foreign inflation is 2%. What happens to the real exchange rate?"
            ),
            "choices": {
                "A": "It stays constant because nominal FX is fixed.",
                "B": "It falls (real depreciation), boosting domestic exports.",
                "C": "It rises (real appreciation), eroding domestic export competitiveness.",
                "D": "It drops to zero once domestic inflation exceeds 5%.",
            },
            "answer": "C",
            "distractors": {
                "A": "mcq_real_fx_fixed_inflation",
                "B": "mcq_real_fx_fixed_inflation",
                "D": "mcq_real_fx_fixed_inflation",
            },
            "explanation": "With nominal FX fixed, higher domestic inflation increases P_dom / P_for, lifting Real FX and making domestic goods less competitive.",
            "formula_keys": (),
            "unlisted": ("real_fx",),
        },
    ),
    "ch09_ppp_long_run": (
        {
            "question": (
                "Under relative Purchasing Power Parity (PPP), if Country A has 7% annual inflation while Country B "
                "has 2% inflation in the long run, how should Country A's currency move?"
            ),
            "choices": {
                "A": "Appreciate by roughly 5% per year against Country B's currency.",
                "B": "Remain unchanged against Country B's currency.",
                "C": "Depreciate by roughly 5% per year against Country B's currency.",
                "D": "Appreciate by roughly 9% per year against Country B's currency.",
            },
            "answer": "C",
            "distractors": {
                "A": "mcq_ppp_inflation_diff",
                "B": "mcq_ppp_inflation_diff",
                "D": "mcq_ppp_inflation_diff",
            },
            "explanation": "Relative PPP predicts the higher-inflation country's currency depreciates by roughly the inflation gap (7% - 2% = 5%).",
            "formula_keys": (),
            "unlisted": (),
        },
        {
            "question": "Which factor is a primary reason absolute PPP fails to hold exactly in the short run?",
            "choices": {
                "A": "Non-tradable services (like local housing or haircuts), transport costs, and trade barriers.",
                "B": "The use of floating exchange rates between major economies.",
                "C": "Central banks publishing annual consumer price indices.",
                "D": "Identical prices for all tradable commodities worldwide.",
            },
            "answer": "A",
            "distractors": {
                "B": "mcq_ppp_failure_reason",
                "C": "mcq_ppp_failure_reason",
                "D": "mcq_ppp_failure_reason",
            },
            "explanation": "Non-tradables cannot be arbitraged across borders, and shipping costs, tariffs, and sticky prices block exact short-run PPP.",
            "formula_keys": (),
            "unlisted": (),
        },
        {
            "question": "In the long run, faster domestic productivity growth in tradable goods relative to trading partners tends to cause the domestic currency to:",
            "choices": {
                "A": "Depreciate steadily against foreign currencies.",
                "B": "Remain strictly fixed regardless of trade flows.",
                "C": "Lose its function as a store of value.",
                "D": "Appreciate, as lower domestic production costs boost global demand for domestic exports.",
            },
            "answer": "D",
            "distractors": {
                "A": "mcq_fx_long_run_prod",
                "B": "mcq_fx_long_run_prod",
                "C": "mcq_fx_long_run_prod",
            },
            "explanation": "Higher tradable-sector productivity lowers domestic costs relative to foreign rivals, raising export demand and appreciating the currency.",
            "formula_keys": (),
            "unlisted": (),
        },
    ),
}
