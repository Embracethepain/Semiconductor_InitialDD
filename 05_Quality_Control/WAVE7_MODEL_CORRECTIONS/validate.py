"""Verify the model-only revisions from the project root. With --work, also test fresh fixtures."""
import argparse
import csv
import json
import math
from datetime import date
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

if not __debug__:
    raise RuntimeError("Enable assertions")
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--work", type=Path, help="directory with tests/ and engine/ generated on scratch copies")
parser.add_argument("--models", type=Path, help="optional directory containing both v002 workbooks")
args = parser.parse_args()
root = Path("02_Research")
pairs = {
    "A": (root/"A6/v001/A6_Economics.xlsx", root/"A6/v002/A6_Economics_v002.xlsx"),
    "B": (root/"B6/v001/MODELS/B6_underwriting.xlsx", root/"B6/v002/MODELS/B6_underwriting_v002.xlsx")
}


def read(path):
    """Read only. Keep formulas and their stored results separate."""
    sheets, cells, formulas = {}, {}, {}
    with ZipFile(path) as z:
        assert z.testzip() is None
        def xml(name):
            return ET.fromstring(z.read("xl/" + name + ".xml"))
        strings = ["".join(t.text or "" for t in s.iterfind(".//{*}t")) for s in xml("sharedStrings")]
        for i, tag in enumerate(xml("workbook").findall(".//{*}sheet"), 1):
            name = tag.get("name")
            tree = sheets[name] = xml(f"worksheets/sheet{i}")
            for cell in tree.iterfind(".//{*}c"):
                addr = name + "." + cell.get("r")
                v, f, t = cell.findtext("{*}v"), cell.findtext("{*}f"), cell.get("t", "n")
                assert t != "e", (path, addr, v)
                if t == "s":
                    v = strings[int(v)]
                elif t == "inlineStr":
                    v = "".join(u.text or "" for u in cell.iterfind(".//{*}t"))
                elif t == "n" and v not in (None, ""):
                    v = float(v)
                cells[addr] = v
                if f is not None:
                    assert "#REF!" not in f and v is not None, (path, addr)
                    formulas[addr] = f
    return sheets, cells, formulas


def equal(v, expected, tolerance=1e-8):
    if isinstance(expected, (int, float)):
        return isinstance(v, (int, float)) and math.isclose(v, expected, rel_tol=1e-10, abs_tol=tolerance)
    return v == expected


def attributes(node, tag):
    return [t.attrib for t in node.iterfind(".//{*}" + tag)]


def check_model(id_, original, revised):
    old, inputs, initial = read(original)
    new, cells, f = read(revised)
    assert list(old) == list(new) and len(old) == 8
    assert inputs.keys() == cells.keys()
    assert initial.keys() == f.keys() and len(f) == {"A": 2888, "B": 1177}[id_]
    assert all(inputs[k] == cells[k] for k in f), "Default values differ"
    if id_ == "A":
        changes = {"Access.B19"} | {f"Quote.{c}{r}" for c in "BCDEFG" for r in (43, 79, 115)}
        labels = {"Decision.A3", "Access.B21", "Access.F21", "Access.A84", "Access.A85", "Quote.A3"}
        labels |= {f"Quote.H{r+i}" for r in (16, 52, 88) for i in (8, 9, 29)}
        rules = {"Access": {"B22:B34", "F22:F82"},
                 "Quote": {f"B{r+i}:G{r+j}" for r in (16, 52, 88) for i, j in ((8,9),(13,20),(22,23),(32,32))}}
        assert "MIN(B22:B34)>0," in f["Access.B19"] and "MIN(F22:F82)>=0," in f["Access.B19"]
    else:
        bases = (7, 66, 125, 184)
        changes = {f"Cash.{c}{r+i}" for c in "BCDEFGHI" for r in bases for i in (9,18,22,24,29,43,55)}
        changes |= {f"Checks.E{i}" for i in range(20, 24)}
        changes |= {f"Comparison.{c}{r}" for c in "EH" for r in range(43, 47)}
        labels = {"Decision.A2", "Cash.A4"} | {f"Cash.J{r+i}" for r in bases for i in (25,55)}
        rules = {"Cash": {f"B{r+i}:I{r+j}" for r in bases for i, j in ((14,17),(20,21),(23,23),(25,28),(39,41))}}
    assert {k for k in f if f[k] != initial[k]} == changes
    assert {k for k in inputs if k not in f and cells[k] != inputs[k]} == labels
    for s, tree in new.items():
        for tag in ("mergeCell", "pane"):
            assert attributes(old[s], tag) == attributes(tree, tag), (s, tag)
        original_dv = old[s].findall(".//{*}dataValidation")
        dv = tree.findall(".//{*}dataValidation")
        assert len(dv) == len(original_dv) + len(rules.get(s, ()))
        if s in rules:
            assert {d.get("sqref") for d in dv} == rules[s]
            for d in dv:
                op = "greaterThan" if d.get("sqref") == "B22:B34" else "greaterThanOrEqual"
                assert d.get("type") == "decimal" and d.get("operator") == op and d.findtext("{*}formula1") == "0"
                assert d.get("errorStyle") == "stop" and d.get("showErrorMessage") == "1"
        else:
            assert [(e.attrib, list(e.itertext())) for e in dv] == [(e.attrib, list(e.itertext())) for e in original_dv]
        added = len(rules.get(s, ())) + int(s == "Checks")
        assert len(attributes(tree, "cfRule")) == len(attributes(old[s], "cfRule")) + added
    print(f"{id_}6 PASS | 8 sheets | {len(f):,} unchanged default results | {len(changes)} revised formulas | "
          f"{sum(map(len, rules.values()))} new entry controls | no other input changes")
    if args.work:
        _, other, recalc = read(args.work/"engine"/revised.name)
        assert f.keys() == recalc.keys()
        for k in f:
            assert equal(other[k], cells[k]), (k, other[k], cells[k])
        print(f"{id_}6 PASS | all {len(f):,} formula outputs agree with independent Calc recalculation")
    return f


formulas = {k: check_model(k, src, args.models / dest.name if args.models else dest)
            for k, (src, dest) in pairs.items()}
if not args.work:
    raise SystemExit(0)

def factor(year):
    return 1.1 ** (-(date(year,12,31) - date(2026,12,19)).days/365)


def laser(name):
    y1, y2 = factor(2027), factor(2028)
    good = {"tie": 0, "positive": y1-.5, "restored": y1-.5, "one-yuan": y1-.5, "month-floor": y1-.5,
            "loss": -y1-.5, "signed-tax": 1.2*y1-.5, "signed-wc": 1.5*y1-.5*y2-.5}
    blocked = {"floor", "negative", "week-start", "week-end", "minus-yuan", "week-null", "month-negative",
               "month-null", "loss-flag", "tail-flag", "authority", "missing-proof"}
    assert name in good or name in blocked or name in {"sign","blank","missing-cost"} or name.startswith("reject-")
    value = good.get(name)
    result = {"Access.B19": "Hold" if name in blocked else "Complete",
              "Quote.B6": "Hold" if value is None else "Ready",
              "Quote.F8": "Unknown" if value is None else value,
              "Quote.G8": "Withheld" if value is None else value+.5 if value > 0 else "None"}
    if name in {"sign", "missing-cost"}:
        result.update({"Quote.C115": "Unknown", "Quote.C118": "Unknown"})
    return result


def commercial(name):
    y2, y3, y7 = factor(2028), factor(2029), factor(2033)
    values = {"positive": 2*y2-1, "restored": 2*y2-1, "tail": 2*y2-1-1.5*y7, "float": .58*y2-1,
              "loss": y2-1, "signed-tax": 2.2*y2-1, "signed-wc": 2.5*y2-.5*y3-1}
    route = int(name.split("-")[1]) if name.startswith("reject-") else 1
    check = name == "sign" or name.startswith("reject-")
    assert name in values or check or name in {"blank","case","excess","internal","below","missing-cost"}
    paths = [0, values.get(name, 2*y2-1), 1.6*y2-1, 1.4*y2-1]
    if name == "case":
        paths = ["Unknown"] * 4
    elif name not in values:
        paths[3 if name == "internal" else route] = "Unknown"
    comparison = paths[1]-paths[2] if name in values else "Unknown"
    result = {"Comparison.G7": comparison, "Comparison.H7": comparison}
    for i, pv in enumerate(paths):
        result[f"Comparison.E{6+i}"] = pv
        result[f"Checks.E{20+i}"] = ("Check cost" if i == route and check else
                                     "Unknown" if "Unknown" in [paths[0],pv] else "Pass")
    zero_share = "Unknown" if paths[0] == "Unknown" else "n.m."
    share = "Unknown" if paths[1] == "Unknown" else -1.5*y7 / paths[1] if name == "tail" else 0
    result.update({"Comparison.E43": zero_share, "Comparison.H43": zero_share, "Comparison.E44": share,
                   "Comparison.H44": "Unknown" if paths[0] == "Unknown" else share})
    if name == "sign":
        result.update({"Cash.D109": "Unknown", "Cash.D121": "Check cost"})
    if name in {"float","below"}:
        result["Cash.D75"] = 29 if name == "float" else 28
    return result


fixtures = {p.stem for p in (args.work/"tests").glob("*.xlsx")}
assert fixtures == {"A-"+s for s in "tie positive sign blank floor negative one-yuan month-floor".split()} | {
    "B-"+s for s in "positive sign internal blank excess tail case float below".split()}
rows = []
tested_formulas = 0
cases = sorted((args.work/"tests").glob("*.json"))
assert len({p.stem for p in cases}) == 101 and sum(p.stem.startswith("B-reject-") for p in cases) == 56
for file in cases:
    model, key = file.stem.split("-", 1)
    expected = (laser if model == "A" else commercial)(key)
    output = json.loads(file.read_text())
    external = {}
    if file.stem in fixtures:
        _, cached, original = read(file.with_suffix(".xlsx"))
        assert original == formulas[model], file
        _, external, recalced = read(args.work/"engine"/file.with_suffix(".xlsx").name)
        assert recalced.keys() == original.keys()
        for cell in original:
            assert equal(cached[cell], external[cell], 1e-7), (file.name, cell, cached[cell], external[cell])
        tested_formulas += len(original)
    for addr, target in expected.items():
        tolerance = 1e-7 if addr in ("Comparison.E44", "Comparison.H44") else 1e-8
        assert equal(output[addr], target, tolerance), (file.name, addr, output[addr], target)
        if external:
            assert equal(cached[addr], target, tolerance), (file.name, addr, cached[addr], target)
            assert equal(external[addr], target), (file.name, addr, external[addr], target)
        rows.append([file.stem, addr.replace(".", "!"), target, output[addr], external.get(addr, ""), "PASS"])

with (args.work/"REGRESSION.csv").open("w", newline="", encoding="utf-8") as out:
    table = csv.writer(out, lineterminator="\n")
    table.writerow(["Case", "Cell", "Expected", "Workbook engine", "Independent Calc if run", "Result"])
    table.writerows(rows)
print(f"PASS | {len(cases)} synthetic cases | {len(rows):,} assertions | {len(fixtures)} cases also recalculated in Calc")
print(f"PASS | {tested_formulas:,} fixture formula outputs checked against Calc | no stored formula errors")
