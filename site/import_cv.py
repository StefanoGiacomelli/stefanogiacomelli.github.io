"""Copy reviewed local CV files to data/. No network or Git writes."""
import argparse
from pathlib import Path
import re
import tempfile
import subprocess
import sys

FILES=('main.tex','publications.bib','cnr_ispc.png','disim_univaq.png','Academic_CV.pdf')
ROOT=Path(__file__).resolve().parents[1]
FIELDS=('cvphone','cvemailcnr')

def for_public(text):
    """Clear the two contact macros that are hidden on the approved PDF."""
    for name in FIELDS:
        pattern=r'(?m)^([ \t]*\\(?:re)?newcommand\s*\{\\'+name+r'\}\s*\{)([^{}\n]*)(\})'
        text,n=re.subn(pattern,lambda m:m[1]+m[3],text)
        if n!=1:
            raise ValueError(f'Check the definition of {name} before sharing the source.')
    return text

def import_cv(source):
    dest=ROOT/'data'
    if not source.is_dir() or source.resolve()==dest.resolve() or dest.is_symlink():
        raise SystemExit('Choose the external directory with your original CV.')
    with tempfile.TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        for name in FILES:
            path=source/name
            if not path.is_file() or path.is_symlink():
                raise SystemExit('Missing or invalid input: '+name)
            value=path.read_bytes()
            if name=='main.tex':
                value=for_public(value.decode('utf-8')).encode('utf-8')
            (tmp/name).write_bytes(value)
        subprocess.run([sys.executable,str(ROOT/'site/build.py'),str(tmp)],check=True)
        dest.mkdir(exist_ok=True)
        if any((dest/name).is_symlink() for name in FILES):
            raise SystemExit('Refusing to overwrite symbolic links.')
        for name in FILES:
            (dest/name).write_bytes((tmp/name).read_bytes())
    print('Copy ready in data/. Review the public files and PDF before committing.')
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source',type=Path)
    import_cv(parser.parse_args().source)
