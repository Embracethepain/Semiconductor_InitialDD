# A3-M01   |   Reproduction and model controls

**Published defaults are conditional.** Open [A3_model.xlsx](../A3_model.xlsx) in a calculation-enabled spreadsheet application. The annual CSV set is the complete cross-product. The workbook is an interactive selection with deliberate differences in scope.

1. Use **Controls** to choose DN, REF or UP market loads independently of ENG_DN, ENG_REF or ENG_UP. Change demand in whole products. Change the DR8 EML fraction and downstream survival in Demand via Controls rows 13–14. The company DR8 mix defaults to 100% EML solely as a starting design. **Decision / Projects** always show a separate all-CW stress. **Scenarios** independently starts with all EML. These are mutually exclusive tests. Market, engineering and event controls apply to different parts of the workbook.
2. **Rates** recalculates the 81 conversions. **Global** shows selected per-point 2028 anchors plus separate approximate intra-DC chip context. **Colors** tests complete sets and the optical split. **Heatmap / Suppliers** are abbreviated views. Use EXHIBITS CSV for the full evidence and exact IDs.
3. **Coverage** uses independent amber inputs for one actually approved AR09 code and one deadline per year. Enter the released intensity separately. Scenario intensity changes never manufacture evidence. Enter survival above zero, clear a reconciled ledger in K and attach its proof ID in J below. Zero is a verified quantity. Approved stock, firm still-unreceived units, other on-time receipts and internal good units must already be disjoint. Rerun weekly for timing and separately by color. **Supply** tests one comparable merchant pool using C:H as fractions of the preceding stage. Keep all raw stages and proof. Its remainder only indicates reliance on other pools.
4. **Cash** receives independently cleared nominal group CNY million inputs for one case. Use positive cash uses in E:I, signed contribution and recoveries in D and J. Require one common evidence ID per matched year across paths. No economic credit flows automatically from **Scenarios**. **Checks** has five mechanical checks and two data-readiness indicators that remain pending on issue. A proof string is a pointer for manual review and cannot authenticate a document.

## Reproduce the complete CSV model and check the issued workbook

From the v001 directory with Python 3, run

```sh
python3 MODELS/recalculate.py
python3 MODELS/decision_data.py
python3 MODELS/verify.py
```

These standard-library scripts write the derived exhibit tables in place and verify the released defaults. Use a copy for new cases. Changing a static input does not rewrite the XLSX or PDF. The editable workbook is a separate implementation of the same selected sensitivities. The checker validates the issued defaults and reads the saved XML caches. It also checks the 51 input hashes when inside the original project checkout.

- **Static controls** include A3 ASSUMPTIONS, E3.7 capacity, E3.9 heatmap and controls, MODELS/project, routes, case_inputs, annual, scenario_map and E3.6_migration. Annual is the released E3.6_annual, routes is the E3.4 data. E3.7 observations and dates, chart_readings and the milestone timeline are evidence extracts. The project file’s source_id is an observation key resolved by source_keys.
- **Lineage** includes the released claims, assumptions, citation_paths, source_aliases and treatments. Join original IDs via source_aliases.specialist_id to the canonical source_id, then to SOURCES. Multiple IDs are pipe-separated. Original A1 pointers outside the scoped claim release are navigational. A3 evidence classes are independent. Inherited unreviewed sources cannot validate an actual order.
- **Optional plotted context** can be reproduced with PyMuPDF by placing the original A3-SRC-139 PDF as sei11.pdf in a temporary directory, running read_chart.py there and comparing jp_context.csv with E3.8_chart_readings. The script depends on the drawing order of that specific PDF. The estimates are approximate. No market forecast is interpolated.

## Optional workbook and PDF rebuild

The workbook builder uses Node and @oai/artifact-tool. Provide that package in the Node module path. In the Cloud runtime run the following from the v001 folder. Previews and the diagnostic log are scratch outputs. The builder exercises synthetic cases in memory only after saving the release workbook.

```sh
root="$PWD"
build_dir="$(mktemp -d)"
ln -s "$CODEX_PRIMARY_RUNTIME_NODE_MODULES" "$build_dir/node_modules"
cp MODELS/workbook.mjs "$build_dir/"
python3 MODELS/build_inputs.py "$build_dir/inputs.json"
(cd "$build_dir" && "$CODEX_PRIMARY_RUNTIME_NODE" workbook.mjs "$build_dir")
cp "$build_dir/A3_model.xlsx" "$root/"
python3 MODELS/brief.py
python3 MODELS/verify.py
```

The brief uses ReportLab and installed Liberation Sans. Its plot and heat map are data-driven. Narrative annotations refer to the issued defaults. Review them before issuing any revised scenario. Rebuilt workbook metadata may differ. MANIFEST.csv authenticates issued bytes only.
