# B5 v001 · Delivery record

**Submitted for review on 20 December 2026.** The commercial assessment uses the 19 December 2026 cutoff. The standalone comparison remains provisional. B4b acceptance, GB2 and the B5 release remain pending.

| Record | Reference |
|---|---|
| Project folder | [B5 v001](../) |
| Submission base | [3ea3b1e522368bf6e04ace5e24ca06041687a5d8](https://github.com/Embracethepain/InnoLight_InitialDD/commit/3ea3b1e522368bf6e04ace5e24ca06041687a5d8) |
| Document commit | [73e436467b3735563df1d489b65eceb1a7a6cce1](https://github.com/Embracethepain/InnoLight_InitialDD/commit/73e436467b3735563df1d489b65eceb1a7a6cce1) |
| Review | [Pull request #9](https://github.com/Embracethepain/InnoLight_InitialDD/pull/9) from `assignment/B5-v001` into `main` |
| Read first | [Handover](../HANDOVER.md) · [Committee brief](../B5_Committee_Brief.pdf) · [Report](../REPORT.md) · [Threshold workbook](../MODELS/B5_thresholds.xlsx) |
| Verification | [File receipts](RECEIPTS.csv) · [Issued manifest](../SHA256SUMS.txt) · [QA record](../QA_REPORT.md) · [Original ZIP](B5_v001.zip) |

The original ZIP contains 44 files and their checksum manifest. All 45 files match the corresponding project files byte for byte. The original download and the repository archive use identical bytes. The three supplemental research notes are separate from the issued package. The 50 receipt rows cover these 45 files, three notes and two archive paths. The receipt and this delivery record are additional administrative files.

All 68 input files matched their recorded SHA-256 digests at the cited revisions and at the submission base. Setup, integration, index screening, 00, Wave 2–5, interim gap and B5 checks ran successfully. The A5a and B4b historical release check ran on the clean launch revision 94d4ebb. The existing W5-05 rounding exception remains open. Run `python3 02_Research/B5/v001/verify.py` from the project root to replay the issued checks.

This record supplements the original handover without changing the issued files. The assignment branch preserves the submission for PMO review. No changes were made to the shared approval records.
