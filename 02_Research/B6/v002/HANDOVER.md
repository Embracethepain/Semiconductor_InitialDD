# B6-M02 · Commercial underwriting · v002

**21 December 2026 · Model correction only · No purchase released**

[Corrected workbook](MODELS/B6_underwriting_v002.xlsx) · [Test record](../../../05_Quality_Control/WAVE7_MODEL_CORRECTIONS/README.md) · [Original submission](../v001/HANDOVER.md) · [Original conventions](../v001/MODELS/README.md)

The valuation date remains 19 December 2026. Preserve v001 as the submitted record. Use v002 for testing B6-M02. The new expense checks replace the warning in step 8 of the v001 guide about unenforced negative costs. The other limitations stand. B6-M01, the engineering tests and the purchase population remain unchanged.

1. In a working copy, match one service, timing case and obligation across existing coverage (M0), direct sales (M1), a partner route (M2) and integrated service (M3). Confirm feasibility and approval separately. Changing the timing case requires new case stamps. A zero needs evidence.
2. On **Cash**, enter nonnegative deductions for factory costs, warranty accruals and payments, support, agency fees, displacement, pilot and run costs, depreciation and investment. Variable factory cost is CNY per good unit. Aggregate expense rows use nominal CNY millions. A negative deduction displays **Check cost** in the period and on **Checks** E20:E23. Correct the source input before using the affected comparison. A documented credit needs a separate reconciliation to avoid double counting.
3. Confirm whole units before accepting revenue. The new formula removes floating-point noise to 12 decimal places in won units before rounding down. Accepted units cannot exceed achievable units. A zero or effectively zero value makes the corresponding tail share in **Comparison** E43:E46 or H43:H46 undefined, shown as “n.m.”. Use absolute amounts where cash flows offset.
4. Review the dated tail, taxes, changes in working capital, actual losses and the best feasible alternative. A passing reconciliation covers arithmetic only. An unknown required path prevents a complete ranking.

**Remaining decision limits.** W7-05 still requires matched orders, renewal evidence, terms, cost and timing support, G09 approval and a joint capacity and funding check with A6. Keep B7, C3, C4 and D1 within existing limits. No pilot, commercial return or change to GB3 follows from this correction.
