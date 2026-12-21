#!/usr/bin/env bash
# From the project root. Temporary case copies only.
set -euo pipefail
export REPO=$(pwd -P)
qc="$REPO/05_Quality_Control/Partner_Release_v003"
models="$REPO/04_Financial_Models/Controls_v003"
runtime=${CODEX_PRIMARY_RUNTIME_NODE:-node}
modules=${CODEX_PRIMARY_RUNTIME_NODE_MODULES:-$REPO/node_modules}
test -d "$modules/@oai/artifact-tool"
work=$(mktemp -d)
echo "Temporary outputs $work"
export OUTPUT="$work/models"
cd "$work"
ln -s "$modules" node_modules
cp "$qc/build.mjs" .
mkdir models
cp "$models"/{B1_E8.1_OSNR_v002.csv,B4b_v002.py,structural.csv} models/
if [[ ${1:-} == --rebuild ]]; then
    "$runtime" build.mjs build upstream > build.log
else
    cp "$models"/*.xlsx models/
fi
"$runtime" build.mjs replay buyers > cases.log
set -eu
mkdir -p engine calc-home cache profile/user
export HOME=$PWD/calc-home XDG_CACHE_HOME=$PWD/cache SAL_USE_VCLPLUGIN=svp MAX_CONCURRENCY=2
echo '<oor:items xmlns:oor="http://openoffice.org/2001/registry"><item oor:path="/org.openoffice.Office.Calc/Formula/Load"><prop oor:name="OOXMLRecalcMode" oor:op="fuse"><value>0</value></prop></item></oor:items>' > profile/user/registrymodifications.xcu
soffice -env:UserInstallation="file://$PWD/profile" --headless --convert-to xlsx --outdir "$PWD/engine" models/*.xlsx cases3/{valid,mismatch,doubleFee,buyerValid,demand}.xlsx
cd "$REPO"
python3 -B "$qc/verify.py" "$work"
