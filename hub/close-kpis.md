# What the nine modules change in a composite insurer's close

This page gathers, for an insurer that writes both life and P&C business, the close figures that each Lumen module documents for itself. It adds no new figure: every number below is quoted from the module it names, with a link to the page that derives it.

Two kinds of number are kept apart, as in every module:

* **Measured** figures are run times of the code on the synthetic books, taken by each module's own benchmark.
* **Estimates** and **targets** describe a typical manual close and what the approach is designed to change. No real close was observed to produce them. Each module keeps its assumptions in one place, so you can replace them with your own figures and re-run.

## Headline KPIs

| KPI | Today (manual) | With the Lumen modules | Change | Kind | Source |
| :-- | :-- | :-- | :-- | :-- | :-- |
| Life CFO sign-off | WD13 | WD7 | **6 working days earlier (-46%)** | estimate | [Lumen-AoM, chapter 5](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-aom/reference/05-close-acceleration) |
| Analyst hours per quarterly CSM close | 54 h (range 32 to 88) | 7 h | **-47 h per close (-87%)**, 188 h a year, about CHF 22,600 a year per entity | estimate | [Lumen-CSM white paper, section 4.2](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-csm/results-and-paper/white_paper) |
| Life AoM waterfall assembly | 4.5 working days | under 2 hours | **about 4 working days** | estimate | [Lumen-AoM, section 5.2](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-aom/reference/05-close-acceleration) |
| Variance drill-down and audit queries | 2 working days | real time | **2 working days** | estimate | [Lumen-AoM, section 5.2](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-aom/reference/05-close-acceleration) |
| Team time, data preparation : analysis | 80% : 20% | 15% : 85% | **analysis share x4** | estimate | [Lumen-AoM, section 5.2](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-aom/reference/05-close-acceleration) |
| Life sign-off on the statutory and IFRS 17 results together | WD12 | WD8 | **4 working days** | estimate | [Lumen-Life-Bridge, chapter 5](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-life-bridge/reference/05-close-acceleration) |
| P&C gross Combined Ratio walk (Local GAAP to IFRS 17) | 3 to 5 days after the figures are final | produced by the close run; about 3 days for the whole dual-ledger close | **walk no longer rebuilt afterwards** | target | [Lumen-PC-Bridge, chapter 5](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-pc-bridge/reference/05-close-acceleration-dag) |
| P&C ceded (reinsurance) close | 2 to 3 more days after the gross lock | runs in the same pass as the gross close | **2 to 3 days off the critical path** | target | [Lumen-RI, chapter 5](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-ri/reference/05-close-acceleration-dag) |
| Expense attribution (IFRS 17.B65-B66) | monthly, in linked spreadsheets | closed by CI on WD3, reviewed WD3 to WD4 | **review, not rebuild** | target | [Lumen-17, operations](https://github.com/fxcarttanneur/lumen-17-ifrs17-expenses/blob/main/docs/operations.md) |
| PAA eligibility, onerous groups and Combined Ratio walk (IFRS 17.53-59) | 5 working days | 1 working day of review | **about 4 working days** | estimate | [Lumen-PAA, section 6.6](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-paa/06-governance-and-skill) |
| First view of the group IFRS 17 insurance result | WD7, with the final life sign-off above | WD2, as a flash estimate with a band | **an estimate 5 working days before the final figures** | target | [Lumen-Pulse, section 6.7](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-pulse/06-governance-and-skill) |

Read together, for a composite insurer: the life sign-off moves from about WD13 to WD7, and on the P&C side the gross walk and the ceded close, today 3 to 5 and 2 to 3 days of serial work after the figures are final, become part of one close run, towards a 3-day P&C close. The days that remain go to judgement: assumptions, review of the flagged movements, approval of the commentary and sign-off.

## Machine time (measured)

| Module | What runs | Measured time | Source |
| :-- | :-- | :-- | :-- |
| Lumen-17 | a full year of monthly expense closes | about 4 s | [README](https://github.com/fxcarttanneur/lumen-17-ifrs17-expenses#readme) |
| Lumen-CSM | one quarterly close, 27 groups, extracts to locked pack | 0.51 to 0.53 s (year: 2.08 s) | [white paper, section 4.1](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-csm/results-and-paper/white_paper) |
| Lumen-AoM | one quarterly AoM close, 30 groups, Excel included | 253 to 317 ms (year: 1.45 s) | [chapter 5](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-aom/reference/05-close-acceleration) |
| Lumen-Life-Bridge | one quarterly dual-basis close, 17 groups, Excel included | 24 to 27 ms (year: 0.13 s) | [chapter 5](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-life-bridge/reference/05-close-acceleration) |
| Lumen-PC-Bridge | the dual-ledger close and Combined Ratio walk | about 1 s | [overview](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-pc-bridge) |
| Lumen-RI | Q1 to Q4 close, valuation, bridge and 3,020 control checks | a few seconds | [chapter 5](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-ri/reference/05-close-acceleration-dag) |
| Lumen-PAA | one quarterly PAA close, 13 groups, Excel included | 0.12 to 0.13 s (year: 0.51 s) | [chapter 6](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-paa/06-governance-and-skill) |
| Lumen-Pulse | one quarterly flash, all what-ifs and Excel included | 0.41 to 0.47 s | [chapter 6](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-pulse/06-governance-and-skill) |
| Lumen-ALM | one quarterly attribution, all stresses and Excel included | 41 to 45 ms, without reading the other modules' outputs | [chapter 6](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-alm/06-governance-and-skill) |

`lumen run all --verify` runs the nine in sequence. The arithmetic, the reconciliations and the first drafts of commentary take seconds, not days; on a real book, reading the source systems' extracts will dominate. Run times at the scale of a real book have not been measured.

## Control evidence, every close

Every module turns its reconciliation into controls that run on every close, so a break blocks the close instead of being found afterwards: twelve controls in Lumen-CSM, ten in Lumen-AoM (including a tie of the CSM and loss component to Lumen-CSM to the cent), ten in Lumen-Life-Bridge (equity and profit bridges with no balancing item), eight control gates each in Lumen-PC-Bridge and Lumen-RI, eleven controls each in Lumen-PAA and Lumen-Pulse, twelve in Lumen-ALM, and the attribution controls of Lumen-17. Each module's seeded incidents are each stopped by a single control.

## Limits

* The data is synthetic in every module.
* The Lumen-PAA estimate is a judgement for one entity, not an observation. Three of its five manual days are for the Combined Ratio walk, which overlaps with the walk in Lumen-PC-Bridge: do not add the two savings together. The combined calendar above comes from the six modules other than Lumen-PAA, Lumen-Pulse and Lumen-ALM.
* Lumen-Pulse gives an estimate earlier. It does not shorten the close, and no saving of hours is claimed for it. On its synthetic year the flash of the group service result met its 95% target in two of four quarters.
* Lumen-ALM explains the net financial result. No saving of days or hours is claimed for it, and its assets, hedges and solvency figures are made up.
* The calendar and hour figures are estimates or targets for one reporting entity, not measurements of a real close. The modules do not sum to one number: the life and P&C teams close in parallel, so the saving shows in the elapsed calendar more than in a total of hours.
* Lumen-17 gives a protocol to measure a manual baseline ([operations, section 5.7](https://github.com/fxcarttanneur/lumen-17-ifrs17-expenses/blob/main/docs/operations.md)); logging one real close that way is the step that turns these estimates into measurements.
