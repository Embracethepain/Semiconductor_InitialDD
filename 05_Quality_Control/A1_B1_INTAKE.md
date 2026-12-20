# A1 and B1 submission review

> Historical review. Franz subsequently approved G0 conditionally on 20 December 2026. See the [current review and decisions](INTEGRATED_REVIEW.md).

**20 December 2026 · Confidential · Both submissions await review**

Both authors used the preliminary three-slide corporate baseline. Neither had the formal Assignment 00 handover or the inherited claim IDs. [PMO-011](../03_Registers/ISSUE_REGISTER.csv) records the missing comparison. The [G0 decision](GATE_LOG.csv) remains with Franz. A2 and B2 are on hold.

## Files received

| Assignment | Submission | Evidence tables | Intake checks |
| --- | --- | --- | --- |
| [A1 · Laser supply and capabilities](../02_Research/A1/v001/repository/) | [Handover](../02_Research/A1/v001/repository/A1_Handover_v2.0.md) · [Archive](../02_Research/A1/v001/repository/A1_Handover_v2.0.zip) | [17 CSVs](../02_Research/A1/v001/repository/data/) including E3.1–E3.3 | 5 uploads, 148 unique claim IDs, 109 unique source IDs |
| [B1 · Coherent portfolio and commercial baseline](../02_Research/B1/v001/repository/) | [Handover](../02_Research/B1/v001/repository/B1_Handover_v2.md) · [Archive](../02_Research/B1/v001/repository/ZJI_B1_v2.zip) | [16 CSVs](../02_Research/B1/v001/repository/data/) including E8.1–E8.3 | 6 uploads, 61 unique claim IDs, 86 unique source IDs |

The authors labeled their work v2 or v2.0. PMO uses v001 for the first receipt. The [receipt manifest](A1_B1_RECEIPTS.csv) records SHA-256 hashes for each upload and its repository copy. Each archive’s Markdown report also appears under its uploaded filename. These are identical copies of the same report.

PMO retained all originals outside Git. Each distribution workbook and its corresponding archived workbook and Sources CSV omit one private link to the preliminary slides. B1 checksums reflect those edits. The other seven uploads are byte-for-byte unchanged.

All claim table source references resolve within the respective submission. The archive contents match the extracted files. These checks cover file integrity and ID linkage. Original evidence, calculations and conclusions still require review. No claims have been adopted into the shared registers.

## Decisions and checks before the next assignments

1. **Franz decides G0.** PMO recommends the [limited conditional release](G0_REVIEW.md) of 00 for reconciliation with A1 and B1 only. Record the decision, version and conditions before distributing the formal handovers.
2. **PMO and the authors reconcile the submissions.** Use the [00 claim table](../02_Research/00/v001/repository/data/E00.4_Claims.csv) and [model dictionary](../02_Research/00/v001/repository/data/E00.4_Dictionary.csv). The rows below identify starting points for review. Record support, differences, corrections and unresolved items by ID. Preserve the submitted versions.
3. **Review each branch separately.** After acceptance and explicit release, give A2 the approved 00 and A1 inputs, and B2 the approved 00 and B1 inputs. Issue each thread its own [verified file list and commit](THREAD_WORKFLOW.md). The two assignments can run in parallel once both have clearance.

| Submission rows | Candidate 00 claim IDs | Review question |
| --- | --- | --- |
| [A1-B01 to B06](../02_Research/A1/v001/repository/data/00%20bridge.csv) | 00-CLM-001 through 004, 006 through 008 | Do the cash, proceeds, existing supply and technology assumptions match 00? Check that allocations are counted once. |
| A1-B07 and B08 | 00-CLM-006 and 010 | Which rights are enforceable and which parts are qualified? Separate equity ownership, contractual supply and technical capability. |
| [B1 COR1 and COR2](../02_Research/B1/v001/repository/data/Handover.csv) | 00-CLM-007 and 014 | Separate historical shipments, demonstrations and current qualified offers. Check whether a proposed buyer is already served through another channel. |
| B1 COR3 | 00-CLM-009, 013 and 016 | Confirm that no inherited forecast was imported. Map currency, timing, scenario and comparator conventions before using the figures in a common model. |
