# Start Assignment C2 | Existing owners and decision rights

**Ready for the partner to start · Release v004 · 21 December 2026**

Select the private [InnoLight_InitialDD](https://github.com/Embracethepain/InnoLight_InitialDD) project on main in a fresh thread. Use the full release commit from the PMO handoff. Confirm a clean checkout before creating the dedicated branch. A fresh clone will not contain INV-014. Complete the existing-owner design under the evidence limits below.

[Conditions](../LAUNCH_C2_v001.md) · [102 approved files](../INPUTS_C2_v001.csv) · [Complete C2 prompt](../../01_Prompts/ZJI_DD_C2_chairman_sponsored_mandate_candidate_fit_and_decision_rights.txt) · [Decisions](APPROVALS.csv)

### Copy into the new thread

~~~text
Execute Assignment C2 v001 only in the private Embracethepain/InnoLight_InitialDD repository. Confirm the repository, fetch origin/main and verify that HEAD and origin/main match the full PMO release SHA supplied with this launch. Use a clean checkout and a fresh assignment/C2-v001 branch from that commit. Preserve existing work. Stop before research if the project, release, gate or checks do not match.

Read AGENTS.md, PROJECT_BRIEF.md, SLIDE_BLUEPRINT.md and RESEARCH_PLAN.md. Run from the repository root
python3 -B 05_Quality_Control/validate_setup.py
python3 -B 05_Quality_Control/thread_check.py C2 --version v001 --expect 44e1701d4f14573ebc15525c09a10d562feb4a2aae522907bd7707643834171c

Read 05_Quality_Control/LAUNCH_C2_v001.md and 05_Quality_Control/Partner_Release_v004/README.md. Apply the 102-file handoff in 05_Quality_Control/INPUTS_C2_v001.csv within the approved limits. Execute the full 01_Prompts/ZJI_DD_C2_chairman_sponsored_mandate_candidate_fit_and_decision_rights.txt under GC1-D01 and C2-SCOPE-01 using operating evidence available through 19 December 2026 inclusive.

Design the minimum structure using existing functional owners and ordinary escalation. Compare alternatives and specify what would reopen GC1. Trace A7, B7 and C1 activity IDs. Separate documented authority from proposed responsibilities. Preserve A7 T08 and F5 v002, B6 v003 to B7 v002 and the C1-M01 v002 diagnostic limits. Neither the 40 nor 24 hours is allocated. Do not start a C5 workstream. No candidate appointment or authority is presumed. If separately authorized evidence is unavailable, state the gap, leave fit unknown and complete the role-neutral capability analysis. Keep all private materials and personal details outside Git and public queries.

Produce E14.4, E14.5 and E14.6 with structured data and specifications for provisional Slide 14, plus the full Section 6 deliverables. Write only under 02_Research/C2/v001/. Keep resourcing and performance measures provisional. Do not contact anyone, open company records, appoint staff, commit resources, change shared controls or begin another assignment. Follow the project submission procedure, report the submission SHA, pull request or transfer status, QA results, open issues and handover, and stop for PMO review.
~~~
