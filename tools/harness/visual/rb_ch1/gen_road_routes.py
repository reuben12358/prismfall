#!/usr/bin/env python3
"""The walker's routes through the road rooms, from their proofs (mapgen/puzzles/road.py; Claude, 2026-12-22).

    python3 -I tools/harness/visual/rb_ch1/gen_road_routes.py      # prints ROUTES for 090_RoadRooms.rb

Each entry is [route, the exit's offset from the start]. A grid room's shortest solution becomes key presses: a step is an upper-case letter; a push is the lower-case letter
(face the crate and use it: the crate's own event moves it) and then the step into the tile it left. A lantern room's
becomes the lanterns to light, in order.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))))
if not os.path.isdir(os.path.join(ROOT, 'mapgen')):
    ROOT = os.environ.get('PRISM_ROOT', '/home/claude/prismfall')
sys.path.insert(0, os.path.join(ROOT, 'mapgen'))
from puzzles import road as P  # noqa: E402

D = {'U': (0, -1), 'D': (0, 1), 'L': (-1, 0), 'R': (1, 0)}


def keys(rows, path):
    g = P.Grid(rows)
    pos, crates, filled = g.start, set(g.crates0), set()
    out = []
    for d in path:
        dx, dy = D[d]
        n = (pos[0] + dx, pos[1] + dy)
        if n in crates:
            t = (n[0] + dx, n[1] + dy)
            crates.discard(n)
            if g.ch(t) == 'H' and t not in filled:
                filled.add(t)
            else:
                crates.add(t)
            out.append(d.lower() + d)
            pos = n
            continue
        out.append(d)
        pos = n
        while g.ch(pos) == 'I':                       # the player slides on: one key
            u = (pos[0] + dx, pos[1] + dy)
            if u in crates or not g.floorlike(u, crates, filled, True) and g.ch(u) not in 'rbx':
                break
            pos = u
    return ''.join(out)


def main():
    print('  ROUTES = {')
    for rid, spec in P.ROAD.items():
        if 'rows' in spec:
            ok, out = P.grid_room(rid, spec['rows'], spec['rating'])
            path = out[0].rsplit(': ', 1)[1].strip()
            g = P.Grid(spec['rows'])
            ex = sorted(g.exit)[0]
            print('    :%s => [%r, [%d, %d]],' % (rid.lower(), keys(spec['rows'], path), ex[0] - g.start[0], ex[1] - g.start[1]))
        else:
            nr, nc, st, mv = spec['lanterns']
            ok, out = P.lantern_room(rid, nr, nc, st, spec['rating'], mv)
            idx = [(int(y) - 1) * nc + (int(x) - 1) for x, y in re.findall(r'lantern (\d+),(\d+)', out[0])]
            print('    :%s => [%r, nil],' % (rid.lower(), idx))
    print('  }')


if __name__ == '__main__':
    main()
