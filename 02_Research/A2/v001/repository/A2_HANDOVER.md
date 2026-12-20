# A2 v001  |  Architecture-specific laser requirements

**Investigate delivered CW power for silicon photonics and customer-approved 200G-per-lane EMLs first.** Give the earliest escalation to a build whose change deadline expires before any substitute can qualify. Technical priorities are conditional. The evidence does not establish a residual shortage or justify additional strategic control.

**Zhongji InnoLight • assignment brief v2.0 • 20 December 2026 • research cut-off 19 December 2026 • horizon 2027–2031 • preliminary review only.** A2 supplies the technical portion of Slide 3 and supporting evidence for Slides 5, 6 and 13. No downstream assignment, external contact, procurement or allocation decision has been executed.

## Decision and strongest alternative

Keep management’s existing supplier development, contracts, stocking, reported expansion plans and design alternatives in the forward baseline. Management reported category-level diversification, no material supply-chain issues through 14 July 2026 and later mitigation of tight materials. The best feasible substitute is whichever approved equivalent clears the customer deadline and delivers conforming units first at acceptable cost. That can be an already released SiPh build. Requiring a fresh device or architecture qualification can make an otherwise superior design too late.

| Priority and status | Evidence and consequence | What would change the decision |
|---|---|---|
| First, conditional | A2-CLM-001–005, 010, 030, 082. The 1.6T family has two platforms. A larger split can miss the worst optical branch, while an unapproved substitute cannot cover a customer-specific EML build. | Show passing worst-case margins, same-code approval or signed change, and uncommitted lots by the delivery date. |
| Parallel program checks, conditional | A2-CLM-016–018, 069–071. An integrated 6.4T engine faces heat and yield risks. A named 800ZR module requires full C-band tuning. | Shift from lasers to electronics or attach if matched lots isolate those losses. Narrow coherent sourcing if approved in-house or restricted-channel alternatives cover the code. |
| Options, conditional | A2-CLM-038, 041–044, 078, 080, 085. External light needs a nominated host and controlled power window. LR2 source count is unconfirmed. An external TFLN research result merits replication for 500 m. | Require design selection and full link data. Reorder the 3.2T trials if packaged EML meets the same net rate, thermal and error-correction conditions earlier. |
| Control decision, insufficient evidence | A2-CLM-007–009, 029, 031, 048. The pooled high-speed family revenue cannot measure exposure to a laser. Existing measures could be adequate. | Only A3 can identify a dated residual after mitigation. A5 screens a specific capability or right. A6 compares incremental after-tax cash flows to both feasible alternatives. |

## Physical handoff

Open the [offline exhibit viewer](Exhibit_viewer.html) in a browser to filter by code, year and case, then export the matching rows. The [coherent test limits](EXHIBITS/E3.4_coherent_limits.csv) distinguish line modes. The [migration schedule](EXHIBITS/E3.6_migration.csv) shows how many EML sites each eligible switch removes and how many CW emitters it adds.

For one 1.6T DR8 endpoint, compare eight independent EML sites with 2, 4 or 8 CW emitters. Dual FR4 needs 4–8 single-line CW emitters under the same-color sharing assumption. Four is an external example, with actual counts unknown. Under identical hot, aged facet conditions, moving from 70 to 100 mW adds 1.55 dB against 3.01 dB for doubling the split. The design must supply the other 1.46 dB before any additional excess loss.

- **A3 • Slide 3.** Use [E3.4](EXHIBITS/E3.4_data.csv), [E3.5](EXHIBITS/E3.5_data.csv) and [E3.6](EXHIBITS/E3.6_annual.csv). Count single-line CW sites as the sum of rounded-up lanes divided by tested fan-out within each compatible bank and color. Count active fibers and dedicated assemblies separately for external light. Join purchaser, code, site, part, grade and date using [coverage fields](MODELS/coverage_fields.csv). Trace upstream overlap across apparently independent sources.
- **A5 • Slide 5.** Screen only the failed stage against [matched comparators](EXHIBITS/E3.4_comparators.csv) and [switch tests](EXHIBITS/E3.4_substitution.csv). Obtain process rights, calibrated good-bin results and customer release. Capability, ownership and enforceable access are separate.
- **A6 • Slide 6.** Use [case inputs](MODELS/case_inputs.csv), [scenario tree](EXHIBITS/E3.6_tree.csv) and [engineering sensitivities](MODELS/A2_sensitivity.xlsx). Gross units equal the ceiling of (accepted products × verified installed purchase units per product + explicit spares) divided by net downstream conversion yield. Treat blank evidence as unknown. Compare the same DN, REF and UP conditions across SQ, ALT and INIT. Count savings once, following 00-ASM-004. Cash flows are outside A2.
- **C5 • Slide 13.** Keep integrated and external engines separate. The [external power test](EXHIBITS/E3.6_power.csv) uses the OIF 32-transmitter engine only. It cannot certify Open CPX. Check host fit, cooling, plane-to-plane losses and fault recovery. Assign each system opportunity to one owner.

## Evidence, version and unresolved inputs

The [claim ledger](CLAIMS.csv) links evidence classes, counterclaims and limits to [source metadata](SOURCES.csv) with original titles, publishers, reporting and publication dates, locators, evidence notes and URLs. For example, A2-CLM-005 uses Zhongji InnoLight’s 16 July 2025 investor record Q6, A2-SRC-018. A2-CLM-010 uses Yuanjie’s 25 March 2026 HKEX draft pp.89–90, A2-SRC-008, a commissioned illustration. A2-CLM-070 and 071 use the two distinct product listings in TeraHop’s ECOC 2026 handout pp.1–2, A2-SRC-054. A2-CLM-085 joins A2-SRC-021 Table 6 to A2-SRC-027 Tables 2 and 7. A2-ASM-001–020 in the [assumption ledger](ASSUMPTIONS.csv) define all conversions and unknowns.

Reviewed the supplied launch note as project context, original assignment and four control documents, integrated review, 00 and A1 v001 scoped extracts authorized for A2 under G0-D02 and A1-D01, the A1 matrix and request references, model dictionary, selected source registers, H1 and Q3 originals and the public evidence listed in the source ledger. The full predecessor packages were outside the inherited scope. See [QA and input record](QA_REPORT.md). The [reconciliation](RECONCILIATION.csv) corrects two page lookups and narrows interpretations without altering approved claims.

Start with R05, R06 and A1-Q01–04 for current approved parts, source maps, dated delivery and rights. Then resolve R08, coherent carrier maps and 3.2T validation using [nine open questions](OPEN_QUESTIONS.md). PMO-012 remains in force. The unobserved values include the company BOM, approval calendar, yield, price, units, spares, allocation and customer-specific economic impact. All exhibits remain provisional.

[Report](REPORT.md) · [Six-page briefing](Chairman_brief.pdf) · [Slide inputs](EXHIBITS/Slide_inputs.csv) · [E3.4 methods](EXHIBITS/E3.4_spec.md) · [E3.5 rubric](EXHIBITS/E3.5_spec.md) · [E3.6 formulas](EXHIBITS/E3.6_spec.md)
