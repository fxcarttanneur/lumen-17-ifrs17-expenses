# Appendix B. Controls ALM-01 to ALM-12

| Control | Checks | If it fails |
| --- | --- | --- |
| ALM-01 | every file, column and value is present and typed; models, categories and elections are supported; the set-up in `policy.json` has no unknown entry | inputs refused |
| ALM-02 | every file still has the SHA-256 it had at hand-over | inputs refused |
| ALM-03 | curves have all tenors from 1 to 30 years, exchange rates and illiquidity premiums are complete, and all modules used the same curve | inputs refused |
| ALM-04 | every system that supplies liabilities has reported for the quarter and none is blocked | inputs refused |
| ALM-05 | assets agree with the investment subledger, by portfolio and category, within CHF 1 | inputs refused |
| ALM-06 | every liability and asset has a sensitivity, with a source and a recent date | inputs refused |
| ALM-06 | the quarter's rate move stays inside the calibrated range | warning |
| ALM-07 | fair value, book value and loss allowance of each holding roll forward | pack blocked |
| ALM-08 | each liability rolls forward, and its CSM agrees with the CSM check to the cent | pack blocked |
| ALM-09 | drivers add up to the booked result, causes to the mismatch, to the cent | pack blocked |
| ALM-10 | OCI holds only what the category or the election allows | pack blocked |
| ALM-11 | no negative CSM; IFRS equity agrees with the balance sheet of the package | pack blocked |
| ALM-12 | every number in the commentary is in the calculated figures | pack blocked |

A refused run writes `integrity_exceptions.json`, the ALM Data Integrity Exception Log, and no figures. If `policy.json` leaves out a file that a control needs, the control is skipped and the pack says so. The engine reports a missing tenor or sensitivity and never interpolates or replaces it.

## B.1 What the controls do not prove

The controls show that the pack is complete and consistent with its inputs. They cannot show that a sensitivity, a duration or a solvency figure is correct.

## B.2 Seeded incidents

| Incident | Stopped by |
| --- | --- |
| Quarter-end curve without the 15-year tenor | ALM-03 |
| Lumen-RI run on another curve | ALM-03 |
| Liability file changed after hand-over | ALM-02 |
| Subledger CHF 0.25 million away from the assets | ALM-05 |
| Liability without a sensitivity | ALM-06 |
