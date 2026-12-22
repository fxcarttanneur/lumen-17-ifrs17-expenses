# FX Cart-Tanneur Docs

Documentation for the open-source projects of Francois-Xavier Cart-Tanneur, Independent Consultant ([@fxcarttanneur](https://github.com/fxcarttanneur)). Each project has its own section in the menu at the top of this site.

## The Lumen series

Six companion case studies of IFRS 17 in practice: four for life insurers and two for property and casualty insurers, gross and net of reinsurance. Each is a separate, self-contained project on synthetic data, and none needs another to run. The series was called Prism until December 2026.

| Project | Business | What it answers |
| --- | --- | --- |
| [Lumen-17](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-17) | Life | Which expenses are directly attributable and how they reach each group of contracts and the Contractual Service Margin, with an AI-governed monthly close |
| [Lumen-CSM](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-csm) | Life | Whether the CSM roll-forward from the actuarial projections (FIS Prophet) ties out to the cent with the subledger (SAP FPSL), under the GMM and the VFA, with twelve controls before the quarter is locked |
| [Lumen-AoM](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-aom) | Life | Why the BEL, risk adjustment and CSM moved over the quarter, step by step and group by group, routed between the CSM, P&L and OCI under the GMM and the VFA, with a CFO commentary whose every figure is checked against the books |
| [Lumen-Life-Bridge](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-life-bridge) | Life | Why IFRS 17 equity and profit differ from the Swiss statutory ones, driver by driver and to the cent, under the GMM and the VFA |
| [Lumen-PC-Bridge](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-pc-bridge) | Property & Casualty | Why the IFRS 17 Combined Ratio (Premium Allocation Approach) differs from the Swiss statutory one, driver by driver |
| [Lumen-RI](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-ri) | Property & Casualty, net of reinsurance | Why the net Combined Ratio differs between Swiss statutory accounts and IFRS 17 once quota share, surplus and excess of loss treaties are taken into account, including the Loss-Recovery Component |

## Lumen Suite: all six modules in one close

[Lumen Suite](https://github.com/fxcarttanneur/lumen-suite) ([DOI 10.5281/zenodo.25489089](https://doi.org/10.5281/zenodo.25489089)) brings the six projects together under one command line, one close run and one release archive. It holds no actuarial formulas or data of its own: it installs the six modules as they are, calls each one's own entry point in turn and writes a single close summary for the group. Life (Lumen-17, Lumen-CSM, Lumen-AoM, Lumen-Life-Bridge) and Property & Casualty (Lumen-PC-Bridge, Lumen-RI) logic stay in separate packages, and each module still runs on its own.

| Command | Module | What it runs |
| --- | --- | --- |
| `lumen run life-expenses` | Lumen-17 | GL expense attribution and two-stage step-down (IFRS 17.B65-B66) |
| `lumen run life-csm` | Lumen-CSM | CSM roll-forward and reconciliation, GMM and VFA |
| `lumen run life-aom` | Lumen-AoM | Analysis of movement of the LRC and CFO variance commentary, GMM and VFA |
| `lumen run life-bridge` | Lumen-Life-Bridge | Swiss statutory to IFRS 17 equity and profit bridge, GMM and VFA |
| `lumen run pc-gross` | Lumen-PC-Bridge | Gross Swiss statutory to IFRS 17 Combined Ratio walk (PAA, LIC) |
| `lumen run pc-net` | Lumen-RI | Reinsurance held and gross-to-net close bridge (IFRS 17.60-70A) |

`lumen run all --verify` runs every installed module in sequence, applies each module's own control gates and writes one `suite_close_summary.json`. `lumen status` shows which modules are installed, with their versions and DOIs, and `lumen bundle-docs` packages the six projects' code, notebooks and white papers into one release archive.

**What it changes in the close.** For a composite insurer running all six modules, the modules' own figures put the life CFO sign-off at WD7 instead of WD13 (6 working days earlier), cut a quarterly CSM close from 54 to 7 analyst hours, and move the P&C Combined Ratio walk and the ceded close into one close run, towards a 3-day P&C close. These are estimates and targets, not measured closes; the run times, measured, are seconds per close. See [Close KPIs](close-kpis.md) for every figure and its source.

## Run them in your browser

Each project has a notebook that runs its close inside the web page (JupyterLite and Pyodide). You install nothing, and no data leaves your browser.

| Project | Run in your browser | Source | Archive |
| --- | --- | --- | --- |
| Lumen-17 | [Monthly close notebook](https://fxcarttanneur.github.io/lumen-17-ifrs17-expenses/lab/index.html?path=01_monthly_close.ipynb) | [GitHub](https://github.com/fxcarttanneur/lumen-17-ifrs17-expenses) | [DOI 10.5281/zenodo.25092978](https://doi.org/10.5281/zenodo.25092978) |
| Lumen-CSM | [Quarterly CSM close notebook](https://fxcarttanneur.github.io/lumen-csm-ifrs17-reconciler/lab/index.html?path=01_quarterly_csm_close.ipynb) | [GitHub](https://github.com/fxcarttanneur/lumen-csm-ifrs17-reconciler) | [DOI 10.5281/zenodo.25410862](https://doi.org/10.5281/zenodo.25410862) |
| Lumen-AoM | [Quarterly analysis of movement notebook](https://fxcarttanneur.github.io/lumen-aom/lab/index.html?path=01_aom_close.ipynb) | [GitHub](https://github.com/fxcarttanneur/lumen-aom) | [DOI 10.5281/zenodo.25489079](https://doi.org/10.5281/zenodo.25489079) |
| Lumen-Life-Bridge | [Swiss statutory to IFRS 17 bridge notebook](https://fxcarttanneur.github.io/lumen-life-bridge/lab/index.html?path=01_life_bridge_close.ipynb) | [GitHub](https://github.com/fxcarttanneur/lumen-life-bridge) | [DOI 10.5281/zenodo.25533879](https://doi.org/10.5281/zenodo.25533879) |
| Lumen-PC-Bridge | [Combined Ratio walk notebook](https://fxcarttanneur.github.io/lumen-pc-bridge/lab/index.html?path=01_pc_combined_ratio_walk.ipynb) | [GitHub](https://github.com/fxcarttanneur/lumen-pc-bridge) | [DOI 10.5281/zenodo.25380818](https://doi.org/10.5281/zenodo.25380818) |
| Lumen-RI | [Gross-to-net walk notebook](https://fxcarttanneur.github.io/lumen-ri/lab/index.html?path=01_ri_gross_to_net_walk.ipynb) | [GitHub](https://github.com/fxcarttanneur/lumen-ri) | [DOI 10.5281/zenodo.25393819](https://doi.org/10.5281/zenodo.25393819) |

To run a project locally instead, follow its Getting started page.

More of my work, including the books _Practical Introduction to Actuarial Mathematics with Python_, is listed on my [GitHub profile](https://github.com/fxcarttanneur).
