# A2 · Which specific laser technologies could become binding constraints on InnoLight product competitiveness during 2027–2031?

**READY · v001 · Released by Franz on 20 December 2026**

[Decisions G0-D02 and A1-D01](../03_Registers/DECISION_REGISTER.csv) authorize the scoped 00 v001 and A1 v001 extracts for A2 only. Research cutoff 19 December 2026. No outreach, spending, underwriting or subsequent assignments.

**Conditions** — PMO-012 applies. Exclude disputed prepayment and ageing data. Keep protected quantity unknown without matched contracts, approvals and timely supply. Ownership gives no automatic allocation. Use positive procurement savings once, preserve the forward baseline and assign no budget from cash balances or proceeds.

[Prompt](../01_Prompts/ZJI_DD_A2_architecture_specific_laser_requirements_and_technology_criticality.txt) · [Input hashes](INPUTS_A2_v001.csv) · [Review](INTEGRATED_REVIEW.md) · [Workflow](THREAD_WORKFLOW.md)

## Handover for the specialist

Start with A1-P01–P17 and the filtered E3.1 inventory. R036 and R037 are analyst leads excluded from the input. Preserve A1 technology, architecture and matrix IDs. Test direct detection, EML, silicon photonics CW, integrated and external NPO/CPO sources, and coherent tunable lasers by reach, power class, integration and substitution time. Treat device capability, wafer control and qualified allocations separately.

Use 00 R05/R06/R08 and A1-Q01–04 to define the missing BOM, bin, source, site, lead time and overlap fields. Distinguish dies, packages, optical engines and modules, including redundancy and yield. Form DN, REF and UP conversion ranges for A3. Record unknown quantities explicitly. Avoid any new exposure estimate, investment recommendation or procurement action.

Treat the PMO claim extract as the maximum scope of inherited evidence. Specialist exhibits and the source lookup are navigation aids. Product codes P07 and P08 in a specialist exhibit are distinct from excluded 00 source IDs. Recheck originals, page references, publication dates and qualification status before using any additional claim. Where tables refer to excluded rows, omit those references. Do not copy unapproved models or use material outside the authorized scope.

## Deliverables and acceptance

- **E3.4** Architecture-to-laser requirements table: product/architecture ID, bandwidth/use case, laser technology, wavelength/power class where relevant, demand unit, lasers per product, integration approach, qualification, substitutes, maturity, confidence, source IDs. Provide compatible units for A3.
- **E3.5** Value-chain map and criticality heat map: rows = specific control points; columns = necessity, exposure, substitutability, qualification, future relevance, potential consequence; rating rubric and evidence.
- **E3.6** Technical scenario tree and scenario input table (2027–2031), including conversion factors, uncertainty ranges and substitution triggers. Identify which technologies warrant detailed supply analysis and why others do not.

Only substantiate criticality when an evidenced requirement has a plausible competitive consequence. Show what a timely substitute changes. Leave residual coverage to A3.

## Instructions for a fresh thread

> Work only in Embracethepain/InnoLight_InitialDD. Read the four project controls and the complete v2 prompt at `01_Prompts/ZJI_DD_A2_architecture_specific_laser_requirements_and_technology_criticality.txt`. Require PMO’s authorized main commit and fingerprint. Verify a clean checkout against that commit and run the checks below. Stop on any HOLD or missing authorization. Use only the approved A2 input manifest for inherited evidence. Keep the 19 December 2026 cutoff. Follow RESEARCH_PLAN.md §§6–7 and the conditions above. Write REPORT.md, HANDOVER.md, CLAIMS.csv, SOURCES.csv, ASSUMPTIONS.csv, EXHIBITS/, applicable MODELS/, OPEN_QUESTIONS.md and QA_REPORT.md in `02_Research/A2/v001/`. Submit the branch and pull request for PMO review. Leave consolidated files unchanged. Stop after A2.

Use the [A2 release instructions](START_A2_B2_v001.md#a2) to obtain RELEASE_SHA and FINGERPRINT in a clean checkout. Check the owner and repository before fetching. If the branch has advanced or the check fails, stop and report the discrepancy to PMO.

~~~sh
set -e
git fetch origin refs/heads/main:refs/remotes/origin/main
test -z "$(git status --porcelain)"
test "$(git rev-parse origin/main)" = "$RELEASE_SHA"
test "$(git rev-parse HEAD)" = "$RELEASE_SHA"

python3 05_Quality_Control/validate_setup.py
python3 05_Quality_Control/thread_check.py A2 --version v001 --expect "$FINGERPRINT"
git switch -c assignment/A2-v001 "$RELEASE_SHA"
~~~
