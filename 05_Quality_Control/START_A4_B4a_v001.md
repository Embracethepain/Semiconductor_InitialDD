# Start A4 and B4a in separate research threads

**Ready for independent launch · 20 December 2026 · Private repository Embracethepain/InnoLight_InitialDD**

Select **main** in two fresh Codex tasks. Copy the quoted instruction under the matching title. Use the commit introducing this file as the launch revision. A thread may use a clean checkout of that revision even if the other assignment has since submitted a branch. If a later PMO decision changes the release, use its replacement instructions.

[Approved scope](Release_A4_B4a_v001/README.md) · [Tracker](TASK_TRACKER.csv) · [Gate log](GATE_LOG.csv) · [Workflow](THREAD_WORKFLOW.md)

## A4

**A4 — Strategic alternatives and optimal degree of upstream control**

[Launch note](LAUNCH_A4_v001.md) · [Input manifest](INPUTS_A4_v001.csv) · [Assignment prompt](../01_Prompts/ZJI_DD_A4_strategic_alternatives_and_optimal_degree_of_upstream_control.txt)

> Execute only A4 v001 in Embracethepain/InnoLight_InitialDD. Read 05_Quality_Control/LAUNCH_A4_v001.md and follow the A4 preflight in 05_Quality_Control/START_A4_B4a_v001.md. Require the approved release and fingerprint `1216faf8fc3ca4304d319cc12a7e4236433e9ae6897a11d63146216c922efdae` before research. Confirm readiness and report access gaps. Read AGENTS.md, PROJECT_BRIEF.md, RESEARCH_PLAN.md, SLIDE_BLUEPRINT.md and the complete v2 prompt at 01_Prompts/ZJI_DD_A4_strategic_alternatives_and_optimal_degree_of_upstream_control.txt. Use the approved 00 and A1–A3 v001 extracts in 05_Quality_Control/INPUTS_A4_v001.csv for inherited evidence. GA1-W01 skips GA1 for A4 only. Apply brief item 5. Compare the forward status quo and narrow conditional protections. Treat any residual shortage as unproven. Return E4.1–E4.3. Apply the 19 December 2026 inclusive cutoff. Test original sources, opposing evidence and arithmetic. Use the required schemas. Work only under 02_Research/A4/v001/ on assignment/A4-v001. Submit all deliverables, checks, corrections, unresolved questions and handover by pull request for PMO review. Stop there. No contact, spending, register changes or dependent work.

~~~sh
set -e
git fetch origin refs/heads/main:refs/remotes/origin/main
RELEASE_SHA=$(git log -1 --diff-filter=A --format=%H origin/main -- 05_Quality_Control/START_A4_B4a_v001.md)
test -n "$RELEASE_SHA"
test -z "$(git status --porcelain)"
test "$(git rev-parse HEAD)" = "$RELEASE_SHA"
python3 05_Quality_Control/validate_setup.py
python3 05_Quality_Control/thread_check.py A4 --version v001 --expect 1216faf8fc3ca4304d319cc12a7e4236433e9ae6897a11d63146216c922efdae
git switch -c assignment/A4-v001 "$RELEASE_SHA"
~~~

## B4a

**B4a — Global AI infrastructure project and purchasing-opportunity screening**

[Launch note](LAUNCH_B4a_v001.md) · [Input manifest](INPUTS_B4a_v001.csv) · [Assignment prompt](../01_Prompts/ZJI_DD_B4a_global_ai_infrastructure_project_and_purchasing_opportunity_screening.txt)

> Execute only B4a v001 in Embracethepain/InnoLight_InitialDD. Read 05_Quality_Control/LAUNCH_B4a_v001.md and follow the B4a preflight in 05_Quality_Control/START_A4_B4a_v001.md. Require the approved release and fingerprint `e17fbd274c6a36d9c74370797488297eb2a33fcd5d2c5262b6c2b02e09edef8b` before research. Confirm readiness and report access gaps. Read AGENTS.md, PROJECT_BRIEF.md, RESEARCH_PLAN.md, SLIDE_BLUEPRINT.md and the complete v2 prompt at 01_Prompts/ZJI_DD_B4a_global_ai_infrastructure_project_and_purchasing_opportunity_screening.txt. Use the approved B1–B3 v001 extracts in 05_Quality_Control/INPUTS_B4a_v001.csv for inherited evidence. GB1-D01 authorizes global desk screening only. Apply G01–04 independently, deduplicate purchases and return E9.1–E9.3. No inherited passes. Apply the 19 December 2026 inclusive cutoff. Test original sources, opposing evidence and arithmetic. Use the required schemas. Work only under 02_Research/B4a/v001/ on assignment/B4a-v001. Submit all deliverables, checks, corrections, unresolved questions and handover by pull request for PMO review. Stop there. No contact, spending, register changes or dependent work.

~~~sh
set -e
git fetch origin refs/heads/main:refs/remotes/origin/main
RELEASE_SHA=$(git log -1 --diff-filter=A --format=%H origin/main -- 05_Quality_Control/START_A4_B4a_v001.md)
test -n "$RELEASE_SHA"
test -z "$(git status --porcelain)"
test "$(git rev-parse HEAD)" = "$RELEASE_SHA"
python3 05_Quality_Control/validate_setup.py
python3 05_Quality_Control/thread_check.py B4a --version v001 --expect e17fbd274c6a36d9c74370797488297eb2a33fcd5d2c5262b6c2b02e09edef8b
git switch -c assignment/B4a-v001 "$RELEASE_SHA"
~~~

Stop on HOLD, changed inputs or an existing destination. Use a fresh checkout with full history if the launch commit is unavailable locally. Preserve existing work. The workflow describes connector-only verification.
