"""Render this package's Markdown decision memo to a linked offline reading copy."""
from pathlib import Path
import re,html
root=Path(__file__).resolve().parent
def esc(s): return html.escape(s,quote=True)
s=(root/'REPORT.md').read_text()
sources={k:(title,url) for k,title,url in re.findall(r'^\[(\d+)\] (.*?)\s+(https?://\S+)\s*$',s,re.M)}
def marker(m):
    return '<sup>'+','.join('<a title="'+esc(sources[k][0])+'" href="#r'+k+'">'+k+'</a>' for k in re.findall(r'\d+',m.group(0)))+'</sup>'
def fmt(line):
    a=esc(line)
    a=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',a)
    a=re.sub(r'(?<!\*)\*([^*]+)\*',r'<em>\1</em>',a)
    a=re.sub(r'`([^`]+)`',r'<code>\1</code>',a)
    a=re.sub(r'\[(\d+(?:,\s*\d+)*)\]',marker,a)
    return a
style="""
*{box-sizing:border-box}html{scroll-padding-top:28px}body{margin:0 auto;color:#153247;background:white;font:17px/1.53 Arial,Helvetica,sans-serif}
header{border-top:7px solid #08786d;border-bottom:1px solid #cddce0;padding:22px max(calc((100vw - 1300px)/2),4vw);color:#00695f;font-size:12px;letter-spacing:1.55px;font-weight:bold}
header span{float:right;color:#586e77}main{max-width:1390px;padding:48px 45px 90px;display:grid;grid-template-columns:184px minmax(0,1fr);gap:52px;margin:auto}
nav{position:sticky;top:42px;align-self:start;font-size:14px}nav a{display:block;color:#26465a;padding:11px 0;border-bottom:1px solid #dae5e7}nav b{display:inline-block;width:29px;font-size:11px;color:#007367}
a{color:#006c64;text-decoration:none}a:hover{text-decoration:underline}h1{font-size:clamp(34px,4vw,47px);line-height:1.08;letter-spacing:-1.55px;margin:0 0 25px;max-width:900px}
h2{font-size:30px;line-height:1.2;letter-spacing:-.7px;padding-top:23px;border-top:2px solid #163b53;margin:53px 0 17px}h3{font-size:21px;color:#007063;margin:33px 0 10px}h4{margin:25px 0 6px;font-size:18px}
p,li{max-width:905px}p{margin:9px 0 16px}article>p:first-of-type{background:#e6f4f1;padding:20px 24px;border-left:4px solid #007366;font-size:20px;max-width:none}li{margin:10px 0}
sup{font-size:11px;vertical-align:super;line-height:0;font-weight:bold;color:#14746c}sup a{padding:3px 1px}
.scroll{overflow-x:auto;margin:18px 0 24px}table{border-collapse:collapse;font-size:15px;line-height:1.39;width:100%;min-width:690px}
th,td{text-align:left;padding:13px 10px;vertical-align:top}th{background:#11354d;color:white;font-size:13px}td{border-bottom:1px solid #dfe7ea}td:first-child{min-width:140px;font-weight:600}tr:nth-child(even){background:#f2f6f7}
td.code{font-size:14px;text-align:center;vertical-align:middle;border:1px solid white;font-weight:bold}td.A{background:#d7efe5;color:#005e4d}td.U{background:#e7edf2;color:#435461}td.X{background:#f9ddda;color:#98352c}td.C{background:#feefcb;color:#864c00}
.ref{padding:12px 8px;display:grid;grid-template-columns:37px auto;gap:4px;border-bottom:1px solid #dce5e7;font-size:14px}.ref:target{background:#fff0c8}.ref b{color:#54717c}.ref a{overflow-wrap:anywhere}code{font-size:.92em;overflow-wrap:anywhere}
article{min-width:0}footer{margin-top:42px;padding-top:11px;border-top:1px solid #abc4c6;font-size:13px;color:#536976}
@media(max-width:900px){main{display:block;padding:18px 5%}header span{float:none;display:block;margin-top:8px}nav{position:static;margin-bottom:32px;display:flex;flex-wrap:wrap;gap:4px 15px}nav a{padding:5px 0}nav b{width:21px}article>p:first-of-type{font-size:17px}h2{font-size:25px}}
@media print{body{font-size:11pt}nav{display:none}main{display:block;padding:0}header{padding:8px 0}h1{font-size:25pt}h2{font-size:18pt}h2,h3,h4{break-after:avoid}.ref,tr{break-inside:avoid}table{font-size:9pt;min-width:0}th,td{font-size:9pt;padding:5px}td:first-child{min-width:0}.scroll{overflow:visible}*{print-color-adjust:exact}}
"""
nav=''.join(f'<a href="#s{i}"><b>{i:02}</b>{t}</a>' for i,t in enumerate(['Demand','Alternatives','Buying chain','Segments','Account gates','Sources','Handover'],1))
out=['<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="referrer" content="no-referrer"><title>InnoLight • B2 decision memo</title><style>'+style+'</style><header id="top">INNOLIGHT &nbsp; / &nbsp; B2 &nbsp; / &nbsp; v001 <span>PROVISIONAL &nbsp; / &nbsp; 19 DEC 2026 &nbsp; / &nbsp; CONFIDENTIAL</span></header><main><nav><a href="#top"><b>↑</b>Decision</a>'+nav+'</nav><article>']
i=0;tab=False;ul=False;section=0
for l in s.splitlines()+['']:
    line=l.strip()
    if tab and not line.startswith('|'):
        out.append('</tbody></table></div>');tab=False
    if ul and not line.startswith('- '):
        out.append('</ul>');ul=False
    if not line:continue
    if line.startswith('|'):
        if not re.fullmatch(r'[| :\-]+',line):
            cols=[v.strip() for v in line.strip('|').split('|')]
            if not tab:
                out.append('<div class="scroll"><table><thead><tr>'+''.join('<th>'+fmt(v)+'</th>' for v in cols)+'</tr></thead><tbody>');tab=True
            else:
                out.append('<tr>'+''.join('<td'+(' class="code '+v+'"' if v in ['C','U','A','X'] else '')+'>'+fmt(v)+'</td>' for v in cols)+'</tr>')
    elif line.startswith('#'):
        lev=len(line.split()[0]);tag=''
        if lev==2:section+=1;tag=f' id="s{section}"'
        out.append(f'<h{lev}{tag}>'+fmt(line[lev:].strip())+f'</h{lev}>')
    elif re.match(r'^\[\d+\] ',line):
        k=line.split(']')[0][1:];title,url=sources[k]
        out.append(f'<div class="ref" id="r{k}"><b>{k}</b><a href="{esc(url)}" target="_blank" rel="noreferrer">{esc(title)} ↗</a></div>')
    elif line.startswith('- '):
        if not ul:out.append('<ul>');ul=True
        out.append('<li>'+fmt(line[2:])+'</li>')
    else:out.append('<p>'+fmt(line)+'</p>')
assert section==7
out.append('<footer>InnoLight &nbsp; / &nbsp; B2 v001 &nbsp; / &nbsp; Confidential working material</footer></article></main></html>')
(root/'REPORT.html').write_text('\n'.join(out),encoding='utf-8')
