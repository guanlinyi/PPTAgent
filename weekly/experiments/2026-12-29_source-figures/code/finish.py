import sys,json,pptx
from pathlib import Path
from pptx.enum.shapes import MSO_SHAPE_TYPE
from PIL import Image
p=Path(sys.argv[1])
boxes,urls=json.loads((p/'layout.json').read_text())
u={}
for i,k,v in urls:u.setdefault((i,"".join(k.split())),[]).append(v)
prs=pptx.Presentation(next((p/'exports').glob('*.pptx')))
def walk(shapes):
 for s in shapes:
  if s.shape_type==MSO_SHAPE_TYPE.GROUP:yield from walk(s.shapes)
  else:yield s
scale=prs.slide_width/1280
for i,slide in enumerate(prs.slides,1):
 for s in walk(slide.shapes):
  if s.has_text_frame:
   key=(str(i),"".join(s.text.split()))
   if key in u:s.click_action.hyperlink.address=u[key].pop(0)
 if i<=6:
  k,(x,y,w,h)=boxes[i-1]
  path=f'output/{k}.png'
  a,b=Image.open(path).size;r=min(w/a,h/b)
  pic=slide.shapes.add_picture(path,*[round(z*scale) for z in (x+(w-a*r)/2,y+(h-b*r)/2,a*r,b*r)])
  pic.click_action.hyperlink.address=next(v for j,s,v in urls if j==str(i) and s=='论文原图')
assert not any(u.values()),u
prs.save('output/AI-weekly.pptx')
