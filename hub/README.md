# FX Cart-Tanneur Docs

Documentation for the open-source projects of Francois-Xavier Cart-Tanneur, Independent Consultant ([@fxcarttanneur](https://github.com/fxcarttanneur)). Each project has its own section in the menu at the top of this site.

## The Prism series

Four companion case studies of IFRS 17 in practice: two for life insurers and two for property and casualty insurers, gross and net of reinsurance. Each is a separate, self-contained project on synthetic data, and none needs another to run.

| Project | Business | What it answers |
| --- | --- | --- |
| [Prism-17](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/prism-17) | Life | Which expenses are directly attributable and how they reach each group of contracts and the Contractual Service Margin, with an AI-governed monthly close |
| [Prism-CSM](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/prism-csm) | Life | Whether the CSM roll-forward from the actuarial projections (FIS Prophet) ties out to the cent with the subledger (SAP FPSL), under the GMM and the VFA, with twelve controls before the quarter is locked |
| [Prism-PC-Bridge](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/prism-pc-bridge) | Property & Casualty | Why the IFRS 17 Combined Ratio (Premium Allocation Approach) differs from the Swiss statutory one, driver by driver |
| [Prism-RI](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/prism-ri) | Property & Casualty, net of reinsurance | Why the net Combined Ratio differs between Swiss statutory accounts and IFRS 17 once quota share, surplus and excess of loss treaties are taken into account, including the Loss-Recovery Component |

## Run them in your browser

Each project has a notebook that runs its close inside the web page (JupyterLite and Pyodide). You install nothing, and no data leaves your browser.

| Project | Run in your browser | Source | Archive |
| --- | --- | --- | --- |
| Prism-17 | [Monthly close notebook](https://fxcarttanneur.github.io/prism-17-ifrs17-expenses/lab/index.html?path=01_monthly_close.ipynb) | [GitHub](https://github.com/fxcarttanneur/prism-17-ifrs17-expenses) | [DOI 10.5281/zenodo.25092978](https://doi.org/10.5281/zenodo.25092978) |
| Prism-CSM | [Quarterly CSM close notebook](https://fxcarttanneur.github.io/prism-csm-ifrs17-reconciler/lab/index.html?path=01_quarterly_csm_close.ipynb) | [GitHub](https://github.com/fxcarttanneur/prism-csm-ifrs17-reconciler) | [DOI 10.5281/zenodo.25410862](https://doi.org/10.5281/zenodo.25410862) |
| Prism-PC-Bridge | [Combined Ratio walk notebook](https://fxcarttanneur.github.io/prism-pc-bridge/lab/index.html?path=01_pc_combined_ratio_walk.ipynb) | [GitHub](https://github.com/fxcarttanneur/prism-pc-bridge) | [DOI 10.5281/zenodo.25380818](https://doi.org/10.5281/zenodo.25380818) |
| Prism-RI | [Gross-to-net walk notebook](https://fxcarttanneur.github.io/prism-ri/lab/index.html?path=01_ri_gross_to_net_walk.ipynb) | [GitHub](https://github.com/fxcarttanneur/prism-ri) | [DOI 10.5281/zenodo.25393819](https://doi.org/10.5281/zenodo.25393819) |

To run a project locally instead, follow its Getting started page.

More of my work, including the books _Practical Introduction to Actuarial Mathematics with Python_, is listed on my [GitHub profile](https://github.com/fxcarttanneur).
