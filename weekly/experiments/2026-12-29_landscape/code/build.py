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
prs=Presentation('../2026-12-29_field-map/output/AI-weekly-map.pptx')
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
import pymupdf as f
urls={a:b for a,b in (s.split() for s in Path('input/urls').read_text().splitlines())}
source=f.open('input/wipo')
source[54].get_pixmap(clip=f.Rect(55,394,511,793),matrix=f.Matrix(4,4)).save('output/wipo.png')
def walk(group):
 for s in group.shapes:
  if s.shape_type==6:yield from walk(s)
  else:yield s
for sld in prs.slides:
 for sh in walk(sld):
  if sh.has_text_frame and sh.text.endswith('/ 08'):
   for r in sh.text_frame.paragraphs[0].runs:r.text=r.text.replace('/ 08','/ 10')
front=prs.slides[0];detail=prs.slides.add_slide(prs.slide_layouts[0]);refs=prs.slides.add_slide(prs.slide_layouts[0])
for s in list(front.shapes):s._element.getparent().remove(s._element)
def head(no,kind,title):
 box(44,14,870,32,'AI 热点前瞻     /     '+kind,19,teal,True).click_action.target_slide=front
 box(942,14,304,32,f'2026.12.22 – 12.28      {no:02} / 10',18,gray)
 box(42,50,1190,45,title,31,ink,True)
def node(x,y,w,h,label,size=19,bg='EEF3F4'):
 act=isinstance(label,tuple)
 name=label[0]+f'   {label[1]:02}' if act else label
 sh=box(x,y,w,h,name,size,white if act else ink,act,teal if act else bg,True)
 if act:sh.click_action.target_slide=prs.slides[label[1]-1]
def arrow(x,y,w):
 box(x,y,w,38,'→',23,gray,False,None,True)
slide=front
head(1,'技术全景','AI 技术全景图   |   从输入数据到实际应用')
box(45,101,830,29,'横向箭头表示一种可行的技术组合。同一种方法可以支持多项任务。',18,gray)
box(887,101,365,29,'绿色为本期研究，点击可跳转到对应页。',17,teal,True)
rows=[
['知识库与规则','知识表示与逻辑推理','约束求解与规划','排班与资源调度'],
['传感器观测','贝叶斯更新与状态估计','轨迹预测','自动驾驶风险预警'],
['语音与文本','语音识别与语言模型','语义理解与检索','语音问答助手'],
['图像与视频',('多模态大模型',2),('三维重建与空间推理',2),'室内空间问答'],
['文本或参考图','扩散模型与流匹配','图像、视频或三维生成','设计与内容创作'],
['视觉与机器人状态','流匹配策略',('并行动作生成',3),'机器人实时控制'],
['任务描述与代码','大语言模型与工具调用','代码生成与调试','编程智能体'],
['用户请求与工作记录',('本地与云端模型路由',5),'多轮任务执行','桌面智能助手']]
for j,l in enumerate(['数据输入','模型与方法','任务能力','应用系统']):
 box(44+j*307,145,270,38,l,19,white,True,ink,True)
for i,row in enumerate(rows):
 y=191+i*45
 for j,label in enumerate(row):
  node(44+j*307,y,270,38,label)
  if j<3:arrow(314+j*307,y,37)
for idx,ls in enumerate([['部署与优化','训练与微调',('专家裁剪与蒸馏',4),'量化与推理加速','运行监测'],['评测与风险','安全与隐私','偏差与鲁棒性',('网站功能评测',6),('游戏回归测试',7)]]):
 y=562+idx*45
 for j,name in enumerate(ls):
  if j==0:box(44,y,184,38,name,18,white,True,gray,True)
  else:node(236+(j-1)*252,y,246,38,name,18,'E5ECEE')
box(44,661,734,36,'下方两行适用于多个系统。图中列举代表性路径，未穷举全部 AI 分支。',17,gray)
box(821,661,185,36,'跨领域关系图   09',18,teal,True).click_action.target_slide=detail
box(1040,661,200,36,'分类依据与原图   10',18,teal,True).click_action.target_slide=refs
front.notes_slide.notes_text_frame.text='横向展示可能的技术组合。绿色只标识本期论文的直接研究对象。部署与评测横跨多个系统。分类来源及适用边界见第 10 页。'
slide=detail
head(9,'跨领域关系','AI 系统怎样利用反馈修正下一步行动？')
for i,(title,steps,feedback,caption) in enumerate([
('机器人控制',['相机观察冰球','估计球的位置和速度',('更新动作计划',3),'机械臂挥杆'],'下一帧画面显示冰球的新位置，机器人据此调整动作。','轨迹预测估计球会到哪里，动作生成决定机械臂怎样移动。OneFlow 研究的是后者。'),
('编程智能体',['读取功能需求','生成或修改代码','运行程序与测试','检查结果是否符合要求'],'把失败用例交给智能体，指导下一轮修改。','下方两篇论文评估交付结果。隐藏测试用于验收，开发阶段可用自己的测试来纠错。')]):
 y=114+i*266
 box(44,y,1150,34,title,23,teal,True)
 for j,label in enumerate(steps):
  node(44+307*j,y+47,270,47,label,20)
  if j<3:arrow(314+j*307,y+51,37)
 line(1100,y+95,1100,y+128);line(178,y+128,1100,y+128);line(178,y+111,178,y+128)
 box(329,y+108,622,40,'←   '+feedback,19,teal,True,white,True)
 box(163,y+98,30,39,'↑',23,teal,True,None,True)
 box(44,y+163,1190,36,caption,20,ink)
node(44,590,352,46,('网页能否保存操作结果',6))
node(410,590,352,46,('游戏是否仍满足旧需求',7))
box(44,659,930,36,'两条路径用于说明反馈机制，具体系统可以采用不同的传感器、模型和测试方法。',17,gray)
box(1064,659,170,36,'返回全景图   01',18,teal,True).click_action.target_slide=front
slide=refs
head(10,'分类依据','同一种技术可以用于多个领域，一个系统也可以组合多种技术')
pic=slide.shapes.add_picture('output/wipo.png',u(42),u(117),width=u(557))
pic.click_action.hyperlink.address=urls['wipo']+'#page=55'
box(45,614,580,30,'WIPO 2019 年报告图 3.20，按专利族统计技术与领域的共现。',17,gray)
box(45,645,580,30,'颜色越深，共现数量越多。点击原图可查看完整报告。',17,gray)
for j,(title,k,ref,desc) in enumerate([
('WIPO  ·  人工智能技术趋势','wipo','#page=27','图 1.1 至 1.3 区分技术、功能和应用领域。左图\n展示三者如何交叉，专利数量不能说明技术依赖。'),
('OECD  ·  AI 系统分类框架','oecd','','OECD 列出五个维度。这里选用输入、模型和\n任务输出三个维度，并在右侧补充应用系统。'),
('Russell 与 Norvig  ·  人工智能：现代方法','aima','','参考第 3 至 26 章，补入搜索、知识表示、概率\n推理、决策、学习、视觉和机器人等研究方向。'),
('NIST  ·  AI 风险管理框架 1.0','nist','#page=15','图 2 把评测与验证放进系统生命周期。首页将\n评测与风险单列，便于比较不同系统的可靠性。')]):
 y=116+j*130
 box(640,y,590,36,title,21,teal,True).click_action.hyperlink.address=urls[k]+ref
 for n,t in enumerate(desc.splitlines()):box(640,y+41+n*31,580,30,t,20)
box(643,648,395,36,'绿色标题链接到原文。首页为综合整理。',17,gray)
box(1064,648,170,36,'返回全景图   01',18,teal,True).click_action.target_slide=front
for page in [front,detail,refs]:
 for sh in page.shapes:
  for ref in sh._element.xpath('.//a:effectRef'):ref.set('idx','0')
prs.save('output/AI-landscape.pptx')
