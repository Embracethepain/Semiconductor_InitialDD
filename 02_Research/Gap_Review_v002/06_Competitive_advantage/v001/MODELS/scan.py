"""Offline case-insensitive US list name screen against four original snapshots.
Supply a directory containing OF1 (SDN.XML), OF2 (CONSOLIDATED.XML), US-744-4 and US-744-7 (eCFR HTML). See US_name_check.csv for URLs and snapshot hashes. Dates refer to publication or eCFR currency, not completeness. No network calls.
"""
from pathlib import Path
import re, csv, html, hashlib, sys, xml.etree.ElementTree as ET
q=r'\binno[- ]?light\b|\bzhongji\b|\bsalumanus\b|\bnomios\b|\bsurf\b|\bxu ?chuang\b|中际旭创|苏州旭创|\bquanza\b'
bases=['https://sanctionslistservice.ofac.treas.gov/api/PublicationPreview/exports/','https://www.ecfr.gov/current/title-15/subtitle-B/chapter-VII/subchapter-C/part-744/appendix-Supplement%20No.%20']
out=csv.writer(sys.stdout)
out.writerow(['source_id','url','sha256','as_at','access_utc','tested_scope','entries_xml','pattern_i','matched_tokens','match_reading','limitation'])
for p,target in [('OF1','SDN.XML'),('OF2','CONSOLIDATED.XML'),('US-744-4','4%20to%20Part%20744'),('US-744-7','7%20to%20Part%20744')]:
 raw=(Path(sys.argv[1] if len(sys.argv)>1 else '.')/p).read_bytes()
 if p.startswith('OF'):
  url=bases[0]+target
  x=ET.fromstring(raw)
  n=len(x.findall('{*}sdnEntry'))
  assert n==int(x.find('.//{*}Record_Count').text)
  asat=x.find('.//{*}Publish_Date').text
  a=' '.join(x.itertext())
  scope='All XML text including primary and alias fields'
 else:
  url=bases[1]+target
  a=html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<(style|script).*?</\1>','',raw.decode(),flags=re.S|re.I)))
  n=''
  asat=re.search(r'up to date as of (\d+/\d+/\d+)',a).group(1)
  scope='All rendered text of supplement in eCFR HTML, incl headings'
 hits=re.findall(q,' '.join(a.split()),re.I)
 out.writerow([p,url,hashlib.sha256(raw).hexdigest(),asat,'2026-12-21',scope,n,q,len(hits),'SDN UIDs 56932 SEA SURF SHIPPING LIMITED and 56934 LARA remarks. Neither identifies SURF B.V.' if p=='OF1' and len(hits)==2 and '56932' in a and 'SEA SURF SHIPPING LIMITED' in a and '56934' in a else 'Check each token manually' if hits else 'No matching token','Public names only. No fuzzy, ownership, address, bank, end-use, legal or eligibility conclusion. Recheck at transaction dates.'])
