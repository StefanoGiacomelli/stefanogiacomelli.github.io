repos=[tuple(row[k] for k in ('slug','title','en','it','paper','label','url')) for row in json.loads(read('content/repositories.json'))]
check_keys([r[0] for r in repos],'Repository slug')
widgets=''
for n,(slug,title,en,it,paper,x,src) in enumerate(repos):
    if not re.fullmatch(r'[A-Za-z0-9._-]+',slug):
        raise ValueError('Invalid repo')
    url=base+slug
    cites=ref(byid[paper]['url'],'Paper' if slug!='spatial_gpat' else 'Report','Articolo' if slug!='spatial_gpat' else 'Report') if paper else ref('https://doi.org/10.5281/zenodo.21641390','Zenodo')
    if slug!='spatial_gpat' and src:cites+=ref(src,x)
    widgets+=f"""<article class="widget" id="repo-{slug}" data-slug="{esc(slug)}">
    <a class="source" href="{url}" target="_blank" rel="noopener noreferrer">{mark}<span>StefanoGiacomelli / <b>{slug}</b></span>{arrow}</a>
    <h4><a href="{url}" target="_blank" rel="noopener noreferrer">{esc(title)}</a></h4>
    <p>{tt(en,it)}</p><div class="stats"><span class="codeLang">Python</span><span class="ghdata">☆ {stats[slug][0]} · {stats[slug][1]} fork</span></div>
    <div class="actionlinks">{ref(url,'GitHub')}{cites}</div></article>"""
soft=f"""<div class="folio" id="code"><div class="rack">
<div class="blocktop"><div>{heading('GitHub','repositories','Repository','GitHub')}</div>
{ref(base[:-1]+'?tab=repositories','All repositories','Tutti i repository')}</div>
<div class="shelf">{widgets}</div>
<div class="pickline"><span class="sync" aria-live="polite"></span></div>
</div></div>"""

custom_events=json.loads(read('content/events.json'))
preferences={(a['event'],a['date']):a for a in custom_events}
events={(a['t'],a['y']):a for a in arts}
works='<div class="library" data-n="5">'+search('artist','Work, venue or year','Opera, luogo o anno')+filters({'all':('All','Tutto'),'live':('Concerts','Concerti'),'inst':('Installations','Installazioni'),'rec':('Productions','Produzioni')})

for key in [k for k in events if k not in preferences]+[k for k in preferences if k in events]:
    a=events[key]
    cfg=preferences.get(key,{})
    if not cfg:
        warn('Event without translation: '+a['t'])
    title=cfg.get('title',a['t'])
    kind=cfg.get('type','other')
    info=f'<span class="program" lang="en">{esc(a["w"])}</span>'+tt(a['c'],cfg.get('credit_it',''))
    desc=ref(a["url"],'Video' if 'youtube' in a["url"] else 'Programme','Video' if 'youtube' in a["url"] else 'Documentazione')
    works+=f'<div class="entry" data-tag="{kind}">'+fold(esc(a['y']),esc(title),esc(a['t']+' · '+a['p'] if title!=a['t'] else a['p']),info,desc)+'</div>'
works+=more()+'</div>'
art=segment(heading('Stage','& studio','Scena','e studio'),works,'artworks',label('Concerts, installations and recordings','Concerti, installazioni e registrazioni'))
overrides=json.loads(read('content/awards.json'))
honors=''
for name,year,work,details,links in macros('cvAwardEntry',5):
    cfg=overrides.get(clean(name),{})
    if not cfg:
        warn('Award without translation: '+clean(name))
    targets=urls(links)
    honors+=fold(esc(clean(year)),tt(cfg.get('title',clean(name)),cfg.get('title_it','')),esc(cfg.get('work',clean(work))),tt(cfg.get('summary',clean(details)),cfg.get('summary_it','')),ref(targets[0],'Results','Risultati') if targets else '')
art+=segment(heading('Premio Nazionale','delle Arti','Premio Nazionale','delle Arti'),honors,'awards')
