# B5-M01 · Commercial thresholds and input definitions

**Use the workbook for break-even questions only.** No account, eligible order, acquisition budget, forecast, probability, recommendation to spend or approved hurdle. B5 v001. Evidence cutoff and model t0 are 19 December 2026.

## Reproduce the issued sensitivities

1. In [B5_thresholds.xlsx](B5_thresholds.xlsx), the two blue input cells Recovery!B4 and Channel!B4 control independent positive CNY million scales. Recovery uses a single cost at t0. Channel uses one year of level net billings. Invalid scale inputs suppress the dependent economics. The four discount rates are fixed sensitivities. The Cases tab is a snapshot of the eight unapproved tests, joined by B4b account.
2. Run `python MODELS/recalculate.py` from the package root to recompute the four numeric CSV tables against [assumptions](../ASSUMPTIONS.csv) with Python Decimal. Use `--write` only to regenerate a working copy. A workbook edit does not write back to the CSVs. The workbook shows 2028 cash in detail. [Annual CSV](../EXHIBITS/E10.3_annual.csv) includes all five start dates.
3. For an optional workbook rebuild, run `node thresholds.mjs .` inside a copy of MODELS with @oai/artifact-tool available. It uses view.json, a direct serialization of E10.2_accounts, prints the scale tests and writes sheet previews. The Python check requires no spreadsheet software. [verify.py](../verify.py) separately compares the saved workbook cells with the CSVs.

B5-M01 is the model ID. M0–M3 are business models, M01–M06 in the product tests are B2 engineering modes, and B4b-M01 is a separate, withheld sizing helper.

## Definitions for any later underwriting

**Unit and identity.** Hold service, endpoints, date, required availability and protection fixed. Construct a distinct obligation key using operator, unordered endpoints, service and overlapping period. Check for aliases, shared physical terminals, wholesale supply and offsets against current orders. Apply ASM-001, 008 and 028. Require G01–08 on that obligation and separate G09 release. Store each alternative in a separate path. Use actual matched sets of buyer, code, plant, lot and due date. A minimum of unrelated capacity totals cannot establish available units. Cover only protected shortfall, mandated renewal or true second-source rights. Keep an existing sale that moves channels in the comparator.

**Calendar.** With ASM-023, latest start is the earlier of specification freeze less its critical preparation path and need date less the path to acceptance. Include sample builds, vendor audit, code review, host and peer tests, retest queues, production, import and acceptance. Confirm activities that overlap. Preserve design-in, signed order, delivery, transfer of control, invoicing and collection as separate dates. A late outcome must use the next documented opening. The first receipt in the sensitivity is annual incremental free cash flow, distinct from first revenue.

**Price and contribution.** Use native currency per accepted module and a consistent scope. If starting with an actual net quote, skip every adjustment already embedded. Otherwise net ASP = gross unit quote × (1 − discount fraction) − expected credits, rebates and return reductions per unit. Match the return denominator to cost recovery. Exclude recoverable sales tax. For M2 resale and OEM supply use actual sell-in ASP, with downstream margin already outside group sales. For a true agency arrangement the group may sell directly and pay a separate commission once on the contracted base. A group acting only as agent recognizes its own fee. Assess control and the accounting for customer consideration separately. M3 recognizes only external consideration by distinct performance obligation. Avoid adding internal component profit or a carrier's bill. [ASM-010, 013, 025]

Variable good-unit cost includes materials, normal yield losses, conversion, incremental test, freight and duties on a consistent delivered basis. Reconcile statutory COGS by removing selling expenses from that subtotal where classified separately and adding appropriate factory fixed absorption and depreciation. Never subtract variable and absorbed costs together. Incremental cash contribution per accepted unit m = net ASP − variable delivered cost − separate fees − variable support − warranty cash equivalent. Reverse accounting provisions when replacing them with dated cash. Price ordinary returns once. Rebuild cohort repair, replacement, express freight, credits and recourse separately. Include payable penalties only once across warranty and service. [ASM-011–017]

**Route hurdles.** Apply [T1–T8](../EXHIBITS/E10.3_thresholds.csv). Single-period comparisons assume consistent currencies, titles, service and dates. For T2 use the smallest nonnegative integer strictly greater than the threshold with positive unit contribution. If the threshold is negative, zero new units can improve contribution through documented savings. Classify that improvement separately from access. For T3 let Qs be units transferred from the incumbent and Qn genuinely incremental units. At equal dates, common starting contribution m0, per-unit net savings s, concession d, incremental fixed cash K and other displaced contribution D, the difference is

```
Δ = Qn × m0 + (Qn + Qs) × (s − d) − K − D
```

With identical volume, no savings and positive concession, the difference is negative before any extra cost. With positive m0, equal timing and no other costs, keeping a fraction f of contribution on all units requires total volume greater than Qs/f to improve. T4 compares only the additional external service scope against a partner prime. T6 caps the **buyer's** unit price using undiscounted native 2027–31 all-in equivalent costs including reuse, leases and switching. Convert to the actual group's invoice and dated net cash. A lower buyer cost is not supplier revenue. Reject if buyer ceiling cannot cover the required price, absent a documented separately valued benefit.

**Conversion.** ASM-009 keeps design success, contractual nomination, drawdown, acceptance and failure conditional on the same path. Do not equate share with probability or multiply unsupported independent rates. T5 gives p* = [max(V0,VA)+K−VF]/(VS−VF), for positive success-minus-failure spread, with all amounts at t0. V0 and VA are comparator path values. VS and VF exclude common pursuit cost K. A strict advantage requires p greater than p*. At p* ≥ 1 no feasible probability clears. Negative thresholds clear financial parity even at zero success, subject to all nonfinancial gates. If VS ≤ VF evaluate both endpoints directly. Preserve common platform vetoes, technical failures and shared costs. No expected result without evidenced branch weights.

**Dated group and parent cash.** Apply MD01–18 separately for SQ (M0), ALT (best feasible alternative) and INIT under each of DN, REF and UP. Use the same demand, yield, competition, pricing and FX shocks. Include failed bids and qualification, retest, travel, nonrecoverable engineering, loaded staff, additional plant, lab equipment, shared fixed costs once, scarce capacity, terminations, partner concentration and displaced margin outside quantities already removed. Remove intragroup transfers. Deduct each procurement saving or protected shipment once across A and B. [ASM-014–026, 029]

```
Operating WC = AR + inventory + supplier advances + other operating assets − operating liabilities
FCFF = EBIT + D&A − unlevered cash tax − cash capex − increase in operating WC
       − other incremental investment + net recoveries
DF(t) = (1 + r) ^ (−actual days from 19 Dec 2026 / 365)
PV(path) = sum of FCFF(t) × DF(t)
Reported increments = PV(INIT) − PV(SQ) and PV(INIT) − PV(ALT)
```

Value full feasible paths. Compare both differences and report the lower one. Avoid selecting a different comparator each year. Add the late-2026 stub when relevant and disclose 2027–31 PV, post-2031 obligatory cash, recoveries and total separately. No reference perpetuity. Tax requires dated with/without entity schedules and support for loss use. Preserve native receipts and payments, dated CNY per foreign unit, actual hedges and treasury curves. Where necessary use the shared verified last spot convention with ±10% sensitivity, with no supplied FX level. Test monthly peak funding, minimum transferable downside cash and separate parent remittances after restrictions, minorities and withholding. The actual tax, FX and cash bridges are unknown.

**Unit sensitivities.** The recovery requirement is the unit entry outlay divided by the sum of remaining year-end discount factors at each rate. The only other flows are these annual receipts. Equal billings × (resale days − direct days) / 365 isolates receivables. A positive sign absorbs cash. Actual title, collection lags, inventory, supplier days and advances must replace it. The normalized ratios are independent checks and cannot be summed into an account case.
