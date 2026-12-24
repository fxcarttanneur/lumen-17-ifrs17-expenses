# 2. The flash method

## 2.1 The sum

For each group of contracts:

> flash = T-5 position + last working days + interest rates + fund values + events + floors + exchange rates

Every part is a whole number of cents, so the parts add up exactly. The table shows the third quarter.

<!-- BEGIN GENERATED: bridge -->
| CHF million, group, 2026Q3 | Service result | OCI | CSM | Liabilities |
| :-- | --: | --: | --: | --: |
| T-5 position | 17.19 | 10.44 | 435.03 | 7,021.52 |
| Last working days at the run rate | 1.70 | 0.00 | -0.67 | 1.69 |
| Interest rates since T-5 | 0.07 | 1.89 | 0.00 | -1.94 |
| Fund values since T-5 (VFA) | 0.00 | -0.01 | -3.74 | -69.41 |
| Events entered by a person | -7.53 | 0.00 | 0.00 | 7.53 |
| CSM and loss component floors | -0.03 | 0.00 | 0.00 | 0.03 |
| Exchange rates since T-5 | 0.00 | 1.10 | -0.12 | -1.10 |
| **Flash** | 11.40 | 13.42 | 430.50 | 6,958.32 |
<!-- END GENERATED: bridge -->

## 2.2 Last working days

The movement from the start of the quarter to T-5, without market effects and one-off events, continues at the same pace:

$$\text{stub} = \text{movement to T-5} \times \frac{\text{working days left}}{\text{working days elapsed}}$$

Working days are Monday to Friday, less the public holidays you list in [`policy.json`](07-make-it-your-own.md). The demo lists none.

## 2.3 Interest rates

$$\text{effect} = s_1\,\Delta + \tfrac{1}{2}\,s_2\,\Delta^2$$

$$\Delta$$ is the change of the curve in basis points at the tenor of the group. $$s_1$$ and $$s_2$$ are the effects of one basis point and of its square.

| Business | Source of the sensitivities |
| --- | --- |
| Non-life and reinsurance | Lumen-PAA and Lumen-RI run again with the curve 50 basis points up and down |
| Life, general model | the duration assumptions of Lumen-AoM, first order only |

Two rules are easy to get wrong:

* **The CSM of the general model does not move with interest rates** (IFRS 17.B97(a)). Rates change the present value of the cash flows and the risk adjustment. The effect is in OCI here, which assumes the option of paragraph 88(b).
* **Under the premium allocation approach, rates reach the remaining coverage only through the onerous test.** They change the liability for incurred claims directly.

## 2.4 Fund values

For contracts under the variable fee approach, the change in fund values changes the liability. The entity's share of it adjusts the CSM (45(b), B112). Financial guarantees in these contracts also react to interest rates, and that effect adjusts the CSM too (B113(b)). Lumen-AoM gives no sensitivity for it, so the flash leaves it out. The finance result in the flash shows only the liability side. The return on the funds offsets it in the full income statement, which is outside the scope.

## 2.5 Events

A person enters an amount, a reason and a name. The engine adds it to the service result and to the liability, and always puts it on the review list.

## 2.6 Floors

A CSM cannot be negative. If the adjustments use it up, the rest is a loss component and a loss in the service result. A loss component cannot be negative either. Both floors apply to each group, because a margin in one group does not cover a loss in another (48, 57).

Reinsurance held has no floor here. Its loss-recovery component is an asset.

## 2.7 Exchange rates

Results use the average rate and balances the closing rate. A group of contracts, its CSM included, is a monetary item (30). The translation difference to the group's currency goes to OCI.

## 2.8 What comes from where

The upstream modules do not write a file for Lumen-Pulse today. In the demonstration, a script ran all four modules on their synthetic data and stored the results with the version and SHA-256 of each source. The T-5 position is then derived by working back from the final figures. An insurer needs an extract from its own systems in the layout of [Appendix A](appendix-a-data-schema.md).
