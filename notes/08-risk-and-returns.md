# 08 · Risk, return and portfolio diversification

[Study guide](../README.md) · Independent revision notes · Amounts in HKD

**A stock that gains +50% in year 1 and loses −50% in year 2 averages 0% arithmetically — yet loses 25% of your money.** Distinguishing compounded from arithmetic averages, sample from scenario variance, and standalone from portfolio risk prevents the core mistakes in risk-return analysis.

## Returns and mean return

A **holding period return (HPR)** captures both cash income (e.g. dividend $D_1$) and capital gain ($P_1 - P_0$):

$$\text{Dollar return} = D_1 + (P_1 - P_0), \qquad \text{HPR} = \frac{D_1 + (P_1 - P_0)}{P_0} = \frac{D_1}{P_0} + \frac{P_1 - P_0}{P_0}$$

If $\text{HPR}$ is earned over $1/m$ of a year (e.g. 6 months $\Rightarrow m=2$; 1 quarter $\Rightarrow m=4$), annualise via $\text{APR} = \text{HPR} \times m$ (simple scaling) or $\text{EAR} = (1 + \text{HPR})^m - 1$ (compounded).

| Mean return ($T$ periods) | Formula | Best used for |
|---|---|---|
| **Arithmetic mean** ($\bar{r}$) | $\dfrac{1}{T}\sum_{t=1}^T r_t$ | Unbiased forecast of a single future period's return |
| **Geometric mean** ($r_g$) | $\left[\prod_{t=1}^T (1 + r_t)\right]^{1/T} - 1$ | True compounded growth rate of actual wealth over time |

Whenever periodic returns vary, $r_g < \bar{r}$ (higher volatility widens the gap).

**Examples.**

- **HPR to APR/EAR:** Buy a stock at HKD 40.00; after 6 months ($m=2$) collect HKD 2.00 dividend and sell at HKD 42.00. Dollar return $= 2 + (42 - 40) = \text{HKD } 4.00$; $\text{HPR} = 4/40 = 10.00\%$; $\text{APR} = 10\% \times 2 = 20.00\%$; $\text{EAR} = 1.10^2 - 1 = 21.00\%$.
- **Arithmetic vs geometric:** Over 3 years a fund returns $+20\%$, $-10\%$ and $+14\%$. Arithmetic mean $\bar{r} = (20 - 10 + 14)/3 = 8.00\%$. Geometric mean $r_g = (1.20 \times 0.90 \times 1.14)^{1/3} - 1 = 1.2312^{1/3} - 1 \approx 7.18\%$.

## Historical volatility and normal rule

From $T$ historical return observations, measure **sample variance ($s^2$)** and **standard deviation ($s$)** as:

$$s^2 = \frac{1}{T - 1}\sum_{t=1}^T (r_t - \bar{r})^2, \qquad s = \sqrt{s^2}$$

**CRITICAL:** always divide historical sample variance by **$T - 1$**, **NOT $T$** (estimating $\bar{r}$ uses one degree of freedom), and remember to take the **square root** to report standard deviation $s$.

**Example (continuing $+20\%$, $-10\%$, $+14\%$; $\bar{r} = 8\%$):** deviations are $+0.12$, $-0.18$ and $+0.06$. Sum of squared deviations $= 0.12^2 + (-0.18)^2 + 0.06^2 = 0.0504$. Divide by $T - 1 = 2$: $s^2 = 0.0504 / 2 = 0.0252$; $s = \sqrt{0.0252} \approx 15.87\%$ (wrongly dividing by $T=3$ understates volatility at $12.96\%$).

**Normal distribution (empirical) rule:** for approximately normal returns with mean $\mu$ and standard deviation $\sigma$:

| Interval | Share of outcomes | Example ($\mu = 9\%$, $\sigma = 15\%$) |
|---|---|---|
| $\mu \pm 1\sigma$ | **$\approx 68\%$** (about $2/3$) | $-6\%$ to $+24\%$ |
| $\mu \pm 2\sigma$ | **$\approx 95\%$** | $-21\%$ to $+39\%$ |
| $\mu \pm 3\sigma$ | **$\approx 99.7\%$** (over $99\%$) | $-36\%$ to $+54\%$ |

## Expected return from scenarios

For forward-looking states $s = 1 \ldots S$ with probabilities $p_s$ ($\sum p_s = 1$) and returns $r_s$, weight directly by $p_s$ (no $T-1$ divisor):

$$E(r) = \sum_{s=1}^S p_s r_s, \qquad \sigma^2 = \sum_{s=1}^S p_s \bigl[r_s - E(r)\bigr]^2, \qquad \sigma = \sqrt{\sigma^2}$$

| State | Probability ($p_s$) | Stock A return ($r_s$) | Deviation ($r_s - E$) | $p_s (r_s - E)^2$ |
|---|---:|---:|---:|---:|
| Boom | 0.30 | $+24.00\%$ | $+0.14$ | $0.00588$ |
| Normal | 0.50 | $+10.00\%$ | $0.00$ | $0.00000$ |
| Recession | 0.20 | $-11.00\%$ | $-0.21$ | $0.00882$ |

Here $E(r_A) = 0.30(24\%) + 0.50(10\%) + 0.20(-11\%) = 10.00\%$, $\sigma_A^2 = 0.01470$, and $\sigma_A = \sqrt{0.01470} \approx 12.12\%$.

**Investment dominance:** Asset X **dominates** Asset Y if X delivers higher $E(r)$ with equal or lower $\sigma$, or lower $\sigma$ with equal or higher $E(r)$. Thus Stock A ($10.00\%$, $12.12\%$) dominates a Stock C offering $10.00\%$ expected return at $15.00\%$ volatility — no risk-averse investor chooses a dominated asset standalone.

## Two-asset portfolios

Combine two assets with weights $w_1$ and $w_2$ ($w_1 + w_2 = 1$):

$$E(r_p) = w_1 E(r_1) + w_2 E(r_2), \qquad \text{Cov}(r_1, r_2) = \sum_{s=1}^S p_s \bigl[r_{1,s} - E(r_1)\bigr]\bigl[r_{2,s} - E(r_2)\bigr], \qquad \rho_{12} = \frac{\text{Cov}(r_1, r_2)}{\sigma_1 \sigma_2}$$

$$\sigma_p^2 = w_1^2 \sigma_1^2 + w_2^2 \sigma_2^2 + 2 w_1 w_2 \text{Cov}(r_1, r_2) = w_1^2 \sigma_1^2 + w_2^2 \sigma_2^2 + 2 w_1 w_2 \sigma_1 \sigma_2 \rho_{12}, \qquad \sigma_p = \sqrt{\sigma_p^2}$$

*(For historical data, divide the sum of cross-products in covariance by $T - 1$.)* Correlation satisfies $-1 \le \rho_{12} \le +1$. **Diversification rule:** whenever **$\rho_{12} < +1$**, portfolio risk is **strictly below** the weighted average of standalone standard deviations ($\sigma_p < w_1\sigma_1 + w_2\sigma_2$). Never drop the $2 w_1 w_2 \sigma_1 \sigma_2 \rho_{12}$ cross-term, and never average standard deviations directly unless $\rho_{12} = +1$.

**Example.** Invest 60% in Asset 1 ($E=12\%$, $\sigma_1=20\%$) and 40% in Asset 2 ($E=7\%$, $\sigma_2=10\%$) with $\rho_{12} = 0.25$:

- $E(r_p) = 0.60(12\%) + 0.40(7\%) = 10.00\%$; $\text{Cov}(r_1, r_2) = 0.20(0.10)(0.25) = 0.0050$.
- $\sigma_p^2 = (0.60)^2(0.20)^2 + (0.40)^2(0.10)^2 + 2(0.60)(0.40)(0.0050) = 0.0144 + 0.0016 + 0.0024 = 0.0184$.
- $\sigma_p = \sqrt{0.0184} \approx 13.56\%$ — well below the weighted-average volatility $0.60(20\%) + 0.40(10\%) = 16.00\%$.

**Leverage intuition:** borrowing at a risk-free rate $r_f$ to invest more than 100% of your equity in a risky portfolio ($w_1 > 1$, $w_f = 1 - w_1 < 0$) scales **both** expected excess return and portfolio standard deviation linearly by $w_1$, magnifying gains and losses alike.

## Check yourself

1. Over 2 years a stock returns $+25\%$ and $-20\%$. Find the arithmetic mean, geometric mean and historical sample standard deviation.
2. A security returns $+18\%$ with probability $0.40$ and $+3\%$ with probability $0.60$. Find $E(r)$ and $\sigma$.
3. Put 50% in Asset 1 ($\sigma_1 = 16\%$) and 50% in Asset 2 ($\sigma_2 = 12\%$) with correlation $\rho_{12} = 0$. Find $\sigma_p$.

<details>
<summary>Check answers</summary>

1. Arithmetic $= (25 - 20)/2 = 2.50\%$; geometric $= (1.25 \times 0.80)^{1/2} - 1 = 0.00\%$; sample variance ($T - 1 = 1$) $= (0.225^2 + (-0.225)^2)/1 = 0.10125$, so $s = \sqrt{0.10125} \approx 31.82\%$.
2. $E(r) = 0.40(18\%) + 0.60(3\%) = 9.00\%$; $\sigma^2 = 0.40(0.09)^2 + 0.60(-0.06)^2 = 0.0054$; $\sigma = \sqrt{0.0054} \approx 7.35\%$.
3. $\sigma_p^2 = 0.50^2(0.16)^2 + 0.50^2(0.12)^2 + 0 = 0.0064 + 0.0036 = 0.0100$, so $\sigma_p = 10.00\%$ (below the $14.00\%$ weighted average).

</details>

Original notes and examples © 2026 ToneKode · [MIT licence](../LICENSE). Independent student project. Confirm exam coverage and permitted formulas with your course instructor.
