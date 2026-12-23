#!/usr/bin/env python3
"""jats.py FILE.xml: a paper from PubMed Central (efetch, JATS) as plain text: sections, paragraphs, tables row by row, captions."""
import sys, re, xml.etree.ElementTree as E
def txt(e): return re.sub(r'\s+', ' ', ''.join(e.itertext())).strip()
def walk(e, d=0):
    for c in e:
        t = c.tag.split('}')[-1]
        if t == 'title': print('\n' + '#' * (d + 1), txt(c))
        elif t == 'p': print(txt(c))
        elif t in ('table-wrap', 'fig'):
            print('\n[' + t + ']', ' '.join(txt(x) for x in c if x.tag.split('}')[-1] in ('label', 'caption')))
            for r in c.iter('tr'): print('  | ' + ' | '.join(txt(x) for x in r))
        elif t == 'supplementary-material': print('[supplement]', txt(c), [v for k, v in c.attrib.items() if 'href' in k])
        else: walk(c, d + (t == 'sec'))
r = E.parse(sys.argv[1]).getroot()
for a in r.iter('article-title'): print(txt(a)); break
for a in r.iter('license'): print('LICENCE', txt(a)[:200])
for a in r.iter('abstract'): print('ABSTRACT', txt(a))
for t in ('body', 'back'):
    for b in r.iter(t):
        if t == 'back':
            for x in b:
                if x.tag != 'ref-list': walk(x)
        else: walk(b)
