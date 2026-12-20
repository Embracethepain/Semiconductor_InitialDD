# Zhongji InnoLight due diligence

**Confidential working material · Research cutoff 19 December 2026**

[PMO status](05_Quality_Control/PMO_STATUS.md) · [Task tracker](05_Quality_Control/TASK_TRACKER.csv) · [Decision gates](05_Quality_Control/GATE_LOG.csv) · [How to start a thread](05_Quality_Control/THREAD_WORKFLOW.md)

This private repository is the shared record for the 25 assignments. Use the latest reviewed revision of `main` to start a new task. Check the tracker and gate log for exactly which inputs Franz has released. A merge records work and does not authorize an investment, research assignment or gate.

## Current decision

[A2 and B2 integrated PMO review](05_Quality_Control/WAVE2_REVIEW/REVIEW.md) recommends conditional acceptance for screening. Both v001 submissions await Franz’s decision. A3 and B3 are blocked pending explicit release. The [earlier baseline review](05_Quality_Control/INTEGRATED_REVIEW.md) and [shared definitions](04_Financial_Models/MODEL_DICTIONARY.md) remain in force.

## Start here

| Question | Where to look |
| --- | --- |
| What is the decision? | [Project brief](PROJECT_BRIEF.md) and [operating instructions](AGENTS.md) |
| What must each team deliver? | [Research plan](RESEARCH_PLAN.md), [assignment prompts](01_Prompts/) and [slide blueprint](SLIDE_BLUEPRINT.md) |
| What did Assignment 00 submit? | [Brief](02_Research/00/v001/repository/ZJI_DD00_brief.pdf), [workbook](02_Research/00/v001/repository/ZJI_DD00.xlsx), [data archive](02_Research/00/v001/repository/ZJI_DD00_data.zip) and [individual tables](02_Research/00/v001/repository/data/) |
| What did A1 and B1 submit? | [A1 laser baseline](02_Research/A1/v001/repository/), [B1 coherent baseline](02_Research/B1/v001/repository/) and [PMO intake and pending checks](05_Quality_Control/A1_B1_INTAKE.md) |
| What did PMO check? | [G0 review](05_Quality_Control/G0_REVIEW.md), [numerical checks](05_Quality_Control/G0_CHECKS.txt) and [open issues](03_Registers/ISSUE_REGISTER.csv) |
| Which files can the next assignment use? | [Gate log](05_Quality_Control/GATE_LOG.csv), [register guide](03_Registers/README.md) and the assignment-specific PMO release |

## How to contribute

1. Select **Embracethepain/InnoLight_InitialDD** and **main** when creating the Codex task. A separate task has a separate checkout. Check the approved commit and assignment inputs using the [thread workflow](05_Quality_Control/THREAD_WORKFLOW.md).
2. Work on one assignment branch per version. Keep specialist changes in `02_Research/<ID>/vNNN/`. Commit only reviewed files and open a pull request into `main`. PMO updates consolidated registers, models and releases separately.
3. Before pushing, inspect the staged files, run the checks below and review the [pull request checklist](.github/pull_request_template.md). Record the resulting commit and pull request in the handover.

## File handling

The [source inventory](05_Quality_Control/SOURCE_INVENTORY.csv) lists six included issuer filings and eight offline documents. The restricted proposal and seven licensed research PDFs stay outside Git. Only references and intake metadata are retained for offline sources. The repository brief substitutes INV-014 for the private path. The workbook, ZIP and extracted table redact 14 private URLs and the P08 filename. Keep private originals, additional licensed material, credentials and local backups outside version control. Review embedded links before adding any binary file. Do not force-add ignored inputs.

## Checks

From the repository root, use Python 3.9 or later and Git.

```sh
python3 05_Quality_Control/validate_setup.py
python3 05_Quality_Control/review_index.py
python3 05_Quality_Control/check_integration.py
```

The optional `python3 05_Quality_Control/check_00.py` reproduces the initial numerical comparisons with PyMuPDF installed. The [change log](05_Quality_Control/CHANGE_LOG.csv) records version and publication changes.
