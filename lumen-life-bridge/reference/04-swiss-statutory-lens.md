# 4. The Swiss statutory lens

The statutory reserve is rolled forward on its own rules. It is never derived from the BEL plus a margin, because the bridge would then only return its own inputs.

## 4.1 Term and endowment

Each quarter:

$$V_{close} = V_{open} + premiums - acquisition\ loading - expense\ loading + tariff\ interest - prudent\ claims$$

Expected claims and expenses carry margins. Each cohort keeps the tariff rate it was sold with.

| Portfolio   | Margin on expected claims | Margin on expected expenses | Yearly fund charge |
| ----------- | ------------------------: | --------------------------: | -----------------: |
| Term life   |                       15% |                          5% |              0.00% |
| Endowment   |                        6% |                          5% |              0.00% |
| Unit-linked |                        0% |                          0% |              0.50% |

For tariffs in CHF outside occupational pensions, the highest technical rate is 0.35% since 1 September 2024. AVO art. 121 sets it by formula and FINMA publishes it. BRG-07 tests issue years 2025 and 2026 against it. The rates of the 2023 and 2024 cohorts are illustrative.

## 4.2 Unit-linked

The reserve is the value of the policyholders' units: the funds less the charges the insurer has already earned (AVO-FINMA art. 33). Future charges are not counted, which is why D1 is large for this portfolio.

## 4.3 Acquisition costs

AVO art. 65 para. 1 and AVO-FINMA art. 36 para. 1 do not allow the reserve to be reduced for acquisition costs that are not yet recovered. The only exception is for branches in countries whose rules permit it, and this book has none. The reserve is therefore not Zillmerised, and BRG-07 fails if it is.

The base case expenses acquisition costs at issue. FINMA Circular 2024/2 (margin nos. 107-111) lets an insurer carry them as an asset instead, for individual life and under conditions. With that switch on, statutory profit for 2026 would be CHF 13.00m instead of CHF 9.84m, and IFRS 17 profit would stay at CHF 17.03m. This is an illustration. The circular asks that costs be amortised in line with premium payments and that future margins cover them with high certainty. The module amortises them on coverage units and capitalises them for both new cohorts, including the onerous one, without testing the conditions.

## 4.4 Floors

The reserve cannot fall below zero or below the surrender value. These floors are modelling choices of this module and not a quoted rule. They add CHF 0.00m at the 2026 close.

## 4.5 The condition for dividends

This is a legal condition and not a result of the bridge. Dividends come from the disposable profit and from reserves formed for the purpose, after the allocations to reserves (CO art. 675). The Code of Obligations asks for 5% of profit, until the legal reserves reach half of the registered share capital (art. 672). Life insurers must allocate at least 10% until the reserve reaches half of the statutory capital (AVO-FINMA art. 84), so the module uses 10%.

For 2026 that is CHF 0.98m, which leaves CHF 8.86m. The figure is indicative and given for information. The module does not know the reserve already held, profits carried forward, or the limits set by the Swiss Solvency Test (SST) and FINMA.

## 4.6 Assets and tax

Bonds are at amortised cost and earn 1.40% a year on both bases. Tax is 15% of the statutory result, a synthetic rate. The difference between the two balance sheets carries deferred tax at the same rate.
