# Start A5a and B4b in separate research threads

**Ready for independent launch · 20 December 2026 · Private repository Embracethepain/InnoLight_InitialDD**

Select **main** in two fresh Codex tasks. Copy the quoted instruction under the matching title into its own thread. The assignment agent runs the commands below the message. Use the commit introducing this file as the launch revision. Run each preflight in its own clean checkout. The two assignments may run concurrently. A thread may use a clean checkout of that revision even if the other assignment has since submitted a branch. If a later PMO decision changes the release, use its replacement instructions.

[Approved scope](Release_A5a_B4b_v001/README.md) · [Tracker](TASK_TRACKER.csv) · [Gate log](GATE_LOG.csv) · [Workflow](THREAD_WORKFLOW.md)

## A5a

**A5a — Global laser and InP counterparty screening**

[Launch note](LAUNCH_A5a_v001.md) · [Input manifest](INPUTS_A5a_v001.csv) · [Assignment prompt](../01_Prompts/ZJI_DD_A5a_global_laser_and_inp_counterparty_screening.txt)

> Execute only A5a v001 in Embracethepain/InnoLight_InitialDD. Read 05_Quality_Control/LAUNCH_A5a_v001.md and follow the A5a preflight in 05_Quality_Control/START_A5a_B4b_v001.md. Require the approved release and fingerprint `2388b72e76b4160d6615e6d223977a607ccc5666a9dbd6b6a3dd6ad7cd66aa8b` before research. Confirm readiness and report access gaps. Read AGENTS.md, PROJECT_BRIEF.md, RESEARCH_PLAN.md, SLIDE_BLUEPRINT.md and the complete v2 prompt at 01_Prompts/ZJI_DD_A5a_global_laser_and_inp_counterparty_screening.txt. Use the approved A1, A2, A3 and A4 v001 extracts in 05_Quality_Control/INPUTS_A5a_v001.csv for inherited evidence. A4-D02 permits conditional global supplier screening only. All eight profiles remain held. Apply the five hard gates, compare current rights and return E5.1–3. No assumed shortage, target availability, valuation or A5b. Apply the 19 December 2026 inclusive cutoff. Test original sources, opposing evidence and arithmetic. Use the required schemas. Work only under 02_Research/A5a/v001/ on assignment/A5a-v001. Submit all deliverables, checks, corrections, unresolved questions and handover by pull request for PMO review. Stop there. No contact, spending, register changes or dependent work.

~~~sh
set -e
git fetch origin refs/heads/main:refs/remotes/origin/main
RELEASE_SHA=$(git log -1 --diff-filter=A --format=%H origin/main -- 05_Quality_Control/START_A5a_B4b_v001.md)
test -n "$RELEASE_SHA"
test -z "$(git status --porcelain)"
EXISTING=$(git ls-remote origin refs/heads/assignment/A5a-v001)
test -z "$EXISTING"
test "$(git rev-parse HEAD)" = "$RELEASE_SHA"
python3 05_Quality_Control/validate_setup.py
python3 05_Quality_Control/thread_check.py A5a --version v001 --expect 2388b72e76b4160d6615e6d223977a607ccc5666a9dbd6b6a3dd6ad7cd66aa8b
git switch -c assignment/A5a-v001 "$RELEASE_SHA"
~~~

## B4b

**B4b — Detailed account-level commercial due diligence and procurement mapping**

[Launch note](LAUNCH_B4b_v001.md) · [Input manifest](INPUTS_B4b_v001.csv) · [Assignment prompt](../01_Prompts/ZJI_DD_B4b_detailed_account_level_commercial_due_diligence_and_procurement_mapping.txt)

> Execute only B4b v001 in Embracethepain/InnoLight_InitialDD. Read 05_Quality_Control/LAUNCH_B4b_v001.md and follow the B4b preflight in 05_Quality_Control/START_A5a_B4b_v001.md. Require the approved release and fingerprint `d5b61e018d44c6aed935d68397b0c6073e77e53f099e48dcadbf270ba2c157ae` before research. Confirm readiness and report access gaps. Read AGENTS.md, PROJECT_BRIEF.md, RESEARCH_PLAN.md, SLIDE_BLUEPRINT.md and the complete v2 prompt at 01_Prompts/ZJI_DD_B4b_detailed_account_level_commercial_due_diligence_and_procurement_mapping.txt. Use the approved B1, B2, B3 and B4a v001 extracts in 05_Quality_Control/INPUTS_B4b_v001.csv for inherited evidence. B4a-D02 permits evidence checks only. The formal shortlist is empty. Start with SURF and Newport. Recheck G01–04, document G05–08 and return E9.4–6 for PMO review before GB2. No buyer presumption, pipeline credit, model inclusion or engagement. Apply the 19 December 2026 inclusive cutoff. Test original sources, opposing evidence and arithmetic. Use the required schemas. Work only under 02_Research/B4b/v001/ on assignment/B4b-v001. Submit all deliverables, checks, corrections, unresolved questions and handover by pull request for PMO review. Stop there. No contact, spending, register changes or dependent work.

~~~sh
set -e
git fetch origin refs/heads/main:refs/remotes/origin/main
RELEASE_SHA=$(git log -1 --diff-filter=A --format=%H origin/main -- 05_Quality_Control/START_A5a_B4b_v001.md)
test -n "$RELEASE_SHA"
test -z "$(git status --porcelain)"
EXISTING=$(git ls-remote origin refs/heads/assignment/B4b-v001)
test -z "$EXISTING"
test "$(git rev-parse HEAD)" = "$RELEASE_SHA"
python3 05_Quality_Control/validate_setup.py
python3 05_Quality_Control/thread_check.py B4b --version v001 --expect d5b61e018d44c6aed935d68397b0c6073e77e53f099e48dcadbf270ba2c157ae
git switch -c assignment/B4b-v001 "$RELEASE_SHA"
~~~

Stop on HOLD, changed inputs or an existing destination. Use a fresh checkout with full history if the launch commit is unavailable locally. Preserve existing work. The workflow describes connector-only verification.
