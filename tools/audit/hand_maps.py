"""hand_maps.py : is every hand-drawn map in the game the one that was last drawn?  (Claude 2026-12-28)
A drawing goes mapgen/natural/drawn/NAME_ID.py -> mapgen/data/raw/ID.npy (natural/put.py) -> maps_out/Data/MapID.rxdata (build.py).  This catches the last step being forgotten."""
import os, sys
import numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); sys.path[:0] = [os.path.join(ROOT, 'mapgen'), os.path.join(ROOT, 'mapgen', 'layouts')]
import rmarshal as M, shade

bad = n = 0
for l in open(os.path.join(ROOT, 'mapgen', 'natural', 'done.txt'), encoding='utf-8'):
    w = l.split()
    if len(w) < 3 or w[2] != 'hand': continue
    i = int(w[0]); n += 1; r = np.load(os.path.join(ROOT, 'mapgen', 'data', 'raw', '%d.npy' % i)); m = M.load_file(os.path.join(ROOT, 'maps_out', 'Data', 'Map%03d.rxdata' % i)); L = m.data.data; r = np.array(shade.cast(r.astype(int), m.tileset_id))        # the build lays the houses' shadows
    if r.shape != L.shape or (r != L).mean() > 0.01: bad += 1; print('  map %d in the game is not the one that was drawn: python3 mapgen/build.py %d' % (i, i))
print('hand_maps: %s (%d drawn by hand%s)' % ('FAIL' if bad else 'ok', n, ', %d not rebuilt' % bad if bad else '')); sys.exit(1 if bad else 0)
