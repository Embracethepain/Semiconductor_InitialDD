# Evidence and reproducibility notes

**Review 05 · 21 December 2026 · Confidential**

## Scope and versions

The valuation and commercial evidence cutoff is **19 December 2026 inclusive**. The materials below supplied scope, identifiers and checks. All post-cutoff project work and search activity are separated from customer evidence. No later customer event or publication has been used to infer an earlier right. Plans published before cutoff are plans even where their target periods are later.

| Embracethepain/InnoLight_InitialDD | Revision | Use |
|---|---|---|
| main | `7a0d054c291e8e376e3708d9ccfc0e8e3a40ed5d` | 40 files in review manifest, including current instructions, assignment, PMO, tracker, gate log, handovers, Wave 8 and B7 |
| main, pinned gap review | `92ddbe31664241441e5e7beb47fbd20aaa161b28` | Four files, including queue, crosswalk, controls and review |
| supplied local work | `55e12874f28eee770d422b8400943acb3d7f0a87` | 18 earlier files including source maps, reports and interim references. Earlier snapshot alone omits later review materials |

[Exhibit 18](EXHIBITS/18_project_read_log.csv) gives file paths, hashes and sections consulted by source group. A listing records the scope read, which may be selected rows or passages. A group URL in SOURCES points to its first document. Use exhibit 18 for the rest. B2–B5 v001, B6 v001 and v002 correction handover and B7 v001 were used within the restrictions in REPORT. No shared project edit, account-system access, live testing, spending, commercial communication or gate action was performed.

## Reading the evidence

- The PDF is the one-page answer. The spreadsheet provides searchable views of decisions, parent records, award dates, routes, gates, transfer and sources. It is a static index. The CSV files are authoritative for all fields. Import them as UTF-8 with identifiers as text to preserve leading zeroes. A pipe separates multiple references.
- For a main claim, join CLAIMS to SOURCES on each source ID or filter exhibit 19, which already expands the join. A fact about an issuer announcement verifies its content only. Inferences evaluate the evidence at the described scope. Hypotheses M-D and M-E remain unproven. M-A to M-C state classification and model assumptions. Missing data are unknown. All public records give publication or availability information separately from access. A source may bound an event without supplying an actual day.
- Each U record draws on project IDs in 02 and its own public sources. B4a-DED and B4b-X rows retain their historical IDs. Use those row locators with INT04–06 and the relevant U, A and T evidence. Gate rows have distinct G IDs. State calculations D share IDs across their directional checks. For an unresolved gate or physical result, its source list bounds the observed scope. Public sources cannot establish absence in inaccessible private systems.
- A01–38 are the award and service ledger. R01–06 test possible routes. M01–08 describe unmatched existing-coverage checks. T01–22 test individual propositions. B01–04, B09 and P02 concern the unresolved future determinations. Exhibit 16 joins the queue to nine older gaps. B02 has no earlier crosswalk ID. Exhibit 21 isolates dates. Exhibit 22 follows B7-Q01–19. No signed purchase form has been imputed.
- 117 public evidence entries, five registry searches, 11 project groups and one calculation record yield 134 source IDs. Origins may repeat. Exhibit 05a includes 188 result rows across overlapping searches. A hit is an index record. It is neither evidence of an additional award nor a count of fully read notices. Exhibit 20 describes search failures and scope. No proprietary documents, private contact details or scraped originals are packaged.

## Checks completed

1. Reconciled all project IDs, inherited gate vectors, historical flags and G09 values across B4a E9.2, B4b E9.5, B5 E10.2 and B7 E12.2, including 64 historical detailed gate observations. Reconciled 46 projects, 45 keys, the exact seven exclusions, eight detailed files, nine link references and two separate legs for 001.
2. Verified 39 scoped reviews × 8 gates, 54 state checks, 30 calendar entries, 10 B7 record fields, 19 diligence questions, one negative transfer, 22 tests and six mapped briefs. The 28 separate verdicts comprise 3 supported, 13 contradicted and 12 unresolved. Wording and scope determine the meaning of each verdict.
3. Checked 134 unique main claims against 463 claim-source pairs. No empty CSV fields or unresolved source IDs in the joins. Unknowns appear explicitly. Checked TED procedure identifiers, the conflicting pointer and original Dutch text. Checked the Neos PDF delivery paragraph separately from its webpage date. Public originals may change after access. Hashes refer to the bytes retrieved.
4. Isolated sizing checks use exact rational numbers. The 116 Gbit/s threshold, adjacent values, shared pair envelope, spare and invalid inputs were tested. These checks are independent of the two historical workbooks and provide no operating forecast. No customer state had enough information to calculate residual demand.
5. The PDF renders on one A4 page. Inspected sample renders of all seven spreadsheet tabs. Verified exported row counts, table filters and absence of cell errors. The spreadsheet holds evidence only. No live customer or financial model is embedded.

## Reproduction

Unpack the complete archive. Run `python3 verify.py` from its Review folder with the Python standard library. The script reads only the package and validates the joins, flags, counts, boundary inputs, workbook tables and supplied checksums. Run `python3 sizing.py` in a working copy to rebuild exhibit 12. It accepts exact decimal strings or integers and rejects missing, floating, negative or invalid utilization values. Reverification of the underlying disclosures requires the URLs and authorized project revisions above. Reproducing the arithmetic cannot verify buyer permission, timing, physical feasibility or current legal eligibility.
