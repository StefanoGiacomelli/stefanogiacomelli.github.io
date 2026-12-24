"""Generate the public Pages directory from a sibling checkout of Academic_CV."""
import os, shutil, subprocess, sys
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.links, self.images = [], [], []
    def handle_starttag(self, tag, attrs):
        values=dict(attrs)
        if 'id' in values: self.ids.append(values['id'])
        if tag=='a': self.links.append(values.get('href',''))
        if tag=='img': self.images.append(values.get('src',''))

def build(inputs):
    os.chdir(Path(__file__).resolve().parent)
    output=Path('dist')
    if output.exists(): shutil.rmtree(output)
    pdf=inputs/'Academic_CV.pdf'
    for name in ['main.tex','publications.bib','cnr_ispc.png','disim_univaq.png',pdf.name]:
        file=inputs/name
        if file.is_symlink() or not file.is_file() or file.stat().st_size==0:
            raise SystemExit('Missing or invalid file in Academic_CV: '+name)
    if not pdf.read_bytes().startswith(b'%PDF-') or b'%%EOF' not in pdf.read_bytes()[-2048:]:
        raise SystemExit('Invalid or incomplete PDF')
    if (inputs/'.git').exists():
        def last(*paths):
            return subprocess.check_output(['git','-C',str(inputs),'log','-1','--format=%H','--',*paths],text=True).strip()
        if not last(pdf.name) or last(pdf.name,'main.tex','publications.bib')!=last(pdf.name):
            raise SystemExit('CV source newer than PDF. Commit the reviewed PDF in Academic_CV before deploying.')
    job=subprocess.run([sys.executable,'assemble.py'],env={**os.environ,'CV_SOURCE':str(inputs)},capture_output=True,text=True)
    if job.returncode:
        if not os.getenv('GITHUB_ACTIONS'):print(job.stderr,file=sys.stderr)
        raise SystemExit('Rendering failed. Run build.py locally to review CV syntax and content without disclosing source in public logs.')
    for line in job.stdout.splitlines():
        if line.startswith('Review: '):
            print('::warning::'+line[8:].replace('%','%25'))
    doc=(output/'index.html').read_text()
    page=Page()
    page.feed(doc)
    if len(set(page.ids))!=len(page.ids) or not {'papers','music','research','profile','artworks','code','awards'}<=set(page.ids):
        raise SystemExit('Broken navigation')
    for href in page.links:
        if href.startswith('#') and href[1:] in page.ids: continue
        if href in ('data/Academic_CV.pdf','mailto:stefano.giacomelli1992@gmail.com'): continue
        parts=urlsplit(href)
        if parts.scheme!='https' or not parts.hostname or parts.username or 'sharepoint.com' in parts.hostname:
            raise SystemExit('Unexpected link')
    if not all(s.startswith('data:image/') for s in page.images) or any(t in doc for t in ['%%BIO%%','%%TOOLS%%','%%SNAPSHOT%%','file://','sharepoint.com','\\cvResearchField']):
        raise SystemExit('Check placeholders and local files')
    js=doc.split('<script>',1)[1].split('</script>',1)[0]
    subprocess.run(['node','--check'],input=js,text=True,check=True)
    (output/'data').mkdir()
    shutil.copyfile(pdf,output/'data'/pdf.name)
    for name,anchor in [('publications','papers'),('music','music')]:
        (output/(name+'.html')).write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><title>Stefano Giacomelli</title><meta http-equiv="refresh" content="0;url=./#{anchor}"><a href="./#{anchor}">Stefano Giacomelli</a></html>')
    files={p.relative_to(output).as_posix() for p in output.rglob('*') if p.is_file()}
    if files!={'data/Academic_CV.pdf','index.html','publications.html','music.html'}:
        raise SystemExit('Unexpected file in Pages output')
    print('Validated page, navigation, PDF and legacy links.')
if __name__=='__main__':
    build(Path(sys.argv[1]).resolve())
