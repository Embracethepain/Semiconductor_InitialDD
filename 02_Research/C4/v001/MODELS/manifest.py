"""Hash the scoped inputs actually used. Do not treat file access as evidence approval."""
import pathlib,hashlib,csv
out=pathlib.Path(__file__).resolve().parents[1]
root=out.parents[2]
files={}
def add(folder,items,use):
    for i in items.split():
        name=(folder+'/'+i).strip('/')
        assert (root/name).is_file(),name
        files[name]=use
add('','AGENTS.md PROJECT_BRIEF.md SLIDE_BLUEPRINT.md RESEARCH_PLAN.md','Project instructions and scope, especially Slides 7, 12, 14 and §§3, 6, 7')
add('01_Prompts','ZJI_DD_C4_outcome_based_kpis_attribution_and_continuation_criteria.txt','Complete C4 brief')
add('00_Sources','2025_FY_Report.pdf 2026_HY1_Report.pdf','Selected disclosure pages and cross-check to CNINFO, see PUBLIC_CHECKS')
add('03_Registers','README.md DECISION_REGISTER.csv MODEL_REGISTER.csv ISSUE_REGISTER.csv CLAIM_REGISTER.csv SOURCE_REGISTER.csv SOURCE_ALIASES.csv ASSUMPTION_REGISTER.csv OPPORTUNITY_REGISTER.csv','Selected status, definitions, controls, aliases and IDs, not blanket reliance')
add('04_Financial_Models','MODEL_DICTIONARY.md GAP_REVIEW_CONTROLS.md Controls_v003/HANDOVER.md Controls_v003/A7_E7.1_decision_tests_v002.csv Controls_v003/A7_E7.2_finance_v002.csv Controls_v004/HANDOVER.md','Method, controls and replacement rules')
add('04_Financial_Models','Controls_v003/B6_v003_B7_v002.xlsx Controls_v004/C1_Thresholds_v002.xlsx','Selected formula and cache inspection by independent reviewer')
add('05_Quality_Control','PMO_STATUS.md TASK_TRACKER.csv GATE_LOG.csv Partner_Release_v003/README.md Partner_Release_v003/DECISION_EVIDENCE.csv Partner_Release_v004/README.md Partner_Release_v004/DECISION_EVIDENCE.csv Partner_Release_v004/RELIANCE.csv Partner_Release_v004/LAUNCH.md','Current reliance and release scope, selected rows')
add('05_Quality_Control','Partner_Release_v003/GB2_POPULATION.csv','All 45 parent rows')
for a in ['A6','B6','A7','B7','C1']:
    add('02_Research/'+a+'/v001','HANDOVER.md','Handover and downstream instructions within current limits')
add('02_Research/A6/v002','HANDOVER.md A6_Economics_v002.xlsx','Method, selected formula and blank-case inspection')
add('02_Research/A6/v001','REPORT.md ASSUMPTIONS.csv','Selected synthetic cases and assumptions')
add('02_Research/A6/v001/EXHIBITS','E6.1_scenarios.csv E6.1_requirements.csv E6.1_structures.csv E6.3_thresholds.csv E6.3_duration.csv E6.3_matched_terms.csv','Requirements, fixed diagnostics and arithmetic')
add('02_Research/A7/v001/EXHIBITS','E7.1_roadmap.csv E7.2_rights.csv E7.2_resources.csv E7.2_finance.csv E7.3_values.csv','Stage design and controls. T08 and F5 v002 prevail')
add('02_Research/B4b/v001','HANDOVER.md EXHIBITS/E9.5_spec.md EXHIBITS/E9.5_gates.csv','Selected gate legend and historical observations')
add('02_Research/B6/v001','ASSUMPTIONS.csv EXHIBITS/E11.1_spec.md EXHIBITS/E11.1_gates.csv EXHIBITS/E11.3_timing.csv','Scoped assumptions, all 64 judgments and timing points')
add('02_Research/B7/v001','REPORT.md EXHIBITS/E12.1_data.csv EXHIBITS/E12.2_match.csv EXHIBITS/E12.2_pilot.csv EXHIBITS/E12.2_checklist.csv EXHIBITS/E12.3_KPIs.csv EXHIBITS/E12.3_timing.csv EXHIBITS/E12.3_scale.csv','Selected design records and fixed cases, seven stages and P1–7')
add('02_Research/C1/v001/EXHIBITS','E14.1_hours.csv E14.2_data.csv E14.3_states.csv','Selected resource, organizational and joint-state fields')
with open(out/'INPUTS.csv','w',encoding='utf-8',newline='') as f:
    w=csv.writer(f);w.writerow(['project_relative_path','use','sha256','access_date','access_boundary'])
    for k,v in sorted(files.items()):w.writerow([k,v,hashlib.sha256((root/k).read_bytes()).hexdigest(),'2026-12-21','Selected record review. See SOURCES.csv for claim locators.'])
print(len(files),'project inputs. Public originals and hashes are separately indexed in REVIEW/public/PUBLIC_CHECKS.csv.')
