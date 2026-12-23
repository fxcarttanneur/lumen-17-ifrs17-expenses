# 5. Connected modules

## What comes from where

| Module | What Lumen-ALM uses | Check against a live run |
| --- | --- | --- |
| [Lumen-CSM](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-csm) | closing CSM of each life group | every group, to the cent |
| [Lumen-AoM](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-aom) | life cash flows, CSM, service and finance result | five figures for each group, to the cent |
| [Lumen-PAA](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-paa) | non-life liabilities and finance result | service result and finance result in P&L and OCI, to the cent |
| [Lumen-RI](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-ri) | reinsurance held | service and finance result of each line, to the cent |
| [Lumen-Pulse](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-pulse) | flash estimate of the insurance service result | the summary of the live run is used |

## One run for the whole chain

In Lumen Suite Pro, `lumen run all` runs the modules one after the other, with Lumen-ALM last. The `lumen_alm.connect` step then reads their output folders and compares them with the figures in the package.

* If everything agrees, the pack names each module as a live run and stores the SHA-256 of the file it was compared with.
* If one figure differs, the run stops and nothing is changed.
* If a module was not run, the stored copy is used and the pack says so.

Lumen-CSM has no groups issued in 2026, so the figures for those new groups come from Lumen-AoM alone.

## Group result

<!-- BEGIN GENERATED: group -->
| CHF million | 2026Q1 | 2026Q2 | 2026Q3 | 2026Q4 |
| :-- | --: | --: | --: | --: |
| Insurance service result, Lumen-Pulse flash estimate | 7.98 | 35.61 | 11.40 | 12.60 |
| Net financial result, Lumen-ALM | 4.62 | 12.35 | 3.65 | -1.66 |
| **Group result before other expenses and tax** | 12.60 | 47.97 | 15.05 | 10.94 |
<!-- END GENERATED: group -->

Lumen-Pulse estimates the insurance service result and Lumen-ALM adds the net financial result, so the total is itself an estimate. Lumen-Pulse also has finance figures. They are shown next to those of Lumen-ALM for comparison and are not added again.

`lumen_alm_consolidation.json` has the same outer layout as the group summaries of Lumen-PAA and Lumen-Pulse, so a reporting tool can read all three.

## Why one rate path

The modules were built separately and use different interest rates for the same year:

<!-- BEGIN GENERATED: paths -->
| Change of the CHF curve, basis points | 2026Q1 | 2026Q2 | 2026Q3 | 2026Q4 | Year |
| :-- | --: | --: | --: | --: | --: |
| Lumen-AoM (life) | +5 | -40 | +5 | -10 | -40 |
| Lumen-PAA (non-life) | +6 | +6 | +4 | -60 | -44 |
| Lumen-RI (reinsurance held) | +2 | +5 | -9 | -76 | -78 |
| **Common path in Lumen-ALM** | +5 | -40 | +5 | -10 | -40 |
<!-- END GENERATED: paths -->

A gap between assets and liabilities is meaningless if the two sides are valued on different curves. Lumen-ALM therefore uses results of Lumen-PAA and Lumen-RI that were run again on one common path, which changes their finance results:

<!-- BEGIN GENERATED: one-path -->
| Finance result, P&L and OCI, CHF million | 2026Q1 | 2026Q2 | 2026Q3 | 2026Q4 |
| :-- | --: | --: | --: | --: |
| Non-life, gross, as published by the module | -0.11 | -0.17 | -0.29 | -3.07 |
| Non-life, gross, on the common path | -0.14 | -1.49 | -0.04 | -0.71 |
| Reinsurance held, as published by the module | 0.00 | 0.05 | 0.19 | 0.63 |
| Reinsurance held, on the common path | 0.00 | 0.14 | 0.05 | 0.16 |
<!-- END GENERATED: one-path -->

The published figures of the two modules remain valid for their own case studies. The service result of non-life business changes too, because discounting affects new claims and onerous groups. The group result above uses Lumen-Pulse, which works with the published paths. `module_reconciliation.csv` shows the three versions side by side.
