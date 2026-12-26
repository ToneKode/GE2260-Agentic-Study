# 06 · Bond valuation and interest rate risk

[Study guide](../README.md) · Independent revision notes · Amounts in HKD

**A bond is just an ordinary annuity plus one lump sum.** Every fixed-coupon bond splits into two Chapter 3 pieces — periodic coupon payments and face value at maturity — discounted at the market **yield to maturity (YTM)**.

## Coupon bond pricing

A bond promises periodic coupons $C = (c \times F)/m$ for the **$N$ remaining periods** plus face (par) value $F$ at maturity, discounted at periodic yield $r = \text{YTM}/m$:

$$P = C\frac{1 - (1+r)^{-N}}{r} + \frac{F}{(1+r)^N}$$

**Semi-annual scaling ($m=2$) and pricing after issue:** always scale all three inputs to the coupon interval and count **only remaining periods** from the valuation date to maturity.

| Frequency | Coupon payment $C$ | Periodic yield $r$ | Remaining periods $N$ |
|---|---|---|---|
| Annual ($m=1$) | $c \times F$ | $\text{YTM}$ | Remaining years $T_{\text{rem}}$ |
| Semi-annual ($m=2$) | $(c \times F)/2$ | $\text{YTM}/2$ | $2 \times T_{\text{rem}}$ |

**Applied TVM (Plot → Pin → Hop): semi-annual bond priced after issue.** A 10-year, HKD 1,000 par bond with a 6% annual coupon paid semi-annually was issued **3 years ago**. Market YTM is 8% APR (compounded semi-annually). Find its price today.

- **Plot** only the **7 remaining years** ($N = 7 \times 2 = 14$ semi-annual ticks): $C = (0.06 \times 1{,}000)/2 = \text{HKD } 30$ at $t=1\ldots 14$, plus $F = \text{HKD } 1{,}000$ at $t=14$. Periodic rate $r = 8\%/2 = 4\%$. Ignore the 3 elapsed years.
- **Pin** the coupon annuity PV at $t=0$: $30[1 - 1.04^{-14}]/0.04 \approx \text{HKD } 316.89$. Pin par HKD 1,000 at $t=14$.
- **Hop** coupon PV zero periods (already at $t=0$); hop par back 14 periods: $1{,}000 / 1.04^{14} \approx \text{HKD } 577.48$. Add both: $P = 316.89 + 577.48 = \text{HKD } 894.37$.

Common pitfalls: forgetting to halve $C$ and $\text{YTM}$ or double $T_{\text{rem}}$, using original maturity instead of remaining years, or adding undiscounted par.

## Zero-coupon bonds

A **zero-coupon bond** pays no periodic coupons ($C=0$). It sells below par and pays $F$ at maturity:

$$P = \frac{F}{(1+r)^N}$$

Check the compounding convention: under standard semi-annual convention ($m=2$), use $r = \text{YTM}/2$ and $N = 2T$; under annual compounding ($m=1$), use $r = \text{YTM}$ and $N = T$.

**Implied interest amortisation.** Even with no cash coupons, the bond's value accretes toward par each period, generating **implied (accrued) interest** $I_t = P_t - P_{t-1}$ (commonly taxed each year despite no cash receipt).

**Example.** A 5-year, HKD 1,000 zero-coupon bond priced at 7% annual YTM ($m=1$):

- Price today: $P_0 = 1{,}000 / 1.07^5 \approx \text{HKD } 712.99$.
- Price after 1 year (4 years left): $P_1 = 1{,}000 / 1.07^4 \approx \text{HKD } 762.90$.
- Year 1 implied interest: $762.90 - 712.99 = \text{HKD } 49.91$ (check: $712.9862\dots \times 0.07 \approx \text{HKD } 49.91$).

## YTM, coupon rate and price

**Bond prices and yields move inversely.** Because fixed coupons cannot change after issue, a rise in market YTM forces the bond's price down so new buyers earn the higher market yield.

| Coupon rate vs YTM | Status | Price vs Par | Price path to maturity (constant YTM) |
|---|---|---|---|
| $c < \text{YTM}$ | **Discount** | $P < F$ | Rises toward $F$ (positive capital gains yield) |
| $c = \text{YTM}$ | **Par** | $P = F$ | Stays at $F$ (zero capital gains yield) |
| $c > \text{YTM}$ | **Premium** | $P > F$ | Falls toward $F$ (negative capital gains yield) |

**Yield decomposition:** $\text{Current yield} = \text{Annual coupon} / P_0$, and $\text{YTM} = \text{Current yield} + \text{Capital gains yield}$. For the HKD 894.37 discount bond above, current yield $= 60/894.37 \approx 6.71\%$, giving the classic discount ordering $c\,(6.00\%) < \text{CY}\,(6.71\%) < \text{YTM}\,(8.00\%)$. For a premium bond the inequality reverses.

## Bond risks, ratings and features

- **Interest-rate (price) risk:** all else equal, bond prices are **more sensitive** to YTM changes when **maturity is longer** or **coupon rate is lower** (zero-coupon bonds have maximum sensitivity for a given maturity).
- **Reinvestment risk:** risk that periodic coupons must be reinvested at lower future rates — higher for higher-coupon or shorter-maturity bonds, and zero for a held-to-maturity zero-coupon bond.
- **Credit risk and ratings:** agencies separate **investment-grade** bonds (AAA to BBB− / Aaa to Baa3) from **speculative / high-yield ("junk")** bonds (BB+ / Ba1 and below). Lower credit ratings require higher yields (larger default risk premium).
- **Embedded features:**
  - **Callable:** issuer can redeem early (helps issuer when rates fall $\Rightarrow$ lower bond price / higher yield).
  - **Convertible:** holder can swap into preset shares (helps investor $\Rightarrow$ higher price / lower coupon).
  - **Puttable:** holder can sell back at par early (helps investor $\Rightarrow$ higher price / lower yield).
  - **Floating-rate:** coupon resets with market rates, sharply curbing interest-rate price risk.
  - **Covenants and seniority:** indenture rules restrict risky actions; senior secured claims rank ahead of subordinated debentures.

## Check yourself

1. An 8-year, HKD 1,000 par bond with a 5% annual coupon (paid annually) has 4 years left. At 7% YTM, what is its price?
2. Find the price of a 3-year HKD 1,000 zero-coupon bond at 6% YTM compounded semi-annually.
3. Holding YTM and maturity equal at 10 years, does an 8% coupon bond or a 2% coupon bond fall by a larger percentage if YTM rises by 1%?

<details>
<summary>Check answers</summary>

1. Remaining $N=4$, $C = \text{HKD } 50$, $r = 7\%$: $P = 50[1 - 1.07^{-4}]/0.07 + 1{,}000/1.07^4 \approx 169.36 + 762.90 = \text{HKD } 932.26$.
2. Semi-annual $N = 6$, $r = 3\%$: $P = 1{,}000 / 1.03^6 \approx \text{HKD } 837.48$.
3. The 2% coupon bond. Lower-coupon bonds deliver a larger share of their value further in the future, making their price more sensitive to yield shifts.

</details>

Original notes and examples © 2026 ToneKode · [MIT licence](../LICENSE). Independent student project. Confirm exam coverage and permitted formulas with your course instructor.
