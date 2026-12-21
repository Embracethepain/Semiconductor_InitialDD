# C3-M01 · Conditional resource and budget model

**Both files open on Hold.** [Workbook](../C3_Resources.xlsx) and [input definitions](../ASSUMPTIONS.csv) are diagnostic. v005 governs over any report or legacy workbook. No personal identifiers or operational information belong in the extracts.

## Using the workbook

1. **Decision A10** selects neither (1), A only (2), B only (3), a possible joint check (4) or a known collision (5). For case 4, G10 requires an independent compatibility confirmation. A solved pre-start conflict ends the decision and triggers a new entry test. Never offset A and B margins. The selector displays a time screen. The economic and legal approvals remain separate.
2. **Hours 5–18** retain the fixed split. Rows 19–21 take synthetic gross and embedded hours, distinct REF- codes and proof flags. Enter explicit zero only with support. Embedded hours cannot exceed the duty or cumulatively exceed that file’s subtotal. Rows 25–26 require distinct calendar references and complete proof. Each 1 means every relevant allocation or calendar control was independently checked including signed availability, authority, expiry, backup, conflict and displacement. A blank or 0 holds. The flags summarize checks, they cannot authenticate records or inspect calendars. Use the controlling C2-H01 v002 for formal sizing. No spreadsheet can permit entry.
3. **Cost** takes normal hours per FTE for the local window, blended loaded hourly rate and residual cash PV and displaced after-tax cash PV in CNY. Use positive deductions and explicit supported zeros. Window FTE = incremental assigned person-hours / normal working hours per FTE in that window. This is utilization equivalent across functions. Never assume one full-time person can cover dissimilar roles. R10 = no initial allocation. Rows 23–24 require complete cost fields. Residual charge = additional cash outside accepted path schedules + remaining displaced cash after substitution. Keep the fully loaded diagnostic separate. For work built into a line, blend the rate there and enter only incremental effort elsewhere. No conversion of allocated overhead into avoidable cash.
4. **Gates** shows one gross limit per stage. Cumulative gross = previous gross plus newly irrevocable exposure even if cash is later. A G3–7 unknowns prevent a cumulative estimate. No recycled deposits, netting of contingent obligations or escalation of limits. B S4 requires a matched trial quote, protocol, evidence of decision impact, signed rights and strict affordability. S5 requires separate order and credit approval. No S6 rollout. A later unknown cap blocks action.
5. **Parity B5:C5** varies the unit present cost in CNYm and rate. The default 10% is illustrative. Each row sets entry cost plus its discounted receipts and reversals to zero. The 10-day receipt moves to 21 December 2027 then reverses on 31 December. The one-year move reverses on 31 December 2028. B uses year-end receipts only. None is a winning result. Use [the export](../EXHIBITS/E14.9_annual.csv) at 8%, 10%, 12%, 15%.

## Applying the controls outside this package

Use one obligation and immutable revision per signed comparison. Expand [event intake](../EXHIBITS/E14.9_event_template.csv) by person, asset, date and duty. Keep local times and convert to one zone. Calendar availability is normal capacity less ordinary work, other mandatory commitments, absences and protected reservations counted once. Check staff and facility overlaps as half-open intervals. Distinguish readiness from expiry. The last permissible decision is min(deadline minus remaining downstream lead for that deadline). The latest review start is that time less the critical review path. A rejection terminates the review even when hours remain.

For every shared original, assign one source-of-record owner, one event key and one allocation. If common cost must be distributed, use documented attributable usage weights summing to one, with a unique invoice and cash date. Unknown weights stay unallocated at the common level. The group schedule records one payment. Separate files cannot claim the same staff minute. Reusing an output changes only evidenced adaptation costs. The original C2 split stays fixed until separately reapproved. Deduplicate setup, tooling, travel, tax, inventory, credits, refunds and warranty by the same principle. No ownership benefit from merely reallocating current overhead.

**Economic bridge.** Use the [empty comparison](../EXHIBITS/E14.9_cash_template.csv) only to structure the upstream signed records. Preserve transaction currency and actual tax, FX and cash dates. Convert native millions using CNY per foreign unit, eliminate intragroup cash and keep restricted distributions separate. Operating FCFF = EBIT + D&A − unlevered cash tax − cash capex − increase in operating working capital − other incremental investment + net recoveries. Net state cash = matched operating FCFF less still-unbooked cash costs and still-unbooked displaced FCFF. Do not double deduct when the counterfactual already includes the lost work. Keep investment subscriptions, distributions, transfer prices and enforceable rights separate.

For scenario s and state k discount each path from 19 December 2026 by (1 + r) raised to minus actual days / 365. Show core 2027–31 and entry, extension and closure cash separately. Increment = PV(INIT) − max(PV(SQ), PV(highest feasible other complete path)). Require positive results against each comparator and above the approved floor. Do not compare unmatched economic units or sum initiative NPVs. Report joint interaction only as VAB − VA − VB + V0. C1-M01 v002 requires an independent Signed schedule for each path. Use actual same-day lows, 13 weekly minima, 61 monthly minima and last obligations by payer. Gross and no-recovery loss need distinct signed caps. An unknown holds.

**Specialist links.** A6 v002 Access and Quote are diagnostic only. Check opening and tail separately. F < H for an independent inception fee where H is the smaller pre-fee PV advantage. A7 T08/F5 v002 controls funding. B6 v003 binds all feasible M0–3 routes or documented exclusion and the same product or signed equivalence. Preserve 2032–33 and later obligations. For B7 Pilot v002, split the selected expensed trial from other pre-sales costs at identical dates and tax treatment. Restore only that trial to reconstruct pre-trial cash and deduct it once. Convert B6 CNYm to CNY once. Each Pilot B19/B20 must reconcile to the selected Comparison F/G times 1,000,000 within strictly less than CNY 0.005. No 1% factor. Do not rely on the model without G09. Do not combine 104-pair and 100-pair illustrations. See [v003](../../../04_Financial_Models/Controls_v003/HANDOVER.md), [v004](../../../04_Financial_Models/Controls_v004/HANDOVER.md) and [v005](../../../04_Financial_Models/Controls_v005/HANDOVER.md).

## Reproduction

The workbook stands alone for diagnostics. Rebuilding the project extracts requires the private, pinned v005 input tree at the revision in HANDOVER.md. From the C3 version folder use an isolated temporary directory with the bundled JS runtime, Python 3 and ReportLab. The PDF uses Liberation typefaces. Scripts never retrieve private data. Public retrieval metadata is a fixed reviewed input.

~~~sh
workdir=$(mktemp -d)
ln -s "$CODEX_PRIMARY_RUNTIME_NODE_MODULES" "$workdir/node_modules"
python3 -B MODELS/exhibits.py "$workdir"
python3 -B MODELS/register.py
python3 -B MODELS/test.py
cp MODELS/book.mjs "$workdir/"
(cd "$workdir" && "$CODEX_PRIMARY_RUNTIME_NODE" book.mjs "$workdir")
python3 -B REVIEW/brief.py
python3 -B REVIEW/verify.py
~~~

Compare the temporary workbook with the issued file by formula and value. The builder exports before running its 23 in-memory assertions. Screenshots, inspection files and test values stay outside the delivery. Keep approved copies immutable. Portable CSV data retain full precision and source IDs. File hashes reflect the issued binaries.
