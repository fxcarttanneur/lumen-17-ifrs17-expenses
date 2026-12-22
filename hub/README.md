# FX Cart-Tanneur Docs

Documentation for the projects of Francois-Xavier Cart-Tanneur, Independent Consultant ([@fxcarttanneur](https://github.com/fxcarttanneur)). Each project has its own section in the menu at the top of this site.

## The Lumen series

Six companion case studies of IFRS 17 in practice: four for life insurers and two for property and casualty insurers, gross and net of reinsurance. Each is a separate, self-contained project on synthetic data, and none needs another to run. The series was called Prism until December 2026.

Lumen-17 and Lumen Suite are free and open source. The other five modules are commercial: their documentation stays public here, and the versions released before the change in December 2026 stay archived on Zenodo under the MIT licence.

| Project | Business | What it answers |
| --- | --- | --- |
| [Lumen-17](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-17) | Life | Which expenses are directly attributable and how they reach each group of contracts and the Contractual Service Margin, with an AI-governed monthly close |
| [Lumen-CSM](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-csm) | Life | Whether the CSM roll-forward from the actuarial projections (FIS Prophet) ties out to the cent with the subledger (SAP FPSL), under the GMM and the VFA, with twelve controls before the quarter is locked |
| [Lumen-AoM](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-aom) | Life | Why the BEL, risk adjustment and CSM moved over the quarter, step by step and group by group, routed between the CSM, P&L and OCI under the GMM and the VFA, with a CFO commentary whose every figure is checked against the books |
| [Lumen-Life-Bridge](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-life-bridge) | Life | Why IFRS 17 equity and profit differ from the Swiss statutory ones, driver by driver and to the cent, under the GMM and the VFA |
| [Lumen-PC-Bridge](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-pc-bridge) | Property & Casualty | Why the IFRS 17 Combined Ratio (Premium Allocation Approach) differs from the Swiss statutory one, driver by driver |
| [Lumen-RI](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-ri) | Property & Casualty, net of reinsurance | Why the net Combined Ratio differs between Swiss statutory accounts and IFRS 17 once quota share, surplus and excess of loss treaties are taken into account, including the Loss-Recovery Component |

## Lumen Suite: all six modules in one close

[Lumen Suite](https://github.com/fxcarttanneur/lumen-suite) ([DOI 10.5281/zenodo.25489089](https://doi.org/10.5281/zenodo.25489089)) brings the six projects together under one command line, one close run and one release archive. It holds no actuarial formulas or data of its own: it runs the modules you have installed, calling each one's own entry point in turn, and writes a single close summary for the group. Life (Lumen-17, Lumen-CSM, Lumen-AoM, Lumen-Life-Bridge) and Property & Casualty (Lumen-PC-Bridge, Lumen-RI) logic stay in separate packages, and each module still runs on its own.

| Command | Module | What it runs |
| --- | --- | --- |
| `lumen run life-expenses` | Lumen-17 | GL expense attribution and two-stage step-down (IFRS 17.B65-B66) |
| `lumen run life-csm` | Lumen-CSM | CSM roll-forward and reconciliation, GMM and VFA |
| `lumen run life-aom` | Lumen-AoM | Analysis of movement of the LRC and CFO variance commentary, GMM and VFA |
| `lumen run life-bridge` | Lumen-Life-Bridge | Swiss statutory to IFRS 17 equity and profit bridge, GMM and VFA |
| `lumen run pc-gross` | Lumen-PC-Bridge | Gross Swiss statutory to IFRS 17 Combined Ratio walk (PAA, LIC) |
| `lumen run pc-net` | Lumen-RI | Reinsurance held and gross-to-net close bridge (IFRS 17.60-70A) |

`lumen run all --verify` runs every installed module in sequence, applies each module's own control gates and writes one `suite_close_summary.json`. `lumen status` shows which modules are installed, with their versions and DOIs, and how to get the missing ones, and `lumen bundle-docs` packages the free module's code, notebook and documentation into one release archive.

**What it changes in the close.** For a composite insurer running all six modules, the modules' own figures put the life CFO sign-off at WD7 instead of WD13 (6 working days earlier), cut a quarterly CSM close from 54 to 7 analyst hours, and move the P&C Combined Ratio walk and the ceded close into one close run, towards a 3-day P&C close. These are estimates and targets, not measured closes; the run times, measured, are seconds per close. See [Close KPIs](close-kpis.md) for every figure and its source.

## Get the modules

Lumen-17 has a notebook that runs its close inside the web page (JupyterLite and Pyodide). You install nothing, and no data leaves your browser.

| Project | Edition | Where to get it | Archive |
| --- | --- | --- | --- |
| Lumen-17 | Free (MIT) | [Monthly close notebook](https://fxcarttanneur.github.io/lumen-17-ifrs17-expenses/lab/index.html?path=01_monthly_close.ipynb), [GitHub](https://github.com/fxcarttanneur/lumen-17-ifrs17-expenses) | [DOI 10.5281/zenodo.25092978](https://doi.org/10.5281/zenodo.25092978) |
| Lumen-CSM | Commercial | Not part of the free edition, see the [documentation](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-csm) | [DOI 10.5281/zenodo.25410862](https://doi.org/10.5281/zenodo.25410862) |
| Lumen-AoM | Commercial | Not part of the free edition, see the [documentation](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-aom) | [DOI 10.5281/zenodo.25489079](https://doi.org/10.5281/zenodo.25489079) |
| Lumen-Life-Bridge | Commercial | Not part of the free edition, see the [documentation](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-life-bridge) | [DOI 10.5281/zenodo.25533879](https://doi.org/10.5281/zenodo.25533879) |
| Lumen-PC-Bridge | Commercial | Not part of the free edition, see the [documentation](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-pc-bridge) | [DOI 10.5281/zenodo.25380818](https://doi.org/10.5281/zenodo.25380818) |
| Lumen-RI | Commercial | Not part of the free edition, see the [documentation](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-ri) | [DOI 10.5281/zenodo.25393819](https://doi.org/10.5281/zenodo.25393819) |

To run Lumen-17 locally instead, follow its [Getting started](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-17/getting-started) page.

More of my work, including the books _Practical Introduction to Actuarial Mathematics with Python_, is listed on my [GitHub profile](https://github.com/fxcarttanneur).
