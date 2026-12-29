from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import MSO_ANCHOR
from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parents[1])
Path('output').mkdir(exist_ok=True)
prs=Presentation('../2026-12-29_source-figures/output/AI-weekly.pptx')
pages=[
('空间感知','Uspace','镜头还没拍到时钟，AI 能等一等再回答吗？',
'先看下排虚线框，模型在等时钟出现。\n再看最右一帧，模型给出方位，右下角是它重建的房间。',
'用户边走边问“时钟在哪儿？”\n如果镜头还没扫到时钟，模型立刻\n回答，就只能猜一个方向。',
'模型一边看视频，一边根据物体距离\n和镜头位置拼出房间的三维地图。\n等时钟出现，再告诉用户它在哪里。',
'在 Stream3D-Bench 测试中，模型\n判断该等还是该答的准确率为 96.1%。\n这个指标只衡量回答时机。'),
('机器人控制','OneFlow','怎样让机器人赶在冰球滑走前出手？',
'横向看连续三个时刻。深色方块代表还在调整的动作，\n下方的 Execute 表示机器人此刻实际执行的动作。',
'冰球一直在动。如果机械臂每看到\n一帧新画面，都从头规划整套动作，\n等它挥杆时，球可能已经滑过去了。',
'机器人先执行动作的开头，保留\n后续计划。新画面一到，模型就能\n同时修正接下来几段动作。',
'研究者让同一款机器人模型回击冰球。\n使用 OneFlow+ 后，回击率从 6%\n升至 66%，约每三球能打回两球。'),
('模型压缩','Nested-MoE','显卡装不下大模型，能只保留最有用的部分吗？',
'左图给模型里的“专家”排序，右图用同一份排序训练大小不同的版本。\n小版本保留的专家，大版本也会保留。',
'这类模型把计算分给许多叫作“专家”\n的小模块。每次只用到其中几个，\n但把它们全部装进显卡仍要占用显存。',
'研究者逐个测试去掉哪些专家对输出\n影响最小，再按重要性排序。显存越少，\n就越优先保留排在前面的专家。',
'在 Qwen3.5-35B-A3B 上，专家减半后，\n存放模型权重所需的显存少了 45.9%，\n平均准确率仍达到原模型的 97.1%。'),
('桌面助手','WorkX','让电脑自己处理部分请求，能省多少钱？',
'看右侧的两条路径。绿色代表在自己的电脑上运行，紫色代表交给云端。\n两边都能读到同一份对话记录和工作文件。',
'如果每轮都调用云端模型，简单的\n文件操作也要付费。全交给本地模型，\n它又可能做不好复杂任务。',
'助手每轮先判断任务类型和难度，\n再决定由本地还是云端处理。双方\n共用工作记录，换模型也能接着做。',
'在 9 组模拟对话中，预计云端费用\n从 19.54 美元降到 12.11 美元。代价是\n综合评分从 95.53 分降到 86.44 分。'),
('编程智能体','WebsiteBench','AI 能照着做出网页，点完“保存”也管用吗？',
'沿中间一行从左往右看。先试用原网站，再让 AI 仿做，最后检查数据能否保存。',
'仿做个人资料页时，按钮长得一样，\n不代表功能也一样。比如改完昵称，\n重新打开页面，名字会不会变回去？',
'研究者让 AI 通过浏览器试用原网站，\n再独立写出一个可运行的版本。随后\n用隐藏测试检查操作结果能否保留。',
'在 AI 已经试过、需要记住操作结果的\n流程中，仍有 89.7% 没能正确复现。\n这类功能只看截图很难验收。'),
('编程智能体','3DGameAgentBench','AI 改好了游戏的新功能，旧功能还能用吗？',
'看左图第一行。绿色表示旧测试全部通过，灰色表示尚无定论，\n红色表示至少有一项旧测试失败。三种颜色合起来对应 53 个版本。',
'假设先让 AI 加入冲刺，再让它修改\n体力消耗。只检查体力扣得对不对，\n就可能漏掉冲刺键已经失灵的问题。',
'研究者让 AI 分多轮修改游戏。交付时，\n除了检查最后一轮的新需求，还重跑\n之前仍然有效的测试。',
'53 个通过末轮测试且可复测的版本中，\n25 个至少有一项旧测试失败，16 个\n全部通过，另外 12 个结果尚未确定。')]
ink='102635';teal='006955';gray='475F6D'
def txt(x,y,w,content,size,color=ink,bold=False,leading=33):
 sh=slide.shapes.add_textbox(*[round(i*9525) for i in (x,y,w,leading*len(content.splitlines())+3)])
 tf=sh.text_frame;tf.word_wrap=False;tf.auto_size=None;tf.vertical_anchor=MSO_ANCHOR.TOP
 tf.margin_left=tf.margin_top=tf.margin_bottom=tf.margin_right=0
 for j,line in enumerate(content.splitlines()):
  p=tf.add_paragraph() if j else tf.paragraphs[0]
  p.line_spacing=Pt(leading*.75);p.space_after=p.space_before=Pt(0)
  r=p.add_run();r.text=line;r.font.name='Microsoft YaHei';r.font.size=Pt(size*.75);r.font.bold=bold;r.font.color.rgb=RGBColor.from_string(color)
  from pptx.oxml.xmlchemy import OxmlElement
  ea=OxmlElement('a:ea');ea.set('typeface','Microsoft YaHei');r._r.get_or_add_rPr().append(ea)
for i,(section,name,title,cap,*paragraphs) in enumerate(pages,1):
 slide=prs.slides[i-1]
 for sh in list(slide.shapes):
  if sh.name=='sources':continue
  if sh.name.startswith('Picture'):
   a,b=sh.image.size;scale=min(680/a,458/b);w=a*scale;h=b*scale
   y=128+(458-h)*.5
   sh.left,sh.top,sh.width,sh.height=[round(v*9525) for v in (48+(680-w)/2,y,w,h)]
  else:sh._element.getparent().remove(sh._element)
 txt(53,18,810,'AI 热点前瞻     /     '+section+'     /     '+name,19,teal,True,28)
 txt(939,18,300,'2026.12.22 – 12.28      '+str(i).zfill(2)+' / 07',18,gray,False,28)
 txt(51,55,1170,title,32,ink,True,46)
 txt(55,y+h+17,692,cap,17,gray,False,25)
 for j,para in enumerate(paragraphs):
  top=124+j*175
  txt(770,top,453,['问题','解决方案','实际效果' if i<=4 else '测试结果'][j],21,teal,True,30)
  txt(770,top+38,460,para,22,ink,False,34)
prs.save('output/AI-weekly-explained.pptx')
