# Reproduce the Wave 8 checks

Use a full checkout from the project root and Python 3.11 or later with assertions enabled. Keep the archived submissions unchanged. The checks record the intake status at `6a0e1b8`. A later formal release or changed tracker requires a new review record.

1. Run `python3 -B 05_Quality_Control/WAVE7_MODEL_CORRECTIONS/validate.py` for the upstream formula and default checks.
2. Run `python3 -B 05_Quality_Control/WAVE8_REVIEW/check_review.py --history`. Omit the history option in a shallow checkout. This verifies both packages, stored results, timing and cash tables, scope and pending decisions. The default run compares the archived timing table without writing. Use `--write` only when intentionally regenerating it.
3. For a fresh transfer replay, use Node with `@oai/artifact-tool`, LibreOffice Calc and the commands below. The only copied scripts are the PMO validator fixtures and transfer tests. The code creates isolated test workbooks. Do not copy those fixtures into the live model folders.

```bash
set -eu
repo="$PWD"
qc="$repo/05_Quality_Control"
work=$(mktemp -d)
cd "$work"
mkdir models engine profile
ln -s "${CODEX_PRIMARY_RUNTIME_NODE_MODULES:-$repo/node_modules}" node_modules
cp "$qc/WAVE7_MODEL_CORRECTIONS/repair.mjs" "$qc/WAVE8_REVIEW/bridge.mjs" .
cp "$repo"/02_Research/A6/v002/*.xlsx "$repo"/02_Research/B6/v002/MODELS/*.xlsx models/
cp "$repo"/02_Research/A7/v001/A7_Gates.xlsx "$repo"/02_Research/B7/v001/MODELS/B7_decision.xlsx .
"${CODEX_PRIMARY_RUNTIME_NODE:-node}" repair.mjs "$repo" "$work/models" test > cases.log
"${CODEX_PRIMARY_RUNTIME_NODE:-node}" bridge.mjs "$repo"
mkdir -p profile/user
echo '<oor:items xmlns:oor="http://openoffice.org/2001/registry"><item oor:path="/org.openoffice.Office.Calc/Formula/Load"><prop oor:name="OOXMLRecalcMode" oor:op="fuse"><value>0</value></prop></item></oor:items>' > profile/user/registrymodifications.xcu
profile=$(python3 -c 'from pathlib import Path; print(Path("profile").resolve().as_uri())')
soffice -env:UserInstallation="$profile" --headless --convert-to xlsx --outdir "$work/engine" A7_Gates.xlsx B7_decision.xlsx
cd "$repo"
python3 -B "$qc/WAVE8_REVIEW/check_review.py" --work "$work" --history
```

The timing, volume and value calculations are derived independently in Python. Absolute tolerance is 10⁻⁷ or relative tolerance 10⁻¹⁰ for numeric schedules. The transfer script compares PV within CNY 0.001 and decisions exactly. The archived and replayed transfer rows use the same runtime and formatting. The 1% factor is a hypothetical scaling choice for a bounded test. No signed order record is imported. A status of PASS on a misuse case means the stated behavior was reproduced.

The [source record](SOURCE_CROSSWALK.csv) distinguishes PMO spot checks from inherited or partial evidence. Source reading, exhibit judgment and authority are outside the automated tests. No copies of public web pages, restricted records or private file locations are needed for the review package.
