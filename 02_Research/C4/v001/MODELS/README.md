# C4-M01 · Reconciliation workbook v001

**Diagnostic only.** Use a clean copy per signed case, revision and scenario. The official A6, B6/B7 and C1 diagnostics in the model register retain priority. The delivered workbook has no operational input, approved target or forecast.

1. Begin on Review. The only counted company-related records are screens from the research file. Blue cells in Case, Cash and Laser accept evidence-backed inputs. Preserve unknowns. Keep signed proof of zeros and source IDs separately. Numbers in CNY m multiply by 1,000,000 to convert to CNY.
2. On Case, enter the frozen scope, DN/REF/UP/FAIL, A/B, independently chosen alternative, evidence IDs, nominal rate and local tests. Verify the common case externally. Summary lows are after the applicable floor for each payer and currency, converted to CNY m after individual checks. Test like-for-like gross and loss limits before consolidation. Never combine one payer's floor with another payer's available balance.
3. On Cash, B is entry and C through I are year ends 2027–33. Enter actual net sales and eligible costs on the relevant path with tax and operating working capital adjustments. Where cash is prospective, identify the whole schedule as prospective. Enter positive costs, signed taxes, change in operating working capital, net recoveries and separately evidenced savings outside costs. Include failure, tail and displacement. Integrated operating costs must tie to EBIT plus D&A. Keep payroll and lost contribution separate. Cells B60 and C60 show the net discounted differences. Unknown numbers can leave intermediate calculations blank. Complete every date including documented extension zeros to enable both comparisons.
4. Only use that grid for its specified dates. A stub, material interim flow, later payment or refund requires an independently checked dated extension. The tail fraction is signed and undefined at zero total. The arithmetic screen uses full-path PV and summary funding checks only. At a later decision, rebuild remaining dated cash independently and retain the original case. The Case and Cash sheets do not estimate causal rights, authenticate signatures, prove input freshness, choose between competing routes or certify the floor or approved materiality. Do not mix hypothetical dates with realized balances.
5. On Laser, test one allocated homogeneous bin and week. The common requirements, pieces per module and customer ceiling come from SQ inputs. Enter path-specific eligible low and high cover, on-time good pieces, remaining capacity and accepted units for each path. The unit savings memo uses paired common paid pieces and CNY per piece. Check integer pieces, compatibility, cohort price and causal allocation upstream. It is intentionally independent of Cash. A numerical cash result cannot override a failed physical test. For B use the 45-row frozen population, E14.12_funnel, B6/B7 and the full approval record.
6. Keep the 8%, 10%, 12% and 15% sensitivity grid isolated. C4-M01 has no preselected live scenario or return requirement. The workbook calculates the operating layer only. Investor economics and parent distributions require separate schedules.

## Reproduction

From the project checkout with the preserved directory structure run Python 3 on `MODELS/reconcile.py` and `REVIEW/controls/check.py`. The first regenerates baseline, gate, pool, timing and annual test CSVs for C4 only. The second uses openpyxl for read-only inspection. No program writes to the original input directories.

For the workbook and slides, copy `workbook.mjs` and `slides.mjs` to an empty private build directory with a node_modules link to the supplied Codex runtime. Set BASE to the absolute C4 v001 directory. Use the supplied CODEX_PRIMARY_RUNTIME_NODE, CODEX_PRIMARY_RUNTIME_PYTHON and CODEX_PRIMARY_RUNTIME_NODE_MODULES environment. Run the following in the build directory.

```bash
export RUNTIME_NODE="$CODEX_PRIMARY_RUNTIME_NODE"
export RUNTIME_NODE_MODULES="$CODEX_PRIMARY_RUNTIME_NODE_MODULES"
export RUNTIME_BIN_DIR="$CODEX_PRIMARY_RUNTIME/dependencies/bin/override"
export RUNTIME_PYTHON="$CODEX_PRIMARY_RUNTIME_PYTHON"
"$RUNTIME_NODE" workbook.mjs "$BASE"
"$RUNTIME_NODE" slides.mjs "$BASE" v001
mkdir -p test calc
cd test
"$RUNTIME_NODE" ../workbook.mjs "$BASE" unused test
soffice -env:UserInstallation=file://"$PWD"/lo --headless --convert-to xlsx --outdir ../calc *.xlsx ../C4_measurement.xlsx
cd ..
"$RUNTIME_PYTHON" "$BASE/MODELS/verify.py" calc
```

The optional slide build requires the installed presentation finalizer at the path in slides.mjs. Export the resulting PPTX to PDF through LibreOffice Impress. Synthetic test copies are build artifacts only. Never transfer their inputs to a decision file. [Workbook results](../REVIEW/workbook_tests.csv) and [independent control review](../REVIEW/controls/README.md) give the expected outcomes. Verification uses LibreOffice and the supplied artifact runtime. Native Excel and PowerPoint were not run.
