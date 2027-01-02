"""A real drawing can stand higher than the coded thing whose numbers it took (tools/art/real_kit.py, `onto`): what's above the old one goes down here, over your head, wherever that thing lies on a map.
And where two coded things shared a number, one of them gets numbers of its own (`instead`)."""
import json, os
import numpy as np
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data'); _K = {}


def data():
    if not _K:
        kit = json.load(open(os.path.join(D, 'real_kit.json'), encoding='utf-8'))
        _K['over'] = [(p['over'], p['ids']) for p in kit.values() if p.get('over') and p.get('ids')]; _K['instead'] = [(p['instead'], p['was'], p['ids']) for p in kit.values() if p.get('instead') and p.get('ids')]
    return _K


def raise_(L):
    """L: the map's three layers; comes back changed, the same squares open and shut"""
    d = data(); have = set(np.unique(L).tolist()); H, W = L.shape[1:]; out = L.copy(); full = []
    for (t, dx, dy), was, ids in d['instead']:
        if t not in have: continue
        for z, y, x in np.argwhere(L == t).tolist():
            for r, row in enumerate(ids):
                for c, n in enumerate(row):
                    Y, X = y + dy + r, x + dx + c
                    if n and 0 <= Y < H and 0 <= X < W and was[r][c]:
                        for k in range(3):
                            if out[k, Y, X] == was[r][c]: out[k, Y, X] = n
    for (t, dx, dy), ids in d['over']:
        if t not in have: continue
        for z, y, x in np.argwhere(L == t).tolist():
            for r, row in enumerate(ids):
                for c, n in enumerate(row):
                    Y, X = y + dy + r, x + dx + c
                    if not n or not (0 <= Y < H and 0 <= X < W) or n in out[:, Y, X]: continue
                    k = 2 if not out[2, Y, X] else 1 if not out[1, Y, X] else None
                    if k is None: full.append((X, Y)); continue
                    out[k, Y, X] = n
    return out


if __name__ == '__main__':
    import sys
    for i in sys.argv[1:] or sorted(f[:-4] for f in os.listdir(os.path.join(D, 'raw')) if f[:-4].isdigit()):
        f = os.path.join(D, 'raw', i + '.npy'); a = np.load(f); b = raise_(a)
        if (a != b).any(): np.save(f, b); print(i, int((a != b).sum()), 'squares')
