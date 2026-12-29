from pathlib import Path
import json,os,shutil
from playwright.sync_api import sync_playwright
os.chdir(Path(__file__).resolve().parents[1])
out=Path("output")
papers=[p for p in json.load(open('input/papers.json')) if p['reviewed']]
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
  page.screenshot(path=f'output/view{width}.png',full_page=True)
  for i,p in enumerate(papers):
   page.locator('.dot').nth(i).click()
   assert page.locator('h2').inner_text()==p['name']
   assert p['why'] in page.locator('aside').inner_text()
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
