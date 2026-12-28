from datetime import datetime,timezone,timedelta
from email.utils import parsedate_to_datetime
from pathlib import Path
import xml.etree.ElementTree as ET
import urllib.request,json,re
base=Path(__file__).resolve().parents[1]
end=datetime.now(timezone.utc).date()
start=end-timedelta(days=7)
items=[]
for url in ['https://openai.com/news/rss.xml','https://huggingface.co/blog/feed.xml','https://blog.google/technology/ai/rss/','https://techcrunch.com/category/artificial-intelligence/feed/','https://blogs.nvidia.com/feed/']:
 try:
  req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 AIWeekly/1.0'})
  for e in ET.fromstring(urllib.request.urlopen(req,timeout=12).read(12000000)).findall('.//item'):
   dt=parsedate_to_datetime(e.findtext('pubDate')).astimezone(timezone.utc).date()
   title=e.findtext('title','').strip()
   if start<=dt<end and re.search(r'\bAI\b|agent|LLM|gpt|model|inference|LFM3|gemini|Claude|robot|chatbot|openai|copilot|Nvidia|dflash|diffusion',title,re.I):
    items.append([str(dt),title,e.findtext('link'),re.sub('<[^>]*>','',e.findtext('description') or '')[:350]])
 except Exception as err: print(url,type(err).__name__)
out=base/'output'
out.mkdir(exist_ok=True)
(out/'news.json').write_text(json.dumps(items,ensure_ascii=False,indent=2))
for i,r in enumerate(items): print(i,r[0],r[1][:105])
if len(items)<2: raise SystemExit('Insufficient fresh news')
