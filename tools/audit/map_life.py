"""map_life.py [--check] [ID...] : the Pokemon that live on the maps, checked.  (Claude 2026-12-28; plugins/Prismfall Core/104_MapLife.rb, mapgen/natural/life.py)
For every map with a list (mapgen/data/life/ID.yaml, written by put.py from the drawing): each of them has a sprite and a reason, stands on open ground or in open water, off every event and out of every trainer's
sight, plugs no gap, has a way to walk, and there aren't too many for the map (life.most).  And the built map has exactly these, after everything else, as pictures with nothing to run.
--ids REV      also: every other event on these maps has the id and the name it had at REV (HEAD~1, main...)"""
import collections, os, subprocess, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); sys.path[:0] = [os.path.join(ROOT, 'mapgen'), os.path.join(ROOT, 'mapgen', 'layouts')]
import render as RD, rmarshal as M
from natural import life


def look(i, T, rev=None):
    p = os.path.join(ROOT, 'maps_out', 'Data', 'Map%03d.rxdata' % i); m = M.load_file(p); L, ts = m.data.data, T[m.tileset_id]; alive = life.load(i); out = []
    for l in alive: l['at'] = tuple(l['at']); l['path'] = [tuple(q) for q in l['path']]
    mine = {e.id: e for e in m.events.values() if e.name.startswith('Life:')}; rest = {e.id: e for e in m.events.values() if e.id not in mine}
    evs = life.others(rest.values()); out += life.faults(alive, L, ts, evs, life.reach(L, ts, rest.values()))
    if out: return alive, out
    want = [(e.name, e.x, e.y) for e in life.events(i, L, ts, evs, 1).values()]; have = [(e.name, e.x, e.y) for _, e in sorted(mine.items())]
    if want != have: out.append('the built map is OUT OF DATE: %d of them, and the list has %d (mapgen/build.py %d)' % (len(have), len(want), i))
    if mine and rest and min(mine) < max(rest): out.append('one of them has an id among the others: %s' % mine[min(mine)].name)
    for e in mine.values():
        if len(e.pages) != 1 or not e.pages[0].through or any(c.code for c in e.pages[0].list): out.append('%s is more than a picture' % e.name)
    if rev:
        was = M.loads(subprocess.run(['git', '-C', ROOT, 'show', '%s:maps_out/Data/Map%03d.rxdata' % (rev, i)], capture_output=True, check=True).stdout); a = {e.id: (e.name, e.x, e.y) for e in was.events.values() if not e.name.startswith('Life:')}
        wrong = [(k, v[0], rest[k].name if k in rest else None) for k, v in a.items() if k not in rest or rest[k].name != v[0]]; moved = [(k, e.name) for k, e in rest.items() if k in a and a[k][1:] != (e.x, e.y)]
        if wrong: out.append('event ids are not what they were at %s: %s' % (rev, wrong[:4]))
        if moved: print('%4d  (%d of the others stand on another square than at %s, under the same id)' % (i, len(moved), rev))
    return alive, out


if __name__ == '__main__':
    a = sys.argv[1:]; rev = a[a.index('--ids') + 1] if '--ids' in a else None; have = sorted(int(f[:-5]) for f in os.listdir(life.DATA) if f.endswith('.yaml')) if os.path.isdir(life.DATA) else []
    ids = [int(v) for v in a if v.isdigit()] or have; T = RD.tilesets(); bad = 0; n = 0; does = collections.Counter()
    for i in ids:
        alive, out = look(i, T, rev); n += len(alive); does.update(l['does'] for l in alive); bad += bool(out)
        if '--check' not in a: print('%4d  %2d: %s' % (i, len(alive), ', '.join('%s %s' % (l['who'].capitalize(), l['does']) for l in alive)))
        for t in out: print('%4d  %s' % (i, t))
    print('map_life: %s  %d Pokemon on %d maps (%s)%s' % ('FAIL, %d maps' % bad if bad else 'ok', n, len(ids), ', '.join('%d %s' % (v, k) for k, v in does.most_common()), '; every other event has the id it had at %s' % rev if rev and not bad else '')); sys.exit(1 if bad else 0)
