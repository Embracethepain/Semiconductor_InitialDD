# InnoLight diligence workpapers

**Confidential • 20 December 2026 • Public evidence through 19 December 2026**

## Where to start

1. **gap_register.csv** contains the 112 original IDs, their questions in review order, the reported issue type, the independent answer, the quantitative test, the limitations, dates and links. The first eight are included within the 40 high-priority items. The smaller first_eight.csv is a decision checklist and index to the most relevant exhibits.
2. **gap_to_sources.csv** gives one row per gap and source, including both reports’ page numbers and a clickable URL in viewers that recognize links. Each gap can have several sources. Use the locator to check the assertion. The PDF’s evidence keys lead to the source directory. The report’s HTML version adds search, the original concern and adjustable scenarios.
3. **Evidence_appendices.html** consolidates the supplementary notes and financial tables for reading in a browser. The individual text versions and data remain in the six subject folders. For a Chinese original, use the title and page references, including the printed pagination where specified.
4. **sources.csv** indexes the report’s 312 source keys. These represent 284 distinct external URLs and 24 project links. The 139 external URLs absent from the review register include mirrors, additional references and later leads. Of those, 129 also lie outside both follow-up registers. Counts measure retrieval breadth. They do not measure independent confirmations.

## Scope and evidence standard

The attachment InnoLight_review.pdf supplies the scope and original questions. The original source baseline is the InnoLight_InitialDD repository at 94d4ebb4dc25e3960403cef3fa66ae0af9eaf067. A5a and B4b at 4c6fe1c0d296bf9ac982d1d4f9935eece3cdf447 provide subsequent leads only. Administrative review dates are distinguished from publication dates. The project is needed to open private links. Licensed source originals unavailable for independent review remain transcription-only evidence. No private accounts, nonpublic purchase schedules, company contacts or interviews were used.

“Closed” answers the precise question, including a reproducible negative control result. It does not certify a transaction. “Partially closed” leaves a specified decision input unverified. “Open” means the central exposure, causal link or required observation remains unresolved. High confidence indicates direct, reproducible support for the stated finding. Medium confidence indicates a documented partial answer with a material scope or transfer limitation. Low confidence indicates that proxies or absence of identifying evidence dominate. A low-confidence commercial determination can include high-quality public facts. The 4 closed, 98 partial and 10 open dispositions concern separate questions that may depend on the same records.

Treat public statements as evidence of what was reported. Scenario prices, yields, lead times, discount rates, probabilities, thresholds and quantities are illustrative unless linked to a disclosed term. Zero credit in an underwriting case is a decision convention. Unknown volume remains unknown. Shares of a case grid are not event probabilities. Never add nested or competing scenarios.

## Evidence trail

- **selected_primary_evidence.csv** links 17 short, text-checked excerpts and table values to the first eight questions and the supplier advance discrepancy. Spacing is normalized. The English interpretations and stated limits are analytical notes. File page numbers count the first PDF page as one. Where these differ from printed pagination, both are supplied for key readings.

- **extended_source_register.csv** includes supporting references beyond those cited in the core report. Some are inherited metadata or leads only. Source keys are not necessarily unique events. E01 and B4b-SRC-NW refer to the same Neos release. B4a-SRC-CN and H82 are language versions of one prospectus. Carrier releases and press articles about the same installation count once. The A3 and central alias files under inputs map local labels. Dates, retrieval status and original scope govern use.
- **external_retrieval.csv** lists 355 baseline and 106 follow-up URLs, including a second URL with matching file bytes. The baseline screen required at least 500 extracted characters and no tested access/error marker in the opening text. It retained 342 candidates. This is a conservative initial screen. A PDF, dynamic page or JSON article can fail extraction while remaining accessible through its published source. Manual recoveries are noted separately. Byte digests may change on dynamic sites. This file covers the project sweep. Separate subject files cover new sources.
- **hyperresearch_manifest.csv** records 449 notes in the main Hyperresearch 0.13.3 index. Fetch and text import may record the same publication. The provider did not have built-in open-web search. Public issuer archives, exchanges, procurement portals, standards bodies, official legislation, data APIs and direct source retrieval supplemented discovery. The sample search file shows five local searches. Subject-level batches overlap those records. Index presence alone confers no verification.
- **X-06_claim_check.csv** screens all 596 original claims for availability and possible common origin. A candidate must pass the text screen and have a full publication date through cutoff. Related sources are grouped using matching bytes, registered parent links and identified repeated events. This conservatively groups the PO claim with a later management restatement. The first date is the earliest qualifying link in that claim. It need not be the first public disclosure anywhere. **X-06_decision_origins.csv** adds 15 judgments about material events and duplicate coverage. The offline checks reproduce candidate counts using the saved family assignments.
- **X-02_held_services.csv** retains all 38 held cases. A text screen for InnoLight, TeraHop and Chinese equivalents covered 135 distinct selected case records. Silence does not resolve private-label, OEM or distributor overlap. The original market screen was selective and cannot establish a market size.

## Calculation files

Run `python reproduce.py` from the extracted folder with Python 3.10 or later. These diagnostics use only the standard library and local inputs. They recreate the numbered scenario tables except X-02 and X-06, which contain evidence reviews. Run `python verify.py` on a fresh extraction to check the supplied files and joins.

| Files | Interpretation |
|---|---|
| 00-01 and 00-09 | Group cash sensitivity using S034, S081, F140 and H82. A separate normalized order test varies the share outside the window and price paid on retained volume. |
| A3-01 and A3-02 | The first tests single-window shortfalls under distinct approved sets and a common process cap. The second scales the relative chart heights in RLC p14 to separate Citi estimates from A3-SRC-101. The chart has no legible numeric unit axis. Do not treat these hybrid values as a published forecast. |
| A3-11 and control_tests | Joins 630 records to annual and market assumptions, verifies exclusive outcomes and identifies 72 active substitutions lacking switch cost. Eleven coverage checks, two outcome checks and twenty fee checks exercise controls on synthetic cases. The original project workbooks remain unchanged. |
| A4-03 and X-05 | ACT/365 from 19 December 2026. A fee must beat both continuation and an equally effective alternative under the stated assumptions. The comparison excludes options lacking eligibility. Weekly cash floors and legal release are separate prerequisites. |
| B4a-04 and B2-08 | Two terminal positions per optical span, calculated separately for the two destinations. Positions need not imply new pluggables. The bid table shows supplier proceeds and required buyer value under 81 combinations, anchored on one vendor illustration. |

## Other supporting files

- **Finance** includes the 13-week stress, proceeds reconciliation, capital and contingent claims, dated event checks, warrants, investment returns and references.
- **Suppliers** includes 41 capacity records, 58 exposure tests, 74 source entries and the additional ownership checks. Tests retain the original denominators.
- **Engineering** includes the 78-field architecture comparison, 320 checks and source digests. OIF Table 1 at B1-S23 supports 24.0 dB at receiver E / transmitter C. It gives no vendor attribution.
- **Procurement** includes the 45 purchase screens, 186 TenderNed notices and Newport distance proxies. The tender extract is scoped to the issuer, period and search recorded. Negative results cannot exclude a private call-off.
- **Market_access** includes 52 jurisdiction and transaction checks. Rules may change. The analysis cannot replace product-specific classification or legal clearance.
- **Buyer_economics** includes the USAC inputs and queries, 131 benchmark cases and 13 workbook tests. Run `python buyer_benchmarks.py` in that directory for the benchmarks. The original B2 workbook is supplied solely to reproduce control failures. **Do not use it to bid, price or authorize a transaction.** Running `python buyer_regression.py` there requires openpyxl and LibreOffice with soffice on PATH. It recalculates disposable copies. Floating-point details and recalculation behavior can differ across applications.

All CSVs are UTF-8. Import the identifier columns as text to preserve leading zeroes and avoid date conversion. Where a table joins multiple keys, the delimiter is a vertical bar. Documents behind links can change or require access. This package contains analytical extracts and references. No third-party report archive is redistributed.
