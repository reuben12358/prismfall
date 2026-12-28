"""prove.py MODULE ID [OUT.png [scale]] : is a drawn map safe to put in the game as it stands?  (Claude 2026-12-28)
Every square a scene, a door or a trainer needs is open and can be walked to; and what could only be reached some other way before still can't be walked to."""
import importlib, os, pickle, sys
_M = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); sys.path.insert(0, _M); sys.path.insert(0, os.path.join(_M, 'natural', 'drawn')); sys.path.insert(0, os.environ.get('MAP_DRAFTS', '/home/claude/scratch/m2'))
from natural.hand import *
C = '/tmp/prismfall_anchors'
BASE = os.environ.get('MAP_BASE', '/home/claude/scratch/base/maps_out')            # the game as it was before the maps were drawn by hand (git archive 08be95f2 maps_out/Data): what a map has to keep is read there


def anchor(mid):
    f = '%s/%d.pkl' % (C, mid); base = BASE if os.path.isdir(BASE) else None
    if os.path.exists(f): return pickle.load(open(f, 'rb'))
    from natural import anchors
    if base: anchors.reach(base)
    a = anchors.Anchors(mid); d = dict(must=a.must, reached=a.reached & a.land, land=a.land, water=a.water, start=a.start, seeds=sorted(a.seeds), exits=a.exits, sides=sorted(a.sides), W=a.W, H=a.H, beside=a.beside, bridge=a.bridge, tileset=a.spec.get('tileset'),
                                       events=[(e.x, e.y, a.kind[e.id], e.name, [(p.graphic.character_name, p.graphic.direction) for p in e.pages if p.graphic.character_name][:1]) for e in a.m.events.values()])
    os.makedirs(C, exist_ok=True); pickle.dump(d, open(f, 'wb')); return d


def check(h, mid, moved=None, waive=()):
    """moved: {(x, y): (x, y)} for the things that go somewhere else on the new map"""
    import passguard, contextlib, io
    a = anchor(mid); mv = moved or {}
    with contextlib.redirect_stdout(io.StringIO()): passguard.guard(h.out, h.tid, [(e[0], e[1]) for e in a['events']], 'map %d' % mid)          # the build shuts what is solid under a decoration: judge the map as it will be
    L = h.out; ts = RD.tilesets()[h.tid]; H, W = L.shape[1:]; msg = []
    def op(x, y):
        for z in (2, 1, 0):
            t = int(L[z, y, x])
            if t == 0: continue
            if ts['terrain_tags'][t] in (5, 6, 7, 8, 9): return False
            if ts['passages'][t] & 15 == 15: return False
            if ts['priorities'][t] == 0: return True
        return True
    if (W, H) != (a['W'], a['H']): msg.append('size %dx%d was %dx%d' % (W, H, a['W'], a['H']))
    st = [mv.get(s, s) for s in a['start']]; st = [s for s in st if 0 <= s[0] < W and 0 <= s[1] < H and op(*s)]; got = set()
    parts = []
    for s in st:
        if s not in got: g = walk(L, h.tid, s); parts.append((len(g), s)); got |= g
    parts.sort(reverse=True); was, _n = ND.label(a['land']); big = parts[0][1] if parts else None; old = {v: k for k, v in mv.items()}; wl = lambda s: was[old.get(s, s)[1], old.get(s, s)[0]]
    live = {(e[0], e[1]) for e in a['events']}
    small = [(n, s) for n, s in parts[1:] if wl(s) == wl(big) and (n > 40 or walk(L, h.tid, s) & live)]                                    # only what hung together before
    if small: msg.append('APART from the rest: %s' % ' '.join('%d,%d(%d)' % (*s, n) for n, s in small))
    must = [(int(x), int(y)) for y, x in np.argwhere(a['must'])]
    gone = {p for p in mv}; must = [p for p in must if p not in gone and p not in waive]
    ev = {(e[0], e[1]): e for e in a['events']}
    shut = [p for p in must if not op(*p) and not (p in ev and ev[p][2] == 'spot' and any((p[0] + i, p[1] + j) in got for i, j in ((0, 1), (0, -1), (1, 0), (-1, 0))))]; lost = [p for p in must if op(*p) and p not in got and a['reached'][p[1], p[0]]]
    msg.append('SHUT %d: %s' % (len(shut), ' '.join('%d,%d%s' % (*p, '=' + ev[p][3] if p in ev else '') for p in shut[:60])))
    msg.append('CUT OFF %d: %s' % (len(lost), ' '.join('%d,%d%s' % (*p, '=' + ev[p][3] if p in ev else '') for p in lost[:40])))
    far = []
    for (x, y), nb in a['beside']:
        x, y = mv.get((x, y), (x, y))
        if not any((x + dx, y + dy) in got for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0))): far.append('%s@%d,%d' % (ev.get((x, y), (0, 0, 0, '?'))[3], x, y))
    if far: msg.append('NOBODY CAN TALK TO: ' + '; '.join(far))
    new = [(e[0], e[1], e[3]) for e in a['events'] if (e[0], e[1]) in got and a['land'][e[1], e[0]] and not any(0 <= e[1] + j < a['H'] and 0 <= e[0] + i < a['W'] and a['reached'][e[1] + j, e[0] + i] for i, j in ((0, 0), (0, 1), (0, -1), (1, 0), (-1, 0)))]
    if new: msg.append('COMES OPEN: %s' % new[:12])
    bare = [(x, y, n) for x, y, k, n, g in a['events'] if not g and k == 'spot' and 'Door' not in n and not a['land'][y, x] and op(*mv.get((x, y), (x, y)))]
    if bare: msg.append('NOTHING TO SEE where there was something: ' + '; '.join('%s@%d,%d' % (n, x, y) for x, y, n in bare))
    for l in getattr(h, 'alive', []):                                                              # the Pokemon that live here: on ground they can stand on, and not in anybody's way
        (x, y), d = l['at'], l['does']; say = lambda t: msg.append('LIFE %s at %d,%d: %s' % (l['who'], x, y, t))
        if not os.path.exists(os.path.join(RD.GFX, 'Characters', 'Followers', l['who'] + '.png')): say('no such sprite')
        for q in [(x, y), *l['path']]:
            if not (0 <= q[0] < W and 0 <= q[1] < H): say('off the map'); continue
            if d == 'flies': continue
            if d == 'swims':
                if not any(ts['terrain_tags'][int(L[z, q[1], q[0]])] in (5, 6, 7, 8, 9) for z in range(3)): say('%s is not water' % (q,))
            elif not op(*q): say('%s is solid' % (q,))
            if q in live: say('%s already has something on it' % (q,))
        if d in ('stands', 'sleeps', 'grazes') and (x, y) in got:                                     # does it plug the way?
            n = [(x + i, y + j) in got for i, j in ((0, -1), (1, -1), (1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1))]
            if sum(n[k] != n[k - 1] for k in range(8)) > 2 and sum(n) < 7: say('it plugs a gap: people have to get past')
        if d in ('walks', 'swims', 'flies') and len(l['path']) < 1: say('it needs a path')
    bad = [b for b in h.bad if not (getattr(h, 'ridges', False) and b[2] == 'thin')]                # h.ridges = True: dunes, where a ridge may be one tile across
    if bad: msg.append('LINES: %s' % bad)
    if h.deep: msg.append('TOO DEEP: %s' % h.deep[:12])
    return msg, got


def people(h, mid, moved=None):
    a = anchor(mid); seen = set()
    for x, y, k, n, g in a['events']:
        x, y = (moved or {}).get((x, y), (x, y))
        if g and (x, y) not in seen and 'epilogue' not in n: seen.add((x, y)); h.people.append((g[0][0], x, y, g[0][1]))


if __name__ == '__main__':
    m = importlib.import_module(sys.argv[1]); mid = int(sys.argv[2]); h = m.h; h.paint(); mv = getattr(m, 'MOVED', None)
    for l in check(h, mid, mv, getattr(m, 'WAIVE', ()))[0]: print(l)
    if len(sys.argv) > 3: h.people = []; people(h, mid, mv); print(h.picture(sys.argv[3], float(sys.argv[4]) if len(sys.argv) > 4 else 0.7))
