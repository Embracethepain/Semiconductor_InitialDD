# Financial validation · A6-M01 and B6-M01/M02

**PMO finding · 21 December 2026**
The fixed quantitative tests reproduce. Hold editable investment, fee, channel and liquidity outputs. All CNY figures below are sensitivities unless expressly identified as reported history. [Machine results](CHECKS.txt) · [Independent validator](check_review.py) · [Controlled input tests](stress.mjs)

## 1. Scope and reliability

- Verified 11 original file receipts, all 134 archive members against staged packages and 132 manifest hashes. Matched 73 A6 and 74 B6 input hashes to their cited revisions. A6 uses `7080f7c` and `7655071`. B6 uses `7080f7c` plus 22 B5 files on the submission branch at `b0deb1e`. At review start only B6's historical PMO_STATUS differed from the current file. Both packages retain their original snapshots. The PMO index now links to this review.
- Checked the [A6 workbook](../../02_Research/A6/v001/A6_Economics.xlsx), [B6 workbook](../../02_Research/B6/v001/MODELS/B6_underwriting.xlsx), underlying CSVs and [three-page](../../02_Research/A6/v001/A6_Chairman.pdf) and [six-page](../../02_Research/B6/v001/B6_Committee_Brief.pdf) briefs. Reviewed each workbook's eight sheets. A separate LibreOffice Calc (26.8 development build) recalculation matched **2,888 A6 and 1,177 B6** cached formula results. Compared text exactly and numbers within absolute 1e−8 or relative 1e−10. No stored formula errors. No native Excel run.
- Replayed the specialists' checks in scratch copies. Independently reconstructed cash flows and threshold tests using the versioned inputs and the PMO validator. Formula agreement establishes mechanical reproducibility. The models provide no proof of title, gate approval, signed terms, legal feasibility, a board hurdle or capacity to fund.
- Recalculated **14 controlled copies** with every original formula checked for preservation. Eleven behaved as required. The three exceptions below are live-use weaknesses. The submitted zero-admission snapshots do not book the test gains.

## 2. Editable controls

| Test on a disposable copy | Observed result | Required treatment |
| --- | --- | --- |
| **A-floor**. Set Access B25 to zero with every other synthetic weekly and monthly surplus positive. | Access B19 uses ≥0. Quote B6 remains Ready, F8 shows +0.406247 and G8 shows 0.906247 CNY m. A negative B25 correctly blocks. | A populated template satisfies its nonnegative rule but fails the stricter 00-01 positive weekly post-deposit test. Require surplus above the applicable floor for all 13 weeks, then monthly downside and any tail. Test exactly zero, ± one cash unit and missing evidence separately. |
| **A-sign**. Set one S2 unit, zero ASP and Quote C96 to −CNY 1m per unit. No independent saving. | F8 becomes +0.406247 CNY m after a 0.5 fee. The apparent benefit comes wholly from the inverted variable cost. | Reject negative unit cost or require a separately evidenced, nonduplicative credit. Apply the same convention to all paths. Confirm sign treatment for loss relief, recoveries and releases individually. |
| **B-sign**. Change Cash D91 pilot expense from zero to −1 CNY m in 2028. | M1 NPV versus M0 rises from 0.647291 to 1.470937 CNY m. Checks E21 still passes. The gain equals one 2028 discount factor. | The B6 guide discloses the lack of sign enforcement. Require nonnegative expense inputs or a separately reconciled credit schedule. Retest each expense line, its timing, taxes and signs. A cost identity can pass with invalid inputs. |

A6's control examples use a net 2027 benefit of 1 and a fee of 0.5 at inception, with zero other flows unless varied. A tie yields no strictly positive fee allowance. An omitted terminal investor field (G126) or a negative weekly trough blocks output. Even a positive G8 is a **strict upper bound before other constraints**, never a payable amount. Require signed authorities, dated evidence and a loss limit outside the sheet. No mechanical control can substantiate a document.

B6's synthetic comparison uses M0 at zero and the other paths paying 1 at inception, with gross 2028 cash of 2.0, 1.6 and 1.4 CNY m respectively. M3 has zero internal ASP. M1 exceeds M0 by 0.647291 and M2 by 0.329458 at 10%. A 1.5 outflow at year-end 2033 changes M1 versus M0 to −0.119637 and versus M2 to −0.437470. Missing variable cost, 101 accepted against 100 achievable, a stale scenario stamp and nonzero M3 internal ASP suppress the relevant comparison. Capturing 29% of 100 produced 29. The separate engineering calculation uses integral basis points and gives one line at 116 Gbps out of 400 at 29% load. Preserve the W5-05 upstream hold.

**Correction ownership.** A6 and B6 owners should issue new versions in their existing threads before live use or provide independently controlled replacements. Retain the original files. Finance should test rejected entries, supported credits, common scenarios, amount and signing limits, missing/expired approvals, payer funding and the final dated obligation. PMO should verify the changed outputs and downstream dependencies. No model repair is necessary to read the frozen negative screens and illustrative sensitivities.

## 3. Independent economics

Valuation uses nominal CNY, actual days divided by 365 from 19 December 2026 and year-end 2027–31 cash. Day counts are 377, 743, 1,108, 1,473 and 1,838. Discount each amount by (1 + rate) raised to elapsed years. Use actual dates when known. Separate tail cash and any terminal value. The four rates are tests. The assignments share clock conventions, while their synthetic starting amounts and scenarios differ.

| Rate | A · minimum sets per year¹ | A · edge after two missed years² | B · annual cash from 2028³ | B · from 2029³ | B · pairs at half retention⁴ | B · two orders less entry⁵ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 8% | 49 | +0.279811 | 326,969 | 453,845 | 98 | +103,699 |
| 10% | 51 | +0.142038 | 348,198 | 488,213 | 104 | +53,941 |
| 12% | 53 | +0.017476 | 370,234 | 524,380 | 111 | +7,344 |
| 15% | 56 | −0.147705 | 404,815 | 582,115 | 121 | −57,173 |

1. S2 risks one block at inception and delivers a level share of 100 annually for five years. S1 provides 100 for 2027 only. Minimum whole sets equal floor of 100 × (1 + DF2027) divided by the five-year factor, plus one. Equality fails.
2. With full S2 performance only in 2029–31, subtract 1 plus DF2027 from the remaining factor. Units are normalized blocks.
3. Annual CNY for parity on CNY 1m at inception equals 1m divided by the sum of active discount factors through 2031. Require strictly more to create value. Compare separately against M0 and the best feasible alternative. Add foregone value, fixed cash and any other burdens only if excluded from the cash fraction.
4. Distinct incremental 400G pairs every year in 2028–31. Approximate USD 1,000 per pair from Salumanus × 6.70269 CNY/USD × 50% retained gives CNY 3,351.345 per pair. At 10%, 104 pairs represent 208 modules annually. Same-site repetition needs an additional paid obligation. No market size or InnoLight ASP is implied.
5. Gross PV of two distinct 100-pair orders in 2028 and 2029, less CNY 1m upfront. All other costs still to come. One order in 2028 yields only CNY 552,064 gross PV at 10%.

**A6 reconstruction.** Rebuilt 14 state paths over 84 periods from [scenario inputs](../../02_Research/A6/v001/EXHIBITS/E6.1_scenarios.csv), including the capacity cap, catch-up reversal, unused take, upfront risk and refund. Reconciled 56 scenario-rate rows, annual peak draw, sustained payback and numerical XIRR roots, 784 discounted bridge steps 420 grid, delay, recovery and unit thresholds, 20 duration boundaries and 40 matched minimum-term cases. REF has multiple cash sign changes, so no unique IRR is asserted. UP-X at 10% yields S1 0.906247 and S2 2.778177. S2 must beat both S0 and the best executable S1. Recovery of principal alone at end-2028 costs 0.176354 today. The 2,016 unpriced records across eight requirements retain unknown absolute cash and PV.

**B6 reconstruction.** Joined 135 link-year-scenario tests, 540 route variants and 576 dated account-model rows without adding mutually exclusive routes. Actual deltas remain unknown. Rebuilt 2,304 normalized flows, 384 returns and paybacks, 576 sensitivity cells, 20 timing, 240 minimum quantities, 60 repeated orders, 60 fixed burdens, 48 payment tails and 64 stress tests. At 50 pairs annually in 2028–31 and full gross retention, undiscounted payback occurs in 2030 but 10% NPV is −CNY 37,517. One hundred pairs at half retention have the same economics. Delay, overlap or lower retention can each consume the surplus. Five years of scaling costs starting in 2027 must be charged even if cash starts later.

**Checks against reported facts.** S034 p13 shows CNY 8,008,444,194.49 operating cash less CNY 9,160,875,564.49 long-asset purchases, or −1,152,431,370.00. At 9M sales of CNY 69,547.058m, one basis point is about CNY 6.955m, more than the buyer reference for 1,037 pairs. This is a scale comparison only. H82 pp181–184 reconciles the credit clock and the cross-channel lower bound of CNY 1,112.5m from Customer D less total distributor sales. This prevents a simplistic inference from direct sales classification. Check settlement and channel terms by order.

All 11 [repurchase returns](../../02_Research/A6/v001/EXHIBITS/E6.1_buybacks.csv) matched the cited share and consideration amounts. The second program's CNY 2–4bn range less CNY 401,944,718.94 gives CNY 1.598–3.598bn **if completed under current terms**. Do not treat the whole remainder as a contractual liability or as available capital. Reconcile all post-quarter settlements, restrictions, buybacks, advances and commitments once by payer.

## 4. Replay

From the full checkout root run `python3 -B 05_Quality_Control/WAVE7_REVIEW/check_review.py --history`. Omit the history option on a shallow checkout. For independent workbook replay use disposable directories, a Node runtime resolving `@oai/artifact-tool` and LibreOffice Calc configured to always recalculate OOXML. Copy the fixture script into a scratch directory with the package available, then run it with a new output directory argument. Export the two originals and all fixtures through Calc into separate empty directories preserving the filenames. Supply those directories via `--recalc` and `--variants`. The validator checks unchanged fixture formulas and reports the observed exceptions. A successful replay confirms that the defects were reproduced. No output overwrites a submitted file.
