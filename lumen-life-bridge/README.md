# Welcome to Lumen-Life-Bridge

Lumen-Life-Bridge closes one Swiss life book on two bases in one run, Swiss statutory and IFRS 17, and explains the difference in equity and in profit, driver by driver, to the cent.

* It reads the IFRS 17 figures of 17 groups of contracts from [Lumen-AoM](https://github.com/fxcarttanneur/lumen-aom) and rolls a Swiss statutory reserve forward for the same groups and the same cash flows.
* Six drivers explain the gap: prudence margins, risk adjustment, acquisition costs, the contractual service margin (CSM), the asset basis and deferred tax. There is no balancing item.
* Ten controls decide whether a quarter can be signed off. A commentary engine proposes the CFO's text and refuses any figure that is not in the books.

Over the synthetic year 2026, IFRS 17 profit is CHF 17.03m and statutory profit CHF 9.84m. The [executive case study](results-and-paper/case_study.md) explains the difference for management. The [executive summary](reference/01-executive-summary.md) gives the method on one page, and the [white paper](results-and-paper/white-paper.md) gives it in full.

## The Lumen series

Each project is a separate case study on synthetic data, and none needs another to run.

| Project                                                                   | Business                                | Question it answers                                                               |
| ------------------------------------------------------------------------- | --------------------------------------- | --------------------------------------------------------------------------------- |
| [Lumen-17](https://github.com/fxcarttanneur/lumen-17-ifrs17-expenses)     | Life                                    | which costs are directly attributable, and how they reach each group of contracts |
| [Lumen-CSM](https://github.com/fxcarttanneur/lumen-csm-ifrs17-reconciler) | Life                                    | whether the CSM ties out to the subledger, to the cent                            |
| [Lumen-AoM](https://github.com/fxcarttanneur/lumen-aom)                   | Life                                    | why the BEL, RA and CSM moved, step by step                                       |
| **Lumen-Life-Bridge** (this site)                                         | Life                                    | why IFRS 17 equity and profit differ from the Swiss statutory ones                |
| [Lumen-PC-Bridge](https://github.com/fxcarttanneur/lumen-pc-bridge)       | Property & Casualty, gross              | why the gross IFRS 17 Combined Ratio differs from the Local GAAP one              |
| [Lumen-RI](https://github.com/fxcarttanneur/lumen-ri)                     | Property & Casualty, net of reinsurance | why the net Combined Ratios differ once reinsurance is taken into account         |

[Lumen Suite](https://github.com/fxcarttanneur/lumen-suite) runs the series in one close.

## About

Author: Francois-Xavier Cart-Tanneur, Independent Consultant ([@fxcarttanneur](https://github.com/fxcarttanneur)). Released under the MIT licence. All data in this documentation is synthetic.
