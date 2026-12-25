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

The extra factor is one more period of growth on every deposit. The deposit count stays at three.

## Outstanding loan balance

A five-payment loan charges 4% annually. You just made the second annual payment of HKD 250. How much principal remains?

- **Plot** only the unpaid amounts at years 3, 4 and 5.
- **Pin** their PV at year 2. $V_2=250[1-1.04^{-3}]/0.04\approx693.77$.
- **Hop** zero periods. The question asks for year 2.

Immediately **before** the second payment the balance would be HKD 943.77. If asked to make an amortisation table, interest equals opening balance times the rate. Subtract interest from the payment to find principal repaid.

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

These are original examples. Confirm exam coverage and permitted formulas with your course instructor.
