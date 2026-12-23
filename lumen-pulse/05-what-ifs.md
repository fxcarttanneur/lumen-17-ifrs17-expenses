# 5. What-ifs and tipping points

## 5.1 Standard stresses

<!-- BEGIN GENERATED: stress -->
| CHF million, on the 2026Q4 flash | Service result | OCI | CSM | Loss component | Year 1 result |
| :-- | --: | --: | --: | --: | --: |
| Rates +100 bp * | +1.79 | +64.62 | +0.00 | -0.54 | -0.21 |
| Rates -100 bp * | -1.90 | -64.83 | +0.00 | +0.58 | +0.21 |
| Rates +200 bp * | +3.47 | +129.04 | +0.00 | -1.04 | -0.42 |
| Rates -200 bp * | -3.90 | -129.85 | +0.00 | +1.21 | +0.42 |
| Fund values -10% | +0.00 | +0.00 | -33.47 | +0.00 | -2.86 |
| Fund values -20% | -6.03 | +0.00 | -60.91 | +6.03 | -5.31 |
| Mass lapse 25% | +1.26 | +0.00 | -101.32 | -1.26 | -10.45 |
| Lapse rates +10% | +0.00 | +0.00 | -23.13 | +0.00 | +0.70 |
| Claims severity +5% | -14.55 | +0.00 | +0.00 | +1.09 | +0.00 |
| Claims severity +10% | -29.83 | +0.00 | +0.00 | +2.91 | +0.00 |
| Claims severity +15% | -46.15 | +0.00 | +0.00 | +5.77 | +0.00 |
| New business margin -15% | +0.00 | +0.00 | +0.00 | +0.00 | -0.41 |

\* Outside the calibrated range of 50 basis points. The first four columns are immediate effects, the last one the change in next year's result. Dearer claims are shown before any reinsurance recovery.
<!-- END GENERATED: stress -->

How each shock works:

| Shock | Meaning |
| --- | --- |
| Rates | parallel shift of the curve |
| Fund values | fall in the funds behind the variable fee business. The entity's share lowers the CSM, and once the CSM of a group is used up the rest is a loss |
| Mass lapse 25% | a quarter of the life contracts leave at once and are paid their carrying amount. The CSM of those contracts is gone, and so is their loss component |
| Lapse rates +10% | the annual rate rises by a tenth of itself, for good. The margin is smaller and released faster |
| Claims severity | unpaid claims, their risk adjustment and the expected claims of the remaining coverage become dearer |
| New business margin | the CSM on future contracts is lower |

The gain from a mass lapse is a loss component that disappears with its contracts. It ignores surrender penalties, fixed costs and the sale of assets at a bad moment, so it should not be read as good news.

## 5.2 How far the shortcut reaches

The sensitivities are calibrated with shifts of 50 basis points. The table compares the shortcut with a full run of Lumen-PAA at larger shifts.

<!-- BEGIN GENERATED: extrapolation -->
| Non-life gross service result, CHF million | -100 bp, shortcut | -100 bp, full run | -200 bp, shortcut | -200 bp, full run |
| :-- | --: | --: | --: | --: |
| 2026Q1 | -1.57 | -1.91 | -3.46 | -4.35 |
| 2026Q2 | -1.41 | -1.73 | -2.89 | -4.15 |
| 2026Q3 | -2.62 | -2.62 | -5.37 | -5.38 |
| 2026Q4 | -2.44 | -2.44 | -5.01 | -5.02 |
<!-- END GENERATED: extrapolation -->

When no new group turns onerous, the shortcut stays close. In Q1 and Q2 a fall of 200 basis points turns groups onerous that the 50 basis point runs did not touch, and the shortcut shows too small a loss. The pack marks every shift beyond the calibrated range. For a decision that depends on such a shift, run the full models.

## 5.3 Tipping points

For each group, the shock at which a loss component starts:

<!-- BEGIN GENERATED: tipping -->
| Group | Segment | Driver | Loss component starts at |
| :-- | :-- | :-- | --: |
| `MOTOR-2026-R` | Non-life, gross | claims severity | +7.9% |
| `CH_BVG_PRE2022_REMAINING` | Life | fund values | -10.2% |
| `CH_BVG_2024_REMAINING` | Life | fund values | -19.8% |
| `CH_BVG_2025_REMAINING` | Life | fund values | -21.4% |
| `SURETY-2026-R` | Non-life, gross | claims severity | +36.9% |
| `SURETY-2025-R` | Non-life, gross | claims severity | +37.5% |
| `PROPERTY-2026-R` | Non-life, gross | claims severity | +50.5% |
<!-- END GENERATED: tipping -->

A total can look comfortable while one group is close to its limit. This list shows where to look first.

## 5.4 Your own question

`python -m lumen_pulse.whatif` combines any of the shocks and prints the flash, the change and the next three years. It writes nothing.
