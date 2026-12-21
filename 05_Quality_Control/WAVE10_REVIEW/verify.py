"""Verify the bundled, read-only C2 snapshot. Add --git at repository root for the pinned history and inputs."""
from pathlib import Path
import csv, hashlib, subprocess, zipfile, sys
from datetime import date
from math import isclose

base = "beb2ff9db43dfd2c0f3bc25ae607a232838c8558"
head = "48b55ae72f4e68cbf2ee51151b98ce50a9ebdac4"
qc = Path(__file__).resolve().parent
root = qc.parents[1]
folder = "02_Research/C2/v001/"
source = root / folder
checkgit = "--git" in sys.argv
def read(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))
def git(*args):
    return subprocess.check_output(["git", *args], cwd=root)
def sha(data):
    return hashlib.sha256(data).hexdigest()
def require(test, message):
    if not test:
        raise ValueError(message)
def blob(path):
    return git("show", head+":"+folder+path) if checkgit else (source / path).read_bytes()
def indexed(path, key):
    rows = read(path)
    table = {row[key]:row for row in rows}
    require(len(rows) == len(table), str(path))
    return table

def verify():
    import io
    records = indexed(qc/"FILE_INVENTORY.csv", "relative_path")
    require(len(records)==45, "inventory size")
    if checkgit:
        lines = git("diff","--name-status",base,head).decode().splitlines()
        require(sorted(lines)==sorted("A\t"+folder+path for path in records), "commit scope")
    else:
        require({p.relative_to(source).as_posix() for p in source.rglob("*") if p.is_file()}==set(records), "folder contents")
    files = {path:blob(path) for path in records}
    digest = "218c180ab9d99f98e959046b5278372824a4988bdcda9c280e38a7a7d4089050"
    package = "repository/C2_v001.zip"
    require(sha(files[package])==digest,"submission ZIP")
    def table(name):
        return list(csv.DictReader(io.StringIO(files[name].decode("utf-8-sig"))))
    manifest = {row["path"]:row for row in table("MANIFEST.csv")}
    require(len(table("MANIFEST.csv"))==len(manifest)==42, "manifest")
    archive = set(manifest)|{"MANIFEST.csv"}
    require(archive|{package,"README.md"}==set(records), "membership")
    with zipfile.ZipFile(io.BytesIO(files[package])) as z:
        require(z.testzip() is None and sorted(z.namelist())==sorted(folder+path for path in archive), "ZIP directory or CRC")
        for path in archive:
            require(z.read(folder+path)==files[path],path)
    for path, data in files.items():
        row=records[path]
        require((row["in_zip"]=="yes")==(path in archive) and (row["in_manifest"]=="yes")==(path in manifest),path)
        for doc in [row]+([manifest[path]] if path in manifest else []):
            require(str(len(data))==doc["bytes"] and sha(data)==doc["sha256"],path)
    print("PASS 45 files, 42 manifest entries, 43 byte-identical archive members, two outer files")
    for raw, col, checked, n in [
        ("CLAIMS","claim_id","CLAIM_SCOPE",27),("SOURCES","source_id","SOURCE_CHECKS",54),
        ("ASSUMPTIONS","assumption_id","ASSUMPTION_SCOPE",12),("DECISIONS","decision_id","PARTNER_DECISIONS",4)]:
        keys = {x[col] for x in table(raw+".csv")}
        require(len(table(raw+".csv"))==len(keys)==n and keys==set(indexed(qc/(checked+".csv"),col)),raw)
    require(len(indexed(qc/"FINDINGS.csv","finding_id"))==4, "findings")
    require({x["old_id"].split()[0] for x in table("CORRECTIONS.csv")}==set(indexed(qc/"CORRECTION_SCOPE.csv","proposal_id")), "corrections")
    print("PASS mappings for 27 claims, 54 sources, 12 assumptions, 4 recommendations and 9 corrections")
    # Independent economic and resource checks using the archived rows and calendar dates.
    hours = table("EXHIBITS/E14.4_hours.csv")
    missing = {x["line"] for x in hours if x["proposed_person_hours"]=="Unknown"}
    require(missing=={"A7-ORD-02","B7-F06","B7-F10"},"unitemized hours")
    for key, subtotal, stress in (("A",40,41),("B",24,26)):
        amounts = [x["proposed_person_hours"] for x in hours if x["file"]==key]
        require(sum(int(x) for x in amounts if x!="Unknown")==subtotal, key)
        require(subtotal+amounts.count("Unknown")==stress, key+" stress")
    flows = table("MODELS/annual.csv")
    parity = table("MODELS/parity.csv")
    require(len(flows)==112 and len(parity)==16,"schedule count")
    start = date(2026,12,19)
    for rate in (0.08,0.10,0.12,0.15):
        def df(when):
            return (1+rate)**(-((when-start).days/365))
        end = df(date(2027,12,31))
        weights = {"Loss avoided":end,"Ten days earlier":df(date(2027,12,21))-end,
                   "One year earlier":end-df(date(2028,12,31)),
                   "Equal annual cash":sum(df(date(y,12,31)) for y in range(2027,2032))}
        for label, weight in weights.items():
            def scenario(rows):
                return [x for x in rows if x["test"]==label and float(x["rate"])==rate]
            row, = scenario(parity)
            require(isclose(float(row["parity_CNYm"])*weight,1,abs_tol=1e-10),label)
            schedule = scenario(flows)
            require(len(schedule)==7,label)
            amount = 0
            for record in schedule:
                dt = date.fromisoformat(record["date"])
                pv = float(record["FCFF_CNYm"])*df(dt)
                require((dt-start).days==int(record["days"]) and isclose(pv,float(record["PV_CNYm"]),abs_tol=1e-10),label)
                amount += pv
            require(abs(amount)<1e-9, label)
    print("PASS two itemized subtotals and synthetic demand. 16 parity levels and 112 dated cash rows recomputed.")
    if checkgit:
        inputs = {x["project_path"]:x["sha256"] for x in table("INPUTS.csv")}
        released = {x["path"]:x["sha256"] for x in csv.DictReader(io.StringIO(git("show",base+":05_Quality_Control/INPUTS_C2_v001.csv").decode("utf-8-sig")))}
        require(len(inputs)==108 and len(released)==102 and released.items()<=inputs.items(),"release")
        for path,digest in inputs.items():
            require(sha(git("show",base+":"+path))==digest,path)
        extra = []
        for item in read(qc/"SOURCE_CHECKS.csv"):
            if item["type"]=="Project":
                path=item["reference"]
                require(sha(git("show",base+":"+path))==item["observed_sha256"],path)
                if path not in inputs:
                    extra.append(item["source_id"])
        require(extra==["C2-P13"],"input exception")
        print("PASS pinned branch scope, 102 released files, 6 administrative files, 34 project references. C2-P13 additional context only.")
if __name__=="__main__":
    verify()
