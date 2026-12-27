#!/usr/bin/env python3
"""Stream water (Claude 2026-12-27).  Rejuvenation's own inland water is calm: two flat blues and a slow ripple, no surf.  The painted-over set in
graphics/Autotiles gives every water the same breaking waves, so a brook reads as the sea.  This keeps that set for the sea and makes a second one for
streams and ponds out of the untouched originals in maps_out/Graphics/Autotiles, with the bank's corners cleared so it sits on any grass.
The same water again in the green of a stream that runs off copper: Verdigris has one of each, side by side (tileset 63).

    python3 -I tools/art/calm_water.py

Writes PF Stream / Stream Crest / Stream Fall / Stream Foot to both Autotiles folders and tileset 62 "PF Rejuv Stream" (50 with these waters)."""
import copy
import json
import os

import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); A, B = (os.path.join(ROOT, *p, 'Autotiles') for p in (('maps_out', 'Graphics'), ('graphics',)))
REG = os.path.join(ROOT, 'maps_out', 'tilesets_prismfall.json')
MAKE = {'PF Stream': ('RJ Sea(Grass)', {(72, 120, 216): (74, 142, 200), (48, 96, 176): (50, 108, 164), (72, 144, 216): (102, 172, 214), (64, 120, 184): (62, 126, 180), (112, 200, 160): None, (168, 216, 160): None}),
        'PF Stream Crest': ('RJ Waterfall crest', {(136, 184, 248): (138, 194, 226), (112, 160, 248): (106, 170, 214), (80, 144, 224): (74, 142, 200), (200, 216, 232): (206, 228, 238)}),
        'PF Stream Fall': ('RJ Waterfall', {(56, 152, 255): (78, 150, 206), (48, 152, 246): (74, 142, 200), (112, 200, 255): (122, 186, 224), (176, 248, 255): (190, 228, 242), (64, 176, 255): (90, 162, 214), (80, 184, 255): (102, 172, 218), (136, 224, 255): (150, 206, 234)}),
        'PF Stream Foot': ('RJ Waterfall bottom', {(232, 240, 240): (232, 242, 244), (200, 224, 240): (188, 220, 236), (176, 208, 248): (132, 190, 224)})}

# the calm blues -> what they turn when copper is in them
GREEN = {(74, 142, 200): (76, 170, 150), (50, 108, 164): (50, 132, 122), (102, 172, 214): (118, 206, 180), (62, 126, 180): (62, 150, 136), (80, 152, 224): (92, 188, 164), (78, 150, 206): (78, 174, 152),
         (122, 186, 224): (134, 212, 188), (190, 228, 242): (204, 240, 224), (90, 162, 214): (92, 186, 162), (102, 172, 218): (108, 198, 172), (150, 206, 234): (164, 226, 204), (232, 242, 244): (234, 246, 240),
         (188, 220, 236): (196, 232, 218), (132, 190, 224): (142, 212, 190)}
COPPER = {'PF Copper': 'PF Stream', 'PF Copper Fall': 'PF Stream Fall'}


def main():
    for name, (src, cols) in MAKE.items():
        a = np.array(Image.open(os.path.join(A, src + '.png')).convert('RGBA')); b = a.copy()
        for s, d in cols.items(): b[(a[..., :3] == s).all(2) & (a[..., 3] > 0)] = (*d, 255) if d else (0, 0, 0, 0)
        for folder in (A, B): Image.fromarray(b).save(os.path.join(folder, name + '.png'))
    for name, src in COPPER.items():
        a = np.array(Image.open(os.path.join(A, src + '.png')).convert('RGBA')); b = a.copy()
        for s, d in GREEN.items(): b[(a[..., :3] == s).all(2) & (a[..., 3] > 0)] = (*d, 255)
        for folder in (A, B): Image.fromarray(b).save(os.path.join(folder, name + '.png'))
    reg = [t for t in json.load(open(REG)) if t['id'] not in (62, 63)]; t = copy.deepcopy(next(t for t in reg if t['id'] == 50)); t['id'], t['name'] = 62, 'PF Rejuv Stream'
    t['autotile_names'] = ['PF Stream', 'RJ DirtDark', 'PF Stream Crest', 'PF Stream Fall', 'PF Stream Foot', 'PF Gravel Spring', 'RJ Dirt']; reg.append(t)
    c = copy.deepcopy(t); c['id'], c['name'] = 63, 'PF Rejuv Copper'; c['autotile_names'] = ['PF Stream', 'RJ DirtDark', 'PF Copper', 'PF Copper Fall', 'PF Stream Foot', 'PF Gravel Spring', 'PF Stream Fall']
    P, G = c['passages'], c['terrain_tags']
    for i in range(48): P[144 + i], G[144 + i], P[336 + i], G[336 + i] = P[48 + i], G[48 + i], P[192 + i], G[192 + i]                       # slot 3 was a crest and is plain water; slot 7 is the clean fall
    reg.append(c); json.dump(reg, open(REG, 'w')); print('tilesets 62 and 63, 6 waters')


if __name__ == '__main__': main()
