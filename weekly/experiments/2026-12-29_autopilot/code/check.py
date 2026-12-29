import json,os,pptx,pymupdf as f,re
from PIL import Image
from pathlib import Path
out=Path(os.environ['DRAFT_DIR'])
d=f.open(out/'papers.pdf')
prs=pptx.Presentation(out/'papers.pptx')
rows=json.load(open(out/'draft.json'))
assert len(d)==len(prs.slides)==len(rows)+1
sheet=Image.new('RGB',(1168,334*((len(d)+1)//2)),'#c1cbd4')
for i,page in enumerate(d):
 pix=page.get_pixmap(matrix=f.Matrix(576/page.rect.width,576/page.rect.width))
 sheet.paste(Image.frombytes('RGB',(pix.width,pix.height),pix.samples),(4+i%2*584,4+i//2*334))
 if i:
  p=rows[i-1]
  norm=lambda t:re.sub(r'\s+','',t)
  print('PDF',p['id'],[k for k in ['headline','title','result','why','method','problem'] if norm(p[k]) not in norm(page.get_text())])
  assert all(norm(p[k]) in norm(page.get_text()) for k in ['headline','title','result','why','method','problem'])
  assert page.get_image_info() and len(page.get_links())>=2
 else:
  for s in prs.slides[0].shapes:
   if s.shape_type==6:
    for q in s.shapes:
     if q.has_text_frame and q.text.strip().isdigit():
      target=int(q.text.strip())-1
      page.insert_link({'kind':f.LINK_GOTO,'page':target,'from':f.Rect(40,(162+(target-1)*58)*.75,920,(210+(target-1)*58)*.75),'to':f.Point(0,0)})
sheet.save(out/'preview.jpg',quality=94)
d.save(out/'linked.pdf');d.close();(out/'linked.pdf').replace(out/'papers.pdf')
