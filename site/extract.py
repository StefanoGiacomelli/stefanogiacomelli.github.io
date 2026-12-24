from pathlib import Path
import re, json,base64,html
from html import escape as esc
from os import environ
source=Path(environ['CV_SOURCE'])
cv=(source/'main.tex').read_text()
bib=(source/'publications.bib').read_text()
def groups(src,n,start=0):
    out=[]
    for i in range(n):
        while start<len(src) and src[start].isspace():start+=1
        assert src[start]=='{',src[start:start+90]
        b=start+1;level=1
        while level:
            start+=1
            if src[start-1]=='\\':continue
            if src[start]=='{':level+=1
            if src[start]=='}':level-=1
        out.append(src[b:start]);start+=1
    return out
def macros(cmd,n,src=cv):
    for match in re.finditer(r'(?m)^\\'+cmd+r'\b',src):
        yield groups(src,n,match.end())
def clean(s):
    s=s.strip().replace(r'\\',' · ').replace('~',' ').replace(r'\ldots','…').replace(r"\'e","é").replace(r"\'n","ń").replace(r'\&','&').replace(r'\#','#').replace(r'\_','_').replace(r'\%','%').replace('--','–').replace(chr(96)*2,"“").replace("''","”").replace("'",'’')
    s=re.sub(r'\\(?:emph|textit|textbf|texttt)\b','',s).replace('{','').replace('}','')
    return ' '.join(s.split())
def urls(s):
    return [x.replace('\\_','_').replace('\\&','&') for x in re.findall(r'\\href\{(https://[^}]+)\}',s) if 'sharepoint.com' not in x]
cats={}
for cat,ids in macros('addtocategory',2):
    for i in ids.replace('%','').split(','):cats[i.strip()]=cat[3:]
papers=[]
for m in re.finditer(r'@(\w+)\{([^,]+),',bib):
    kind,id=m.groups()
    chunk=bib[m.end():].split('@')[0]
    fields={f[1]:clean(groups(chunk,1,f.end())[0]) for f in re.finditer(r'(?m)^\s*(\w+)\s*=\s*(?=\{)',chunk)}
    a=[]
    for name in fields['author'].split(' and '):
        sur,first=name.split(', ')
        a.append(' '.join(t[0]+'.' for t in first.split())+' '+sur)
    ty=cats[id]
    if ty=='other':
        ty='data' if fields.get('publisher')=='Zenodo' else 'preprints' if fields.get('publisher')=='arXiv' or 'at2seld' in id else 'posters'
    doi=fields.get('doi','')
    place=next((fields[k] for k in ['journal','booktitle','note','publisher'] if k in fields),'arXiv')
    papers.append(dict(id=id,t=fields['title'],a=', '.join(a),y=fields['year'],k=ty,p=place,d=doi,url='https://doi.org/'+doi if doi else fields.get('url','')))
assert len(papers)==len(cats) and len(papers)>0
assert len({i['d'] for i in papers if i['d']})==sum(bool(i['d']) for i in papers), 'Verifica DOI duplicati'
arts=[]
for idx,(event,date,place,details) in enumerate(macros('cvArtisticEntry',4)):
    desc=dict(groups(details,2,m.end()) for m in re.finditer(r'\\cvArtisticField',details))
    arts.append(dict(t=clean(event),y=clean(date),p=clean(place),w=clean(desc.get('Work',desc.get('Programme',''))),c=clean(desc['Contribution']),url=next(iter(urls(details)),'')))

def rows(cmd,n=4):
    return [(clean(x[0]),clean(x[1]),urls(x[-1])) for x in macros(cmd,n)]
res,award=rows('cvResearchEntry'),rows('cvAwardEntry',5)

def check_keys(items, name):
    if not items or len(items) != len(set(items)):
        raise ValueError(f"{name} missing or duplicate")
check_keys([a['t']+'|'+a['y'] for a in arts],'Event and date')
check_keys([r[0] for r in res], 'Project')
check_keys([a[0] for a in award], 'Award')
check_keys([p['id'] for p in papers], 'BibTeX key')
def warn(message):
    print("Review:",message.replace('\n',' ').replace('\r',' '))
