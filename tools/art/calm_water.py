#!/usr/bin/env python3
"""Stream water (Claude 2026-12-27).  Rejuvenation's own inland water is calm: two flat blues and a slow ripple, no surf.  The painted-over set in
graphics/Autotiles gives every water the same breaking waves, so a brook reads as the sea.  This keeps that set for the sea and makes a second one for
streams and ponds out of the untouched originals in maps_out/Graphics/Autotiles, with the bank's corners cleared so it sits on any grass.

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


def main():
    for name, (src, cols) in MAKE.items():
        a = np.array(Image.open(os.path.join(A, src + '.png')).convert('RGBA')); b = a.copy()
        for s, d in cols.items(): b[(a[..., :3] == s).all(2) & (a[..., 3] > 0)] = (*d, 255) if d else (0, 0, 0, 0)
        for folder in (A, B): Image.fromarray(b).save(os.path.join(folder, name + '.png'))
    reg = [t for t in json.load(open(REG)) if t['id'] != 62]; t = copy.deepcopy(next(t for t in reg if t['id'] == 50)); t['id'], t['name'] = 62, 'PF Rejuv Stream'
    t['autotile_names'] = ['PF Stream', 'RJ DirtDark', 'PF Stream Crest', 'PF Stream Fall', 'PF Stream Foot', 'PF Gravel Spring', 'RJ Dirt']; reg.append(t); json.dump(reg, open(REG, 'w')); print('tileset 62, 4 waters')


if __name__ == '__main__': main()
