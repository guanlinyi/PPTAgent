from pathlib import Path
import os,json
from pptx import Presentation
from pptx.util import Pt
from pptx.enum.shapes import MSO_SHAPE,MSO_CONNECTOR
from pptx.enum.text import MSO_ANCHOR,PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.oxml.xmlchemy import OxmlElement
os.chdir(Path(__file__).resolve().parents[1])
Path('output').mkdir(exist_ok=True)
prs=Presentation('../2026-12-29_explainer/output/AI-weekly-explained.pptx')
meta=json.load(open('../2026-12-29_source-figures/input/meta.json'))
ink='102635';teal='006955';gray='475F6D';white='FFFFFF'
rgb=RGBColor.from_string
def u(v):return round(v*9525)
def box(x,y,w,h,label,size,color=ink,b=False,bg=None,center=False):
 if bg:
  sh=slide.shapes.add_shape(MSO_SHAPE.RECTANGLE,*map(u,[x,y,w,h]))
  sh.fill.solid();sh.fill.fore_color.rgb=rgb(bg);sh.line.fill.background();sh.shadow.inherit=False
 else:sh=slide.shapes.add_textbox(*map(u,[x,y,w,h]))
 tf=sh.text_frame;tf.word_wrap=False;tf.auto_size=None;tf.vertical_anchor=MSO_ANCHOR.MIDDLE
 tf.margin_left=tf.margin_top=tf.margin_bottom=tf.margin_right=0
 p=tf.paragraphs[0];p.alignment=PP_ALIGN.CENTER if center else PP_ALIGN.LEFT
 p.space_before=p.space_after=Pt(0)
 r=p.add_run();r.text=label;r.font.name='Microsoft YaHei';r.font.size=Pt(.75*size);r.font.bold=b;r.font.color.rgb=rgb(color)
 ea=OxmlElement('a:ea');ea.set('typeface','Microsoft YaHei');r._r.get_or_add_rPr().append(ea)
 return sh
def line(x,y,x2,y2):
 l=slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,*map(u,[x,y,x2,y2]));l.line.color.rgb=rgb('A4BABC');l.line.width=Pt(1.25)
titles=[
'视频空间理解：Uspace 边看边重建房间，等目标出现再回答方位',
'机器人控制：OneFlow 并行调整动作，让机械臂更快回击冰球',
'大模型压缩：Nested-MoE 按重要性筛选专家，降低显存需求',
'桌面助手：WorkX 把部分请求交给本地模型，省了费用也损失了精度',
'网页开发评测：AI 试过网站操作，仍难复现保存数据等功能',
'游戏开发评测：AI 完成新需求后，近半数受测版本仍有旧功能未达标']
titles[3]='桌面助手：WorkX 用本地模型分担请求，云端费用和任务评分同时下降'
ids='41456 37079 37744 36899 39766 41291'.split()
front=prs.slides.add_slide(prs.slide_layouts[0])
for j,k in enumerate(ids):
 slide=prs.slides[j];m=meta[k]
 shs=[s for s in slide.shapes if s.has_text_frame]
 shs[0].click_action.target_slide=front
 shs[1].text_frame.paragraphs[0].runs[0].text=f'2026.12.22 – 12.28      {j+2:02} / 08'
 s=shs[2];s._element.getparent().remove(s._element)
 box(52,48,1192,43,titles[j],30,ink,True)
 box(54,92,90,28,'论文原题',18,teal,True)
 box(148,92,1090,28,m['title'],19,gray).click_action.hyperlink.address='https://arxiv.org/abs/'+m['id']
 for s in shs[4:]:s.top+=u(12)
slide=prs.slides[6]
for s in slide.shapes[0].shapes:
 if s.has_text_frame and s.text.startswith('07 /'):s.text_frame.paragraphs[0].runs[0].text='08 / 08'
 if s.has_text_frame and '三个值得' in s.text:s.text_frame.paragraphs[0].runs[0].text='六篇论文的复测问题与资料索引'
slide=front
box(48,20,900,35,'AI 热点前瞻     /     研究方向总览',20,teal,True)
box(939,20,300,35,'2026.12.22 – 12.28      01 / 08',18,gray)
box(50,57,1160,48,'AI 研究地图  |  本周六篇论文覆盖四个方向',30,ink,True)
groups=[
('基础方法',['贝叶斯概率更新','强化学习','优化算法']),
('大模型',[('多模态理解',2),('模型压缩',4),'长上下文建模']),
('视觉与空间',[('三维重建',2),('空间推理',2),'目标检测']),
('内容生成',['图像生成','视频生成','三维生成']),
('机器人',[('动作生成',3),'轨迹预测','路径规划']),
('智能体',[('端云协同',5),('网页开发评测',6),('游戏开发评测',7)])]
line(640,188,640,213);line(140,213,1140,213)
box(500,138,280,51,'人工智能研究方向',23,white,True,ink,True)
for i,(g,items) in enumerate(groups):
 x=40+200*i
 line(x+100,213,x+100,242)
 line(x+7,281,x+7,544)
 box(x+6,239,188,53,g,23,ink,True,'DBE7E8',True)
 for r,it in enumerate(items):
  y=325+r*96
  line(x+7,y+27,x+25,y+27)
  active=isinstance(it,tuple)
  label=it[0]+f'  {it[1]:02}' if active else it
  node=box(x+23,y,172,54,label,18.5,white if active else gray,active,teal if active else 'F0F3F4',True)
  if active:node.click_action.target_slide=prs.slides[it[1]-2]
line(46,606,1234,606)
box(48,631,135,41,'本期涉及',19,white,True,teal,True)
box(199,631,424,41,'数字为页码，点击绿色模块可跳转。',19,ink)
box(653,631,135,41,'本期未涉及',19,gray,False,'F0F3F4',True)
box(805,631,440,41,'图中仅列部分方向，一篇论文可跨多个模块。',18,gray)
front.notes_slide.notes_text_frame.text='本图按研究主题组织。第 2 页 Uspace 同时涉及多模态理解、三维重建与空间推理。机器人动作生成直接输出控制动作，轨迹预测则常用于预测其他物体接下来的运动。'
for sh in front.shapes:
 for ref in sh._element.xpath('.//a:effectRef'):ref.set('idx','0')
order=prs.slides._sldIdLst;order.insert(0,order[-1])
prs.save('output/AI-weekly-map.pptx')
