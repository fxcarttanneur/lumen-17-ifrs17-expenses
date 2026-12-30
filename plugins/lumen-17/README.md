# Lumen-17 for Claude

Ask Claude to run a monthly IFRS 17 expense close, for a synthetic life insurer or for your own ledger, explain where each cost went and
why, and take you through the controller's sign-off. The plugin holds one skill, `ifrs17-expense-close`, and a copy of
the open-source [Lumen-17](https://github.com/fxcarttanneur/lumen-17-ifrs17-expenses) engine.

## What it does

- Generates the synthetic insurer: about 1,500 postings a year, 12 cost centres, Term Life and Endowment, in CHF.
- Splits expenses into attributable acquisition costs, attributable maintenance costs and non-attributable costs (IFRS 17.B65-B66),
  then allocates the attributable part to groups of contracts, reconciled to the cent.
- Reports stale or drifting allocation keys, a three-way actual versus expected variance and a unit-cost forecast.
- Proposes a treatment for unclear postings. You decide each one, and the month locks only after you do.

## Make it your own

Ask Claude to set the skill up for your company. It asks for your cost centres, products, currency and thresholds, looks at
your extracts and proposes how to read them, and takes your wishes for language and wording. All of it is kept in your data
folder, so an update of the plugin does not touch it. No code has to be changed.

Your ledger becomes part of your conversation with Claude where Claude reads it, so check your company's rules first.

## Where you can run it

- **With Claude,** in Claude Code or in the Claude app with code execution turned on.
- **With another agent** that supports skills and can run Python.
- **Without any AI:** the same commands run in a terminal, a script or a scheduler on your own systems. The scripts make no
  network calls, so your ledger stays on your machine.

The code is open source under the MIT licence, so your IT team can read it, host it and change it. It reads CSV extracts and
writes files; it does not connect to your ledger system or post to it.

## What it does not do

It has been tested on synthetic data only, so compare the first months on your own ledger with what you have reported. It
runs in one currency and by calendar month. It is not accounting, actuarial or audit advice.

## Install

In Claude Code:

```text
/plugin marketplace add fxcarttanneur/lumen-17-ifrs17-expenses
/plugin install lumen-17@lumen
```

In the Claude app: Customize, Plugins, Add, Add marketplace, then `fxcarttanneur/lumen-17-ifrs17-expenses`.
Code execution must be turned on.

With the [skills](https://www.skills.sh) command line, for Claude Code, Cursor, Codex and other agents:

```text
npx skills add fxcarttanneur/lumen-17-ifrs17-expenses
```

## Try it

- "Run the January 2026 IFRS 17 expense close and explain the exceptions."
- "Why did posting 202601-ITC-005 go to P&L, and what does the review propose?"
- "Set the expense close up for my company. My ledger extract is in this folder."
- "What happens to September 2026 P&L if the IT Cloud key had 5 points more non-attributable costs, taken from attributable maintenance costs?"

## What it runs and where data goes

The skill runs the bundled Python scripts where Claude runs code, and writes to a `lumen17-work` folder in the working
directory. It needs Python 3.11 or later with numpy and pandas; if they are missing, Claude may install them from PyPI.
The scripts make no network calls and need no API key. Only the scripts read the descriptions and vendor names in your ledger.
Claude is told not to open them; you can, in `REVIEW_WITH_TEXTS.md`, which shows them next to each proposal. What Claude
reads from the results is part of your conversation with Claude.

## Privacy

The plugin collects no data and sends none to its author or to any other service. Its results stay in the
`lumen17-work` folder until you delete it. Your conversation with Claude is covered by Anthropic's own privacy terms.

## Help

- **"Missing package":** run `python -m pip install numpy pandas`, or let Claude do it.
- **Codex on Windows says Python is missing:** its sandbox does not see a Python from the Microsoft Store. Ask Codex to use
  the Python that comes with the Codex app, in `.cache\codex-runtimes` in your user folder. It has numpy and pandas.
- **"Already reviewed or locked":** a reviewed month is protected. Ask Claude to use a new work folder.
- **"input data differ":** an input file changed after the close. Close and review the month again in a new work folder.

For anything else, [open an issue](https://github.com/fxcarttanneur/lumen-17-ifrs17-expenses/issues).

## The rest of the Lumen series

Lumen-17 is free and works on its own. Separate commercial modules cover the next steps of a life insurer's close,
adapted to each insurer:

| Module | Question it answers |
|---|---|
| [Lumen-CSM](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-csm) | does the CSM roll-forward tie out to the subledger, to the cent? |
| [Lumen-AoM](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-aom) | why did the BEL, risk adjustment and CSM move over the quarter? |
| [Lumen-Life-Bridge](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-life-bridge) | why do IFRS 17 equity and profit differ from the Swiss statutory ones? |

The [documentation](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/) is public and lists the other modules, for property and casualty, reinsurance and group
reporting.

Every insurer's systems and accounting policies differ, so it starts with a conversation. Write to
[lumeninsuranceconsulting@outlook.com](mailto:lumeninsuranceconsulting@outlook.com) and say what your close looks like today,
without any ledger data.

## Licence

MIT
