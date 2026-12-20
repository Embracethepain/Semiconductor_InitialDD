# Convert plotted bar heights to approximate nearest five million chips
import fitz,csv
p=fitz.open("sei11.pdf")[8]
d=[s for s in p.get_drawings() if s['rect'][0]>p.rect.width*.64 and s['rect'][1]<p.rect.height*.75 and s['rect'][2]-s['rect'][0]>7]
k=1600/(d[4]['rect'].y0-d[0]['items'][-1][1].y)
with open("jp_context.csv","w") as f:
 w=csv.writer(f)
 w.writerow(['Year','EML_millions','CW_millions','HP_CW_millions','Total_millions','Scope','Method','Source','source_ids','claim_ids'])
 for yr in range(2027,2032):
  b=[q['items'][yr-2032][1].height*k for q in d[1:4]]
  w.writerow([yr,*[5*round(n/5) for n in b+[sum(b)]],"Intra-DC laser chip market, geography unspecified, all rates, power thresholds unspecified","Approximate PDF bar heights, rounded independently to 5m, no shortage inference","SEI 12 Nov 2026 p9 citing LightCounting June 2026","A3-SRC-139","A3-CLM-030"])
