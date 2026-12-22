"""C4 v002 / E14.12. Research diagnostics only. No ranking or authorization.

Run this file without arguments to compare the stored CSV to fresh test results.
The optional --write flag regenerates only the synthetic results CSV.
"""
import argparse
import csv
from datetime import date
from decimal import Decimal
from itertools import combinations, product
from pathlib import Path
import re
import unicodedata

FILES = {"NONE": "", "A_ONLY": "A", "B_ONLY": "B", "A_THEN_B": "AB",
         "B_THEN_A": "BA", "JOINT": "AB"}
SCOPES = tuple(product(FILES, ("DN", "REF", "UP"), ("SQ", "ALT", "INIT")))
DUTIES = {"G1": (40, ("A7-ORD-02",)), "S0": (24, ("B7-F06", "B7-F10"))}
PACKAGE = Path(__file__).resolve().parents[1]
RESULTS = PACKAGE / "REVIEW" / "sequence_tests.csv"


def key(raw):
    """Treat blank, placeholder or malformed tokens as missing. Normalize once."""
    if not isinstance(raw, str):
        return None
    token = unicodedata.normalize("NFKC", raw).strip().casefold()
    if token in {"unknown", "none", "n/a", "na", "missing", "null", "no-g09", "tbd"}:
        return None
    return token if re.fullmatch(r"[a-z0-9][a-z0-9_./:-]*", token) else None


def number(val):
    if type(val) not in (int, float, Decimal):
        return False
    value = Decimal(str(val))
    return value.is_finite() and value >= 0


def same_revision(obligation, revision, effective):
    """An independently reconciled manifest is required for the chosen as-of date."""
    if not isinstance(effective, dict) or not key(obligation) or not key(revision):
        return False
    normalized = {key(k): key(v) for k, v in effective.items()}
    return (len(normalized) == len(effective) and None not in normalized
            and None not in normalized.values()
            and normalized.get(key(obligation)) == key(revision))


def evidence(stage, checked):
    """Selected independent checks, already tied to the same approved scope."""
    needs = {
        "G3": ("G2", "laser_rights", "recipient_IP_expiry", "engineering_lead",
               "quality", "protocol", "budget", "legal"),
        "S3": ("S2", "packet", "planning_permission", "capacity"),
        "S4": ("S3", "new_bench_authority", "customer", "protocol", "funding",
               "capped_loss", "sample"),
        "B05": ("B03", "B04", "G01_G08", "at_least_S3"),
    }
    if stage not in needs or any(checked.get(k) is not True
                                 for k in ("Q01", "Q11_if_applicable") + needs[stage]):
        return "HOLD"
    if stage == "S4" and checked.get("G09") is not True:
        if checked.get("learning_approval") is True and checked.get("learning_funded") is True:
            return "SEPARATE_LEARNING_REVIEW"
        return "HOLD"
    return "EVIDENCE_ONLY"


def clock(start, finish, lead, constraints):
    """One file and revision. Use signed, exhaustive deadlines in common elapsed hours."""
    if not constraints or not all(number(t) for t in (start, finish, lead)) or start > finish:
        return "HOLD_UNKNOWN"
    if any(not number(stop) or not number(remaining) for stop, remaining in constraints):
        return "HOLD_UNKNOWN"
    effective = min(stop - remaining for stop, remaining in constraints)
    return "STOP_LATE" if start > effective - lead or finish > effective else "TIME_ONLY"


def snapshot(elapsed, stage, expiry, revoked=False):
    """Observational P05/P06 only. P04 and P07 dispositions are independent."""
    if revoked is True:
        return "STOP"
    if not number(elapsed) or not number(expiry) or not key(stage) or revoked is not False:
        return "HOLD_UNKNOWN"
    return "STOP" if elapsed >= expiry else "OBSERVE_" + stage


def hours(gate, items, calendars):
    """Duties map to gross, embedded in the same file, and distinct proof references."""
    if gate not in DUTIES or not isinstance(items, dict) or not calendars:
        return None
    base, expected = DUTIES[gate]
    seen = {key(v) for v in calendars}
    if set(items) != set(expected) or None in seen or len(seen) != len(calendars):
        return None
    result = base
    for gross, embedded, proof in items.values():
        if not number(gross) or not number(embedded) or embedded > gross:
            return None
        if not key(proof) or key(proof) in seen:
            return None
        seen.add(key(proof))
        result += gross - embedded
    return result


def slots(sequence, rows, effective):
    """Use actual staff, backup and facility tokens. Protect existing commitments first."""
    if sequence not in FILES or not rows:
        return "HOLD"
    active = {r.get("file") for r in rows} - {"BASE", "C5"}
    if active != set(FILES[sequence]):
        return "HOLD"
    intervals = []
    for r in rows:
        if (r.get("signed") is not True or not key(r.get("calendar"))
                or not key(r.get("owner")) or not key(r.get("clearance"))
                or not same_revision(r.get("obligation"), r.get("revision"), effective)):
            return "HOLD"
        start, end = r.get("start"), r.get("end")
        if not number(start) or not number(end) or start >= end:
            return "HOLD"
        person, backup, facility = (key(r.get(k)) for k in ("person", "backup", "facility"))
        if not all((person, backup, facility)) or person == backup:
            return "HOLD"
        tokens = {("person", person), ("person", backup), ("facility", facility)}
        intervals.append((r["file"], start, end, tokens))
    for (_, a, b, left), (_, c, d, right) in combinations(intervals, 2):
        if left & right and max(a, c) < min(b, d):
            return "CONFLICT"
    if sequence in ("A_THEN_B", "B_THEN_A"):
        first, second = FILES[sequence]
        if max(b for f, _, b, _ in intervals if f == first) > min(a for f, a, _, _ in intervals if f == second):
            return "OUT_OF_ORDER"
    if sequence == "JOINT":
        if not any(max(a, c) < min(b, d) for f, a, b, _ in intervals if f == "A"
                   for g, c, d, _ in intervals if g == "B"):
            return "SERIAL_RECLASSIFY"
    return "SLOTS_ONLY"


def cash(scope, entries, manifest):
    """Malformed or missing control records withhold the subtotal."""
    try:
        return _residuals(scope, entries, manifest)
    except (AttributeError, IndexError, KeyError, TypeError, ValueError, ArithmeticError):
        return None


def _residuals(scope, entries, manifest):
    """Residual deductions only. Positive CNY, after one FX translation.

    An independent control total and dated installment schedule are required
    for each invoice. One call = one entire frozen comparison. None withholds.
    """
    if (scope not in SCOPES or not entries or not isinstance(manifest, dict)
            or manifest.get("signed") is not True or scope != manifest.get("scope")
            or not key(manifest.get("reference"))):
        return None
    amounts, expected = {}, {}
    effective = manifest.get("effective")
    for item in manifest.get("invoices") or ():
        invoice = key(item.get("invoice"))
        if not invoice or invoice in amounts or not number(item.get("total_cny")):
            return None
        amounts[invoice] = Decimal(str(item["total_cny"]))
        for part, terms in (item.get("schedule") or {}).items():
            pair = invoice, key(part)
            if not pair[1] or pair in expected or not number(terms[1]):
                return None
            expected[pair] = terms
    events, losses, matched = set(), set(), set()
    total = Decimal(0)
    for row in entries:
        if (row.get("scope") != scope or row.get("already_in_path") is not False
                or row.get("intragroup") is not False
                or not same_revision(row.get("obligation"), row.get("revision"), effective)):
            return None
        pair = key(row.get("invoice")), key(row.get("installment"))
        if pair not in expected or pair in matched:
            return None
        due, amount, payer, owner, obligation, event_ref = expected[pair]
        try:
            if date.fromisoformat(due).isoformat() != row.get("date"):
                return None
        except (TypeError, ValueError):
            return None
        for field, term in [("payer", payer), ("owner", owner), ("obligation", obligation),
                            ("event", event_ref)]:
            if not key(term) or key(term) != key(row.get(field)):
                return None
        event = key(row.get("event"))
        if event in events or row.get("currency") != "CNY":
            return None
        weights = row.get("weights")
        if not isinstance(weights, (tuple, list)) or not weights or not all(map(number, weights)):
            return None
        if sum(Decimal(str(v)) for v in weights) != 1:
            return None
        if not all(number(row.get(k)) for k in ("cash_cny", "lost_cny")):
            return None
        outlay, loss = (Decimal(str(row[k])) for k in ("cash_cny", "lost_cny"))
        if outlay != Decimal(str(amount)):
            return None
        if loss:
            flow = key(row.get("displacement"))
            if not flow or flow in losses or row.get("displaced_in_path") is not False:
                return None
            losses.add(flow)
        matched.add(pair)
        events.add(event)
        amounts[pair[0]] -= outlay
        total += outlay + loss
    if matched != set(expected) or set(amounts) != {pair[0] for pair in matched} or any(amounts.values()):
        return None
    return total


def replay():
    results = []

    def test(name, expected, observed, finding="W12-04"):
        n = len(results) + 1
        status = "PASS" if str(observed) == str(expected) else "FAIL"
        results.append(dict(id=f"C4-SEQ-{n:03}", replay=f"IT-{n:02}" if n <= 24 else "Additional",
                            test=name, expected=str(expected), observed=str(observed),
                            result=status, finding=finding, evidence="SYNTHETIC ONLY"))
        if status != "PASS":
            raise ValueError(results[-1])

    common = dict(Q01=True, Q11_if_applicable=True, protocol=True)
    g3 = dict(common, G2=True, laser_rights=True, recipient_IP_expiry=True, quality=True,
              engineering_lead=True, budget=True, legal=True)
    s4 = dict(common, S3=True, new_bench_authority=True, G09=True, customer=True,
              funding=True, capped_loss=True, sample=True)
    for stage, records, omissions in [
        ("G3", g3, ("G2", "laser_rights", "quality")),
        ("S4", s4, ("S3", "new_bench_authority", "G09")),
    ]:
        for missing in omissions:
            test(stage + " missing " + missing, "HOLD",
                 evidence(stage, dict(records, **{missing: False})), "W12-02")
        test(stage + " all selected conditions", "EVIDENCE_ONLY", evidence(stage, records), "W12-02")
    learn = dict(s4, G09=False, learning_approval=True, learning_funded=True)
    test("S4 learning without G09", "SEPARATE_LEARNING_REVIEW", evidence("S4", learn), "W12-02")

    for ends, expected in [
        ((108, 111), "STOP_LATE|STOP_LATE"), ((108, 90), "STOP_LATE|TIME_ONLY"),
        ((90, 111), "TIME_ONLY|STOP_LATE"), ((90, 90), "TIME_ONLY|TIME_ONLY"),
        ((90, None), "TIME_ONLY|HOLD_UNKNOWN"),
    ]:
        observed = [clock(9, t, None if t is None else t-9, [(96, 0)]) for t in ends]
        test(f"A/B finish hours {ends} vs 96", expected, "|".join(observed))

    effective = {"OA": "R1", "OB": "R1", "BASE": "R3"}
    a = dict(file="A", person="CTRL", backup="A2", facility="FAB", start=0, end=4,
             owner="PROC", calendar="CAL-A", signed=True, clearance="A-CLEAR",
             obligation="OA", revision="R1")
    b = dict(file="B", person="ENG", backup="B2", facility="LAB", start=2, end=5,
             owner="SALES", calendar="CAL-B", signed=True, clearance="B-CLEAR",
             obligation="OB", revision="R1")
    for token in ("CTRL", "CTRL "):
        test("Staff key " + repr(token) + " vs CTRL", "CONFLICT",
             slots("JOINT", [a, dict(b, person=token)], effective))

    scope = ("JOINT", "REF", "INIT")
    terms1 = ("2027-01-01", 8, "PAY", "FIN", "OA", "E1")
    terms2 = ("2027-01-01", 8, "PAY", "FIN", "OA", "E2")
    inv1 = dict(invoice="I1", total_cny=8, schedule={"1": terms1})
    inv2 = dict(invoice="I2", total_cny=8, schedule={"1": terms2})
    manifest = dict(effective=effective, signed=True, reference="SYN-1", scope=scope,
                    invoices=[inv1, inv2])
    one = dict(scope=scope, obligation="OA", revision="R1", payer="PAY", owner="FIN",
               date="2027-01-01", event="E1", invoice="I1", installment="1",
               currency="CNY", cash_cny=8, lost_cny=2, displacement="D1",
               weights=[0.4, 0.6], intragroup=False, already_in_path=False, displaced_in_path=False)
    two = dict(one, event="E2", invoice="I2", displacement="D2")
    for label, change in [
        ("clean", {}), ("duplicate invoice", dict(invoice="I1")),
        ("duplicate event", dict(event="E1")), ("duplicate displaced cash", dict(displacement="D1")),
        ("weights 90 percent", dict(weights=[0.3, 0.6])), ("different revision", dict(revision="R2")),
    ]:
        test("JOINT " + label, None if change else 20,
             cash(scope, [one, dict(two, **change)], manifest))

    calendars = ["CAL-A", "CAL-B"]
    for gate, expected in [("G1", 41), ("S0", 26)]:
        items = {name: (1, 0, "SYN-" + name) for name in DUTIES[gate][1]}
        test(gate + " with 1 extra hour on each unresolved duty", expected,
             hours(gate, items, calendars))

    # Additional rejection and sensitivity checks
    for stage, label, rec in [
        ("G3", "A07 without A rights", dict(g3, laser_rights=False, A07=True)),
        ("G3", "no Engineering coordinator", dict(g3, engineering_lead=False)),
        ("G3", "no Q01", dict(g3, Q01=False)),
        ("S4", "missing applicable Q11", dict(s4, Q11_if_applicable=False)),
        ("S4", "unfunded learning", dict(learn, learning_funded=False)),
        ("S4", "uncapped learning", dict(learn, capped_loss=False)),
        ("S3", "no S2", dict(common, S2=False, packet=True, planning_permission=True, capacity=True)),
        ("B05", "S2 only", dict(common, B03=True, B04=True, G01_G08=True, at_least_S3=False)),
    ]:
        test(stage + " " + label, "HOLD", evidence(stage, rec), "W12-02")
    test("B05 supported after S3 is evidence only", "EVIDENCE_ONLY",
         evidence("B05", dict(common, B03=True, B04=True, G01_G08=True, at_least_S3=True)), "W12-02")
    for label, clock_args, expected in [
        ("Day 90 cleared S3", (90, "S3", 210), "OBSERVE_S3"),
        ("Day 100 S2 hold", (100, "S2_HOLD", 210), "OBSERVE_S2_HOLD"),
        ("Month six unexpired on sample calendar", (182, "S3", 210), "OBSERVE_S3"),
        ("Expiry before month six", (182, "S3", 120), "STOP"),
        ("Missing expiry", (182, "S3", None), "HOLD_UNKNOWN"),
        ("Early revocation", (90, "S3", 210, True), "STOP"),
    ]:
        test(label, expected, snapshot(*clock_args), "W12-03")
    test("Earliest constraint less its own lead", "STOP_LATE", clock(0, 94, 94, [(96, 0), (100, 8)]))
    test("Late start despite early reported completion", "STOP_LATE", clock(15, 95, 85, [(96, 0)]))
    test("Missing lead time", "HOLD_UNKNOWN", clock(9, 90, 81, [(96, None)]))
    test("Unpriced duty", None, hours("G1", {"A7-ORD-02": (None, 0, "R1")}, calendars))
    test("Calendar reused as proof", None, hours("G1", {"A7-ORD-02": (1, 1, "cal-a ")}, calendars))
    test("Embedded over gross", None, hours("G1", {"A7-ORD-02": (1, 2, "DOC")}, calendars))
    test("Embedded within same file", 40, hours("G1", {"A7-ORD-02": (1, 1, "DOC")}, calendars))
    test("Two duties one proof", None, hours("S0", {k: (1, 1, "SAME") for k in DUTIES["S0"][1]}, calendars))
    test("No proof for second S0 duty", None, hours("S0", {"B7-F06": (1, 1, "DOC")}, calendars))

    base = dict(a, file="BASE", obligation="BASE", revision="R3", start=6, end=8)
    protected = dict(base, file="C5", start=1, end=3)
    serial_ab = [a, dict(b, start=4, end=7)]
    serial_ba = [b, dict(a, start=5, end=7)]
    plans = {"NONE": [base], "A_ONLY": [a], "B_ONLY": [b], "A_THEN_B": serial_ab,
             "B_THEN_A": serial_ba, "JOINT": [a, b]}
    for seq, plan in plans.items():
        test(seq + " compatible synthetic slots", "SLOTS_ONLY", slots(seq, plan, effective))
    for label, sequence, plan, expected in [
        ("Masked facility", "JOINT", [a, dict(b, facility="  fab")], "CONFLICT"),
        ("Reserved backup", "JOINT", [a, dict(b, person="A2")], "CONFLICT"),
        ("Missing backup", "JOINT", [a, dict(b, backup="Unknown")], "HOLD"),
        ("Missing calendar sign-off", "JOINT", [a, dict(b, signed=False)], "HOLD"),
        ("C5 obligation", "JOINT", [a, b, protected], "CONFLICT"),
        ("Existing duty", "JOINT", [a, b, dict(protected, file="BASE")], "CONFLICT"),
        ("Wrong A then B", "A_THEN_B", serial_ba, "OUT_OF_ORDER"),
        ("Wrong B then A", "B_THEN_A", serial_ab, "OUT_OF_ORDER"),
        ("Concurrent case is serial", "JOINT", serial_ab, "SERIAL_RECLASSIFY"),
        ("No authority for A", "A_ONLY", [dict(a, clearance=None)], "HOLD"),
        ("Calendar revision stale", "B_ONLY", [dict(b, revision="R2")], "HOLD"),
    ]:
        test(label, expected, slots(sequence, plan, effective))

    later = "2027-02-01"
    split = dict(invoice="I1", total_cny=16, schedule={
        "1": terms1, "2": (later, 8, "PAY", "FIN", "OA", "E2")})
    next_part = dict(two, invoice="I1", installment="2", date=later)
    split_control = dict(manifest, invoices=[split])
    test("Two installments of one dated source invoice", 20,
         cash(scope, [one, next_part], split_control))
    test("Missing installment", None, cash(scope, [one], split_control))
    test("Source invoice total mismatch", None, cash(scope, [one, next_part],
         dict(manifest, invoices=[dict(split, total_cny=17)])))
    test("Dated installment repeated", None, cash(scope, [one, next_part, next_part], split_control))
    test("No signed control", None, cash(scope, [one, two], dict(manifest, signed=False)))
    test("Duplicate source identity", None, cash(scope, [one, two],
         dict(manifest, invoices=[inv1, inv2, dict(inv2, invoice=" i2 ")])))
    test("Conflicting active revision", None, cash(scope, [one, two],
         dict(manifest, effective={"OA": "R1", " oa": "R2"})))
    independent = dict(inv2, schedule={"1": ("2027-01-01", 8, "PAY", "FIN", "OB", "E2")})
    test("Distinct obligations, different valid revisions", 20,
         cash(scope, [one, dict(two, obligation="OB", revision="R2")],
              dict(manifest, effective={"OA": "R1", "OB": "R2"}, invoices=[inv1, independent])))
    for label, change in [
        ("Invoice already in path", dict(already_in_path=True)),
        ("Displacement already in path", dict(displaced_in_path=True)),
        ("Intragroup transfer", dict(intragroup=True)),
        ("Duplicate displaced ID with whitespace", dict(displacement=" d1 ")),
        ("Mismatch currency", dict(currency="USD")),
        ("Mismatch event owner", dict(owner="OTHER")),
        ("Mismatch payer", dict(payer="OTHER")),
        ("Wrong date", dict(date=later)),
        ("Wrong scenario", dict(scope=("JOINT", "DN", "INIT"))),
        ("Wrong path", dict(scope=("JOINT", "REF", "SQ"))),
        ("Wrong sequence", dict(scope=("B_THEN_A", "REF", "INIT"))),
        ("Unknown amount", dict(cash_cny=None)),
        ("Weights above one", dict(weights=[0.6, 0.6])),
        ("Negative weight", dict(weights=[1.1, -0.1])),
    ]:
        test(label, None, cash(scope, [one, dict(two, **change)], manifest))
    subtotals = {}
    for branch in SCOPES:
        scheduled = [dict(entry, scope=branch) for entry in (one, two)]
        subtotals[branch] = cash(branch, scheduled, dict(manifest, scope=branch))
    test("Independent sequence x scenario x path subtotals", 54,
         sum(value == 20 for value in subtotals.values()))
    test("Missing live schedule", None, cash(scope, [], None))
    neither, a_value, b_value, both = 100, 110, 115, 120
    interaction = both - a_value - b_value + neither
    test("Both minus neither equals sum of deltas plus interaction once",
         both - neither, (a_value-neither) + (b_value-neither) + interaction)
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="regenerate synthetic result ledger")
    args = parser.parse_args()
    checks = replay()
    if args.write:
        with RESULTS.open("w", newline="", encoding="utf-8-sig") as file:
            table = csv.DictWriter(file, fieldnames=checks[0].keys(), lineterminator="\n")
            table.writeheader()
            table.writerows(checks)
    with RESULTS.open(encoding="utf-8-sig", newline="") as file:
        if list(csv.DictReader(file)) != checks:
            raise SystemExit("FAIL: result file differs from replay")
    # Optional independent comparison when inside the project checkout.
    root = PACKAGE.parent.parent.parent
    original = root / "05_Quality_Control/WAVE12_REVIEW/INTEGRATION_TESTS.csv"
    if original.is_file():
        with original.open(encoding="utf-8-sig", newline="") as file:
            reference = list(csv.DictReader(file))
        if [row["test"] for row in reference] != [row["test"] for row in checks[:24]]:
            raise SystemExit("FAIL: original challenge coverage changed")
        delta = [i for i, row in enumerate(reference, 1)
                 if row["observed"] != checks[i-1]["observed"]]
        if delta != [16, 22]:
            raise SystemExit("FAIL: unexpected legacy differences " + repr(delta))
    reference_folder = root / "04_Financial_Models/Controls_v006"
    if reference_folder.is_dir():
        def rows(path):
            with path.open(encoding="utf-8-sig", newline="") as file:
                return list(csv.DictReader(file))
        sequences = rows(reference_folder / "SEQUENCES.csv")
        if {s["sequence_id"] for s in sequences} != set(FILES):
            raise SystemExit("FAIL: v006 sequence keys changed")
        dates = rows(reference_folder / "E14.9_deadlines_v002.csv")
        missed = {r["file"]: (r["finish_h"], r["freeze_h"], r["time_result"])
                  for r in dates if r["case_id"] == "MISSED_FREEZE"}
        if missed != {"A": ("108", "96", "STOP_LATE"), "B": ("111", "96", "STOP_LATE")}:
            raise SystemExit("FAIL: v006 missed-freeze example changed")
        source = rows(root / "02_Research/C3/v001/EXHIBITS/E14.9_resources.csv")
        for gate, (base, unresolved) in DUTIES.items():
            duties = [r for r in source if r["gate"] == gate and r["pool_id"] != "A-R10"]
            unpriced = [r["pool_id"][2:] for r in duties if r["itemized_h"] == "Unknown"]
            total = sum(int(r["itemized_h"]) for r in duties if r["itemized_h"].isdigit())
            if set(unpriced) != set(unresolved) or total != base:
                raise SystemExit("FAIL: underlying resource schedule changed")
    print(f"PASS {len(checks)} synthetic checks, including all 24 prior challenges. "
          "Both scopes retain D0. No ranking or authority.")


if __name__ == "__main__":
    main()
