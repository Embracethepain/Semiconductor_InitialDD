#!/usr/bin/env bash
# Run from the private repository root. The temporary directory contains synthetic data only.
set -euo pipefail
repo=$(pwd -P)
release="$repo/05_Quality_Control/Partner_Release_v005"
work=$(mktemp -d)
ln -s "${CODEX_PRIMARY_RUNTIME_NODE_MODULES:?Codex dependencies required}" "$work/node_modules"
cp "$release/build.mjs" "$work/"
python3 -B -c 'import csv,json,sys
with open("02_Research/C2/v001/EXHIBITS/E14.4_hours.csv",encoding="utf-8-sig") as src:
    json.dump(list(csv.DictReader(src)),sys.stdout)' > "$work/hours.json"
(
  cd "$work"
  "${CODEX_PRIMARY_RUNTIME_NODE:?Codex Node required}" build.mjs "$work"
  mkdir -p engine calc-home cache profile/user
  export HOME=$PWD/calc-home XDG_CACHE_HOME=$PWD/cache SAL_USE_VCLPLUGIN=svp MAX_CONCURRENCY=2
  echo '<oor:items xmlns:oor="http://openoffice.org/2001/registry"><item oor:path="/org.openoffice.Office.Calc/Formula/Load"><prop oor:name="OOXMLRecalcMode" oor:op="fuse"><value>0</value></prop></item></oor:items>' > profile/user/registrymodifications.xcu
  soffice -env:UserInstallation="file://$PWD/profile" --headless --convert-to xlsx --outdir "$PWD/engine" *.xlsx
)
python3 -B "$release/verify.py" "$work"
