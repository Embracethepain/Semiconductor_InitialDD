# A6-M01 · Laser investment economics · v002

**21 December 2026 · Model correction only · No transaction released**

[Corrected workbook](A6_Economics_v002.xlsx) · [Test record](../../../05_Quality_Control/WAVE7_MODEL_CORRECTIONS/README.md) · [Original submission](../v001/HANDOVER.md) · [Original conventions](../v001/MODELS/README.md)

The valuation date remains 19 December 2026. Preserve v001 as the submitted record. Use v002 for testing the editable model. All original evidence, fixed illustrations, scenario assumptions and limitations stand. This revision addresses the mechanical part of W7-03.

1. In a working copy, use one matched cohort, payer and market state. Keep S0, S1 and S2 on a common basis. Include any inception payment in the first week. Record the **lowest** surplus after the local cash floor in nominal CNY millions, together with the source record. A CNY 1 surplus is 0.000001.
2. On **Access**, each of the 13 weeks in B22:B34 must exceed zero. All 61 months in F22:F82 must be nonnegative. Missing support blocks B19. Treasury must independently verify every flag and record, including the intraperiod low, authority and coverage through the last obligation. Clear B11 for expired legal approval, B14 for an uncleared recovery or tail and B15 for a loss above authority. The model cannot authenticate a reference or detect an unreported expiry.
3. On **Quote**, enter variable costs in CNY per module and displacement in CNY millions. Both are deductions. Across S0/S1/S2, a negative entry invalidates contribution and cash flow for that period. Check highlighted cells before relying on B6. An invalid or incomplete comparison leaves F8 unknown and G8 withheld. Keep signed cash tax, working capital and actual economic losses distinct from reversed cost signs.
4. Escalate a genuine rebate with a dated source, counterparty and tax reconciliation. Credit it once only. Never infer that a positive G8 is a payable fee. Equality fails the positive-value test.

**Remaining decision limits.** A6, A7, C3 and D1 still require the appropriate releases, evidence of incremental rights, an agreed counterfactual, payer-level cash and loss limits, and a joint check against B6. No investment, fee, funding capacity or change to GA3 follows from this correction.
