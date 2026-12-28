# 3. Controls

Lumen-ALM has 12 controls. They run on every close, not on a sample. A failed check that affects the figures stops the close until someone has dealt with the cause. Some checks only raise a flag for a person to review.

| Area | What is checked | Example of what it is meant to catch |
| :-- | :-- | :-- |
| Inputs | Files are complete, unchanged since hand-over and on the same curve everywhere. | Assets and liabilities valued on different curves |
| Assets | Holdings agree with the investment subledger and roll forward. | A bond missing from the subledger |
| Liabilities | Each liability rolls forward, and the CSM agrees with the CSM close. | A liability from the wrong quarter |
| Results | Drivers add up to the booked result, and causes add up to the mismatch, to the cent. | A driver that hides a remainder |
| OCI | OCI holds only what the asset category or the election allows. | A gain booked in the wrong place |
| Commentary | Every number in the text is in the results. | A figure that no table supports |

## Results in the example

Planted mistakes in the example data are each stopped by the control meant for them.

## What controls cannot prove

Controls show that the figures are complete, consistent and follow the chosen rules. They do not show that an assumption is right. Judgement on assumptions stays with your actuaries and your controller.

The detailed specification of each control, with its limits and evidence, comes with the module.
