"""Combine independent readings. Never read the production manuscript or publication flags."""
import os,json,shutil,sys,re
from pathlib import Path
from html import escape
from urllib.parse import urlparse
from PIL import Image
root=Path(os.environ['EXP']);indir=root/'input';out=root/'output'
out.mkdir(exist_ok=True)
pool=json.load(open(indir/'pool/pool.json'))
heat=pool['heat']
period=heat['start']+' — '+heat['end']
papers=[];checks=[];missing=[]
for n,batch in enumerate(pool['jobs']):
 folder=indir/f'reading-{n}'
 if not (folder/'paper.json').exists():
  missing.append(n);continue
 p=json.load(open(folder/'paper.json'))
 rec=json.load(open(folder/'reading.json'))
 assert p['id'] in batch and p['id']==rec['id']
 assert p['title']==pool['db'][p['id']]['title']
 assert (folder/'vision-run.json').exists() and (folder/'editor-run.json').exists()
 p['selected']=n<4;p['hot']=not p['selected'];p['group']='研究精选' if n<4 else '社区热门'
 p['votes']=p['upvotes'];p['edition']=period
 for k in ['name','topic','problem','headline','method','result','why','reason','quote']:
  p[k]=' '.join(p[k].split())
  assert p[k],k
 for field in ['githubRepo','projectPage']:
  u=urlparse(p.get(field) or '')
  if u.scheme!='https' or not u.hostname or (field=='githubRepo' and u.hostname!='github.com'):p[field]=None
 plain=lambda s:re.sub(r'\s+|\\','',s.lower())
 ev=plain(rec['excerpt']+next(f['caption'] for f in rec['candidates'] if f['num']==p['figure'][1]))
 nums=re.findall(r'\d+(?:\.\d+)?%?',p['result'])
 checks.append(dict(id=p['id'],source_pages=rec['pages'],figures=len(rec['candidates']),figure=p['figure'],reason=p['reason'],quote_match=plain(p['quote']) in ev,unmatched=[v for v in nums if v not in ev],quote=p['quote']))
 shutil.copyfile(folder/'figure.jpg',out/(p['id']+'.jpg'))
 papers.append(p)
assert len(papers)>=2 and len({p['id'] for p in papers})==len(papers)
print('ARTICLE CHECKS',[(c['id'],c['quote_match'],c['unmatched']) for c in checks], 'missing',missing)
audit=dict(week=period,candidates=len(pool['db']),missing_indices=missing,checks=checks)
(out/'audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2))
(out/'draft.json').write_text(json.dumps(papers,ensure_ascii=False,indent=2))
(out/'heat.json').write_text(json.dumps(heat))
project=Path(sys.argv[1])
a=['<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720" viewBox="0 0 1280 720" font-family="Arial, Microsoft YaHei" lang="zh-CN" data-pptx-page-role="cover">','<rect id="canvas" x="0" y="0" width="1280" height="720" fill="#0B1C2B" data-pptx-role="background"/>']
def text(x,y,s,size,color='#FFFFFF',b=0):
 a.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{700 if b else 400}" fill="{color}">{escape(s)}</text>')
mint='#8DF1CE';gray='#ABC2D3';gold='#FFC38A'
text(54,56,'PPTAgent     /     AI 论文观测站',22,mint,1);text(903,56,period,20,gray)
text(52,128,'AI 热点前瞻',46,'#FFFFFF',1)
text(412,125,f'本期从 {len(pool["db"])} 篇候选中收录 {len(papers)} 篇研究',25,gray)
for j,p in enumerate(papers):
 y=194+58*j;col=gold if p['hot'] else mint
 a.append(f'<g id="paper{j}" data-pptx-bounds="40 {y-35} 1200 54">')
 text(55,y,f'{j+2:02}',18,gray)
 text(114,y,p['group'],19,col,1)
 text(254,y,p['topic'][:9],20,gray)
 text(486,y,p['headline'][:32],21,'#ffffff',1)
 a.append('</g>')
text(54,684,'模型自动生成，未经人工改稿或独立复现。点击标题查看对应论文解读。',18,gray)
a.append('</svg>')
(project/'svg_output'/'01_index.svg').write_text('\n'.join(a))
