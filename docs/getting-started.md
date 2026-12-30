# Getting started

This page takes you from nothing to a locked monthly close on the synthetic insurer. Pick
the browser route to look around without installing anything, or the local route to run the
full pipeline, the tests and the scheduled workflows, or the skill to let an AI agent run the
close with you.

## Option 1: run it in your browser

[**Open the notebooks**](https://fxcarttanneur.github.io/lumen-17-ifrs17-expenses/lab/index.html?path=01_monthly_close.ipynb).
Python runs inside the page (JupyterLite and Pyodide), so nothing is installed and no data
leaves your browser. Work through the four notebooks in order:

| Notebook | What it shows |
|---|---|
| `01_monthly_close` | guardrails (and a deliberately broken input), the four allocation stages, penny-exact reconciliation, the Audit Pack |
| `02_controls_and_variance` | a full year of closes, staleness and drift alerts, three-way A/E variance, a what-if on the keys |
| `03_forecast` | the rolling attributable maintenance unit-cost forecast and its inflation assumption |
| `04_review_agent_and_lock` | the review agent in offline mode, the controller's decisions and the lock |

The agent runs in offline mode in the browser, because the LLM mode needs an API key,
which does not belong in a public web page.

## Option 2: run it locally

You need Python 3.11 or later and git.

```bash
git clone https://github.com/fxcarttanneur/lumen-17-ifrs17-expenses.git
cd lumen-17-ifrs17-expenses
pip install -e ".[dev]"            # add ,agent for the optional LLM mode
```

### 1. Generate the synthetic insurer

```bash
python -m lumen17.data_generator --year 2026 --seed 17 --out data/synthetic
```

This writes the ledger, plan, portfolio, Stage 1 drivers and attribution keys to
`data/synthetic/`, with the set-up of the insurer (`policy.json`, `cost_centers.csv`) and a `manifest.json` holding the seed and a SHA-256 of every file.

### 2. Close a month (or the whole year)

```bash
python -m lumen17.pipeline --year 2026 --out output      # or --month 2026-09
```

A full year closes in about four seconds. Each month writes an **Audit Pack** to
`output/<month>/`: the allocation, the reconciliation checks, the alerts, the variance
analysis and `exceptions.json`, the postings the engine could not classify and sent to P&L
by default. If an input breaks a guardrail, the run stops and lists every breach.

### 3. Let the agent review the month

```bash
python -m lumen17.agent_reviewer --pack output/2026-07
```

The agent writes `output/2026-07/review/`: `REVIEW.md` (summary, alerts, variance tables,
proposals), `proposals.json` and `decisions.json`. It never changes the books: every
decision starts as `pending`. Without an API key it uses transparent offline rules; with
`LUMEN17_LLM_API_KEY` set it asks the language model, and falls back to the offline rules for any invalid
answer. `"no_ai": true` in `policy.json` rules that out ([6.7](06-ai-governance-controls.md)).

### 4. Approve and lock

Open `output/2026-07/review/decisions.json`, set each `decision` and `approved_by`, then:

```bash
python -m lumen17.lock --pack output/2026-07
```

The lock refuses while anything is pending, re-runs the close with the approved
reclassifications and every control, and writes `final/csm_input.csv` and
`final/lock_manifest.json`. Approved mappings go to `governance/approved_mappings.csv`, so
the agent can reuse them next month.

### 5. Run the tests

```bash
pytest
```

## Option 3: use the free skill

With the skill, Claude or another AI agent runs the close for you, explains the results and asks you to decide on each unclear posting.
It works on the synthetic insurer or on your own ledger. Get it from [skills.sh](https://www.skills.sh/fxcarttanneur/lumen-17-ifrs17-expenses/ifrs17-expense-close) with [Node.js](https://nodejs.org):

```bash
npx skills add fxcarttanneur/lumen-17-ifrs17-expenses
```

In the Claude app, use Customize, Plugins, Add, Add marketplace, then `fxcarttanneur/lumen-17-ifrs17-expenses`. Code execution must be
turned on. Then ask: "Run the January 2026 IFRS 17 expense close and explain the exceptions."

The skill needs Python 3.11 or later. What the agent reads from your ledger becomes part of your conversation with its AI provider, so
check your company's rules first.

## Close your own ledger

You fill in a data folder and leave the code alone. [Make it your own](07-make-it-your-own.md) explains how.

## Run the monthly close on GitHub Actions

Fork the repository, then allow Actions to create pull requests (Settings, Actions, General,
Workflow permissions) and, optionally, add a `LUMEN17_LLM_API_KEY` repository secret. On the
third working day of each month the close runs, the agent reviews it, and a pull request
opens with `REVIEW.md` as its description. A controller fills in `decisions.json` in that
pull request; merging it locks the month. See [chapter 5](operations.md) for the full
timeline and for plugging in real ledger data.

## Next steps

* [Executive summary](01-executive-summary.md): the problem, the approach and the results
* [Allocation mathematics](methodology.md): the allocation stages in formulas
* [Appendix B](controls_and_audit.md): the control matrix and the audit trail
* [Case study results](case_study/RESULTS.md): what the synthetic Q1-Q4 2026 run produced
* Found a problem or have a question? [Open an issue](https://github.com/fxcarttanneur/lumen-17-ifrs17-expenses/issues).
