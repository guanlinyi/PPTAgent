"""Read the seven completed UTC days. Only validated IDs and aggregate numbers leave this process."""
import datetime as dt,json,re,subprocess
from pathlib import Path
base=Path(__file__).resolve().parents[1]
end=dt.datetime.now(dt.timezone.utc).date()-dt.timedelta(days=1)
start=end-dt.timedelta(days=6)
topics={'推理与规划':r'\breasoning|planning|bayesian','轨迹与预测':r'trajector|forecasting','语音与语言':r'speech|audio|language model|\bllms?\b','空间与视觉':r'3d|spatial|vision|reconstruct','内容生成':r'diffusion|generati(?:ve|on)|synthesis','机器人':r'robot|embodied|manipulation','编程与软件':r'coding|\bcode\b|software|website','智能体':r'agent|tool use'}
pool={}
for i in range(7):
 day=start+dt.timedelta(days=i)
 url='https://huggingface.co/api/daily_papers?date='+day.isoformat()
 rows=json.loads(subprocess.check_output(['curl','-fsSL','--max-time','35','--retry','2',url]))
 if not isinstance(rows,list):raise ValueError(day)
 for row in rows:
  p=row['paper']
  if re.fullmatch(r'\d{4}\.\d{4,5}',p['id']) and str(start)<=p['publishedAt'][:10]<=str(end):
   pool[p['id']]=p
if not pool:raise ValueError('Empty week, retaining previous radar')
rank=sorted(pool.values(),key=lambda p:(-(p.get('upvotes') or 0),p['id']))
out=[f'**{start} 至 {end}** · 论文池 {len(pool)} 篇 · 标题关键词匹配，允许跨方向计数。','','| 关注方向 | 匹配论文数 | 高票候选（arXiv） |','| --- | ---: | --- |']
counts=[]
for topic,pattern in topics.items():
 ids=[p['id'] for p in rank if re.search(pattern,p['title'],re.I)]
 links=' · '.join(f'[{k}](https://arxiv.org/abs/{k})' for k in ids[:3])
 out.append(f'| {topic} | {len(ids)} | {links or "—"} |')
 counts.append(len(ids))
if not sum(counts):raise ValueError('No matches')
readme=base.parent/'README.md'
before,tail=readme.read_text().split('<!-- radar -->')
_,after=tail.split('<!-- /radar -->')
readme.write_text(before+'<!-- radar -->\n'+'\n'.join(out)+'\n<!-- /radar -->'+after)
(base/'output').mkdir(exist_ok=True)
(base/'output/counts.json').write_text(json.dumps(dict(window=[str(start),str(end)],total=len(pool),topics=dict(zip(topics,counts))),ensure_ascii=False,indent=2)+'\n')
