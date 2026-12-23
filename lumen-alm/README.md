# Welcome to Lumen-ALM

Lumen-ALM is a commercial Python engine and AI skill that explains the net financial result of a composite insurer. It sets investment income under IFRS 9 against insurance finance expense under IFRS 17 and shows how much of the result is economic and how much is accounting mismatch. It also stresses the balance sheet and relates IFRS equity to Swiss solvency capital.

All calculations are plain code that gives the same result for the same inputs. The AI skill runs the engine and explains the output. A named person approves each pack, and nothing is posted to a ledger.

## Where to start

| If you want to | Read |
| --- | --- |
| Run a quarter | [Getting started](getting-started.md) |
| Understand what the module does | [1. Executive summary](01-executive-summary.md) |
| Check how the result is split | [2. Attribution and mismatch](02-attribution.md) |
| See the interest rate gap and the stresses | [3. Rate gap and stresses](03-rate-gap-and-stresses.md) |
| Relate IFRS equity to solvency capital | [4. Solvency bridge](04-solvency-bridge.md) |
| See how it links to the other modules | [5. Connected modules](05-connected-modules.md) |
| See what the AI may and may not do | [6. Governance and the AI skill](06-governance-and-skill.md) |
| Read the Q1 to Q4 2026 results | [Case study results](case-study.md) |
| Read the full argument and its limits | [White paper](white-paper.md) |
| Set it up for your company | [7. Make it your own](07-make-it-your-own.md) |
| Prepare your own data | [Appendix A. Data schema](appendix-a-data-schema.md) |
| See what an auditor can test | [Appendix B. Controls](appendix-b-controls.md) |

The [case study](case-study.md) and the result tables in the other pages are written by `scripts/build_docs.py` from runs on the synthetic data. The tests fail if a page no longer matches the code.

## Part of the Lumen series

Each project is a separate case study on synthetic data, and none needs another to run.

| Project | Business | IFRS 17 model | Question it answers |
| :-- | :-- | :-- | :-- |
| [Lumen-17](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-17) | Life | expenses flow through the Contractual Service Margin (IFRS 17.B65-B66) | which costs are directly attributable (B65) or not (B66), and how they reach each group of contracts |
| [Lumen-CSM](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-csm) | Life | Contractual Service Margin roll-forward under the GMM and the VFA | whether the CSM rolled forward from the actuarial projections ties out to the subledger, to the cent |
| [Lumen-AoM](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-aom) | Life | analysis of movement of the liability for remaining coverage (IFRS 17.40-52, 101-104), GMM and VFA | why the BEL, RA and CSM moved, step by step, and what the CFO should say about it |
| [Lumen-Life-Bridge](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-life-bridge) | Life | GMM and VFA against Swiss statutory accounts (IFRS 17.33-47, 88; CO, AVO-FINMA) | why IFRS 17 equity and profit differ from the Swiss statutory ones, driver by driver |
| [Lumen-PC-Bridge](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-pc-bridge) | Property & Casualty, gross | Premium Allocation Approach (IFRS 17.53-59), discounted Liability for Incurred Claims | why the gross IFRS 17 Combined Ratio differs from the Local GAAP one, driver by driver |
| [Lumen-RI](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-ri) | Property & Casualty, net of reinsurance | reinsurance contracts held under the PAA (IFRS 17.60-70A) | why the net Combined Ratios differ once quota share, surplus and excess of loss treaties are taken into account |
| [Lumen-PAA](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-paa) | Property & Casualty, gross | Premium Allocation Approach (IFRS 17.53-59): eligibility, onerous groups, LRC and LIC | which groups may use the approach, which are onerous, and how the undiscounted Combined Ratio leads to the IFRS 17 one |
| [Lumen-Pulse](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-pulse) | Composite group | flash estimate across the GMM, the VFA, the PAA and reinsurance held | what the insurance result will be, estimated on working day 2 with a band, and how far it was from the final close |
| **Lumen-ALM** (this site) | Composite group | IFRS 9 assets against IFRS 17 liabilities: GMM, VFA, PAA and reinsurance held | how much of the net financial result is economic, and how much is accounting mismatch |

All projects are listed on the [Lumen home page](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs).

**Author:** Francois-Xavier Cart-Tanneur, Independent Consultant ([@fxcarttanneur](https://github.com/fxcarttanneur)).
