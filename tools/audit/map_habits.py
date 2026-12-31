"""map_habits.py [-v] [ID...] : the habits that give a drawn map away, counted.  (Claude 2026-12-28; design/MAP_STUDY.md, "Ours next to theirs")
walk  % of the map you can stand on      grass  % of that with long grass on it      patch  tiles in the middle stand of long grass
box   how much of its own bounding box a stand fills (100 = a rectangle)              open   % of plain ground 3 or more tiles from anything at all
Emerald's 17 big routes: walk 39, grass 16, patch 23, box 59, open 6.
mapgen/natural/standard.txt lists the maps redone to the standard; --check fails if one of them has box over 80 or open over 20, or if they come to more than 14 between them.  A place that's bare, or planted square, for a reason says so there: `700 The Hart's Run  open=40 why`, `628 Sinkfield  box=85 why`."""
import os, re, sys
import numpy as np, scipy.ndimage as ND
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); sys.path[:0] = [os.path.join(ROOT, 'mapgen'), os.path.join(ROOT, 'mapgen', 'layouts')]
import render as RD, rmarshal as M

def nums(walk, grass, life=()):
    q = walk & ~grass
    for x, y in life: q[y, x] = False                                                               # somebody living there is something: open means three steps from that too
    d = ND.distance_transform_cdt(np.pad(q, 1), 'chessboard')[1:-1, 1:-1]; plain = walk & ~grass; l, n = ND.label(grass)
    size = [int((l == i).sum()) for i in range(1, n + 1)]; box = [float((l[s] == i).mean()) for i, s in enumerate(ND.find_objects(l), 1) if size[i - 1] >= 12]; big = [s for s in size if s >= 6]
    return walk.mean() * 100, 100 * grass.sum() / max(1, walk.sum()), float(np.median(big)) if big else 0, 100 * float(np.mean(box)) if box else 0, 100 * float((d >= 3)[plain].mean()) if plain.any() else 0

def ours(i, T=RD.tilesets()):
    m = M.load_file(os.path.join(ROOT, 'maps_out', 'Data', 'Map%03d.rxdata' % i)); L = m.data.data; P = T[m.tileset_id]; pas, pri, tag = (np.array(P[k]) for k in ('passages', 'priorities', 'terrain_tags'))
    ok = np.ones(L.shape[1:], bool); dec = ~ok
    for z in (2, 1, 0): t = L[z]; d = (t > 0) & ~dec & (pri[t] == 0) & (tag[t] != 13); ok &= ~(d & ((pas[t] & 15) == 15)); dec |= d
    g = np.isin(tag[L], (2, 3, 10)).any(0); wet = np.isin(tag[L], (5, 6, 7, 8, 9)).any(0)
    for k, n in enumerate(P['autotile_names'], 1): wet |= ('Frozen' in str(n)) & ((L >= 48 * k) & (L < 48 * k + 48)).any(0)          # a frozen lake is a lake, whoever can stand on it
    return nums(ok & ~wet & dec, g & ok & ~wet, [(e.x, e.y) for e in m.events.values() if str(e.name).startswith('Life:')])

if __name__ == '__main__':
    N = os.path.join(ROOT, 'mapgen', 'natural'); L = [l for l in open(os.path.join(N, 'standard.txt'), encoding='utf-8') if l[:1].isdigit()]; std, box = ({int(l.split()[0]): int((re.search(k + r"=(\d+)", l) or [0, d])[1]) for l in L} for k, d in (('open', 20), ('box', 80)))
    ids = [int(a) for a in sys.argv[1:] if a.isdigit()] or (list(std) if '--check' in sys.argv else [int(l.split()[0]) for l in open(os.path.join(N, 'done.txt'), encoding='utf-8') if len(l.split()) > 2 and l.split()[2] == 'hand']); bad = 0; A = []
    for i in ids:
        r = ours(i); A.append(r); f = i in std and (round(r[3]) > box[i] or round(r[4]) > std[i]); bad += f
        if '-v' in sys.argv or f or len(ids) < 12: print('%4d  walk %3.0f  grass %3.0f  patch %3.0f  box %3.0f  open %3.0f%s' % ((i,) + r + ('   BELOW THE STANDARD' if f else '',)))
    bad += '--check' in sys.argv and round(np.mean(A, 0)[4]) > 14
    print('map_habits: %s  %d maps, on average walk %.0f grass %.0f patch %.0f box %.0f open %.0f; %d redone to the standard' % (('FAIL' if bad else 'ok', len(ids)) + tuple(np.mean(A, 0)) + (len(std),))); sys.exit(1 if bad else 0)
