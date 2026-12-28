# FX Cart-Tanneur Docs

Documentation for the projects of Francois-Xavier Cart-Tanneur, Independent Consultant ([@fxcarttanneur](https://github.com/fxcarttanneur)). Choose a project in the table below, or switch between projects with the selector above the list of pages.

## The Lumen series

The Lumen series is nine case studies of IFRS 17 in practice: four for life insurers, three for property and casualty insurers, gross and net of reinsurance, and two for the group. Each one is a separate project on its own synthetic data and runs without the others. The welcome page of each module has a "Part of the Lumen series" section that leads to the other eight.

Lumen-17 and Lumen Suite are free and open source. Lumen-17 is also a [free skill for Claude and other AI agents](https://www.skills.sh/fxcarttanneur/lumen-17-ifrs17-expenses/ifrs17-expense-close). The other eight modules and Lumen Suite Pro are commercial. Their public pages show what each one does, what it checks and its results on synthetic data. Formulas, data layouts and detailed control tests come with the module.

| Project                                                                                        | Business                                | What it answers                                                                                                                                                                                                                     |
| ---------------------------------------------------------------------------------------------- | --------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Lumen-17](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-17)                   | Life                                    | Which expenses are directly attributable and how they reach each group of contracts and the Contractual Service Margin, with an AI-governed monthly close                                                                           |
| [Lumen-CSM](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-csm)                 | Life                                    | Whether the CSM roll-forward from the actuarial projections (FIS Prophet) ties out to the cent with the subledger (SAP FPSL), under the GMM and the VFA, with twelve controls before the quarter is locked                          |
| [Lumen-AoM](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-aom)                 | Life                                    | Why the BEL, risk adjustment and CSM moved over the quarter, step by step and group by group, routed between the CSM, P\&L and OCI under the GMM and the VFA, with a CFO commentary whose every figure is checked against the books |
| [Lumen-Life-Bridge](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-life-bridge) | Life                                    | Why IFRS 17 equity and profit differ from the Swiss statutory ones, driver by driver and to the cent, under the GMM and the VFA                                                                                                     |
| [Lumen-PC-Bridge](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-pc-bridge)     | Property & Casualty                     | Why the IFRS 17 Combined Ratio (Premium Allocation Approach) differs from the Swiss statutory one, driver by driver                                                                                                                 |
| [Lumen-RI](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-ri)                   | Property & Casualty, net of reinsurance | Why the net Combined Ratio differs between Swiss statutory accounts and IFRS 17 once quota share, surplus and excess of loss treaties are taken into account, including the Loss-Recovery Component                                 |
| [Lumen-PAA](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-paa)                 | Property & Casualty                     | Which multi-year groups may use the Premium Allocation Approach, which groups are onerous, and how the undiscounted Combined Ratio leads to the IFRS 17 one, quarter by quarter                                                     |
| [Lumen-Pulse](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-pulse) | Composite group | What the IFRS 17 insurance result will be, estimated on working day 2 with a band, where the CSM is heading, what a shock would do, and how far the estimate was from the final close |
| [Lumen-ALM](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-alm) | Composite group | How much of the net financial result is economic and how much is accounting mismatch between IFRS 9 assets and IFRS 17 liabilities, what rate, spread and market stresses would do, and how IFRS equity leads to Swiss solvency capital |

## Lumen Suite: one command line, two editions

[**Lumen Suite**](https://github.com/fxcarttanneur/lumen-suite) is free (MIT). It gives the `lumen` command and runs Lumen-17 from end to end: the monthly expense closes, the control gates and a close summary.

**Lumen Suite Pro** is commercial. It adds the eight commercial modules to the same command, for one close across life and P\&C and a single close summary for the group.

Neither edition holds actuarial formulas or data of its own: they call each module's own entry point in turn. The life modules (Lumen-17, Lumen-CSM, Lumen-AoM, Lumen-Life-Bridge) and the Property & Casualty modules (Lumen-PC-Bridge, Lumen-RI, Lumen-PAA) stay in separate packages. Lumen-Pulse and Lumen-ALM sit above them and start from stored results of four of them. In `lumen run all`, Lumen-ALM also checks those results against the live runs and takes over the group summary of Lumen-Pulse. Each module still runs on its own.

| Command                   | Module            | Edition | What it runs                                                                      |
| ------------------------- | ----------------- | ------- | --------------------------------------------------------------------------------- |
| `lumen run life-expenses` | Lumen-17          | Free    | GL expense attribution and two-stage step-down (IFRS 17.B65-B66)                  |
| `lumen run life-csm`      | Lumen-CSM         | Pro     | CSM roll-forward and reconciliation, GMM and VFA                                  |
| `lumen run life-aom`      | Lumen-AoM         | Pro     | Analysis of movement of the LRC and CFO variance commentary, GMM and VFA          |
| `lumen run life-bridge`   | Lumen-Life-Bridge | Pro     | Swiss statutory to IFRS 17 equity and profit bridge, GMM and VFA                  |
| `lumen run pc-gross`      | Lumen-PC-Bridge   | Pro     | Gross Swiss statutory to IFRS 17 Combined Ratio walk (PAA, LIC)                   |
| `lumen run pc-net`        | Lumen-RI          | Pro     | Reinsurance held and gross-to-net close bridge (IFRS 17.60-70A)                   |
| `lumen run pc-paa`        | Lumen-PAA         | Pro     | PAA eligibility, onerous groups, LRC and LIC, Combined Ratio walk (IFRS 17.53-59) |
| `lumen run group-pulse` | Lumen-Pulse | Pro | WD2 flash estimate, CSM runway, what-ifs and draft CFO commentary |
| `lumen run group-alm` | Lumen-ALM | Pro | Net financial result by driver, accounting mismatch, stresses and SST bridge |

`lumen run all --verify` runs every installed module in sequence, applies each module's own control gates and writes one `suite_close_summary.json`. `lumen status` shows which modules are installed, with their versions, and how to get the missing ones.

**What it changes in the close.** Take a composite insurer that uses the first six modules. The life CFO sign-off moves to WD7 instead of WD13 (6 working days earlier), and a quarterly CSM close takes 7 analyst hours instead of 54. The P\&C Combined Ratio walk and the ceded close become part of one close run, towards a 3-day P\&C close. These are estimates and targets, since no real close has been measured. The run times are measured, and they are seconds per close.

The other three modules add the following. Lumen-PAA closes a quarter in 0.13 s and saves an estimated 4 working days a quarter, part of which overlaps with the P\&C walk. Lumen-Pulse adds an estimate of the group result on WD2; it does not shorten the close itself. Lumen-ALM explains the net financial result in about 0.04 s a quarter; no saving of days is claimed for it. See [Close KPIs](close-kpis.md) for every figure and its source.

## Get the modules

Lumen-17 has a notebook that runs its close inside the web page (JupyterLite and Pyodide). You install nothing, and no data leaves your browser.

| Project           | Edition    | Where to get it                                                                                                                                                                                    |
| ----------------- | ---------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Lumen-17          | Free (MIT) | [Monthly close notebook](https://fxcarttanneur.github.io/lumen-17-ifrs17-expenses/lab/index.html?path=01_monthly_close.ipynb), [GitHub](https://github.com/fxcarttanneur/lumen-17-ifrs17-expenses), [free skill on skills.sh](https://www.skills.sh/fxcarttanneur/lumen-17-ifrs17-expenses/ifrs17-expense-close) |
| Lumen Suite       | Free (MIT) | [GitHub](https://github.com/fxcarttanneur/lumen-suite), [latest release](https://github.com/fxcarttanneur/lumen-suite/releases/latest)                                                             |
| Lumen Suite Pro   | Commercial | Not part of the free edition                                                                                                                                                                       |
| Lumen-CSM         | Commercial | Not part of the free edition, see the [overview](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-csm)                                                                           |
| Lumen-AoM         | Commercial | Not part of the free edition, see the [overview](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-aom)                                                                           |
| Lumen-Life-Bridge | Commercial | Not part of the free edition, see the [overview](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-life-bridge)                                                                   |
| Lumen-PC-Bridge   | Commercial | Not part of the free edition, see the [overview](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-pc-bridge)                                                                     |
| Lumen-RI          | Commercial | Not part of the free edition, see the [overview](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-ri)                                                                            |
| Lumen-PAA         | Commercial | Not part of the free edition, see the [overview](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-paa)                                                                           |
| Lumen-Pulse | Commercial | Not part of the free edition, see the [overview](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-pulse) |
| Lumen-ALM | Commercial | Not part of the free edition, see the [overview](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-alm) |

To run Lumen-17 locally instead, follow its [Getting started](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-17/getting-started) page.

To discuss a commercial module, say what your close looks like today: [lumeninsuranceconsulting@outlook.com](mailto:lumeninsuranceconsulting@outlook.com).

More of my work, including the books _Practical Introduction to Actuarial Mathematics with Python_, is listed on my [GitHub profile](https://github.com/fxcarttanneur).
