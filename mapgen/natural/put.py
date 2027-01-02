"""put.py ID ... : put drawn maps (natural/drawn/NAME_ID.py) into the game: proves each one first, writes its ground, its tileset and who lives there, then says what to build.  (Claude 2026-12-28)"""
import glob, importlib, os, re, sys
_M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, _M); sys.path.insert(0, os.path.join(_M, 'natural', 'drawn'))
from natural.prove import *
from natural import life
sys.path.insert(0, os.path.join(_M, 'natural', 'drawn'))                       # the drawing in this tree, not a draft of the same name (prove.py looks in MAP_DRAFTS first)


def spec(mid):
    """the map's spec, by the id inside it: 548's file is called 525_deepwood_cocoonfall"""
    return [q for q in glob.glob(os.path.join(_M, 'specs', '*.yaml')) if re.search(r'(?m)^id: *%d\b' % mid, open(q, encoding='utf-8').read())][:1]


def part_of(t, mid):
    """several small rooms can share a spec file: (what's before this map's own part, the part, what's after)"""
    C = re.split(r'(?m)^(?=---[ \t]*$)', t); k = [i for i, c in enumerate(C) if re.search(r'(?m)^id: *%d\b' % mid, c)]
    return ''.join(C[:k[0]]), C[k[0]], ''.join(C[k[0] + 1:])


def shift(t, x, y, a, b):
    """whatever stands at (x, y) in a side cave's spec, put at (a, b)"""
    B = re.split(r'(?m)^(?=- type: )', t); at = r'(?m)^  at: *\[ *%d, *%d *\]' % (x, y); k = [i for i, c in enumerate(B) if re.search(at, c)]
    if len(k) != 1: raise SystemExit('%d things at (%d, %d) in the spec' % (len(k), x, y))
    B[k[0]] = re.sub(at, '  at: [%d, %d]' % (a, b), B[k[0]], count=1); return ''.join(B)


DOOR = re.compile(r" Door \((\d+),(\d+)\)$")


def furnish(mid, doors, signs):
    """a town drawn with other houses has its doors elsewhere.  In the drawing: DOORS = {(x, y): (new x, new y)}, keyed by the numbers in the door's own name ("Saltmere Door (4,6)"), for the doors with nothing behind
    them but a line; one that isn't in it goes, with its house.  SIGNS = {'Bell tower': (x, y)}: a sign, by its name.  Real doors and everything else stay where the story has them.  -> the spec's new text, the anchors as they
    will be; safe to run twice"""
    import copy
    f = spec(mid)[0]; s = open(f, encoding='utf-8').read(); B = re.split(r'(?m)^(?=- type: )', s); out = []; a = copy.deepcopy(anchor(mid)); left = dict(signs or {})
    for b in B:
        n = re.search(r"(?m)^  name: *['\"]?(.*?)['\"]?$", b); n = n[1] if n else ''; m = DOOR.search(n); to = None
        if m and doors is not None and b.startswith('- type: event'):
            k = (int(m[1]), int(m[2])); to = doors.get(k)
            if to is None: continue
        elif b.startswith('- type: sign') and n in left: to = left.pop(n)
        out.append(re.sub(r'(?m)^  at: *(?:\[ *\d+, *\d+ *\]|\n  *- *\d+\n  *- *\d+$)', '  at: [%d, %d]' % to, b, count=1) if to else b)
    if left: raise SystemExit('no such sign on %d: %s' % (mid, ', '.join(left)))
    E = []; beside = dict(((tuple(q), nb) for q, nb in a['beside'])); must = a['must']
    for x, y, kind, n, g in a['events']:
        m = DOOR.search(n); to = doors.get((int(m[1]), int(m[2]))) if m and doors is not None else (signs or {}).get(n) if kind == 'spot' else (x, y)
        if (m and doors is not None) or (kind == 'spot' and n in (signs or {})): must[y, x] = False; nb = beside.pop((x, y), None)
        else: to = (x, y)
        if to: E.append((*to, kind, n, g))
    a['events'] = E; a['beside'] = list(beside.items()); return ''.join(out), a


def shut_doorways(h, out, events):
    """a doorway with no door event in it is drawn and shut, or you could stand in it"""
    live = {(e[0], e[1]) for e in events}
    for x, y in getattr(h, 'doorways', ()):
        if (x, y) not in live and 0 <= x < out.shape[2] and 0 <= y < out.shape[1]:
            for L in {id(h.out): h.out, id(out): out}.values():
                if L[2, y, x] != 505:
                    if L[2, y, x] and L[1, y, x]: L[0, y, x] = L[1, y, x]                     # a door two sheets deep: the lower one goes under, or the grass shows through
                    L[1, y, x] = L[2, y, x] or L[1, y, x]; L[2, y, x] = 505


def painted(h):
    """the buildings on a drawing that code painted: none, once a town is re-housed"""
    import json
    J = json.load(open(os.path.join(_M, 'data', 'art_inventory.json'))); bad = {o['name'] for o in J['pieces'] if o['cls'] in ('houses', 'roofs')} - {'vb_bell', 'vb_rack'}
    return sorted({i[3] for i in h.items if len(i) > 3 and i[3] in bad})


def put(mid, force=False):
    f = glob.glob(os.path.join(_M, 'natural', 'drawn', '*_%d.py' % mid))[0]; m = importlib.import_module(os.path.basename(f)[:-3]); h = m.h; out = h.paint(); big = RD.tilesets()[h.tid]['tileset_name'] == 'PF Rejuv'             # the next three know the big sheet's numbers and nobody else's
    if big:
        import house_swap, rooms, tall; out = house_swap.at_home(out, mid)
        out = tall.raise_(rooms.dress(out, mid))                                                  # a room's real walls and floors; what stands higher than the coded thing it took the place of
    mv, new = getattr(m, 'MOVED', None), getattr(m, 'NAME', None)
    if (mv or new) and '_oa_' not in ''.join(spec(mid)): raise SystemExit('%d moves or renames things, and only the side caves may (their specs are ours, no story layer reads them)' % mid)
    doors, signs = getattr(m, 'DOORS', None), getattr(m, 'SIGNS', None); text, a = furnish(mid, doors, signs) if doors is not None or signs else (None, None)
    shut_doorways(h, out, (a or anchor(mid))['events'])
    msg, _ = check(h, mid, mv, getattr(m, 'WAIVE', ()), a); say = [l for l in msg if not l.startswith(('SHUT 0', 'CUT OFF 0'))]; bad = [l for l in say if not l.startswith('NOTHING TO SEE')]
    for l in say: print(mid, l)
    if bad and not force: print(mid, 'NOT put in'); return False
    import passguard; a = a or anchor(mid); passguard.guard(out, h.tid, [(e[0], e[1]) for e in a['events']], 'map %d' % mid)
    import cave_doors; out = cave_doors.stamp(out, mid)                                            # the ways into the side caves (data/cave_doors.txt)
    r = os.path.join(_M, 'data', 'raw', '%d.npy' % mid); old = np.load(r); np.save(r, out.astype(old.dtype))
    sp = spec(mid)[0]; s = open(sp, encoding='utf-8').read(); pre, own, post = part_of(text or s, mid)
    if not re.search(r'(?m)^raw: ', own): raise SystemExit('%d is built from letters or a template still: give its spec raw: data/raw/%d.npy and tileset: %d first' % (mid, mid, h.tid))
    t = pre + re.sub(r'(?m)^tileset: *\d+', 'tileset: %d' % h.tid, own, count=1) + post
    for (x, y), (a, b) in (mv or {}).items():                                # MOVED = {(old square): (new square)}, and safe to run twice
        if re.search(r'(?m)^  at: *\[ *%d, *%d *\]' % (x, y), t): t = shift(t, x, y, a, b)
    if new: old = re.search(r'(?m)^name: *(.+)$', t)[1]; t = re.sub(r'(?m)^name: .+$', lambda _: 'name: ' + new, t, count=1); t = re.sub(r'\{Name: ["\']?%s["\']?,' % re.escape(old.strip('"\'')), lambda _: '{Name: "%s",' % new, t)
    if t != s: open(sp, 'w', encoding='utf-8').write(t)
    life.save(mid, getattr(h, 'alive', []))                            # who lives there: data/life/ID.yaml, which build.py turns into events
    print(mid, 'put in', out.shape, 'tileset', h.tid, '%d Pokemon' % len(getattr(h, 'alive', []))); return True


if __name__ == '__main__': sys.exit(0 if all([put(int(i), '--force' in sys.argv) for i in sys.argv[1:] if i.isdigit()]) else 1)
