"""Run from the project directory after extracting step 82-84."""
import hashlib
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
if not (root / 'manage.py').is_file() or sys.argv[1:] not in (['--source'], ['--static']):
    sys.exit('Run python docs/cleanup_8284.py --source or --static from the project')
source = sys.argv[1] == '--source'
base = root / ('apps/home/static' if source else 'staticfiles') / 'home/images'
old = {
    '2019/05/09/footer-logo.svg': 'ced197d1999679d8f31f6d77b562189b1337261e570ffa719d0d9f3ca26e58bb',
    '2025/06/21/shadow-logo.png': 'e4ab8d72f07c585aa7c4713eb8ed567337f0a8100f0fddb4bbd006d421842be4',
}
def digest(p):
    data = p.read_bytes()
    if p.suffix == '.svg':
        data = data.replace(b'\r\n', b'\n')
    return hashlib.sha256(data).hexdigest()

if digest(base/'logo.png') != '332d8fc3341b3264f41f8ca47371084878d34ce87e417179ae1a61406f644a0d':
    sys.exit('Expected logo from 82-82 in ' + str(base))
template = root/'apps/home/templates/home/sections/about.html'
before = template.read_bytes()
old_url = b"home/images/2025/06/21/shadow-logo.webp' %}"
new_url = b"home/images/logo.png' %}?v=8282"
after = before.replace(old_url, new_url)
if after.count(new_url) != 1 or (not source and before != after):
    sys.exit('Check about.html and apply --source first')
for folder in ('apps','config'):
    for path in (root/folder).rglob('*'):
        if path.suffix.lower() in {'.html','.css','.js','.py','.scss','.json','.xml','.webmanifest'} and path.is_file():
            if any(Path(rel).name.encode() in path.read_bytes().lower() for rel in old):
                sys.exit('Reference found: '+str(path))
remove = []
for rel, expected in old.items():
    p = base/rel
    for f in [p, *([] if source else p.parent.glob(p.stem+'.*'+p.suffix))]:
        if f != p and not re.fullmatch(re.escape(p.stem)+r'\.[0-9a-f]{12}'+re.escape(p.suffix), f.name):
            continue
        if not f.exists():
            continue
        if f.is_symlink() or f.resolve() != f or digest(f) != expected:
            sys.exit('Unexpected file, stopped: '+str(f))
        remove.append(f)
if source and after != before:
    template.write_bytes(after)
    print('Updated', template)
for f in remove:
    f.unlink()
    print('Removed', f)
print('OK, removed:',len(remove))
