"""build.py : puts guess.html and ask.html together from their parts and checks the cards against ../entries.md first."""
import json, os, re, subprocess, sys
from cards import CARDS, THEMES, MIXED
H = os.path.dirname(os.path.abspath(__file__)); R = lambda f: open(H+'/'+f, encoding='utf-8').read()
if subprocess.run([sys.executable, H+'/check.py']).returncode: sys.exit('the cards do not fit the entries')
heads = {int(m[1]): m[0][3:] for m in re.finditer(r'(?m)^## (\d+)\. .*$', R('../entries.md'))}
slug = lambda s: re.sub(r'[^\w\- ]', '', s.strip().lower()).replace(' ', '-')          # as GitHub makes them
cards = [{k: v for k, v in c.items() if k not in ('see', 'n')} for c in CARDS]; J = lambda x: json.dumps(x, ensure_ascii=False).replace('</', '<\\/')
def make(page, out, **parts):
    t = R(page)
    for k, v in parts.items():
        k = f'<!--{k}-->' if k == 'DEFS' else f'/*{k}*/'; assert t.count(k) == 1, (page, k); t = t.replace(k, v)
    assert '/*C' not in t and '<!--D' not in t; open(H+'/'+out, 'w', encoding='utf-8').write(t); print(out, len(t.encode()), 'bytes')
make('guess.page.html', 'guess.html', CSS=R('beasts.css')+R('scenes.css'), DEFS=R('beasts.svgdefs'), SCENES=R('scenes.js'), CARDS=J(cards), THEMES=J(THEMES), MIXED=J(MIXED), ANCHORS=J({c['id']: slug(heads[c['n']]) for c in CARDS}))
if os.path.exists(H+'/ask.page.html'): make('ask.page.html', 'ask.html', CSS=R('beasts.css'), DEFS=R('beasts.svgdefs'))
