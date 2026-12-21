# How the corrected models affect the two decisions

**Finance and PMO review · 21 December 2026 · Confidential · No transaction or order has been valued**

[Review](REVIEW.md) · [Timing calculations](TIMING_BRIDGE.csv) · [Cash transfer tests](BRIDGE_TESTS.csv) · [Run record](CHECKS.txt) · [Reproduction](REPLAY.md)

## 1. Which conclusions survive the change in version?

Both teams cited the project at `55e1287`. The [model corrections](../WAVE7_MODEL_CORRECTIONS/README.md) at `06b1297` preserve the 4,065 default results. The fixed schedules still support deferral. No company valuation, order admission or investment ranking can be imported from the empty account and quote sheets.

| Earlier reference | Current check | Treatment in A7 or B7 |
|---|---|---|
| B6-M01 and fixed E11.1–4 | Engineering population unchanged. All 45 purchase records agree with [GB3](../WAVE7_REVIEW/GB3_PURCHASES.csv) on project mapping, G01–08, proposed scope and G09. | Keep 38 conditional and 7 excluded. Of the 8 detailed tests none has clearance. No B4b live sizing, forecast or admission. |
| B6-M02 Cash D91, D109, D121 and Checks E21 | A negative CNY 1m 2028 expense used to raise synthetic M1 present value from 0.647291m to 1.470937m. v002 makes the cash and M1 value unknown and shows Check cost. | All four routes need evidenced nonnegative deductions. A negative trial in B7 also blocks the result. A negative cost hidden in signed net cash is undetectable downstream. |
| B6-M02 Cash D75 and Comparison E43:H46 | 29% of 100 produces 29. Just below that percentage produces 28 and blocks recognition of 29. Zero base produces an undefined share marked n.m. | Keep whole units and use absolute tail amounts. Neither change alters the B7 level-cash tests. |
| A6-M01 Quote C96 and related S0–S2 costs | A negative unit cost could produce an apparent +0.406247 CNY m without revenue. The new guard withholds value and fee. | A7 uses normalized blocks without a unit-cost import. No gain from an inverted deduction. Credit separately supported recoveries once only. |
| A6-M01 Access B19 versus A7 T08 and F5 | v002 fails a zero week. T08 allows equality, F5 refers to a negative surplus, and the A7 handover says nonnegative. | Apply the stricter rule below in every downstream extract. The submitted language is excluded pending correction. |

## 2. B7 recovery and commercial scale

The 19 December 2026 valuation date, nominal CNY, actual days divided by 365, 2027–31 cash dates and absence of terminal credit are consistent. B6 Threshold B19:F22 and E11.3 use CNY millions. B7 E12.3 uses CNY. Multiplying by 1,000,000 reconciles **all 20 rate and start-year combinations**. This table shows a 10% sensitivity, with CNY 1m due at inception.

| First cash | Annual cash at parity | Pairs needed each year at 50% retention | NPV at 104 pairs | Annual fixed service at parity¹ |
|---|---:|---:|---:|---:|
| 2027 | 264,678 | 79 | +316,845 | 238,024 |
| 2028 | 348,198 | 104 | +982 | 117,444 |
| 2029 | 488,213 | 146 | −286,091 | 7,855 |
| 2030 | 769,517 | 230 | −547,067 | −91,772 |
| 2031 | 1,615,986 | 483 | −784,318 | −182,342 |

¹ Independent 100-pair stress with 75% retained **before** fixed service. Service cost begins in 2027 even when receipts start later. Negative amounts indicate a deficit before adding any positive service cost. Do not layer this deduction onto an all-in retention stress. Rounded amounts are for display. Equality fails the positive-value test.

**The apparent difference between 52 and 104 pairs comes from retention.** B6 Decision B13 assumes the entire illustrative buyer price is retained. B7 Sensitivity B21 assumes half. Both use the same approximately USD 1,000 paired-hardware illustration and CNY 6.70269 per USD. Neither the vendor economics nor the FX close is a net price for this order. The undated vendor page is excluded from the dated investment case. B6's default 50 wins at full retention and 100 wins at half retention both lose about CNY 37,517. A result at 104 distinct pairs requires a larger pool than 100. At 104 the loss of just one pair each year reverses the positive result. Fresh releases and spare capacity require separate verification.

**Start with cash, independently of price.** For a cost K and level annual cash from year y, parity equals K divided by the sum of annual discount factors from y through 2031. A one-year delay from 2028 increases required annual net cash by 40.2%. Changing K to CNY 25,000 solely as an S4 stress gives CNY 8,704.95 per year or CNY 30,352.86 once at end-2028. The 2029 figures are CNY 12,205.33 and CNY 33,388.15. Reprice the actual dated calls. Requiring positive value over both feasible alternatives, loss capacity and funded downside can tighten any of these boundaries.

## 3. Prevent a false pilot decision

The [B7 model](../../02_Research/B7/v001/MODELS/README.md) takes manual cash inputs. It cannot certify eligibility, the selected alternative or the source workbook. Apply this control before using Pilot.

1. **Identify the obligation.** Freeze release, site, service, quantity, counterparty, legal entity, version, case, dates, rate and currency. Require independent G09 for live underwriting. An earlier evidence test is permissible only within its separate mandate. The arithmetic exercises below are synthetic.
2. **Screen the source.** Use [B6 v002](../../02_Research/B6/v002/HANDOVER.md). Check each required route's feasibility and matched stamp, complete 8-period cash, Checks E20:E23 and Comparison. Unresolved data, stale stamps, negative deductions or missing support stop transfer. Rerank complete paths in every state. Document any excluded path independently. Do not select different winners year by year.
3. **Enter cash once.** For M1 compared with M0 and M2 in this example, map Cash rows 50, 168 and 109 to Pilot rows 7, 8 and 9 across B:I. M3 uses row 227. Convert CNY m into CNY once. Row 9 needs cash before the separate trial payment. If the identical call is in the net source, add back precisely that amount on its original date and deduct it once in row 10. Identify the specific trial separately from ongoing pre-sales. Preserve tax, rebates, working capital and closure cash once on the correct dates. Never add back the entire pilot expense row without proof.
4. **Reconcile the result.** Row 11 must equal source net FCFF after conversion. Pilot B19 and B20 must agree to unrounded precision with B6's margins over M0 and the best other whole path. Recompute contractual dates and any obligations beyond 2033 separately. A signed controller schedule must include gross calls, loss including exit, approved limit and transferable funds by payer and date.
5. **Keep approval independent.** Pilot B25 says Review only after positive margins, permitted gross cash, and loss tests. Grants, customer contact, signature and launch require separate decisions. The proposed S4 and S5 caps cannot be borrowed across stages.

### Controlled transfer from corrected B6

The test scales all cash in two B6 validation fixtures to 1% and converts it to CNY. It uses no buyer data. M1 pays 10,000 at inception and receives 20,000 at end-2028. M2 and M3 pay the same initial amount and receive 16,000 and 14,000 respectively. M0 is zero. M2 is the stronger alternative.

| Test | Net PV vs M0 | Net PV vs M2 | Pilot result |
|---|---:|---:|---|
| Trial recorded once | +6,472.91 | +3,294.58 | Review |
| Deliberately duplicate the payment | −3,527.09 | −6,705.42 | Stop |
| Single charge plus 15,000 paid at end-2033 | −1,196.37 | −4,374.70 | Stop |
| Exact tie with a feasible alternative | +6,472.91 | 0.00 | Stop |

All 17 tests matched expected behavior, including the deliberate misuse tests. The PMO transfer check blocked invalid B6 cases **before** entry. Entering unsupported positive cash directly still returned Review. That result demonstrates why the signed source schedule is required. The v002 replay also matched all 1,112 recorded expectations in 101 cases. These tests establish behavior under specified inputs only.

## 4. A7 economics and liquidity

All 84 dated cash rows match A6 E6.1. Independent calculations reproduce the 56 comparisons and 20 duration thresholds. Sixteen comparisons show positive illustrative value. None is an investible case. A one-year acceleration from 2028 to 2027 is worth 0.082601 per cash unit at 10%, versus 0.906247 for a permanent 2027 loss avoided. An identical paid right loses the fee to a renewing free swap. When a swap expires after one year and shortages persist for five, the normalized differential can reach +1.871930. After two missed years the edge drops to +0.142038 at 10% and −0.147705 at 15%. Recheck each horizon against the actual deadline, identical demand and complete alternatives.

**Proposed replacement for E7.1 T08, E7.2 F5 and the G3–G7 handover.** Each payer and currency must show a strictly positive minimum after the local floor for every one of the first 13 weeks, including inception. Each monthly minimum must be nonnegative for all 61 modeled periods and later obligations. Check each payment, irreversible decision and intraperiod low. Missing or expired authority, unavailable funds, gross exposure above the cap, or excessive loss blocks release. Treasury must attest each path. The same financing standard should govern any B7 handoff. A7 Order D11 only signals a possible quantity investigation.

A6 tests at −CNY 1 and zero failed. +CNY 1 with all other conditions met passed. Monthly equality passed. In A7 DN-A the annual peak deficit is one block while the gross amount at risk is two. Never size a commitment using net annual draw alone. A synthetic block has no demonstrated CNY equivalent.

[Full original findings](../WAVE7_REVIEW/MODEL_VALIDATION.md) · [Corrections and conditions](FINDINGS.csv) · [Approval sequence](PARTNER_DECISIONS.csv)
