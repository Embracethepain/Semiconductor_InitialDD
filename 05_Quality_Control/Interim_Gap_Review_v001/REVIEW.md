# Interim review of 112 research gaps

**Confidential · InnoLight Initial DD · v001 · 20 December 2026**  
Evidence cutoff 19 December 2026 inclusive. The original review covered 00 through A4 and B4a at `94d4ebb`. The follow-up used A5a and B4b at `4c6fe1c` as leads. The [Wave 5 recommendations](../WAVE5_REVIEW/REVIEW.md) remain pending.

[Explore all findings](GAP_REVIEW.html) · [Gap register](../../03_Registers/RESEARCH_GAP_REGISTER.csv) · [39 high-priority actions](PRIORITY_ACTIONS.csv) · [Submitted report](../../02_Research/Interim_Gap_Closing/v001/Interim_Research_Gap_Closing_Report.pdf) · [Workpapers](../../02_Research/Interim_Gap_Closing/v001/README.md)

**Four questions are answered within their original scope. Of the 108 unresolved questions, 39 are high priority.** The new evidence improves specific calculations, source attribution and the order in which to request records. It still cannot identify a profitable order that existing supply rights fail to cover, a discretionary optics purchase, or cash an identified entity can commit. Keep the current sourcing and commercial assumptions. Actual shortfall and demand remain unknown.

| Original priority | Closed | Partial | Open | Total |
| --- | ---: | ---: | ---: | ---: |
| High | 1 | 35 | 4 | 40 |
| Medium | 2 | 54 | 6 | 62 |
| Low | 1 | 9 | 0 | 10 |
| **Total** | **4** | **98** | **10** | **112** |

“Closed” means the specific question has a defensible answer, including a negative answer. “Partial” means evidence narrows the uncertainty but a deciding fact is missing. “Open” means the core fact remains unobserved, even if an adjacent data point improved. All four closures were originally low-confidence items. Of the 47 missing-information gaps, 40 are partial and seven open. All four conflicting records remain partial. Priority comes from the original review. Reported confidence comes from the submitter.

## What can now be used

| Question and PDF page | Supported conclusion | Remaining restriction |
| --- | --- | --- |
| **A3-09** · p. 17 · recovered sets | Count eligible complete sets before and after the change. At four components per set, 399 plus one recovers a set and 396 plus three recovers none. Eleven synthetic checks passed. | Apply order, approved serial, prior allocation and process limits. PMO-020 remains open for implementation. No actual recovery is evidenced. |
| **A4-04** · p. 42 · fee eligibility | Twenty synthetic tests establish when to suppress a fee, including a tie, a missing condition and a weekly cash breach. | PMO-026 remains open. Live inputs and independent workbook validation are still required before pricing. |
| **B2-07** · p. 48 · buyer model | The model fails. A fictitious currency leaves the ceiling unchanged, zero demand causes division by zero, and C32 shows savings after eligibility fails. | Keep B2-M01 withheld under PMO-019 until repaired and retested. The B4b-M01 rounding issue W5-05 is separate and unresolved. |
| **A2-10** · p. 60 · source trace | All 78 fields on routes A2-AR-09, 11 and 20 have trace notes. The 45 annual rows retain the original claim, assumption and source links. | Carry the field footnotes into any permitted export. Neither product adoption nor performance follows. The previous PMO-016 disposition stands. |

The [closure record](CLOSURES.csv) and [mapping to 19 PMO issues and five Wave 5 findings](CONTROL_CROSSWALK.csv) separate research status from remediation and approvals. The eight formal registers, assigned owners, tracker, gate log, original workbooks and releases are unchanged. No A5b or B5 launch, GB2 decision, investment, outreach or financial import follows from this review.

## Which records would change the decision first?

These eight checks are part of the 39 high-priority actions. The proposed functions and tests are planning aids. No request has been sent.

| Sequence | Evidence needed | Decision it would inform |
| --- | --- | --- |
| 1 · 00-01, 00-09 | Treasury should reconcile 13 weeks of unrestricted cash by paying entity and currency. Sales operations should identify the latest binding order revision, cancellations, price and contribution. | Establish the amount that could be funded and the profitable units at risk. Group cash and management order commentary cannot establish either. |
| 2 · A3-01, A4-03 | Match that order to a released bill of materials, eligible serials and enforceable existing allocations by customer freeze. Check written option expiry, qualification lead and acceptance date. | Only an uncovered quantity with a real deadline can justify comparing an additional right. A 26-week lead to 30 June 2027 implies 30 December 2026 as an illustrative start date. No such deadline is confirmed. |
| 3 · B4a-03, B4a-04 | Obtain a SURF call-off or successor lot with Nomios rights, and the Newport service order with terminal ownership, leased capacity and protected spare by path. | One framework operator and two reported destinations establish neither an open purchase nor an incremental unit count. |
| 4 · X-02, B2-08 | Reconcile the 38 held cases to group sales, nominated parts and replacement budgets. Compare a supported offer to the incumbent on the same route, service and switching terms. | Prove additional contribution after displaced sales and a buyer reason to switch. All 38 currently receive zero incremental credit. |

The four fully open **high** questions are A1-01 (enforceable supply floor), A2-01 (released architecture mix), A3-01 (net shortfall) and B2-03 (protected residual bandwidth). The six other open items are A1-03, A1-08, B1-04, B1-05, B4a-10 and X-07. Each has a specific remaining test in the register.

## Corrections and continuing limits

- **B1-04** · [Corrected E8.1 table](B1_E8.1_OSNR_corrected.csv). OIF B1-S23 p. 3, Table 1 at 193.700 THz gives **24.0 dB** for receiver E and transmitter C. Use this over the original 24.3 dB transcription. The other 48 entries agree. The table is anonymous and cannot establish a vendor's field reliability. Preserve the [original](../../02_Research/B1/v001/repository/data/E8.1%20OSNR.csv).
- **00-12** · The H1 cost bridge reconciles CNY 22,454.688m plus 171.863m of taxes and surcharges and 13.063m of inventory impairment to 22,639.614m. The China and international reporting bases reconcile arithmetically. Journal support and product margin remain unresolved.
- **A3-11** · The [transfer table](../../02_Research/Interim_Gap_Closing/v001/InnoLight_workpapers/A3-11_transfer_join.csv) links 630 physical cases. All 630 remain blocked for financial use. The 72 active substitutions lack verified cost and eligibility.
- **X-06** · The supplied access screen found no surviving directly linked dated external candidate for 67 of 596 retained claims, one for 334 and several for 195. It flags repeated source families on 27 claims. Treat these as verification priorities. A failed text extraction cannot invalidate an internal calculation, and multiple URLs can describe a single event.

## Traceability and verification

[Original 112 questions](Baseline_112.csv) → [submitted answers](../../02_Research/Interim_Gap_Closing/v001/InnoLight_workpapers/gap_register.csv) → [513 citation links](../../02_Research/Interim_Gap_Closing/v001/InnoLight_workpapers/gap_to_sources.csv) → [312 source entries](SOURCE_MAP.csv). Of the 312 keys, 308 link to a question. FDEC, J137, R42 and S090 are directory-only. URL matches help locate earlier records and do not establish independent support.

[Prior access exceptions](WAVE5_ACCESS.csv) · [Four original passage checks](PASSAGE_CHECKS.csv). Alternate official EU texts resolved two earlier access failures, including the procurement framework rule and the supplier security provisions with the Dutch correction. Buyer-specific applicability and the executed terms remain unknown. The other eight previously blocked links remain subject to the recorded attribution or discovery limits. Licensed originals unavailable to the reviewer remain transcription-only evidence. PMO did not independently verify every external URL.

Both original uploads and all 66 archive files match the [intake record](../../02_Research/Interim_Gap_Closing/v001/repository/RECEIPTS.csv). The 65 payload hashes match. Page checks located all 112 question IDs and 312 source keys in the 101-page PDF. A separate working copy reproduced the submitted control and scenario tables and the 131 buyer benchmarks without file differences. PMO inspected original B2 formulas and checked selected calculations against the submitted 13-case workbook log. The office-engine run itself was not repeated.

Run `python3 -B 05_Quality_Control/Interim_Gap_Review_v001/check_gaps.py` from the project root for the [offline checks](CHECKS.txt) at this revision. These checks cover files, reconciliation, sample arithmetic, references and restrictions. They do not execute the submission or reassess external sources. Retain v001 and record future evidence against the same question IDs in a new revision.
