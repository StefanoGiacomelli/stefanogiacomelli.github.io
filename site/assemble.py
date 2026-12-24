import os
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
Path('dist').mkdir(exist_ok=True)
from make import *
exec(read('software.py'))
def biography():
    en,it=(read('content/bio.'+locale+'.txt').strip().split('\n\n') for locale in ('en-US','it'))
    if len(en)!=6 or len(it)!=6:
        raise ValueError('Controlla i sei paragrafi di ogni biografia')
    def para(a,b):
        work='…dans l’Espace'
        parts=a.split(work)
        localized=b.split(work)
        if len(parts)!=len(localized):
            raise ValueError('Controlla il titolo dell’opera in entrambe le versioni')
        content=('<em>'+work+'</em>').join(tt(x,y) for x,y in zip(parts,localized))
        return '<p>'+content+'</p>'
    paragraphs=[para(a,b) for a,b in zip(en,it)]
    return paragraphs[0]+'<div>'+''.join(paragraphs[1:3])+'</div><div>'+''.join(paragraphs[3:])+'</div>'
doc=read('body').replace('%%BIO%%',biography())
doc=doc.replace('<a href="#software">','<a href="#papers" data-it="Pubblicazioni">Publications</a><a href="#software">')
intro=json.loads(read('content/intro.json'))
def translate(key):
    return tt(intro[key]['en'],intro[key]['it'])
roles=esc(intro['roles']).replace('  /  ',' &nbsp; / &nbsp; ')
doc=doc.replace('%%PITCH%%',translate('research')+translate('performance')+'<span class="affil">'+roles+'</span>')
doc=doc.replace('%%MUSIC%%',translate('music'))
doc=doc.replace('<section class="chapter" id="software">',study+'<section class="chapter" id="software">')
start=doc.index('%%TOOLS%%')
end=doc.index('<section class="chapter" id="music"')
doc=doc[:start]+'<p class="voice">'+translate('software')+'</p><div class="links"><a class="row" href="#code">'+mark+tt('Explore the repositories','Esplora i repository')+'↓</a></div></div></section>'+soft+doc[end:]
doc=doc.replace('<section class="chapter" id="profile">',art+'<div id="crossing" aria-hidden="true"></div><section class="chapter" id="profile">')

profile=f'''<div class="history"><div><p>Ph.D. in ICT (TelCom Engineering) <span class="candidate">{tt('Candidate','In corso')}</span></p><small>DISIM - UnivAQ - L'Aquila (Italy)</small></div><div><p>M.A. in Sound Technology · B.A. in Electroacoustic Music Composition</p><small>MusEl - ConsAQ - L'Aquila (Italy)</small></div></div>
<div class="cta"><a class="download" href="data/Academic_CV.pdf" download="Academic_CV.pdf">{tt('Download CV','Scarica CV')} <span>PDF ↓</span></a><a class="external" href="mailto:stefano.giacomelli1992@gmail.com">{tt('Contact','Contatti')}{arrow}</a></div>'''
doc=doc.replace('</div>\n<footer>',profile+'</div>\n<footer>')
doc=doc.replace('%%FOOT%%',profileLinks(arrow))
doc=doc.replace('class="row" href="https:', 'class="row" target="_blank" rel="noopener noreferrer" href="https:')
doc=doc.replace('</main>','</main><!-- GitHub mark from primer/octicons\n'+read('oct-license')+'-->')
style=read('style').replace('</style>',read('extra.css')+read('polish.css')+'\n</style>')
js=read('newfx').replace('soundless();measure()','localize();soundless();measure();mark()').replace('day=memory.get',read('interaction.js').replace('%%SNAPSHOT%%',json.dumps({'date':snapshotDate,'values':{r[0]:stats[r[0]] for r in repos}}))+'\nday=memory.get')
Path('dist/index.html').write_text(read('head').replace('Machine listening & electroacoustic music','Machine Listening, DSP &amp; Electroacoustic Music')+style+doc+js)


print('Creata anteprima in dist/index.html')
