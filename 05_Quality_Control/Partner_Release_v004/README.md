# Partner release v004 | Existing owners and C2 research

**Approved by Franz · 21 December 2026 · Confidential · Evidence cutoff 19 December 2026 inclusive**

**Keep current ownership and ordinary escalation.** GC1 approves this alternative for design. Defer a separate mandate and any appointment. C5 remains on public monitoring. C2 is ready for one research thread. It has not started.

[Start C2](LAUNCH.md) · [Conditions](../LAUNCH_C2_v001.md) · [Approvals](APPROVALS.csv) · [Evidence](DECISION_EVIDENCE.csv) · [Controls](REMEDIATION.csv) · [C1 model](../../04_Financial_Models/Controls_v004/HANDOVER.md) · [C5 reader](C5_review_v002.html)

## Decision record

| Decision | Controlling scope | Boundary |
| --- | --- | --- |
| C1-PMO-01 and C1-D01 | Accept v001 conditionally for functional coverage, ownership alternatives, proposed limits and illustrative thresholds. | Capacity and preventable lost cash remain unknown. No allocation, appointment or new authority. |
| C5-PMO-01 and C5-D01 to D03 | Accept v001 conditionally for stage-specific evidence, overlap rules and written escalation triggers only. | Public monitoring only. No customer files, commercial credit, new program, sourcing exercise or transaction. |
| GC1-D01 | Approve existing functions and ordinary executive escalation. | Reopen if a material avoidable failure survives simpler remedies. A Chairman reporting line needs a separate incremental case. |
| C2-SCOPE-01 | Prepare C2 v001 under GC1 with scoped A7, B7 and C1 inputs. | No role presumption, internal checks, external engagement, implementation or follow-on work. C3 and C4 remain blocked. |

The two original deliveries are preserved under [C1 v001](../../02_Research/C1/v001/) and [C5 v001](../../02_Research/C5/v001/). PRs [23](https://github.com/Embracethepain/InnoLight_InitialDD/pull/23) and [24](https://github.com/Embracethepain/InnoLight_InitialDD/pull/24) were merged without editing the 78 files. The [Wave 9 review](../WAVE9_REVIEW/REVIEW.md), decision brief and pending-decision extract are the pre-approval record. This release supersedes their status statements and the original blocked, provisional or pending language. Retain the underlying scope limits.

### Material findings and owner actions

| Finding | Disposition | Implication |
| --- | --- | --- |
| W9-01 / PMO-033 | Closed for current governance | Original research used 7a0d054. Use [the v003 partner record](../Partner_Release_v003/README.md), revised A7 T08 / F5, A6 v002 and B6 v003 to B7 v002. Original funding and gate wording is historical. |
| W9-02 / PMO-034 | Technical correction closed | C1-M01 v002 requires an independent record for each path, cash date, cost, tail and payer test. A placeholder or stale scenario now withholds both PV differences. Signed inputs and operating evidence are still absent. |
| W9-03 / PMO-035 | **Open** | A's 40 hours and B's 24 hours are separate proposed maxima. Include executive, records, Quality and sponsor time and test conflicts with C5. No free capacity, savings or 64-hour allocation inferred. |
| W9-04 / PMO-036 | Technical correction closed | Use C5 reader v002 for simulations only. It displays the evidence hold, owner and notification independently. The [written rule in section 5](../../02_Research/C5/v001/REPORT.md) prevails. |
| W9-05 / PMO-037 | **Open** | Customer requirement, product and site, current cure, residual failure, closing right, feasible timing and signed incremental cash must concern the same case. No NPO-only attribution from pooled CNY 2.0m or qualified volume from device production. |

**C5 local G0 remains blocked.** G1 through G6 remain unknown. For a documented, urgent material exposure, flag D1 immediately even where existing functions can execute or another gate prevents action. Document material exposure independently when remedy affordability is unknown or fails. The alert is a review requirement. It grants no permission or release of D1. A distinct scope still needs every gate, D2 challenge and explicit sponsor authorization. Treat a missing evidence field as unresolved. Download the HTML to use the local controls. The original nine embedded tables retain their historical labels.

## Register reconciliation

[All 77 dispositions](RELIANCE.csv) distinguish the 71 conditional records from six exclusions. C1-CLM-001 and C5-CLM-044 were superseded. C1-CLM-002 is original access context only. C1-CLM-024 remains insufficient. C1-CLM-026 and C5-CLM-034 remain contradicted. C1-CLM-022 and C5-CLM-035 preserve explicit unknowns. The [16 corrections](CORRECTIONS.csv) bind the new release without overwriting prior evidence. Use the [source checks](../WAVE9_REVIEW/SOURCE_CHECKS.csv) for byte differences and original locators.

The registers add 74 source records, 113 aliases, 26 qualified assumptions, three narrowly defined company facts, a diagnostic model and eight decision rows. The restricted proposal stays in the offline inventory. No private contents or candidate findings enter the release. The opportunity population and [36 unresolved high-priority evidence tests](../../03_Registers/GAP_REVIEW_STATUS.csv) remain unchanged. Fifty separate rows of the change log now record the project history through CHG-050.

## Verification

Run the following from the private repository root. The current controls require standard Python 3.10+ and Node. The research archive check reads the original Git history. Earlier release snapshots should be tested at their own revisions. Partner Release v003 expects the pre-C1 tracker at c5c7bd6.

~~~sh
python3 -B 05_Quality_Control/validate_setup.py
python3 -B 05_Quality_Control/WAVE9_REVIEW/verify.py
python3 -B 05_Quality_Control/Partner_Release_v004/verify.py
~~~

[Verification record](CHECKS.txt) · [Model tests](C1_TESTS.csv) · [Rebuild and retest](replay.sh). The replay requires the Codex Node runtime with the spreadsheet library and LibreOffice. It rebuilds the model and synthetic cases in a fresh temporary directory. The private launch handoff supplies the exact main commit and the C2 fingerprint. The C2 check runs before the output folder exists.
