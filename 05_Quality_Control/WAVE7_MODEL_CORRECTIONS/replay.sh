#!/usr/bin/env bash
# Run from a full checkout. Write only to a fresh temporary directory.
set -euo pipefail
qc=$(cd "$(dirname "$0")" && pwd -P)
repo=$(cd "$qc/../.." && pwd -P)
work=$(mktemp -d)
echo "Temporary outputs $work"
runtime=${CODEX_PRIMARY_RUNTIME_NODE:-node}
modules=${CODEX_PRIMARY_RUNTIME_NODE_MODULES:-$repo/node_modules}
if [[ ! -d "$modules/@oai/artifact-tool" ]]; then
    echo "Point CODEX_PRIMARY_RUNTIME_NODE_MODULES to the directory containing @oai/artifact-tool." >&2
    exit 1
fi
cd "$work"
ln -s "$modules" node_modules
cp "$qc/repair.mjs" .
mkdir models engine calc-home cache
if [[ ${1:-} == --rebuild ]]; then
    "$runtime" repair.mjs "$repo" "$work/models" build
else
    cp "$repo/02_Research/A6/v002/A6_Economics_v002.xlsx" models/
    cp "$repo/02_Research/B6/v002/MODELS/B6_underwriting_v002.xlsx" models/
fi
"$runtime" repair.mjs "$repo" "$work/models" test > cases.log
# Force recalculation on loading OOXML. Leave the user's default profile unchanged.
export HOME="$work/calc-home" XDG_CACHE_HOME="$work/cache" SAL_USE_VCLPLUGIN=svp MAX_CONCURRENCY=2
mkdir -p profile/user
echo '<oor:items xmlns:oor="http://openoffice.org/2001/registry"><item oor:path="/org.openoffice.Office.Calc/Formula/Load"><prop oor:name="OOXMLRecalcMode" oor:op="fuse"><value>0</value></prop></item></oor:items>' > profile/user/registrymodifications.xcu
profile=$(python3 -B -c 'from pathlib import Path; print(Path("profile").resolve().as_uri())')
soffice -env:UserInstallation="$profile" --headless --convert-to xlsx --outdir "$work/engine" models/*.xlsx tests/*.xlsx
cd "$repo"
python3 -B "$qc/validate.py" --work "$work" --models "$work/models"
echo "Read $work/REGRESSION.csv for the cell checks."
