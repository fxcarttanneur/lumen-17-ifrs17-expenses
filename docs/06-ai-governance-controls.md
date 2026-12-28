# 6. AI governance and control gates

Ordinary code computes every figure in the close. The review agent reads a finished Audit Pack and proposes how to
classify the postings the engine could not place. This chapter sets out the gates that protect the figures, what the
agent may and may not do, and what a controller signs.

## 6.1 What the code does and what the agent may do

These rules hold in every mode:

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

Figures with a failed reconciliation cannot be released. An alert does not stop the run: it marks the month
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
| LLM (optional) | `--mode llm`, or when `LUMEN17_LLM_API_KEY` is set; the model is set by `LUMEN17_MODEL` | each proposal is checked against a schema, posting by posting; the model cannot type a figure: it names one by its key and code inserts it. A reason or commentary with a digit, a spelled-out number or an unknown key is refused and listed in `review/agent_run.json` |

Anything the checks reject is replaced by the offline result, so the close never depends on a model being available.
The model gives its confidence as high, medium or low, which count as 0.85, 0.60 and 0.30.

The checks cannot tell whether the model named the right figure or the right paragraph of the standard, so a person still
has to read every text.

## 6.5 Keeping decisions consistent

The lock writes each decision to `governance/approved_mappings.csv`. When the same case comes up again, the controller
sees the earlier decision, its month and its approver in the evidence. A vague text such as "Misc" does not show that two
postings are alike, so the precedent informs the decision and does not replace it.

## 6.6 What a controller signs

A month is ready to lock when its Audit Pack exists, which means that every reconciliation balanced, when the controller
has read the alerts, and when every exception in `decisions.json` has a decision and a named approver. The lock then
checks that the data are the ones reviewed, runs every control again and writes the final CSM input. A locked month
cannot be locked again.

## 6.7 Strict mode: no AI at all

Set `"no_ai": true` in `policy.json`, or `LUMEN_NO_AI=1` in the environment. Either is enough, and no option overrules it.

* A request for a language model stops with an error before anything is sent. Without the setting, an API key alone still switches the model on; in strict mode it does not.
* The commands also stop when an AI assistant starts them. Claude Code and the Claude skill are recognised; set `LUMEN_ASSISTANT=1` for any other tool that starts them.
* `run_manifest.json` and `review/agent_run.json` records the setting.

Strict mode cannot recognise every assistant, and it cannot stop a person from opening a result in one. That needs the insurer's own rules on its machines.

## 6.8 Evidence pack for the insurer's AI governance

```bash
python -m pytest --junitxml junit.xml
python -m lumen17.evidence --pack output/2026-07 --tests junit.xml
```

This writes two files to `evidence/`. `evidence_pack.md` gives the purpose and limits, what AI does and what is sent, the controls of that close, the test results, the AI model on record, the approval and the hash of each file. A table then goes through the seven areas of FINMA Guidance 08/2024: what the pack shows, and what the insurer still has to provide. `ai_inventory_entry.json` is a draft entry for the insurer's AI inventory. Its owner, risk class, outsourcing assessment and other judgements are left empty for the insurer.

Whatever is not on record is reported as missing. The pack is not a certificate, and no independent party has reviewed the module. The standing text is in `evidence_facts.py`.
