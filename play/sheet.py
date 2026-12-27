"""sheet.py OUT.html : all drawings side by side, light and dark, to look at."""
import re, sys, os
H = os.path.dirname(os.path.abspath(__file__)); d = open(H+'/beasts.svgdefs').read(); css = open(H+'/beasts.css').read(); ids = re.findall(r'symbol id="(\w+)"', d)
cell = ''.join(f'<div><svg width="150" height="120"><use href="#{i}"/></svg><br>{i}</div>' for i in ids)
open(sys.argv[1], 'w').write(f'<!DOCTYPE html><meta charset=utf-8><style>{css} body{{margin:0;font:14px sans-serif}} .s{{display:flex;flex-wrap:wrap;gap:6px;padding:8px;background:var(--bg);color:var(--ink)}} .s div{{text-align:center}}</style><svg width=0 height=0 style="position:absolute"><defs>{d}</defs></svg><div class="s">{cell}</div><div class="s dark">{cell}</div>')
