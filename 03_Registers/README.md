# PMO register guide

**[Supplemental research gap register](RESEARCH_GAP_REGISTER.csv)** · 112 questions from the original independent review, in original order. Use the [PMO review](../05_Quality_Control/Interim_Gap_Review_v001/REVIEW.md) and [control mapping](../05_Quality_Control/Interim_Gap_Review_v001/CONTROL_CROSSWALK.csv) to distinguish a research answer from an approved correction or release. A CLOSED row answers only its stated question. PARTIAL and OPEN still require evidence. Owners are proposed and reported confidence is the submitter’s. Import IDs as text. Multiple IDs are separated by a vertical bar. Workpaper paths start at [InnoLight_workpapers](../02_Research/Interim_Gap_Closing/v001/InnoLight_workpapers/) and source keys resolve in the [interim source map](../05_Quality_Control/Interim_Gap_Review_v001/SOURCE_MAP.csv).

The eight formal registers follow RESEARCH_PLAN.md §7.2. [Franz’s decisions](DECISION_REGISTER.csv) release scoped A1–A4 v001 for A5a and B1–B4a v001 for B4b. See the [current handovers](../05_Quality_Control/Release_A5a_B4b_v001/README.md) and [common definitions](../04_Financial_Models/MODEL_DICTIONARY.md).

[792 dispositions](../05_Quality_Control/CLAIM_DISPOSITIONS.csv) cover 549 previous and 243 new claims. The ledger contains 596 bounded records. Review the inference and limitations with each claim. Three rejected and four unresolved propositions from A4 and B4a retain their original status. A3-D01 is a prior specialist proposal referenced in the A4-CLM-001 limitations. Earlier reference-only and excluded rows cannot substantiate downstream claims.

Resolve specialist IDs via [source aliases](SOURCE_ALIASES.csv). B2-SRC-033 intentionally has two targets. Keep the dates of the two removal notices distinct. The four Federal Register originals are indexed by FR numbers with [official URLs and hashes](../05_Quality_Control/WAVE2_REVIEW/FEDERAL_REGISTER.csv). Prior issuer copies and repeated API excerpts count once. Check the original locator in the submission or PMO record. Blank dates indicate unresolved day-level timing. CONTROL_ONLY rows supply internal definitions, including material dated after the cutoff. ENT00 is Zhongji InnoLight and ENT33 the Ningbo investment vehicle. Qualify product and matrix IDs by assignment.

All opportunity records remain on hold. The B4a keys are screening proposals. A4-SRC-002 maps to B3-SRC-LR10 for the same State Council order. A2-M01 releases physical sensitivities only. B2-M01 is withheld from live use. Engineering suffixes do not encode demand scenarios. A3-M01, B3-M01, A4-M01 and B4a-SCREEN are static tests only. GA1-W01 and GB1-D01 apply to their original tasks. GA2 and GB2 remain undecided.

| File | Unit of record |
| --- | --- |
| [SOURCE_REGISTER.csv](SOURCE_REGISTER.csv) | Original document with issuer, distinct dates, origin links, location and access limits |
| [CLAIM_REGISTER.csv](CLAIM_REGISTER.csv) | Atomic claim with source locators, counterevidence, evidence class, inference status and review status |
| [COMPANY_FACT_BOOK.csv](COMPANY_FACT_BOOK.csv) | Entity-specific metric or capability, scope, maturity, period, units and provenance |
| [OPPORTUNITY_REGISTER.csv](OPPORTUNITY_REGISTER.csv) | Deduplicated requirement, counterparty or purchasing opportunity linked to project, buyer and baseline |
| [ASSUMPTION_REGISTER.csv](ASSUMPTION_REGISTER.csv) | Defined input, scenario, range, units, rationale, unknown reason, sensitivity and dependent outputs |
| [MODEL_REGISTER.csv](MODEL_REGISTER.csv) | Accepted model version, formula path, input snapshot, cash-flow definition and validation |
| [DECISION_REGISTER.csv](DECISION_REGISTER.csv) | Decision, alternatives, evidence, reversal criteria, bounded authority and approval state |
| [ISSUE_REGISTER.csv](ISSUE_REGISTER.csv) | Observed gap, affected IDs, severity, owner, required fix and disposition |

Preserve original specialist IDs and map them to shared IDs on consolidation. Use separate identifiers for legal entities, products, architectures, requirements, projects, opportunities, scenarios and alternatives. Never merge by name alone. Keep sources and approval decisions distinct. Use ISO dates and project-relative paths. Read IDs as text, including 00. Use a vertical bar between multiple IDs. A missing numeric value requires an explicit status or unknown reason. Always give period, units, currency and scale where relevant.

PMO issue IDs are administrative. An issue may concern a planned exhibit even before a claim exists. Inventory identifiers INV-001 onward belong to the [intake inventory](../05_Quality_Control/SOURCE_INVENTORY.csv). Map them to specialist sources with exact locators when reviewed. A readable file carries no evidence approval.
