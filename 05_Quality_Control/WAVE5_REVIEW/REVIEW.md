# Integrated PMO review · A5a and B4b v001

**InnoLight Initial DD · Confidential · 20 December 2026 · Partner decision pending**  
Evidence cutoff 19 December 2026 inclusive. Review of submitted work through commit `4c6fe1c` against release `94d4ebb`.

**Keep the current sourcing and commercial plans. Recommend conditional acceptance of both submissions for their screening value. Defer full A5b diligence. Consider B5 only as a limited comparison of sales channels after a narrow GB2 decision.** No new capacity right, component purchase or incremental cash flow is established. The zero counts below describe eligibility. Actual supply gaps and addressable demand remain unknown.

| Decision | PMO recommendation | Evidence that controls the decision |
| --- | --- | --- |
| [A5a v001](../../02_Research/A5a/v001/HANDOVER.md) | ACCEPTED_CONDITIONAL for E5.1–3 | 24 groups and 38 routes. Eight records checks across five groups. No route establishes additional accepted shipments. |
| [B4b v001](../../02_Research/B4b/v001/HANDOVER.md) | ACCEPTED_CONDITIONAL for E9.4–6 with static examples only | 46 projects map to 45 purchase tests. The eight rechecks identify no open, supported and incremental lot. |
| GB2 | NARROW, proposed for partner decision | 0 include, 38 conditional for research only, 7 scoped exclusions. Withhold G09 for every purchase. B6 stays blocked. |
| A5b | BLOCKED today. Recommend deferral | A5a has no formal candidate. The highest-value next record is one dated, profitable build matched to the parts available under current rights. GA2 follows A5b. |
| B5 | BLOCKED today. Limited scope supportable upon approval | A channel comparison can test whether existing teams already reach the relevant buyer. Account selection and commercial underwriting remain unsupported. |

**Decision requested from Franz.** Accept each screen with the conditions below, defer full A5b and authorize only the proposed GB2 scope for B5 if useful. These are separate decisions. The [readiness assessment](READINESS.md) specifies dependencies, fallback scopes and stop rules. This review grants no release.

[Two-page decision brief](DECISION_BRIEF.pdf) · [A5a-D01 proposal](../../02_Research/A5a/v001/DECISIONS.csv) · [B4b-DEC-001 proposal](../../02_Research/B4b/v001/DECISIONS.csv)

## 1 · What was verified

- Replayed the [approved launch](../Release_A5a_B4b_v001/README.md) at the release commit. Matched 104 A5a and 85 B4b manifest paths, plus 11 A5a context files. The A5a specialist used a reconstructed snapshot. Matching hashes resolve the version concern. Context files confer no extra authority. The four decisions per workstream are specific to these submissions.
- Compared ten upload receipts, all 49 and 37 archived entries, and all 83 payload hashes. Reviewed both reports, handovers, evidence and assumption tables, correction logs, unknowns, exhibit specifications, calculation code, 16 workbook sheets and 11 rendered PDF pages. Rebuilt A5a CSV outputs and ran both specialist checks in an isolated copy. The files reproduced. The workbook checks concern the 630 and 29 stored formula results, without a desktop Excel recalculation.
- Checked all 278 claim records for linkage and proposed treatment. Of 59 selected source records, 40 matched the submitted digest and nine had different bytes but supported the selected passage. Ten yielded no usable text. Other citations were not independently reverified. A locator or matching hash alone does not validate an inference. [Original checks](ORIGINAL_CHECKS.csv) record scope, date, locator and limitation.
- Compared the submissions against the [A5a](../LAUNCH_A5a_v001.md) and [B4b](../LAUNCH_B4b_v001.md) authorizations, four v2 prompts, [project brief](../../PROJECT_BRIEF.md), [Slides 5, 9 and 10](../../SLIDE_BLUEPRINT.md), and [review and gate requirements](../../RESEARCH_PLAN.md). No later market evidence, outreach or new specialist work was used.

## 2 · A5a merits acceptance as a screen

**The first question is whether any approved order loses a delivery under existing rights.** The [A3 heatmap](../../02_Research/A3/v001/EXHIBITS/E3.9_heatmap.csv) still has 22 unknown residuals. Eight [A4 profiles](../../02_Research/A4/v001/EXHIBITS/A5a_criteria.csv) reference 18 distinct controls. Short-reach VCSEL, historical 25G DFB, ultra-high-output grades and heterogeneous integration retain their separate monitor, exclusion or design triggers. The screen does not settle those four exposures.

| Submitted stage | Groups continuing | Group and profile pairs | Individual routes |
| --- | ---: | ---: | ---: |
| Entry | 24 | 34 | 38 |
| G1 · Technical fit | 20 | 28 | 32 |
| G2 · Timing and availability | 13 | 17 | 17 |
| G3 · Potential rights | 13 | 16 | 16 |
| G4 · Regulatory and competitive feasibility | 5 | 8 | 8 |
| G5 · Increment over existing and best feasible supply | **0** | **0** | **0** |

Rebuilt 190 separate ratings and 289 stage memberships. Each route must survive on its own. Six routes first stop on failure and 32 on missing proof. No route passes G2 outright. All 38 rate unknown at G5 when assessed separately. A conditional rating allows a records check only. [A5b screening dispositions](A5B_SCREEN.csv) preserve the submitted ratings.

| Priority records | What survives review | Decisive limitation |
| --- | --- | --- |
| DR8 CW · paths 01, 08, 14, 05, 04 | Start with Yuanjie, then Furukawa and Lumentum. Wuhan Elite and Shijia remain conditional. | CN08 pp71–72 voids the old preference. The 3.84% Ningbo vehicle holding in CN09 p5 provides no allocation. Check replacement arrangements, 1310/1311 nm tolerance and weakest hot branch after losses. |
| Dual FR4 · paths 09, 15 | Compare Furukawa’s four peaks and Lumentum’s grid after current exchanges. | A8 reports above 100 mW at 1311 nm and above 70 mW across the grid. A single nominal rating cannot guarantee four matched hot bins. JP13–14 and NA02. |
| 200G EML · path 16 | Lumentum NA03 identifies a 115 GBd part. Mitsubishi JP01 p5 is a catalogue comparator. | No exact driver, site, release, spare lot or signed priority. NA04–06 support competing commitments and consent checks. The availability claim in NA23 needs confirmation. |
| Shared InP · 04 profile and observation profiles 05–08 | Preserve genealogy and alternative design tests. | Sivers and SemiNex share a programme. SMART’s joint foundry target is H2 2027. Coherent external supply remains unresolved. No shared bottleneck, released conversion or independent output is proved. |

**Counterargument.** Waiting could lose a scarce slot. Compare the earliest option expiry and latest safe qualification start immediately if internal records become available. An expiry can justify accelerating verification. It establishes no benefit from paying. Existing calls, inventory, substitutions, supplier development, advances and commitments can also cover the order. The public evidence cannot distinguish these outcomes.

**Independent challenge.** CN17 p88 and CN18 p7 support a strict order reference above 28.8 million chips. The denominator is 72 million at mature annual capacity. The first two proposed increments also total 28.8 million. Cross-period subtraction cannot yield free capacity. The color exchange adds 100 sets at a 10,000 test cap, 50 at 9,950 and zero at 9,900. Apply this bottleneck test before valuing a remedy. Excluding the CN20 date proxy and treating NA23 availability as unknown reduces eight checks to six across four groups. Treating the unavailable NA22 ramp target as unknown changes the reason for parking path 17. No sensitivity produces a nomination.

**Slide 5.** E5.1–3 support a selective sample, a reproducible funnel and an empty shortlist. Preserve the 30 earlier stops and eight later holds. No opportunity cards, supplier interest, pricing, investment rank or A6 inputs are justified. The scoped protection screen also leaves independent procurement savings and technology acceleration untested. A distinct evidenced requirement would warrant separate review.

## 3 · B4b supports a narrow GB2 decision

**No purchase clears all eight tests.** The [45-key disposition table](GB2_DISPOSITIONS.csv) reproduces the B4a population. Thirty holds and seven exclusions were carried forward without a fresh dossier. Five full dossiers and three reserve checks comprise the other eight holds. Of 43 reported relationships, 30 document an attributed disclosure, five are inferred and eight are unknown. No case names the next confirmed component order issuer.

| Case | What changed or held up | Decision boundary |
| --- | --- | --- |
| 019 · SURF | C22 and C24 support independent Salumanus selection. C33 confirms the Nomios award signed 20 August 2024. The EUR 40m ceiling, EUR 35.5m revised estimate and separate EUR 75m hosting award in C32 have different scopes. | First check signed orders, option and authorized supplier list. A post-2027 replacement could cover only the line system. Verify the next terminal lot, issuer and approved PTX pair. |
| 001 · Newport | The specialist identifies a 9 December Neos dateline and two PoPs. The group accounts allow mixed or wholesale delivery. NW, L01 and L02 are one reported event and were inaccessible to PMO. | Attribute the announcement. Two 400G labels would sum to 800 Gbit/s of labels only. No direction, protected shortfall, optical order or common span follows. |
| 008 · EXATEL | Earlier Ciena choice supports a purchasing role. K18 covers fibre works. | Require a new extension, alternate consent and buyer-specific release. |
| 009 · RETN | The June route predates the July design statement. The 300–950 km range applies to a portfolio. | Verify route, affiliate and card. The 18 December account of vacatur comes from RETN. Obtain the actual order and list status before relying on eligibility. |
| 031 · Telxius | Nokia terrestrial rollout is a strong 800G incumbent case. BRUSA tested 400 Gb/s over 5,600+ km. | Compare equal protection and integrated support. Keep the subsea test separate. |
| 020, 015, 007 · reserves | Telin documents a platform. CoreWeave has hardware and fibre obligations. Lisbon has two PoPs. | No supplier mandate follows. Narrow Lisbon from CCCC to CUUC for the hypothetical pair only. Preserve the original project rating. |

Only 019, 008 and 015 show G04 purchasing-role precedent. None passes G01–03 or G05 individually. Every G06–08 test remains unknown. Even granting all eight G05 would leave no technically released, incremental, buyer-valued case. Treating all three G04 precedents as conditional also leaves zero eligible. B4b’s evidence ranking guides information collection only.

**Deduplication.** Keep 003/004 as one provisional Finnish obligation. A split would produce 46 tests and 39 holds with no fresh proof. Do not book the shared 017/019 GÉANT framework twice. Newport has two non-additive leg checks under one parent. Nine link records cover eight watches. Fourteen child exclusions remove specific interpretations only. The seven parent exclusions concern the former Loughton obligation, three unchanged wavelength mismatches, two direct bypasses and one intra-cluster fabric. Changes in design or contracting require a fresh test.

**Slide 9.** E9.4–6 support the role map, screen and empty import. Before executive reuse, qualify the Newport assertion on PDF page 3 as a reported deployment. Keep Nomios coordination and exact deployed PTX models attributed. C27 independently establishes the QSFP-DD800 interface and support limits for the specified model. An OSFP P03 cannot plug into that interface directly. P02 requires exact OpenZR+ evidence. No coherent-lite campus case is established.

**Sizing exception.** The eight fixed endpoint examples reproduce. At 100 km with two co-routed 400GE clients, the all-new positions are four versus two on one path and eight versus four with full duplication. The reusable `need()` helper can overstate lines at an exact decimal boundary. At 400 Gbit/s and 29% loading the exact usable payload is 116. The code computes 115.99999999999999, returning two lines for 116 Gbit/s. This synthetic test reveals a defect outside the fixed examples. Withhold executable reuse pending W5-05. No account forecast depends on it.

## 4 · Approval conditions and review record

Five [material findings](FINDINGS.csv) specify affected IDs, owners and closure tests. No critical defect invalidates the limited screens. Missing evidence blocks commercial reliance. The two screens address different decisions. A hypothetical protected laser set cannot also become a new coherent sale without independent demand, economics and a common reconciliation.

The ten unsuccessful source checks were Lumentum NA22 and NA23, Neos NW, Nomios SM, C23 and C28, Newport L01 and L02, and legal records EU and EU2. Eight returned HTTP 403. The two EU requests returned HTTP 202 without usable text. Prior specialist access does not resolve these review limits. No conclusion of absence follows.

| File | PMO use |
| --- | --- |
| [Readiness and gate note](READINESS.md) | Proposed scope, release dependencies and next evidence |
| [Reconciliation](RECONCILIATION.csv) | Nine changes per specialist plus four PMO treatments |
| [Claim scope](CLAIM_SCOPE.csv) | Boundaries for 199 A5a and 79 B4b claims, all unreleased |
| [Source crosswalk](SOURCE_CROSSWALK.csv) | 235 submission rows, 51 proposed URL aliases and one changed host. Keep 103 “New public check” and 15 “v001” labels out of the origin ID field. |
| [Checks](CHECKS.txt) and [verification script](check_review.py) | Run `python3 -B 05_Quality_Control/WAVE5_REVIEW/check_review.py` from the reviewed checkout. Source access is logged separately. |

The approved tracker still reflects the launch snapshot. Treat A5a and B4b v001 as submitted for this review. A5b and B5 remain blocked. Under §5.2, update accepted pointers, tracker, registers, gates and scoped handovers only after the partner decides. No submission was rewritten.
