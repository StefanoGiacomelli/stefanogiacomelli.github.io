"""Aggiorna solo i conteggi pubblici. In caso di errore conserva l'ultimo file."""
import json
from urllib.request import urlopen
from pathlib import Path
from email.utils import parsedate_to_datetime
from datetime import datetime,timezone

out=Path(__file__).with_name('github.json')
url='https://api.github.com/users/StefanoGiacomelli/repos?per_page=100&type=owner'
with urlopen(url,timeout=20) as res:
    date=parsedate_to_datetime(res.headers['date']) if 'date' in res.headers else datetime.now(timezone.utc)
    values={r['name']:[r['stargazers_count'],r['forks_count']] for r in json.load(res)
            if not r['private'] and r['owner']['login'].lower()=='stefanogiacomelli'}
if not values or not all(type(a) is int and a>=0 for pair in values.values() for a in pair):
    raise ValueError('Risposta GitHub incompleta')
if out.exists():
    old=json.loads(out.read_text())
    if not values.keys()>=old['values'].keys() or date<datetime.fromisoformat(old['date']):
        raise ValueError('Controllare la data e i repository mancanti prima di sostituire i dati')
tmp=out.with_suffix('.tmp')
tmp.write_text(json.dumps({'date':date.isoformat(),'values':values},indent=2))
tmp.replace(out)
print(len(values),'repository verificati')
