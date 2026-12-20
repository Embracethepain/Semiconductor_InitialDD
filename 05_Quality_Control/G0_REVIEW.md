# G0 management review · Assignment 00

> Historical review. Franz subsequently approved G0 conditionally on 20 December 2026. See the [current review and decisions](INTEGRATED_REVIEW.md).

**20 December 2026 · Recommendation to Franz — ACCEPTED_CONDITIONAL for A1 and B1 only**

The corporate baseline supports investigation of what the company already controls and sells. It does not establish an unmet procurement need, incremental customer access or an investment budget. Keep 00 at SUBMITTED pending Franz’s decision. No shared register or model has been released.

## Decision requested

Approve the corporate baseline and proposed 2027–2031 comparison rules for the two baseline assignments only, subject to the limits below. Authorize PMO to prepare the scoped A1 and B1 handovers. Keep restricted role material, investment approvals, A6/B6 underwriting and all other task releases outside this decision.

## Submission and evidence

The repository copy omits private source URLs and the P08 filename. The PDF is unchanged. The submission identifies itself as **DD 00 v2.0**. PMO used **v001** for its first local receipt, retaining the supplied filenames and bytes. The two labels identify document and receipt versions respectively.

- [Seven-page brief](../02_Research/00/v001/repository/ZJI_DD00_brief.pdf) covers the report, evidence limits and handover on page 7.
- [Workbook](../02_Research/00/v001/repository/ZJI_DD00.xlsx) has 36 sheets. [Repository ZIP](../02_Research/00/v001/repository/ZJI_DD00_data.zip) contains 43 files. All 41 tables listed in its [manifest](../02_Research/00/v001/repository/data/00_Manifest.csv) have matching row counts. The remaining files are the manifest and README.
- [Handover](../02_Research/00/v001/repository/data/Handover_Guide.csv), [claims](../02_Research/00/v001/repository/data/E00.4_Claims.csv), [dictionary](../02_Research/00/v001/repository/data/E00.4_Dictionary.csv) and [requests](../02_Research/00/v001/repository/data/E00.4_Requests.csv) provide 16 claims, 18 definitions and 11 internal requests. The source table contains 98 entries, including references to local and external versions of the same disclosures. Do not count these as independent confirmations.

| Test | PMO finding | Permitted reliance if accepted |
| --- | --- | --- |
| E00.1 · Company and financial baseline | All 19 prior filing checks matched. Nine-month operating cash of CNY 8.008bn less CNY 9.161bn of long-term purchases gives a CNY 1.152bn shortfall using unrounded inputs. Financing contributed CNY 47.946bn. | Use consolidated PRC figures with their periods and reporting basis. CNY 53.489bn of September cash does not establish transferable capital. Keep historical cash measures separate from project FCFF. |
| E00.2 · Roadmap and channels | The company reports supply arrangements, existing coherent products and ongoing development. Evidence of a relationship or demonstration cannot establish customer approval, allocation or sales. | A1 tests qualified rights by part and site. B1 tests product maturity, exact buyer and channel coverage. Recheck originals for claims 006–008 and 011 before relying on them. |
| E00.3 · Existing strategy | Residual and Plan compare ongoing expansion against conditional alternatives. Existing mitigation and global reach could already address demand. | Transfer A-LAS-001, B-COH-001 and B-LIT-001 only as hypotheses. Do not infer unmet requirements from missing data or count one shipment twice. |
| E00.4 · Capital and dictionary | The allocation model reconciles to HKD 60,829.7m estimated net proceeds. Actual remaining proceeds are unknown. The four illustrative annual benefits per CNY 100m reconcile to 25.11, 26.47, 27.85 and 29.98m. | Use 19 Dec 2026, nominal CNY millions, dated FX, ACT/365, 2027–31, entity cash taxes, unlevered FCFF and no perpetual value in reference. Use DN, REF and UP consistently. SQ, ALT and INIT are alternatives within each scenario. Rates of 8%, 10%, 12% and 15% are sensitivities only. |

## Conditions and corrective actions

1. **Material · Restricted evidence.** The specialist’s P08 names a different file and cites pp. 2–6 and 11–15. PMO has INV-014 and proposed pp. 1–6 only. Neither file equivalence nor the specialist’s permission scope is established. Exclude P08, 00-CLM-012 and G-ORG-001 from A1/B1. Confirm identity and authorized scope before any role work. No private link or restricted text should travel with these assignments.
2. **Material · Source provenance.** The work cites the prospectus, interim filing, issuer records and other public sources. PMO did not independently verify every external source. Preserve origin, publication, event, period, access and locator fields on transfer and flag unavailable dates. Exclude P07 from cutoff-sensitive claims pending proof of availability. Verify cash restrictions and actual deployment separately. Do not assign a spending ceiling.
3. **Material · Handover format.** The PDF, workbook and CSVs collectively supply the four requested exhibit groups. The submission lacks separate standard Markdown files, a fully normalized assumption ledger and full §7 metadata. Accept the alternative format only for this limited handover. Before publication PMO should map the approved subset into the project schemas, with unknowns recorded, and keep the original version immutable. Require missing assumption IDs, evidence locators and specialist QA before wider release.
4. **Material before economic modeling · Savings sign.** MD09 wording could read as deducting procurement savings. Paths treats contribution as including validated savings. Define a cost reduction as a positive benefit exactly once, either through lower costs or a separate benefit. A6/B6 must reconcile that convention before calculations. In the 14 forecast capex records, column G is the signed outflow and H the positive spend. The exported sign change is explained and reconciles.

## Verification boundary

[Reproducible checks](check_00.py) · [Results and SHA-256 digests](G0_CHECKS.txt) · [Prior filing checks](G0_SPOT_CHECK.csv)

PMO recalculated the workbook in memory using the spreadsheet runtime. All 79 controls returned OK. All 1,979 formula texts matched the export index. PMO also reconciled 798 series values after the documented capex sign treatment, 133 quarter differences, 20 discount factors, allocation totals and repurchase totals. The separate amount search found all 299 tested numeric entries in five local filings. That search alone cannot validate a line, reporting basis or column. No independent audit of every source, Excel-native recalculation, full investment model validation or spending decision is implied.
