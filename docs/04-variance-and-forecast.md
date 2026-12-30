# 4. Variance analysis and forecast

Once the month is allocated, the engine explains the difference from plan and projects the attributable maintenance unit cost. Both
use the allocation of chapters 2 and 3, so no figure is worked out a second time elsewhere.

## 4.1 Three-way actual vs expected (`controls_and_forecast.ae_variance`)

For each attributable bucket, with volume $$V$$ (new business for acquisition, policies in
force for attributable maintenance costs):

- $$E$$: plan amounts run through the same engine with the plan keys (those in force on
  1 January);
- $$u_E = E/V_{\text{plan}}$$;
- $$A_{pk}$$: actual ledger run with the plan keys;
- $$A$$: actual ledger run with the actual keys.

$$
\underbrace{A-E}_{\text{total}}
=\underbrace{(V_{\text{act}}-V_{\text{plan}})\,u_E}_{\text{volume}}
+\underbrace{A_{pk}-E-(V_{\text{act}}-V_{\text{plan}})u_E}_{\text{unit cost}}
+\underbrace{A-A_{pk}}_{\text{allocation drift}} .
$$

The identity holds exactly: the volume term is rounded to the cent and the unit-cost term
is computed as the residual. Approved reclassifications are applied to both $$A$$ and
$$A_{pk}$$, so the drift term measures the keys alone. When keys match the plan, drift is
only the rounding of per-posting splits (a few cents).

## 4.2 Rolling forecast (`controls_and_forecast.rolling_forecast`)

Base attributable maintenance unit cost $$\bar u$$ = actual attributable maintenance costs of the last three
closed months divided by their policies in force (CHF per policy per month). The
forecast for the $$k$$-th next quarter is $$\bar u\,(1+i)^{k/4}$$ with $$i=2\%$$ a year by
default. This is the expense assumption an actuarial cash-flow model would read.
