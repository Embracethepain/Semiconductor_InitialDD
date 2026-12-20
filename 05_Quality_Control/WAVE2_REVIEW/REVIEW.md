# A2 and B2 integrated PMO review

**Decision for Franz · 20 December 2026 · Confidential · Evidence through 19 December 2026**

**Recommend conditional acceptance of both v001 submissions for screening.** A2 identifies the supply questions worth testing. B2 identifies who might make a purchasing decision. Neither establishes an investable gap. Both remain **SUBMITTED**, with no release to A3 or B3.

| Proposed decision | Evidence suitable for a scoped handover | Boundary |
| --- | --- | --- |
| **A2 · ACCEPTED_CONDITIONAL** | Prioritize the weakest optical path for silicon photonics continuous-wave (CW) sources and timely approval of 200G-per-lane electro-absorption modulated lasers (EMLs). Test the build with the earliest substitution deadline first. | Release engineering cases separately from business scenarios. Actual parts, purchasing units, usable yield, protected deliveries, shortage and value of control remain unknown. |
| **B2 · ACCEPTED_CONDITIONAL** | Test one 100 km service carrying two 400GE clients through a wholesale carrier operating an open line system and its equipment approver. These are two roles in one potential purchase. | Seven situations are conditional, one unresolved and three excluded. None shows demand, fit, incremental access and differentiation together. No account, geographic rank or sales volume qualifies. Hold the live cost model. |

**Approval requested.** Accept each assignment within these limits and authorize PMO to prepare and release the scoped v001 inputs listed below after applying the corrections. Either decision can stand independently. No critical defect requires redoing either study. [Five findings](FINDINGS.csv) assign four material controls and one minor traceability correction. [Twelve reconciliations](RECONCILIATION.csv) preserve the earlier position, new evidence, proposed treatment, affected assignments and slides.

## 1. What changes when the workstreams are combined

**One service can need fewer modules without reducing the number of laser oscillators.** The 100 km example fixes 800 Gbit/s in each direction as two 400GE clients. With one fully equipped path, two 400ZR wavelengths use four modules. A suitable 800ZR aggregate alternative uses two. Under A2's illustrative transmit and local oscillator sharing choices, the ranges meet at four. One oscillator in each of four modules equals two in each of two modules.

| B2 service variant | Modules for one path | Illustrative A2 route | Oscillators for both ends | Two fully equipped paths |
| --- | ---: | --- | ---: | ---: |
| M03 · K2 split 400ZR | 4 | AR-19, 1–2 per module | 4–8 | 8–16 |
| M03 · K3 peer or K4 P03 aggregate 800ZR | 2 | AR-20, 1–2 per module | 2–4 | 4–8 |
| M06 · K6 proposed 20 km LR2, separate comparison | 2 | AR-22, 2–4 per module if two carriers | 4–8 | 8–16 |

For B2-CLM-037, describe the change as **equipped module positions**. Both service endpoints stay fixed. The [eight variant calculations](SERVICE_BRIDGE.csv) are PMO sensitivities using A2-ASM-008 and B2-ASM-003/005. Actual oscillator sharing, part numbers, customer acceptance and source purchases are unknown. K3 and K4 are alternatives. K5 ER1 has no assumed 400ZR mapping. The OIF single-wavelength 10 km 800LR example does not validate the proposed 20 km LR2 design. A2 and B2 confer no cross-release on each other.

**Decision consequence.** Count one underlying service by operator, unordered endpoints, contractual obligation and overlapping delivery interval. Compare routing, mapping, wavelength plan and protection within it. Deduplicate the operator, OEM, tenant and reseller. Count shared physical equipment once. Only accepted incremental allocations could enter the supply case. Reconcile displaced units and common lots before recognizing any joint benefit in A6, B6 or D1.

## 2. A2 passes the technical screen

| Prompt and slide test | PMO finding | Use or reversal condition |
| --- | --- | --- |
| **E3.4 · Architecture, unit and substitution** | 27 designs link to the released A1 context. For one local 1.6T DR8 endpoint, AR-08 has eight EML sites. AR-09 uses 8, 4 or 2 modeled CW emitters. AR-10 and AR-11 give eight EML sites or 8, 4 or 4 CW emitters for dual FR4. Equal-color sharing preserves four wavelengths. | A2-SRC-001 p11 and 018 p4 establish technology choices. The supplier draft 008 pp89–90 gives an example. Management withheld the grade in 017 p5 Q17. Require the exact customer revision, power plane, wavelength and bill of materials. |
| **E3.5 · Criticality** | 22 control points separate technical need, exposure, substitution, qualification, future relevance and consequences. The prospectus reports at least three qualified suppliers per key category and no material supply-chain issues through 14 July. The November issuer update says stocking helped address tightness. | The strongest rival explanation is adequate existing cover. Reduce priority when a timely approved equivalent exists. Escalate a different constraint if matched lots isolate attach, electronics, thermal or yield losses. Category-level statements leave part-level coverage open. |
| **E3.6 · Timing and ranges** | 81 cases reproduce 405 annual rows and 21 switch rows. They repeat physical intensities over 2027–31. Engineering DN can give the **highest** count. A2-AR-09 DN = 8, UP = 2. | Keep the engineering case independent from the common market scenario. Carry a separate program calendar. A2-SRC-005 p4 Q7 and 024 p6 Q19 describe expectations for NPO and 3.2T. Adoption, annual orders and qualification remain unknown. |

**Physical challenge.** At the same assumed hot, aged facet, moving from 70 to 100 mW adds 1.55 dB. Doubling fan-out costs 3.01 dB before excess loss, leaving a **1.46 dB deficit**. With 70 mW, a four-way split and a draft 1.5 dBm optical modulation amplitude requirement, combined debit must stay within 10.93 dB. Test the weakest branch and end-of-life margin. The draft comparison and rejected reductions in A2-SRC-059 slide 6 and 060 p21 justify sensitivity testing only.

**External illumination.** Of four static reference cases only A2-PWR-04 has a positive-width passive loss interval, 0.5–3.0 dB. A full permitted 1 dB peak coincident with the high corner would raise the floor to 1.5 dB. This added stress leaves the priority unchanged. Require measured startup, thermal and link limits with the nominated host. The 6.4T integrated engine and separate ELSFP in A2-SRC-054 pp1–2 do not establish a paired design. See [model tests](MODEL_TESTS.md).

**Implication for Slide 3.** Test CW margin and EML release timing before sizing residual exposure. A3 owns the conclusion. For Slides 5, 6 and 13 carry only capability tests, unit definitions and activation conditions. Existing supplier development, contracts, stocking and announced plans belong in the forward status quo. Test the fastest approved alternative, including a released SiPh build where interchangeable. Keep PMO-012 open. No protection is inferred from general advances or from the pooled 94.6% revenue share.

## 3. B2 passes the procurement screen with no qualifying segment

| Prompt and slide test | PMO finding | Use or reversal condition |
| --- | --- | --- |
| **E8.4 · Demand and product fit** | 14 applications and six modes separate local traffic from cross-site training, inference, replication and ordinary DCI. A service needs dated coincident traffic above usable protected headroom or a replacement trigger. M03 is the first test. M04 native 800GE and M06 LR2 remain separate. | Confirm endpoints, route loss, dispersion, host mapping, latency, protection, support and upgrade date. Existing headroom, a managed wavelength or supported direct detection can remove the need. |
| **E8.5 · Buying roles** | S01 and S02 form the first pair to investigate. S03 and S05 follow where cloud operators light their own fiber. S04 needs delegated authority. Trace S06 and S09 upstream. Hold S08. Exclude S07 passive landlord, S10 service only and S11 closed route at the stated boundary. | All eight unexcluded situations lack a confirmed buyer, incremental access and demonstrated advantage. A dated purchaser, qualified code, unresolved need and measured edge over the best feasible alternative could change the result. |
| **E8.6 · Purchasing chain and costs** | Five documented edges, eight generic inferences and one unknown across 14 edges. Nine gates and 12 record sets support later verification. EXATEL's use of a competing 400G solution shows that an operator can choose across router vendors. It also shows an incumbent can satisfy the need. | CoreWeave's fiber and hardware obligations and separately filed substitution limits illustrate how contract terms divide authority. Obtain the actual order, approval rights and support obligations. Treat G01–04 as screening, G05–08 as validation and G09 as later reconciliation. |

**Correct B1 before handover.** B1-CLM-008's supporting text calls 6 and 11 ports. The original OIF diagram identifies **diagram positions** for 8×100GE above and 2×400GE below. Physical port IDs remain unknown. Later Junos guidance limits neighboring port configurations. It cannot establish the demonstration setup. Keep the 3.2 dB anonymous receiver spread in B1-CLM-036 unassigned. The aggregate demonstration supports testing M03. It gives no production approval or native 800GE result.

**Buyer economics.** The peer labels imply ceilings of 4 × 18 = 72 W versus 2 × 29.5 = 59 W. The 13 W difference between two maxima cannot establish measured savings or InnoLight power. A cheaper incumbent, an existing fiber pair with no avoidable expense, or stricter protection can reverse the comparison. B2-M01 reproduced parity with synthetic inputs but failed input controls. Use the [equations and static examples](MODEL_TESTS.md) only.

**Preserve the commercial baseline.** FY2022 coherent shipments and the April 2024 overseas sales statement remain in the status quo. Compare existing teams with an approved partner route and a defined incremental intervention. An already planned partner belongs in the baseline. Customer D less all distributor sales gives conditional direct-classification floors of CNY 1,112.5m in Q1 2026 and 3,836.9m in FY2025. Neither identifies the end buyer or coherent sales. Keep PMO-013 and PMO-014 open. No aggregate margin or local USD valuation transfers to product economics.

## 4. The four notices sharpen the legal screen

The [original notice log](FEDERAL_REGISTER.csv) resolves B2 PDF retrieval exceptions 2, 6, 4 and 5. The original submission retains its historical retrieval record. The notice PDFs and API excerpts represent the same underlying acts.

- **15 May · FCC 26-28.** The FCC proposed changes to recognition of laboratories, certification bodies and accreditation bodies in certain territories. Check whether a final rule applies to the equipment, test facility and date. The proposal alone supplies no exclusion.
- **10 June · 91 FR 35194.** The DoD notice names Zhongji Innolight Co., Ltd. under §1260H. H82 p47 reports inclusion on 8 June and disputes the basis. The notice verifies the published designation. The allegations and current status require separate assessment.
- **10 November and 16 December.** The removals concern WuXi AppTec and Novogene respectively. Split B2-SRC-033 into two dated records at publication. Neither document removes InnoLight or establishes the complete list history.

PL 118-31 §805 as amended by PL 119-60 §845 distinguishes covered direct DoD contracts from 30 June 2026 and contracts including covered goods or services and certain DoD financing from 30 June 2027. Section 1821 addresses statutory commercial clause lists. Counsel should check the actual entity and control chain, relevant list and date, operative clauses, procurement or financing type, pre-existing contracts including renewals, third-party connections, component treatment, flow-downs and waivers. Flag unresolved routes before ranking and resolve eligibility at G05. These checks supply neither general private-sector clearance nor a market-wide prohibition.

## 5. Proposed handover after approval

| Recipient and status | Proposed v001 inputs and limits | First decision to support |
| --- | --- | --- |
| **A3 · BLOCKED** | 00 + A1 + A2. Apply W2-01 and W2-02. Carry E3.4–6, source links, assumptions, unit definitions and the 82-field coverage template. Keep alternative designs separate. | Match dated customer codes and qualified good units to distinct, usable and timely lots after existing protection and substitution. Where inputs fail, state the break-even coverage threshold. GA1 follows A3. |
| **B3 · BLOCKED** | 00 + B1 + B2. Apply W2-03 to W2-05. Carry corrected demo scope, E8.4–6, notice log and static buyer tests. Separate location from specification, qualification, purchasing, seller, manufacturing, payment and support jurisdictions. | Determine preliminary accessible routes and the best alternative. Preserve exclusions and unknowns. GB1 follows B3. Revisit B2 at GB2 with account evidence and again at GB3 with economics. |

The two assignments can proceed in parallel once separately released. G0-D02 covered A2 and B2 only. The [tracker](../TASK_TRACKER.csv) records the submissions. Approved registers, model library, gate decisions and specialist outputs are unchanged.

**Review coverage.** [Proposed scope for all 168 claims](CLAIM_SCOPE.csv) · [Audit record](MODEL_TESTS.md) · [30 original checks](ORIGINAL_CHECKS.csv) · [13 shared sources](COMMON_ORIGINS.csv) · [A2 citation map](A2_SOURCE_LINKS.csv) · [Offline test results](CHECKS.txt). This is a risk-based review of original sources and all structured references. It does not independently certify all 168 claims, current legal status or customer-specific performance.
