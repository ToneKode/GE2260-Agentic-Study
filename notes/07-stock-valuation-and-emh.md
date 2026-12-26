# 07 · Stock valuation, ratios and market efficiency

[Study guide](../README.md) · Independent revision notes · Amounts in HKD

**Where does a constant-growth terminal value land?** Just like a perpetuity, the Gordon formula $P_N = D_{N+1}/(r-g)$ pins **one period before its first growing dividend** — at $t=N$, **NOT** $t=N+1$. Discounting $P_N$ by $N+1$ periods or plugging in $D_0$ instead of $D_1$ are the top two stock-valuation mistakes.

## Common and preferred stock

| Feature | Common stock | Preferred stock |
|---|---|---|
| Voting rights | Usually yes (elect directors, vote by proxy) | Typically none |
| Dividends | Discretionary, variable; paid after preferred | Fixed stated rate; often **cumulative** (arrears paid before common) |
| Liquidation claim | Residual (last after debt and preferred) | Senior to common, junior to all debt |
| Structure | Pure equity with limited liability | Hybrid: equity-like (no maturity, missed dividend ≠ bankruptcy) with bond-like fixed payout |

Common shareholders have **limited liability** (losses are capped at their investment) and may hold a **preemptive right** to buy new shares first to keep their ownership stake intact.

## Key performance ratios

| Ratio | Formula | Interpretation |
|---|---|---|
| Dividend yield | $D_1 / P_0$ | Cash dividend return per HKD of share price |
| Book value per share | $(\text{Assets} - \text{Liabilities}) / \text{Shares}$ | Accounting common equity per share |
| Net profit margin (NPM) | $\text{Net income} / \text{Sales}$ | Profit retained per HKD of revenue |
| Return on equity (ROE) | $\text{Net income} / \text{Shareholders' equity}$ | Profit earned per HKD of shareholder equity |
| Earnings per share (EPS) | $(\text{Net income} - \text{Pref. div.}) / \text{Common shares}$ | Accounting earnings per common share |
| Price-to-earnings (P/E) | $P_0 / \text{EPS}$ | HKD paid by investors per HKD of earnings |

**Example.** Harbour Tech reports sales HKD 800m, net income HKD 96m, zero preferred dividends, common equity HKD 480m, 40m shares, share price HKD 36.00 and next dividend $D_1 = \text{HKD } 1.44$. Then $\text{NPM} = 96/800 = 12.00\%$, $\text{ROE} = 96/480 = 20.00\%$, $\text{BV/share} = 480/40 = \text{HKD } 12.00$, $\text{EPS} = 96/40 = \text{HKD } 2.40$, $\text{P/E} = 36/2.40 = 15.00\times$, and dividend yield $= 1.44/36 = 4.00\%$.

## Dividend discount models

A share's intrinsic value equals the PV of all expected future dividends (or, over a finite holding period $H$, $P_0 = \sum_{t=1}^H D_t/(1+r)^t + P_H/(1+r)^H$):

- **Zero-growth (preferred / flat dividend):** level perpetuity $P_0 = D/r$.
- **Constant-growth (Gordon model, requires $r > g$):** $P_0 = D_1/(r-g) = D_0(1+g)/(r-g)$. Check wording carefully: "just paid" is $D_0$ (grow it once to $D_1$); "expected next year" is already $D_1$. Always divide by $(r - g)$, never $(r + g)$. Match rate and dividend periods (convert to EAR if needed).

**Applied TVM (Plot → Pin → Hop): delayed and multi-stage DDM.** Whenever constant growth begins with dividend $D_{N+1}$, the terminal value $P_N = D_{N+1}/(r-g)$ **pins at $t=N$, NOT $t=N+1$**. Hop $P_N$ back **$N$ periods** and include every explicit dividend $D_1\ldots D_N$.

**Example (multi-stage).** A firm just paid $D_0 = \text{HKD } 2.00$. Dividends grow 20% for 2 years, then 4% forever. Required return $r = 10\%$.

| Year | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| Dividend | $D_0 = 2.00$ | $D_1 = 2.40$ | $D_2 = 2.88$ | $D_3 = 2.9952$ |
| Valuation | Target $P_0$ | | **Pin $P_2 = 49.92$** | *(first constant-growth div.)* |

- **Plot** explicit dividends $D_1 = 2.00(1.20) = 2.40$ and $D_2 = 2.40(1.20) = 2.88$, plus $D_3 = 2.88(1.04) = 2.9952$.
- **Pin** terminal value at **$t = 2$** (one tick before $D_3$): $P_2 = 2.9952 / (0.10 - 0.04) = \text{HKD } 49.92$.
- **Hop** explicit dividends and $P_2$ back to $t = 0$ (discount $P_2$ by **2** periods, not 3): $P_0 = 2.40/1.10 + (2.88 + 49.92)/1.10^2 \approx 2.18 + 43.64 = \text{HKD } 45.82$.

For a **delayed** dividend (no early payouts, first dividend $D_{N+1}$ growing at $g$ forever), pin $P_N = D_{N+1}/(r-g)$ at $t=N$ and hop $N$ steps back: $P_0 = P_N/(1+r)^N$.

## DDM limitations

- **Non-dividend payers and disappearing dividends:** many firms reinvest profits or return cash via share buybacks rather than dividends, making pure DDM impossible without assuming future payout dates.
- **Requires $r > g$:** Gordon fails whenever $g \ge r$ (producing negative or infinite values).
- **High input sensitivity:** tiny changes in estimated $r$ or $g$ swing $P_0$ sharply because $(r-g)$ sits in the denominator.
- **Uncertain payouts:** unlike bond coupons, dividends are not contractually guaranteed.

## Efficient market hypothesis

**Operational efficiency** means low transaction costs and fast trade execution. **Informational efficiency (EMH)** means prices adjust rapidly and unbiasedly to available information, preventing consistent abnormal risk-adjusted profits from that information. The three forms are nested ($\text{Strong} \supset \text{Semi-strong} \supset \text{Weak}$):

| EMH form | Information already in prices | Strategy that cannot consistently beat the market |
|---|---|---|
| **Weak** | Past prices and trading volume | Technical analysis (charts, historical patterns) |
| **Semi-strong** | All public information (past prices, earnings, news) | Technical and fundamental analysis of public data |
| **Strong** | All public and private (inside) information | Technical, fundamental and insider trading |

EMH does **not** mean prices never fluctuate or returns are zero — investors still earn fair returns for risk, and prices jump when genuinely *new* news arrives. If semi-strong form holds, weak form holds; if weak form fails, stronger forms also fail.

## Check yourself

1. A company **just paid** an annual dividend of HKD 3.00. Dividends grow 4% forever and $r = 10\%$. Find $P_0$.
2. A firm pays no dividends for 3 years, then pays HKD 4.00 at year 4, growing at 3% forever. At $r = 11\%$, find $P_0$.
3. If analysing public annual financial statements consistently generates abnormal risk-adjusted returns, which EMH forms are violated?

<details>
<summary>Check answers</summary>

1. Grow $D_0$ first: $D_1 = 3.00(1.04) = \text{HKD } 3.12$; $P_0 = 3.12 / (0.10 - 0.04) = \text{HKD } 52.00$.
2. Pin at $t = 3$ (one tick before $D_4$): $P_3 = 4.00 / (0.11 - 0.03) = \text{HKD } 50.00$. Hop 3 periods: $P_0 = 50.00 / 1.11^3 \approx \text{HKD } 36.56$.
3. **Semi-strong** and **strong** forms are violated (weak form can still hold because financial statements are public fundamental data, not past prices).

</details>

Original notes and examples © 2026 ToneKode · [MIT licence](../LICENSE). Independent student project. Confirm exam coverage and permitted formulas with your course instructor.
