from identity import *
read=lambda name:Path(name).read_text()
mark=read('gh.svg').strip().replace('<svg ','<svg aria-hidden="true" class="gh" ')
arrow='<svg aria-hidden="true" viewBox="0 0 24 24"><path d="M5 19 19 5M5 5h14v14"/></svg>'
def tt(en,it=''):
    return '<span'+(' data-it="'+esc(it)+'"' if it else '')+'>'+esc(en)+'</span>'
def ref(url,label,it='',cls='external'):
    if not url:return ''
    if not url.startswith('https://') or 'sharepoint.com' in url.lower():
        raise ValueError('Invalid external link')
    return f'<a class="{cls}" href="{esc(url)}" target="_blank" rel="noopener noreferrer">{tt(label,it)}{arrow}</a>'
def heading(a,b,ita,itb):
    return '<h3>'+tt(a,ita)+' <em>'+tt(b,itb)+'</em></h3>'
def fold(date,title,caption,info,links='',show=False,strip=''):
    return f'<details class="fold" {"open" if show else ""}><summary><small>{date}</small><div><h4>{title}</h4><p>{caption}</p>{strip}</div><i aria-hidden="true"></i></summary><div class="more"><p>{info}</p><div class="actionlinks">{links}</div></div></details>'
def segment(title,inner,id,desc=''):
    return f'<div class="folio" id="{id}"><div class="column"><div class="booktitle">{title}{desc}</div><div class="entries">{inner}</div></div></div>'
def label(en,it):return '<p class="pre">'+tt(en,it)+'</p>'
base='https://github.com/StefanoGiacomelli/'
projects=json.loads(read('content/projects.json'))
pr=''
for i,(title,dates,aff,fields) in enumerate(macros('cvResearchEntry',4)):
    name,date,links=res[i]
    cfg=projects.get(name)
    if not cfg:
        warn('Project without custom details: '+name)
        cfg={}
    title=clean(title).split(' – ',1)[0].split(' (EAR)')[0] if cfg else name
    org=cfg.get('affiliation',clean(aff))
    link=''
    if cfg:
        for index,(url,caption) in enumerate(cfg['labels'].items()):
            if url in links:
                link+=ref(url,caption)
            else:
                warn('Link no longer in CV for '+name)
            if not index and cfg.get('repo'):
                label_text,github_url=cfg['repo']
                link+=ref(github_url,label_text)
    strip='<div class="partners">'+''.join(image(*q) for q in cfg.get('logos',[]))+'</div>' if cfg else ''
    role=clean(field(fields,'Role'))
    text='<span class="role">'+esc(role)+'</span><span class="original" lang="en">'+desc(fields)+'</span>'
    pr+=fold(tt(date,date.replace(' (ongoing)',' – oggi') if ' (ongoing)' in date else ''),esc(title),esc(org),text,link,not i,strip)
study=segment(heading('Research','Projects','Progetti di','ricerca'),pr,'research','<div id="orb" aria-hidden="true"></div>').replace('<div class="folio" id="research">','<section class="folio" id="research">').removesuffix('</div>')+'</section>'
categories={'journals':('Journal','Rivista'),'conferences':('Conference','Conferenza'),'data':('Dataset','Dataset'),'preprints':('Preprint','Preprint'),'posters':('Poster','Poster'),'demos':('Demo','Demo')}
def filters(choices):
    return '<div class="choices">'+''.join(f'<button type="button" class="choice" data-kind="{k}" aria-pressed="{str(k=="all").lower()}">{tt(en,it)}</button>' for k,(en,it) in choices.items())+'</div>'
def search(id,en,it):
    return f'<div class="search"><svg aria-hidden="true" viewBox="0 0 24 24"><circle cx="10" cy="10" r="7"/><path d="m15 15 6 6"/></svg><input type="search" aria-label="{en}" placeholder="{en}" data-ph="{it}" id="{id}"><output aria-live="polite"></output></div>'
def more():
    return '<div class="bottom"><button type="button" class="expand">'+tt('Show all','Mostra tutto')+'</button><button type="button" class="clear" hidden>'+tt('Clear filters','Azzera filtri')+'</button></div>'
byid={p['id']:p for p in papers}
starred=['e2panns','giacomelli2026torchamtpaper','audioset_tools','giacomelli2026at2seld','audioset_ev_v2_dataset']
order=sorted(papers,key=lambda p:(starred.index(p['id']) if p['id'] in starred else 99,-int(p['y'])))
pubs='<div class="library" data-n="4">'+search('query','Title, author, year or DOI','Titolo, autore, anno o DOI')+filters({'all':('All','Tutti'),**categories})
for p in order:
    link=ref(p["url"],'DOI' if p['d'] else 'Source','DOI' if p['d'] else 'Fonte')
    a=esc(p['a']).replace('S. Giacomelli','<b>S. Giacomelli</b>')
    pubs+=f'<article class="paper entry" data-tag="{p["k"]}" data-doi="{esc(p["d"])}"><div class="meta">{esc(p["y"])} · {tt(*categories[p["k"]])} {publogo(p)}</div><h4>{esc(p["t"])}</h4><p>{a}</p><p>{esc(p["p"])}</p>{link}</article>'
pubs+=more()+'</div>'
study+=segment(heading('Publications','& data','Pubblicazioni','e dati'),pubs,'papers','<div class="scholars">'+profileLinks(arrow,4)+'</div><div id="resonator" aria-hidden="true"></div>')
