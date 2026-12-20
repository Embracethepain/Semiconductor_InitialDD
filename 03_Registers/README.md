# PMO register guide

The eight registers follow RESEARCH_PLAN.md §7.2. [Franz’s decisions](DECISION_REGISTER.csv) release scoped 00 and A1–A3 v001 for A4, and B1–B3 v001 for B4a. GA1-W01 records a research waiver. GB1-D01 approves a screen. See the [current handovers](../05_Quality_Control/Release_A4_B4a_v001/README.md) and [shared definitions](../04_Financial_Models/MODEL_DICTIONARY.md).

[549 dispositions](../05_Quality_Control/CLAIM_DISPOSITIONS.csv) cover 393 previous and 156 new claims. The ledger contains 353 bounded records. Acceptance covers only the specified use, inference status and limitations. Rebuttals, gaps, untested hypotheses and specialist-only sources confer no new factual certainty. Earlier reference-only and excluded rows cannot substantiate downstream claims.

Resolve specialist IDs via [source aliases](SOURCE_ALIASES.csv). B2-SRC-033 intentionally has two targets. Keep the dates of the two removal notices distinct. The four Federal Register originals are indexed by FR numbers with [official URLs and hashes](../05_Quality_Control/WAVE2_REVIEW/FEDERAL_REGISTER.csv). Prior issuer copies and repeated API excerpts count once. Check the original locator in the submission or PMO record. Blank dates indicate unresolved day-level timing. CONTROL_ONLY rows supply internal definitions, including material dated after the cutoff. ENT00 is Zhongji InnoLight and ENT33 the Ningbo investment vehicle. Qualify product and matrix IDs by assignment.

All opportunity records remain on hold. A2-M01 releases physical sensitivities only. B2-M01 is withheld from live use. Engineering suffixes do not encode demand scenarios. A3-M01 and B3-M01 supply static tests only. G0-D04 extends the 00 baseline to A4. The gate log retains the original direct graph edges.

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
