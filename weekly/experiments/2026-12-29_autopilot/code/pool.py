from pathlib import Path
import os,json,datetime as dt,subprocess,re,sys
sys.path.insert(0,'observatory/code')
from heat import ranking
end=dt.date.fromisoformat(os.getenv('END') or str(dt.datetime.now(dt.timezone.utc).date()-dt.timedelta(days=1)))
start=end-dt.timedelta(days=6)
db={}
for i in range(7):
 day=start+dt.timedelta(days=i)
 if day.weekday()>=5:continue
 rows=json.loads(subprocess.check_output(['curl','--max-time','45','--retry','3','-fsSL','https://huggingface.co/api/daily_papers?date='+str(day)]))
 for row in rows:
  p=row['paper'];k=p['id']
  if not re.fullmatch(r'\d{4}\.\d{4,5}',k) or not str(start)<=p['publishedAt'][:10]<=str(end):continue
  if re.search('cryptanaly|lattice attack|exploit generation|malware|biosecurity|pathogen|jailbreak',p['title'],re.I):continue
  db[k]={key:p.get(key) for key in ['id','title','publishedAt','githubRepo','projectPage','upvotes','summary']}
  db[k]['comments']=row.get('numComments') or 0
assert len(db)>=10
metrics={k:[v['upvotes'] or 0,v['comments']] for k,v in db.items()}
heat=dict(start=str(start),end=str(end),metrics=metrics)
hot=ranking(heat)
rest=sorted([k for k in db if k not in hot],key=lambda k:(-metrics[k][0],k))
jobs=[rest[i::4] for i in range(4)]+[[k] for k in hot]
out=Path(os.environ['EXP'])/'output'
out.mkdir(exist_ok=True)
(out/'pool.json').write_text(json.dumps(dict(db=db,heat=heat,jobs=jobs),ensure_ascii=False))
print(len(db),'candidates;',len(hot),'community picks',flush=True)
with open(os.environ['GITHUB_OUTPUT'],'a') as f:print('indices='+json.dumps(list(range(len(jobs)))),file=f)
