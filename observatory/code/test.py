from pathlib import Path
import json,os,shutil
from playwright.sync_api import sync_playwright
os.chdir(Path(__file__).resolve().parents[1])
out=Path("output")
from heat import select
entries=json.load(open('input/papers.json'))
snapshot=json.load(open('input/heat.json'))
papers=select(entries,snapshot)
assert len({p['id'] for p in papers})==len(papers)
from pptx import Presentation
slides=Presentation(out/'papers.pptx').slides
assert len(slides)==len(papers)
for s,p in zip(slides,papers):
 text=''.join(sh.text for sh in s.shapes if sh.has_text_frame)
 assert p['group'] in text and p['name'] in text and p['why'] in (out/'papers.md').read_text()
 if p['hot']:assert str(p['votes'])+' 票' in text

assert len(papers)==len((out/"papers.md").read_text().split("\n## "))-1
with sync_playwright() as a:
 browser=a.chromium.launch(executable_path=shutil.which("google-chrome") or shutil.which("chromium"))
 for width,height in [(1380,860),(390,844)]:
  page=browser.new_page(viewport=dict(width=width,height=height))
  err=[];page.on('pageerror',lambda e:err.append(str(e)))
  page.set_content((out/'index.html').read_text())
  page.set_default_timeout(12000)
  page.locator('#pause').click()
  assert page.locator('.pin').count()==len(papers)
  assert page.evaluate('''()=>{for(let k=0;k<12;k++){theta=k*Math.PI/6;paint();for(const el of document.querySelectorAll(".dot")){const r=el.getBoundingClientRect();if(document.elementFromPoint(r.x+r.width/2,r.y+r.height/2)!==el)return false}}theta=0;paint();return true}''')
  page.screenshot(path=f'output/view{width}.png',full_page=True)
  for i,p in enumerate(papers):
   page.locator('.dot').nth(i).click()
   assert page.locator('h2').inner_text()==p['name']
   assert p['why'] in page.locator('aside').inner_text()
   assert p['group'] in page.locator('aside').inner_text()
   if p['hot']:assert str(p['comments'])+' 条评论' in page.locator('.heat').inner_text()
  page.locator('aside img').click()
  assert page.locator('dialog').is_visible()
  page.keyboard.press('Escape')
  for k,ext in [('md','md'),('ppt','pptx')]:
   with page.expect_download() as dl:page.locator('#'+k).click()
   assert dl.value.path().read_bytes()==(out/('papers.'+ext)).read_bytes()
  assert page.evaluate('document.documentElement.scrollWidth')<=width
  assert not err,err
  print(width,'passed')
 browser.close()
