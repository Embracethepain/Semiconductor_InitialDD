# How the PMO verified the eight submissions

**21 December 2026 · Confidential · Evidence cutoff 19 December 2026**

[Findings](REVIEW.md) · [File manifest](FILE_CHECKS.csv) · [Recorded inputs](INPUT_CHECKS.csv) · [Sheets](WORKBOOK_CHECKS.csv) · [Selected originals](ORIGINAL_CHECKS.csv) · [Read-only verification](verify.py)

## What was checked

- **Git and scope.** Compared each PR with common parent `7a0d054c291e8e376e3708d9ccfc0e8e3a40ed5d`. The branch heads and full paths are recorded per file. Each contains additions confined to its own review. The integration commit `c7dc774d1ee4c812652c81a17583818de24de1f1` preserves all eight histories. The separate PMO reconciliation leaves all specialist bytes unchanged.
- **326 files.** 233 CSVs containing 26,528 data rows, 46 Markdown files, eight single-page PDFs, six workbooks, eight archives, 14 Python files, one JavaScript module, one HTML file, eight text manifests and an archive hash. Verified Git blob and SHA-256, parsed all UTF-8 tables, checked headers and row widths, inspected the memos and reconciled report conclusions with the registers and handovers. Ten tables contain headers only. They are available input schemas with no qualifying events.
- **Eight ZIPs.** All CRC and internal digest checks passed. The working folders contain 297 listed payload digests. Of 305 archived entries, 303 match those working copies byte for byte. In 02 the archived rebuild.py has an extra terminal newline. Only that entry’s digest differs inside the manifest. Both copies validate and no result differs. The separate 07 archive hash also agrees. A file outside an archive is recorded as such. Counts do not treat an archive as another source.
- **Pinned inputs.** Of 543 log entries, 541 supplied content hashes or Git objects match their pinned revisions. Review 03 lists A7 SOURCES.csv by path only and a local checkout entry describes its environment. Both exceptions are disclosed. The presence of a log entry cannot verify the extent of the author’s reading.
- **Claims.** The [claim index](CLAIM_INDEX.csv) covers all 514 main claim rows with their submitted treatment and limitations. Local reference tokens resolve to the source, claim, assumption or administrative logs. Review 01 direct records use the matching source key. Review 04 C23 expands ADMIN to project read IDs. The [test index](TEST_INDEX.csv) covers the declared proposition and decision tables, including the two methodological and test tables in 03 and proposition rows embedded in CLAIMS for 06 and 07. Read each verdict with the exact proposition. There are also 65 top-level assumption rows and 541 top-level source rows. The latter reuse the same underlying observations. Review 04 additionally consolidates 137 source references in 115 groups, including its 23 core records. These counts must not be added as independent corroboration.

## Independent tests and limitations

**Documents.** The targeted sample comprised 34 source references, including two project originals. Of the 30 available for passage checks, 26 matched supplied digests, two lacked a comparable digest and two TenderNed downloads differed in bytes. For those two the PMO compared term, parties and procedure identifiers with the corresponding EU notices and withholds byte identity. The Spanish TED notice is evidence of a wrong pointer only. Three Neos items and the EXATEL reference returned HTTP 403. No attempt was made to circumvent access restrictions. Other public references remain subject to the submitters’ access, translation, chronology and attribution limits. This was not a census of all external pages, an audit of private contracts or a current legal opinion.

**Workbooks.** Inspected package XML, formula caches, relationships and sheet structure. Recalculated disposable copies of all six files in LibreOffice and compared formula outputs by sheet and cell. Across 33 sheets and 2,212 formula cells, no errors or differences exceeded relative tolerance 1e-10 or absolute tolerance 1e-8. Blank and empty-string results were treated alike. Review 05 is a static workbook. Passing recalculation confirms consistency of supplied examples, including any unsupported assumptions.

| Review | Replay in isolated copy | Scope of observed result |
|---|---|---|
| 01 | MODEL/replay.py | Exclusive stock, complete sets, unknowns, 27 windows, 84 annual rows, 56 value checks and 20 duration points. |
| 02 | rebuild.py | 31 advance rows, 26 calculations and 352 availability rows. No accepted allocation. |
| 03 | replay.py and timing.py | 23 route and split screens, 120 lane rows, 47 grade rows × 27 windows and 11 A3 controls. Timing remains conditional. |
| 04 | MODEL/rebuild.py, check.py, test.py and frontier.py | Cash, dates, source links, payer sensitivities and 25 arithmetic or coverage checks. No certified draw. |
| 05 | verify.py and sizing logic | 463 claim links, 46 projects, 45 keys, 312 gate tests, 54 states, exact decimal boundaries, duplicate and spare tests. |
| 06 | MODELS/replay.py | Cost deltas, anonymous matrix and conditional controls. No fresh screening with MODELS/scan.py because the exact historic list snapshots were unavailable for reproduction. |
| 07 | Reproduction/verify.py and replay.mjs | Workbook and timing ties. In-memory B6 v002 and B7 inputs reproduced the mismatch, duplicate trial, unsupported comparator, missing, tie and tail tests. |
| 08 | MODEL/replay.py | 56 A comparisons, 20 B timing points, four transfer tests, 11 trades and the funding calendar. No blended valuation. |

**Rerun the PMO checks** from a full project checkout using `python3 -B 05_Quality_Control/Gap_Review_v002_Reconciliation/verify.py`. This offline command checks the pinned submissions, saved workpaper totals, original register fields, cross-review joins and selected calculations. It does not retrieve sources, execute specialist code or launch a spreadsheet engine. For the latter checks use disposable copies, the respective QA instructions and compatible runtimes. In particular the 07 JavaScript replay uses the artifact-tool workbook engine and reads the B6 and B7 copies below a repo directory. Preserve the submitted archives and manifests.

The PMO independently tied the 45 commercial keys, 27 date ranges, qualification limits, cash bridges, timing thresholds and portfolio scenario counts. The [handoff table](HANDOFFS.csv) distinguishes a matching definition from a usable record. All evidence, reviewer corrections and synthetic test results remain segregated from approved project decisions.
