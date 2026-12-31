"""mix_tileset.py: puts the tilesets that only mix ground we already have into maps_out/tilesets_prismfall.json (Claude 2026-12-28).
64 is the cove (56 with the open sea and a waterfall), 65 is the port (55 with the salt lake's water), 66 is the shoals (57 with the stream, the shore and the sea grass).  Safe to run again: use it after taking somebody else's side of that file, then export_tilesets_rxdata.py."""
import copy, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import rcompose as RC
MIX = {64: (56, 53), 65: (55, 57), 66: (57, 62, 55, 64)}                                                                 # new one: (what it's made of, where the rest of its ground comes from)
R = os.path.join(HERE, '..', 'maps_out', 'tilesets_prismfall.json'); reg = json.load(open(R)); T = {t['id']: t for t in reg}
for new, (base, *others) in MIX.items():
    t = copy.deepcopy(T[base]); t['id'] = new; t['name'] = RC.TILESETS[new][0]; t['autotile_names'] = (list(t['autotile_names']) + [''] * 7)[:7]
    for i, k in enumerate(RC.TILESETS[new][1], 1):
        src = [n for n in (base, *others) if k in RC.TILESETS[n][1]][0]; q = RC.TILESETS[src][1].index(k) + 1; t['autotile_names'][i - 1] = T[src]['autotile_names'][q - 1]
        for f in ('passages', 'priorities', 'terrain_tags'): t[f][48 * i:48 * i + 48] = T[src][f][48 * q:48 * q + 48]
    if new in T and T[new] == t: print(new, 'is in already'); continue
    T[new] = t; print(new, t['name'], 'put in')
json.dump([T[i] for i in sorted(T)], open(R, 'w'))
