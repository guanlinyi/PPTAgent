import pymupdf as f
from pathlib import Path
figs={'41456':(1,1,55,209,556,383),'37079':(3,2,55,68,557,344),'37744':(4,2,55,65,557,303),'36899':(4,1,68,57,544,247),'39766':(2,1,104,77,508,356),'41291':(9,6,62,302,533,516)}
if __name__=='__main__':
 for k,(page,num,*box) in figs.items():
  d=f.open('input/'+k+'.pdf')
  d[page-1].get_pixmap(matrix=f.Matrix(4,4),clip=f.Rect(box)).save('output/'+k+'.png')
