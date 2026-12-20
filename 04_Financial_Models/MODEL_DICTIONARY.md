# Shared financial and operating definitions

**00 v001 · G0-D01 · 20 December 2026**

Use these definitions for the baseline comparison. No financial model, hurdle, budget or forecast has been approved. The [source definitions](../02_Research/00/v001/repository/data/E00.4_Dictionary.csv) remain unchanged. The contribution rule below supersedes the original wording.

## MD01 · Decision clock

Cut-off and provisional valuation date 19 December 2026. t0 = that date. ACT/365 fixed to Dec 31 each year 2027–31. Re-date actual close or stub cash flows explicitly.

No post-cut-off facts. Keep actuals and 2026E separate. Prior spend sunk except avoidable or transferable value. Do not lose late-December economics.

## MD02 · Currency

Nominal CNY m group perspective. Preserve transaction currency. CNY = native m × CNY per foreign unit. Use actual booking FX, period-average P&L/flows and closing stocks where appropriate.

Forward contract FX for hedged legs, dated treasury curve for residual. Absent curve use verified last business day on/before valuation date spot held flat plus ±10% sensitivity, labeled assumption. No FX supplied or implied here.

## MD03 · Entities

ENT00 group parent, ENT01–42 per Entities. Record contracting, production, tax, inventory, customer billing and remittance entity for each path.

Eliminate intragroup cash. Model consolidated unlevered cash and separate incremental parent distributions net of minorities, withholding, restrictions and funding.

## MD04 · Paths

SQ continuing operations plus enforceable programs and realistically timed plans. ALT best feasible nonproposal intervention. INIT precise proposed structure.

Use identical customer demand, technology and FX conditions. Deduct SQ and ALT separately. Confirm alternative feasibility and rerun if displaced capacity is worth more.

## MD05 · Scenario IDs

DN downside, REF reference, UP upside. Pair each with each path. Conditional reference has no implied probability. Unit of analysis = opportunity × entity × path × scenario × date.

Shared cases use common shocks for adoption, price, yield, competition, delay and FX. No averaging until weights and dependencies are evidenced.

## MD06 · Evidence

Preserve assignment IDs and resolve source aliases. Use A-LAS-001, B-COH-001 and B-LIT-001 only as hypotheses.

Unique new IDs per assignment, preserve origin and version. A-LAS-001, B-COH-001, B-LIT-001, C-PKG-001 and G-ORG-001. Add SKU, account, route and date before attribution.

## MD07 · Supply stage

Announced design → installed → operating tested → saleable good units → site, SKU and customer approved → legally allocated → delivered and collected.

Deduct yield, test, rework and existing allocations once. Translate good lasers into module sets by bill of materials, then constrain by demand, DSP, line and approvals.

## MD08 · Commercial stage

Development → sample → qualification → design-in → production → accepted shipment → recognized revenue → cash. Separate demonstration, nonbinding guidance, PO and guaranteed call-off.

Avoid stage jumps. Price by customer net of rebates. Value acceleration as early margin less later reversal and cannibalization. Record partner and internal pipeline overlap.

## MD09 · Contribution

Contribution before depreciation and working capital equals net sales less variable manufacturing, support and displaced contribution, plus verified procurement savings only when excluded from unit cost. A cost fall from 10 to 8 produces +2 once. Never add 2 to the saving already embedded at 8.

Separate unit × net ASP and good-unit cost builds upstream. Enter loss avoidance only once across A and B. Eliminate transfers and allocation-only overhead.

## MD10 · Taxes

Incremental unlevered cash tax = difference of with/without entity tax schedules, incl tax depreciation, loss use, withholding and credits at actual dates. Positive cash outflow in template.

No immediate loss shield without utilization. S036 Q11 group 13–14% expectation is context. No universal marginal tax or parent benefit assumed.

## MD11 · Working capital

Increase in operating receivables + inventories + supplier advances + other operating assets less increase in operating liabilities. Exclude cash, financing, income taxes and capex payables.

Trade proxy = AR + stock − AP. Do not also expense advances or payables already in cash capex. Model release only when collectible and usable.

## MD12 · FCFF

EBIT + D&A − unlevered cash taxes − cash capex − increase in operating working capital − other incremental investment + net recoveries. Exclude interest, debt proceeds and dividends.

Include engineering, tooling, qualification, warranty, integration, termination and stranded costs once. Cash leases as operating costs throughout or rebuild consistently. PRC OCF less purchases is a historical proxy.

## MD13 · Equity / rights

Minority positions require a separate investor cash schedule for subscriptions, calls, dividends, exit net tax and enforceable side rights. Show operating benefit net of its transfer price separately.

Do not consolidate associate EBITDA or count enterprise FCFF and distributions together. Reconcile enterprise to equity, minority and accessible parent cash. Match discount basis to stream.

## MD14 · Uncertainty

8%, 10%, 12%, 15% nominal CNY sensitivity only. PV = Σ CFt / (1 + r)^ACT/365. Use explicit failure branches and recoveries with or without probabilities, not an added premium for the same risk.

No board hurdle identified. Record execution risk once. Separate FX and remittance stresses. Show peak cumulative funding and worst month independently of PV.

## MD15 · Horizon

Five years, no perpetuity in reference. Enter evidenced net salvage, working capital release and closure once. Extend contractual payments, stranded costs or supported long lives explicitly.

Report 2027–31 PV, extension PV, total and residual value share separately. Never extend only the proposal. Post-2031 exposures remain open until reconciled.

## MD16 · Source status

VF verified document or arithmetic, SI supported inference, WH working hypothesis, MA model assumption, U unknown. M marks management or company assertion. S substantiated, C conditional, X contradicted, I insufficient evidence.

VF/M substantiates that the statement was made. It does not verify customer economics. Blank numeric inputs remain unknown until supported. Enter explicit zero only with evidence or named assumption.

## MD17 · Liquidity

Monthly transferable cash by entity and currency after restrictions, local minimum, operating plan, capex, tax, debt, investor claims, buybacks, dividends, fund calls and signed payments, plus confirmed drawable facilities where lawful.

Take minimum feasible cash across months and downside cases after permitted transfers. Count each payable and matched payment once. Unconfirmed proceeds eligibility or unsupported floors block a discretionary amount.

## MD18 · Score and reverse

Require both incremental NPVs, timing, downside exposure, minimum liquidity and approval path. Reject unsupported volume and control. Evaluate staged pilot, renegotiation and deferral.

Break-even level annual incremental FCFF = upfront cost / sum(discount factors) if no other flows. For units divide PV costs by PV contribution per recurring incremental unit conditional on qualification.

## Mapping B1 to the group comparison

B1 A02–A09 use USD, an end-2026 base and annual periods. Preserve native transaction amounts, convert each cash flow at the documented rate, and discount from 19 December using actual dates. A 31 December 2027 payment has an exponent of 377/365. Use Q → SQ, A → ALT and N → INIT under each of DN, REF and UP. Retest the best feasible ALT by scenario. Report both differences and the lower of them. A positive result versus SQ alone is insufficient.

Keep buyer TCO separate from group cash flows. A15 screens conversion against Q only. Include failure costs, displaced alternatives and any trial cost once. Use no probability without evidence. A1 protected units require the same underlying lot across the rights, qualification and delivery ledgers. A minimum of unrelated totals is invalid. Count the margin on one protected shipment once across A and B.
