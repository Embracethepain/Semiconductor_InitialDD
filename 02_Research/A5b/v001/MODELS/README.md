# A5b-M01 · Conditional commercial thresholds

**Provisional, v001 · 19 December 2026 valuation date · MD01–18.** This is a set of independent diagnostics. The project has not released any live upstream coverage or valuation engine to this assignment. No approved volume, commercial quote, probability, return, funding limit or hurdle is loaded.

## Workbook and reproduction

Open [A5b_Thresholds.xlsx](../A5b_Thresholds.xlsx). Decision reconciles A5a's submitted group counts. Structures lists all twelve alternatives. Color test, Timing and Benchmarks contain fixed illustrations or issuer records. Fee test accepts a single validated structure and scenario. Only the 18 blue cells B6:G8 are intended for cash input. Use a copy.

Enter nominal CNY millions of group unlevered free cash flow by path at inception and each calendar year-end from 2027 through 2031. SQ is continuing operations, including existing enforceable actions and credible plans. ALT is the best executable nonproposal alternative. INIT excludes only the net upfront fee under test. Include all other costs, even if a path fails. Each supported zero must be entered as a number. The two comparisons require all amounts. With missing data the result stays on Hold. A positive ceiling is **strict**. Equality produces zero incremental value against at least one path. The workbook alone cannot establish qualification, legal access, downside tolerability, timing outside the displayed dates or a transaction recommendation.

- Run `python3 MODELS/recalculate.py` from the package root to regenerate the three static CSVs with Python's standard library. No network or proprietary files are required.
- Run `python3 MODELS/verify.py` to rebuild gate counts and independently check physical, financial, source and file controls. If the original project snapshot is available, input hashes are also checked.
- The distributed workbook contains native formulas. Optional rebuild needs Node.js with `@oai/artifact-tool` installed. In an empty scratch directory run `python3 /absolute/package/path/MODELS/workbook_inputs.py`, then copy workbook.mjs there. Run `TEST=1 node workbook.mjs` for the blank and timing test and `node workbook.mjs` for the workbook. Keep generated previews and JSON in scratch. The QA tests refer to the unmodified distributed files.

## Physical eligibility before financial inputs

Use one key consisting of customer order, SKU and revision, architecture, approved facility, final delivery week, lot, wavelength or grade and scenario. Include expiry, freeze, time to replace, usable receipt, test, cancellation deadline and alternative delivery dates. Acquisition of equipment, ramp, operational yield, good-bin output, unallocated units, customer qualification and shipment are different dates. A contract for wafer starts cannot substitute for a released die.

For every compatible grade b and week t, intersect the **same** lots over legal use, site, specification, customer release, title, allocation ranking, remedy and timing. Deduct senior, captive, duplicate, reserved and consumed quantities before the new allocation. Within an indivisible lot use measured usable units and avoid deducting yield or scrap twice. Separately approved quantities of 60 and priority quantities of 60 only protect 20 units when the overlap is 20. A missing ledger leaves the intersection unknown. Model shared upstream outages across all affected sources.

For a signed build let D be the required quantity and Q current coverage, both in accepted units on the same basis. Use compatible low/high states within one scenario. Gap low = max(0, D low − Q high). Gap high = max(0, D high − Q low). Use the gap as a screen. Reconstruct the underlying quantities for the simulation. Never subtract coverage twice.

For a single approved mix with no cross-order conflict, use the following formulas.

```
available[b,t] = opening_usable_stock[b,t] + accepted_net_receipts[b,t]
sets[t] = min(firm_demand, DSP_limit, assembly_limit, other_line_limit,
              test_limit, min_b floor(available[b,t] / required_per_set[b]))
closing[b,t] = available[b,t] - consumed[b,t] - scrap_not_yet_deducted[b,t]
delta_sets[t,path] = sets[t,INIT] - sets[t,path]       path in {SQ, ALT}
```

All limits must be on the same time and finished-module basis. Carry partial stock. Four units per set means adding one to 399 enables one extra set, while adding three to 396 enables none. Computing floor of the added units alone misses the first case. When mixing is forbidden, solve by eligible combinations with shared constraints. Never sum independent maxima of overlapping orders. Allocate scarce inputs consistently with signed obligations and contribution after displacement.

The color test fixes one emitter of each wavelength and zero incremental process loss. Output is the minimum of demand, four bins and the test ceiling. Adding a surplus color, adding 25 of each color, buying 100 scarce units and swapping for them have different effects. Against the 10,000 test cap the gains are 0, 25, 100 and 100. At 9,900 all gains disappear. The model tests consequences of input mix only. It does not assert an available swap. [ASM-001–004, 007, 016]

## Annual cash build for A6 if later released

Create separate paths and downside, reference and upside cases at the same dates for each viable entity. No probability is implied. Preserve original currency, booked and hedged rates, dated residual FX and permitted remittance. Absent a curve, MD02 uses verified last business day spot on or before the cut and ±10% sensitivity. No FX has been entered. Eliminate intragroup settlements. Separate group FCFF from parent-accessible cash.

| Step | Calculation in each time interval and path |
|---|---|
| Net sales | Accepted shipments × net external CNY ASP / 1,000,000. Distinguish shipment, revenue and collection. Reverse the original later sale for an acceleration. |
| Contribution | Net sales less variable manufacturing, purchased devices, support and displaced contribution. Add a verified sourcing saving only if excluded from those costs. Use each saved sale once across A and B. |
| EBIT | Contribution less incremental fixed cost, engineering, qualification, warranty, integration, D&A and other operating expense. Do not book the same development item as both expense and capex. |
| Cash taxes | Incremental unlevered cash tax at entity level, with tax depreciation, losses, credits and withholding on actual dates. No automatic tax shield. |
| Operating WC | Operating receivables + stock + advances + other operating assets − operating liabilities. Exclude financing, income taxes and capex payables. Charge change from opening to closing. |
| FCFF | EBIT + D&A − cash taxes − cash capex − increase in operating WC − other investment + net recoveries. Exclude interest, dividends and financing flows. |
| Differences | Compute INIT − SQ and INIT − ALT separately. In the annual CSV the delta field is withheld until a specific comparator is attached. Show initial cash, 2027–31, extension and total separately. |
| Cash downside | For each month and legal entity test transferable liquidity after operations, project calls, existing commitments and local minimums. Use only confirmed drawable funding. Track peak cumulative use and minimum headroom. Unknown limits block authority. |

For a failed advance record the outlay once. An offset on accepted invoices reduces the advance balance. A refund enters as a collection. If the balance is written off, reconcile the accounting loss with working capital so it creates no second cash outflow or fictional cash release. Match inventories, payables, unused minimums and recovery similarly. For equity use a separate investor schedule of subscription, calls, net distributions and exit. Never combine associate profits with distributions or charge the same strategic right twice.

## Thresholds and sensitivity

```
DF(t,r) = (1 + r)^(-(t - 19 Dec 2026 in days) / 365)
PV(path) = sum_t FCFF(path,t) * DF(t,r)
H = min(PV(INIT before parameter) - PV(SQ),
        PV(INIT before parameter) - PV(ALT))
fee_t0 < H
unit_premium < 1,000,000 * H / sum_t (paid_units_t * DF(t,r))
advance_t0 < H / (1 - sum_t (offset_or_recovery_fraction_t * DF(t,r)))
```

All ceilings use net incremental after-tax cash on matched dates. H, fee and advance are CNY m. The unit premium is CNY per paid unit including paid but unusable units. Each right may have a different expense base. See [structure tests](../EXHIBITS/E5.6_break_even.csv). Reject a nonpositive advantage. A zero or unknown denominator has no usable calculated ceiling. Hold other terms fixed for sensitivities and solve the actual full schedule for linked taxes, timing, volume and indexed prices.

With a fixed incremental exposure K and constant positive CNY contribution c per additional set, a break-even flat volume would be K × 1,000,000 / sum of (c × DF) over qualified periods. Round up beyond equality for a positive result and rerun non-linear commitments. It cannot exceed the actual incremental accepted sets available. A separately modeled failure scenario must retain unused costs, later commitments and enforceable recoveries. No extra risk premium for a failure already modeled.

ACT/365 fixed year-end sensitivities cover 8%, 10%, 12% and 15%. Redate stubs and signing cash for a real approval. A catch-up beyond 2031 needs an extension for every path. No speculative perpetual value, salvage or WC recovery is used. [ASM-005–014]

**Independent check of a disclosed amount.** CNY 852.7471m / (0.40 × 72m) = CNY 29.6092743 per chip. Because the stated share exceeds 40%, the mean is strictly below this unrounded bound if scope is matched. C-1 plus K equals 45.17% + 41.47% = 86.64% of value. The order book spans multiple periods. Neither number establishes a quote or spare capacity. [CN17–18, ASM-015]

CN18 also states value coverage above 80% for the 100 mW line. On the disclosed comparison basis, corresponding mature-year planned revenue is therefore below 852.7471 / 0.80 = CNY 1,065.933875m. CN17 p.7-1-88 gives CNY 3,178.3104m for the combined T+5 project, including 400 mW CoC. Applying the ratio to that aggregate would mix products. Neither figure provides an invoice price, a time series or an A6 input. [CLM-235–237]
