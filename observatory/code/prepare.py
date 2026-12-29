from pathlib import Path
import json,pymupdf as f,hashlib,base64,subprocess
Path('output').mkdir(exist_ok=True)
from PIL import Image
data=json.load(open('input/papers.json'))
for p in data:
 if not p.get('reviewed'):continue
 pdf=Path('input/'+p['id']+'.pdf')
 if not pdf.exists():subprocess.run(['curl','-fsSL','--retry','2','https://arxiv.org/pdf/'+p['id'],'-o',str(pdf)],check=True)
 assert hashlib.sha256(pdf.read_bytes()).hexdigest()==p['sha256']
 page,num,*box=p['figure']
 doc=f.open(pdf)
 pix=doc[page-1].get_pixmap(matrix=f.Matrix(3,3),clip=f.Rect(box))
 path=Path('output/'+p['id']+'.jpg')
 Image.frombytes('RGB',(pix.width,pix.height),pix.samples).save(path,quality=92,subsampling=0)
