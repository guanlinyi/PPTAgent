from pathlib import Path
import os,json,math,random,html,base64,textwrap
from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor
from pptx.oxml.xmlchemy import OxmlElement
from pptx.enum.text import MSO_ANCHOR
from PIL import Image
os.chdir(Path(__file__).resolve().parents[1])
draft=os.getenv('DRAFT_DIR')
out=Path(draft or 'output');out.mkdir(exist_ok=True)
if draft:
 ps=json.load(open(out/'draft.json'))
 heat=json.load(open(out/'heat.json'))
else:
 from heat import select
 heat=json.load(open('input/heat.json'))
 ps=select(json.load(open('input/papers.json')),heat)
assert 1<=len(ps)<=12
nsel=sum(p['selected'] for p in ps)
nhot=sum(p['hot'] for p in ps)
period=ps[0]['edition']
prs=Presentation(str(out/'index.pptx')) if draft else Presentation();prs.slide_width=12192000;prs.slide_height=6858000
def u(v):return round(v*9525)
ink='102635';teal='006955';muted='456074'
def txt(x,y,w,h,t,z=20,c=ink,b=False,link=None):
 s=slide.shapes.add_textbox(*map(u,[x,y,w,h]))
 tf=s.text_frame;tf.word_wrap=False;tf.auto_size=None;tf.vertical_anchor=MSO_ANCHOR.MIDDLE
 tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=0
 for i,l in enumerate(t.split('\n')):
  a=tf.add_paragraph() if i else tf.paragraphs[0]
  a.space_after=a.space_before=Pt(0);a.line_spacing=Pt(z*.98)
  r=a.add_run();r.text=l;r.font.name='Noto Sans CJK SC' if draft else 'Microsoft YaHei';r.font.size=Pt(z*.75);r.font.color.rgb=RGBColor.from_string(c);r.font.bold=b
  ea=OxmlElement('a:ea');ea.set('typeface',r.font.name);r._r.get_or_add_rPr().append(ea)
 if link:s.click_action.hyperlink.address=link
def wrap(s):
 lines=[];current='';count=0
 for ch in __import__('re').findall(r'[a-zA-Z0-9.%]+|.',s):
  z=1 if ord(ch[0])>255 else .6*len(ch)
  if count+z>24 and ch not in '，。、“”%；？：':
   lines.append(current);current='';count=0
  current+=ch;count+=z
 return lines+[current]
md=['# AI 论文观测站 · '+period,'',f'研究精选 {nsel} 篇 · 社区热门 {nhot} 篇 · 去重后 {len(ps)} 篇。', '',f"热门取自 Hugging Face Daily Papers 本期 {len(heat['metrics'])} 篇候选，票数和评论数均进入前 10% 后按票数取前四。数据为本期快照，研究数据来自作者，未经独立复现。",'']
if draft:md+=['模型自动生成，未人工改稿。实验数字、归因与裁图请核对原文。','']
for i,p in enumerate(ps):
 page,fig=p['figure'][:2]
 url='https://arxiv.org/abs/'+p['id'];src='https://arxiv.org/pdf/'+p['id']+'#page='+str(page)
 links={'论文 '+p['id']:url,'GitHub':p['githubRepo'],'项目主页':p['projectPage'],f'原图 {fig} · 第 {page} 页':src}
 p['links']={k:v for k,v in links.items() if v}
 accent='A54806' if p['hot'] else teal
 badge=p['group']
 if p['hot']:
  badge+=f" · {p['votes']} 票 · {p['comments']} 条评论"
  p['discussion']='https://huggingface.co/papers/'+p['id']
 slide=prs.slides.add_slide(prs.slide_layouts[0 if draft else 6])
 if draft:
  bg=slide.background.fill;bg.solid();bg.fore_color.rgb=RGBColor.from_string("FFFFFF")
 txt(47,17,860,32,p['name'][:18]+'   /   '+p['topic'][:9]+'   /   '+badge,19,accent,True,p.get('discussion'))
 txt(946,17,300,32,f'{period}   {i+1+bool(draft):02} / {len(ps)+bool(draft):02}',17,muted)
 txt(46,56,1180,45,p['headline'],min(32,max(18,1115//max(1,len(p['headline'])))),ink,True)
 title=textwrap.wrap(p['title'],width=110)
 txt(47,98,1180,45,'\n'.join(title),17 if len(title)>1 else 18,muted,False,url)
 path=out/(p['id']+'.jpg');a,b=Image.open(path).size;scale=min(630/a,346/b)
 slide.shapes.add_picture(str(path),u(354-a*scale/2),u(332-b*scale/2),u(a*scale),u(b*scale)).click_action.hyperlink.address=src
 md+=['## '+p['name']+' · '+p['headline'],'',p['title'],'',('['+badge+']('+p['discussion']+')' if p['hot'] else badge),'']
 for key,label,y in [('problem','问题',153),('method','解决方案',314),('result','实验结果',477),('why','值得关注',516)]:
  x=47 if key=='why' else 704
  lines=wrap(p[key]);size=20
  if len(lines)>4:
   size=17;lines=textwrap.wrap(p[key],width=28)
  assert len(lines)<=5, (key,p[key])
  txt(x,y,530,30,label,20,accent,True)
  txt(x,y+35,545,len(lines)*(27 if size==20 else 22),'\n'.join(lines),size)
  md+=[f'**{label}**　'+p[key],'']
 txt(47,656,460,40,'Hugging Face 本期快照 · 点击查看社区讨论' if p['hot'] else '研究数据来自论文作者，未经独立复现。',17,accent,False,p.get('discussion'))
 for j,(k,v) in enumerate(p['links'].items()):txt([520,754,891,1040][j],656,201,40,k,18,accent,True,v)
 md+=[' · '.join(f'[{k}]({v})' for k,v in p['links'].items()),'']
 if draft:
  slide.notes_slide.notes_text_frame.text='模型选图说明：'+p['reason']+'\n待核对的模型引文：'+p['quote']+'\n'+src
if draft:
 for g in prs.slides[0].shapes:
  if g.shape_type!=6:continue
  for sh in g.shapes:
   if sh.has_text_frame and sh.text.strip().isdigit():
    target=prs.slides[int(sh.text.strip())-1]
    for t in g.shapes:
     if t.has_text_frame:t.click_action.target_slide=target
    break
prs.save(out/'papers.pptx')
(out/'papers.md').write_text('\n'.join(md))
points=[[403,139,137,71],[293,314,129,282],[415,409,129,397],[406,573,148,644],
        [589,147,857,71],[710,309,870,282],[590,397,870,397],[607,567,850,644],
        [363,230,140,178],[659,230,860,178],[315,487,136,524],[683,485,862,524]]
def b64(file):return base64.b64encode(file.read_bytes()).decode()
for p in ps:
 p['jpg']='data:image/jpeg;base64,'+b64(out/(p['id']+'.jpg'))
app=Path('code/app.html').read_text().replace('__PERIOD__',period).replace('__POINTS__',json.dumps(points)).replace('__PAPERS__',json.dumps(ps,ensure_ascii=False).replace('<',r'\u003c')).replace('__FILES__',json.dumps({ext:b64(out/('papers.'+ext)) for ext in ['md','pptx']}))
if draft:
 app=app.replace('本周论文星球','本周论文星球 · 模型初稿').replace('实验结果来自论文作者，未经独立复现。','模型自动选图与解读，结果和裁图未经人工审核。')
(out/'index.html').write_text(app)
svg=['''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1160 680" width="1160" height="680">
<title>AI 论文观测站</title>
<style>text{font-family:"Noto Sans CJK SC","Microsoft YaHei",sans-serif;fill:#e6f5ff}.pulse{transform-box:fill-box;transform-origin:center;animation:ping 2.8s infinite ease-out}.cloud{transform-origin:580px 340px;animation:spin 120s linear infinite}@keyframes spin{to{transform:rotate(360deg)}}@keyframes ping{0%{opacity:1;transform:scale(.55)}100%{opacity:0;transform:scale(2.4)}}@media(prefers-reduced-motion:reduce){.pulse,.cloud{animation:none}}</style>
<defs><radialGradient id="bg"><stop stop-color="#12375a"/><stop offset=".68" stop-color="#10223b"/><stop offset="1" stop-color="#050c19"/></radialGradient><radialGradient id="rim"><stop stop-color="#0a1d30"/><stop offset=".77" stop-color="#194d72"/><stop offset=".87" stop-color="#1c7292" stop-opacity=".6"/><stop offset="1" stop-color="#2f8bfd" stop-opacity="0"/></radialGradient></defs>
<rect width="1160" height="680" fill="url(#bg)" rx="20"/>
<circle cx="580" cy="340" r="305" fill="url(#rim)"/>''']
rng=random.Random(43)
def dots(pts,color,w):
 svg.append(f'<path stroke="{color}" stroke-width="{w}" stroke-linecap="round" d="'+''.join('M%d %dh.1'%(x,y) for x,y in pts)+'"/>')
dots([(rng.randrange(1160),rng.randrange(680)) for _ in range(510)],'#487ba3',1.3)
svg.append('<g class="cloud">')
cloud=[[],[],[]]
for i in range(10200):
 y=1-2*(i+.5)/10200;t=i*2.399963;z=math.cos(t);x=math.sqrt(1-y*y)*math.sin(t)
 r=260*(.982+.03*rng.random()+.022*math.sin(6*t+12*y))
 cloud[0 if z<0 else 1 if math.sin(5*t+5*y+2*math.sin(y*8))<.15 else 2].append((580+x*r,340+y*r))
for a,c,w in zip(cloud,['#2a638f','#5aa5df','#7df3e3'],[1.1,1.55,2.1]):dots(a,c,w)
svg.append('</g>')
for angle in [-16,23]:svg.append(f'<ellipse cx="580" cy="340" rx="412" ry="123" fill="none" stroke="#63bedb" stroke-opacity=".48" transform="rotate({angle} 580 340)"/>')
svg.append(f'<text x="40" y="53" font-size="25" font-weight="bold">AI 论文观测站</text><text x="1120" y="53" text-anchor="end" font-size="18">{period}</text>')
for i,(p,(x,y,lx,ly)) in enumerate(zip(ps,points)):
 x+=80;y=round(340+(y-355)*.91);ly=round(340+(ly-355)*.88)
 left=lx<500;lx=255 if left else 904
 color="#ffb461" if p["hot"] else "#76ffdc"
 svg.append(f'''<path d="M{x} {y}L{lx+35 if left else lx-35} {ly}H{lx}" stroke="{color}" stroke-width="1.5" fill="none"/>
 <circle cx="{x}" cy="{y}" r="12" opacity=".34" fill="{color}"/><circle cx="{x}" cy="{y}" r="6" fill="{color}"/>
 <circle class="pulse" style="animation-delay:-{i*.45}s" cx="{x}" cy="{y}" r="12" fill="none" stroke="{color}" stroke-width="2"/>
 <text x="{lx-14 if left else lx+14}" y="{ly+8}" text-anchor="{'end' if left else 'start'}" font-size="21" font-weight="bold" style="fill:{color}">{html.escape(p['name'])}</text>''')
svg.append(f'<text x="580" y="648" text-anchor="middle" font-size="19" style="fill:#81f4d5">●  研究精选 {nsel}　 <tspan style="fill:#ffb461">●  社区热门 {nhot}</tspan>　 <tspan style="fill:white">点击进入交互版</tspan></text></svg>')
(out/'planet.svg').write_text('\n'.join(svg))
