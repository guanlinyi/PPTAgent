import pymupdf as f,pptx
from PIL import Image
from zipfile import ZipFile
from lxml import etree as e
pdf=f.open('output/AI-weekly.pdf')
sheet=Image.new('RGB',(1180,1350),'#ccc')
assert len(pdf)==7
for j,p in enumerate(pdf):
 pix=p.get_pixmap(matrix=f.Matrix(580/p.rect.width,580/p.rect.width))
 sheet.paste(Image.frombytes('RGB',(pix.width,pix.height),pix.samples),(5+j%2*590,5+j//2*337))
 print(j+1,len(p.get_links()),len(p.get_images()))
sheet.save('output/preview.jpg',quality=91)
z=ZipFile('output/AI-weekly.pptx')
for i in range(1,8):
 root=e.fromstring(z.read(f'ppt/slides/slide{i}.xml'))
 assert min(map(int,root.xpath('//*[local-name()="rPr"]/@sz')))>=1000
 assert len(root.xpath('//*[local-name()="hlinkClick"]'))==(5 if i<7 else 18)
 assert len({l.get('uri') for l in pdf[i-1].get_links()})==(4 if i<7 else 18)
