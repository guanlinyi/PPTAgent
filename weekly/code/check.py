import sys,json,zipfile,re,xml.etree.ElementTree as E
from pathlib import Path
out=Path('weekly/output')
d=json.load(open(sys.argv[1]))
with zipfile.ZipFile(out/'AI-weekly.pptx') as z:
 slides=[E.fromstring(z.read(f)) for f in z.namelist() if re.fullmatch(r'ppt/slides/slide\d+.xml',f)]
 sizes=[int(n.get('sz')) for s in slides for n in s.iter() if n.get('sz','').isdigit() and n.tag.endswith('}rPr')]
 assert len(slides)==8 and min(sizes)>=1000
 print('Slides',len(slides),'Minimum pt',min(sizes)/100)
s=['# AI 热点前瞻 · '+d['end'],d['summary']]
for r in d['topics']:
 s+=['## '+r[1],r[4],r[5],'下周跟踪：'+r[6],f'[{r[7]} · {r[8]}]({r[9]})']
 if r[9].endswith('push-back/'):s+=['[Science 原论文](https://doi.org/10.1126/science.ael6556)']
(out/'sources.md').write_text('\n\n'.join(s))
