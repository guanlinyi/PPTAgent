from pathlib import Path
from html import escape
import sys
p=Path(sys.argv[1])
ink='#102635';paper='#F8F8F3';white='#FFFFFF';muted='#475F6D';mint='#9CF3CE';teal='#006955';red='#BD4222';orange='#FF946C';line='#BDCBCB';dim='#B2C9D1'
notes=[]
def start(i,bg=paper):
 global a,n
 n=i
 role={1:'cover',7:'ending'}.get(n,'content')
 a=[f'<svg xmlns="http://www.w3.org/2000/svg" lang="zh-CN" data-pptx-page-role="{role}" font-family="Arial, Microsoft YaHei" width="1280" height="720" viewBox="0 0 1280 720">',f'<rect id="paper" data-pptx-role="background" x="0" y="0" width="1280" height="720" fill="{bg}"/>']
def block(key,x,y,w,h):
 if len(a)>2:a.append('</g>')
 a.append(f'<g id="{key}" data-pptx-bounds="{x} {y} {w} {h}">')
def t(x,y,s,z=26,c=ink,b=0):
 a.append(f'<text x="{x}" y="{y}" font-size="{z}" fill="{c}" font-weight="{700 if b else 400}">{escape(s)}</text>')
def rect(x,y,w,h,c):
 a.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>')
from figures import figs
import json
meta=json.load(open('input/meta.json'))
order=['41456','37079','37744','36899','39766','41291']
names=['Uspace','OneFlow','Nested-MoE','WorkX','WebsiteBench','3DGameAgentBench']
links=[];boxes=[]
def link(x,y,label,url,c=teal):
 links.append([str(n),label,url])
 t(x,y,label,18,c,1)
def head(i,section,title):
 global key
 key=order[i-1]
 start(i,white)
 block('title',42,10,1200,135)
 t(56,45,'AI 热点前瞻',19,teal,1);t(230,45,section,19,muted);t(1147,45,f'0{i} / 07',18,muted)
 rect(56,64,1168,1,line)
 t(53,123,title,41,ink,1)
def end(box,note):
 k=order[n-1];m=meta[k];page,no,*_=figs[k]
 boxes.append([k,box])
 block('sources',40,645,1200,70)
 rect(56,655,1168,1,line)
 t(56,693,f"{names[n-1]}    /    原论文图 {no}    ·    第 {page} 页",18,muted)
 link(668,693,'论文  '+m['id'],'https://arxiv.org/abs/'+m['id'])
 link(872,693,'GitHub',m['githubRepo'])
 link(991,693,'项目主页',m['projectPage'])
 link(1128,693,'论文原图','https://arxiv.org/pdf/'+m['id']+'#page='+str(page))
 save(note+'\n\n'+m['title']+'\n'+m['githubRepo']+'\n'+m['projectPage']+'\nhttps://arxiv.org/pdf/'+m['id']+'#page='+str(page))
def save(note):
 (p/'svg_output'/f'{n:02}_research.svg').write_text('\n'.join(a+['</g>','</svg>']))
 notes.append(f'# Slide {n}\n\n'+note)
def lines(x,y,ls,z=22):
 for j,s in enumerate(ls):t(x,y+j*36,s,z)
start(1,white)
block('lead',0,0,1280,198)
rect(0,0,1280,191,ink);t(54,85,'AI 热点前瞻',62,white,1);t(936,76,'2026.12.22 — 12.28',28,mint,1)
t(57,151,'本周六篇论文，聚焦实时感知、推理成本和智能体可靠性',29,white)
block('caption',40,556,1200,90)
t(56,606,'Uspace',31,teal,1);t(213,605,'同一个模型边看视频边重建房间，等时钟进入画面后，再回答它在哪里。',25,ink,1)
end([56,209,1168,343],'沿左图从左到右看。模型先暂缓回答，等到时钟出现才报告方位。右下角的点云由视频逐帧预测的深度和相机位姿累积而成。')
head(2,'机器人控制     /     OneFlow','机器人如何用一次前向计算，更新多段动作？')
block('explain',866,160,374,470)
t(889,211,'从左向右看三个时刻',24,teal,1)
lines(889,258,['机器人先执行当前动作的开头，','保留还在去噪的后续动作。','下一帧到来时，模型根据新观测','并行更新这些动作。'],21)
t(887,472,'9.77 ms',54,teal,1)
lines(889,519,['搭配 OneFlow+ 执行引擎后，','GR00T N1.7 生成动作的耗时。','这个数字不含机械臂运动时间。'],20)
end([49,156,806,470],'图中深浅不同的蓝色表示噪声水平。并行处理不同去噪阶段的动作块，可以把多步计算分摊到连续的重规划周期中。复现时要同时测任务成功率和延迟。')
head(3,'模型压缩     /     Nested-MoE','一套专家排序，让同一个模型适配多档显存')
block('caption',40,140,1200,58)
t(56,177,'左图先排出专家的保留顺序，右图再联合训练不同大小的子模型。',24,muted)
block('finding',938,218,298,415)
t(955,257,'Qwen3.5-35B-A3B',23,ink,1)
t(955,300,'专家容量减半后',21,muted)
t(951,389,'45.9%',56,teal,1);t(955,428,'BF16 权重显存降幅',21)
t(951,531,'97.1%',56,teal,1);t(955,571,'相对教师模型的准确率',21)
end([49,199,870,437],'先按删除代价逐个移除专家，再反向得到统一顺序。不同预算使用同一排序的不同长度。97.1% 是准确率的保留比例。部署还需要为缓存及运行时留出显存。')
head(4,'桌面智能体     /     WorkX','本地模型分担请求，省下多少云端用量？')
block('caption',40,143,1200,70)
t(56,176,'路由器逐轮选择本地或云端模型。两者共用会话记录和工作区，切换后可以接着做。',23,muted)
block('results',42,550,1190,96)
t(56,608,'云端 token 减少 42.61%',31,teal,1);t(449,607,'综合均分从 95.53 降至 86.44',27,red,1)
t(956,606,'样本为 9 组模拟多轮对话',20,muted)
end([123,193,1034,364],'对照组全部使用云端推理。42.61% 衡量的是云端 token 用量，预估 API 费用降幅为 38.05%。试点时可以先识别哪些本地任务最容易丢分。')
head(5,'编程智能体     /     WebsiteBench','智能体看过网站操作，为什么还原不了功能？')
block('comment',783,147,452,490)
t(802,201,'以修改个人资料为例',25,teal,1)
lines(802,248,['智能体要试出哪些输入会被拒绝，','还要让用户重新打开页面时，','仍能看到保存后的资料。'])
t(798,426,'89.7%',66,ink,1)
lines(802,476,['在智能体已经探索过的有状态流程中，','仍有这么多未能成功复现。'],21)
t(802,600,'验收时，保存后再打开页面检查一次。',21,teal,1)
end([54,145,703,495],'研究覆盖 70 个网站。89.7% 的分母是已探索过的有状态工作流。仅凭这个数字还无法区分智能体误解了规则，还是写错了代码。')
head(6,'编程智能体     /     3DGameAgentBench','新需求全部通过测试，旧功能还剩多少？')
block('result',44,140,1200,76)
t(56,180,'研究者复测了 53 个通过末轮测试的版本，发现其中 25 个仍有旧需求未满足。',23,muted)
block('conclusion',45,559,1190,86)
t(56,610,'读左图第一行',22,teal,1);t(258,610,'16 个全部通过',25,teal,1);t(526,610,'12 个结果未定',25,muted,1);t(802,610,'25 个至少有一项失败',25,red,1)
end([124,203,1032,359],'53 个版本来自十款游戏。25 个版本在交付时未能满足至少一项仍生效的旧要求，不能由此断定所有失败都是这次改动引入的。建议每轮保留仍然有效的验收用例。')
start(7,ink)
block('title',40,23,1200,140)
t(56,62,'AI 热点前瞻     /     研究索引',20,mint,1);t(1147,62,'07 / 07',18,dim)
t(54,134,'六篇论文，三个值得复测的问题',43,white,1)
for i,(k,name,question) in enumerate(zip(order,names,['画面信息不足时，模型能等多久？','生成动作更快，任务成功率能否保持？','专家减半，自己的任务会掉多少分？','哪些请求交给本地模型最划算？','页面重开后，保存的数据还在吗？','改完新功能，旧测试还过得去吗？'])):
 y=222+72*i;m=meta[k]
 block('topic'+str(i),40,y-45,1200,66)
 rect(56,y-39,1168,1,'#406070')
 if i%2==0:t(56,y,['实时响应','部署成本','功能验收'][i//2],20,mint,1)
 t(200,y,name,20,white,1);t(442,y,question,20,white)
 link(866,y,m['id'],'https://arxiv.org/abs/'+m['id'],mint);link(1010,y,'GitHub',m['githubRepo'],mint);link(1128,y,'项目主页',m['projectPage'],mint)
block('credit',40,625,1200,75)
t(56,669,'选自 Hugging Face 每日论文榜，按首次发表日期筛选。数据来自作者报告，尚未独立复现。',18,dim)
save('点击编号查阅论文，点击 GitHub 或项目主页查看实现和演示。各研究的任务、硬件和评价口径不同，不宜横向排名。')
(p/'notes/total.md').write_text('\n\n---\n\n'.join(notes))
(p/'layout.json').write_text(json.dumps([boxes,links]))
