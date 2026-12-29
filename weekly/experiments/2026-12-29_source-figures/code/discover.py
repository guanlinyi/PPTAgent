"""Collect a candidate pool separately from the reviewed snapshot."""
import argparse,json,datetime as dt,subprocess
from pathlib import Path
a=argparse.ArgumentParser()
a.add_argument('end',type=dt.date.fromisoformat)
args=a.parse_args()
base=Path('input')/args.end.isoformat()
base.mkdir(parents=True,exist_ok=True)
start=args.end-dt.timedelta(days=6)
pool={}
for j in range(7):
 day=start+dt.timedelta(days=j)
 if day.weekday()>4:continue
 f=base/f'{day}.json'
 subprocess.run(['curl','-fsSL','--retry','2','https://huggingface.co/api/daily_papers?date='+str(day),'-o',str(f)],check=True)
 for row in json.loads(f.read_text()):
  p=row['paper']
  if p.get('githubRepo') and str(start)<=p['publishedAt'][:10]<=str(args.end):
   pool[p['id']]={k:p.get(k) for k in ['id','title','summary','publishedAt','upvotes','githubRepo','projectPage']}
(base/'pool.json').write_text(json.dumps(sorted(pool.values(),key=lambda p:p['upvotes'] or 0,reverse=True),indent=2,ensure_ascii=False))
