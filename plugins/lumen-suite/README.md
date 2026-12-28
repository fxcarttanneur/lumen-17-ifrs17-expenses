# Lumen Suite for Claude

Ask Claude to run a monthly IFRS 17 expense close on your computer and tell you what needs review. The plugin holds one
local MCP server, `lumen`, with the open-source [Lumen Suite](https://github.com/fxcarttanneur/lumen-suite) and
[Lumen-17](https://github.com/fxcarttanneur/lumen-17-ifrs17-expenses) as readable Python source.

Lumen is a prototype, tested on synthetic data only. It has not been run on a real insurer's ledger. It is not accounting,
actuarial or audit advice.

## What it does

| Tool | What it does | Writes files |
|---|---|---|
| `lumen_status` | Shows the version, the modules and the open folder | no |
| `lumen_run_demo` | Closes twelve months of a synthetic insurer | yes, in a `lumen-demo` folder |
| `lumen_run_close` | Closes one period from your data folder, which is only read | yes, in the output folder you name |
| `lumen_read_controls` | Reads the status, failures, alerts and totals of a finished close | no |

A close splits expenses into attributable and non-attributable cost (IFRS 17.B65-B66), allocates the attributable part to
groups of contracts and reconciles every step to the cent. There is also a prompt, `draft_close_commentary`, which drafts a
commentary for the CFO from the control results.

## What you need

- Claude Code, or Cowork running on your computer. The server does not run in a chat on claude.ai.
- [uv](https://docs.astral.sh/uv/getting-started/installation/), which gets Python 3.11 or later if you do not have it.

In Claude Desktop you can also install the server [from one file](https://github.com/fxcarttanneur/lumen-suite/blob/main/docs/mcp-setup.md),
without uv.

## Install

```text
/plugin install lumen-suite --marketplace fxcarttanneur/lumen-17-ifrs17-expenses
```

Claude Code asks for one folder when you enable the plugin. Lumen opens nothing outside it. The default is `Lumen` in your
home folder.

The first start downloads numpy, pandas, mcp and the packages they need from PyPI, at the exact versions and hashes in
`server/uv.lock`. If the server is not ready in time, open `/mcp` and reconnect.

## Try it

- "Use Lumen to run the life-expenses demo in my Lumen folder, and tell me what needs review."
- "Read the controls of the close in my results folder, failures first."
- "Close July 2026 from the data folder in my Lumen folder, and draft a commentary for the CFO."

The demo returns `needs_review`. That is intended: the synthetic ledger holds vague postings and out-of-date studies.

To close your own ledger, prepare a data folder as described in chapter 7 of the
[Lumen-17 documentation](https://fx-cart-tanneur.gitbook.io/fx-cart-tanneur-docs/lumen-17).

## Where data goes

The calculation runs on your computer, and the server opens no network connection once its packages are installed. Claude
reads what the tools return, so the status, control results, totals and file paths are sent to Anthropic under your own
agreement. The tools do not return ledger lines, posting descriptions or vendor names. If Claude has other tools that open
files, Lumen does not control those. Check your company's rules before you use real figures.

The plugin collects no data and sends none to its author. Results stay in your folder until you delete them.

**The [Lumen-17 plugin](../lumen-17) is separate.** It guides you through every posting and the sign-off, and works in a
chat on claude.ai too. Claude reads more of the close there: posting ids, amounts and cost centres.

## Help

[Open an issue](https://github.com/fxcarttanneur/lumen-17-ifrs17-expenses/issues), without any ledger data, or write to
[lumeninsuranceconsulting@outlook.com](mailto:lumeninsuranceconsulting@outlook.com).

## Licence

MIT
