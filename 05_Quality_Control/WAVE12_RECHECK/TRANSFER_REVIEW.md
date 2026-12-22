# B6 v003 to B7 v002 · Independent transfer checks for W12-05

**22 December 2026 · Operating evidence through 19 December 2026 · Synthetic tests only**

The financial bridge reconciles on the controlled cases. It cannot certify authority, product equivalence or G09 admission. Keep C4 and any later D1 analysis on hold for commercial credit until the independent evidence test succeeds. No existing research screen has that clearance.

## What was replayed

The test used the actual formulas in `04_Financial_Models/Controls_v003/B6_v003_B7_v002.xlsx` with SHA-256 `e2afc9c28132b497a42a310147bf2203ec95e70b9b36140120cc6c3cff310a5f`. The digest was unchanged after testing. No synthetic data entered a controlled file. [Results by case](TRANSFER_TESTS.csv) record the expected and observed behavior of the historical arithmetic screen. The assessment column flags where expected behavior is inadequate for evidence review.

All 40 cases in `05_Quality_Control/Partner_Release_v003/bridge.csv` reproduced, including identity, comparator selection, release field, four route checks, trial amount, both PV movements, residuals and screen. Eight additional cases included the unopened model, three evidence challenges, balanced and imbalanced splits over two dates, negative opening liquidity and a scope suffix. Of 48 cases, 45 met the stated checks and three demonstrated the reliance limit below. Unknown and Stop are correct outputs where the evidence or economics fail.

LibreOffice Calc independently recalculated the untouched source and eight isolated exports with forced OOXML recalculation. All 1,503 source formulas and all formula values in the eight copies matched within relative tolerance 1e-10 or absolute tolerance 1e-8, treating blank text consistently. The copies covered the valid, mismatched, duplicate-charge, late-loss, split, two-date and both B10 placeholder cases. The duplicate-charge test deliberately replaced a formula, so that copy retained 1,502 formulas. The two B10 limitations reproduced in both engines. No native Excel run was performed.

## Independent arithmetic

For each reconciled case, the test read all eight cash dates on the three selected paths from Cash rows 50, 109, 168 and 227. It converted CNY millions to CNY once and discounted the full signed net cash differences at the synthetic 10% rate using actual calendar days from 19 December 2026 divided by 365. The two results agreed with both Comparison F/G times 1,000,000 and Pilot B19/B20 to within CNY 0.000001. Each transfer residual was below CNY 0.005 in absolute value. No claim follows about company rates or returns.

| Synthetic case | Observed result | Interpretation |
|---|---|---|
| Valid M1 against M0 and M2 | CNY 6,472.91 and CNY 3,294.58. CNY 10,000 trial calls. | Both comparisons positive. One alternative over the complete term. |
| Trial split on one date | CNY 6,000 trial, CNY 4,000 retained presales. Same two net PV differences as above. | Only the trial portion is added back and deducted once. |
| Trial split over entry and 2027 | CNY 6,000 plus 1,000 trial, CNY 4,000 plus 500 retained presales. Net PV advantages of CNY 5,113.54 and CNY 1,935.21. | Pilot row 9 begins at negative 4,000 and negative 500. Row 10 charges 6,000 and 1,000. Row 11 recovers the original net cash of negative 10,000 and negative 1,500. |
| Unbalanced later installment | Allocations of CNY 1,000 plus 400 against a CNY 1,500 expense yield Unknown. | CNY 100 shortfall freezes the bridge. A duplicate charge, manual alternative, changed date or unit error also freezes it. |
| Economic tie or late loss | Stop even with a reconciled bridge. | Strict positive PV required against both alternatives including obligations in 2033. A material later or interim flow needs a separate dated schedule. |
| Funding | A zero early minimum, negative month or tail, gross breach, insufficient funding or loss breach gives Stop. Missing gross amount gives Unknown. | Zero later minima are allowed. The S4 design ceiling of CNY 25,000 grants no budget. |

A7 T08 and F5 in Controls_v003 have matching funding thresholds and denial criteria. Apply positive post-floor cash at inception and throughout all 13 weeks, then nonnegative monthly minima for all 61 months and the tail. Independently validate the full intraperiod schedule by legal payer and currency, including transferability, failure costs and loss caps. The model tests entered minima and cannot prove the underlying schedule.

## Three upstream limitations

**Mandate B10** accepts the literal strings MISSING and NO-G09. **Mandate F19** accepts MISSING as the equivalence record where both submitted product fields were changed to the same alternative. In each case the formula returned Ready and Pilot B25 returned Review. A mismatched product, missing equivalence field, altered case, changed lot or unproved exclusion held as intended. These tests distinguish actual string comparison from validation of the underlying authority.

Require a signed, active case and revision, verified buyer and seller, exact approved product and service configuration, traceable alternative and equivalence basis, matching scope and independent G09. Reject placeholders and unrecognized records. Recheck signed payer, dated cash, transfer, trial allocation, termination costs and failure loss independently. Neither a positive PV nor a reconciled bridge can substitute for this evidence. The authorized default remains no pilot, no spend, no performance credit.

## Replay

Copy [transfer_test.mjs](transfer_test.mjs) into a fresh scratch directory with the primary runtime's node_modules linked. In that directory run `"$CODEX_PRIMARY_RUNTIME_NODE" transfer_test.mjs /absolute/path/to/InnoLight_InitialDD`. The script reads only the pinned workbook and historical test references. It emits a CSV and eight temporary workbook copies. Keep synthetic files outside the project. Verify A7 independently in `A7_E7.1_decision_tests_v002.csv` row T08 and `A7_E7.2_finance_v002.csv` row F5.
