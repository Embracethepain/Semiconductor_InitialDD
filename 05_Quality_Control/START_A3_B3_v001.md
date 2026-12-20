# Start A3 and B3 in separate threads

**Franz · 20 December 2026 · Conditional v001 releases · Research cutoff 19 December 2026**

Select the private GitHub repository **Embracethepain/InnoLight_InitialDD**, branch **main**, in two fresh Codex tasks. Copy the instruction for the relevant assignment. The tasks can run in parallel. Each must verify its own release before research. The release SHA is the commit that first added this start file. Compare it with the SHA in the PMO handover.

[Release decisions and controls](Release_A3_B3_v001/README.md) · [Tracker](TASK_TRACKER.csv) · [Gate log](GATE_LOG.csv)

## A3

[Launch note](LAUNCH_A3_v001.md) · [Input hashes](INPUTS_A3_v001.csv) · [Full prompt](../01_Prompts/ZJI_DD_A3_global_qualified_laser_supply_demand_and_residual_exposure.txt)

> Execute only A3 v001 in Embracethepain/InnoLight_InitialDD. Read 05_Quality_Control/LAUNCH_A3_v001.md and run the A3 checks in 05_Quality_Control/START_A3_B3_v001.md in a clean checkout before research. Require fingerprint `2962f082ce625acfa427bd856fea528ed365a010caf5f37a7abeddc2fc10bde0` and the PMO release commit. Stop on any HOLD or mismatch. Read the four project controls and the complete v2 prompt at 01_Prompts/ZJI_DD_A3_global_qualified_laser_supply_demand_and_residual_exposure.txt. Use only the scoped 00, A1 and A2 v001 inputs for inherited evidence. Apply the 19 December 2026 cutoff. Test qualified laser supply against dated company requirements and existing mitigation. Vary engineering and market cases independently. Return E3.7–E3.10 and a GA1 recommendation. Work only under 02_Research/A3/v001/ on assignment/A3-v001. Submit a pull request for PMO review and stop. No external engagement or subsequent assignments.

~~~sh
set -e
git fetch origin refs/heads/main:refs/remotes/origin/main
RELEASE_SHA=$(git log -1 --diff-filter=A --format=%H origin/main -- 05_Quality_Control/START_A3_B3_v001.md)
test -n "$RELEASE_SHA"
test -z "$(git status --porcelain)"
test "$(git rev-parse origin/main)" = "$RELEASE_SHA"
test "$(git rev-parse HEAD)" = "$RELEASE_SHA"
python3 05_Quality_Control/validate_setup.py
python3 05_Quality_Control/thread_check.py A3 --version v001 --expect 2962f082ce625acfa427bd856fea528ed365a010caf5f37a7abeddc2fc10bde0
git switch -c assignment/A3-v001 "$RELEASE_SHA"
~~~

## B3

[Launch note](LAUNCH_B3_v001.md) · [Input hashes](INPUTS_B3_v001.csv) · [Full prompt](../01_Prompts/ZJI_DD_B3_geographic_market_prioritization_and_procurement_accessibility.txt)

> Execute only B3 v001 in Embracethepain/InnoLight_InitialDD. Read 05_Quality_Control/LAUNCH_B3_v001.md and run the B3 checks in 05_Quality_Control/START_A3_B3_v001.md in a clean checkout before research. Require fingerprint `d98ab8655bbfe3d2455709bd103e491b786006639d969b01e7e09f2ddee40451` and the PMO release commit. Stop on any HOLD or mismatch. Read the four project controls and the complete v2 prompt at 01_Prompts/ZJI_DD_B3_geographic_market_prioritization_and_procurement_accessibility.txt. Use only the scoped 00, B1 and B2 v001 inputs for inherited evidence. Apply the 19 December 2026 cutoff. Compare regional demand with incremental purchasing access. Apply the corrected diagram and regulatory screens and static buyer tests only. Return E8.7–E8.8 and a GB1 recommendation. Work only under 02_Research/B3/v001/ on assignment/B3-v001. Submit a pull request for PMO review and stop. No external engagement or subsequent assignments.

~~~sh
set -e
git fetch origin refs/heads/main:refs/remotes/origin/main
RELEASE_SHA=$(git log -1 --diff-filter=A --format=%H origin/main -- 05_Quality_Control/START_A3_B3_v001.md)
test -n "$RELEASE_SHA"
test -z "$(git status --porcelain)"
test "$(git rev-parse origin/main)" = "$RELEASE_SHA"
test "$(git rev-parse HEAD)" = "$RELEASE_SHA"
python3 05_Quality_Control/validate_setup.py
python3 05_Quality_Control/thread_check.py B3 --version v001 --expect d98ab8655bbfe3d2455709bd103e491b786006639d969b01e7e09f2ddee40451
git switch -c assignment/B3-v001 "$RELEASE_SHA"
~~~

If the GitHub connector is the only access method, apply the [thread workflow](THREAD_WORKFLOW.md) to the same pinned revision. Missing release history or a different main revision requires PMO verification. Leave both gates and all shared evidence registers unchanged.
