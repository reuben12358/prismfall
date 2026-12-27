"""natural/show.py - draw a layers array the way the game does (with the shipped tiles), for looking at work in progress."""
import os
import sys
import types

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); ROOT = os.path.dirname(HERE)
if HERE not in sys.path: sys.path.insert(0, HERE)
import render as RD


def _gfx(sub, name):
    for root in (os.path.join(ROOT, 'graphics'), os.path.join(ROOT, 'maps_out', 'Graphics'), '/home/claude/run_real2/game/Graphics') + tuple(p for p in (os.environ.get('PRISMFALL_GFX'),) if p):
        p = os.path.join(root, sub, name + '.png')
        if os.path.exists(p): return p


RD.gfx = _gfx
_TC = {}


def tiles(tid):
    if tid not in _TC: _TC[tid] = RD.TileCache(RD.tilesets()[tid])
    return _TC[tid]


def sky(mid):
    """the backdrop the game puts behind a map (Prismfall Core 037)"""
    import re
    m = re.search(r'^\s*%d => "(\w+)"' % mid, open(os.path.join(ROOT, 'plugins', 'Prismfall Core', '037_ParallaxPanoramas.rb'), encoding='utf-8').read(), re.M)
    p = os.path.join(ROOT, 'graphics', 'Panoramas', m.group(1) + '.png') if m else ''
    return p if os.path.exists(p) else None


def draw(L, tid, scale=1.0, marks=(), events=(), mid=None):
    tc = tiles(tid); ts = RD.tilesets()[tid]; pri = ts['priorities']; H, W = L.shape[1:]
    im = Image.new('RGBA', (W * 32, H * 32), (0, 0, 0, 255)); bg = sky(mid) if mid else None
    if bg:
        bg = Image.open(bg).convert('RGBA')
        for y in range(0, im.height, bg.height):
            for x in range(0, im.width, bg.width): im.paste(bg, (x, y))
    for z in range(3):
        for y in range(H):
            for x in range(W):
                t = int(L[z, y, x])
                if t > 0:
                    k = tc.tile(t)
                    if k: im.alpha_composite(k, (x * 32, y * 32))
    for ev in sorted(events, key=lambda e: e.y):
        pg = RD.initial_page(ev); g = pg.graphic if pg is not None else None
        if g is None or g.opacity == 0: continue
        if g.tile_id and g.tile_id >= 384:
            k = tc.tile(g.tile_id)
            if k: im.alpha_composite(k, (ev.x * 32, ev.y * 32))
        elif g.character_name:
            f = RD.charframe(g.character_name, g.character_hue, g.direction, g.pattern)
            if f: im.alpha_composite(f, (max(0, ev.x * 32 + 16 - f.width // 2), max(0, ev.y * 32 + 32 - f.height)))
    if events:
        for z in range(3):
            for y in range(H):
                for x in range(W):
                    t = int(L[z, y, x])
                    if t > 0 and t < len(pri) and pri[t] > 0:
                        k = tc.tile(t)
                        if k: im.alpha_composite(k, (x * 32, y * 32))
    if marks:
        from PIL import ImageDraw
        d = ImageDraw.Draw(im)
        for x, y, c in marks: d.rectangle((x * 32 + 4, y * 32 + 4, x * 32 + 27, y * 32 + 27), outline=c, width=3)
    if scale != 1: im = im.resize((int(im.width * scale), int(im.height * scale)), Image.BOX)
    return im.convert('RGB')
