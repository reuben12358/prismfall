#!/usr/bin/env python3
"""still_water.py [--check]: still water that lies over a ground tile, and who stands in it (Claude 2026-12-28).

The engine draws still water (terrain tag 6) under everything, so a ground tile on the layer below it hides it. That was so on 164 maps until
plugins/~Prismfall Base Fixes/013_StillWater.rb put the ground under it.  This says how many maps need that file, fails if it's gone, and lists every
person or thing with a picture that stands on a square of still water with nothing over it (a boat, a swimmer and a fountain's jet belong there: ALLOWED)."""
import glob, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.join(ROOT, 'mapgen'))
import numpy as np
import rmarshal as M
FIX = os.path.join(ROOT, 'plugins', '~Prismfall Base Fixes', '013_StillWater.rb')
ts = {t['id']: t for t in json.load(open(os.path.join(ROOT, 'maps_out', 'tilesets_prismfall.json')))}
maps, wet = 0, []
for f in sorted(glob.glob(os.path.join(ROOT, 'maps_out', 'Data', 'Map[0-9]*.rxdata'))):
    m = M.load_file(f); t = ts.get(m.get('tileset_id'))
    if not t: continue
    q = m.get('data'); d = np.asarray(q.data).reshape(3, q.ysize, q.xsize); tag = np.array(t['terrain_tags']); w = (d > 0) & (tag[np.minimum(d, len(tag) - 1)] == 6)
    under = (w[1] & (d[0] > 0) & ~w[0]) | (w[2] & ((d[0] > 0) | (d[1] > 0)) & ~w[0] & ~w[1]); maps += bool(under.any())
    for e in m.get('events').values():
        x, y = e.get('x'), e.get('y')
        if not (0 <= x < q.xsize and 0 <= y < q.ysize) or not w[:, y, x].any(): continue
        top = max(l for l in range(3) if w[l, y, x])
        if (d[top + 1:, y, x] > 0).any(): continue
        g = {str(p.get('graphic').get('character_name')) for p in e.get('pages')} - {''}
        if g: wet.append((f[-10:-7], x, y, str(e.get('name')), sorted(g)[0]))
print('still_water: %d maps draw still water over a ground tile; the fix is %s' % (maps, 'in' if os.path.exists(FIX) else 'MISSING'))
if '--check' not in sys.argv:
    for r in wet: print('  %s (%d, %d) %s [%s]' % r)
    print('%d things with a picture stand on open still water' % len(wet))
sys.exit(1 if maps and not os.path.exists(FIX) else 0)
