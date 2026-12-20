"""Check Git's index, including nested archives, before committing. Never print matched contents."""
from pathlib import Path, PurePosixPath
import csv, hashlib, io, re, subprocess, sys, zipfile

root = Path(__file__).resolve().parents[1]
def git(*args):
    return subprocess.check_output(['git', *args], cwd=root)

files = [p.decode() for p in git('ls-files', '-z').split(b'\0') if p]
if not files or git('ls-files', '-u'):
    sys.exit('HOLD: empty or unresolved index')
manifest = list(csv.DictReader(io.StringIO(git('show', ':05_Quality_Control/INPUT_MANIFEST.csv').decode('utf-8-sig'))))
sources = {r['path']:r['sha256'] for r in manifest if r['kind']=='Source'}
allowed = {r['path'] for r in manifest if r['id'] in {f'INV-{n:03d}' for n in range(1,7)}}
if len(allowed)!=6:sys.exit('HOLD: verify the six source filings')
offline = set(sources.values()) - {sources[k] for k in allowed}
markers = {'00_Sources/Restricted/.gitkeep','00_Sources/Public_Research/.gitkeep'}
blocked = re.compile(rb'(?i)https?://[^\s"<>]*(?:sharepoint\.com|chatgpt\.com/space/|onedrive\.live\.com|drive\.google\.com|dropbox\.com|/personal/)|file:/{3}|https?://[^/\s<>"]+:[^/\s<>"]+@|-----BEGIN (?:RSA |OPENSSH |EC )?PRIVATE KEY-----|github_pat_[A-Za-z0-9_]{25,}|gh[pousr]_[A-Za-z0-9]{30,}|AKIA[A-Z0-9]{16}')
failures=[]
def scan(path, b, depth=0):
    if hashlib.sha256(b).hexdigest() in offline:
        failures.append((path,'excluded source'))
    name=PurePosixPath(path.split('!')[-1])
    if name.is_absolute() or '..' in name.parts or set(name.parts)&{'.git','.backups','.agents','.codex','.hyperresearch','.private','Restricted'} or name.name.startswith('.env') or name.suffix.lower() in {'.key','.pem','.pfx','.p12'}:
        failures.append((path,'private or invalid path'))
    if blocked.search(b) or (b'\x00' in b and blocked.search(b.replace(b'\x00',b''))):
        failures.append((path,'possible private URL or credential'))
    if b.startswith(b'PK\x03\x04') or name.suffix.lower() in ('.xlsx','.pptx','.docx','.zip'):
        if depth>=3:
            failures.append((path,'too many nested archives'))
            return
        with zipfile.ZipFile(io.BytesIO(b)) as archive:
            if sum(e.file_size for e in archive.infolist())>128*1024*1024:
                failures.append((path,'review large archive separately'))
                return
            for entry in archive.infolist():
                if entry.flag_bits & 1:
                    failures.append((path,'cannot check encrypted content'))
                    continue
                scan(path+'!'+entry.filename,archive.read(entry),depth+1)
for p in files:
    b=git('show',':'+p)
    if p in markers and b==b'':continue
    if p.startswith('00_Sources/') and (p not in allowed or hashlib.sha256(b).hexdigest()!=sources[p]):
        failures.append((p,'unreviewed source'))
    if p.startswith('02_Research/00/v001/') and not p.startswith('02_Research/00/v001/repository/'):
        failures.append((p,'original private submission'))
    scan(p,b)
if failures:
    for path,reason in failures:print('HOLD',path,reason)
    sys.exit(1)
print(f'PASS   {len(files)} indexed files screened for restricted paths, offline originals and common private links or credentials')
