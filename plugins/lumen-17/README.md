# Lumen-17 for Claude

Ask Claude to run a monthly IFRS 17 expense close for a synthetic life insurer, explain where each cost went and
why, and take you through the controller's sign-off. The plugin holds one skill, `ifrs17-expense-close`, and a copy of
the open-source [Lumen-17](https://github.com/fxcarttanneur/lumen-17-ifrs17-expenses) engine.

## What it does

- Generates the synthetic insurer: about 1,500 postings a year, 12 cost centres, Term Life and Endowment, in CHF.
- Splits expenses into attributable acquisition, attributable maintenance and non-attributable (IFRS 17.B65-B66),
  then allocates the attributable part to groups of contracts, reconciled to the cent.
- Reports stale or drifting allocation keys, a three-way actual versus expected variance and a unit-cost forecast.
- Proposes a treatment for unclear postings. You decide each one, and the month locks only after you do.

## What it does not do

It does not cover other insurers' ledgers. The cost centres, products and currency are those of the synthetic insurer.
It has been tested on synthetic data only, and it is not accounting, actuarial or audit advice.

## Install

In Claude Code:

```text
/plugin marketplace add fxcarttanneur/lumen-17-ifrs17-expenses
/plugin install lumen-17@lumen
```

In the Claude app: Customize, Plugins, Add, Add marketplace, then `fxcarttanneur/lumen-17-ifrs17-expenses`.
Code execution must be turned on.

Then ask, for example: "Run the January 2026 IFRS 17 expense close and explain the exceptions."

## What it runs and where data goes

The skill runs the bundled Python scripts where Claude runs code, and writes to a `lumen17-work` folder in the working
directory. It needs Python 3.11 or later with numpy and pandas; if they are missing, Claude may install them from PyPI.
The scripts make no network calls and need no API key. What Claude reads from the results is part of your conversation
with Claude.

## Licence

MIT
