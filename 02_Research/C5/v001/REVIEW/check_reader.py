"""Exercise the local reader in Chromium with network requests blocked."""
from playwright.sync_api import sync_playwright
from pathlib import Path
import os,shutil,csv,io
os.chdir(Path(__file__).resolve().parents[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=shutil.which("chromium"),headless=True)
 page=b.new_page(viewport={'width':1250,'height':940})
 page.route("https://**",lambda route:route.abort())
 errors=[]
 page.on('pageerror',lambda e: errors.append(str(e)))
 page.set_content(Path('C5_review.html').read_text(encoding='utf-8'))
 page.screenshot(path='/tmp/c5screen.png')
 page.set_default_timeout(3000)
 for button,want in [('base','Monitor publicly'),('covered','Close the additional option'),('urgent','Request immediate D1 review'),('late','Reject this route')]:
  page.click('#'+button)
  assert page.locator('#answer strong').inner_text()==want
 page.click('#base')
 checks=page.evaluate("""()=>{let x={};for(let n=0;n<6561;n++){let a=n.toString(3).padStart(8,'0').split('').map(k=>'uyn'[k]);const answer=result(a)[0];if(answer.startsWith('Request ')&&(a.slice(0,7).some(t=>t!=='y')||a[7]==='u'))throw Error(a);x[answer]=(x[answer]||0)+1}return x}""")
 assert checks['Request scheduled D1 review']==checks['Request immediate D1 review']==1
 print('6561 scenarios passed',checks)
 for t in ['map','opt','questions','timeline','overlap','claims','sources','ass']:
  page.click('#'+t)
  page.locator('#rows > details > summary').first.click()
  print(t,page.locator('#count').inner_text())
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
 page.click('#claims');page.locator('#filter').fill('C5-CLM-019')
 with page.expect_download() as e:page.click('#export')
 data=list(csv.DictReader(io.StringIO(e.value.path().read_text(encoding="utf-8-sig"))))
 assert data[0]['claim_id']=='C5-CLM-019'
 page.set_viewport_size({'width':390,'height':844})
 for t in ['check','map','sources','opt']:
  page.click('#'+t)
  if t!='check':page.locator('#rows > details > summary').first.click()
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),t
 assert not errors,errors
 print('Filtered CSV and narrow screen checks passed. No page errors.')
 b.close()

