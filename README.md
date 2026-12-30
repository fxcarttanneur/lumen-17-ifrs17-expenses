# Lumen-17: IFRS 17 expense attribution for life insurers

[![Docs on GitBook](https://img.shields.io/badge/docs-GitBook-blue?logo=gitbook)](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-17)
[![Run in your browser](https://jupyterlite.rtfd.io/en/latest/_static/badge.svg)](https://fxcarttanneur.github.io/lumen-17-ifrs17-expenses/lab/index.html?path=01_monthly_close.ipynb)
[![Get the skill](https://img.shields.io/badge/get%20the%20skill-skills.sh-black)](https://www.skills.sh/fxcarttanneur/lumen-17-ifrs17-expenses/ifrs17-expense-close)
[![Tests](https://github.com/fxcarttanneur/lumen-17-ifrs17-expenses/actions/workflows/tests.yml/badge.svg)](https://github.com/fxcarttanneur/lumen-17-ifrs17-expenses/actions/workflows/tests.yml)
[![Licence: MIT](https://img.shields.io/badge/licence-MIT-blue.svg)](LICENSE)

Lumen-17 is an open-source Python pipeline that sorts a life insurer's general-ledger expenses into IFRS 17 buckets,
allocates the grey-area overheads, runs audit controls and forecasts unit costs. It takes the place of the Excel
mapping workbook that is rebuilt every month, and its results can be reproduced and tested.

Under IFRS 17 (B65-B66), costs **directly attributable** to fulfilling insurance
contracts enter the fulfilment cash flows and flow through the Contractual Service
Margin; **non-attributable** costs go straight to P&L. Hybrid cost centres such as
IT, Actuarial, Legal, HR and Facilities serve both, and that split is where most
judgement, error and audit questions sit.

> **Part of the Lumen series.** Each project is a separate, self-contained case study on synthetic data, and none needs another to run.
>
> | Project | Business | IFRS 17 model | Question it answers |
> | :-- | :-- | :-- | :-- |
> | **Lumen-17** (this repository) | Life | expenses flow through the Contractual Service Margin (IFRS 17.B65-B66) | which costs are directly attributable (B65) or not (B66), and how they reach each group of contracts |
> | [Lumen-CSM](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-csm) | Life | Contractual Service Margin roll-forward under the GMM and the VFA | whether the CSM rolled forward from the actuarial projections ties out to the subledger, to the cent |
> | [Lumen-AoM](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-aom) | Life | analysis of movement of the liability for remaining coverage (IFRS 17.40-52, 101-104), GMM and VFA | why the BEL, RA and CSM moved, step by step, and what the CFO should say about it |
> | [Lumen-Life-Bridge](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-life-bridge) | Life | GMM and VFA against Swiss statutory accounts (IFRS 17.33-47, 88; CO, AVO-FINMA) | why IFRS 17 equity and profit differ from the Swiss statutory ones, driver by driver |
> | [Lumen-PC-Bridge](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-pc-bridge) | Property & Casualty, gross | Premium Allocation Approach (IFRS 17.53-59), discounted Liability for Incurred Claims | why the gross IFRS 17 Combined Ratio differs from the Local GAAP one, driver by driver |
> | [Lumen-RI](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-ri) | Property & Casualty, net of reinsurance | reinsurance contracts held under the PAA (IFRS 17.60-70A) | why the net Combined Ratios differ once quota share, surplus and excess of loss treaties are taken into account |
> | [Lumen-PAA](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-paa) | Property & Casualty, gross | Premium Allocation Approach (IFRS 17.53-59): eligibility, onerous groups, LRC and LIC | which groups may use the approach, which are onerous, and how the undiscounted Combined Ratio leads to the IFRS 17 one |
> | [Lumen-Pulse](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-pulse) | Composite group | flash estimate across the GMM, the VFA, the PAA and reinsurance held | what the insurance result will be, estimated on working day 2 with a band, and how far it was from the final close |
> | [Lumen-ALM](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-alm) | Composite group | IFRS 9 assets against IFRS 17 liabilities: GMM, VFA, PAA and reinsurance held | how much of the net financial result is economic, and how much is accounting mismatch |
>
> Lumen-CSM takes the attributable expenses of Lumen-17 as an input; a copy of that data is in its repository.
> Lumen-PC-Bridge uses the same B65/B66 step-down method. No code is shared between the repositories.
>
> [Lumen Suite](https://github.com/fxcarttanneur/lumen-suite) is a free command line that runs Lumen-17. Lumen Suite Pro, which is commercial, adds the other modules and runs them all in one close. Lumen-17 and Lumen Suite are open source; the other modules are commercial. They are adapted to each insurer, so it starts with a conversation: [lumeninsuranceconsulting@outlook.com](mailto:lumeninsuranceconsulting@outlook.com).

> **Status:** working prototype on synthetic data: guardrails, allocation engine, controls,
> review agent, human sign-off and the monthly GitHub Actions close, with documentation and
> a reproducible Q1-Q4 case study.

## Design principle

The allocation, the reconciliation and the variance analysis are deterministic code, kept strictly apart from the AI
agent. The agent *proposes* classifications for exceptions and drafts commentary, and a person approves every
reclassification before the close is locked.

## Quick start

```bash
pip install -e ".[dev]"            # add ,agent for the optional LLM mode
python -m lumen17.data_generator --year 2026 --seed 17 --out data/synthetic
python -m lumen17.pipeline --year 2026 --out output      # or --month 2026-09
python -m lumen17.agent_reviewer --pack output/2026-07   # writes output/2026-07/review/
# edit output/2026-07/review/decisions.json, then:
python -m lumen17.lock --pack output/2026-07             # writes output/2026-07/final/
pytest
```

A full year closes in about four seconds. Each month writes an Audit Pack to `output/<month>/`.

## Run in your browser

[**Open the notebooks**](https://fxcarttanneur.github.io/lumen-17-ifrs17-expenses/lab/index.html?path=01_monthly_close.ipynb): Python runs in the page (JupyterLite and
Pyodide), so there is nothing to install and no data leaves the browser. Four notebooks walk
through a monthly close on the synthetic insurer:

| Notebook | What it shows |
|---|---|
| `01_monthly_close` | guardrails (and a deliberately broken input), the four allocation stages, penny-exact reconciliation, the Audit Pack |
| `02_controls_and_variance` | a full year of closes, staleness and drift alerts, three-way A/E variance, a what-if on the keys |
| `03_forecast` | the rolling attributable maintenance unit-cost forecast and its inflation assumption |
| `04_review_agent_and_lock` | the review agent in offline mode, the controller's decisions and the lock |

The agent runs offline in the browser: the LLM mode needs an API key, which does not belong
in a public web page. The same notebooks are in [`notebooks/`](notebooks/) for a local
Jupyter (`pip install -e ".[notebooks]"`), and CI runs them on every push. The site is rebuilt
and published to GitHub Pages by `.github/workflows/jupyterlite.yml` on every push to `main`
(`lite/build.sh` builds it locally).

## Use it in Claude

The repository is also a plugin marketplace with one free skill. It lets Claude run the close on the synthetic insurer,
or on your own ledger, explain where each cost went, and take you through the sign-off. In Claude Code:

```text
/plugin marketplace add fxcarttanneur/lumen-17-ifrs17-expenses
/plugin install lumen-17@lumen
```

Or get it from [skills.sh](https://www.skills.sh/fxcarttanneur/lumen-17-ifrs17-expenses/ifrs17-expense-close), for Claude Code, Cursor, Codex and other agents:

```bash
npx skills add fxcarttanneur/lumen-17-ifrs17-expenses
```

In the Claude app, add the same repository under Customize, Plugins, Add, Add marketplace. See the
[plugin page](plugins/lumen-17/README.md) for what it does. It carries its own copy of the engine: after a change
to `lumen17/`, run `python scripts/sync_skill_engine.py`.

The marketplace holds a second plugin, [lumen-suite](plugins/lumen-suite/README.md). It runs the same close through a
local server that returns control results and totals to Claude, and no ledger lines.

## Make it your own

Your cost centres, currency, products, thresholds and review rules go into a data folder, and a mapping turns your
extracts into the input files. No code has to be changed: see [chapter 7](docs/07-make-it-your-own.md).

## The synthetic insurer

| Item | Setup |
|---|---|
| Products | Term Life, Endowment |
| Units of account | annual cohorts 2019-2026 x profitability group (Onerous, Remaining) |
| Currency | CHF, generated as integer cents |
| Ledger | ~1,500 postings a year across 12 cost centres, with free-text descriptions |

**Three-tier cost-centre taxonomy**

| Tier | Cost centres | Treatment |
|---|---|---|
| T1 pure attributable | Underwriting, Acquisition Commissions, Claims, Policy Administration | 100% fulfilment cash flows |
| T2 pure non-attributable | M&A and Group Strategy, Investor Relations, Group Branding | 100% P&L |
| T3 hybrid (support) | Facilities, HR | cascaded to departments by m² and FTE (Stage 1) |
| T3 hybrid (operational) | IT Cloud, Actuarial & Risk, Legal & Compliance | split by signed-off attribution keys (Stage 2) |

**Built-in scenario for the case study**

- Actuarial & Risk time study refreshed for Q3: attributable share moves from 60% to 64%.
- The Actuarial study used in H1 is more than 180 days old.
- Term Life new business runs about 12% below plan in Q2.
- About 7% of postings in hybrid centres have vague descriptions ("Misc", "Adjustment", blank).

## Input files (`data/synthetic/`)

| File | Contents |
|---|---|
| `gl_trial_balance.csv` | postings: id, date, GL account, cost centre, amount, description, vendor |
| `plan.csv` | expected expense per cost centre and month |
| `portfolio.csv` | policies in force and new business, plan and actual, per group of contracts |
| `support_drivers.csv` | Stage 1 drivers (m² for Facilities, FTE for HR) |
| `attribution_keys.csv` | Stage 2 keys for hybrid centres, with basis, study date, owner and sign-off |
| `manifest.json` | seed, parameters and SHA-256 of every file |

## Guardrails (`lumen17/schemas.py`)

The run is blocked, with every breach listed, if:

- a ledger amount is not an exact two-decimal figure, a posting id repeats, a posting
  falls outside its month, or a cost centre is unknown;
- an attribution key does not sum to exactly 1.00, has a share outside [0, 1], has no
  owner or sign-off timestamp, was signed off after its period, or is missing or
  duplicated for the month being closed;
- a Stage 1 driver sends cost back to a support centre that has already been cascaded.

All amounts and shares are parsed as `Decimal` from text, never through floats.

## How the engine works (`lumen17/allocator.py`)

| Stage | What happens |
|---|---|
| 0. Classify | T1 and T2 postings take their fixed bucket. A posting in a hybrid centre with a blank or vague description ("Misc", "Adjustment", a bare invoice number) goes to **P&L by default** and is listed in `exceptions.json`. |
| 1. Support cascade | Step-down: Facilities is spread over every other centre by m², then HR (including what it received) by FTE. |
| 2. Attribution split | IT Cloud, Actuarial & Risk and Legal are split into attributable acquisition costs, attributable maintenance costs and non-attributable costs using the key live that month. |
| 3. Unit of account | Attributable acquisition costs go to the current cohort's groups by new business; attributable maintenance costs to every group by policies in force. |

Every split rounds to the cent with the largest-remainder method, so it returns exactly what
it was given. All arithmetic is `Decimal`; the Stage 1 matrix uses numpy with `dtype=object`.

## Controls and analysis (`lumen17/controls_and_forecast.py`)

- **Reconciliation:** allocated total = GL total, buckets = ledger, groups of contracts =
  attributable buckets, support cost fully cascaded. Any difference, even one cent, stops the run.
- **Staleness:** alert when a hybrid key's study is more than 180 days old at month end.
- **Drift:** alert when a hybrid key's attributable share rises by more than 3 points quarter on quarter.
- **Three-way A/E variance** per attributable bucket, with the plan run through the same engine:

  | Component | Formula |
  |---|---|
  | Volume | (actual volume - plan volume) x expected unit cost |
  | Allocation drift | actual GL with actual keys - actual GL with plan keys |
  | Unit cost | actual GL with plan keys - expected - volume |

  The three add up to actual minus expected exactly. Volume is new business for acquisition and
  policies in force for maintenance. Plan keys are the keys in force on 1 January.
- **Rolling forecast:** attributable maintenance costs per policy per month, based on the last three closed
  months and inflated quarterly (2% a year by default), four quarters ahead.

## Review agent and human sign-off (`lumen17/agent_reviewer.py`, `lumen17/lock.py`)

The agent reads the month's Audit Pack and writes `review/REVIEW.md` (executive summary,
alerts, variance tables, proposals), `proposals.json` and `decisions.json`. It **never
changes the books**: every decision starts as `pending`.

| Mode | When | How it proposes |
|---|---|---|
| offline (default, free) | no API key | 1) a mapping a controller already approved for the same centre, vendor and text; 2) the vendor's clearly described postings in the same centre, classified by transparent IFRS 17.B65/B66 keyword rules; 3) otherwise keep the P&L default |
| llm (optional) | `LUMEN17_LLM_API_KEY` set | the same evidence goes to a large language model (model set with `LUMEN17_MODEL`) with a JSON schema; invalid answers fall back to offline per posting, and the model cannot type a figure: it names one and code inserts it. `"no_ai": true` in `policy.json` blocks this mode |

The model API is pay-per-use, not free; a monthly review is a handful of short requests.

A controller sets each `decision` and `approved_by`. `lumen17.lock` refuses while anything
is pending, re-runs the whole close with the approved reclassifications (all controls
again, to the cent), writes `final/csm_input.csv` and `final/lock_manifest.json`, and adds
each decision to `governance/approved_mappings.csv` so the agent can reuse it. Only
postings caught by the fallback rule can be reclassified, and a locked month cannot be
locked again.

## Monthly schedule (`.github/workflows/`)

| Workflow | Trigger | What it does |
|---|---|---|
| `monthly_ifrs17_close.yml` | 06:00 UTC on the 3rd working day (cron on days 1-7 plus a guard), or by hand with a month | closes the previous month, runs the agent, uploads the Audit Pack, opens a pull request with `REVIEW.md` as its description |
| `review_gate.yml` | pull request touching `decisions.json` | fails until every posting has a decision and an approver |
| `lock_close.yml` | merge to `main` | locks the month and commits `final/` and the register |
| `tests.yml` | every push | runs the test suite |

To use it on your fork: allow Actions to create pull requests (Settings, Actions, General,
Workflow permissions), and optionally add a `LUMEN17_LLM_API_KEY` repository secret. If
`main` is protected, let the Actions bot push or change the lock step to open a pull request.

## Documentation

The documentation is published as a site on GitBook: **[https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-17](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-17)**.
New here? Start with [Getting started](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-17/getting-started), which takes you from nothing to
a locked monthly close, in the browser or locally. The same pages are in [`docs/`](docs/).

- [1. Executive summary](docs/01-executive-summary.md)
- [2. Allocation mathematics](docs/methodology.md), [3. Groups of contracts and exact rounding](docs/03-groups-and-rounding.md)
  and [4. Variance analysis and forecast](docs/04-variance-and-forecast.md): the maths behind every number
- [5. Close acceleration DAG](docs/operations.md): schedule, real data, Airflow / Dagster, measuring the manual baseline
- [6. AI governance and control gates](docs/06-ai-governance-controls.md)
- [Appendix A. Data schema](docs/appendix-a-data-schema.md), [Appendix B. Controls C1 to C11](docs/controls_and_audit.md)
  and [Appendix C. References](docs/appendix-c-references.md)
- [Case study results](docs/case_study/RESULTS.md): the Q1-Q4 2026 run used in the white paper
  (`python case_study/run_case_study.py`, needs `matplotlib`)
- [White paper](docs/paper/lumen17_white_paper.md): IFRS 17 paragraph references checked
  against the IFRS Foundation text

## Roadmap

1. ✅ Repository, synthetic data, input guardrails
2. ✅ Matrix step-down allocator, conservative fallback, penny-exact reconciliation,
   drift and staleness alerts, three-way A/E variance, rolling forecast
3. ✅ AI review agent (offline rules by default, LLM optional) and monthly GitHub Actions close
4. ✅ Methodology and audit documentation, Q1-Q4 case study and white paper
5. ✅ Notebooks that run in the browser (JupyterLite), published on GitHub Pages
6. ✅ Documentation site on GitBook

## Author

Francois-Xavier Cart-Tanneur, Independent Consultant ([@fxcarttanneur](https://github.com/fxcarttanneur)).
Questions and corrections are welcome through the [issue tracker](https://github.com/fxcarttanneur/lumen-17-ifrs17-expenses/issues).

## Licence

MIT
