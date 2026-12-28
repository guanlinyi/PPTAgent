import sys,json,math,unicodedata as ud
from datetime import date,timedelta
from pathlib import Path
from html import escape
d=json.load(open(sys.argv[1]))
out=Path(sys.argv[2])/'svg_output'
end=date.fromisoformat(d['end'])
period=f"{end-timedelta(days=6):%Y.%m.%d}   —   {end:%Y.%m.%d}"
navy='#102640'; teal='#00796E'; mint='#69E6C3'; white='#FFFFFF'; grey='#475E71'
def rect(x,y,w,h,c):
 a.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>')
def t(x,y,s,z=24,c=navy,b=False,url=''):
 a.append(f'<text x="{x}" y="{y}" font-size="{z}" font-weight="{700 if b else 400}" fill="{c}">{escape(s)}</text>')
def wrap(x,y,s,width,z=25,c=navy):
 lines=[];row=''; w=0
 for ch in s:
  u=z*(1 if ud.east_asian_width(ch) in 'WFA' else .59)
  if w+u>width and ch not in '，。；、”：':
   lines.append(row);row='';w=0
  row+=ch;w+=u
 lines.append(row)
 t(x,y,lines[0],z,c)
 a[-1]=a[-1][:-7]+''.join(f'<tspan x="{x}" dy="{z+14}">{escape(part)}</tspan>' for part in lines[1:])+'</text>'
 return y+(len(lines)-1)*(z+14)
def start(col=white):
 global a
 a=[f'<svg lang="zh-CN" font-family="Arial, Microsoft YaHei" xmlns="http://www.w3.org/2000/svg" width="1280" height="720" viewBox="0 0 1280 720">']
 rect(0,0,1280,720,col)
 a[-1]=a[-1].replace('<rect ', '<rect id="bg" data-pptx-role="background" ')
 group('rings' if col==navy else 'header')
def group(name):
 if any(e.startswith('<g ') for e in a): a.append('</g>')
 bounds={'rings':'610 80 640 560','cover-title':'55 40 550 640','header':'50 20 1180 200','fact':'480 210 750 210','interpretation':'480 420 750 175','evidence':'50 205 430 390','source':'50 596 1180 100'}
 if name.startswith('item-'): box=f'50 {240+78*i} 1180 73'
 elif name.startswith('test-'): box=f'50 {210+88*i} 1180 85'
 else: box=bounds[name]
 a.append(f'<g id="{name}" data-pptx-bounds="{box}">')
def save(n):
 role={1:'cover',2:'toc',8:'ending'}.get(n,'content')
 a[0]=a[0].replace('<svg ',f'<svg data-pptx-page-role="{role}" ')
 a.append('</g>')
 (out/f'{n:02}_brief.svg').write_text('\n'.join(a+['</svg>']))
def head(n,name):
 start();t(70,59,name,21,teal,True);t(900,59,period,18,grey);rect(70,85,1140,2,'#CCDAD9');t(1160,59,f'{n:02}',18,grey)
start(navy)
a[-1]=a[-1][:-1]+' fill="none" stroke-width="2">'
for j in range(32):
 pts=' '.join(f'{867+9*j+(254-j*3)*math.cos(i*math.pi/50):.1f},{362+(269-5*j)*math.sin(i*math.pi/50)+1.4*j*math.cos(i*math.pi/50):.1f}' for i in range(101))
 a.append(f'<polyline points="{pts}" stroke="{mint if j%6==0 else "#347987"}"/>')
group('cover-title')
t(72,90,period,24,mint);t(68,327,'AI 热点前瞻',80,white,True);wrap(72,409,d['theme'],520,34,white);t(72,640,'每周技术观察     /     第 '+str(end.isocalendar().week)+' 周',21,mint)
save(1)
rows=d['topics']
head(2,'本周判断')
wrap(70,162,d['summary'],1130,37)
for i,r in enumerate(rows):
 group(f'item-{i}')
 y=282+i*78
 t(72,y,str(i+1).zfill(2),22,teal);t(154,y,r[0],25,teal,True);t(400,y,r[1],26);rect(70,y+24,1140,1,'#D7E1E5')
save(2)
for i,(cat,title,num,unit,fact,meaning,watch,source,day,url) in enumerate(rows):
 head(i+3,cat)
 t(70,164,title,min(44,1100//len(title)),navy,True)
 group('evidence')
 t(68,321,num,min(100,360//len(num)),teal,True);t(74,377,unit,23,grey)
 if url.endswith('lfm3-dflash2'):
  for k,(v,label) in enumerate([(40,'原模型'),(178,'加入 DFlash2')]):
   y=423+79*k;t(74,y,label,18);rect(74,y+13,v*1.65,14,[grey,teal][k]);t(87+v*1.65,y+28,str(v),19)
 group('fact')
 t(490,235,'本周进展',21,teal,True)
 assert wrap(490,279,fact,697)<=400
 group('interpretation')
 t(490,455,'如何理解',21,teal,True)
 assert wrap(490,499,meaning,697)<=580
 group('source')
 rect(70,601,1140,1,'#CCDAD9')
 t(70,650,source+'   /   '+day,18,grey,url=url)
 save(i+3)
head(3+len(rows),'下周跟踪')
t(70,161,'五项值得复核的指标与证据',42,navy,True)
for i,r in enumerate(rows):
 group(f'test-{i}')
 y=246+88*i
 t(70,y,r[0],23,teal,True);wrap(295,y,r[6],910,25);rect(70,y+45,1140,1,'#D7E1E5')
save(3+len(rows))
