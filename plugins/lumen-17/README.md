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

## Try it

- "Run the January 2026 IFRS 17 expense close and explain the exceptions."
- "Why did posting 202601-ITC-005 go to P&L, and what does the review propose?"
- "What happens to September 2026 P&L if the IT Cloud key had 5 points more non-attributable, taken from maintenance?"

## What it runs and where data goes

The skill runs the bundled Python scripts where Claude runs code, and writes to a `lumen17-work` folder in the working
directory. It needs Python 3.11 or later with numpy and pandas; if they are missing, Claude may install them from PyPI.
The scripts make no network calls and need no API key. What Claude reads from the results is part of your conversation
with Claude.

## Privacy

The plugin collects no data and sends none to its author or to any other service. Its results stay in the
`lumen17-work` folder until you delete it. Your conversation with Claude is covered by Anthropic's own privacy terms.

## Help

- **"Missing package":** run `python -m pip install numpy pandas`, or let Claude do it.
- **"Already reviewed or locked":** a reviewed month is protected. Ask Claude to use a new work folder.
- **"input data differ":** an input file changed after the close. Close and review the month again in a new work folder.

For anything else, [open an issue](https://github.com/fxcarttanneur/lumen-17-ifrs17-expenses/issues).

## Licence

MIT
