# A3 and B3 verification record

**PMO · 20 December 2026 · Confidential · v001 submissions**
[Decision paper](REVIEW.md) · [Results](CHECKS.txt) · [Test code](check_review.py) · [Manual source checks](ORIGINAL_CHECKS.csv)

## Scope and reproducibility

| Item | Observed record |
|---|---|
| Approved release | `97f45ff041b1715ccd9bef93994f75a8e5e2fa53` · G0-D03, A1-D02 and A2-D01 for A3 · G0-D03, B1-D02 and B2-D01 for B3 |
| [A3 submission, PR 7](https://github.com/Embracethepain/InnoLight_InitialDD/pull/7) | `d7bd2b5d463fe88ac7cbdccaba26c2f1fd19a1f9` · 51 input records · 59 manifest checks plus manifest · 60 archive members · five upload receipts |
| [B3 submission, PR 6](https://github.com/Embracethepain/InnoLight_InitialDD/pull/6) | `79ae70c302f0d66289169040a6c289080ac77438` · 46 input records · 28 file digests plus checksum list · 29 archive members |
| A3 claim inventory | 33 substantiated, 12 conditional, 1 insufficient, 1 contradicted as submitted. 23 assumptions. Retain the rejected Yuanjie inference for challenge only. |
| B3 claim inventory | 74 substantiated, 13 conditional, 19 insufficient, 3 contradicted as submitted. 10 assumptions. Preserve the two payload exclusions and the rejected universal ban within their exact scope. |

The submissions were combined on a local review branch. Both output trees match the respective submitted commits. The archived release passed its prelaunch verifier before the submissions were added. B3 disclosed preliminary public retrieval and setup against an older checkout. The final 46 file paths and digests match the approved release. This confirms final input identity. It cannot certify the chronology of earlier retrieval. Preserve that exception and verify the release before the next search.

Both specialist verifiers passed before and after recalculation in isolated copies. Comparing the regenerated directories to the received trees found no changed files. PMO read the reports, handovers, exhibit data and specifications, decisions, limitations, model logic and both four-page briefs. The briefs are legible at page view. The eight-control A3 summary is selective. B3 page 2 groups E2 and N1 at one coordinate. Retain both IDs and the unresolved and excluded counts in production.

From the project root run `python3 05_Quality_Control/WAVE3_REVIEW/check_review.py` for the offline tests. The script reads both versions without executing submission code. It checks hashes, joins, arithmetic and issued workbook caches. Manual source and rendering checks are separate. [The claim table](CLAIM_SCOPE.csv) preserves submitted classifications and limits use. No individual row is approved. A correct formula or resolved identifier does not validate the underlying private fact.

## Laser tests

**Source and model continuity.** E3.9 retains 37 scoped A1 control records. Excluded A1 records confer no rights. The A2 grid preserves the 49 source paths. Recombining each paired DR8 and dual FR4 design at 0%, 1%, 50% and 100% EML holds the matched product count fixed across all years and cases. Keep AR09 claim-only A2-SRC-016 and AR20 claim-only 015 and 034. Use the submitted alias table to join A2-SRC-002/003/004/016/025 to S081/H82/S036/H45/S090. References to the same issuer document count once. Preserve A2’s distinction between integrated sources, dedicated ELS packs, active sites and physical die. A yield applied at one stage cannot be charged again at a later stage.

| Independent challenge | Calculation | Consequence |
|---|---|---|
| Switch architecture on one cohort | At one million DR8 units in the reference case, replacing 10,000 EML modules removes 80,000 active EML sites and adds 40,000 CW emitters. Across cases CW additions span 20,000–80,000. | Hold total modules fixed. Never net unlike sites. Require customer release and include qualification, power and switch cost. |
| Ramp versus approval | One-year ramp slip gives a 7.2m 2028 test ceiling. One-year approval lag with unchanged production gives 21.6m in 2028 if all qualify. Two-year approval lag gives zero in 2028 under that stress. | The share of shifted production can remain finite even if qualification blocks the route. Read the eligible ceiling and other units needed together. Zero in a scenario leaves actual cover unknown. |
| Combined loss and retention | 4m ÷ 0.99 rounded up = 4,040,405 gross units. Half of 7.2m = 3.6m. Additional good units required elsewhere = 440,405. | With no other supply the ceiling supports 891,000 complete four-emitter modules at deterministic 99% survival. This joint sensitivity extends the 270 submitted single-event rows. It is not a forecast. |
| Color and optical power | At one of each color, 9,900 / 10,100 / 10,000 / 10,000 units make 9,900 complete modules despite 40,000 sites. 10 log₁₀(100/70) gives 1.55 dB versus 3.01 dB for an extra ideal two-way split. | 1.46 dB remains before excess losses and reserve. Verify the weakest hot branch at the same measurement plane. More total units or nominal mW alone cannot solve the constraint. |
| Two distinct anchors | 2028 global third-party estimate 87m × 1% × 4 = 3.48m. 2029 all-product annualized capacity goal 90m × 80% × 1% × 4 = 2.88m. | The former is a secondary scenario, the latter an assumed utilization of a plan. The one-point weights are arbitrary sensitivities. Do not combine them or infer company mix. |
| Economic response | On one million matched EML products a 1% set miss gives up to 10,000 modules or 80,000 sites per affected year. CNY 1 contribution per lost product gives 0.010m CNY. CNY 1 premium per replaced site gives 0.080m CNY. | For equal timing, no other costs and full recovery, a replacement premium must be below contribution per saved module divided by eight. Delay requires actual catch-up and cash timing. Do not sum full loss and full recovery. |

**Duration matters.** The stress rows use separate years for persistent loss (2027–31), normalization (2027 only), disruption (2028 only) and substitution (from 2028). Five identical annual losses can represent 50,000 affected modules only if cohorts are unique and none recover. Short timing gaps favor a bridge. A long-lived asset would have to become usable before the constraint ends and outperform the least costly eligible alternative.

### W3-01 · Live recovery restriction

The submitted note in Coverage A19 describes a conservative count. PMO imported the workbook in memory and changed only test inputs, without saving a revised file. For 2027, use B6:E6 = 100, 1, 4, 1. Use G6:J6 = stock, 0, 0, 0. Set K6 to Cleared, J13 to a test proof identifier, F13 to 100 and G13 to the proposed delivery. All units share one approved grade and date. The H13 formula floors the delivery capped by the gap, divided by four. It excludes leftover inventory when forming new sets.

| Stock | Delivery | H13 standalone sets | Accepted before → after | Additional accepted sets |
|---:|---:|---:|---:|---:|
| 396 | 4 | 1 | 99 → 100 | 1 |
| 397 | 3 | 0 | 99 → 100 | 1 |
| 398 | 2 | 0 | 99 → 100 | 1 |
| 399 | 1 | 0 | 99 → 100 | 1 |
| 400 | 0 | 0 | 100 → 100 | 0 |

Use **deliverable sets after − deliverable sets before**, capped by orders and all other limits in each state. For multidimensional bills of material take the minimum complete-set count across required components. If 60 of 100 units are approved and 60 timely, the joint quantity can be anywhere from 20 to 60. The helper’s minimum of marginal quantities is safe only when the common subset is evidenced. Disjoint rows and a pool cap alone do not prove within-lot overlap. Require matched intersections, timing, bin identity and signed input reconciliation. No proof means unknown. The workbook correctly leaves issued actual gaps unknown.

### W3-02 · Economic handoff restriction

E3.10_A6 has 630 identifiers matching E3.8_stresses. Its own assumption column contains only A3-ASM-004/007/011. Preserve the physical join, the market-specific A3-ASM-001/002/003, conversion 006 and released engineering assumptions. Join each stress to E3.8_InnoLight by A2_input and market and through the annual input to the released route. Include the replacement route on switches. Price each outcome once against the forward status quo and best feasible alternative on like dates. Require working capital, tax, investment, recovery, displacement and evidence IDs before accepting a cash effect. No approved model copy follows.

## Commercial tests

**Baseline and economics.** H82 pp 181, 184, 234 and I-29 distinguish 98.5% group direct sales from 61.7% deliveries to the US in Q1 2026. Allocating all distributor sales to Customer D on the same perimeter leaves conditional direct floors of CNY 1,401.0m − 288.5m = 1,112.5m in Q1 and 4,337.9m − 501.0m = 3,836.9m in FY25. No inference about the end user, product, procurement country or incremental business follows. B1-S64 p 31 and B1-S66 p 2 confirm a pre-existing coherent business.

**Service parity.** Hold two endpoints, two 400GE clients, 800 Gb/s per direction and 100 km fixed. Split K2 has four equipped positions per path and aggregated K3/K4 have two. Two hot paths double the counts to eight versus four. K2 and K3 peer label ceilings are 72 W versus 59 W on one path. Measured load and P03 consumption remain unknown. A failed aggregate can drop both clients. Match restoration, host, firmware, mixed ends, loss and operational support before comparing price. Keep diagram positions distinct from certified physical ports. PMO-019 continues to withhold the editable buyer workbook.

**Time to cash.** The unit investment is CNY 1m at 19 December 2026. For each receipt year, discount by (1 + rate) raised to minus actual days divided by 365. The first two year-ends are 377 and 743 days from the base. Divide one by the sum of active discount factors for annual differential unlevered cash required per unit of upfront cost. The 20 rows reconcile to reported precision.

| Rate | Start 2027 through 2031 | Start 2028 through 2031 | Same end, uplift | Five payments each, uplift |
|---:|---:|---:|---:|---:|
| 8% | 0.2511 | 0.3270 | 30.2% | 8.0% |
| 10% | 0.2647 | 0.3482 | 31.6% | 10.0% |
| 12% | 0.2785 | 0.3702 | 32.9% | 12.0% |
| 15% | 0.2998 | 0.4048 | 35.0% | 15.0% |

The rolling sensitivity adds a 2032 receipt solely to isolate pure timing. Keep the approved horizon unchanged. The fixed-end penalty includes losing a receipt. Use dated incremental cash after qualification, support, inventory and partner costs. No bid, probability, CAC, unit forecast or revenue start has been established.

### W3-04 and W3-05 · Screen and eligibility limits

E8.7 has 77 overlapping role cells, 21 case records, nine economics cases, 16 relationship edges and 20 rule tests. E8.8 plots Arelion C/C, EXATEL C/A and Internet2 C/A in access/demand order. Conditional access means some sourcing discretion is plausible. It supplies no purchasing deadline or right to award. All 19 surviving cases remain HOLD. Aureon and stc fail only the stated unchanged single-carrier substitution. An alternative design would need fresh service proof.

The four filed Federal Register originals match the prior inventory. The June 10 notice names the issuer. The November 10 and December 16 removals concern WuXi AppTec and Novogene. Check the current list, controlled entities, contract, covered component and relief. Section 805 distinguishes direct defense contracting from 30 June 2026 and covered content and specified financing from 30 June 2027. FCC 2026-09821 was proposed. The companion 09822 final rule has a June 15 effective date with delayed provisions. The October agenda 22080 proves no later disposition. Verify subsequent actions separately. Establish US jurisdiction before classification, including 5A991.b.5.c if applicable. These are questions for counsel.

PMO rechecked the Polish law and supplier code. The EU 2024/2690 text returned no usable content through the official links. Keep B3-CLM-018 as a verification lead. Confirm applicable national rules, entity, product, live designation and dates. Treat the combined Malaysia/Indonesia placeholder and other unverified jurisdictions country by country. Do not transfer a Singapore answer to a return or deployment elsewhere.

**Evidence limits.** The 46 logged sources are selected original checks, including prior verified copies, issuer disclosures, dated legal texts and reports that reproduce others’ estimates. A repeated briefing, alias or publisher mirror is one evidence family. The six common source IDs are H82, H45, S034, S081, A2-SRC-001 and B1-S64. A3 has 53 inherited locators and six internal controls in its 127 entries. B3’s 96 include controls and undated sources. The underlying Citi and LightCounting forecasts, complete transaction files, and all later regulatory actions were not independently verified. Preserve cutoff discipline and recheck operative terms before reliance.
