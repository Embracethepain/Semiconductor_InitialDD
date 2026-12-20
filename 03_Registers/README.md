# PMO register guide

The eight CSVs follow RESEARCH_PLAN.md §7.2. G0 permits 00 v001 for A1/B1 reconciliation only. A1 and B1 entries marked PMO_REVIEWED_PENDING_APPROVAL are review candidates. Blank acceptance fields confer no release. Use the [decision record](DECISION_REGISTER.csv), [shared rules](../04_Financial_Models/MODEL_DICTIONARY.md) and [review](../05_Quality_Control/INTEGRATED_REVIEW.md) together.

The claim ledger retains specialist IDs with narrower PMO wording. [All 225 dispositions](../05_Quality_Control/CLAIM_DISPOSITIONS.csv) point back to the full records. Reference-only and excluded rows cannot substantiate downstream claims. [Source aliases](SOURCE_ALIASES.csv) count repeated filings once. The date of access is the PMO review date. Missing exact publication dates stay blank with the event or publication anchor in notes. ENT00 is Zhongji InnoLight and ENT33 is the Ningbo investment vehicle. Qualify product and matrix IDs by assignment. The opportunity rows are hypotheses, with no identified procurement or booked value.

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
