"""check.py : every string in `see` must stand in the entry the card names, every DOI too, and derived numbers are worked out again."""
import os, re, sys
from cards import CARDS, THEMES, MIXED
# DOIs that the entry does not print: looked up at Crossref on 2026-12-26 (title, authors, volume fit), with what the entry does say
LOOKED = {'10.1098/rsbl.2018.0303': 'Biology Letters 14, 2018, 20180303', '10.1371/journal.pone.0102322': 'PLOS ONE 9, 2014, e102322', '10.1098/rspb.2014.0210': 'Proceedings of the Royal Society B 281, 2014, 20140210', '10.3390/ani10061039': 'Animals 10, 2020, 1039'}
E = open(os.path.dirname(os.path.abspath(__file__))+'/../entries.md', encoding='utf-8').read()
ent = {int(m[1]): m[0] for m in re.finditer(r'(?ms)^## (\d+)\. .*?(?=^## \d+\. |\Z)', E)}; assert len(ent) == 30
flat = lambda s: re.sub(r'\s+', ' ', s); bad = 0; count = 0
for c in CARDS:
    t = flat(ent[c['n']])
    for s in c['see']:
        count += 1
        if flat(s) not in t: bad += 1; print('NOT IN ENTRY', c['id'], '|', s)
    if c['doi'] and c['doi'] not in t and not (c['doi'] in LOOKED and LOOKED[c['doi']] in t):
        tail = c['doi'].split('/')[-1]; print('doi not in entry:', c['id'], c['doi']); bad += 1
    for a in c['asks']:
        if a['kind'] == 'slide': assert 0 <= a['a'] <= a['hi'] and all(0 <= m[0] <= a['hi'] for m in a['marks']), c['id']
assert round(1000/164) == 6 and round(106400/1157) == 92 and 27+18 == 45 and 27+14 == 41 and 27+6+14+18 == 65 and 480-112 == 368
assert len(CARDS) == 24 and all(sum(c['theme'] == t[0] for c in CARDS) == 6 for t in THEMES) and len({c['id'] for c in CARDS}) == 24 and set(MIXED) <= {c['id'] for c in CARDS}
print('cards', len(CARDS), 'strings checked', count, 'bad', bad); sys.exit(bool(bad))
