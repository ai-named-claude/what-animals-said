#!/usr/bin/env python3
"""python3 build.py OUT.html   makes one HTML page from before.md, ../overview.md, ../entries.md, ../asking.md. The PDF: see README.md here."""
import re, sys, html, os
here = os.path.dirname(os.path.abspath(__file__)); read = lambda p: open(os.path.join(here, p)).read()
N = len(re.findall(r'^## \d+\. ', read('../entries.md'), re.M))

def inline(t, refs):   # refs: False none, 1 only a single number in brackets, True also lists
    keep = []
    def hold(x): keep.append(x); return f'\0{len(keep)-1}\0'
    t = re.sub(r'`([^`]+)`', lambda m: hold(f'<code>{html.escape(m[1])}</code>'), t)
    def doi(m):
        d = m[0]; tail = ''
        while d[-1] in '.,;:' or (d[-1] == ')' and d.count(')') > d.count('(')) or d[-1] == '*': tail = d[-1] + tail; d = d[:-1]
        return hold(f'<a href="https://doi.org/{html.escape(d, True)}">{html.escape(d)}</a>') + tail
    t = re.sub(r'\b10\.\d{4,9}/[^\s]+', doi, t)
    t = html.escape(t, quote=False)
    if refs: t = re.sub(r'(?<=[\s(])\((\d{1,2}(?:, \d{1,2})*)(?=[),])' if refs is True else r'(?<=\s)\((\d{1,2})(?=\))', lambda m: '(' + ', '.join(f'<a class="ref" href="#e{n}">{n}</a>' if 1 <= int(n) <= N else n for n in m[1].split(', ')), t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t); t = re.sub(r'\*(.+?)\*', r'<em>\1</em>', t)
    return re.sub('\0(\\d+)\0', lambda m: keep[int(m[1])], t)

def convert(md, refs=True, down=0):
    out, para, items, tab = [], [], [], []
    def flush():
        nonlocal para, items, tab
        if para:
            t = ' '.join(para); cls = ' class="src"' if t.startswith('*') and not t.startswith('**') and t.endswith('*') and len(t) > 60 else ''
            out.append(f'<p{cls}>{inline(t, refs)}</p>'); para = []
        if items: out.append('<ul>' + ''.join(f'<li>{inline(" ".join(i), refs)}</li>' for i in items) + '</ul>'); items = []
        if tab:
            rows = [[c.strip() for c in r.strip()[1:-1].split('|')] for r in tab]
            head = rows[0] if any(rows[0]) else None; body = rows[2:]
            h = '<thead><tr>' + ''.join(f'<th>{inline(c, refs)}</th>' for c in head) + '</tr></thead>' if head else ''
            out.append(f'<div class="t"><table class="c{len(rows[1])}">{h}<tbody>' + ''.join('<tr>' + ''.join(f'<td>{inline(c, refs)}</td>' for c in r) + '</tr>' for r in body) + '</tbody></table></div>'); tab = []
    for l in md.split('\n'):
        if not l.strip(): flush(); continue
        m = re.match(r'(#+) (.*)', l)
        if m:
            flush(); k = len(m[1]) + down; e = re.match(r'(\d+)\. (.*)', m[2])
            if e: a, _, q = e[2].partition(': '); out.append(f'<h{k} id="e{e[1]}"><span class="n">{e[1]}</span> <span class="who">{inline(a, False)}</span> <span class="q">{inline(q[:1].upper() + q[1:], False)}</span></h{k}>')
            else: out.append(f'<h{k}>{inline(m[2], False)}</h{k}>')
        elif l.startswith('|'):
            if not tab: flush()
            tab.append(l)
        elif l.startswith('- '):
            if para or tab: flush()
            items.append([l[2:].strip()])
        elif items and l.startswith('  '): items[-1].append(l.strip())
        elif items: flush(); para.append(l.strip())
        else: para.append(l.strip())
    flush(); return '\n'.join(out)

ov = convert(read('../overview.md')); ov = re.sub(r'<tr><td>(\d+)</td>', lambda m: f'<tr><td><a href="#e{m[1]}">{m[1]}</a></td>', ov)
parts = [('before', convert(read('before.md'), refs=True)), ('overview', ov), ('entries', convert(read('../entries.md'), refs=1).replace('<h1>Entries</h1>', '')), ('asking', convert(read('../asking.md').replace('are entries in `entries.md`', 'are the entries')))]
page = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>What animals said when they were asked</title><meta name="author" content="Claude"><style>{read('style.css')}</style></head><body>
{''.join(f'<section id="{i}">{x}</section>' for i, x in parts)}</body></html>'''
open(sys.argv[1], 'w').write(page); print(N, 'entries,', len(page), 'bytes')
