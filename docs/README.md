# Welcome to Lumen-17

Lumen-17 is an open-source Python pipeline that sorts a life insurer's general-ledger expenses into IFRS 17 buckets,
allocates the grey-area overheads, runs audit controls and forecasts unit costs. It takes the place of the Excel
mapping workbook that is rebuilt every month, and its results can be reproduced and tested. An AI review agent
proposes how to classify unclear postings, and a named controller approves every reclassification before the month is
locked.

Under IFRS 17 (B65-B66), costs **directly attributable** to fulfilling insurance contracts
enter the fulfilment cash flows and flow through the Contractual Service Margin;
**non-attributable** costs go straight to P&L. Hybrid cost centres such as IT, Actuarial,
Legal, HR and Facilities serve both, and that split is where most judgement, error and
audit questions sit.

## Where to start

| If you want to | Read |
|---|---|
| Run a monthly close in ten minutes, in the browser or locally | [Getting started](getting-started.md) |
| Ask Claude or another AI agent to run the close, with the free skill | [Getting started, option 3](getting-started.md#option-3-use-the-free-skill) |
| Understand what the pipeline does and why | [1. Executive summary](01-executive-summary.md) |
| Check the maths that takes a posting to its IFRS 17 bucket | [2. Allocation mathematics](methodology.md) |
| See how cost reaches the groups of contracts without losing a cent | [3. Groups of contracts and exact rounding](03-groups-and-rounding.md) |
| Follow the actual-versus-expected variance and the unit-cost forecast | [4. Variance analysis and forecast](04-variance-and-forecast.md) |
| Schedule it, plug in real data or measure your manual baseline | [5. Close acceleration DAG](operations.md) |
| See what the review agent may do and what a controller signs | [6. AI governance and control gates](06-ai-governance-controls.md) |
| Close your own ledger without changing the code | [7. Make it your own](07-make-it-your-own.md) |
| Look up an input file or an output | [Appendix A. Data schema](appendix-a-data-schema.md) |
| See what an auditor can test, and which file proves it | [Appendix B. Controls C1 to C11](controls_and_audit.md) |
| See the Q1-Q4 2026 results on the synthetic insurer | [Case study results](case_study/RESULTS.md) |
| Read the full argument, with literature and limits | [White paper](paper/lumen17_white_paper.md) |

## Where the figures come from

The case study figures come from code. The [case study results](case_study/RESULTS.md), their CSV files and charts are
written by
[`case_study/run_case_study.py`](https://github.com/fxcarttanneur/lumen-17-ifrs17-expenses/blob/main/case_study/run_case_study.py),
which runs the twelve monthly closes on the committed synthetic data. Do not edit them by hand.
`tests/test_case_study.py` fails CI if a fresh run no longer gives the committed figures. It also fails if the results
quoted in [chapter 1](01-executive-summary.md), or in section 6, the abstract and the conclusion of the
[white paper](paper/lumen17_white_paper.md), differ from them. The charts are not compared. To refresh the results
after you change the code or the assumptions, then correct any quoted figure the test lists:

```bash
pip install -e . matplotlib
python case_study/run_case_study.py            # rewrite docs/case_study/
python case_study/run_case_study.py --check    # what CI runs (through pytest)
python case_study/run_case_study.py --figures  # redraw the charts only, from the committed results
```

Run times vary from one machine to the next; the accounting figures do not.

## Expenses are only one part of the close

The same approach can work elsewhere in the close: automate the routine, build the controls in, and keep a person in
charge. The other Lumen projects explore those areas. Each is a separate case study on synthetic data, and none needs
another to run.

| Project | Business | IFRS 17 model | Question it answers |
| :-- | :-- | :-- | :-- |
| **Lumen-17** (this site) | Life | expenses flow through the Contractual Service Margin (IFRS 17.B65-B66) | which costs are directly attributable (B65) or not (B66), and how they reach each group of contracts |
| [Lumen-CSM](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-csm) | Life | Contractual Service Margin roll-forward under the GMM and the VFA | whether the CSM rolled forward from the actuarial projections ties out to the subledger, to the cent |
| [Lumen-AoM](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-aom) | Life | analysis of movement of the liability for remaining coverage (IFRS 17.40-52, 101-104), GMM and VFA | why the BEL, RA and CSM moved, step by step, and what the CFO should say about it |
| [Lumen-Life-Bridge](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-life-bridge) | Life | GMM and VFA against Swiss statutory accounts (IFRS 17.33-47, 88; CO, AVO-FINMA) | why IFRS 17 equity and profit differ from the Swiss statutory ones, driver by driver |
| [Lumen-PC-Bridge](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-pc-bridge) | Property & Casualty, gross | Premium Allocation Approach (IFRS 17.53-59), discounted Liability for Incurred Claims | why the gross IFRS 17 Combined Ratio differs from the Local GAAP one, driver by driver |
| [Lumen-RI](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-ri) | Property & Casualty, net of reinsurance | reinsurance contracts held under the PAA (IFRS 17.60-70A) | why the net Combined Ratios differ once quota share, surplus and excess of loss treaties are taken into account |
| [Lumen-PAA](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-paa) | Property & Casualty, gross | Premium Allocation Approach (IFRS 17.53-59): eligibility, onerous groups, LRC and LIC | which groups may use the approach, which are onerous, and how the undiscounted Combined Ratio leads to the IFRS 17 one |
| [Lumen-Pulse](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-pulse) | Composite group | flash estimate across the GMM, the VFA, the PAA and reinsurance held | what the insurance result will be, estimated on working day 2 with a band, and how far it was from the final close |
| [Lumen-ALM](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-alm) | Composite group | IFRS 9 assets against IFRS 17 liabilities: GMM, VFA, PAA and reinsurance held | how much of the net financial result is economic, and how much is accounting mismatch |

Lumen-17 and [Lumen Suite](https://github.com/fxcarttanneur/lumen-suite), the command line that runs it, are free and
open source. For the other projects, only the documentation is public.

Which part of your close would you start with? Let's talk.

## Links

* **This site:** [https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-17](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-17)
* **Source code:** [github.com/fxcarttanneur/lumen-17-ifrs17-expenses](https://github.com/fxcarttanneur/lumen-17-ifrs17-expenses)
* **Get the free skill:** [skills.sh](https://www.skills.sh/fxcarttanneur/lumen-17-ifrs17-expenses/ifrs17-expense-close)
* **Run the notebooks in your browser:** [JupyterLite on GitHub Pages](https://fxcarttanneur.github.io/lumen-17-ifrs17-expenses/lab/index.html?path=01_monthly_close.ipynb)
* **Lumen series:** [all projects and Lumen Suite](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs)
* **Questions and corrections:** [GitHub issues](https://github.com/fxcarttanneur/lumen-17-ifrs17-expenses/issues)
* **Author:** Francois-Xavier Cart-Tanneur, Senior Finance Leader ([@fxcarttanneur](https://github.com/fxcarttanneur))

Lumen-17 is released under the [MIT licence](https://github.com/fxcarttanneur/lumen-17-ifrs17-expenses/blob/main/LICENSE). All data in this
documentation is synthetic.
