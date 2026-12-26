"""Draws blue.svg: at which place of the round the bees came to the blue glass (Lubbock 1882, p. 307).   python3 blue.py > blue.svg"""
v = (31, 18, 25, 8, 11, 3, 4); assert sum(v) == 100
W, H, L, B, T = 640, 360, 40, 292, 78; step = (W-L-30)/7; bw = 24; y = lambda n: B-n*(B-T)/35
F = 'font-family="system-ui, sans-serif"'; ink, soft, grid, blue = '#1f1f1f', '#5c5c5c', '#e4e4e4', '#257de0'
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="Blue came first in 31 of 100 rounds, then second 18, third 25, fourth 8, fifth 11, sixth 3, seventh 4 times. If the bee only went on to the next glass, places two to seven would have 11.5 each.">',
     f'<rect width="{W}" height="{H}" fill="#ffffff"/>', f'<text x="{L}" y="26" {F} font-size="17" font-weight="600" fill="{ink}">When did the bee come to the blue glass?</text>',
     f'<text x="{L}" y="48" {F} font-size="13" fill="{soft}">Rounds out of 100 in which blue was the first, second, ... seventh glass</text>']
for n in (0, 10, 20, 30): o.append(f'<line x1="{L}" x2="{W-20}" y1="{y(n):.1f}" y2="{y(n):.1f}" stroke="{grid if n else soft}" stroke-width="1"/><text x="{L-8}" y="{y(n)+4:.1f}" text-anchor="end" {F} font-size="12" fill="{soft}">{n}</text>')
for i, n in enumerate(v):
    x = L+step*(i+.5)-bw/2; top = y(n)
    o.append(f'<path d="M{x:.1f},{B} V{top+4:.1f} q0,-4 4,-4 h{bw-8} q4,0 4,4 V{B} Z" fill="{blue}"/><text x="{x+bw/2:.1f}" y="{top-7:.1f}" text-anchor="middle" {F} font-size="14" fill="{ink}">{n}</text><text x="{x+bw/2:.1f}" y="{B+20}" text-anchor="middle" {F} font-size="13" fill="{ink}">{("first","second","third","fourth","fifth","sixth","seventh")[i]}</text>')
e = (100-31)/6; x0 = L+step*1+6
o.append(f'<line x1="{x0:.1f}" x2="{W-20}" y1="{y(e):.1f}" y2="{y(e):.1f}" stroke="{soft}" stroke-width="1.5" stroke-dasharray="6 4"/><text x="{W-20}" y="{y(e)-24:.1f}" text-anchor="end" {F} font-size="13" fill="{soft}">if the bee only went on to the next glass: 11.5 each</text>')
o.append(f'<text x="{L}" y="{H-14}" {F} font-size="12" fill="{soft}">100 rounds, seven glasses. Lubbock 1882, page 307; the dashed line is my calculation.</text></svg>')
print('\n'.join(o))
