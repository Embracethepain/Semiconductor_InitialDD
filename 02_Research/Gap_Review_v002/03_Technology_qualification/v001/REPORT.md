# Which lasers can the released design use?

**Zhongji InnoLight · 300308.SZ · Review 03 · Confidential**  
Evidence available through **19 December 2026**. Review performed 21 December 2026. Individual records and calculations are keyed to CLAIM_TRACE.csv. R identifiers describe the project record. P identifiers describe public sources. M identifiers label model assumptions.

## 1   Decision and population

**No configuration can be verified for a particular customer release. Usable quantity and date remain unknown.** The earliest break is the missing order and release link. The evidence supports neither a technical rejection nor a finding that supply is adequate. No gate change or commitment is proposed. [C01–C04, C17]

Review 01 targets firm orders due in Q1–Q2 2027. The pinned project contains its assignment. I found no populated selected-order return in the inspected material. The A7 order file has 16 proposed fields. Every value, evidence reference, signer and as-of cell reads Unknown. The eight A6 requirements are hypotheses. All 22 control residuals read Unknown. These are control points, not 22 shortages. Zero order lines could be linked, the total number of actual orders is unknown and no coverage percentage can be calculated. No case ID, buyer, site, acceptance week or replacement order was invented. [C01, R00, R05, R11–R15, R29]

**First decisive record.** Procurement and the account owner hold the net PO schedule. Design authority and customer quality hold the matching release row. One redacted join needs the issuer and buyer tokens, order line and amendment, net accepted units, due week and time zone, SKU and reach, module and BOM revisions, manufacturing and test line, ECO effectivity, approved parts and alternates, allowed mix, change freeze and buyer signature. Records must have been available by cutoff and cover the required build. This would select a branch for testing. Technical and on-time supply evidence would still be needed. [T01–T02]

### The strongest case for existing cover

InnoLight reports shipping 1.6T DR8, largely covering 2027 demand from major customers with orders, domestic and foreign CW sourcing, and DSP bookings close to demand. It reports at least three qualified suppliers per key material category. Existing coverage could therefore be sufficient. Supplier-category breadth cannot specify three qualified sources for a particular wavelength and plant. The disclosed five production bases and 86.6% aggregate Q1 datacom utilization say little about a specific hot-test slot. [P02–P03, P06, P22, C05]

The opposite risk is credible too. Shijia reported 85,274.71 ten-thousand RMB of 100 mW CW DFB orders as of 30 November, with a window into October 2028. Its separate filing describes stable batch yield. A booked supplier may have little free material. Neither statement identifies these lots, the buyer or a released grade. Sumitomo reported manufacturing issues at higher utilization. Neither supplier supports a program-specific yield haircut. The unresolved variable is the intersection of exact-grade technical pass, legal availability, allocation and receipt before safe intake. [P19–P21, C09]

## 2   Order-specific decision tree

The FY2025 product table distinguishes two 800G lane plans and describes both 1.6T platforms. Q1 revenue pools 400G, 800G and 1.6T. Dividing 18,447,604 by 19,496,398 thousand RMB gives 94.6% to one decimal place. The April “above half” SiPh comment has no separate DR8 unit denominator. The 1.6T industry example of four CW sources is one possible split. It supplies no installation probability. [P01–P02, P05, P14]

| Alternative for one local endpoint | Driven EML sites if selected | CW emitters if selected and split works |
|---|---:|---:|
| 800G DR8, eight 100G lanes | 8 × 100G | 8, 4 or 2 |
| 800G dual 400G FR4 | 2 × 4 at 100G | 2 or 1 of each color |
| 800G DR4, four 200G lanes | 4 × 200G | 4, 2 or 1 |
| 800G FR4, four 200G lanes | 1 × 4 at 200G | 1 of each color |
| 1.6T DR8, eight 200G lanes | 8 × 200G | 8, 4 or 2 |
| 1.6T dual 800G FR4 | 2 × 4 at 200G | 2 or 1 of each color |
| 1.6T two DR4 groups | No separate driven variant assumed | 8, 4 or 2 within isolated groups |

These mutually exclusive engineering screens use E3.4–E3.6. None is assigned to an order. AR numbers refer to the prior architecture map. K is the assumed number of paths per active source. For each compatible color or isolated group count ceil(paths/K) and sum. Do not mix across banks without explicit permission. An asymmetric dual-bank design needing two emitters of one color and one of three others would use five only if optical isolation, mixing, shared power and a five-source drawing are released. For arrays, map the usable sites on each package to the actual bank and lane plan before rounding. Exclude defective arrays according to their disposition. A driven site count alone cannot price or size purchase lots. Remove the displaced route once on a switch. [C03, M01, R06–R11, R31–R32]

**Scope.** None of the candidate routes is confirmed applicable. Skip CW split tests on a driven EML design, skip FR4 bank tests for parallel DR, and skip 200G EML qualification for 100G or CW lanes. An EML FR4 route still needs matched colors. Coherent gain or tunable sources, integrated NPO, external CPO light, multimode VCSELs, XPO, 3.2T, LR demonstrations and 400G EMLs are outside the scoped DR/FR screen. Shared InP, epi, tools, packaging and test are common constraints, never extra module demand. [R06, R08, R11, R29]

## 3   Optical audit

**Required planes.** Let F be the guaranteed source facet at qualified hot end of life and T the released module transmit reference plane. Neither is documented for the order. The screen uses a hypothetical F-to-T transfer. For each lane i, state s and allowed split k, define a signed conversion from incident CW at the modulator to the difference between outer optical levels. Use a single calibration chain. [T03, T09, M02]

    Dpath = input attach + excess splitter loss + weak-branch imbalance
          + route/mux + output coupling + connectors inside T
          + independently measured reflection penalty
    OMAouter_i(T) = 10 log10(P_F_hot_EOL_mW) − 10 log10(k) − Dpath − Dmod,OMA
    margin_i = OMAouter_i(T) − signed minimum_i(Q) − agreed reserve − unabsorbed uncertainty
    average_i(T) = 10 log10(P_F_hot_EOL_mW) − 10 log10(k) − Dpath − Dmod,average

All deductions are in dB. OMAouter is the outer-level power difference expressed in dBm. Average launch uses a separate measured modulation transfer. If a launch trace already includes a loss, start at that trace or remove that loss from the bridge. Do not subtract age twice. Include feedback by direct stressed measurement if a scalar reflection penalty is invalid. Fiber and connectors beyond T belong to the separate link test. Evaluate the minimum across actual joint conditions and lanes against the signed reserve. Also check cold beginning-of-life maxima, average launch, overload, RIN, isolation, polarization, spectra, power dissipation, eye and dispersion limits and system errors. The actual weakest lane cannot be named. [C06, R09, R14]

**Illustrative sensitivity only.** Fan slide 6 at max(TECQ,TDECQ) = 2.5 dB implies a 1.5 dBm DR and 2.4 dBm FR4 per-lane draft comparator. The rejected DR and FR4-500 reductions do not establish a signed final limit. The two receiver studies neither measure transmitter losses nor support adding their receiver margins to a launch budget. No such draft limit is imposed on 800G. [P07–P10, M02]

| 1.6T comparator | k | Ideal split dB | Other debit ceiling at 70 mW | At 100 mW |
|---|---:|---:|---:|---:|
| DR8 | 1 | 0.000 | 16.951 | 18.500 |
| DR8 | 2 | 3.010 | 13.941 | 15.490 |
| DR8 | 4 | 6.021 | 10.930 | 12.479 |
| Dual FR4 | 1 | 0.000 | 16.051 | 17.600 |
| Dual FR4 | 2 | 3.010 | 13.041 | 14.590 |

Other debit includes modulation, all remaining losses and reserve. At four-way DR and a hypothetical guaranteed 100 mW, 11, 12.5 and 14 dB leave +1.479, −0.021 and −1.521 dB. Break-even for the middle point is 4 × 10^((1.5 + 12.5)/10) = 100.475457 mW. The sign changes with unmeasured loss. A 70-to-100 mW increase recovers only 1.549 dB of a 3.010 dB doubling cost. No scenario declares production suitability. [C14, M02–M03, R10, R21]

**FR4.** Use the two-bank description only as a topology screen. The undated page P23 is excluded from cutoff evidence. P09 gives candidate 200G wavelength windows around 1271, 1291, 1311 and 1331 nm. For every lane, compare minimum observed wavelength less uncertainty to the released lower edge and maximum plus uncertainty to the upper edge across temperature, drive and age. Require simultaneous side-mode suppression, mux loss, adjacent-channel leakage and link pass. A8 claims >100 mW at 1311 nm and >70 mW across the grid. The stronger figure cannot be applied to all colors. The full 100 mW row is a sensitivity. Neither nominal 1310 versus 1311 nor a nearby catalog bin proves equivalence. [P09–P11, C07, T04]

**EML.** Lumentum HL13E1CP00-Ln describes 115 GBd single-ended PAM4. Mitsubishi ML7CP73 lists a bare die at +50 to +60 °C case. A different module's case range cannot certify or disqualify that device. A measured die, case and junction thermal map with the actual cooling path is missing. Yuanjie described 200G validation while Dongshan reported 200G volume production at a different source. Its cumulative use statistic relates to 100G. Product availability is plausible. Exact interoperability and lot access remain open. [P12–P13E, P16–P17, C08, T06, T08–T09]

## 4   Quantity, yield and the first binding stage

**Named cohorts.** He reports 86 pieces × 8 lanes × 3 temperatures. Fan reports 32 × 8 × 3. These are correlated receiver observations, with no matched wafer starts, manufacturing rejects, rework or end-customer acceptances. They are unsuitable yield denominators. No linked production cohort from incoming grade through accepted module was supplied. No numeric yield, confidence level or reject allowance has been imposed. [P07, P10, P21, C09]

Reconstruct each lot with unique starts, stage entrants, first passes, rejects, holds, censoring, salvaged units, repeat failures and final acceptance by required date. Use the same cohort and exposure. For a closed sequence without salvage, multiply conditional passes only where each denominator is the preceding passing population. This telescopes to final unique accepts divided by starts. With repair, use unique accepted outcomes and actual consumed pieces. Reworked successes count once while repeat test hours still consume capacity. Keep grade loss upstream of screened stock. Measure simultaneous FR bank pass on actual assemblies rather than multiplying marginal color yields. [R09, R14, R20]

For independent units at the specified exposure, an exact one-sided pass-rate lower bound is the alpha quantile of Beta(passes, starts−passes+1), with zero for no passes at positive n. For zero failures the corresponding failure upper bound is 1−alpha^(1/n). Missing n or alpha leaves the estimate unknown. Use the release's prescribed plan. Correlated lots require independent lot-level replication or a validated cluster model. Failing and delayed cohorts must be retained together when stressing repeat time and yield. A confidence bound on mean yield cannot guarantee delivery in a given week. [T08, T10, R14]

**Weekly need.** Weekly_01.csv covers the 181 days from 1 January through 30 June in 27 clipped ISO weeks, including 1–3 January in 2026-W53. These are calendar buckets only. Rebase to the actual customer time zone and material issue calendar. For the selected route and grade g, let a be approved good units consumed per matched start, S additional spares at this stage, Q net acceptances required and y downstream acceptance per start. For fully consumed kits use [M04, R05, R09, R15]

    Nlo = a × ceil(Qlo / yhi) + Slo       Nhi = a × ceil(Qhi / ylo) + Shi
    L = max(0, Nlo − Chi)                  U = max(0, Nhi − Clo)

For salvageable components use measured net issues per acceptance instead. Do not charge a reserve in both S and C. Bounds require supported inputs in matching units. A nonpositive lower yield gives no finite high need for positive Q. Compare coherent states and actual feasible allocations before aggregating. A positive L identifies potential physical exposure. U = 0 excludes that shortage under evidenced bounds. If L = 0 < U, or a required bound is missing, the test remains unresolved. [C09, M04]

**From stock to accepted units.** Union receipts and opening stock by unique serial. Resolve overlapping identifiers before assignment. Intersect qualification, approved process, lot disposition, enforceable unclaimed rights, lawful route, useful life, time and customer eligibility. Exclude earlier commitments, defects, held stock and expired lots once. Trace common wafers, reactors, fabs, test lines and permits across sources. Loss of a common root removes all affected serials simultaneously. Stock carry follows physical consumption and scrap. Reconcile held and repaired material separately. [C04–C05, R16, R20]

Within unrestricted bins, complete sets = min over g of floor(eligible units_g / a_g). Leftover_g = eligible units_g − a_g × sets. With mixing or allocation restrictions this is an upper bound. Enumerate permitted complete combinations and maximize whole kits subject to each serial being used at most once across orders, weeks and alternatives. Reserve any senior claims first. Validate the candidate marginal color by resolving the same allocation with exactly one eligible extra serial. [T05, C13]

| Arithmetic check | Before | After | Change |
|---|---:|---:|---:|
| 399 + 1 at four per set and cap 100 | 99 | 100 | +1 |
| 396 + 3 at four per set and cap 100 | 99 | 99 | 0 |
| A/B/C/D 9900/10100/10000/10000, one per color, add one A | 9,900 | 9,901 | +1 |
| Same pool, two per color, add one A | 4,950 | 4,950 | 0 |
| One each, add 100 A, test cap 9,940 | 9,900 | 9,940 | +40 |
| One each, permitted exchange of 100 B for 100 A, same cap | 9,900 | 9,940 | +40 |

One each leaves [0,200,100,100] initially and [0,199,99,99] after the extra A. Two each leaves [0,200,100,100] then [1,200,100,100]. A through D are anonymous method inputs. None maps to an actual wavelength. Extra supply gains zero over a feasible swap in the capped example. Common defects, a prior claim or a missed freeze can remove all benefit. [C13, C15, M05–M06]

For each order and week, fix the staffed tester-hour envelope. Subtract maintenance, earlier bookings, samples and retests once. A homogeneous cycle gives floor(60 × remaining hours × qualified parallel sockets / minutes per cycle) starts. Share tester minutes across products and use actual cycles for partial loads. Cap by components, DSP, other kits, attach and test before applying remaining conversion. Constrain shipments, arrivals and customer acceptance separately. Compare the same orders under the same shocks and priority rule. Reallocate consumed kits in each world. Report displacement and catch-up, including negative deltas. Only additional accepted units on time support physical recovery. Cash remains with 01. [R20, T12]

## 5   Can a switch arrive in time?

A listed identical alternate still needs active scope, lot trace, receipt and inspection. Unapproved vendor or fab changes can reopen process and customer qualification. A changed die or driver reopens electrical and optical margin. A full redesign changes the code and can restart reliability, firmware, tooling and system validation. Even largely reusable equipment can require coupling and test changes. The historical Suzhou program ended after initial internal clearance and delayed customer certification. No schedule or price transfers. [P04, P18, R07, C10]

Qualification_path.csv records the required dates for five paths. For step j use the latest of its actual readiness, booked slot and predecessor finishes, then advance by its evidenced duration on the appropriate calendar. Use completed evidence for a valid predecessor, never zero-duration defaults. Parallel legs take the later finish only if resource and protocol permit. Add fault isolation, corrective work, fresh sample lead, re-queue, repeat exposures and buyer re-review on each affected branch. Retain the same shared failure in the yield case. For both earliest and stressed schedules work backward from each binding milestone. [R05, R15, T11]

    Last safe start = earliest of right expiry less execution,
                      customer freeze less remaining change path,
                      last safe intake less remaining supply path,
                      acceptance due less remaining end-to-end path.

Use each calendar once. Omit a deadline only if inapplicable by record. Intake must allow remaining assembly, burn, test, freight and acceptance. A dated alternate needs approval by freeze, legal release and arrival by intake, then a constrained build and buyer acceptance before due. The actual bottleneck and slack are unknown. [C10]

**Timing screen.** A generic six-month qualification starting on 19 December 2026 ends 19 June 2027, 80 days after Q1 and 11 days before Q2 ends. The 18-month endpoint is 19 June 2028. The separate one- and two-year high-end examples end 19 December 2027 and 2028. These calculations exclude time outside qualification. They do not date a customer program. A previously approved or advanced source could be earlier. The sector ranges cannot rule it out. [C16, M07, P15]

## 6   Provenance and verdicts

The local work branch was older than the requested gap review. READ_LOG.csv names the inspected paths at the pinned gap review and current main. SEARCH_LOG.csv records the unauthenticated Codex search failure, HyperResearch use and public search limits. Public originals were checked at the indicated pages. Web metadata cannot guarantee historical page identity. The undated catalog is isolated. The later project reviews inform controls and methods only. Duplicate filings, catalogs in translation and reused project citations count as one origin. [R00–R05, C11–C12]

The administrative record keeps A2 and A3 releases scoped, A5a ready and A5b through A7 blocked. GA1's sequencing exception applied to A4 only. GA2 and GA3 remain unstarted. A6 v002 is a mechanical correction. Wave 8 requests remain pending. No new spending, work authorization, qualification, commercial action or project edit follows. [C11–C12]

**Material tests.** T01 order, T02 release, T03 DR, T04 FR optical, T05 FR recovery, T06 EML, T07 stored lots, T08 life, T09 link, T10 cohort, T11 timing and T12 incremental output are each **unresolved**. Test_register.csv gives each owner, criterion, minimum record, timing and reversal. Method_verdicts.csv separately identifies supported and contradicted propositions. Reproducing the arithmetic is supported. The assertion that extra lasers necessarily yield an additional accepted product is contradicted by counterexample. No actual part failed a documented test in the reviewed population.

| Brief | Verdict | What could change the decision |
|---|---|---|
| L02 | Unresolved | T01–02 plus dated stock controls identify the released order and per-grade requirement. |
| L06 | Unresolved | T03 and T09 demonstrate every signed limit on the applicable DR8 lane map. |
| L07 | Unresolved | T04–05 and T09 establish compatible released banks and marginal accepted units. |
| L08 | Unresolved | T06–12 as applicable show an exact alternate with repeatable yield, approval and stressed receipt in time. |
