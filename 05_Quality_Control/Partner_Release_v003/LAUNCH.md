# C1 and C5 · Research release v001

**Ready independently · 21 December 2026 · Research cutoff 19 December 2026 inclusive**

Use the private Embracethepain/InnoLight_InitialDD repository. Start each thread from a clean checkout of the main release containing this file. Check the full release SHA against the PMO handoff. The fingerprints below cover the project controls, prompt, active approval records and the assignment-specific handover list. If the check fails, verify the revision and stop before writing outputs.

The approval permits research only. Keep INV-014 outside Git and public queries. The PMO confirmed the local copy. No role, funding, company investigation or external contact is released.

## C1

[C1 conditions](../LAUNCH_C1_v001.md) · [Full prompt](../../01_Prompts/ZJI_DD_C1_organizational_coverage_and_incremental_execution_gap_assessment.txt) · [52 files and checksums](../INPUTS_C1_v001.csv)

Copy the following into a dedicated thread after selecting the release revision.

~~~text
Run C1 v001 in the private Embracethepain/InnoLight_InitialDD project only. Confirm a clean release checkout. Read AGENTS.md, PROJECT_BRIEF.md, SLIDE_BLUEPRINT.md and RESEARCH_PLAN.md. Run this command from the project root and stop if it fails.
python3 -B 05_Quality_Control/thread_check.py C1 --version v001 --expect 2f07e0d25062184a1be64b24292e7393f276e24afa4593c8d478458b7ba79e12
Read 05_Quality_Control/LAUNCH_C1_v001.md and all approved inputs listed in 05_Quality_Control/INPUTS_C1_v001.csv within their release limits. Apply 05_Quality_Control/Partner_Release_v003/README.md to historical recommendations. Execute the full 01_Prompts/ZJI_DD_C1_organizational_coverage_and_incremental_execution_gap_assessment.txt using evidence through 19 December 2026. Preserve unknowns. Do not contact anyone, expose restricted material, start other assignments or commit resources. Write only to 02_Research/C1/v001/ on a dedicated branch and return the submission for PMO review.
~~~

## C5

[C5 conditions](../LAUNCH_C5_v001.md) · [Full prompt](../../01_Prompts/ZJI_DD_C5_selective_npo_cpo_ecosystem_optionality_and_activation_triggers.txt) · [124 files and checksums](../INPUTS_C5_v001.csv)

Copy the following into a dedicated thread after selecting the release revision.

~~~text
Run C5 v001 in the private Embracethepain/InnoLight_InitialDD project only. Confirm a clean release checkout. Read AGENTS.md, PROJECT_BRIEF.md, SLIDE_BLUEPRINT.md and RESEARCH_PLAN.md. Run this command from the project root and stop if it fails.
python3 -B 05_Quality_Control/thread_check.py C5 --version v001 --expect 998d76f9266d4d51243a1b4d2816facf6fa36f66dc3b749264ce6a8316dad175
Read 05_Quality_Control/LAUNCH_C5_v001.md and all approved inputs listed in 05_Quality_Control/INPUTS_C5_v001.csv within their release limits. Apply 05_Quality_Control/Partner_Release_v003/README.md to historical recommendations. Execute the full 01_Prompts/ZJI_DD_C5_selective_npo_cpo_ecosystem_optionality_and_activation_triggers.txt using evidence through 19 December 2026. Preserve unknowns. Do not contact anyone, expose restricted material, start other assignments or commit resources. Write only to 02_Research/C5/v001/ on a dedicated branch and return the submission for PMO review.
~~~
