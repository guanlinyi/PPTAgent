import json,urllib.request as u,os,time
def api(endpoint,x=None):
 try:
  return json.load(u.urlopen('http://localhost:11434/api/'+endpoint,json.dumps(x).encode() if x else None,timeout=420))
 except u.HTTPError as e: print(e.read());raise
m=os.environ['MODEL']
print(api('show',{'model':m})['details'],flush=True)
for n in [2048,8192]:
 x=dict(model=m,messages=[dict(role='user',content='简述如何用公开信息检验本周人工智能新闻，给出五条建议。')],stream=False,think='low' if 'gpt-oss' in m else False,options=dict(num_ctx=n,num_predict=100,temperature=0))
 if '2507' in m: x.pop('think')
 r=api('chat',x)
 print('RESULT',m,n,api('ps')['models'][0]['size'],r['eval_count'],round(1e9*r['eval_count']/r['eval_duration'],2),r['message']['content'][:55],flush=True)
