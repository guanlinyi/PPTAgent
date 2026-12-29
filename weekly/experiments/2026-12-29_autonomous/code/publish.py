"""Translate the model's absolute drawing coordinates to editable PPT Master SVG."""
import json,re,sys,unicodedata,math
from pathlib import Path
from html import escape
from urllib.parse import urlparse
src,project,dest=map(Path,sys.argv[1:])
def color(c):
 v=str(c).strip().lstrip('#')
 if len(v)==3:v=''.join(k*2 for k in v)
 if not re.fullmatch('[0-9a-fA-F]{6}',v):raise ValueError(v)
 return '#'+v.upper()
def light(c):
 return sum(int(c[i:i+2],16)*j for i,j in [(1,.299),(3,.587),(5,.114)])>146
def width(ch):
 if ch in ' .,:;ilI|!':return .34
 if ch.isascii():return .67 if ch not in 'W@M' else .94
 return 1.065
def split(s,w,z):
 lines=[]
 for para in s.splitlines():
  line='';u=0
  for ch in para:
   k=width(ch)*z
   if line and u+k>w:
    if ch in '，。、；：！？）”' and len(line)>1:
     lines.append(line[:-1]);line=line[-1];u=width(line)*z
    else: lines.append(line);line='';u=0
   line+=ch;u+=k
  if line:lines.append(line)
 return lines
def render(d,n,total):
 bg=color(d['bg'])
 role='cover' if n==1 else ('ending' if n==total else 'content')
 a=[f'<svg xmlns="http://www.w3.org/2000/svg" lang="zh-CN" data-pptx-page-role="{role}" font-family="Arial, Microsoft YaHei" width="1280" height="720" viewBox="0 0 1280 720">',
 f'<rect id="bg" data-pptx-role="background" width="1280" height="720" fill="{bg}"/>']
 blocks=[]; boxes=[]; circles=[]
 for el in d['elements']:
  tag=el[0]
  if tag=='T':
   _,x,y,w,z,c,b,s=el
   x=max(4,int(x));y=max(4,int(y));w=min(int(w),1274-x)
   blocks.append([x,y,w,max(17,int(z)),color(c),int(b),str(s).strip()])
  if tag=='R':
   _,x,y,w,h,c=el[:6]
   x,y,w,h=map(int,(x,y,w,h));w=min(1280-x,w);h=min(720-y,h)
   if x==0 and y==0 and w==1280 and h==720 and color(c)==bg:continue
   if w>0 and h>0:
    a.append(f'<rect id="r{len(a)}" data-pptx-role="decoration" x="{x}" y="{y}" width="{w}" height="{h}" fill="{color(c)}"/>')
    boxes.append((x,y,w,h,color(c)))
  if tag=='C':
   _,x,y,r,c=el[:5]
   x,y,r=map(int,(x,y,r));r=min(r,x,y,1280-x,720-y)
   if r>0:circles.append((x,y,r,color(c)));a.append(f'<circle id="c{len(a)}" data-pptx-role="decoration" cx="{x}" cy="{y}" r="{r}" fill="{color(c)}"/>')
 def label(x,y,w,z,c,b,lines):
  h=round(z*1.4)
  body=escape(lines[0])+''.join(f'<tspan x="{x}" dy="{h}">{escape(l)}</tspan>' for l in lines[1:])
  a.append(f'<g id="label{len(a)}" data-pptx-bounds="{max(0,x-4)} {max(0,y-4)} {min(1280-max(0,x-4),w+24)} {min(720-max(0,y-4),h*len(lines)+8)}"><text x="{x}" y="{y+z}" font-size="{z}" fill="{c}" font-weight="{700 if b else 400}">{body}</text></g>')
 def surface_at(x,y):
  surface=bg
  for X,Y,W,H,C in boxes:
   if X<=x<X+W and Y<=y<Y+H:surface=C
  return surface
 def lum(v):
  rgb=[int(v[i:i+2],16)/255 for i in (1,3,5)]
  return .05+sum(k*(a/12.92 if a<=.04045 else ((a+.055)/1.055)**2.4) for k,a in zip((.2126,.7152,.0722),rgb))
 occupied=[]
 for x,y,w,z,c,b,s in sorted(blocks,key=lambda a:(a[1],a[0])):
  if not s:continue
  for X,Y,W,Z,*_ in blocks:
   if abs(Y-y)<min(z,Z)*0.5 and x+70<X<x+w:w=X-x-12
  for X,Y,W,H,C in boxes:
   if X<=x<X+W-45 and Y<=y<Y+H-12 and H>=40:w=min(w,X+W-x-5)
  for X,Y,R,C in circles:
   if abs(Y-(y+z/2))<R and abs(X-x)<R and w>R*3 and light(C)==light(c):
    shift=X+R+5-x;x+=shift;w-=shift
  for X,Y,W,H in occupied:
   if min(x+w,X+W)-max(x,X)>8 and y<Y+H+9:y=Y+H+9
  for X,Y,W,H,C in boxes:
   if X<=x<X+W and H>32 and Y<=y<Y+H<y+z+2:y=Y+H+4
  surface=surface_at(x+4,y+z//2)
  ratio=lum(c)/lum(surface)
  if max(ratio,1/ratio)<2.8:c='#111827' if light(surface) else '#FFFFFF'
  ymax=min([other[1] for other in blocks if other[1]>y+8 and min(x+w,other[0]+other[2])-max(x,other[0])>10]+[670])
  for X,Y,W,H,C in boxes:
   if Y>y+12 and min(x+w,X+W)-max(x,X)>w*.6:ymax=min(ymax,Y)
  while z>17 and (len(split(s,w,z))-1)*round(z*1.4)+z*1.17>ymax-y:z-=1
  lines=split(s,w,z)
  while z>17 and len(lines)>1 and len(lines[-1].strip())<=2:
   z-=1;lines=split(s,w,z)
  occupied.append((x,y,w,round((len(lines)-1)*round(z*1.4)+z*1.24)))
  label(x,y,w,z,c,b,lines)
 # Keep thin rules out of glyphs without changing model-authored copy.
 for i,shape in enumerate(a):
  if not shape.startswith('<rect id="r'):continue
  X,Y,W,H=map(int,re.findall(r' (?:x|y|width|height)="([0-9]+)"',shape))
  if H>20:continue
  for x,y,w,h in occupied:
   if min(x+w,X+W)-max(x,X)>0 and Y<y+h and Y+H>y:
    a[i]=''
    break
 refs=list(dict.fromkeys(urlparse(r[2]).netloc.removeprefix('www.')+' '+r[0][5:] for r in d['sources']))
 foot='   /   '.join(refs)
 if len(foot)>99:foot='   /   '.join(dict.fromkeys(s.split()[0] for s in refs))
 surface=bg
 for x,y,w,h,c in boxes:
  if x<=42<x+w and y<=690<y+h:surface=c
 if foot and max(y+h for x,y,w,h in occupied)<675:label(42,681,1200,17,'#394660' if light(surface) else '#CCD6E8',0,[foot])
 a.append('</svg>')
 return '\n'.join(a)
brief=json.loads((src/'brief.json').read_text())
parts=[f"# {brief['title']}"]
for n,page in enumerate(brief['pages'],1):
 d=json.loads((src/f'page{n:02}.json').read_text())
 (project/'svg_output'/f'{n:02}_report.svg').write_text(render(d,n,len(brief['pages'])))
 parts.extend([f"## {n}. {page.get('heading','')}",str(page.get('evidence','')),str(page.get('insight',''))])
 parts.extend(f'[{title}]({url}) · {date}' for date,title,url in d['sources'])
(dest/'sources.md').write_text('\n\n'.join(parts))
