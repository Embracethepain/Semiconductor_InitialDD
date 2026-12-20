# A3 · Global qualified laser supply-demand and residual exposure

**READY · v001 · Franz approved 20 December 2026 · Evidence cutoff 19 December 2026**

Are specific laser shortages structural and economically relevant to InnoLight after existing mitigation?

[Decisions G0-D03, A1-D02 and A2-D01](Release_A3_B3_v001/A3/decisions.csv) release scoped 00, A1 and A2 v001 for A3 only. Use this note and the [input manifest](INPUTS_A3_v001.csv) as the approved handover. Apply the [corrections](Release_A3_B3_v001/A3/treatments.csv), [source aliases](Release_A3_B3_v001/A3/source_aliases.csv) and [source list](Release_A3_B3_v001/A3/sources.csv). Reviewed extracts take precedence over submission wording. Original IDs remain traceable.

[Complete v2 prompt](../01_Prompts/ZJI_DD_A3_global_qualified_laser_supply_demand_and_residual_exposure.txt) · [Launch commands](START_A3_B3_v001.md#a3) · [Thread workflow](THREAD_WORKFLOW.md)

## Handover for A3

**00 · Financial perimeter.** Use the [scoped facts](Release_A3_B3_v001/A3/facts.csv), 00 proceeds and flow tables, requests and [model dictionary](../04_Financial_Models/MODEL_DICTIONARY.md). Keep broad revenue and capital plans in the baseline. The pooled 94.6% revenue share cannot size a laser exposure. Cash, proceeds and advances confer no spending authority or protected units.

**A1 · Existing cover.** Start with [filtered E3.1](Inputs_v001/A2_E3.1.csv), E3.2 and its supplement, E3.3, allocation and request tables in the manifest. Preserve A1-P01–P17 and the original architecture keys. Keep R036/R037 and disputed prepayment aging and subtotals out under PMO-012. Credit contracts only for enforceable, timely, uncommitted good units at the qualified code and site. Test existing sourcing, stocking and alternate approvals before new intervention. Read the corrected [retrieval locators](Release_A3_B3_v001/A3/prior_source_lookup.csv).

**A2 · Physical intensity.** Begin with the weakest delivered CW branch and 200G-per-lane EML qualification against the earliest customer change deadline. Reorder if a different component, packaging process or approved substitution binds first. Separate integrated, external and tunable programs. Use E3.4 and E3.5 with the [49 citation paths](Release_A3_B3_v001/A3/citation_paths.csv), [claim limits](Release_A3_B3_v001/A3/claims.csv), [assumptions](Release_A3_B3_v001/A3/assumptions.csv) and [coverage fields](../02_Research/A2/v001/MODELS/coverage_fields.csv). Verify row-specific numbers against each original. Retain the separate program-calendar sources.

### Controls before sizing

1. **W2-01.** Use the [405 annual rows](Release_A3_B3_v001/A3/E3.6_annual.csv), [81 inputs](Release_A3_B3_v001/A3/case_inputs.csv), [21 switches](Release_A3_B3_v001/A3/E3.6_migration.csv) and [nine engineering and market pairs](Release_A3_B3_v001/A3/scenario_map.csv). The DN, REF and UP suffixes in old IDs indicate engineering cases. Join on engineering_case, then vary market_scenario independently. Keep the same market shock across SQ, ALT and INIT. Reproduce AR-09 at 8/4/2 emitters and AR-11 at 8/4/4 for every market case. Never add mutually exclusive routes.
2. **W2-02.** Distinguish active sites, colors, carriers, emitters, qualified dies, arrays, packs and delivered product. Apply yield losses once at the matching stage. Verify power plane, process, lot, date, supplier ownership and shared upstream capacity. Keep substituted units removed and added in their respective units.
3. **Residual test.** Separate global balance from company access by year and technology. For a matched need and dated, deduplicated coverage, report the positive uncovered remainder. If access is unknown, show total coverage required and the threshold after evidenced mitigation. Preserve unknown protection. Challenge the case with normalization, substitution, delays, disruption and another limiting component.

## Deliverables and stopping rule

| Exhibit | Required result |
| --- | --- |
| E3.7 | Supplier, fab, geography, unit and date with nameplate, operating, saleable, merchant, qualified, committed and accessible capacity separated. |
| E3.8 | Annual 2027–31 supply and demand model with conversions, sensitivities and separate global and InnoLight layers. |
| E3.9 | Slide 3 heat map linking A2 criticality, A1 control, residual exposure, consequence, evidence and decision. |
| E3.10 | Comparable ramp timeline and coverage thresholds with duration, affected products, reversals, internal requests and Slide 6 inputs. |

Return a bounded recommendation for **GA1**. Advance only credible residual requirements. If the evidence fails, identify the smallest validation step or recommend stopping. Leave A4 and target screening untouched.

## Submission

Run the launch commands before research. Read AGENTS.md, PROJECT_BRIEF.md, RESEARCH_PLAN.md, SLIDE_BLUEPRINT.md and the complete v2 prompt. Use the manifest for inherited evidence and check original public materials in English and Chinese within the cutoff. Record contrary evidence, gaps, controls, dated inputs, alternative explanations and exact source locators. Use the approved scope only. No spending, outreach or other assignments.

Write REPORT.md, HANDOVER.md, CLAIMS.csv, SOURCES.csv, ASSUMPTIONS.csv, EXHIBITS/, applicable MODELS/, OPEN_QUESTIONS.md and QA_REPORT.md exclusively under `02_Research/A3/v001/` on `assignment/A3-v001`. Follow RESEARCH_PLAN.md §§6–7. Include machine-readable exhibits, checks and handover limits. Submit a pull request for PMO review and stop. Leave shared files and gate decisions to PMO.
