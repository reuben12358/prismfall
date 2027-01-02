"""life.py - the Pokemon that live on the drawn maps, from the map's own lines to its events.  (Claude 2026-12-28)

    h.life('MACHOKE', 13, 47, 'walks', [(13, 51)], why='...')      the map's drawing says who, where and why
    put.py ID     writes data/life/ID.yaml, a line for each of them, as drawn
    build.py ID   adds them to the map as events, after everything else's, so no id already in use moves

An event is a picture and a name, nothing more: through, no commands.  The name says what it does, and plugins/Prismfall Core/104_MapLife.rb does it:

    Life:MACHOKE 1 walks way=D4.U4. face=2          the way is walked out here, square by square, so the game never has to look for one: 4 down, a rest, 4 up, a rest, for ever
    Life:LAPRAS 1 swims way=D6.R22.U7.L22. face=2
    Life:WINGULL 1 flies pts=40,26;52,23;58,34 face=4
    Life:KRABBY 2 grazes yard=00e7c4 face=2          the squares round home it may stand on: 5 by 5, a bit each, from the top left
    Life:KRABBY 1 bolts shy=3 face=2
    Life:DELIBIRD 1 held face=8                      stopped where it is, mid-step, half there: nothing moves it, it answers nothing, and you walk through it
    Life:STANTLER 1 stands face=8 turns=0            never looks round, not even when it's spoken to (h.life(..., turns=False))
    Life:LECHONK 2 walks way=L6.R6. kin=1 face=4     with the others of kin 1: they set out together, keep one pace, and wait for each other at the rests
"""
import os, re
from heapq import heappop, heappush
import numpy as np
import yaml

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'life')
DOES = ('stands', 'walks', 'grazes', 'sleeps', 'bolts', 'swims', 'flies', 'held', 'sits')
HELD = 175                                                                                         # how much of a held one is there, of 255: what the two stopped people on Stillwater (728) have
FACE = {'down': 2, 'left': 4, 'right': 6, 'up': 8}
WATER = (5, 6, 7, 8, 9)
SHADE = frozenset(__import__('json').load(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..', 'data', 'house_tiles.json')))['shade'])   # the tiles that are a building's shadow (tools/art/hand_houses.py)
WAY = {'D': (0, 1, 2), 'L': (-1, 0, 4), 'R': (1, 0, 6), 'U': (0, -1, 8)}
SPRITES = '/home/claude/ref/ebdx/Graphics/Characters/Followers'


def most(W, H): return max(22, min(48, round(W * H / 145)))                                      # 22 on a small map, 48 from 100 by 70 up: Reuben wants them full


def file(mid): return os.path.join(DATA, '%d.yaml' % mid)


ASLEEP = re.compile(r"(?<!isn't )\b(?:asleep|sleeps|gone to sleep|snores|nodding off)\b", re.I)


def settle(l):
    """A `flies` that never leaves its square isn't flying: it's on the sofa, the shelf, the rail, the winding gear.  The artists wrote it so because only a flying one may be drawn on something
    solid, and then the game hung it a tile up in the air and sent it round and round (Claude 2027-01-02: 327 of them).  So it `sits`, or it `sleeps` if that's what it's there for, top=True: on top of whatever that is"""
    if l['does'] == 'flies' and l['path'] and all(tuple(q) == tuple(l['at']) for q in l['path']): l.update(does='sleeps' if ASLEEP.search(l.get('why') or '') else 'sits', path=[], top=True)
    return l


def save(mid, alive):
    """as drawn, one to a line; no file for a map nobody lives on"""
    if not alive:
        if os.path.exists(file(mid)): os.remove(file(mid))
        return
    os.makedirs(DATA, exist_ok=True); q = lambda v: '"%s"' % str(v).replace('\\', '\\\\').replace('"', '\\"')
    with open(file(mid), 'w', encoding='utf-8') as f:
        f.write('# Who lives on map %d.  Written by mapgen/natural/put.py from the map\'s own drawing: change it there.\n' % mid)
        for l in alive:
            f.write('- {who: %s, at: [%d, %d], does: %s, path: [%s], face: %s, shy: %d, %swhy: %s}\n' % (
                l['who'], *l['at'], l['does'], ', '.join('[%d, %d]' % tuple(p) for p in l['path']), l['face'], l['shy'], ('' if l.get('turns', True) else 'turns: false, ') + ('top: true, ' if l.get('top') else ''), q(l['why'])))


def load(mid):
    return (yaml.safe_load(open(file(mid), encoding='utf-8')) or []) if os.path.exists(file(mid)) else []


class Ground:
    """what a Pokemon can stand on: L the three layers, ts the tileset, evs everything else on the map, [(x, y, name, direction)]: it keeps off their squares, and out of the way a trainer is looking"""
    def __init__(self, L, ts, evs=()):
        self.L, self.H, self.W, self.saw = L, L.shape[1], L.shape[2], sights(evs); self.taken = {(e[0], e[1]) for e in evs}
        self.pas, self.pri, self.tag = ts['passages'], ts['priorities'], ts['terrain_tags']

    def on(self, x, y): return 0 <= x < self.W and 0 <= y < self.H

    def over(self, x, y):
        """how far up the thing on this square is drawn, and the thing behind its head: the game has to draw it over both"""
        up = lambda a, b: max([self.pri[int(self.L[z, b, a])] for z in (0, 1, 2) if self.L[z, b, a]] + [0]) if self.on(a, b) else 0
        return int(max(up(x, y), up(x, y - 1) - 1, 0))

    def land(self, x, y, bit=0):
        if not self.on(x, y): return False
        for z in (2, 1, 0):
            t = int(self.L[z, y, x])
            if t == 0: continue
            g = self.tag[t]
            if g in WATER or g == 1: return False                                                # water; a ledge, which is only ever jumped
            if g == 13: continue
            p = self.pas[t]
            if p & 15 == 15 or p & bit: return False
            if self.pri[t] == 0: return True
        return True

    def water(self, x, y, bit=0):
        """open water: nothing built over it, no rock in it.  A building's shadow lying on it builds nothing (the Quagsire under the Barbican's wall, 284)"""
        if not self.on(x, y): return False
        for z in (2, 1, 0):
            t = int(self.L[z, y, x])
            if t == 0 or t in SHADE: continue
            if self.tag[t] in WATER: return True
            if self.pas[t] & 15 or self.pri[t] == 0: return False
        return False

    def step(self, x, y, k, wet):
        """can it go one square that way?"""
        dx, dy, d = WAY[k]; ok = self.water if wet else self.land
        return ok(x, y, 1 << d // 2 - 1) and ok(x + dx, y + dy, 1 << (10 - d) // 2 - 1) and (x + dx, y + dy) not in self.taken and (x + dx, y + dy) not in self.saw

    def straight(self, a, b, wet):
        for first in ('x', 'y'):
            h = ('R' if b[0] > a[0] else 'L') * abs(b[0] - a[0]); v = ('D' if b[1] > a[1] else 'U') * abs(b[1] - a[1]); w = h + v if first == 'x' else v + h; x, y = a
            for k in w:
                if not self.step(x, y, k, wet): break
                x += WAY[k][0]; y += WAY[k][1]
            else: return w

    def way(self, a, b, wet=False):
        """the letters from a to b: straight if it can be, else the way round with the fewest corners; None if there's none"""
        w = self.straight(a, b, wet)
        if w is not None: return w
        seen = {}; q = [(0, 0, a[0], a[1], '', None)]; n = 0
        while q:
            c, _, x, y, k0, prev = heappop(q)
            if (x, y, k0) in seen: continue
            seen[x, y, k0] = prev
            if (x, y) == tuple(b):
                out = ''; at = (x, y, k0)
                while at[2]: out = at[2] + out; at = seen[at]
                return out
            for k, (dx, dy, _d) in WAY.items():
                if self.step(x, y, k, wet): n += 1; heappush(q, (c + 1 + (.8 if k0 and k != k0 else 0), n, x + dx, y + dy, k, (x, y, k0)))

    def yard(self, x, y):
        """the 5 by 5 round home it can get to in two steps, as bits, and never a square where it would plug a gap"""
        got = {(x, y)}; edge = [(x, y)]
        for _ in range(2):
            new = [(a + WAY[k][0], b + WAY[k][1]) for a, b in edge for k in WAY if self.step(a, b, k, False)]; edge = [p for p in set(new) if p not in got and not self.plugs(*p)]; got |= set(edge)
        return sum(1 << (24 - (b - y + 2) * 5 - (a - x + 2)) for a, b in got)

    def plugs(self, x, y):
        n = [self.land(x + i, y + j) for i, j in ((0, -1), (1, -1), (1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1))]
        return sum(n[k] != n[k - 1] for k in range(8)) > 2 and sum(n) < 7


def short(w):
    """DDDD.UU. -> D4.U2."""
    out = ''; i = 0
    while i < len(w):
        j = i
        while j < len(w) and w[j] == w[i] and w[i] != '.': j += 1
        j = max(j, i + 1); out += w[i] + (str(j - i) if j - i > 1 else ''); i = j
    return out


def legs(l):
    """[(from, to)] all the way round.  A walker comes back the way it went, unless the path is a ring, ending nearer where it began than half its length; a swimmer always closes the ring"""
    p = [tuple(l['at'])] + [tuple(q) for q in l['path']]; far = lambda a, b: abs(a[0] - b[0]) + abs(a[1] - b[1]); ring = l['does'] != 'walks' or far(p[-1], p[0]) <= sum(far(a, b) for a, b in zip(p, p[1:])) / 2
    p += [p[0]] if ring else p[-2::-1]; return list(zip(p, p[1:]))


def kin(alive):
    """{place in the list: which family}: the ones drawn side by side, setting out the same way on ways the same length, are together: a mother and her young, three in a line.  Not the ones that only shuffle on the spot"""
    far = lambda l: sum(abs(a[0] - b[0]) + abs(a[1] - b[1]) if l['does'] != 'flies' else ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** .5 for a, b in legs(l)); out = {}; n = 0
    def off(l): (x, y), (u, v) = legs(l)[0]; return (np.sign(u - x), 0) if abs(u - x) >= abs(v - y) else (0, np.sign(v - y))                        # which way it sets out
    who = [i for i, l in enumerate(alive) if l['does'] in ('walks', 'swims', 'flies') and l['path'] and far(l) >= 8]
    for i in who:
        for j in who:
            a, b = alive[i], alive[j]
            if j <= i or a['does'] != b['does'] or off(a) != off(b) or len(legs(a)) != len(legs(b)) or max(abs(a['at'][k] - b['at'][k]) for k in (0, 1)) > 3 or abs(far(a) - far(b)) > max(3, .15 * far(a)): continue
            if i not in out and j in out: out[i] = out[j]
            elif i not in out: n += 1; out[i] = n
            out[j] = out[i]
    return out


def name(l, n, g, k=0):
    """what the event is called, which is all the game knows about it; raises ValueError if it can't be done"""
    x, y = l['at']; d = l['does']; f = [' face=%d' % FACE[l['face']]]
    if d in ('walks', 'swims'):
        w = ''
        for a, b in legs(l):
            s = g.way(a, b, d == 'swims')
            if s is None: raise ValueError('no way from %d,%d to %d,%d%s' % (*a, *b, ' that nobody waiting to battle is looking down' if Ground(g.L, dict(passages=g.pas, priorities=g.pri, terrain_tags=g.tag)).way(a, b, d == 'swims') is not None else ''))
            w += s + ('.' if s else '')
        f.insert(0, ' way=' + short(w))
    elif d == 'flies': f.insert(0, ' pts=' + ';'.join('%d,%d' % tuple(p) for p in [(x, y)] + list(l['path'])))
    elif d == 'grazes': f.insert(0, ' yard=%06x' % g.yard(x, y))
    if l.get('top'): f.insert(0, ' on=%d' % g.over(x, y))
    elif d == 'bolts': f.insert(0, ' shy=%d' % l.get('shy', 3))
    if k: f.insert(1, ' kin=%d' % k)
    if not l.get('turns', True): f.append(' turns=0')
    return 'Life:%s %d %s%s' % (l['who'], n, d, ''.join(f))


def others(evs):
    """everything on a built map but these: [(x, y, name, direction)], a line for each way one of them can be found looking"""
    return [t for e in evs if not e.name.startswith('Life:') for t in sorted({(e.x, e.y, e.name, p.graphic.direction if p.graphic.character_name else 0) for p in e.pages})]


def reach(L, ts, evs):
    """the ground people walk on: all that hangs together with a way in or out, or with somebody who's waiting to battle"""
    g = Ground(L, ts); evs = list(evs); ways = [e for e in evs if re.search(r'trainer\(', e.name, re.I) or any(c.code == 201 for p in e.pages for c in p.list)]; at = [(e.x + i, e.y + j) for e in ways or evs for i, j in ((0, 0), (0, 1), (0, -1), (1, 0), (-1, 0))]
    got = {p for p in at if g.land(*p)}; q = list(got)
    while q:
        x, y = q.pop()
        for k, (dx, dy, _d) in WAY.items():
            if (x + dx, y + dy) not in got and g.step(x, y, k, False): got.add((x + dx, y + dy)); q.append((x + dx, y + dy))
    return got


def events(mid, L, ts, evs, first, warn=lambda m: None):
    """{id: event} for everybody on the map, numbered from `first`; evs: everything else on it, as others() tells it"""
    import rpg as G
    g = Ground(L, ts, evs); n = {}; out = {}; them = load(mid); fam = kin(them)
    for j, l in enumerate(them):
        n[l['who']] = n.get(l['who'], 0) + 1; x, y = l['at']; d = l['does']
        try: s = name(l, n[l['who']], g, fam.get(j, 0))
        except ValueError as e: warn('LIFE %s at %d,%d: %s' % (l['who'], x, y, e)); continue
        held = d == 'held'                                                                           # caught in the middle of a step: the second or the fourth picture of its four, and it stays on it
        pg = G.page(gfx=G.graphic('Followers/' + l['who'], FACE[l['face']], 1 + 2 * ((x + y) % 2) if held else 0, opacity=HELD if held else 255), through=True, step_anime=d not in ('sleeps', 'held'), walk_anime=not held, dir_fix=held, on_top=d == 'flies', speed=2 if d in ('walks', 'grazes', 'swims') else 3)
        out[first] = G.event(first, s, x, y, [pg]); first += 1
    return out


def sights(evs):
    """the squares trainers are watching: evs is [(x, y, name, direction)]"""
    out = {}
    for x, y, nm, d in evs:
        m = re.search(r'(?:trainer|sight)\((\d+)\)', nm or '', re.I)
        if m and d in (2, 4, 6, 8):
            for i in range(1, int(m[1]) + 1): out[x + {4: -i, 6: i}.get(d, 0), y + {2: i, 8: -i}.get(d, 0)] = nm
    return out


def faults(alive, L, ts, evs, reached=None):
    """everything wrong with a map's list, in words.  evs: [(x, y, name, direction)] of everything else on the map"""
    g = Ground(L, ts, evs); saw = g.saw; out = []; at = set()
    if len(alive) > most(g.W, g.H): out.append('LIFE %d of them, and %d is the most a map this size takes' % (len(alive), most(g.W, g.H)))
    for l in alive:
        (x, y), d = l['at'], l['does']; say = lambda t: out.append('LIFE %s at %d,%d: %s' % (l['who'], x, y, t)); n = len(out)
        if not os.path.exists(os.path.join(SPRITES, l['who'] + '.png')): say('no such sprite')
        if not str(l.get('why') or '').strip(): say('nobody says why')
        if d not in DOES: say('nothing does "%s"' % d); continue
        for q in [(x, y), *map(tuple, l['path'])]:
            if not g.on(*q): say('%d,%d is off the map' % q)
            elif d == 'flies' or l.get('top'): continue
            elif d == 'swims' and not g.water(*q): say('%d,%d is not open water' % q)
            elif d == 'held' and not (g.land(*q) or g.water(*q)): say('%d,%d is solid' % q)                 # (on the ground or on the water: whatever it was doing when it stopped)
            elif d not in ('swims', 'held') and not g.land(*q): say('%d,%d is solid' % q)
            elif q in g.taken: say('%d,%d already has something on it' % q)
            elif q in saw: say('%d,%d is where %s is looking' % (*q, saw[q]))
        if (x, y) in at and d != 'flies': say('two of them on one square')
        at.add((x, y))
        if d in ('stands', 'sits', 'sleeps', 'grazes') and not l.get('top') and (reached is None or (x, y) in reached) and g.plugs(x, y): say('it plugs a gap: people have to get past')
        if d in ('walks', 'swims', 'flies') and not l['path']: say('it needs a path')
        elif d in ('walks', 'swims') and len(out) == n:
            try: name(l, 1, g)
            except ValueError as e: say(str(e))
    return out
