---
name: ifrs17-expense-close
description: Runs and explains a monthly IFRS 17 expense close for a built-in synthetic life insurer, covering directly attributable versus non-attributable costs (B65-B66), overhead allocation to groups of contracts, reconciliation, expense variance, review of unclear postings and controller sign-off. Use when someone wants to see, learn, demonstrate or test an IFRS 17 expense attribution or allocation process, asks about Lumen-17, or wants to trace why a cost in the demo reached the CSM or P&L. Does not process other insurers' ledgers.
license: MIT
compatibility: Needs code execution with Python 3.11 or later, numpy and pandas.
---

# IFRS 17 expense close (Lumen-17)

The bundled engine does all the arithmetic. Your part is to run it, explain the results, and bring the unclear postings
to the person for a decision. Take every figure from the output files instead of computing or estimating it, because the
point of the process is that each number can be traced.

## Scope

The engine works on a synthetic insurer with 12 fixed cost centres, two products (Term Life and Endowment) and CHF.
It does not cover other insurers' ledgers yet. If someone offers their own ledger, tell them so before they share it.
Do not rename their cost centres or currency to get past the input checks: the output would look like a valid close but
rest on someone else's cost structure. You can still explain the method, or run the demo.

Tell the person that the data is synthetic whenever you present results. This is not accounting, actuarial or audit
advice.

## Run a close

`scripts/lumen.py` is in the same folder as this file. Call it by its full path, from the person's working directory.
Files go to `./lumen17-work` unless you pass `--work <folder>`.

```bash
python <skill folder>/scripts/lumen.py data              # synthetic inputs for 2026
python <skill folder>/scripts/lumen.py close 2026-01     # one month, or "close 2026" for all twelve
python <skill folder>/scripts/lumen.py review 2026-01    # proposals for the unclear postings
```

If the person names no month, use 2026-01: it has an alert, and proposals both to reclassify and to keep the default. If
numpy or pandas is missing, the script prints the install command.

A run that stops is a result, not an obstacle. Input breaches and reconciliation failures are controls doing their job,
so report what was found and do not edit the inputs to make the message go away.

## Present the result

Read `output/<month>/run_manifest.json`, `controls.json` and `review/REVIEW.md` in the work folder. Give, in this order:

1. The ledger total, and how much went to attributable acquisition, attributable maintenance and P&L.
2. Whether every reconciliation passed, and any alert with what it means.
3. Each unclear posting: id, cost centre, amount, description, the proposal, its confidence and the reason.
4. What the person needs to decide.

For any other question, such as one posting's path, the variance or the forecast, read
[references/files.md](references/files.md) to find the right file. For how the allocation works and why, read
[references/method.md](references/method.md).

## Sign-off

The decisions belong to the person, because the sign-off is the control that separates a proposal from a booked cost.
Ask for a decision on each posting and for the approver's name. Accepting all the proposals in one answer is fine if
they say so. Do not fill in a decision or a name they have not given, even in a demo; offer to stop at the review.

Write their answers into `output/<month>/review/decisions.json`: the `decision` of each posting and `approved_by`.
Valid decisions:

| Value | Meaning |
|---|---|
| `non_attributable` | keep the P&L default |
| `attributable_acquisition` | acquisition cash flows |
| `attributable_maintenance` | policy administration and maintenance |
| `apply_key` | split with the cost centre's signed-off key |

Then:

```bash
python <skill folder>/scripts/lumen.py check 2026-01
python <skill folder>/scripts/lumen.py lock 2026-01
```

The lock runs the whole close again with the decisions. Report the change from the first run to
`final/run_manifest.json`, and point to `final/csm_input.csv`, the file a CSM calculation would read. A locked month
cannot be locked again.

## What-if questions

To test another allocation key, copy the data folder, change the copy, and close it in a separate work folder with
`--data <copy> --work <new folder>`, so the original run stays intact. The three shares of a key must still sum to
exactly 1.00. Compare the two `run_manifest.json` files, and label the second run as a what-if.
