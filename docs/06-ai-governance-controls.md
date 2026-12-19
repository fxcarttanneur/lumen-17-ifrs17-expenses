# 6. AI governance and control gates

Plain, repeatable code computes every figure in the close. The review agent sits at the edge: it reads a finished Audit
Pack and proposes how to classify the postings the engine could not place. This chapter sets out the gates that protect
the figures, what the agent may and may not do, and what a controller signs.

## 6.1 Deterministic core, probabilistic edge

Three boundaries hold in every mode:

1. **The agent reads a closed month.** It works from the Audit Pack, which exists only if every reconciliation balanced.
2. **The agent only writes proposals.** It cannot change an amount, a key or a bucket. Its output goes to `review/`.
3. **A person decides.** A proposal takes effect when a named controller sets it in `decisions.json` and the lock runs
   the whole close again (chapters 2 to 4).

## 6.2 The control gates

These gates run in the engine on every close (`controls_and_forecast`), after the input guardrails of `schemas.py`:

| Control | Rule | Outcome |
|---|---|---|
| Reconciliation, ledger | $$\sum \text{allocated} - \sum \text{GL} = 0.00$$ | run stops on any difference |
| Reconciliation, buckets | $$\sum_b Y^b = \sum\text{allocated}$$ | run stops |
| Reconciliation, groups | $$\sum_g Y_g^{b} = Y^{b}$$ for acq and mnt | run stops |
| Reconciliation, cascade | cost leaving the support layer $$=$$ support GL | run stops |
| Driver staleness | study date older than 180 days at month end | alert |
| Key drift | $$\Delta(\kappa^{\text{acq}}+\kappa^{\text{mnt}})>+0.03$$ quarter on quarter | alert |

There is no mode that releases figures with a failed reconciliation. An alert does not stop the run: it marks the month
`needs_review` and goes to the controller. [Appendix B](controls_and_audit.md) gives the full matrix, C1 to C11, with
the evidence for each control.

## 6.3 How a proposal is produced and checked

| Step | What happens |
|---|---|
| Register | an earlier decision for the same cost centre, vendor and description is looked up. If the description is vague, it is quoted as a precedent in the evidence, not relied on |
| Vendor history | the vendor's clearly described postings in the same cost centre are classified with keyword rules based on IFRS 17.B65 and B66. At least three must be found, and at least 60% of them must agree |
| Default | with too little evidence, the posting stays in profit or loss |
| Threshold | only a proposal with a confidence of at least 0.70 recommends a reclassification |

Only postings caught by rule 4 of [section 2.2](methodology.md) can be reclassified; `allocate_month` raises an error
otherwise. The agent therefore cannot reopen a Tier 1 or Tier 2 classification.

## 6.4 Engines and where they run

| Mode | When | Checks on the output |
|---|---|---|
| Offline (default) | no API key needed, and the same proposals every time for the same inputs | every proposal names its source and evidence |
| LLM (optional) | `--mode llm`, or when `PRISM17_LLM_API_KEY` is set; the model is set by `PRISM17_MODEL` | each proposal is checked against a schema, posting by posting; commentary is discarded if it quotes a figure of four or more digits that is not in the Audit Pack |

Anything the checks reject is replaced by the offline result, so the close never depends on a model being available.

## 6.5 Keeping decisions consistent

The lock writes each decision to `governance/approved_mappings.csv`. When the same case comes up again, the controller
sees the earlier decision, its month and its approver in the evidence. A vague text such as "Misc" does not show that two
postings are alike, so the precedent informs the decision and does not replace it.

## 6.6 What a controller signs

A month is ready to lock when its Audit Pack exists, which means that every reconciliation balanced, when the controller
has read the alerts, and when every exception in `decisions.json` has a decision and a named approver. The lock then
checks that the data are the ones reviewed, runs every control again and writes the final CSM input. A locked month
cannot be locked again.
