# 05 · Financial markets, margin trading and investor behaviour

[Study guide](../README.md) · Independent revision notes · Amounts in HKD

**Borrowing to buy shares multiplies your upside — and can force a sale right at the bottom.** Leverage amplifies percentage returns in both directions, while behavioural biases tempt investors to trade too often and cling to losers.

## Investing, speculating and securities

- **Investing:** committing capital to assets backed by expected productive cash flows (dividends, interest, rents) over a longer horizon, with risk managed via valuation and diversification.
- **Speculating:** taking high-risk, usually short-term positions aimed mainly at quick price swings rather than underlying cash flows.

| Asset class | Typical instruments | Core role |
|---|---|---|
| **Money-market** | T-bills, commercial paper, CDs | Short-term ($\le 1$ year), highly liquid, low risk |
| **Fixed income** | Government & corporate bonds | Contractual coupon payments and par at maturity |
| **Equities** | Common & preferred stocks | Ownership claims; higher long-run growth and volatility |
| **Pooled funds** | Mutual funds, ETFs | Instant diversification across many securities |
| **Derivatives & real assets** | Options, futures, property, commodities | Risk hedging, inflation protection or leveraged speculation |

## Market structure and orders

| Pair | Distinction |
|---|---|
| **Primary vs secondary** | **Primary:** issuer sells *new* securities (e.g. IPO) and receives proceeds. **Secondary:** investors trade *existing* securities among themselves (provides liquidity and price discovery; issuer gets no cash). |
| **Money vs capital** | **Money market:** debt maturing in $\le 1$ year. **Capital market:** long-term debt ($> 1$ year) and equities. |
| **Broker vs dealer** | **Broker** acts as agent matching buyers and sellers for a commission. **Dealer (market maker)** trades from own inventory, quoting a **bid** (price dealer buys at, lower) and **ask/offer** (price dealer sells at, higher); the **bid-ask spread** ($\text{Ask} - \text{Bid}$) is the dealer's profit and an investor transaction cost. |
| **Bull vs bear** | **Bull:** sustained rising prices and optimism. **Bear:** sustained falling prices (often $\ge 20\%$ drop) and pessimism. |

| Order type | How it executes | Trade-off |
|---|---|---|
| **Market order** | Fills immediately at the best prevailing market price | Guarantees execution speed, not exact price |
| **Limit order** | Buy at or below a ceiling, or sell at or above a floor | Guarantees price (or better), not execution |
| **Stop (stop-loss) order** | Dormant until price hits a trigger, then becomes a market order | Limits downside or locks in gains, but fill price can slip in a fast market |

**Short selling:** borrow shares via a broker, sell them now at $P_0$, and later buy them back ("cover") at $P_1$ to return to the lender. You profit when the price **falls** ($\text{Profit/share} = P_0 - P_1$, before borrowing fees and any dividends you must reimburse to the lender). Maximum gain is capped (price cannot fall below 0), whereas **potential loss is theoretically unlimited** because price can rise without limit.

## Buying on margin

Buying on margin funds part of a share purchase with your own cash (**equity**) and borrows the rest (**debit balance / loan**) from your broker. At purchase price $P_0$ with **initial margin ($\text{IM}$)**: $\text{Equity}_0 = \text{IM} \times P_0$ and $\text{Loan} = (1 - \text{IM})P_0$ per share. At any later price $P$:

$$\text{Actual margin} = \frac{\text{Market value} - \text{Loan}}{\text{Market value}} = \frac{P - (1 - \text{IM})P_0}{P}$$

If actual margin drops below the broker's **maintenance margin ($\text{MM}$)**, the broker issues a **margin call** demanding extra cash/collateral or forcibly selling shares.

**UNLISTED — MEMORISE:** typical exam formula sheets omit the **margin call price** (derived by setting actual margin equal to $\text{MM}$):

$$P_{\text{call}} = P_0 \times \frac{1 - \text{IM}}{1 - \text{MM}}$$

*Sanity check:* because $\text{IM} > \text{MM}$, $(1-\text{IM}) < (1-\text{MM})$, so $P_{\text{call}}$ is always **below** $P_0$. Never invert the fraction or omit the "$1 -$" complement.

**Worked example.** Buy 200 shares at $P_0 = \text{HKD } 80.00$ (total HKD 16,000.00) with $\text{IM} = 60\%$ and $\text{MM} = 30\%$ (ignore interest and commissions).

- Initial equity $= 0.60 \times 16{,}000 = \text{HKD } 9{,}600.00$; loan $= 0.40 \times 16{,}000 = \text{HKD } 6{,}400.00$.
- Margin call price: $P_{\text{call}} = 80.00 \times \dfrac{1 - 0.60}{1 - 0.30} = 80.00 \times \dfrac{0.40}{0.70} \approx \text{HKD } 45.71$.
- **Leverage effect ($1/\text{IM} \approx 1.67\times$):** if price rises 25% to HKD 100.00, equity becomes $20{,}000 - 6{,}400 = \text{HKD } 13{,}600.00$, a return of $+4{,}000 / 9{,}600 \approx +41.67\%$. If price falls 25% to HKD 60.00, equity drops to HKD 5,600.00 — a **$-41.67\%$** loss!

## Risk attitude and behavioural biases

Investors face **business**, **financial (leverage)**, **market (systematic)**, **liquidity**, **interest-rate** and **inflation** risks. Most investors are **risk-averse** (requiring higher expected return to bear extra risk), as opposed to **risk-neutral** (indifferent to risk) or **risk-seeking**. **Risk tolerance** depends on horizon, wealth and income stability. **Diversification** spreads capital across assets that do not move in lockstep, cutting asset-specific (**unsystematic**) risk without necessarily sacrificing expected return, while market-wide (**systematic**) risk remains.

| Behavioural bias | Mechanism and investing trap |
|---|---|
| **Overconfidence** | Overestimating skill or precision $\Rightarrow$ excessive trading, high costs and under-diversification |
| **Disposition effect** | Selling winners too early to lock in pride while holding losers too long hoping to break even |
| **Anchoring** | Fixating on an irrelevant reference price (e.g. purchase price or past peak) instead of fair value |
| **Mental accounting** | Separating money into arbitrary buckets (e.g. taking reckless risks with "house money" gains) |
| **Herd behaviour** | Copying the crowd into bubbles or panic sell-offs instead of independent valuation |
| **Framing** | Choosing differently on identical economics depending on wording (gains vs losses) |
| **Loss aversion** | Feeling the pain of a loss roughly twice as strongly as the joy of an equal gain |
| **Representativeness** | Mistaking a short streak of high returns for permanent skill while ignoring base rates |

## Check yourself

1. You own a stock trading at HKD 50.00 and want to sell only if it reaches HKD 55.00 or higher. Which order type should you use?
2. Buy 100 shares at $P_0 = \text{HKD } 120.00$ on margin with $\text{IM} = 50\%$ and $\text{MM} = 25\%$. Find $P_{\text{call}}$ and your percentage return on equity if the share drops to HKD 102.00 (ignore interest).
3. An investor refuses to sell a weak stock below her HKD 40.00 purchase price because "it is not a real loss until I sell," while quickly cashing out a strong winner up 10%. Name the main biases involved.

<details>
<summary>Check answers</summary>

1. A **limit sell order** at HKD 55.00 (guarantees a sale price of HKD 55.00 or better, though execution is not guaranteed).
2. $P_{\text{call}} = 120.00 \times (1 - 0.50)/(1 - 0.25) = 120.00 \times (0.50/0.75) = \text{HKD } 80.00$. Initial equity $= \text{HKD } 6{,}000.00$, loan $= \text{HKD } 6{,}000.00$; at HKD 102.00, equity $= 10{,}200 - 6{,}000 = \text{HKD } 4{,}200.00$, so $\text{ROE} = -1{,}800 / 6{,}000 = -30.00\%$ (double the $-15.00\%$ share decline).
3. **Disposition effect** (selling winners early, holding losers), driven by **loss aversion** and **anchoring** on the HKD 40.00 purchase price.

</details>

Original notes and examples © 2026 ToneKode · [MIT licence](../LICENSE). Independent student project. Confirm exam coverage and permitted formulas with your course instructor.
