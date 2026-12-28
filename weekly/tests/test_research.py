import io,json,os,runpy,sys,tempfile
from datetime import datetime,timedelta,timezone
from pathlib import Path
from unittest.mock import patch

def test_research():
    d=json.loads(Path('weekly/input/2026-12-27.json').read_text())
    d['end']=str(datetime.now(timezone.utc).date()-timedelta(days=1))
    for r in d['topics']: r[8]=d['end']
    response={'output':[{'action':{'sources':[{'url':r[-1]} for r in d['topics']]}},{'content':[{'type':'output_text','text':json.dumps(d)}]}]}
    with tempfile.TemporaryDirectory() as folder:
        dest=Path(folder)/'brief.json'
        with patch.object(sys,'argv',['research',str(dest)]), patch.dict(os.environ,OPENAI_API_KEY='test'),patch('urllib.request.urlopen',return_value=io.BytesIO(json.dumps(response).encode())):
            runpy.run_path('weekly/code/research.py')
        assert json.loads(dest.read_text())==d

if __name__=='__main__':test_research()
