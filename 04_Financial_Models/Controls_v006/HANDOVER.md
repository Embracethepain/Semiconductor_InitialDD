# Controlled C3 models | How to use v002

**Partner release v006 · 21 December 2026 · Research only**  
Use this guide in place of C3 v001 MODELS/README.md. The [controlled workbook](C3_Resources_v002.xlsx) and schedules below replace their original counterparts for C4. The submitted files remain intact for audit.

## 1. Check the decision and capacity

C3-M01 opens at D0 with two holds. The Decision selector covers neither, A, B, both and conflict. It screens arithmetic only. Even a synthetic “Review separately” outcome grants no operational authority. Use the [corrected gate table](../../05_Quality_Control/Partner_Release_v006/E14.8_gates_v002.csv) for authority and the [later duties](E14.9_owners_v002.csv) for unsplit work. G3 has one Engineering coordinator. Quality retains its independent veto. S4 requires a signed S3 outcome and fresh clearance.

Hours rows 19–21 require gross and embedded time for A7-ORD-02, B7-F06 and B7-F10. Proof codes must be distinct from each other and calendar references in rows 25–26. Input flags summarize independent checks. They cannot authenticate a record. Retain the C2-H01 v002 sizing rule. Count A R09 once and exclude R10. A G1 and B S0 already use 40 and 24 hours respectively. No transfer or pooled capacity. Unknown time holds. A positive residual requires rescoping. Enter synthetic examples only.

Cost rows 5–21 use normal local hours per FTE, a loaded rate, residual additional cash PV and displaced after-tax cash PV in CNY. Use supported explicit zeros only. Do not book overhead as avoidable cash. Parity B5:C5 uses hypothetical CNYm and rate. ACT/365 fixed starts 19 December 2026. Preserve reversals, remaining obligations and the [dated examples](../../02_Research/C3/v001/EXHIBITS/E14.9_annual.csv). Equality fails. No corporate hurdle, ranking or budget follows.

## 2. Test deadlines separately

C3-M02 starts with [per-file deadline examples](E14.9_deadlines_v002.csv) derived from the [submitted slots](../../02_Research/C3/v001/EXHIBITS/E14.9_slots.csv). The inactive D0 case has no clock. Synthetic hours use one epoch, a day-end limit of 24 × day and zero downstream lead. Review spans include elapsed waits. They do not measure assigned hours. In MISSED_FREEZE both files breach hour 96. A ends at 108 and B at 111. Neither can pass by averaging margins.

For each authorized file and revision, normalize signed dates to one time zone. Convert working-day limits using the appropriate business calendar before testing. Supply every binding constraint, including revocation, available slots, cap, signing, order freeze and expiry. Effective decision time is the earliest of each constraint less its own residual downstream lead. Latest opening subtracts the critical review duration. Record the first failure per file. Stop the affected file, protect ordinary work and retest any shared slot. A missing input holds. A repaired conflict requires new entry. Confirm all upstream permissions separately.

## 3. Preserve six distinct comparisons

Use the [sequence keys](SEQUENCES.csv), [event template](E14.9_event_template_v002.csv) and [cash template](E14.9_cash_template_v002.csv) instead of the single AB state. No live cash, staffing or ranking has been entered. The templates are specifications for C4 and any later authorized work.

- Distinguish neither, A only, B only, A then B, B then A and compatible joint in each DN, REF and UP scenario and SQ, ALT and INIT path. The four portfolio states remain available for interaction analysis. No two sequences can overwrite each other. A baseline can incur costs without initiating a review.
- Expand the 64 duty rows by scenario, path, obligation revision, event, staff or facility token and signed calendar. Add distinct constraint rows if needed. The 486 blank cash rows are nine date buckets per comparison. Replace with actual dated entries. Use unique invoice, event, obligation revision, owner, payer, currency and date keys. Split multi-date invoices into uniquely identified installments. Reconcile back to one source invoice. Keep usage weights summing to one. Unknown allocations stay unallocated and unranked.
- Record an original event once. Charge only evidenced adaptation to a second use. Deduct displaced cash and residual costs only when absent from the matched paths. Keep committed gross exposure, paid cash and no-recovery loss separate. Eliminate intragroup cash and preserve restrictions. Use FX once. Net incremental value must beat both forward SQ and the best feasible alternative and clear any approved floor. Preserve 2032–33 and later obligations without overlapping tail cash. D1 owns any subsequent priority decision.

[Diagnostic functions](controls.py) check synthetic timing, precedence, shared slots and selected duplication risks. The cash check takes positive residual deductions already translated into CNY, with one signed comparison per call. It does not derive enterprise cash, validate signatures or replace underwriting. Use the [v006 verifier](../../05_Quality_Control/Partner_Release_v006/verify.py) at the release root for examples and adverse cases.

## 4. Controlling financial references

| Guide | Binding limits |
|---|---|
| [Controls v003](../Controls_v003/HANDOVER.md) | Apply A7 T08/F5 v002 and A6 v002. Match B6 v003 to B7 Pilot v002 at the same product or signed equivalence, obligation, route and dates. Restore the selected trial once and deduct once. Convert CNYm to CNY once. Pilot B19/B20 must each differ by less than CNY 0.005 from the selected Comparison F/G × 1,000,000. G09 remains withheld. |
| [Controls v004](../Controls_v004/HANDOVER.md) | Use C1-M01 v002 as a methodological constraint only. Require signed paths, positive opening and 13 weekly post-floor minima, nonnegative 61 monthly and tail minima. Verify each payer and currency, including intraperiod lows. |
| [Controls v005](../Controls_v005/HANDOVER.md) | C2-H01 v002 governs sizing. Apply the corrected powers and routes. No file inherits another file's authority. |

[Workbook patch](patch.mjs) changes seven text cells on a copy of the C3 submission. All 185 formulas and default results are retained. The [47 challenge checks](../../05_Quality_Control/Partner_Release_v006/WORKBOOK_TESTS.csv) use synthetic inputs only.
