# 02 · Time value of money: lump sums

[Study guide](../README.md) · Independent revision notes · Amounts in HKD

**Why is HKD 1,000 today worth more than HKD 1,000 next year?** Money received earlier can be invested immediately to earn a return. Even with zero inflation, waiting has an **opportunity cost**.

## Simple vs compound interest

Draw a **timeline** before touching your calculator: $t=0$ is today, and $t=1$ marks both the end of year 1 and the start of year 2. Mark cash **outflows** negative (e.g. deposits) and **inflows** positive (e.g. receipts). Moving a cash flow forward **compounds** it; moving it backward **discounts** it.

- **Simple interest** pays interest only on the original principal: $I = P_0 r n$ and $FV_{\text{simple}} = P_0(1 + rn)$.
- **Compound interest** lets earned interest earn its own interest (**interest on interest**): $FV = PV(1+r)^n$.

For $n=1$ and $r>0$, simple and compound interest give the same balance. For any $n>1$ and $r>0$, compounding always beats simple interest, and the gap widens rapidly as $n$ or $r$ grows.

**Example.** Deposit HKD 1,000 for 4 years at 6% per year.

| Year | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| Simple balance | 1,000.00 | 1,060.00 | 1,120.00 | 1,180.00 | 1,240.00 |
| Compound balance | 1,000.00 | 1,060.00 | 1,123.60 | 1,191.02 | 1,262.48 |

- Simple: $1{,}000(1 + 0.06 \times 4) = \text{HKD } 1{,}240.00$.
- Compound: $1{,}000(1.06)^4 \approx \text{HKD } 1{,}262.48$. The extra HKD 22.48 is interest on interest.

## Lump-sum equation and four variables

One equation links all four lump-sum variables — present value ($PV$), future value ($FV$), rate per period ($r$) and number of periods ($n$). Given any three, solve directly for the fourth:

| Unknown | Formula | Intuition |
|---|---|---|
| Future value ($FV$) | $FV = PV(1+r)^n$ | Hop forward $n$ periods |
| Present value ($PV$) | $PV = FV/(1+r)^n = FV(1+r)^{-n}$ | Hop backward $n$ periods |
| Rate per period ($r$) | $r = (FV/PV)^{1/n} - 1$ | Geometric growth rate per period |
| Number of periods ($n$) | $n = \ln(FV/PV)/\ln(1+r)$ | Any logarithm base works ($\ln$ or $\log_{10}$) |

**Direction check (for $r>0$).** Raising $r$ or $n$ makes $FV$ **larger** and $PV$ **smaller**. Never add or compare cash flows sitting on different dates without first hopping them to the same tick, and match $r$ and $n$ to the compounding interval (see Chapter 4 for intra-year compounding).

**Worked examples (keep full precision until rounding the final answer):**

- **Find $PV$:** You need HKD 5,000 at year 5 at 7% compounded annually. $PV = 5{,}000 / 1.07^5 \approx \text{HKD } 3{,}564.93$.

| Year | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Cash flow | Target $PV$ | | | | | 5,000.00 |
| Hop | $\leftarrow \times 1.07^{-5}$ | | | | | Pin |

- **Find $r$:** HKD 800 grows to HKD 1,050 over 4 years. $r = (1{,}050/800)^{1/4} - 1 \approx 0.070348 \approx 7.03\%$.
- **Find $n$:** How many years for HKD 2,000 to reach HKD 3,000 at 8% annually? $n = \ln(3{,}000/2{,}000)/\ln(1.08) = \ln(1.5)/\ln(1.08) \approx 5.27\text{ years}$.

*Mental check only:* the **Rule of 72** estimates doubling time as $72 / (\text{rate in percent})$. Use it as a sanity check, never as your final exam calculation.

## Check yourself

1. Deposit HKD 500 at 5% per year for 3 years. How much more does compound interest produce than simple interest?
2. A note pays HKD 2,500 four years from today. At a 6% effective annual rate, what is it worth today?
3. How many years does it take HKD 1,000 to double at 9% compounded annually?

<details>
<summary>Check answers</summary>

1. Simple: $500(1+0.05\times 3) = \text{HKD } 575.00$; compound: $500(1.05)^3 \approx \text{HKD } 578.81$. Extra interest on interest: HKD 3.81.
2. $PV = 2{,}500 / 1.06^4 \approx \text{HKD } 1{,}980.23$.
3. $n = \ln(2)/\ln(1.09) \approx 8.04\text{ years}$ (Rule of 72 rough check: $72/9 = 8$).

</details>

Original notes and examples © 2026 ToneKode · [MIT licence](../LICENSE). Independent student project. Confirm exam coverage and permitted formulas with your course instructor.
