# Zhongji InnoLight | Codex research execution plan

**Version:** 1.0 · **Research cutoff:** 19 December 2026 · **Program:** 25 v2 assignments supporting the 14-slide blueprint  
**Classification:** confidential working material  
**Operating model:** One shared local Codex project; one persistent PMO thread; one fresh primary thread per assignment; selective independent subagents. Franz is the engagement partner and approval authority.

## 1. Set up the project once

Use one dedicated local folder, not multiple disconnected projects. Copy the four controlling Markdown files to its root. Extract the previously delivered v2 prompt pack into `01_Prompts/` (25 standalone `ZJI_DD_<ID>_*.txt` files, plus its README if provided). Transfer the original sources from the ChatGPT project. Do not assume Codex can see any ChatGPT Project chats, source attachments or previous generated files automatically.

```text
Zhongji_InnoLight_Due_Diligence/
  AGENTS.md
  PROJECT_BRIEF.md
  SLIDE_BLUEPRINT.md
  RESEARCH_PLAN.md
  00_Sources/
    Restricted/                  # authorized candidate/proposal material only
    Public_Research/             # permitted retrieved originals and metadata
  01_Prompts/                    # original v2 assignment prompts; read-only
  02_Research/
    00/                          # each ID has its own versioned output folders
    A1/ ... A7/                  # A5a and A5b; no separate A5 assignment
    B1/ ... B7/                  # B4a and B4b; no separate B4 assignment
    C1/ ... C5/
    D1/ ... D3/
  03_Registers/                  # PMO-published approved shared inputs
  04_Financial_Models/           # PMO-published accepted model snapshots
  05_Quality_Control/            # PMO tracker, reviews, gates and release record
  06_Final_Synthesis/            # PMO-published final D3 package
```

The folder names with ellipses are explanatory, not literal names. Create all exact assignment folders using the index in Section 3. Restrict local file access and do not sync or upload the project to unauthorized services. `Restricted/` is a classification convention, not a technical access control.

**Environment preflight:** Open the local folder in Codex and confirm that applicable `AGENTS.md` instructions are read. Check the installed client's model/reasoning controls, permissions and web access; choose a strong reasoning model and high effort where offered. Use workspace-write/safe permissions and approval for escalation, not unrestricted access. Live public web search may be enabled if permitted; shell network access is separate. Test actual ability to access English and Chinese primary sources, inspect PDF text and page images, write task-local files, create CSVs and run reproducible calculations. If a capability is unavailable, acquire permitted original documents separately or explicitly narrow research. Do not claim inaccessible sources were reviewed. Settings vary by Codex version and account.

**Concurrency:** Start with 2–3 primary assignments running simultaneously at most, subject to readiness and usage constraints. A/B can proceed independently after G0. Do not start all 25 at once. Fresh threads may not share reasoning context; accepted files are the handover. Use local workspace for simplicity; if isolated worktrees or cloud tasks are used, explicitly import/merge the accepted output files and verify source permissions before downstream launch. Do not assume cross-thread writes synchronize automatically.

## 2. Establish the PMO thread

Create a persistent thread named `PMO — InnoLight Research Manager`. Use the following initialization instruction verbatim or with a user-approved scope update:

> Act as engagement manager for the Zhongji InnoLight strategic due diligence. Read AGENTS.md, PROJECT_BRIEF.md, SLIDE_BLUEPRINT.md, RESEARCH_PLAN.md and all 25 v2 prompts in 01_Prompts/. Do not execute substantive research yet. Verify that every ID, scope, slide owner, prerequisite and exhibit matches the original prompts; flag inconsistencies and reconcile the reconstructed blueprint with the original if supplied. Inventory original sources and record missing documents, permissions or tools. Create the required directories, task tracker, source/claim, company, opportunity, assumption/model and decision/issue registers, and gate log using this plan. Keep them empty of invented facts. Verify the dependency graph has no cycles, distinguish hard prerequisites from later reconciliation checkpoints, and identify the initial launch instructions for 00. Present readiness, blockers and exact setup actions for my review. Do not start 00 or publish approved conclusions without my authorization.

The PMO should maintain `05_Quality_Control/TASK_TRACKER.csv`, `GATE_LOG.csv`, `CHANGE_LOG.csv`, `SOURCE_INVENTORY.csv` and `PMO_STATUS.md` throughout the engagement. It should reconcile approved outputs, not repeat all specialist research. For a material conflict between the original prompts and these operational documents, record the discrepancy and propose the minimal correction for approval before releasing affected work.

## 3. Assignment dependency and acceptance matrix

The complete original v2 prompt remains controlling for assignment-specific detail and requested evidence. The following table captures the 25 IDs, exact research scope and operational dependencies. `00` conventions are inherited by all. Hard dependencies include accepted conditional handovers only when the PMO/user explicitly releases them for the stated purpose. A rejected or stopped case may provide an approved stop/deferral handover instead of a fabricated full case; the PMO narrows affected dependent work with user approval.

| ID | Assignment | Required prior inputs / release condition | Slide responsibility | Completion / decision test |
| --- | --- | --- | --- | --- |
| 00 | Corporate strategy, financial position and capital allocation baseline | Original sources; no prior task | 2 primary input; 1, 14 support | Reconciled financial/company fact book, forward-looking baseline, capital/commitments, model and scenario dictionary; G0. |
| A1 | Existing laser supply, capabilities and upstream investment baseline | 00; G0 | 3 existing-control component; 2, 4, 6 support | Distinguish actual capability, ownership, contract rights and qualification; no undisclosed supply treated as zero. |
| A2 | Architecture-specific laser requirements and technology criticality | 00, A1 | 3 technical criticality; 5, 6, 13 support | Specific architecture/device units, intensity, substitution, qualification, scenario ranges and criticality rubric. |
| A3 | Global qualified laser supply-demand and residual exposure | 00, A1, A2 | 3 lead; 6 inputs | Comparable annual supply/demand and residual exposure after mitigation or actionable coverage thresholds; GA1. |
| A4 | Strategic alternatives and optimal degree of upstream control | 00, A1, A2, A3; GA1 | 4 lead; 5, 6 support | Defined required rights, feasible mechanisms, status quo and next-best; provisional ranking subject to GA2/GA3. |
| A5a | Global laser and InP counterparty screening | A1–A4 | 5 screening component | Requirement-linked, deduplicated and gated candidate screen; no quota-driven or presumed available targets. |
| A5b | Detailed strategic counterparty and partnership assessments | A3, A4, A5a; relevant A1/00 inputs | 5 lead; 6, 7 inputs | Evidence-backed candidate/structure dossiers, rights, incentives, feasibility, kill criteria and model inputs; GA2. |
| A6 | Comparative incremental laser investment economics | 00, A1–A5b (A5a and A5b); GA2 | 6 lead; 1, 4, 5, 7 inputs | Auditable annual incremental FCF and NPV vs S0 and best feasible alternative, common scenarios/reversal thresholds; GA3. |
| A7 | Laser investment decision and stage-gated execution | A3–A6, reconciled A4/A5b; GA3 | 7 lead; 1, 14 support | Bounded next decision, stage gates, proposed exposure, owners and contingency or stop recommendation. |
| B1 | Existing coherent portfolio, competitive positioning and commercial baseline | 00; G0 | 8 product-fit input; 2, 9–11 support | Product/maturity and comparable performance evidence; existing channel/account baseline and unknowns. |
| B2 | Scale-across application economics, customer segmentation and procurement access | 00, B1; B3 input only later | 8 lead; 9, 11 support | Application/product-fit/access matrix, buyer roles and hard gates; provisional until GB2. |
| B3 | Geographic market prioritization and procurement accessibility | 00, B1, B2 | 8 geographic input; 9 screening | Geography vs buyer access, qualification/regulatory constraints, preliminary priorities and alternative; GB1. |
| B4a | Global AI infrastructure project and purchasing-opportunity screening | B1–B3; GB1 | 9 screening component | Deduplicated project/opportunity universe, evidence gates, actual denominator, credible shortlist. |
| B4b | Detailed account-level commercial due diligence and procurement mapping | B1–B4a (B4a included) | 9 lead; 10–12 inputs | Relevant demand → product → actual buyer → incremental access; unique link/model entry inputs, exclusions; GB2. |
| B5 | Commercial business models and route-to-market alternatives | 00, B1–B4b (B4a and B4b); GB2 | 10 lead; 11, 14 support | M0/M1/M2/M3 viable comparisons and economic inputs; no presumed new channel; provisional until GB3. |
| B6 | Bottom-up incremental commercial financial underwriting | 00, B1–B5 (B4a and B4b); GB2 | 11 lead; 1, 10, 12, 14 support | Unique link-level optical demand, baseline-adjusted revenue/FCF/NPV, scale and reversal thresholds; GB3. |
| B7 | Commercial growth decision, pilot and scaling roadmap | B4b–B6, B1; GB3 | 12 lead; 1, 14 support | Specific bounded discovery/pilot or existing-channel/stop decision, economic gates, resource and replication criteria. |
| C1 | Organizational coverage and incremental execution-gap assessment | 00, A7 and B7 (final or conditional decisions) | 14 organizational counterfactual; 2 support | Compare existing functional/unit/task-force/executive ownership with dedicated mandate; no presumed gap; GC1. |
| C2 | Chairman-sponsored mandate, candidate fit and decision rights | A7, B7, C1; GC1; authorized role/candidate evidence where relevant | 14 lead, provisional | Minimum mandate or existing-owner alternative; activity/authority and documented capability fit; subject to GC2. |
| C3 | Integrated execution resources, sequencing and staged mandate | A7, B7, C1, C2; A6/B6 economics and thresholds; 00 | 14 roadmap; 7, 12 resource reconciliation | Feasible sequencing, shared cost reconciliation, proposed 100-day/six-month plan and resource caps. |
| C4 | Outcome-based KPIs, attribution and continuation criteria | A6/A7, B6/B7, C2/C3; approved registers | 14 performance framework; 7, 12 gates | Metric dictionary, measurable outcomes, attribution, baseline and continuation/stop criteria; GC2. |
| C5 | Selective NPO/CPO ecosystem optionality and activation triggers | 00, A1–A4, A7; B1/B2 if evidenced overlap | 13 lead | Existing ecosystem vs incremental requirement; overlap checks, monitor/validate/activate/stop triggers. |
| D1 | Integrated investment committee and portfolio assessment | All substantive 00, A1–A7, B1–B7, C1–C5, including split IDs; reconciled gates and approved registers | 1, 2 lead; 7, 12–14 reconciliation | Comparative portfolio decision, coherent financial/strategic baseline, proposed bounded authorization and provisional slide map; GD1. |
| D2 | Independent red-team review, evidence audit and financial validation | D1, all substantive outputs, original sources, registers/models and blueprint | All slides independent audit | Independent claim/model checks, revised recommendation, approved/qualified/rejected exhibits, material remediation; GD2. |
| D3 | Final Chairman-level slide evidence and production specification | D1 after remediation, D2 release, all relevant substantive outputs and original sources/approved datasets | All slides final integration | Complete A–J production specs, exhibit datasets, footnotes, appendix and cross-slide QA; final user release. |

**Interpretation:** ranges such as A1–A7 and B1–B7 include their split assignments, not nonexistent A5/B4. The table does not add a new prerequisite cycle: revalidation is a review/follow-up in the earlier owner's existing thread, not a new initial prerequisite. C5 requires A7 under the v2 prompt; it may run in parallel with C1–C4 once ready. Do not assume C5 can start immediately after A4. D1 receives a documented disposition for every substantive assignment, including any explicitly stopped or narrowed tasks.

### 3.1 Practical execution waves

| Wave | New primary threads | Release logic |
| --- | --- | --- |
| 0 | 00 | Establish/approve shared baseline and model dictionary. |
| 1 | A1, B1 | G0 complete. |
| 2 | A2, B2 | Each after its own predecessor is accepted. |
| 3 | A3, B3 | Separate GA1/GB1 reviews. |
| 4 | A4, B4a | Only after corresponding gate. |
| 5 | A5a, B4b | Review screening and account-level findings. |
| 6 | A5b, B5 | GA2/GB2; B5 only after GB2. |
| 7 | A6, B6 | Accepted technical/commercial model inputs. |
| 8 | A7, B7 | GA3/GB3 reconciliation complete. |
| 9 | C1; C5 when ready | C1 after A7/B7, C5 after A7 and required overlap inputs. |
| 10 | C2 → C3 → C4 | GC1 before C2; GC2 after C3/C4. |
| 11 | D1 | Substantive work released, deferred or stopped with documented disposition. |
| 12 | D2 | Independent fresh thread; GD1 before audit. |
| 13 | D3 | GD2 and targeted corrections/reconciliation complete. |

Waves illustrate dependencies, not mandatory synchronization points. For example, A2 need not wait for B1 if A1 has been accepted. Advance the most decision-critical ready work rather than maximize the number of running agents.

## 4. Decision gates and remediation

| Gate | Trigger | Required decision and actions before release |
| --- | --- | --- |
| G0 | 00 | Approve corporate fact book, existing vs incremental baseline, 2027–2031 planning window, scenario names, model/FX/tax/FCF dictionary and key unknowns. Release A1/B1. |
| GA1 | A3 | Is there a credible residual technology/capacity requirement after existing mitigation? Advance A4/A5 only for credible exposures; otherwise narrow, conditionalize or stop. |
| GA2 | A5b | Verify plausible counterpart capability, commercial rights and implementation feasibility; revisit A4's provisional ranking; release only credible conditional structures to A6. |
| GA3 | A6 | Reconcile A4/A5b with comparative economics and sensitivities. Approve preferred/next-best mechanism or stop/deferral logic before A7. |
| GB1 | B3 | Release preliminary segment/geography screen; do not make a final geographic ranking before actual account evidence. |
| GB2 | B4b | Revisit B2/B3 and deduplicate accounts/actual buyer paths. Exclude unsupported demand and release B5/B6 only with include/conditional/exclude flags. Stop/narrow if access is not credible. |
| GB3 | B6 | Reconcile B5 model choice, B2/B3 priorities and B4b opportunities with actual economics and break-even thresholds before B7. |
| GC1 | C1 | Decide whether new ownership, temporary mandate, existing functions or no new role merits design in C2. |
| GC2 | C3/C4 | Reconcile C2 mandate, staffing/costs, resource availability, gates, KPIs and continuation/termination criteria. |
| GD1 | D1 | Approve integrated provisional IC package for independent audit, not the investment decision itself. Record unresolved disagreements. |
| GD2 | D2 | Assign critical/material fixes to original owners and D1. Confirm re-review and consistent downstream revisions. For unresolved decision-critical unknowns, approve conditional/reframed content or removal, not unsupported claims. Release D3. |

PMO reviews **every** assignment against its specific acceptance criteria, even when there is no named gate. The human partner approves material conclusions, all named gate releases, scope/cutoff changes and final publication. Routine corrections can be delegated only under explicitly agreed permissions. Gates are not additional full research assignments.

**Review protocol:** classify findings as `CRITICAL` (could reverse recommendation, invalid model/claim), `MATERIAL` (must correct or qualify before use) or `MINOR` (clarity/format). PMO specifies the affected claim/assumption/exhibit IDs, required evidence or recalculation, owner and downstream impact. Specialist corrects in a new version of its existing thread. PMO verifies, records the user-approved disposition, updates registers and releases the accepted version. If an accepted upstream input changes, identify all affected dependent assignments and slide outputs; suspend reliance on stale versions and rerun only impacted analysis. An unresolved unknown is not automatically an error; it must remain explicitly conditional or lead to stop/reframe where decision-critical.

## 5. Launch and review instructions

### 5.1 Launch one assignment in a fresh thread

Name each thread `<ID> — <assignment name>`. Paste the following, replacing the bracketed fields with the PMO's actual release and input paths. The original prompt file must be present; this launcher is not a substitute for it.

> Execute assignment [ID] using the complete v2 assignment prompt in 01_Prompts/ identified by that ID. Read the controlling project documents and the exact approved prerequisite handover/register versions listed by PMO: [paths, versions and release conditions]. Confirm readiness and any access gaps. Conduct the full assignment using relevant original sources, competing hypotheses, disconfirming evidence, quantitative checks and specified exhibits. Where helpful, delegate narrow independent components to subagents with distinct output locations; verify their decision-critical findings yourself. Write a new version under 02_Research/[ID]/v001/ (or next version) using the required deliverables and data schemas in RESEARCH_PLAN.md. Do not change original sources, prompts, other assignments or approved consolidated registers. End with the recommendation, acceptance-test results, exact files created, open questions, corrections, handover and readiness for PMO review. Stop after this assignment; do not launch dependent tasks or take external action.

If a prerequisite is missing, report the exact missing file/version and complete only the defensible independent work as provisional. Do not invent the input or implicitly approve a gate. For a revision, use the same assignment thread, a targeted remediation brief, and the next version folder.

### 5.2 PMO management review

> Review submitted assignment [ID] version [version] against its original prompt, relevant slide requirements, accepted input versions and completion criteria. Inspect the actual output files, not just the chat summary. Test decision relevance, source provenance, contrary evidence, definitions and arithmetic, counterfactual/next-best alternative, exhibit data readiness and downstream usability. Identify up to five most consequential defects plus any critical blockers. Classify each as critical/material/minor and specify affected IDs, exact remediation and owner. Recommend ACCEPTED, ACCEPTED_CONDITIONAL, REVISION_REQUIRED, DEFERRED or STOPPED; record conditions and downstream release eligibility. Do not silently rewrite unsupported evidence or update approved registers before my approval. After confirmation, publish the accepted version pointers and reconcile the tracker, registers and gate log.

### 5.3 Reconciliation checkpoint

> Reconcile [earlier assignment/version] with [new downstream evidence/version] at gate [gate ID]. Compare changed assumptions, claims, feasible alternatives, rankings, financial models, exhibits and decision. For every material change, record old ID/value/status, new evidence, revised conclusion, affected tasks/slides and updated structured data. Preserve version history; do not rerun unrelated work. If the recommendation is unchanged, explain why the new evidence does not reverse it. Submit the proposed correction and release conditions to PMO.

### 5.4 Subagent delegation (optional, not mandatory)

Use subagents within a primary assignment only where supported and analytically useful. Delegate by independent evidence question, not by arbitrary volume of text: A3 supplier geography/technology, capacity conversion and demand scenario; A5b independent technical/financial/rights diligence; A6 and B6 independent calculation review; B4b distinct account ecosystems and buyer-chain verification; D2 independent technical, commercial, financial and organizational challenges. Give each precise scope, allowed sources, cutoff, output location `02_Research/<ID>/<version>/subagents/<name>/`, IDs and acceptance tests. Parent agent reconciles contradictions, removes duplicates and validates key claims against original evidence. Never allow subagents to write shared registers or to treat each other's unverified conclusions as fact.

**Research intensity:** A3, A6, B4b, B6, D1 and D2 receive the deepest analytical effort because they test whether a genuine opportunity exists and warrants resources. Use targeted high-effort specialist research for 00, A1/A2/A4/A5a/A5b, B1/B2/B3/B4a/B5, C5. Roadmaps/organization/final synthesis (A7/B7/C1–C4/D3) depend on accepted findings; do not compensate for weak evidence with extra presentation polish. This prioritization is a recommendation, not a requirement to use particular model settings.

## 6. Standard assignment deliverable contract

Each specialist saves actual files to `02_Research/<ID>/vNNN/`. Start at `v001` and increment for revisions. Never overwrite an accepted version. Use UTF-8 Markdown and CSV; CSV fields containing commas/newlines must be correctly quoted. Store reproducible scripts/models and input files in the same version directory; use relative paths. For outputs that are genuinely not applicable, state `N/A` and rationale in the handover rather than invent content. Financial work must include a formula-based model if tooling supports it, otherwise a complete formula-ready table and recalculation script or worked checks.

| Deliverable | Required content |
| --- | --- |
| `REPORT.md` | Answer-first conclusion, actual scope/method, evidence-based analysis, alternatives, strongest counterevidence, feasibility, economics or thresholds, decision and reversal conditions. Reference claim IDs and exhibits. |
| `HANDOVER.md` | Self-contained concise downstream summary: assignment/version/cutoff; exact reviewed inputs and access gaps; key claim/source/assumption IDs; decision and conditions; file/exhibit inventory; corrections, risks, prioritized unknowns; slide pointers and downstream instructions. |
| `CLAIMS.csv` | One row per atomic material claim; evidence status, scope, source links, supporting locator, contradictory evidence, confidence/limits, approval state. |
| `SOURCES.csv` | Original source metadata and exact locators; distinguish primary/secondary and report relationship. |
| `ASSUMPTIONS.csv` | Model/analytical inputs, definitions, unit, period, scenario, range, origin, sensitivities and unknowns. |
| `EXHIBITS/` | Named exhibit specifications and structured CSV data (e.g., `E3.9_spec.md`, `E3.9_data.csv`); claim/source/assumption IDs, data definitions, units and calculations. |
| `MODELS/` (if applicable) | Reproducible inputs, formulas/code, annual cash-flow or technical calculations, scenario controls, sensitivity and independent QA; workbook or equivalent. |
| `OPEN_QUESTIONS.md` | Prioritized internal/source questions, why they can change decision, proposed validation owner, dependency and stop/threshold condition. |
| `QA_REPORT.md` | Acceptance checklist, material limitations, source and arithmetic verification, reconciliation and strongest counterarguments; recommendation and release request. |

Suggested `HANDOVER.md` structure (use actual findings, not placeholders in submitted work):

```markdown
# [ID] — [Assignment] | vNNN
- Cutoff / completion date:
- Input files, versions and approval gates:
- Scope completed / unavailable sources:

## Decision in brief
Recommendation, evidence status, counterfactual, next-best alternative,
strongest counterargument, conditions that reverse the decision.

## Key claims and assumptions
Claim IDs, evidence status, decision relevance, source locators, input IDs.
Link to complete claim/source and assumption tables.

## Exhibit and model inventory
Exhibit ID, data/spec/model paths, units, validation status, slide ID.

## Corrections to inherited inputs
Prior ID/version, new evidence, proposed correction, affected outputs.

## Highest-impact open questions and stop conditions
What is unknown, why it matters, evidence needed, proposed owner.

## Downstream release and next task
Exact approved/provisional inputs, limitations, dependencies and next gate.

## QA and submission status
Acceptance test results, unresolved blockers, file inventory.
```

## 7. Registers and data schemas

PMO maintains the authoritative versions in `03_Registers/`. Keep individual assignment ledgers immutable. Use stable IDs and retain historical revisions/retired records. Store one row per atomic claim/source/assumption/decision or use separate relationship tables for many-to-many links; if a field lists several IDs, delimit consistently and document it. Dates use ISO 8601. Blank numeric fields mean unavailable only when `status`/`unknown_reason` explains why. Do not coerce missing values to zero. `CNY`, `USD`, `HKD`, etc. must be explicit, as must scale (units, thousands, millions, billions). `confidence` is evidence strength, not invented probability. Approval metadata is separate from evidence classification.

The following schemas define minimum columns; extend only with documented fields. PMO may create empty CSV headers and dictionaries during setup. These are templates, not factual records.

### 7.1 Operational records (`05_Quality_Control/`)

`TASK_TRACKER.csv`
```csv
assignment_id,assignment_name,slide_ids,hard_prerequisite_ids,gate_ids,owner_thread,status,required_deliverables,input_versions,submitted_version,accepted_version,acceptance_conditions,blockers,next_action,last_updated
```
`GATE_LOG.csv`
```csv
gate_id,trigger_assignment,required_review_ids,decision,status,conditions,release_assignment_ids,approved_by,approval_date,accepted_input_versions,open_issue_ids
```
`CHANGE_LOG.csv`
```csv
change_id,date,owner,record_type,record_id,old_version,old_value_or_status,new_version,new_value_or_status,reason,source_ids,affected_assignments,affected_slides,remediation_status,approval
```
`SOURCE_INVENTORY.csv`
```csv
source_id,filename_or_url,issuer,title,publication_date,source_family,classification,access_status,local_path,license_or_use_limit,notes
```

### 7.2 Consolidated evidence and decision registers (`03_Registers/`)

`CLAIM_REGISTER.csv` (mirrors specialist `CLAIMS.csv`)
```csv
claim_id,assignment_id,version,slide_ids,claim,evidence_class,inference_status,entity_id,scope,period,geography,unit,value,source_ids,source_locator,supporting_evidence,counterevidence_ids,confidence,limitations,dependent_assignments,review_status,accepted_version
```
`SOURCE_REGISTER.csv` (mirrors specialist `SOURCES.csv`)
```csv
source_id,issuer,title,source_type,primary_or_secondary,publication_date,event_date,reporting_period,access_date,url,local_path,page_or_section,origin_source_ids,access_status,license_or_use_limit,notes
```
`COMPANY_FACT_BOOK.csv` (00 baseline and approved extensions)
```csv
fact_id,entity_id,metric_or_capability,definition,value,unit,currency,period,geography,actual_forecast_or_plan,maturity_status,scope,claim_ids,source_ids,version,review_status,notes
```
`OPPORTUNITY_REGISTER.csv` (counterparties, projects and actual procurement opportunities; use linked child tables as needed)
```csv
opportunity_id,workstream,requirement_id,project_id,entity_ids,product_or_technology_ids,geography,entity_roles,actual_buyer_id,baseline_overlap,technical_fit,maturity,access_or_rights_status,timing,gate_status,decision,claim_ids,assumption_ids,unknown_reason,version
```
`ASSUMPTION_REGISTER.csv` (mirrors specialist `ASSUMPTIONS.csv`)
```csv
assumption_id,assignment_id,model_id,input_name,definition,scenario_id,value,low,high,unit,currency,period,geography,source_ids,claim_ids,input_class,rationale,unknown_reason,sensitivity,version,review_status,dependent_outputs
```
`MODEL_REGISTER.csv`
```csv
model_id,assignment_id,version,accepted_model_path,input_register_version,valuation_date,currency,forecast_period,scenario_ids,cash_flow_perimeter,baseline_id,formula_or_script_path,validation_status,reviewer,limitations
```
`DECISION_REGISTER.csv`
```csv
decision_id,assignment_id,slide_ids,decision_question,alternatives,preferred_or_conditional_action,rationale,claim_ids,model_ids,assumption_ids,strongest_counterargument,reversal_condition,required_internal_evidence,resource_or_capital_bound,gate_id,decision_status,approved_by,approval_date,version
```
`ISSUE_REGISTER.csv`
```csv
issue_id,assignment_id,affected_claim_ids,affected_assumption_ids,affected_exhibit_ids,affected_tasks,severity,issue,impact,required_evidence_or_fix,owner,disposition,status,resolution_version,reviewer
```

Maintain a shared `MODEL_DICTIONARY.md` after 00, plus entity/product/architecture/requirement/scenario/opportunity ID mapping tables as needed. Canonical IDs can be allocated by PMO when deduplicating; keep mapping from original specialist IDs. Never merge projects, buyers, entities, assets or technologies merely because names resemble one another. Keep separate scenario labels from alternative labels (S0/S1/S2, M0/M1/M2/M3), so market conditions are consistent across feasible alternatives. Source ID can point to an original document with multiple claim-specific page locators. Avoid storing confidential full documents in register rows.

## 8. Independent red team and final production

Launch D2 as a fresh primary thread, with D1's provisional investment memo and slide hypotheses, all relevant original sources, models and accepted registers. It must not be restricted to the same agents' conclusions. Independently reconstruct critical causal and financial logic, verify decision-critical source pages/sections, recalculate assumptions/formulas, identify contradictions, test adverse scenarios and examine alternative organizational choices. Treat evidence provenance and arithmetic correctness as separate checks. Record inaccessible data explicitly.

D2 must deliver slide-level audit, source/claim audit, model audit and independent recommendation. Severity and status drive GD2. Assign critical/material corrections to original owners and D1. For a missing internal fact, decide whether thresholds/conditional framing suffice or the affected claim/slide should be removed. D3 may not silently resolve disputes or start unrestricted new research. D3 prepares the full A–J slide production specification in `SLIDE_BLUEPRINT.md`, exportable exhibit data, approved action-title sequence, footnotes, appendix and management decision requests. D3 produces the evidence package, not the finished PowerPoint.

PMO publishes the accepted D3 package into `06_Final_Synthesis/` only after user approval. The final package should contain: `EXECUTIVE_DECISION_MEMO.md`, `SLIDE_SPECIFICATIONS.md` (all retained slide IDs and any changes), `EXHIBITS/`, model/claim/source/assumption register snapshots, `APPENDIX_BLUEPRINT.md`, `MANAGEMENT_QUESTIONS.md` and `FINAL_QA.md`. Link actual accepted underlying model files rather than duplicating inconsistent versions. Preserve unresolved limitations and changes in the final release record.

## 9. Final integrity checklist

- [ ] Every assignment ID is accounted for; each has an accepted output or explicitly authorized conditional/stop/defer disposition.
- [ ] All named gates are documented; no dependent model relies on superseded or unapproved inputs.
- [ ] Scope, research cutoff and original source access are recorded; no post-cutoff facts in base assessment.
- [ ] Corporate baseline, financial dictionary and forward-looking alternatives reconcile across A/B/C/D.
- [ ] Decision-critical claims are traced to original evidence; actuals, announcements, forecasts, assumptions and unknowns are distinct.
- [ ] Laser units/architecture, qualified supply and rights are consistent; commercial buyer/project/link IDs are deduplicated.
- [ ] Both models compare incremental FCF against status quo and next-best feasible alternative; risk, timing, taxes, costs, working capital and assumptions reconcile; overlaps removed.
- [ ] Each retained slide has one inference, a supported title, structured exhibit data, source footnotes, counterevidence, decision status and next action.
- [ ] Organizational decision is justified by validated business need, alternative ownership and realistic resource/authority conditions, not candidate preference.
- [ ] D2 findings are resolved or explicitly qualified/reframed; D3 does not invent fixes; user approves final release.

## 10. First operational action

After copying the four core files, source documents and v2 prompts into the local project, run the PMO initialization instruction in Section 2. Confirm the preflight and dependency register; authorize 00 only. After G0, release A1 and B1 in separate threads. Repeat the launch → submission → PMO review → approved handover cycle. The objective is a coherent, inspectable diligence engagement—not maximum agent throughput.
