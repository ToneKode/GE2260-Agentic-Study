# 03 · Time value of money

[Study guide](../README.md) · Independent revision notes · Amounts in HKD

**Where does the number on your calculator belong?** If the first rent payment arrives four years from today, the ordinary annuity PV formula gives you a value at year 3. Discounting that value by four years would charge you for one year twice.

## Plot → Pin → Hop

1. **Plot** each cash flow on its payment date. Circle the date the question asks for.
2. **Pin** the formula result to its own date. An ordinary annuity PV lands one tick before the first payment. Its FV lands on the last payment.
3. **Hop** from the pin to the target. Multiply by $(1+r)^{\text{target}-\text{pin}}$. A negative exponent discounts. A zero exponent means you're done.

Here $C$ is the payment, $r$ the effective rate per payment interval and $n$ the number of payments. For a series from $t=4$ through $t=6$, count both ends. That's three payments.

| What you see | Value at the pin | Pin |
|---|---|---|
| Single payment $C$ | $C$ | Payment date |
| Equal payments, need PV | $C[1-(1+r)^{-n}]/r$ | First date minus one |
| Equal payments, need FV | $C[(1+r)^n-1]/r$ | Last date |
| Level perpetuity with $r>0$ | $C/r$ | First date minus one |
| Unequal amounts | Move each separately, then add | Common target date |

If $r=0$, a finite series is worth $nC$. Use the sum directly. For monthly payments, a nominal APR compounded monthly gives $r=\text{APR}/12$. An effective annual rate gives $r=(1+\text{EAR})^{1/12}-1$.

## Uneven cash flows

When amounts differ from year to year, no single annuity pin covers the whole stream. **Hop each cash flow individually** to the target tick using $(1+r)^{\text{target}-t}$, then add. (If a consecutive block has equal payments, pin that sub-block with an annuity formula and hop it.)

**Example.** Receipts of HKD 100 at year 1, HKD 250 at year 2 and HKD 180 at year 3 at 6%.

- **PV at $t=0$:** $100/1.06 + 250/1.06^2 + 180/1.06^3 \approx 94.34 + 222.50 + 151.13 = \text{HKD } 467.97$.
- **FV at $t=3$:** $100(1.06)^2 + 250(1.06) + 180 = 112.36 + 265.00 + 180.00 = \text{HKD } 557.36$ (check: $467.9679\dots \times 1.06^3 \approx 557.36$).

## Deferred receipts

You receive HKD 120 at each of years 4, 5 and 6. The annual rate is 5%. What are the receipts worth today?

| Year | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Receipt | | | | | 120 | 120 | 120 |
| Valuation | Target | | | Pin | | | |

- **Plot** three receipts, first at 4.
- **Pin** $V_3=120[1-1.05^{-3}]/0.05\approx 326.79$.
- **Hop** $V_0=V_3/1.05^3\approx 282.29$.

Check by adding $120/1.05^4+120/1.05^5+120/1.05^6$. Keep the full intermediate result until the last step.

## Deposits starting today

Deposit HKD 200 today and at years 1 and 2. Find the value at year 3 at 6%.

- **Plot** three deposits at 0, 1, 2. This is an annuity due.
- **Pin** ordinary FV on the last deposit. $V_2=200(1.06^3-1)/0.06=636.72$.
- **Hop** one period to year 3. $V_3=636.72(1.06)\approx674.92$.

The extra factor is one more period of growth on every deposit. The deposit count stays at three. **UNLISTED formula (memorise):** typical exam formula sheets omit annuity due — compute the ordinary annuity PV or FV first, then multiply by $(1+r)$ (hop $+1$ period). Because every payment arrives one period earlier, an annuity due is always worth more than an identical ordinary annuity when $r>0$.

## Level perpetuity

An infinite stream of equal payments $C$ with $r>0$ has finite value $C/r$, pinned **one period before its first payment** — the exact same pin rule as an ordinary annuity PV.

**Example.** A fellowship pays HKD 300 every year forever, starting at year 3, at 5%. What is it worth today?

- **Plot** perpetual HKD 300 receipts starting at $t=3$.
- **Pin** $V_2 = 300/0.05 = \text{HKD } 6{,}000.00$ at $t=2$ (one tick before $t=3$).
- **Hop** two steps back to today: $V_0 = 6{,}000/1.05^2 \approx \text{HKD } 5{,}442.18$.

## Outstanding loan balance

A five-payment loan charges 4% annually. You just made the second annual payment of HKD 250. How much principal remains?

- **Plot** only the unpaid amounts at years 3, 4 and 5.
- **Pin** their PV at year 2. $V_2=250[1-1.04^{-3}]/0.04\approx693.77$.
- **Hop** zero periods. The question asks for year 2.

Immediately **before** the second payment the balance would be HKD 943.77. If asked to make an amortisation table, interest equals opening balance times the rate. Subtract interest from the payment to find principal repaid.

## Loan payment methods and amortisation

| Method | Periodic payment | Principal repayment |
|---|---|---|
| Pure discount | None until maturity | All principal and interest in one lump sum at maturity |
| Interest-only | Interest ($r \times \text{Principal}$) each period | Entire principal repaid at maturity |
| Fully amortised (equal payment) | Level $C$ solving $\text{Loan} = C[1-(1+r)^{-n}]/r$ | Interest shrinks and principal share grows every period |

**Amortisation schedule (HKD 1,000, 3 years, 5%).** Level payment $C = 1{,}000 / [(1-1.05^{-3})/0.05] \approx \text{HKD } 367.21$.

| Year | Opening balance | Payment | Interest (5%) | Principal repaid | Ending balance |
|---|---:|---:|---:|---:|---:|
| 1 | 1,000.00 | 367.21 | 50.00 | 317.21 | 682.79 |
| 2 | 682.79 | 367.21 | 34.14 | 333.07 | 349.72 |
| 3 | 349.72 | 367.21 | 17.49 | 349.72 | 0.00 |

Notice the core pattern: as ending balance drops, interest falls each year, so a rising share of the fixed payment retires principal. (Under fixed-principal amortisation, principal repaid is constant each year, so total payments decline over time.)

## Check yourself

1. If the first payment is at year 8, where does an ordinary PV land?
2. If the last payment is at year 8 and the target is year 10, how many forward steps follow the FV?
3. Two payments of HKD 100 occur at years 1 and 2. At 5%, what is their PV today?

<details>
<summary>Check answers</summary>

1. Year 7.
2. Two periods.
3. $100/1.05+100/1.05^2\approx185.94$.

</details>

Original notes and examples © 2026 ToneKode · [MIT licence](../LICENSE). Independent student project. Confirm exam coverage and permitted formulas with your course instructor.
