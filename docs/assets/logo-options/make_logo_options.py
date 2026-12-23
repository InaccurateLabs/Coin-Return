#!/usr/bin/env python3
"""COIN [icon] RETURN wordmark options, in the style of Analog Redial's logo.

Text is outlined (Helvetica Neue Condensed Black, macOS), so the SVGs look the same
without the font. Needs fonttools (pip install fonttools) and rsvg-convert for the PNGs.
Run from this folder: python3 make_logo_options.py
"""
import math, subprocess
from fontTools.ttLib import TTCollection
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

FONTS = {f['name'].getDebugName(4): f for f in TTCollection('/System/Library/Fonts/HelveticaNeue.ttc').fonts}
CB = "Helvetica Neue Condensed Black"
BLUE, WHITE, OLIVE, DARK, CREAM, AMBER = "#1f4fa8", "#ffffff", "#7c8c45", "#4d5a26", "#eee1c2", "#c78a2b"

def text_path(s, size, x, y, tracking=0.0):
    f = FONTS[CB]; gs = f.getGlyphSet(); cmap = f.getBestCmap(); k = size / f['head'].unitsPerEm
    pen = SVGPathPen(gs, ntos=lambda v: ('%.2f' % v).rstrip('0').rstrip('.')); cx = x
    for c in s:
        n = cmap[ord(c)]
        gs[n].draw(TransformPen(pen, (k, 0, 0, -k, cx, y))); cx += gs[n].width * k + tracking
    return pen.getCommands(), cx - x - tracking

# ---- icons: drawn in a 200 x 200 box, like the dial icon ------------------------------
def coin(face, edge, rim_w=3, reeds=True):
    s = f'<circle cx="100" cy="100" r="83" fill="{face}" stroke="{edge}" stroke-width="{rim_w}"/>'
    s += f'<circle cx="100" cy="100" r="66" fill="none" stroke="{edge}" stroke-width="3"/>'
    if reeds:                                   # the coin's reeded edge, like the dial's finger holes
        for i in range(36):
            a = math.radians(i * 10)
            x1, y1, x2, y2 = 100 + 71 * math.cos(a), 100 + 71 * math.sin(a), 100 + 78 * math.cos(a), 100 + 78 * math.sin(a)
            s += f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{edge}" stroke-width="3.5" stroke-linecap="round"/>'
    return s

def switch_spdt(ink):       # SPDT switch: pivot, open lever, two contacts
    return (f'<g stroke="{ink}" stroke-width="9" stroke-linecap="round" fill="none">'
            f'<path d="M64 118L122 84"/><path d="M40 118H64"/><path d="M126 70H160"/><path d="M126 130H160"/></g>'
            f'<g fill="{ink}"><circle cx="64" cy="118" r="9"/><circle cx="126" cy="70" r="8"/><circle cx="126" cy="130" r="8"/></g>')

def relay_coil(ink):        # relay: coil (three loops) with an armature and contact above it
    return (f'<g stroke="{ink}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" fill="none">'
            f'<path d="M46 122H58a14 14 0 0 1 28 0a14 14 0 0 1 28 0a14 14 0 0 1 28 0H154"/>'
            f'<path d="M62 78L134 66"/><path d="M134 66V88"/></g>'
            f'<g fill="{ink}"><circle cx="62" cy="78" r="9"/><circle cx="134" cy="92" r="7"/></g>')

def knife_switch(ink):      # old-style knife switch: base, two posts, hinged blade and handle
    return (f'<rect x="44" y="104" width="112" height="30" rx="8" fill="none" stroke="{ink}" stroke-width="8"/>'
            f'<g fill="{ink}"><circle cx="70" cy="119" r="9"/><circle cx="130" cy="119" r="9"/></g>'
            f'<g stroke="{ink}" stroke-width="9" stroke-linecap="round" fill="none"><path d="M70 119L118 66"/></g>'
            f'<circle cx="122" cy="62" r="11" fill="{ink}"/>')

def tile(inner, bg):
    bgr = f'<rect width="64" height="64" rx="14" fill="{bg}"/>' if bg else ""
    return f'{bgr}<g transform="translate(32 32) scale(0.31) translate(-100 -100)">{inner}</g>'

ICONS = {
    "A_switch": lambda face, edge, ink: coin(face, edge) + switch_spdt(ink),
    "B_relay":  lambda face, edge, ink: coin(face, edge) + relay_coil(ink),
    "C_knife":  lambda face, edge, ink: coin(face, edge) + knife_switch(ink),
}

def wordmark(icon, face, edge, ink, word, bg, size=100, gap=14, ic=1.7, caps=0.72):
    a, b = "COIN", "RETURN"
    base = size * caps + 8
    p1, w1 = text_path(a, size, 0, base)
    isz = size * caps * ic
    iy = base - size * caps / 2 - isz / 2
    p2, w2 = text_path(b, size, w1 + gap * 2 + isz, base)
    W, H, pad = w1 + gap * 2 + isz + w2, size * caps + 16, 24
    body = f'<rect width="{W+2*pad:.1f}" height="{H+2*pad:.1f}" fill="{bg}"/>' if bg else ""
    t = ICONS[icon](face, edge, ink)
    body += (f'<g transform="translate({pad} {pad})"><path fill="{word}" d="{p1}"/>'
             f'<g transform="translate({w1+gap:.1f} {iy:.1f}) scale({isz/64:.4f})">{tile(t, bg)}</g>'
             f'<path fill="{word}" d="{p2}"/></g>')
    return W + 2 * pad, H + 2 * pad, body

V = {   # name: (label, icon, coin face, coin edge, ink, word colour, background)
 "coin-return-A-switch-olive":   ("A: coin + switch, olive on cream",  "A_switch", AMBER, DARK, DARK, DARK, CREAM),
 "coin-return-B-relay-olive":    ("B: coin + relay coil, olive on cream", "B_relay", AMBER, DARK, DARK, DARK, CREAM),
 "coin-return-C-knife-olive":    ("C: coin + knife switch, olive on cream", "C_knife", AMBER, DARK, DARK, DARK, CREAM),
 "coin-return-A-switch-blue":    ("A in blue, for payphone docs",   "A_switch", "#ffffff", BLUE, BLUE, BLUE, WHITE),
 "coin-return-A-switch-dark":    ("A, cream on dark olive",          "A_switch", AMBER, CREAM, CREAM, CREAM, DARK),
}
cards = ""
for k, (label, icon, face, edge, ink, word, bg) in V.items():
    w, h, body = wordmark(icon, face, edge, ink, word, bg)
    open(k + ".svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:.0f}" height="{h:.0f}" viewBox="0 0 {w:.1f} {h:.1f}">{body}</svg>\n')
    subprocess.run(["rsvg-convert", "-w", "1600", "-o", k + ".png", k + ".svg"], check=True)
    cards += f'<section><h2>{label}</h2><img src="{k}.png"></section>'
open("preview.html", "w").write(f'<!doctype html><meta charset="utf-8"><title>Coin Return logo options</title><style>body{{font:15px -apple-system,sans-serif;margin:24px;background:#f4f2ee}}.g{{display:grid;grid-template-columns:repeat(auto-fill,minmax(520px,1fr));gap:16px}}section{{background:#fff;border-radius:12px;padding:14px}}img{{width:100%}}h2{{font-size:15px;margin:0 0 8px}}</style><h1>Coin Return logo options</h1><div class="g">{cards}</div>')
