import pymupdf as f
from PIL import Image
d=f.open('output/AI-landscape.pdf')
assert len(d)==10
im=Image.new('RGB',(1128,1600),'#ccc')
for i,p in enumerate(d):
 print(i+1,len(p.get_links()),max(b[2] for b in p.get_text('blocks')),p.get_text()[:42].replace('\n',' '))
 if i==0:p.get_pixmap(matrix=f.Matrix(1.2,1.2)).save('output/overview.png')
 pix=p.get_pixmap(matrix=f.Matrix(560/p.rect.width,560/p.rect.width))
 im.paste(Image.frombytes('RGB',(pix.width,pix.height),pix.samples),(i%2*564,i//2*320))
im.save('output/preview.jpg',quality=94)
from pathlib import Path
import pptx,json
prs=pptx.Presentation('output/AI-landscape.pptx')
for j,s in enumerate(prs.slides):
 for sh in s.shapes:
  if sh.shape_type==6:continue
  if sh.click_action.action==pptx.enum.action.PP_ACTION.NAMED_SLIDE:
   target=prs.slides.index(sh.click_action.target_slide)
   rect=f.Rect(*[int(v)/12700 for v in [sh.left,sh.top,sh.left+sh.width,sh.top+sh.height]])
   d[j].insert_link(dict(kind=f.LINK_GOTO,page=target,from_=rect,to=f.Point(0,0))|{'from':rect})
d.save('output/checked.pdf')
d.close()
Path('output/checked.pdf').replace('output/AI-landscape.pdf')
d=f.open('output/AI-landscape.pdf')
m=json.load(open('../2026-12-29_source-figures/input/meta.json'))
for j,k in enumerate('41456 37079 37744 36899 39766 41291'.split(),1):
 assert ''.join(m[k]['title'].split()) in ''.join(d[j].get_text().split())
 assert len(d[j].get_links())==7
graph=json.load(open('../../../atlas/input/2026-12-28.json'))
assert {l.get('page') for l in d[0].get_links()} >= {1,2,3,4,5,6,8,9}
for page,name,aid in graph['papers']:
 assert 'https://arxiv.org/abs/'+aid in {l.get('uri') for l in d[page-1].get_links()}
assert len(d[7].get_links())>=18
assert all(p.get_image_info() for p in list(d)[1:7])
print('Verified all six source figures, article targets and overview navigation')
