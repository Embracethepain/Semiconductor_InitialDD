# A2 quality and evidence record  |  v001

**Recommend conditional review of the engineering inputs.** Technical priority is supported for specified builds. Neither a shortage nor prospective customer qualification is established. Withhold approval of exposure, strategic rights, supplier selection and investment conclusions. The package is a local preliminary submission, awaiting PMO review.

## Scope and input control

- Work date 20 December 2026. Evidence available through 19 December 2026. Later access and administrative dates do not enter the assessment. Forward dates refer to expectations or engineering cases. No post-cutoff findings enter the base.
- Reviewed the supplied LAUNCH_A2_v001.md and the matching project release. The user’s A2 request governs the task. The launch record supplies scope and definitions. No external publication, repository push, outreach or commitment.
- Project main revision bad4f349c4e271d1c458c37c9b08e606a9741993. The preflight setup check and A2 thread check returned ready before writing, using input fingerprint 05ab0888c49e8e0f761ecf9fa1414e249515af7cccb4a25695e9a4eda24da4a7. The manifest is 05_Quality_Control/INPUTS_A2_v001.csv. Project edits confined to 02_Research/A2/v001/.
- Reviewed AGENTS.md, PROJECT_BRIEF.md, RESEARCH_PLAN.md including §§6–7, SLIDE_BLUEPRINT.md sections 3, 5, 6 and 13, the original v2 assignment, integrated review and 04_Financial_Models/MODEL_DICTIONARY.md. Used the released extracts under 05_Quality_Control/Inputs_v001/ for A2_claims, A2_assumptions, A2_facts, A2_requests, A2_reconciliation, A2_E3.1 and A2_source_lookup. A1 v001 E3.3, Requests and Allocation and selected shared source entries provided navigation. Company filings include the project copies of 2026_HY1_Report.pdf and 2026_Q3_Report.pdf. Q3 provided context only.
- Scoped 00 and A1 v001 material is available under G0-D02 and A1-D01. No claim of reviewing or accepting unrestricted predecessor handovers. A1-B02 through B04 govern aggregate sourcing, coherent capability and pooled optical-engine revenue. A1-B06 and PMO-012 exclude disputed advance balances and aging. A1-B07 and B08 prohibit presuming coverage from ownership or identity leads. The issuer's qualitative procurement statements remain attributed. Excluded analyst records were not used.
- Chinese and English public research covered issuer and counterparty disclosures, HKEX, Chinese originals on public mirrors, dated product sheets, implementation agreements, public IEEE proposals and ballot records, and scientific conference materials. Hyperresearch used a broad search and five focused investigations, competing analyses and critical review. Retrieval batches were staggered to fit concurrent capacity. Public document discovery used publisher indexes, official links, Chinese and English keywords, scholarly metadata and citation trails. Search hits alone were excluded.

## Evidence controls and access limitations

| Check | Result and treatment |
|---|---|
| Source identity | The source table contains the publisher, original title, version or date, event, period, locator, public link, origin and evidence. Numbers in brackets map directly to A2-SRC suffixes. The shorter report cites the rows relevant to its text. Other rows support exhibits or corroboration. |
| Timing | Chinese FY25 printed p.11 and H1 pp.10–11 replace approximate lookup pages. The H1 filing index and signature differ. The official project PDF and public mirror were checked. Direct CNINFO web access failed DNS resolution. The 11 September English interim filing confirms availability well before cut-off. Report language versions are one issuer observation. |
| Evidence weight | A2-SRC-008 is a commissioned industry comparison in a draft. It informs a sensitivity only. Vendor claims and demos are records of statements. IEEE contributions are proposals. Review of selected ballot dispositions does not establish a final normative PMD table. The OIF agreements are controlling only for the specified configurations. |
| Access | The OIF general events index triggered a login wall. Specific OIF agreements and TeraHop event sheets were directly accessible. The IEEE hybrid 1.6T 2×FR4 paper, DOI 10.1109/ECOC66593.2025.11263191, was unavailable beyond metadata and was excluded. The 400 Gb/s ISLC result in A2-SRC-065 is a title only. The TFLN paper in 061 and device papers in 063–064 are bounded by publisher abstracts and pre-cutoff record deposits. Conference abstracts 048–050 and 062 support their stated results only. Intel 038 was available in full. |
| Exclusions | Undated product pages, unspecified mappings, unverified customer identities and unsupported release dates receive no base credit. Source 044 is a dated vendor item on a dynamic newsroom page. Use dated release 046 for its availability statement. No undisclosed BOM, supplier interest, pricing, sales forecast or share allocation inferred. |
| Rival explanations | Existing sourcing may suffice. A migration to SiPh can remove EML demand. Separate electronics, assembly yield, receiver, cooling and customer approval can bind first. A better grade or matched alternate may close the power window. Reversal tests appear on every control row and in OPEN_QUESTIONS.md. |

## Reproduction and analytical checks

Run the following from the A2 v001 directory with Python 3 and its standard library.

```bash
python3 MODELS/recalculate.py
python3 MODELS/validate.py
```

The first regenerates scenario, migration, split and external-power outputs from the stored baseline. The second reads the issued tables and spreadsheet formula caches independently. It checks unique IDs, references, source-date bounds, decision tree coverage and branch exclusivity, matched units, five complete periods and missing-value handling. It also recomputes intensity and optical budgets and compares the stored workbook results. The workbook is an independent editable view. For what-if work, save a copy. The verifier expects the issued baseline.

- **Data integrity.** 67 source records, 100 claims, 20 assumptions, 27 routes, 22 control points and all 17 A1 matrix IDs. All routes have a single terminal branch. The annual dataset has 405 unique rows. There are 21 migration tests, ten CW budget cases and four OIF power tests. The workbook has 130 formulas. A passing calculation is not evidence that the underlying design has been adopted.
- **Arithmetic.** Independent DR8 cases give eight, four and two active CW sites. Dual FR4 gives eight, four and four under symmetric assumptions. Doubling a passive split requires 3.0103 dB. Raising the assumed input from 70 to 100 mW supplies 1.5490 dB. The 1.4613 dB difference requires verified headroom. The low-corner loss ceilings for the four external cases are −0.5, 0, 2.5 and 3.0 dB. Both extreme limits matter.
- **Boundaries.** No assembly, wafer, procurement or revenue number is inferred from a lane, fiber or carrier alone. All 405 actual yield-adjusted purchase quantities remain unknown. No blanket stage durations, hit rates or market probabilities. The cost-per-accepted-unit threshold is in E3.4_spec.md. Annual cash flows are outside A2.
- **Visual review.** Inspected all six PDF pages and all three rendered worksheets. Verified the negative sign in the low-power corner and checked the workbook’s 1.46 dB result against the independent calculation.
- **Citation review.** The review of 164 sentence–source pairs found two claims that needed narrowing. The 800G receiver check now refers specifically to multimode VCSEL links. Cross-lane controls apply to a shared source such as a splitter or comb. All 47 numbered report references match the source register. The remaining records support the exhibits or corroborate the evidence.
- **Offline review.** Tested all six views of the self-contained HTML in Chromium with the file contents loaded in memory. Confirmed the detail panel, a filtered 2031 export for A2-AR-09 in the UP case, the downloaded CSV and the narrow-screen layout. External publisher links require a connection. Filtered exports preserve the underlying row values.
- **Model review.** Ran the scripts on a separate copy. All generated files matched byte for byte. The verifier checks the cached result of every formula in the three worksheets. The external-power worksheet uses “Check further” for the same nonempty static interval labeled “Screen further” in the CSV. Both require installed tests.

The Hyperresearch final integrity check passed on 20 December 2026. The DOI retraction check resolved all 12 records it tested and flagged none. A separate format check prompted manual review of the handover and the three exhibits, each delivered as linked specifications and tables. These checks cover report integrity and arithmetic. Engineering sign-off requires the internal evidence listed in OPEN_QUESTIONS.md.

See HANDOVER.md for downstream use and RECONCILIATION.csv for the project reference corrections. No decision or exhibit has been marked final.
