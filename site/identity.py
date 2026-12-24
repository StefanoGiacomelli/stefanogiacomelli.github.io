from extract import *

snapshot=json.loads(Path('github.json').read_text())
snapshotDate=snapshot['date']
stats=snapshot['values']
def image(f,alt='',cls=''):
    p=Path('assets')/f if f!='gh.svg' else Path(f)
    mime={'.ico':'x-icon','.jpg':'jpeg','.svg':'svg+xml'}.get(p.suffix,p.suffix[1:])
    b=(source/f).read_bytes() if f in ('cnr_ispc.png','disim_univaq.png') else p.read_bytes()
    if f.endswith('.svg'):
        assert b'<svg' in b and b'<script' not in b
        color={'rg.svg':'#00877E','academia.svg':'#231f20','ieee.svg':'#00629B','sc.svg':'#ff5500','arxiv.svg':'#b31b1b','gh.svg':'#181717'}.get(f)
        if color:b=b.replace(b'<svg ',f'<svg fill="{color}" '.encode(),1)
        if f=='ieee.svg':b=b.replace(b'viewBox="0 0 24 24"',b'viewBox="0 8.45 24 7.1"')
    return f'<img class="logo {p.stem} {cls}" alt="{esc(alt)}" title="{esc(alt)}" decoding="async" src="data:image/{mime};base64,{base64.b64encode(b).decode()}">'
profiles=[
('Google Scholar','https://scholar.google.com/citations?user=l-n0hl4AAAAJ','scholar.svg'),
('ResearchGate','https://www.researchgate.net/profile/Stefano-Giacomelli-5','rg.svg'),
('Academia.edu','https://univaq.academia.edu/StefanoGiacomelli','academia.svg'),
('ORCID','https://orcid.org/0009-0009-0438-1748','orcid.svg'),
('IEEE','https://authorprofile.ieee.org/author/341547575645570','ieee.svg'),
('GitHub','https://github.com/StefanoGiacomelli','gh.svg'),
('YouTube','https://www.youtube.com/channel/UCuNBgkZRyxjeyZ3vxpABi7Q','yt.svg'),
('SoundCloud','https://soundcloud.com/stefano-giacomelli-208530840','sc.svg')]
def profileLinks(arrow,n=8):
    return ''.join(f'<a href="{esc(url)}" target="_blank" rel="noopener noreferrer">{image(f)}<span>{label}</span>{arrow}</a>' for label,url,f in profiles[:n])
def publogo(p):
    for token,pic,alt in [('IEEE','ieee.svg','IEEE'),('zenodo','zenodo.svg','Zenodo'),('arXiv','arxiv.svg','arXiv'),('EURASIP','eurasip.png','EURASIP'),('EUSIPCO','eusipco.png','EUSIPCO'),('AIMI','aimi.png','AIMI'),('researchcatalogue','sar.svg','Research Catalogue')]:
        if token in p['p']+' '+p['url']:return image(pic,alt,'imprint')
    warn('No publication logo for '+p['id'])
    return ''
def field(src,field):
    fields=dict(groups(src,2,m.end()) for m in re.finditer(r'\\cvResearchField',src))
    return fields[field].strip()
def desc(src):
    txt=esc(field(src,'Brief description'),quote=False)
    txt=txt.replace(r'\&amp;','&amp;').replace(r'\%','%').replace('--','–').replace('~',' ')
    txt=re.sub(r'\$(\d+(?:\.\d+)?)\^\\circ\$',r'\1°',txt).replace(r'$_{20^\circ}$','<sub>20°</sub>')
    for tag,rep in [('textit','em'),('texttt','code')]:
        txt=re.sub(r'\\'+tag+r'\{([^{}]+)\}',r'<'+rep+r'>\1</'+rep+'>',txt)
    assert not re.search(r'[\\{}$]',txt),txt
    return txt
