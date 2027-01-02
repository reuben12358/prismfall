#!/usr/bin/env python3
"""map_strips.py [ID...] : can you walk round the squares that start a story scene?  (Claude 2027-01-02, after Roman's line on 613 turned out to be five squares on a field twenty-five wide)

A scene that catches everybody who comes by is a row of squares with one name and a number ("RB Roman wall 3").  Redraw the map under it and the road may be somewhere else, or wider.
For every such row on a map drawn by hand: with the row closed, could you still get from one side of it to the other?  It says so only where the map as it was before (commit 08be95f2, as in
map_ways.py) had no way round, or where the row was laid since.  mapgen/data/strips_ok.txt lists the ones that are meant: `ID | name without its number | why`."""
import collections, contextlib, io, os, re, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); sys.path[:0] = [os.path.join(ROOT, 'tools', 'audit'), os.path.join(ROOT, 'mapgen')]
import map_ways as W

def rows(m, gone=()):
    """{name without its number: its squares} for every row of two or more that starts something when you step on it"""
    g = collections.defaultdict(set)
    for e in m.events.values():
        if e.name in gone: continue
        k = re.match(r'(.*\S)\s+\d+$', e.name)
        if k and any(p.trigger in (1, 2) and p.through and len(p.list) > 6 for p in e.pages): g[k.group(1)].add((e.x, e.y))
    away = {n for n in g for e in m.events.values() if e.name.startswith(n) and any(c.code == 201 or c.code in (355, 655) and 'player_new_map_id' in str(c.parameters) for p in e.pages for c in p.list)}
    return {n: s for n, s in g.items() if len(s) > 1 and n not in away}                      # a row of doors is a way off the map, not a scene

def shut_on_new_saves():
    """{(map, event name)} the old story's people and lines, which a new save never meets (Core 053 and 057)"""
    out, cur = set(), None
    for l in open(os.path.join(ROOT, 'plugins', 'Prismfall Core', '053_StoryReboot.rb'), encoding='utf-8'):
        k = re.match(r'\s+(\d+) => \[', l); cur = int(k.group(1)) if k else cur
        if cur: out |= {(cur, n) for n in re.findall(r'"((?:[^"\\]|\\.)*)"', l)}
        if ']' in l: cur = None
    for l in open(os.path.join(ROOT, 'plugins', 'Prismfall Core', '057_RebootOldStory.rb'), encoding='utf-8'):
        k = re.match(r'\s+\[(\d+), "((?:[^"\\]|\\.)*)"\] =>', l)
        if k: out.add((int(k.group(1)), k.group(2)))
    return out

def parts(m, ts, shut):
    """the ground on each side of a closed row: how many pieces of any size touch it, and whether they hang together some other way"""
    near = {(x + a, y + b) for x, y in shut for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= x + a < m.width and 0 <= y + b < m.height} - shut; out = []
    for s in sorted(near):
        if any(s in f for f in out): continue
        f = W.flood(m.data.data, ts, s, shut, 0)
        if len(f) > 25: out.append(f)
    return len(out)

if __name__ == '__main__':
    N = os.path.join(ROOT, 'mapgen', 'natural', 'done.txt'); ids = [int(v) for v in sys.argv[1:] if v.isdigit()] or [int(l.split()[0]) for l in open(N, encoding='utf-8') if len(l.split()) > 2 and l.split()[2] == 'hand']
    okf = os.path.join(ROOT, 'mapgen', 'data', 'strips_ok.txt'); fine = {(int(a), b.strip()) for a, b in (l.split('|')[:2] for l in open(okf, encoding='utf-8') if l[:1].isdigit())} if os.path.exists(okf) else set()
    G = shut_on_new_saves(); T, TB, bad, n = W.RD.tilesets(), W.tiles_then(), 0, 0
    for i in ids:
        m = W.M.load_file(os.path.join(ROOT, 'maps_out', 'Data', 'Map%03d.rxdata' % i)); R = rows(m, {n for k, n in G if k == i})
        if not R: continue
        with contextlib.redirect_stdout(io.StringIO()): b = W.before(i)
        for name, s in sorted(R.items()):
            n += 1
            if (i, name) in fine or parts(m, T[m.tileset_id], s) != 1: continue
            was = parts(b, TB[b.tileset_id], s) if b is not None and max(x for x, _ in s) < b.width and max(y for _, y in s) < b.height else None
            if was == 1 and '-v' not in sys.argv: continue
            bad += 1; print('%4d %s: you can walk round its %d squares (%s)%s' % (i, name, len(s), ' '.join('%d,%d' % v for v in sorted(s)[:12]), '' if was != 1 else ', and could before'))
    print('map_strips: %s (%d rows, %d you can walk round)' % ('FAIL' if bad else 'ok', n, bad)); sys.exit(1 if bad else 0)
