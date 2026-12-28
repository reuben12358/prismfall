"""survey.py ID : what has to stay where it is on a map, as a picture made of letters to draw over (Claude 2026-12-28).
  D a door or a way to another map   T a trainer   P a person   S a sign or a thing   t a place that starts a scene   * a square a scene walks on, or that has to stay open
  . ground you can reach now   ~ water   (blank) shut      and under it the list, with coordinates"""
import os, sys
_M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, _M)
from natural import anchors


def survey(mid, base=None):
    b = os.environ.get('MAP_BASE', '/home/claude/scratch/base/maps_out')
    if os.path.isdir(b): anchors.reach(b)
    a = anchors.Anchors(mid); g = [[' '] * a.W for _ in range(a.H)]
    for y in range(a.H):
        for x in range(a.W): g[y][x] = '*' if a.must[y, x] else '~' if a.water[y, x] else '.' if a.land[y, x] and a.reached[y, x] else ' '
    L = {'warp': 'D', 'trainer': 'T', 'person': 'P', 'thing': 'S', 'trigger': 't', 'spot': 's'}
    for e in a.m.events.values():
        if 0 <= e.y < a.H and 0 <= e.x < a.W: g[e.y][e.x] = L.get(a.kind[e.id], 's')
    return a, [''.join(r) for r in g]


if __name__ == '__main__':
    a, g = survey(int(sys.argv[1])); full = '-l' in sys.argv
    print(a.W, 'x', a.H, 'exits', a.exits, 'sides', sorted(a.sides), 'tileset', a.spec.get('tileset'))
    print('#   ' + ''.join(str(x // 10) if x % 10 == 0 else ' ' for x in range(a.W))); print('#   ' + ''.join(str(x % 10) for x in range(a.W)))
    for y, r in enumerate(g): print('%02d|%s' % (y, r))
    if full:
        for e in sorted(a.m.events.values(), key=lambda e: (e.y, e.x)): print((e.x, e.y), a.kind[e.id], e.name, '' if any(p.graphic.character_name or p.graphic.tile_id for p in e.pages) or a.land[e.y, e.x] else '<- something solid stands here')
