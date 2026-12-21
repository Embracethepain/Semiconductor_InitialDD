# Partner release v005 | C2 accepted conditionally and C3 ready

**Approved by Franz · 21 December 2026 UTC · Confidential · Evidence cutoff 19 December 2026 inclusive**

**Use existing owners. Launch C3 research only.** C2 v001 is conditionally accepted for the design of existing functional ownership. Procurement would own the one-order recommendation. The current Sales account owner would check possible overlap. Actual reviews remain on hold. Ordinary executive escalation remains the GC1 choice. GC2 stays pending until C3 and C4 are reviewed. No operational authority follows.

[Copy-ready C3 instructions](LAUNCH.md) · [Research scope](../LAUNCH_C3_v001.md) · [Seven inputs](C3_SCOPE.csv) · [File checksums](../INPUTS_C3_v001.csv) · [Approval record](APPROVALS.csv) · [Decision evidence](DECISION_EVIDENCE.csv)

## What changed

[PR #25](https://github.com/Embracethepain/InnoLight_InitialDD/pull/25) at 48b55ae was merged at c6d6820. All [45 C2 files](../WAVE10_REVIEW/FILE_INVENTORY.csv) remain unchanged. The [Wave 10 review](../WAVE10_REVIEW/REVIEW.md) and its decision brief reflect the position before approval. This release governs subsequent use, including where the original [handover](../../02_Research/C2/v001/HANDOVER.md), tracker snapshot, earlier scope or review said pending. The [v004 decision](../Partner_Release_v004/APPROVALS.csv) on GC1 and [v003 financial limits](../Partner_Release_v003/README.md) continue. Neither GC1 nor GC2 has been re-decided.

| Decision | Approved use | Limit |
| --- | --- | --- |
| C2-D01 and D02 | Design O1 with separate Procurement and Sales returns. Keep D0 now, with no incremental work. | No standing program, appointment, internal check, contact or resource commitment. |
| C2-D03 and D04 | Defer dedicated ownership. Withhold individual judgment. | All 11 capability assessments remain unknown. Reconsider ownership only for avoidable loss beyond simpler solutions. Test direct reporting separately. |
| C2-PMO-01 | Accept E14.4–6 conditionally for provisional Slide 14, with the controls below. | Actual delegated powers, calendar capacity, displacement and payer economics remain unverified. |
| G0-D06 and C3-SCOPE-01 | Extend the 00 conventions and six other scoped inputs to C3 for E14.7–9. | C3 is ready for one research thread. C4 and D1–D3 remain blocked. No execution or C5 expansion. |

## Mandatory replacements and retests

| Finding | Current instruction | Residual test |
| --- | --- | --- |
| W10-01 / PMO-038 | Use [C2-H01 v002](../../04_Financial_Models/Controls_v005/HANDOVER.md) for sizing. The original workbook shows the itemized split only. | All three extra duties must fit their respective ceilings. Unknowns block scheduling. PMO-035 stays open for signed availability and displacement. [15 test cases](HOURS_TESTS.csv). |
| W10-02 / PMO-039 | Use [conditional routes](E14.5_routes_v002.csv) with written E14.5 and E14.6. Discard the original next_nodes column for routing. | [Ten cases](ROUTE_TESTS.csv) cover no permission, separate files, ordinary exits, collision, fresh authority and a limited referral. A referral cannot reopen GC1 on its own. |
| W10-03 / PMO-040 | [Revised priorities](OPEN_QUESTIONS_v002.csv) and [separate powers](RIGHTS_v002.csv) govern the original role matrix. Q01 and relevant Q11 checks precede access. Each later act requires its own current clearance. | Every act is withheld. Check exact entity, instrument, time, remit, conflict, consent and revocation. A title, NDA or numerical threshold alone cannot establish authority. |
| W10-04 / PMO-041 | Pin [C2-P13](CONTEXT.csv) as administrative context only for X05 / C1-X03 / G-ORG-001. | Outside the original input list. Do not treat a gap entry as evidence of loss. |

**Routing convention.** Start at 00 and apply one event per decision. In a hypothetical dual case, verify both file-specific entry tests, apply the shared calendar check, then carry each file to its own disposition. A collision before entry can only send a file back for a fresh entry check or stop it. Revocation, expiry, failed permission or a cap overrides every normal transition. Close or hold returns the record to the line with identified obligations. NEW_REQUEST, RECHECK_ENTRY and GC1_REVIEW terminate the current scope. No automatic renewal.

**Slide 14.** Use E14.4’s owners with C2-H01 for hours, E14.5’s written responsibilities with the revised routes and rights, and E14.6’s requirements without personal scoring. Retain Slides 7 and 12 constraints in C3. C4 owns the subsequent KPI specification. GC2 reconciles the combined recommendation.

## Register reconciliation

[27 claims](RELIANCE.csv) resolve to 25 conditional entries and two exclusions. Keep C2-CLM-013, 023 and 025 as explicit unknowns. C2-CLM-020 is contradicted and 022 lacks affirmative support. C2-ASM-010 tests recurrence under 021 and 026, retaining B7-ASM-011 as a proposed hurdle only. C2-D03 relies on the absence of a demonstrated advantage, without treating 022 as evidence.

The update records 54 aliases, 26 new source records, 12 qualified assumptions, two dated governance facts, two diagnostic models, seven decisions and [nine reconciliations](CORRECTIONS.csv). Retain the [source-specific checks](../WAVE10_REVIEW/SOURCE_CHECKS.csv), including the regenerated tender PDF qualification. The four [remediations](REMEDIATION.csv) close the reviewed control defects for scoped research. All 36 high-priority evidence tests remain unresolved. The opportunity population and funding conclusions are unchanged.

## Verification

Run the following at the project root on the release revision.

~~~sh
python3 -B 05_Quality_Control/validate_setup.py
python3 -B 05_Quality_Control/Partner_Release_v005/verify.py
~~~

[Verification record](CHECKS.txt) · [Optional workbook rebuild and cross-engine tests](replay.sh) · [Current tracker](../TASK_TRACKER.csv) · [Gates](../GATE_LOG.csv)

The earlier release checks are historical snapshots. Run them on their original revisions. The current checks compare preserved C2 bytes, decision and evidence pointers, the corrected controls, and the C3 launch snapshot.
