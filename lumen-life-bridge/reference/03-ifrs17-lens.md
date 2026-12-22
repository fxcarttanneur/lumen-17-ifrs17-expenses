# 3. The IFRS 17 lens

The IFRS 17 figures are read from Lumen-AoM 1.0.1 (commit `<!-- brg:v:aom_commit -->5e4a858<!-- /brg:v:aom_commit -->`) and are not recomputed. BRG-01 checks that they are unchanged. This chapter says which rules they follow.

## 3.1 Scope

| Portfolio | Model                           | Business                        |
| --------- | ------------------------------- | ------------------------------- |
| CH\_TERM  | general measurement model (GMM) | Swiss term life                 |
| CH\_ENDOW | GMM                             | Swiss endowment                 |
| CH\_UL    | variable fee approach (VFA)     | Swiss unit-linked, no guarantee |

There are 17 groups at the year end. Two were issued in 2026: a profitable term cohort and an onerous endowment cohort.

## 3.2 Measurement

* **BEL and RA** are at current rates (IFRS 17.33-37).
* **CSM or loss component** at issue: a profitable group shows no gain and carries a CSM (38); an onerous group shows its loss at once (47).
* **GMM**: the CSM accretes at the locked-in rate (44(b)). Changes in discount rates go to OCI, under the option elected in Lumen-AoM (88(b), 90), and never to the CSM.
* **VFA**: the CSM takes the insurer's share of the change in the funds (45).
* **Release** follows coverage units (B119). The RA is released as risk expires.

## 3.3 Acquisition costs

Lumen-AoM does not say how its 2026 groups treat acquisition costs. This module takes their outflows to include them, still unpaid at the year end. The BEL therefore already holds the cost, and the statutory accounts show the same amount as a payable, $$P$$ in the bridge.

## 3.4 Assets under IFRS 9

Bonds behind term and endowment are at fair value through OCI. The unrealised gain starts at 1.50% of book value, moves with the current rate, and returns to zero as the bonds approach maturity. Unit-linked funds are at fair value on both bases. Expected credit losses are not modelled.
