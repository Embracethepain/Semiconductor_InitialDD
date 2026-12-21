# Start Assignment C3 | Integrated execution resources and sequencing

**Release v005 · C3-SCOPE-01 · Ready for a separate research thread**

Choose the private [InnoLight_InitialDD](https://github.com/Embracethepain/InnoLight_InitialDD) project on main. Copy the entire block into one fresh thread. The working repository supplies the [seven input scopes](C3_SCOPE.csv), [launch conditions](../LAUNCH_C3_v001.md) and [full prompt](../../01_Prompts/ZJI_DD_C3_integrated_execution_resources_sequencing_and_staged_mandate.txt).

~~~text
Execute Assignment C3 v001 only in Embracethepain/InnoLight_InitialDD. Use a fresh checkout of the reviewed main release. Read AGENTS.md first. Verify the origin and a clean worktree. Fetch origin/main and record its full SHA. Confirm it matches the PMO handoff and contains C2 merge c6d6820259b8c5623b0624a8558aac047b53c0eb and Partner_Release_v005. Check for an existing C3 branch, PR or version before starting. Never overwrite work or launch a duplicate. Create assignment/C3-v001 from the verified origin/main.

Read PROJECT_BRIEF.md, SLIDE_BLUEPRINT.md and RESEARCH_PLAN.md. Run from the project root
python3 -B 05_Quality_Control/validate_setup.py
python3 -B 05_Quality_Control/Partner_Release_v005/verify.py
python3 -B 05_Quality_Control/thread_check.py C3 --version v001 --expect c492a222fdd3fdbb269f3844d02805e14211041ea903fdd90a246875e397a8fd
Stop for PMO if the repository, release, conditions, authorization or checks differ.

Read 05_Quality_Control/Partner_Release_v005/README.md, C3_SCOPE.csv in that directory and 05_Quality_Control/LAUNCH_C3_v001.md. Apply the 231-file manifest 05_Quality_Control/INPUTS_C3_v001.csv only within its seven scopes. Execute the complete 01_Prompts/ZJI_DD_C3_integrated_execution_resources_sequencing_and_staged_mandate.txt. Business evidence cutoff is 19 December 2026 inclusive. Later process records govern the research only.

Use 00 v001 under G0-D06, A6 v002 diagnostics, A7 T08/F5 v002, B6 v003 linked to B7 Pilot v002, C1-M01 v002 and C2 v001 with all v005 corrections. Keep GC1 existing functions and ordinary escalation. Preserve S0 and M0. The proposed 40 and 24 person-hours are independent ceilings. Apply C2-H01 v002, corrected routes, rights and question priorities. Keep PMO-035 open. Do not presume spare time, authority, demand, funding, a role, a pilot or C5 credit.

Compare all five choices in E14.7. Reconcile Slides 7, 12 and 14 in E14.8 with conditional 100-day and six-month plans. Build E14.9 with separate limits, timing, displacement, conflicts, overlap, costs, contingencies and explicit unknowns. Return all Section 6 files with structured evidence, calculations, counterarguments, reversal conditions and QA.

Write only in 02_Research/C3/v001/. No private files, candidate assessment, company access, outreach, staffing, spend, execution, shared register edits or other assignment. Follow 05_Quality_Control/THREAD_WORKFLOW.md to submit C3 for PMO review. Report the submission SHA, pull request or transfer status, QA, remaining uncertainties and handover. Stop before C4 or GC2.
~~~
