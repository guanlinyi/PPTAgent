"""Render the latest reviewed edition as a self-contained README illustration."""
from pathlib import Path
from html import escape
import json
from xml.etree import ElementTree
base=Path(__file__).resolve().parents[1]
latest=max((base/'input').glob('????-??-??.json'))
data=json.loads(latest.read_text())
names={p:n for p,n,_ in data['papers']}
svg=['''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1160 932" width="1160" height="932" role="img">
<title>AI 技术图谱 · 绿色为当期精选研究</title>
<style>text{font-family:"Noto Sans CJK SC","Microsoft YaHei",sans-serif} .pulse{animation:flow 4s linear infinite}@keyframes flow{to{stroke-dashoffset:-64}}@media(prefers-reduced-motion:reduce){.pulse{animation:none}}</style>
<rect width="1160" height="932" fill="#0b1b2a" rx="16"/>''']
def text(x,y,t,c='#b4cadb',size=18,bold=400,anchor='middle'):
 svg.append(f'<text x="{x}" y="{y}" fill="{c}" font-size="{size}" font-weight="{bold}" text-anchor="{anchor}">{escape(t)}</text>')
def rect(x,y,w,h,c):
 svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{c}"/>')
def node(x,y,item):
 hot=isinstance(item,list)
 rect(x,y,229,40,'#73efc6' if hot else '#1a3145')
 if hot:
  t,page=item
  assert page in names
  text(x+101,y+27,t,'#092e30',18,700)
  text(x+206,y+26,f'{page:02d}','#0f5f50',15,700)
 else:text(x+114,y+27,item)
def edge(col,r,to,hot):
 x=262+288*col;y=159+r*54;z=159+to*54
 path=f'M{x} {y} C{x+31} {y} {x+28} {z} {x+59} {z}'
 svg.append(f'<path d="{path}" stroke="#38546a" stroke-width="2" fill="none"/>')
 if hot:svg.append(f'<path class="pulse" d="{path}" stroke="#5ce8be" stroke-width="2" stroke-dasharray="6 10" fill="none"/>')
text(34,51,'AI 技术图谱','#ffffff',30,700,'start')
text(242,50,'PPTAGENT    /    '+latest.stem,'#8cabbf',18,600,'start')
text(1124,50,'绿色模块对应精选论文   ·   数字为页码','#73efc6',18,600,'end')
for j,h in enumerate(['数据输入','模型与方法','任务能力','应用系统']):
 text(147+j*288,108,h,'#f6fafd',21,700)
for i,row in enumerate(data['paths']):
 assert len(row)==4
 for j,item in enumerate(row):
  if j<3:edge(j,i,i,any(isinstance(k,list) for k in row))
  node(33+288*j,139+i*54,item)
for j,i,k in data['bridges']:
 edge(j,i,k,False)
for i,row in enumerate(data['bands']):
 y=591+i*53
 text(147,y+27,row[0],'#ffffff',19,700)
 for j,item in enumerate(row[1:]):
  svg.append(f'<g transform="translate({249+j*223},0) scale(.935,1)">')
  node(0,y,item);svg.append('</g>')
text(35,731,'从左向右读  ·  连线表示可选组合，部署和评测跨越多个系统。','#a5bfd3',17,400,'start')
text(1124,731,f'{len(names)} 篇论文    /    {len(data["paths"])} 条主路径','#73efc6',17,700,'end')
radar=json.loads((base/'output/counts.json').read_text())
rect(26,762,1108,149,'#10283b')
text(50,799,'论文雷达   /   '+ ' — '.join(radar['window']),'#eaf7ff',19,700,'start')
text(1107,799,str(radar['total'])+' 篇候选   ·   标题匹配可重叠','#93bdd5',16,500,'end')
for j,(k,count) in enumerate(radar['topics'].items()):
 x=49+134*j
 text(x,845,k,'#b7d7e8',16,500,'start')
 text(x+110,845,str(count),'#74cbff',16,700,'end')
 rect(x,867,110,7,'#27465e')
 if count:rect(x,867,round(110*count/max(radar['topics'].values()),1),7,'#74cbff')
s='\n'.join(svg+['</svg>'])
ElementTree.fromstring(s)
(base/'output').mkdir(exist_ok=True)
(base/'output/atlas.svg').write_text(s)
(base/'output/edition.md').write_text('# '+latest.stem+' · 精选研究\n\n'+'\n'.join(f'- 第 {p} 页 [{name}](https://arxiv.org/abs/{arxiv})' for p,name,arxiv in data['papers'])+'\n')
