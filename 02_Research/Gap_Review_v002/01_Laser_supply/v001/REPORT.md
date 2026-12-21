# Zhongji InnoLight | Laser supply and cash at risk

**Independent review 01 · Confidential · 300308.SZ · Evidence through 19 December 2026**

No reviewed record identifies a profitable H1 2027 customer line with a dated laser shortfall after existing protection. No line can be ranked. The amount an additional right would preserve is **unknown**. This finding concerns visibility into the supplied records. It leaves both a shortfall and full coverage possible. [J01–J07]

Use the one-page [memo](Decision_memo.pdf), [evidence ledger](CLAIMS.csv), [verdicts](VERDICTS.csv) and [handover](HANDOVER.md). Public evidence IDs begin with P. R identifies file checks and administrative records. J identifies conclusions, unknowns and conditional calculations. The [source index](SOURCES.csv) and [read log](READ_LOG.csv) preserve locators and versions. All review dates are separate from dates of economic evidence.

## 1. Screen and rank

The target includes firm lines for delivery or acceptance from 1 January through 30 June 2027, including lines moved across those boundaries. A contract with a distinct commitment, freeze or intake during that interval also needs checking for earlier actions and affected releases. The available record contained **zero uniquely identifiable customer PO lines**. Total firm lines, modules, value, coverage percentage and actual cancellations are unknown. All identified candidate evidence groups were reviewed. No operating ledger was supplied. There is no defensible conclusion about all company orders. [R09–R13, R23–R27, J01]

| Evidence | What it establishes | Why no line advanced |
|---|---|---|
| July, October and November IR records [P01–P03] | Management reported monthly plans for some buyers and explicitly called the 2027 orders POs. It acknowledged mix changes while disputing widespread cuts. | Repeated updates on the same book. No signed release or amendment schedule. 2028 guidance is excluded. |
| Prospectus and interim report [P04, P05, P13] | Direct cancellation needs written submission and explicit approval under the described terms. Penalties can apply. Major customers can change timing or mix. Distribution has distinct returns and credit terms. | No exact change window, penalty, notice, enforceability or payment date for a given release. Customer acceptance is one control-transfer factor. Shipment, invoicing and collection can differ. |
| Prior impact [P08, P09, P12] | Management described slower growth during H2 2024 EML scarcity and Q4 2025 shipment constraints from optical chips. Some Q3 2026 dispatches slipped for logistical reasons. | Growth foregone, delay, recovery and cancellation have different cash effects. The Thai shipping recovery is a specific competing explanation. |
| Internal files [R09–R14, R16–R25] | The proposed A7 record contains 16 fields, with all 64 value, citation, signer and date cells unknown. A3 maps control points. A6 contains empty live fields alongside numerical stress cases. | No candidate qualifies as a PO. No evidence of a profitability failure either. |

**Ranking rule.** Match legal seller, buyer token, PO, line, effective release and version. Collapse forecasts, blanket ceilings, superseded versions, distribution aliases and repeated schedules. Link partial changes to the parent line. Reconcile original releases plus approved changes less effective cancellations and units already fulfilled to open units. Keep unconfirmed cancellation rights as contingencies. Tag rebooked units to their original obligation. Reconcile to source control totals before judging completeness.

Use a consistent sales basis after resets, rebates and returns. Baseline contribution equals accepted modules times net unit price less variable build and delivery costs, incremental support and warranty, and the contribution from other work displaced. Exclude sunk spend and overhead allocations. Only evidenced positive lines are eligible. Sort by earliest irreversible UTC instant, then descending dated cash at risk. Missing evidence prevents ranking and cannot place a line last by default. [R08, R14, R15, J01]

The [screen](EXHIBITS/01_order_screen.csv) and [audit](EXHIBITS/02_population_audit.csv) explain exclusions. The ranked and dated-transaction CSVs contain headers only. The [non-issuance record](EXHIBITS/03_case_nonissuance.csv) records field-by-field availability. No case ID, buyer alias, product or supplier has been assigned. Neither a rights nor a qualification return matching a real line was located. No mismatch was inferred.

## 2. Last safe decision

Use the [calendar](EXHIBITS/09_last_safe_calendar.csv) for each path separately. Let back(t, path) denote backward scheduling through a directed network of activities.

1. Work back from the last effective call receipt through execution, notice, legal signatures and bank cutoff.
2. Work back from buyer freeze through remaining change approval, tests, retests and buyer release.
3. Establish the last acceptable input dock time by reversing the downstream route from buyer acceptance. Back out inbound clearance, transport, inspection, supplier release and remaining production at the appropriate interface. If the contractual anchor is already last dock intake, subtract only work upstream of that dock. Do not count downstream time twice.

Subtract each activity in the calendar and time zone of its operator. At a shared predecessor use the earliest latest-start required by any successor. Use the longest concurrent branch on a common continuous calendar. Sum serial tasks only. Shared equipment queues may force serialization. Convert the resulting instants to UTC for the comparison, retaining local stamps, holidays, shift, daylight-saving and notice rules.

The last safe start is the minimum of all applicable branch starts. A missing applicable branch blocks a precise answer. Slack equals that instant less the assessment instant. Measure fallback time both from assessment and from the point at which the primary route could fail. A fallback remains viable only if the residual window covers its entire exercise and replacement path. No branch or nearest feasible fallback can be timed here. The research cutoff supplies a date only. [J05]

As a boundary check, the low end of a supplier’s generic six-to-eighteen-month qualification illustration would reach 19 June 2027 if counted from 19 December. That leaves eleven calendar days to June end before allowing for other work. It says nothing about an already approved alternate or the actual decision deadline. A new Iwate line announced for April 2028 cannot supply H1 2027 on that plan. [P20, P20E, P21, J13]

## 3. Test shortage and adequacy independently

**Case for scarcity.** Historical shortage effects are real management disclosures. Shijia reported CNY 852.7471 million of 100 mW CW DFB orders at 30 November, with some windows into 2028. Its issuer total is 85,274.71 × 10,000 CNY. Displayed customer amounts sum to 85,274.72 in the same units. The CNY 100 rounding difference does not affect the conclusion. One customer could cancel or push out certain deliveries, subject to possible cost settlement. A cancellable slot is not available stock. Sumitomo discussed equipment issues and long-term customer preference. Demand for a different grade or another buyer does not identify a shortage here. [P08, P09, P16, P19]

**Case for coverage.** InnoLight describes category diversification, scheduling priority, advance procurement, multiple routes and CW sources in China and abroad. Q3 inventory and prepayments support preparation. Stock includes goods at different stages and may already be spoken for. The reported absence of material supplier breach in the prospectus period can coexist with demand beyond contractual floors. The old Yuanjie preference was expressly void from inception. Exclude that clause and preserve the possibility of later commercial contracts. A vendor’s CW volume or EML demonstration cannot establish approval of this buyer’s exact build. [P06, P09–P12, P14–P19]

**Physical method.** Use the same buyer release, site, component specification, wavelength, approved intake stage and week throughout. Need N is expressed in conforming laser pieces. Reconcile remaining accepted-module demand to starts after usable finished goods and nonoverlapping WIP. Apply released bill-of-material intensity, any evidenced spares and downstream loss once. For a homogeneous lot with fixed intensity b, incremental starts sufficient for q remaining good modules at a supported yield y would be ceil(q/y), giving b × ceil(q/y) pieces before stage-specific adjustments. With multiple loss points, use the actual stage flow and feasible joint yield cohorts. Do not gross up for a yield already netted in supply. [J02, R16, R22]

Cover C is the quantity jointly usable and unclaimed after senior rights and mutually exclusive allocations. Intersect serials or traceable disjoint lots with approved source, grade, customer release, timely delivery, usable condition and site. Reconcile opening free stock plus eligible releases and net receipts, less transfers out, consumption, scrappage and expiry, to closing stock. A draw fulfilled into stock is one physical tranche. A free swap consumes surrendered colors. A claim moved between plants debits the donor and carries its displaced cash cost. A signed allocation is subject to its actual shortage and cure clauses. [J03, R09, R18, R22]

Keep a single feasible state for shared wafer, fab, sort, permit, logistics and test shocks across weeks and paths. Assign a serial to at most one build and week within that state. Carry only unconsumed released pieces forward. Enforce shared capacities, senior priorities, mixing and no borrowing from future receipts. Compute extrema over admissible states and schedules for each bucket. Marginal maxima cannot be summed to assert simultaneous service. Full coverage requires a feasible whole-horizon allocation in every relevant state. [J02–J04]

| Test | Calculation | Result |
|---|---|---|
| Scarcity | L = max(0, N low − C high) | Unknown. A positive L would establish an unavoidable piece gap. |
| Adequacy | U = max(0, N high − C low) | Unknown. U = 0 across all required buckets closes the volume case for that line. |
| Ambiguity | L = 0 and U > 0 | This would remain unresolved. The observed data do not establish even those endpoints. |
| Binding resource | Accepted output after less before | Unknown. No named laser or nonlaser bottleneck. |

The [weekly grid](EXHIBITS/06_weekly_shortage.csv) uses clipped ISO weeks for display. It contains no assumed grade or case. The first three days of January belong to ISO 2026-W53. Week 13 spans quarters. Use actual dates to split quarter totals. The [22 controls](EXHIBITS/04_controls.csv) and [eight requirement groups](EXHIBITS/05_requirements.csv) overlap. [R10, R16, J13]

For each state and path calculate complete accepted sets from the full allocation, including partially stocked colors. For a single fixed build, take the minimum of remaining demand, floor(eligible pieces of each grade / intensity), DSP kits, assembly and test capacity, shipping and acceptance slots. For mixed builds allocate integer sets jointly under the actual priority constraints. Repeat with the remedy under identical constraints, changing only substantiated incremental rights or associated route terms. Net displaced work across the rest of the portfolio. A difference of zero ends the volume argument even with a laser gap. A manufacturing buffer in Q1 2026 cannot prove a free future shift. [P07, R22, J04, J10]

## 4. Alternatives and cash

S0 includes all already available free swaps, enforceable calls and transfers, qualified ongoing work and credible dated plans. Keep uncertain capacity in common forward scenarios, outside the guaranteed floor. M01 buys a genuine mix or timing improvement beyond S0. M02 requires a physically independent approved source, capacity, release path and arrival in time. A new paid right must outperform the strongest feasible complete alternative. Neither omission of an unpriced backup nor automatic acceptance of a vendor sample is justified. See [alternatives](EXHIBITS/10_alternatives.csv). [R26, J05, J06]

Use one primary unit outcome per path, with original and recovery events linked. Separate permanent cancellation, later acceptance, substituted fulfillment and unaffected units. Account for displaced orders on their own keys. Overlapping penalties, refunds and recovery are distinct cash events only when the contract and evidence support them. The third-party AXT filing shows why non-use, forfeiture and capped delay damages matter. Its terms do not apply here. [P04, P12, P22]

On each actual date translate signed native cash at the evidenced CNY per currency unit and divide by one million. Include customer receipts, all incremental purchases, service, qualification, penalties, taxes, rebates, deposits, working capital, replacement, expiry, residual value and recovery through the final obligation. Under a direct cash schedule, avoid duplicating changes in receivables or stock already reflected in settlement dates. Net only once across overlap keys. Unknown dates or amounts block valuation. [R08, R15, J06]

- Discount each cash event by (1 + r) raised to minus actual days from 19 December 2026 divided by 365. No company discount rate was established.
- The gross exposure to a miss equals PV of timely fulfillment less PV of the actual mitigated miss path. Lost revenue alone is insufficient. A later receipt reduces the loss by its discounted value.
- Let B be the largest whole-path PV among S0 and all feasible alternatives, including M01 and M02 if executable. Reassess feasibility under the same information set. Do not mix the best years from different paths.
- Pre-fee room H equals PV of the right before its separable fee less B. A fixed unconditional net fee at inception must be strictly below a positive H. Recalculate linked or refundable charges on actual dates. Net cash preserved equals PV after all fees less B. Both the amount and H remain unknown. [J06]

### Administrative model checks only

At a diagnostic 10% rate, the 377-day discount factor is 0.906247 and the 743-day factor is 0.823646. An unchanged net unit moved from end-2028 to end-2027 is worth 0.082601, only 9.11% of permanent-loss avoidance. This sensitivity is excluded from actual cash. [J08]

The fixture labels the exchange S1. Any such existing free right belongs in operational S0. With an identical renewing exchange, the fixture’s incremental pre-fee benefit is zero. Its normalized paid path loses the one-unit cost. With five distinct annual losses and expiry of the exchange after one year, the model instead produces a net advantage of 1.871930. A two-year release delay leaves 0.142038 at 10% and −0.147705 at 15%. When final testing binds, extra lasers recover zero sets. These are isolated checks, with no identified customer, probability, volume, fee or CNY conversion. [J09, J10]

Funding is separate. A6 v002 requires strictly positive intraperiod lows above the payer’s floor for each of the first 13 weeks, including inception, and nonnegative lows in all 61 monthly periods and subsequent tails. Test payer and currency, drawable resources, overlapping commitments, gross exposure, downside limits and Treasury evidence. A7 T08, F5 and the handover wording allow weekly equality and are excluded. [R03–R07, R14–R15, R28–R29, J12]

## Verdicts

The [test ledger](VERDICTS.csv) contains a separate finding, reversal, record, custodian, required fields and date for each material test. The [mapping](EXHIBITS/13_brief_mapping.csv) traces all eight inherited questions. The first missing record is the Sales Operations cutoff export, record A. No funding, release or commitment follows.

| Brief | Verdict | Decision consequence |
|---|---|---|
| L01 | unresolved | No identifiable positive-contribution order, irreversible date or fallback. |
| L05 | unresolved | Neither a shortage nor adequate protection established. No measured bottleneck. |
| L16 | unresolved | Incremental dated cash and the pre-fee value ceiling remain unknown. |
