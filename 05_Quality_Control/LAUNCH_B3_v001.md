# B3 · Geographic market prioritization and procurement accessibility

**READY · v001 · Franz approved 20 December 2026 · Evidence cutoff 19 December 2026**

Which regional markets merit a commercial validation effort based on incremental purchasing accessibility?

[Decisions G0-D03, B1-D02 and B2-D01](Release_A3_B3_v001/B3/decisions.csv) release scoped 00, B1 and B2 v001 for B3 only. Use this note and the [input manifest](INPUTS_B3_v001.csv) as the approved handover. Apply the [corrections](Release_A3_B3_v001/B3/treatments.csv), [source aliases](Release_A3_B3_v001/B3/source_aliases.csv) and [source list](Release_A3_B3_v001/B3/sources.csv). Reviewed extracts take precedence over submission wording. Original IDs remain traceable.

[Complete v2 prompt](../01_Prompts/ZJI_DD_B3_geographic_market_prioritization_and_procurement_accessibility.txt) · [Launch commands](START_A3_B3_v001.md#b3) · [Thread workflow](THREAD_WORKFLOW.md)

## Handover for B3

**00 · Financial perimeter.** Read the [scoped facts](Release_A3_B3_v001/B3/facts.csv), 00 flow and proceeds tables, requests and [model dictionary](../04_Financial_Models/MODEL_DICTIONARY.md). Preserve existing teams, planned support and credible commitments in the baseline. PMO-013 and PMO-014 exclude both all-speed margins, local USD timing and duplicate sales attribution. Conditional direct-classification floors of CNY 1,112.5m in Q1 2026 and 3,836.9m in FY2025 identify neither ultimate buyers nor coherent revenue.

**B1 · Commercial baseline.** Use [filtered E8.1](Inputs_v001/B2_E8.1.csv) and the stages, mode tests, relationships, timeline, coverage, fit and handover tables listed in the manifest. Historical coherent shipments and overseas sales are already in the status quo. **W2-03** corrects B1-CLM-008. The 100 km diagram shows upper position 6 for 8×100GE and lower position 11 for 2×400GE. Physical port IDs remain unknown. Check actual neighboring ports, host revision, software, power, FEC and support. Do not assign the anonymous receiver spread to P03.

**B2 · Access screen.** Use E8.4 with the [11 purchasing situations](Release_A3_B3_v001/B3/E8.5_segments.csv), [nine gates](Release_A3_B3_v001/B3/E8.6_gates.csv), [record requirements](Release_A3_B3_v001/B3/E8.6_record_requirements.csv) and [claim limits](Release_A3_B3_v001/B3/claims.csv). Seven conditional, one unknown and three excluded. No INCLUDE. Preserve the A/C/U/X ratings for attractive, conditional, unknown and excluded. Test demand, fit, access, incremental value and competitive advantage separately. Solid purchasing edges describe documented duties, dashed edges describe generic routes and a missing line leaves the link unknown. Start with S01 and S02 as roles in one M03 service. Keep M04 native 800GE and M06 LR2 distinct. One service is keyed by operator, unordered endpoints, contractual obligation and overlapping delivery interval. Compare configurations inside that key.

### Controls before ranking

1. Compare Europe, North America, the Middle East, Southeast Asia and other relevant regions using the same evidence thresholds. Separate site, operator, specifier, qualification authority, purchasing entity, seller, channel, production, payment and support jurisdictions. Test overlap, support costs, timing, repeatability and the best incumbent or partner alternative. MW or GPU announcements alone supply no orders.
2. **W2-04.** Use the [four dated notices](WAVE2_REVIEW/FEDERAL_REGISTER.csv) and [eligibility checklist](Release_A3_B3_v001/B3/eligibility.csv). The FCC proposal is separate from defense procurement. The June designation names InnoLight. November and December removals name WuXi AppTec and Novogene. Check the operative entity, control, list, clause, contract date, content, financing, exception, waiver and applicable local rules. Screen before ranking and flag unresolved legal questions for counsel at G05. Use GovInfo URLs and hashes if local PDFs are absent. Document any unavailable originals.
3. **W2-05.** Use the [static buyer tests only](Release_A3_B3_v001/B3/BUYER_SCREEN.md). Two service endpoints remain fixed while module positions vary. The live B2 workbook and unverified savings are withheld. Peer ceilings cannot supply P03 power. Retain unknowns and match supported service, protection and cost boundaries.

## Deliverables and stopping rule

| Exhibit | Required result |
| --- | --- |
| E8.7 | Geography × purchasing segment, separating evidenced demand, maturity, specification and buying authority, technical fit, existing overlap, addressable access, regulation, support and competition. |
| E8.8 | Incremental purchasing accessibility on x, relevant demand attractiveness on y. Define ordinal criteria, exclusions, unknowns, sensitivities, pilot hypothesis, alternative and reversal triggers. Plot only defensible values. |

Return a preliminary recommendation for **GB1** and screening instructions for B4a. An evidence-based decision to advance no region is valid. Leave B4a and B4b untouched. Account evidence can overturn the ranking at GB2.

## Submission

Run the launch commands before research. Read AGENTS.md, PROJECT_BRIEF.md, RESEARCH_PLAN.md, SLIDE_BLUEPRINT.md and the complete v2 prompt. Use the manifest for inherited evidence and check original public materials in English and Chinese within the cutoff. Record contrary evidence, gaps, controls, dated inputs, alternative explanations and exact source locators. Use the approved scope only. No spending, outreach or other assignments.

Write REPORT.md, HANDOVER.md, CLAIMS.csv, SOURCES.csv, ASSUMPTIONS.csv, EXHIBITS/, applicable MODELS/, OPEN_QUESTIONS.md and QA_REPORT.md exclusively under `02_Research/B3/v001/` on `assignment/B3-v001`. Follow RESEARCH_PLAN.md §§6–7. Include machine-readable exhibits, checks and handover limits. Submit a pull request for PMO review and stop. Leave shared files and gate decisions to PMO.
