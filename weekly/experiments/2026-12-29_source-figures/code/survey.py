import pymupdf as f,glob,re
from PIL import Image,ImageDraw
from pathlib import Path
for file in glob.glob('input/*.pdf'):
 d=f.open(file);s=Path(file).stem
 sheet=Image.new('RGB',(5*223,2*310),'#bbb');dr=ImageDraw.Draw(sheet)
 for j,p in enumerate(d):
  if j>=10:break
  pix=p.get_pixmap(matrix=f.Matrix(213/p.rect.width,213/p.rect.width))
  im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
  x=j%5*223;y=j//5*310;sheet.paste(im,(x,y));dr.rectangle((x,y,x+21,y+17),fill='red');dr.text((x+2,y+1),str(j+1))
 sheet.save('output/'+s+'.jpg')
