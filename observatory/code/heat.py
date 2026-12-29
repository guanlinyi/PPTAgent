"""Freeze a public, reproducible HF Daily Papers snapshot for an edition."""
import datetime as dt,json,subprocess,sys
from pathlib import Path
def snapshot(end, source=None):
 start=end-dt.timedelta(days=6)
 pool={}
 for n in range(7):
  day=start+dt.timedelta(days=n)
  if day.weekday()>=5:continue
  data=(source/f'{day.day:02}.json').read_bytes() if source else subprocess.check_output(['curl','-fsSL','--retry','2','https://huggingface.co/api/daily_papers?date='+str(day)])
  for x in json.loads(data):
   p=x['paper']
   if str(start)<=p['publishedAt'][:10]<=str(end):
    pool[p['id']]=[int(p['upvotes']),int(x['numComments'])]
 return dict(source='https://huggingface.co/papers/date/',start=str(start),end=str(end),metrics=dict(sorted(pool.items())))
def ranking(s):
 entries=s['metrics']
 if not entries:raise ValueError('Empty paper pool')
 # Require both indicators to rank in the first decile. Break ties by votes.
 limit=(len(entries)+9)//10
 eligible=[]
 for k,(v,c) in entries.items():
  if v>0 and c>0 and sum(a>v for a,b in entries.values())<limit and sum(b>c for a,b in entries.values())<limit:
   eligible.append(k)
 return sorted(eligible,key=lambda k:(-entries[k][0],-entries[k][1],k))[:4]
def select(papers,s):
 hot=ranking(s);byid={p['id']:p.copy() for p in papers if p.get('reviewed')}
 if len(byid)!=sum(bool(p.get('reviewed')) for p in papers):raise ValueError('Duplicate article')
 picked=[k for k,p in byid.items() if p['selected']]
 for k in hot:
  if k not in byid:raise ValueError('Needs review before publication: '+k)
  if k not in picked:picked.append(k)
 for k in picked:
  p=byid[k];p['hot']=k in hot
  p['group']='研究精选 + 社区热门' if p['selected'] and p['hot'] else ('社区热门' if p['hot'] else '研究精选')
  if p['hot']:p['votes'],p['comments']=s['metrics'][k]
 return [byid[k] for k in picked]
if __name__=='__main__':
 s=snapshot(dt.date.fromisoformat(sys.argv[1]),Path(sys.argv[2]) if len(sys.argv)>2 else None)
 print([(k,s['metrics'][k]) for k in ranking(s)])
 print(len(s['metrics']))
 Path('input/heat.json').write_text(json.dumps(s,ensure_ascii=False,sort_keys=True)+'\n')
