# A6 and B6 financial model corrections

**PMO validation · 21 December 2026 · Confidential · Valuation date 19 December 2026**

**Use v002 for controlled testing.** Both A6 input failures and the B6 expense failure identified in the [original review](../WAVE7_REVIEW/MODEL_VALIDATION.md) now block the affected valuation. The 4,065 default formula results are unchanged. The original decision to defer new commitments stands. No live investment or commercial return has been established.

| Workbook | Operating guide | Scope |
|---|---|---|
| [A6 economics v002](../../02_Research/A6/v002/A6_Economics_v002.xlsx) | [A6 handover](../../02_Research/A6/v002/HANDOVER.md) | A6-M01 · W7-03 · 19 revised formulas and 14 new input validation ranges |
| [B6 underwriting v002](../../02_Research/B6/v002/MODELS/B6_underwriting_v002.xlsx) | [B6 handover](../../02_Research/B6/v002/HANDOVER.md) | B6-M02 · W7-05 · 236 revised formulas and 20 new input validation ranges |

## 1. Reproduce the three failures

The examples use disposable test data in nominal CNY millions, except where specified. Each starts from a fully populated synthetic case with a 10% annual discount rate and actual days divided by 365. No test inputs remain in the delivered models.

| Test | Result in v001 | Result in v002 |
|---|---|---|
| A-floor · Set week four to zero after the local cash floor, Access B25 | Quote remained Ready with a +0.406247 advantage and a 0.906247 fee boundary. | Access B19 and Quote B6 show Hold. Quote F8 is Unknown and G8 is Withheld. |
| A-sign · Enter −CNY 1m per unit in Quote C96 on one zero-revenue S2 unit | The reversed cost created a +0.406247 advantage after a 0.5 fee. | Contribution and cash flow are Unknown. The advantage and fee boundary are unavailable. |
| B-sign · Enter −1 of 2028 pilot expense in Cash D91 | M1 value rose from 0.647291 to 1.470937 while Checks E21 passed. | Cash D121 and Checks E21 show Check cost. Cash D109 and Comparison E7, G7 and H7 are Unknown. |

## 2. Apply the corrected rules

- **Liquidity.** All 13 weekly lows must exceed the applicable local floor. The 61 monthly lows retain the original nonnegative rule. Weekly headroom displays six decimals in CNY millions. Zero, −CNY 1, missing records or a failed authority flag block the quote. +CNY 1 passes the weekly arithmetic test if all other conditions hold. Treasury must verify the record, payer, intraperiod low and final obligation separately.
- **Costs.** A6 checks unit and displaced costs across three paths and six dates. B6 checks 14 expense categories across four paths and eight periods. Entry rules highlight errors. Formula checks also reject a negative cost pasted past a validation prompt. Missing inputs remain unknown. Signed cash tax, working-capital movements and genuinely negative investment outcomes remain possible. A credit requires an independently supported reconciliation and must be counted only once.
- **Whole units.** One calculation engine rounded 29% of 100 down to 28. B6 now rounds the product to 12 decimal places in units before applying the existing whole-unit floor. Exactly 29% yields 29. At 28.9999999%, only 28 are achievable and 29 accepted units block valuation.
- **Tail shares.** One engine returned a division error for a zero-value comparator. Comparison E43:E46 and H43:H46 explicitly guard zero and retain the original 10⁻¹² threshold. A zero denominator shows “n.m.”, meaning the ratio has no meaningful value. An incomplete path remains Unknown.

## 3. Verify that valid economics survive

| Fully synthetic control | Expected and observed result |
|---|---|
| A6 benefit of 1 in 2027, fee of 0.5 at inception | +0.406247 advantage. The strict fee boundary is 0.906247 before other constraints. A tie yields no positive fee. |
| A6 cost of 1 in 2027, no sales or savings, same fee | −1.406247 advantage. A real loss is retained. |
| B6 initial cost of 1, then 2028 cash of 2.0 for M1, 1.6 for M2 and 1.4 for M3 | M1 exceeds M0 by 0.647291 and M2 by 0.329458. |
| Same B6 case with another 1.5 paid at year-end 2033 | M1 falls below M0 by 0.119637 and M2 by 0.437470. The late payment reverses the ranking. |

[Cell-level results](REGRESSION.csv) · [Run record](CHECKS.txt) · [Workbook hashes](SHA256SUMS.txt)

The validation covers 31 A6 and 70 B6 cases. These include the 14 prior review cases, separate tests of each B6 expense category on each path, incomplete evidence, case mismatches, cash timing, valid losses and restoration of valid inputs. The 1,112 assertions compare results with independent calculations or expected states. Empty Calc columns denote cases tested only in the workbook engine.

Calc separately recalculated the two delivered models and 17 test copies. All 2,888 A6 and 1,177 B6 default results match v001 exactly in the delivered files. Numeric comparisons against independent calculations use relative tolerance 10⁻¹⁰ or absolute 10⁻⁸, with absolute 10⁻⁷ for workbook-engine tail ratios and the full comparison of 33,697 test-copy formula results. Text states must match exactly. Native Microsoft Excel was unavailable. Desktop validation prompts and rendering still need a native Excel check before operational use.

## 4. Limits and decisions

The mechanical changes address part of [W7-03 and W7-05](../WAVE7_REVIEW/FINDINGS.csv). A model cannot authenticate an approval, infer its expiry, establish a legal commitment, evidence a sale or determine whether the same shipment was counted twice. Clear a flag when its evidence lapses or a limit is breached. Require independent confirmation of named orders, matched alternatives, credits, payment terms, loss limits, funding and the joint A6/B6 exposure before considering live use.

The original v001 submissions, B6-M01 engineering work, source records, 112 interim gap dispositions and gate decisions remain intact. No G09 admission, GA3 or GB3 approval, A7 or B7 release, fee or spending authority follows from this correction.

## 5. Reproduce from a full project checkout

1. Run `sha256sum -c 05_Quality_Control/WAVE7_MODEL_CORRECTIONS/SHA256SUMS.txt` from the project root to verify the two inputs and two outputs.
2. Run `python3 -B 05_Quality_Control/WAVE7_MODEL_CORRECTIONS/validate.py` for the structural and default checks. The [validator](validate.py) reads workbook XML without modifying it.
3. For an independent replay, run `bash 05_Quality_Control/WAVE7_MODEL_CORRECTIONS/replay.sh`. The [runner](replay.sh) tests copies in a new temporary directory. Add `--rebuild` to recreate the revisions from v001 with the [correction script](repair.mjs) before testing. The script requires Node with `@oai/artifact-tool`, Python 3 and LibreOffice Calc. Set `CODEX_PRIMARY_RUNTIME_NODE_MODULES` to the directory containing the Node package if it is outside the checkout. The runner reports the location of the new results.
