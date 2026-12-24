# Appendix B. Controls PUL-01 to PUL-11

| Control | Checks | If it fails |
| --- | --- | --- |
| PUL-01 | every file, column and value is present, typed and in range | inputs refused |
| PUL-02 | every file still has the SHA-256 it had at hand-over | inputs refused |
| PUL-03 | both curves have all tenors from 1 to 30 years, differ from each other and carry the right date; exchange rates are complete | inputs refused |
| PUL-04 | Lumen-CSM, Lumen-AoM, Lumen-PAA and Lumen-RI have reported for the quarter and none is blocked | inputs refused |
| PUL-05 | CSM and loss component agree between Lumen-CSM and Lumen-AoM, or [your own two systems](07-make-it-your-own.md), group by group, to the cent. It reads `not_checked` if you have only one source | inputs refused |
| PUL-06 | the liability of each group equals opening plus cash less results, within CHF 1 | flash blocked |
| PUL-07 | no group has a negative CSM, a negative loss component, or both a CSM and a loss component | flash blocked |
| PUL-08 | market moves stay inside the calibrated range and the sensitivities are recent | warning |
| PUL-09 | components, segments and group add up to the same figures | flash blocked |
| PUL-10 | every number in the commentary is in the calculated figures | flash blocked |
| PUL-11 | the group summary agrees with the flash and carries the estimate label | flash blocked |

A refused run writes `readiness_exceptions.json`, the Pre-Close Readiness Exception Report, and no figures. A missing tenor is named and never interpolated. A blocked run writes the pack so the failure can be investigated, but it cannot be approved.

## B.1 What the controls do not prove

The controls show that the flash is complete and consistent with its inputs. They cannot show that it is right. A run rate can be a poor guide to the last five days, and a decision after WD2 is invisible. Only the comparison with the final close shows that.

## B.2 Seeded incidents

| Incident | Stopped by |
| --- | --- |
| Quarter-end curve without the 15-year tenor | PUL-03 |
| Quarter-end curve identical to T-5 | PUL-03 |
| Non-life file changed after hand-over | PUL-02 |
| Lumen-PAA reported as blocked | PUL-04 |
| Opening CSM different in Lumen-CSM and Lumen-AoM | PUL-05 |
