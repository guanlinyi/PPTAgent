"""Rehydrate the reviewed snapshot and reject changed papers before extracting fixed rectangles."""
from pathlib import Path
import json,hashlib,subprocess
for k,m in json.load(open('input/meta.json')).items():
 if k=="41450": continue
 path=Path('input',k+'.pdf')
 if not path.exists():
  subprocess.run(['curl','-fsSL','--retry','2','https://arxiv.org/pdf/'+m['id'],'-o',str(path)],check=True)
 if hashlib.sha256(path.read_bytes()).hexdigest()!=m['sha256']:
  raise ValueError(f'{k} PDF changed, review the source figure again')
