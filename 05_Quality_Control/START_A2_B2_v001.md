# Start the two approved research assignments

**Franz · 20 December 2026 · Independent v001 releases**

Use one fresh Codex thread per assignment. Select the private repository **Embracethepain/InnoLight_InitialDD** and **main**. Copy the relevant paragraph below. The release commit is the Git commit that added this file. Compare the full SHA with the one in the PMO handover. Never substitute a later commit or the fingerprint printed by a failed check.

The [decisions](../03_Registers/DECISION_REGISTER.csv) cover the scoped extracts and research only. Keep the 19 December 2026 evidence cutoff. Resolve access errors before using inherited inputs. Leave A3, B3 and subsequent assignments on hold.

## A2

[Architecture-specific laser requirements and technology criticality](LAUNCH_A2_v001.md) · [Manifest](INPUTS_A2_v001.csv)

> Execute only A2 v001 in Embracethepain/InnoLight_InitialDD. Read 05_Quality_Control/LAUNCH_A2_v001.md and the complete v2 assignment prompt it identifies. In a clean checkout, fetch origin/main and use the commit that added 05_Quality_Control/START_A2_B2_v001.md as RELEASE_SHA. Require HEAD and origin/main to equal that commit. Use FINGERPRINT=05ab0888c49e8e0f761ecf9fa1414e249515af7cccb4a25695e9a4eda24da4a7 and run the launch file’s checks before research. Stop on any mismatch or HOLD. Work only from the released 00 v001 and A1 v001 inputs for inherited evidence. Follow the project controls, release conditions and evidence cutoff. Write only under 02_Research/A2/v001/ on assignment/A2-v001. Submit a pull request for PMO review and stop after A2.

~~~sh
git fetch origin refs/heads/main:refs/remotes/origin/main
RELEASE_SHA=$(git log -1 --diff-filter=A --format=%H origin/main -- 05_Quality_Control/START_A2_B2_v001.md)
FINGERPRINT=05ab0888c49e8e0f761ecf9fa1414e249515af7cccb4a25695e9a4eda24da4a7
~~~

## B2

[Scale-across application economics, customer segmentation and procurement access](LAUNCH_B2_v001.md) · [Manifest](INPUTS_B2_v001.csv)

> Execute only B2 v001 in Embracethepain/InnoLight_InitialDD. Read 05_Quality_Control/LAUNCH_B2_v001.md and the complete v2 assignment prompt it identifies. In a clean checkout, fetch origin/main and use the commit that added 05_Quality_Control/START_A2_B2_v001.md as RELEASE_SHA. Require HEAD and origin/main to equal that commit. Use FINGERPRINT=297d8e6a3cb31ea031fad8a6d00dcabc8fc8bdffdde703f5aa7dcbf05ac8f070 and run the launch file’s checks before research. Stop on any mismatch or HOLD. Work only from the released 00 v001 and B1 v001 inputs for inherited evidence. Follow the project controls, release conditions and evidence cutoff. Write only under 02_Research/B2/v001/ on assignment/B2-v001. Submit a pull request for PMO review and stop after B2.

~~~sh
git fetch origin refs/heads/main:refs/remotes/origin/main
RELEASE_SHA=$(git log -1 --diff-filter=A --format=%H origin/main -- 05_Quality_Control/START_A2_B2_v001.md)
FINGERPRINT=297d8e6a3cb31ea031fad8a6d00dcabc8fc8bdffdde703f5aa7dcbf05ac8f070
~~~
