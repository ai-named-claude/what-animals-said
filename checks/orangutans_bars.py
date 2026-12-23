#!/usr/bin/env python3
"""Reads the bar charts in Ritvo's dissertation (York University, Toronto, 2020): share of free choices per session.
    python3 orangutans_bars.py PAGE.svg...     pages made with `pdftocairo -svg -f N -l N`, N = 79 to 84, 155 to 159, 161 to 165
The charts are vector drawings, so the values are exact to about 0.1 point. Share = dark bar / (dark + light). A session with 100% has no light bar, so
bars are matched by place. In a few sessions the two add up to a little less than 100% (a trial is missing)."""
import re
import sys

DARK, LIGHT = 'rgb(34.901428%, 34.901428%, 34.901428%)', 'rgb(81.568909%, 80.784607%, 80.784607%)'
BOX = re.compile(r'M ([\d.]+) ([\d.]+) L ([\d.]+) ([\d.]+) L ([\d.]+) ([\d.]+) L ([\d.]+) ([\d.]+) Z')


def charts(svg):
    """For each chart on the page, from top to bottom: the dark and the light bars, each as (left, right, height)."""
    svg = svg[svg.rfind('</defs>'):]
    boxes = {DARK: [], LIGHT: []}
    for e in re.findall(r'<path[^>]*?/>', svg):
        fill = re.search(r'\bfill="([^"]*)"', e)
        if fill and fill.group(1) in boxes:
            for q in BOX.findall(e):
                x, y = [float(v) for v in q[0::2]], [float(v) for v in q[1::2]]
                w, h = max(x) - min(x), max(y) - min(y)
                if not (abs(w - h) < .1 and w < 6):                    # the small squares are the legend
                    boxes[fill.group(1)].append((max(y), min(x), max(x), h))
    feet = []
    for b in sorted(boxes[DARK] + boxes[LIGHT]):                       # all bars of a chart stand on the same line
        if not feet or b[0] - feet[-1] > 5:
            feet.append(b[0])
    return [[sorted(b[1:] for b in boxes[c] if 0 <= b[0] - foot <= 5) for c in (DARK, LIGHT)] for foot in feet]


def shares(dark, light):
    pairs = [(d, [b for b in light if abs(b[0] - d[1]) < (d[1] - d[0]) / 2]) for d in dark]
    assert sum(len(b) for _, b in pairs) == len(light), 'a session without a dark bar'
    sums = [d[2] + sum(b[2] for b in l) for d, l in pairs]
    assert min(sums) > .96 * max(sums), sums
    return [round(100 * d[2] / s, 1) for (d, _), s in zip(pairs, sums)]


if __name__ == '__main__':
    for f in sys.argv[1:]:
        for c in charts(open(f).read()):
            v = shares(*c)
            print(f.rsplit('/', 1)[-1], len(v), v)
