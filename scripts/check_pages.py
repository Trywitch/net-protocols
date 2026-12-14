import glob
import re

req = ['## Что это и зачем', '## Ключевые факты', '## Как это работает', '## Поток пакетов', '## Связи', '## Что запомнить']
problems = []
for f in sorted(glob.glob('*/*.md')):
    if 'README' in f or f.startswith('10-') or f.startswith('01-'):
        continue
    t = open(f, encoding='utf-8').read()
    if not t.startswith('# '):
        problems.append((f, 'no h1'))
    for r in req:
        if r not in t:
            problems.append((f, 'missing ' + r))
    if t.count('### Шаг') < 1:
        problems.append((f, 'no steps'))
print('protocol pages', len(glob.glob('*/*.md')) - 10)
print('problems', problems)
