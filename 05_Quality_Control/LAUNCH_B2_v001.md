# B2 · Which customer segments combine relevant connectivity demand, product fit, accessible purchasing and a credible right to win?

**READY · v001 · Released by Franz on 20 December 2026**

[Decisions G0-D02 and B1-D01](../03_Registers/DECISION_REGISTER.csv) authorize the scoped 00 v001 and B1 v001 extracts for B2 only. Research cutoff 19 December 2026. No outreach, spending, underwriting or subsequent assignments.

**Conditions** — PMO-013 and PMO-014 apply. Exclude aggregate margins from product economics. Deduplicate channels by end service. Use the shared dictionary and keep B1 valuation outputs out of scope. Use positive procurement savings once, preserve the forward baseline and assign no budget from cash balances or proceeds.

[Prompt](../01_Prompts/ZJI_DD_B2_scale_across_application_economics_customer_segmentation_and_procurement_access.txt) · [Input hashes](INPUTS_B2_v001.csv) · [Review](INTEGRATED_REVIEW.md) · [Workflow](THREAD_WORKFLOW.md)

## Handover for the specialist

Start with P01 and P02 historical overlap, P03 aggregate M03 versus native M04, and P04 campus M05/M06. Compare reach, operating mode, link budget, power, fiber, support and total buyer cost on the same service. T01–T06 are excluded. Application demand and buyer access are separate tests. Generic chain diagrams must stay generic. B3 geography feeds a later review.

Use 00 R06/R07 and B1 Q01–Q04 to test the operator, specification authority, contracting buyer, reseller, support obligation and release code. Deduplicate by ultimate operator, endpoints, service and time. Compare existing teams, incumbent OEM routes and substitutes. Preserve native prices. Avoid group margin proxies, unpriced returns or trial commitments.

Treat the PMO claim extract as the maximum scope of inherited evidence. Specialist exhibits and the source lookup are navigation aids. Product codes P07 and P08 in a specialist exhibit are distinct from excluded 00 source IDs. Recheck originals, page references, publication dates and qualification status before using any additional claim. Where tables refer to excluded rows, omit those references. Do not copy unapproved models or use material outside the authorized scope.

## Deliverables and acceptance

- **E8.4** Application-to-technology/product matrix: workload/use case, typical design constraints (evidenced ranges), suitable alternatives, InnoLight product/maturity, fit and caveats.
- **E8.5** Slide 8 customer-segment addressability heat map: segment, application/demand mechanism, product fit, specification authority, actual buyer, access, existing overlap, competitive differentiation, qualification/regulatory barriers, rating and claim IDs. Use separate status for unknown.
- **E8.6** Representative purchasing-chain diagrams (solid = confirmed, dashed = inference; generic templates labeled), qualification gate rubric and prioritized segments; inputs for B3/B4a/B6. Include economic/TCO benchmark comparison when supported.

Substantiate a segment only if demand, technical fit, additional purchasing access and differentiation coexist. Unknown and excluded are distinct. A negative result is valid.

## Instructions for a fresh thread

> Work only in Embracethepain/InnoLight_InitialDD. Read the four project controls and the complete v2 prompt at `01_Prompts/ZJI_DD_B2_scale_across_application_economics_customer_segmentation_and_procurement_access.txt`. Require PMO’s authorized main commit and fingerprint. Verify a clean checkout against that commit and run the checks below. Stop on any HOLD or missing authorization. Use only the approved B2 input manifest for inherited evidence. Keep the 19 December 2026 cutoff. Follow RESEARCH_PLAN.md §§6–7 and the conditions above. Write REPORT.md, HANDOVER.md, CLAIMS.csv, SOURCES.csv, ASSUMPTIONS.csv, EXHIBITS/, applicable MODELS/, OPEN_QUESTIONS.md and QA_REPORT.md in `02_Research/B2/v001/`. Submit the branch and pull request for PMO review. Leave consolidated files unchanged. Stop after B2.

Use the [B2 release instructions](START_A2_B2_v001.md#b2) to obtain RELEASE_SHA and FINGERPRINT in a clean checkout. Check the owner and repository before fetching. If the branch has advanced or the check fails, stop and report the discrepancy to PMO.

~~~sh
set -e
git fetch origin refs/heads/main:refs/remotes/origin/main
test -z "$(git status --porcelain)"
test "$(git rev-parse origin/main)" = "$RELEASE_SHA"
test "$(git rev-parse HEAD)" = "$RELEASE_SHA"

python3 05_Quality_Control/validate_setup.py
python3 05_Quality_Control/thread_check.py B2 --version v001 --expect "$FINGERPRINT"
git switch -c assignment/B2-v001 "$RELEASE_SHA"
~~~
