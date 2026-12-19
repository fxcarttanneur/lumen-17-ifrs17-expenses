# 1. Executive summary

## 1.1 The problem: the grey area

IFRS 17 sorts a life insurer's expenses into two kinds. Costs directly attributable to fulfilling insurance contracts
enter the fulfilment cash flows and affect the Contractual Service Margin (CSM). Other costs go straight to profit or
loss (IFRS 17.B65 and B66). Many cost centres are easy to place. IT, Actuarial, Legal, HR and Facilities are not,
because they serve both policies and corporate activity.

The split is often made every month in linked spreadsheets. That causes three problems: formulas and overrides are hard
to evidence, the keys behind the split can be years old with no sign-off, and nobody can tell a real cost overrun from a
change of key.

## 1.2 The approach: allocate, prove, then review

Prism-17 runs the split as code, in four stages, and checks it before anyone reads it:

```text
Ledger postings -> Stage 0 classify -> Stage 1 support cascade -> Stage 2 attribution keys -> Stage 3 groups of contracts
                                                                                                        |
         locked CSM input <- controller's decision <- review agent's proposals <- controls and Audit Pack
```

An auditor can rely on the output for three reasons:

* **Every split is exact.** Amounts are decimals, never floats, and each split returns the cent total it was given
  (chapter 3).
* **Unclear costs are not capitalised.** A vague posting in a hybrid cost centre goes to profit or loss until a named
  controller decides otherwise (chapters 2 and 6).
* **The same inputs give the same outputs.** Inputs and outputs are hashed, and a rerun gives the same figures.

## 1.3 What the synthetic 2026 year shows

The case study closes twelve months of a synthetic life insurer with term life and endowment business:

| Measure | Result for 2026 |
|---|---:|
| Postings | 1,521 |
| Ledger total | CHF 71,731,578 |
| Reconciliation checks, all with a difference of CHF 0.00 | 120 |
| Unclear postings sent to profit or loss for review | 30 (CHF 1,103,069) |
| Of which reclassified after review | 7 (CHF 193,053) |
| Cost with no stated purpose that would have been attributable without the default | CHF 726,091 |
| Maintenance cost explained by a change of key in Q3 and Q4 | CHF 189,356 |

The last line is what the three-way variance adds. A four-point change in the Actuarial key would otherwise look like
an overrun. The [case study results](case_study/RESULTS.md) give every month, and the
[white paper](paper/prism17_white_paper.md) discusses them.

## 1.4 Scope and limits

* **Life expenses only.** Prism-17 decides which costs are attributable and to which groups they go. It does not
  measure the CSM, which is the subject of
  [Prism-CSM](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/prism-csm).
* **Keys are inputs.** The engine checks that a key is signed off, current and complete. It does not judge whether the
  study behind it is right.
* **Synthetic data.** The figures show how the method works and are not market benchmarks.
* **No measured comparison with a manual close.** Section 5.7 gives a protocol to measure one.
