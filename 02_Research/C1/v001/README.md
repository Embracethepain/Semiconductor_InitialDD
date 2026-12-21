# C1 v001 · GitHub handover addendum

**For PMO review. Retain existing execution owners pending evidence of a recurring, avoidable loss.** GC1 awaits a decision. This submission does not allocate hours, create a role, grant operational authority or start C2.

[Committee brief](C1_Committee_Brief.pdf) · [Assessment](REPORT.md) · [Original handover](HANDOVER.md) · [Model](MODELS/C1_Thresholds.xlsx) · [QA](QA_REPORT.md) · [Original ZIP](C1_v001.zip)

## Status at submission

[Pull request #23](https://github.com/Embracethepain/InnoLight_InitialDD/pull/23) submits [delivery commit 7d74d9c](https://github.com/Embracethepain/InnoLight_InitialDD/commit/7d74d9c4d79c93aaa3760d01384c1517adf227de) from `assignment/C1-v001`. The branch starts at [c5c7bd6](https://github.com/Embracethepain/InnoLight_InitialDD/commit/c5c7bd63fd9f8c83ab8f1944f5026576bb0f748c). The research used [7a0d054](https://github.com/Embracethepain/InnoLight_InitialDD/commit/7a0d054c291e8e376e3708d9ccfc0e8e3a40ed5d) and the 19 December 2026 evidence cutoff.

The [21 December partner release](../../../05_Quality_Control/Partner_Release_v003/README.md) supersedes the package’s historical gate statements, including C1-CLM-001 and the release requests in the original brief, report, QA and handover. [C1-SCOPE-01](../../../05_Quality_Control/LAUNCH_C1_v001.md) permits C1 research. GA2 and GA3 defer incremental laser commitments. GB2 and GB3 preserve M0 with 38 conditional tests, seven exclusions and no G09 admission. The current controls resolve W8-00 and provide the revised A7 terms and B6 v003 to B7 v002 transfer for W8-01–02. Use the [current financial handover](../../../04_Financial_Models/Controls_v003/HANDOVER.md) for any further work. W8-03–05 remain limits.

The C1 release fingerprint passed on a clean checkout at submission. This was an administrative verification after the original research. The [52 released inputs](../../../05_Quality_Control/INPUTS_C1_v001.csv) have not all been reassessed in this delivery. PMO should reconcile them before relying on C1, including the funding and portfolio reviews. The author did not have access to INV-014. The original conclusions remain provisional.

## Integrity and reproduction

All 38 [manifest](MANIFEST.csv) hashes and all 39 ZIP members match the delivered files. The archive SHA-256 is `2a688e42766cc5db4ff567fa17f16096e22ef2de10a1ed78966e628f09e94da6`. The repository checks passed for setup, gap reconciliation, partner release and index screening. Git flagged final blank lines in the local ignore file and three review scripts. They were retained for byte fidelity.

All 64 [research input hashes](INPUTS.csv) matched the original revision. Four files changed on the release branch under `05_Quality_Control/` — `GATE_LOG.csv`, `PMO_STATUS.md`, `TASK_TRACKER.csv` and `WAVE8_REVIEW/REVIEW.md`. The original verifier intentionally checks the research snapshot. To reproduce it from the repository root without changing the active checkout, run the following in a fresh temporary directory created by the commands.

```sh
review_dir=$(mktemp -d)
git archive 7a0d054c291e8e376e3708d9ccfc0e8e3a40ed5d | tar -xf - -C "$review_dir"
git archive 7d74d9c4d79c93aaa3760d01384c1517adf227de 02_Research/C1/v001 | tar -xf - -C "$review_dir"
python3 -B "$review_dir/02_Research/C1/v001/review/verify.py"
```

The archived [original check log](review/CHECKS.txt) also records a separate LibreOffice recalculation. Disposable test copies, third-party originals and working caches are excluded from this delivery.
