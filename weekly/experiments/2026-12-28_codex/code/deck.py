import sys,json,unicodedata,math
from pathlib import Path
from html import escape
base=Path(__file__).resolve().parents[1]
data=json.loads((base/'input/brief.json').read_text())
out=Path(sys.argv[1])/'svg_output'
ink='#11233E';blue='#214BDD';red='#BD4729';paper='#FCFBF7';muted='#475776';white='#FFFFFF';light='#A8C7FF'
def text(x,y,s,size=25,c=ink,b=False,width=0):
 lines=[''];w=0
 for ch in s:
  u=size*(1 if unicodedata.east_asian_width(ch) in 'FWA' else .59)
  if width and w+u>width and ch not in '，。？、；': lines.append('');w=0
  lines[-1]+=ch;w+=u
 body=escape(lines[0])+''.join(f'<tspan x="{x}" dy="{size+14}">{escape(line)}</tspan>' for line in lines[1:])
 a.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" font-weight="{700 if b else 400}">{body}</text>')
def bar(x,y,w,h,c):
 a.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>')
def group(name,box):
 if a[-1]!='': a.append('</g>')
 a.append(f'<g id="{name}" data-pptx-bounds="{box}">')
def page(n,title='',label='',bg=paper):
 global a
 role={1:'cover',8:'ending'}.get(n,'content')
 a=[f'<svg xmlns="http://www.w3.org/2000/svg" lang="zh-CN" data-pptx-page-role="{role}" font-family="Arial, Microsoft YaHei" width="1280" height="720" viewBox="0 0 1280 720">',f'<rect id="bg" data-pptx-role="background" width="1280" height="720" fill="{bg}"/>','']
 if title:
  group('title','50 20 1180 160')
  text(65,57,label,21,blue,True);text(935,57,'2026.12.21 — 12.27',18,muted);text(1175,57,f'{n:02}',18,muted)
  bar(65,79,1148,2,ink);text(65,151,title,42,ink,True)
def save(n):
 (out/f'{n:02}_ai.svg').write_text('\n'.join(a+['</g>','</svg>']))
page(1,bg=ink)
group('plot','660 32 590 666')
a[-1]=a[-1][:-1]+' fill="none">'
for j in range(33):
 y=634-j*16
 path=f'M 681 {y} C 840 {y} 852 {y-141} 976 {y-74} S 1127 {y+62} 1234 {y-54}'
 a.append(f'<path d="{path}" stroke="{light if j%5 else "#FF926A"}" stroke-width="{2 if j%5 else 5}"/>')
group('cover','50 30 620 650')
text(66,80,'AI 热点前瞻     /     技术周报',25,light,True)
text(63,290,'当 AI 开始',75,white,True);text(63,390,'替人执行任务',75,white,True)
text(68,478,'从推理提速到智能体监督',31,light)
text(68,648,'2026 年 12 月 21 日至 27 日',22,white)
save(1)
page(2,'AI 完成任务后，人还要花多少时间？','本周观察')
for i,(k,v,s) in enumerate([('速度','4.5 倍','手机生成更快，首字等待时间还需单独测。'),('步骤','约少 4 步','模型减少了分析步骤，人仍要核对凭据。'),('权限','按任务授权','智能体能读哪些数据，取决于连接方式。')]):
 y=245+i*145;group(f'lead-{i}',f'55 {y-47} 1170 140')
 text(68,y,k,24,muted);text(206,y+15,v,46,blue,True);text(557,y,s,24,ink,False,612);bar(68,y+86,1138,1,muted)
save(2)
pairs=[('本机连接','可访问完整清单','可以读取并整理已有项目。'),('云端连接','仅处理新建事项','能修改本次对话新增的项目。'),('仿真端','Isaac Sim','先在虚拟场景中验证导航路线。'),('实机端','Microduck','沿用相同接口，检查真实环境中的偏差。'),('评估窗口','10 月 8 日至 12 月 11 日','研究员在现场查阅记录、访谈并测试监控。'),('证据边界','发现监督缺口','实际发生的概率仍需独立测量。')]
for i,(cat,title,fact,why,test,source,url) in enumerate(data):
 n=i+3;page(n,title,cat)
 group('chart','48 188 582 360')
 if i<2:
  text(66,222,['Galaxy S26 Ultra 上的生成速度（token/秒）','完成部分财务分析任务所需的步骤'][i],21,muted,True)
  values=[('LFM3-1.7B',40,178),('LFM3-VL-2B',51,195)] if i==0 else [('较早的 OpenAI 模型',9,None),('GPT-6.3 Astra',5,None)]
  for j,(s,v,u) in enumerate(values):
   y=277+j*131;text(66,y,s,22,ink,True)
   for k,value in enumerate([v,u] if u else [v]):
    length=value*(2.12 if u else 45); col=blue if k or (i and j) else muted
    bar(68,y+17+k*36,length,21,col);text(85+length,y+36+k*36,str(value),21,col,True)
  text(68,531,['灰色为原模型，蓝色为加入 DFlash2 后的结果。','图中步数为 Hebbia 报告的典型值和近似值。'][i],19,muted)
 else:
  for j,(tag,lead,sub) in enumerate(pairs[2*i-4:2*i-2]):
   y=225+166*j;text(68,y,tag,20,muted,True);text(66,y+53,lead,35,blue,True);text(68,y+95,sub,22,ink,False,525)
 group('analysis','640 186 589 370')
 text(664,220,'本周进展',21,red,True);text(664,263,fact,24,ink,False,536)
 text(664,409,'如何解读',21,red,True);text(664,452,why,24,ink,False,546)
 group('review','50 562 1180 143');bar(65,578,1148,2,ink)
 text(66,628,'建议验证',21,blue,True);text(210,628,test,23,ink)
 text(66,685,source,18,muted);save(n)
choice=base/'output/picks.txt'
focus='下周验证计划'
if choice.exists():
 import re
 match=re.match(r'^[^A-Za-z0-9]*([ABC])(?:[^a-zA-Z]|$)',choice.read_text().strip())
 if not match: raise ValueError('No confirmed editorial choice')
 focus+='     /     优先测试'+{'A':'手机端文本生成','B':'财务数据核对','C':'会议待办录入'}[match[1]]
page(8,bg=blue)
group('action','50 32 1180 655')
text(68,79,focus,24,white,True)
text(65,192,'一次对照试验，算清 AI 节省的工时',52,white,True)
for j,(s,v) in enumerate([('选任务','挑选 10 项有标准答案的真实任务，去掉敏感数据。'),('作对照','让两组人员分别使用现有工具和 AI，交换任务后再做一轮。'),('记结果','对照总耗时，记录返工和越权次数。')]):
 y=305+j*100;text(70,y,'0'+str(j+1),25,light,True);text(146,y,s,28,white,True);text(335,y,v,24,white)
bar(70,565,1140,2,light);text(70,637,'只有在质量和权限要求都达标时，节省的时间才有意义。',30,white,True)
save(8)
