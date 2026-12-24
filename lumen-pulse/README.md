# Welcome to Lumen-Pulse

Lumen-Pulse is a commercial Python engine and AI skill that estimates a composite insurer's IFRS 17 result on working day 2 (WD2), days before the final close. It takes the T-5 extracts of the other Lumen modules and adjusts them for the last working days, market moves and events. It shows a band around the result, projects the contractual service margin (CSM), answers what-if questions and drafts commentary. After the final close it measures how good the estimate was.

All calculations are plain code that gives the same result for the same inputs. The AI skill runs the engine and explains the output. A named person approves the flash for internal use, and nothing is ever posted to a ledger.

## Where to start

| If you want to | Read |
| --- | --- |
| Run a flash | [Getting started](getting-started.md) |
| Understand what the module does and how accurate it was | [1. Executive summary](01-executive-summary.md) |
| Check the formulas behind the flash | [2. The flash method](02-flash-method.md) |
| Know what the band and the 95% target mean | [3. Accuracy and the band](03-accuracy-and-band.md) |
| See where the CSM and earnings are heading | [4. CSM runway](04-csm-runway.md) |
| Ask what a shock would do | [5. What-ifs and tipping points](05-what-ifs.md) |
| See what the AI may and may not do | [6. Governance and the AI skill](06-governance-and-skill.md) |
| Run it on your own book, with your own settings | [7. Make it your own](07-make-it-your-own.md) |
| Read the Q1 to Q4 2026 results | [Case study results](case-study.md) |
| Read the full argument and its limits | [White paper](white-paper.md) |
| Prepare your own data | [Appendix A. Data schema](appendix-a-data-schema.md) |
| See what an auditor can test | [Appendix B. Controls](appendix-b-controls.md) |

## Where the figures come from

The [case study](case-study.md) and the result tables in the other pages are written by `scripts/build_docs.py` from flash closes run on the synthetic data. The tests fail if a page no longer matches the code.

## Part of the Lumen series

Each project is a separate, self-contained case study on synthetic data, and none needs another to run.

| Project | Business | IFRS 17 model | Question it answers |
| :-- | :-- | :-- | :-- |
| [Lumen-17](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-17) | Life | expenses flow through the Contractual Service Margin (IFRS 17.B65-B66) | which costs are directly attributable (B65) or not (B66), and how they reach each group of contracts |
| [Lumen-CSM](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-csm) | Life | Contractual Service Margin roll-forward under the GMM and the VFA | whether the CSM rolled forward from the actuarial projections ties out to the subledger, to the cent |
| [Lumen-AoM](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-aom) | Life | analysis of movement of the liability for remaining coverage (IFRS 17.40-52, 101-104), GMM and VFA | why the BEL, RA and CSM moved, step by step, and what the CFO should say about it |
| [Lumen-Life-Bridge](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-life-bridge) | Life | GMM and VFA against Swiss statutory accounts (IFRS 17.33-47, 88; CO, AVO-FINMA) | why IFRS 17 equity and profit differ from the Swiss statutory ones, driver by driver |
| [Lumen-PC-Bridge](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-pc-bridge) | Property & Casualty, gross | Premium Allocation Approach (IFRS 17.53-59), discounted Liability for Incurred Claims | why the gross IFRS 17 Combined Ratio differs from the Local GAAP one, driver by driver |
| [Lumen-RI](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-ri) | Property & Casualty, net of reinsurance | reinsurance contracts held under the PAA (IFRS 17.60-70A) | why the net Combined Ratios differ once quota share, surplus and excess of loss treaties are taken into account |
| [Lumen-PAA](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-paa) | Property & Casualty, gross | Premium Allocation Approach (IFRS 17.53-59): eligibility, onerous groups, LRC and LIC | which groups may use the approach, which are onerous, and how the undiscounted Combined Ratio leads to the IFRS 17 one |
| **Lumen-Pulse** (this site) | Composite group | flash estimate across the GMM, the VFA, the PAA and reinsurance held | what the insurance result will be, estimated on working day 2 with a band, and how far it was from the final close |
| [Lumen-ALM](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-alm) | Composite group | IFRS 9 assets against IFRS 17 liabilities: GMM, VFA, PAA and reinsurance held | how much of the net financial result is economic, and how much is accounting mismatch |

[Lumen Suite](https://github.com/fxcarttanneur/lumen-suite) is a free command line that runs Lumen-17. Lumen Suite Pro, which is commercial, adds the other modules and runs them all in one close.

All projects are listed on the [Lumen home page](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs).

## Related Lumen modules

| Module | What Lumen-Pulse takes from it |
| --- | --- |
| [Lumen-CSM](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-csm) | CSM and loss component of each life group, compared with Lumen-AoM to the cent |
| [Lumen-AoM](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-aom) | life movements, coverage units and duration assumptions |
| [Lumen-PAA](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-paa) | non-life liabilities, onerous tests and runs at shifted interest rates |
| [Lumen-RI](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-ri) | reinsurance held |

The modules are separate and share no code. Their results are copied into Lumen-Pulse with the version and SHA-256 of each source. Lumen-Pulse is a commercial product, and all data in this documentation is synthetic.

To cite the white paper, use [doi:10.5281/zenodo.25573798](https://doi.org/10.5281/zenodo.25573798).

**Author:** Francois-Xavier Cart-Tanneur, Independent Consultant ([@fxcarttanneur](https://github.com/fxcarttanneur)).
