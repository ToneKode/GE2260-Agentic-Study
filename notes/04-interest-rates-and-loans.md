# 04 · Interest rates, consumer loans and inflation

[Study guide](../README.md) · Independent revision notes · Amounts in HKD

**Two lenders both quote 12%, yet one costs noticeably more.** A headline annual percentage rate (APR) hides compounding frequency, upfront interest deductions and falling loan balances. Always convert a quote into its **effective rate** and match the rate period to the cash-flow period.

## APR, periodic rate and EAR

The discount rate $r$ represents your **opportunity cost** — the best return foregone on an alternative investment of similar risk. When interest compounds $m$ times per year:

| Measure | Formula | Role |
|---|---|---|
| Periodic rate ($r_{\text{per}}$) | $\text{APR} / m$ | Rate applied in each compounding interval |
| Effective annual rate ($\text{EAR}$) | $(1 + \text{APR}/m)^m - 1$ | True annualised growth rate after compounding |
| Continuous limit ($m \to \infty$) | $e^{\text{APR}} - 1$ | Upper bound on EAR for a given APR |

When $m = 1$, $\text{EAR} = \text{APR}$. For $m > 1$ and $\text{APR} > 0$, $\text{EAR} > \text{APR}$ and rises at a diminishing rate as $m$ grows. **Always match periods:** use $r_{\text{per}} = \text{APR}/m$ when payment and compounding intervals match; if given EAR for monthly payments, convert via $r_{\text{monthly}} = (1+\text{EAR})^{1/12}-1$.

**Example.** Compare 12% APR compounded quarterly ($m=4$) versus monthly ($m=12$).

- Quarterly: $r_{\text{per}} = 12\%/4 = 3.00\%$; $\text{EAR} = 1.03^4 - 1 \approx 12.55\%$.
- Monthly: $r_{\text{per}} = 12\%/12 = 1.00\%$; $\text{EAR} = 1.01^{12} - 1 \approx 12.68\%$ (continuous limit: $e^{0.12}-1 \approx 12.75\%$).

## Consumer loans and add-on APR

Headline consumer loan rates often understate true borrowing cost because interest is deducted upfront or charged on the original principal even as you repay it.

| Loan type | Cash received at $t=0$ | Cost measure | Why true rate differs |
|---|---|---|---|
| Simple-interest (1-year) | Full principal $P$ | $r = I / P$ (with $I = Prt$) | Interest paid at maturity on full $P$ |
| Single-payment discount (1-year) | Net proceeds $P - I$ | $\text{Effective rate} = I / (P - I)$ | Interest deducted upfront; you use less than $P$ |
| Add-on instalment ($N$ payments) | Full principal $P$ | $\text{APR}_{\text{approx}} = \dfrac{2mI}{P(N+1)}$ | Principal falls over $N$ payments; average balance is $\frac{N+1}{2N}P$ |

Here $m$ is payment periods per year, $I$ is total finance charge (interest) and $N$ is total instalments. Never divide by $N$ instead of $(N+1)$ in the approximate add-on formula, and never divide discount-loan interest by face value $P$ instead of net proceeds $P - I$.

**Examples.**

- **Discount loan:** Borrow HKD 10,000 for 1 year at an 8% stated discount rate. Interest $I = \text{HKD } 800.00$ is deducted upfront, leaving net proceeds of HKD 9,200.00. Effective rate $= 800 / 9{,}200 \approx 8.70\%$.
- **Add-on instalment loan:** Borrow HKD 24,000 for 1 year ($m=12$, $N=12$) at 7% add-on interest. Total interest $I = 24{,}000 \times 0.07 \times 1 = \text{HKD } 1{,}680.00$; monthly payment $= (24{,}000 + 1{,}680)/12 = \text{HKD } 2{,}140.00$. Approximate APR $= \dfrac{2(12)(1{,}680)}{24{,}000(12+1)} = \dfrac{40{,}320}{312{,}000} \approx 12.92\%$.

## Inflation and the Fisher effect

**Nominal** cash flows count actual future HKD; **real** cash flows measure today's purchasing power. The **exact Fisher equation** links the nominal rate ($r_{\text{nom}}$), real rate ($r_{\text{real}}$) and inflation rate ($h$):

$$1 + r_{\text{nom}} = (1 + r_{\text{real}})(1 + h) \quad \Longrightarrow \quad r_{\text{real}} = \frac{1 + r_{\text{nom}}}{1 + h} - 1$$

The linear shorthand $r_{\text{nom}} \approx r_{\text{real}} + h$ omits the cross-term $r_{\text{real}} h$. Always use the **exact** Fisher equation on calculations.

**TVM consistency rule:** discount **nominal** cash flows at the **nominal** rate, or **real** cash flows at the **real** rate — both yield the exact same present value today. Never mix nominal cash flows with a real discount rate.

**Example.** Nominal return is 8% and inflation is 3%. Exact real return $= 1.08/1.03 - 1 \approx 4.85\%$ (linear $8\%-3\% = 5.00\%$ overstates). A nominal receipt of HKD 1,080 in 1 year has PV $= 1{,}080/1.08 = \text{HKD } 1{,}000.00$; in real terms it is $1{,}080/1.03 \approx \text{HKD } 1{,}048.54$, which discounted at $4.854369\%$ also equals HKD 1,000.00.

## Nominal rates and risk premiums

Market yields build on the **nominal risk-free rate** ($r_{rf}$, proxied by short-term government T-bills) plus three risk premiums:

$$r = r_{rf} + \text{DRP} + \text{LP} + \text{MRP}, \qquad \text{with } r_{rf} = (1+r^*)(1+h)-1 \approx r^* + \text{IP}$$

| Component | Meaning |
|---|---|
| Real risk-free rate ($r^*$) | Pure reward for deferring consumption with zero inflation or default risk |
| Inflation premium ($\text{IP}$ or $h$) | Compensation for expected loss of purchasing power |
| Default risk premium ($\text{DRP}$) | Compensation for borrower default risk (zero on domestic sovereign T-bills) |
| Liquidity premium ($\text{LP}$) | Compensation for thin trading or difficulty selling quickly near fair value |
| Maturity risk premium ($\text{MRP}$) | Compensation for higher price sensitivity of longer-term bonds |

**Example.** Suppose $r^* = 2.00\%$, expected inflation $\text{IP} = 2.50\%$, $\text{DRP} = 1.40\%$, $\text{LP} = 0.30\%$ and $\text{MRP} = 0.80\%$. Under the additive build-up, $r_{rf} = 4.50\%$ and the bond's nominal yield is $4.50\% + 1.40\% + 0.30\% + 0.80\% = 7.00\%$ (using exact Fisher $r_{rf} = 1.02 \times 1.025 - 1 = 4.55\%$ gives $7.05\%$).

## Check yourself

1. What is the EAR of 9% APR compounded quarterly?
2. A 1-year HKD 5,000 discount loan carries a 6% stated discount rate. Find the net proceeds and effective annual rate.
3. If the nominal return is 10% and inflation is 4%, what is the exact real rate of return?

<details>
<summary>Check answers</summary>

1. $\text{EAR} = (1 + 0.09/4)^4 - 1 = 1.0225^4 - 1 \approx 9.31\%$.
2. Interest $I = 5{,}000 \times 0.06 = \text{HKD } 300.00$; net proceeds $= 5{,}000 - 300 = \text{HKD } 4{,}700.00$; effective rate $= 300 / 4{,}700 \approx 6.38\%$.
3. $r_{\text{real}} = 1.10 / 1.04 - 1 \approx 5.77\%$ (not the linear approximation $6.00\%$).

</details>

Original notes and examples © 2026 ToneKode · [MIT licence](../LICENSE). Independent student project. Confirm exam coverage and permitted formulas with your course instructor.
