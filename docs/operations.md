# 5. Close acceleration: the monthly close as a DAG

The monthly close runs as a fixed chain of steps. Each step uses only the outputs of the steps before it, and the chain
stops at the first control that fails. This chapter shows the chain, when it runs, what people still do, and how to
connect it to real data or to another scheduler.

## 5.1 The pipeline DAG

```text
 five input CSV files
          |
          v
 validate_inputs              schemas.py: every breach is listed and the run is blocked
          |
          v
 run_ae                       controls_and_forecast.py, for each month closed so far this year
   A     actual ledger, actual keys      (stages 0 to 3, the allocation that is booked)
   A_pk  actual ledger, plan keys
   E     plan amounts, plan keys
          |
          v
 reconcile                    five checks to the cent; any difference stops the run
 staleness_alerts, drift_alerts
          |
          v
 rolling_forecast             attributable maintenance unit cost, four quarters ahead
          |
          v
 Audit Pack                   output/<month>/, with a SHA-256 of every file
          |
          v
 agent_reviewer               review/: proposals, decision form, REVIEW.md
          |
          v
 controller                   decides each exception and signs
          |
          v
 lock                         runs the chain again with the decisions, writes final/
```

The first five steps are `lumen17.pipeline.close_month`. The Audit Pack is written only when every reconciliation
balances, so nobody reviews figures from a ledger that does not.

## 5.2 Monthly timeline

| When | What | Who |
|---|---|---|
| WD3 06:00 UTC | `monthly_ifrs17_close.yml`: close previous month, review agent, pull request | GitHub Actions |
| WD3 to WD4 | read `REVIEW.md`, decide each exception in `decisions.json`, merge | controller |
| on merge | `lock_close.yml`: re-run with decisions, commit `final/` and the register | GitHub Actions |
| after lock | actuarial model reads `final/csm_input.csv` and the unit-cost forecast | actuarial |

A run can also be started by hand (Actions, monthly-ifrs17-close, Run workflow, month).
The close refuses to run for a month that already has a pack in `closes/` or an open
`close/<month>` branch, so a reviewed or locked month is never overwritten.

## 5.3 What runs where

| Command or workflow | Purpose |
|---|---|
| `python -m lumen17.data_generator` | write the synthetic inputs and their manifest |
| `python -m lumen17.pipeline` | close a month, or a year, and write the Audit Pack |
| `python -m lumen17.agent_reviewer` | draft the review and the decision form |
| `python -m lumen17.lock` | apply the decisions, run the close again and lock the month |
| `monthly_ifrs17_close.yml` | scheduled close, review and pull request |
| `review_gate.yml` | checks that every exception has a decision and that an approver is named |
| `lock_close.yml` | locks the month after the merge |
| `tests.yml` | runs the test suite |

## 5.4 Repository settings for the review gate

- Do not make `decisions-complete` a required status check on all of `main`: the gate runs
  only on pull requests that change a `decisions.json`, so other pull requests would wait
  for it forever, and `lock_close.yml` pushes the lock commit to `main` directly. A merge
  with pending decisions is still caught: the lock refuses it and the run fails.
- Add a secret `LUMEN17_PR_TOKEN` (fine-grained token or GitHub App token with contents and
  pull-requests write). A pull request opened with the default `GITHUB_TOKEN` does not start
  other workflows, so without it the gate only runs once a person pushes to the branch.
  The close pull request is opened as a draft either way.
- The lock step checks that the input files and the set-up are byte for byte those of the reviewed
  pack, so add the next month's data only after the lock. It also checks that every exception has a decision and that no other posting does.

## 5.5 Connecting real data

Point `--data` at your own folder. [Chapter 7](07-make-it-your-own.md) shows how to fill it: your cost centres and
settings, and a mapping that turns your extracts into the input files. The code stays as it is. Keep real data out of a public repository: point the workflow at a
private data source instead of committing files.

## 5.6 Enterprise schedulers

The pipeline is four commands, so any scheduler can run it:

```text
python -m lumen17.pipeline --data <dir> --month <YYYY-MM> --out <dir>
python -m lumen17.agent_reviewer --pack <dir>/<YYYY-MM> --data <dir>
# human decision
python -m lumen17.lock --pack <dir>/<YYYY-MM> --data <dir>
```

- **Airflow:** one DAG on a daily schedule for days 1-7 (no `TimeDeltaSensor` needed) and a `ShortCircuitOperator`
  calling `calendar_utils` with `--nth-working-day` and `--data`; `BashOperator` tasks for close and review; an
  `ExternalTaskSensor` or a deferrable sensor on `decisions.json` before the lock task.
- **Dagster:** assets `audit_pack` -> `review` -> `locked_close`, a schedule with the same guard, and an asset check
  that wraps `lock --check`.

## 5.7 Measuring the manual baseline

The white paper compares the pipeline with the current process using measured figures
only. To measure the manual process, log one or more real closes:

| Step | Elapsed time | Person-hours | Rework loops | Errors found later |
|---|---|---|---|---|
| Extract trial balance | | | | |
| Map GL to IFRS 17 buckets | | | | |
| Allocate support and hybrid centres | | | | |
| Reconcile | | | | |
| Investigate unclear postings | | | | |
| A/E analysis and commentary | | | | |
| Review and sign-off | | | | |

Compare like with like: machine time of the pipeline plus the controller's review time
(measured on the same months) against the logged manual time.

## 5.8 What stays with people

The pipeline does the arithmetic and checks it. People still own the attribution keys and the studies behind them, the
choice of support drivers, the alert thresholds, and the decision on every unclear posting.
