# Method

## Allocation

The stages are the same for every insurer. The centres named here are those of the demo; for a company, read them in its
`cost_centers.csv`.

| Stage | What happens |
|---|---|
| 0. Classify (demo centres) | Underwriting, Acquisition Commissions, Claims and Policy Administration are fully attributable. M&A and Group Strategy, Investor Relations and Group Branding go to P&L. In a hybrid centre, a posting with a blank or vague description goes to P&L by default and is listed as an exception. |
| 1. Support cascade | Facilities is spread over all other centres by square metres, then HR, including what it received, by full-time equivalents. |
| 2. Attribution split | IT Cloud, Actuarial & Risk and Legal & Compliance are split into attributable acquisition costs, attributable maintenance costs and non-attributable costs with the key in force that month. |
| 3. Groups of contracts | Attributable acquisition costs go to the current cohort's groups by new business, attributable maintenance costs to all groups by policies in force. |

Each split rounds to the cent with the largest-remainder method, so the parts always add up to the original amount.

## IFRS 17 basis

Costs directly attributable to fulfilling contracts enter the fulfilment cash flows (B65), including an allocation of
fixed and variable overheads (B65(l)). Costs that cannot be directly attributed to the portfolio of contracts are
expensed (B66(d)). Unclear costs default to P&L so that nothing is deferred without evidence. Check references against
the current text of the Standard before relying on them.

## Controls

- Reconciliation: any difference, even one cent, stops the run.
- Staleness: alert when the study behind a key is older at month end than the limit in `policy.json` (180 days in the demo).
- Drift: alert when a key's attributable share rises quarter on quarter by more than the limit in `policy.json` (3 points in the demo).

The limits are policy choices of the insurer, not requirements of the Standard.

## Variance (actual minus expected)

| Component | Formula |
|---|---|
| Volume | (actual volume - plan volume) x expected unit cost |
| Allocation drift | actual ledger with actual keys - actual ledger with plan keys |
| Unit cost | actual ledger with plan keys - expected - volume |

The three add up exactly. Allocation drift is a change in how cost is shared, not in what was spent, so keep it apart
from unit cost when you explain performance.

## Review proposals

The rules use the vendor's clearly described postings in the same centre and earlier approved decisions. With too little
evidence they keep the P&L default. Confidence reflects how consistent that evidence is; it is not a probability that the
accounting is right.

## Built into the synthetic year (demo only)

- The Actuarial & Risk key changes in Q3 2026: its attributable share moves from 60% to 64%, which triggers the drift alert.
- The Actuarial study used in the first half is more than 180 days old.
- Term Life new business runs about 12% below plan in Q2.

## Not modelled

The asset for insurance acquisition cash flows (28A-28F, B35A-B35D), the premium allocation approach, and a driver-based
expense forecast.
