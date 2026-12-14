import re
from pathlib import Path

root = Path('.').resolve()
missing = []
files = [p for p in root.rglob('*.md') if '_raw' not in p.parts]
pat = re.compile(r'\[[^\]]*\]\(([^)]+)\)')
for f in files:
    text = f.read_text(encoding='utf-8')
    for m in pat.finditer(text):
        target = m.group(1).strip()
        if target.startswith(('http://', 'https://', 'mailto:', '#')):
            continue
        target = target.split('#')[0]
        if not target:
            continue
        p = (f.parent / target).resolve()
        if not p.exists():
            missing.append((f.relative_to(root).as_posix(), target))

print('md files:', len(files))
print('missing links:', len(missing))
for x in missing[:30]:
    print(' ', x)
