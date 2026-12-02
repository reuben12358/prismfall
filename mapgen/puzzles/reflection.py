"""Gym 12, the Athenaeum Mind Hall (Lucent; Ilsa Marr, Psychic, :MINDSCAPE, cap 59): GYM_PUZZLES "Gym 12" ("your
reflection keeps you honest"), as Gemini built it (mapgen/layouts/lucent_gym.py, maps 350-353; commit 788de0ca).
GYM_PUZZLES names this module: "verify with the two-walker BFS (mapgen/puzzles/reflection.py)".

These proofs run on the BUILT maps and on the rooms' OWN runtime: the player walks maps_out/Data/MapNNN.rxdata exactly as
Essentials decides it (puzzles/built.py: tiles, directional passage, the gate's page by switch, thought tiles solid), and
the reflection follows the rules of the Gym12MirrorRuntime event that Gemini put on each room (its ROOMS table is read
from the spec, so the proof and the engine share one source):
  * a step taken inside a pane mirrors: the reflection steps (-dx, dy) if its cell is not '#' (thought tiles 'T' and
    plates are floor to it);
  * a step INTO a wall inside a pane (a bump: Game_Player#move_generic, @bumping) mirrors too: the only way to desync;
  * stepping into or out of a pane snaps the reflection back to its start (until the room is cleared);
  * after a step onto a swap pad 'S' the two trade places, unless the reflection stands on 'T' or 'Q';
  * the room clears (its switch: S362 / S360 / S361) when you stand on plate P while the reflection stands on Q;
  * reset crystals and Apprentice Ada put both back on their starting marks; the south door leaves the room (coming
    back in snaps the reflection).
  350 Reading Room (TEACH)   U U U L                                                         4 steps
  351 Mirror Hall (TWIST)    the design's 26 (GYM_PUZZLES: "U U R R R R U R R U U U L L L L L L D R R U R U U L")
  352 Swap Atrium (COMBINE)  20 steps, two swaps; unsolvable without the swap pads, and unsolvable if thought tiles
                             stopped the reflection too
Each room is proved twice: the pane on its own (from the start marks; the shortest solution against the design and the
gym's rating, 8: GYM_PUZZLES 0b), and the whole room from the door you come in by to the door north (every reachable
state can still get there, through a reset if need be: no soft-lock).
  353 The Quiet Room (MASTERY, optional): five readers, "Exactly two readers lie."; door 4 is the only door with exactly
      two liars (the statements are read from the readers' events)."""
import ast, os, re
from collections import deque
from .core import machine

RATING = 8
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SPEC = {350: '350_lucent_gym_entrance.yaml', 351: '351_lucent_gym_mirror_hall.yaml', 352: '352_lucent_gym_swap_atrium.yaml',
        353: '353_lucent_gym_quiet_room.yaml'}
DESIGN = {350: 4, 351: 26, 352: 20}
NAME = {350: 'g12_350 (Reading Room, TEACH)', 351: 'g12_351 (Mirror Hall, TWIST)', 352: 'g12_352 (Swap Atrium, COMBINE)'}
DIRS = {'U': (0, -1), 'D': (0, 1), 'L': (-1, 0), 'R': (1, 0)}


def _spec(mid):
    import yaml
    return yaml.safe_load(open(os.path.join(HERE, 'specs', SPEC[mid]), encoding='utf-8'))


def rooms_table(mid):
    """the ROOMS table of the room's own runtime event (Ruby hash literal -> Python)"""
    ev = next(e for e in _spec(mid)['events'] if e.get('name') == 'Gym12MirrorRuntime')
    src = ev['pages'][0]['commands'][0]['script']
    src = src[src.index('const_set(:ROOMS, ') + len('const_set(:ROOMS, '):]
    src = src[:src.index('\n    })') + 6]
    py = re.sub(r':(\w+)\s*=>', r"'\1':", src)
    py = re.sub(r'(\d+)\s*=>', r'\1:', py)
    return ast.literal_eval(py.strip())[mid]


class Room:
    def __init__(self, mid, swaps=True, thought_floor=True):
        from . import built as BUILT
        self.mid, self.cfg = mid, rooms_table(mid)
        self.b = BUILT.Built([mid])
        self.m = self.b.maps[mid]
        self.swaps, self.thought_floor = swaps, thought_floor
        self.sw = self.cfg['clear_sw']
        evs = list(self.m.events.values())
        named = lambda pat: [(e.x, e.y) for e in evs if re.search(pat, e.name)]
        self.north = set(named(r'^North to '))
        self.south = set(named(r'^(Exit to|Back to) '))
        self.entry = {350: (10, 15), 351: (14, 23), 352: (14, 23)}[mid]
        self.reset_at = set()
        for x, y in named(r'Reset Crystal|^Apprentice Ada'):
            self.reset_at |= {(x + dx, y + dy) for dx, dy in DIRS.values()}
        self.ret_at = set()
        for x, y in named(r'^Return Mirror Crystal'):
            self.ret_at |= {(x + dx, y + dy) for dx, dy in DIRS.values()}
        self._pass = {}

    # -- the runtime's rules (Gym12MirrorRuntime)
    def char(self, x, y):
        res = None
        for pk in ('a', 'b'):
            ox, oy, grid = self.cfg[pk]
            lx, ly = x - ox, y - oy
            if 0 <= ly < len(grid) and 0 <= lx < len(grid[0]):
                res = (pk, grid[ly][lx], lx, ly, len(grid[0]), len(grid))
        return res

    def interior(self, x, y):
        c = self.char(x, y)
        return bool(c) and 0 < c[2] < c[4] - 1 and 0 < c[3] < c[5] - 1

    def refl_ok(self, x, y):
        c = self.char(x, y)
        if not c or c[1] == '#': return False
        return self.thought_floor or c[1] != 'T'

    def swap_blocked(self, x, y):
        c = self.char(x, y)
        return (not c) or c[1] in 'TQ'

    def pad(self, x, y):
        c = self.char(x, y)
        return bool(c) and c[1] == 'S'

    # -- the player's walking (the built map)
    def can_step(self, p, d, cleared):
        k = (p, d, cleared)
        if k not in self._pass:
            n = (p[0] + d[0], p[1] + d[1])
            sw = {self.sw: cleared}
            self._pass[k] = self.b.passable((self.mid,) + n, {}, sw) and self.b.can_move((self.mid,) + p, (self.mid,) + n, {}, sw)
        return self._pass[k]

    def mirror(self, p, r, d, moved, cleared):
        nr = (r[0] - d[0], r[1] + d[1])
        if self.refl_ok(*nr): r = nr
        if moved and self.swaps and self.pad(*p) and not self.swap_blocked(*r):
            p, r = r, p
        if not cleared and p == tuple(self.cfg['goal_p']) and r == tuple(self.cfg['goal_q']):
            cleared = True
        return p, r, cleared

    def actions(self, st):
        p, r, cleared = st
        rs = tuple(self.cfg['r_start'])
        if p in self.north: return []
        out = []
        for lab, d in DIRS.items():
            n = (p[0] + d[0], p[1] + d[1])
            if self.can_step(p, d, cleared):
                if n in self.south:                                   # out of the room and back in: the reflection snaps
                    out.append(('out ' + lab, (self.entry, rs, cleared))); continue
                pi, ni = self.interior(*p), self.interior(*n)
                if pi != ni:
                    out.append((lab, (n, r if cleared else rs, cleared)))
                elif pi and ni:
                    out.append((lab,) + (self.mirror(n, r, d, True, cleared),))
                else:
                    out.append((lab, (n, r, cleared)))
            elif self.interior(*p):                                   # a bump: the reflection still takes its step
                out.append(('bump ' + lab, self.mirror(p, r, d, False, cleared)))
        if p in self.reset_at:
            out.append(('reset', (tuple(self.cfg['p_start']), rs, cleared)))
        if p in self.ret_at:
            out.append(('return crystal', ((14, 19), r if cleared else rs, cleared)))
        return out


def _built(mid):
    try:
        return Room(mid)
    except FileNotFoundError:
        return None


def proof_pane(mid):
    """the pane on its own, from the start marks: the shortest solution is the design's, within the gym's rating"""
    R = _built(mid)
    if R is None: return True, ['skip %s: Map%d.rxdata is not built' % (NAME[mid], mid)]
    start = (tuple(R.cfg['p_start']), tuple(R.cfg['r_start']), False)
    return machine(NAME[mid] + ' pane [built map + its runtime]', start, R.actions, lambda st: st[2],
                   moves=DESIGN[mid], rating=RATING)


def proof_room(mid):
    """the whole room, door to door: solvable, and no reachable state is a soft-lock (resets and the door count)"""
    R = _built(mid)
    if R is None: return True, ['skip %s: not built' % NAME[mid]]
    start = (R.entry, tuple(R.cfg['r_start']), False)
    ok, out = machine(NAME[mid] + ' door to door [built map]', start, R.actions, lambda st: st[0] in R.north)
    if mid == 352 and ok:
        for label, kw in (('the swap pads', {'swaps': False}), ('thought tiles under the reflection', {'thought_floor': False})):
            R2 = Room(352, **kw)
            st0 = (tuple(R2.cfg['p_start']), tuple(R2.cfg['r_start']), False)
            seen = {st0}; q = deque([st0]); hit = False
            while q and not hit:
                s = q.popleft()
                for _l, t in R2.actions(s):
                    if t[2]: hit = True; break
                    if t not in seen: seen.add(t); q.append(t)
            if hit:
                ok = False; out.append('FAIL %s: still solvable without %s' % (NAME[mid], label))
            else:
                out.append('  proved: unsolvable without %s (%d states)' % (label, len(seen)))
    return ok, out


def proof_quiet():
    """353: "Exactly two readers lie." Door 4 only, from the readers' own statements (their events)"""
    import yaml
    try:
        evs = _spec(353)['events']
    except FileNotFoundError:
        return True, ['skip g12_353: no spec']
    said = {}
    for e in evs:
        m = re.match(r'Reader ([A-E])$', e.get('name', ''))
        if m:
            t = e['pages'][0]['commands'][0]['text']
            said[m.group(1)] = t.split(':', 1)[1].strip().strip('"')
    want = {'A': 'It is behind door 2 or 4.', 'B': 'C lies.', 'C': 'It is behind door 5.', 'D': 'A and C are both honest.',
            'E': 'It is not behind door 2.'}
    if said != want:
        return False, ['FAIL g12_353 (Quiet Room): the readers say %r, GYM_PUZZLES says %r' % (said, want)]

    def honest(door):
        a = door in (2, 4); c = door == 5; e = door != 2
        b = not c; d = a and c
        return {'A': a, 'B': b, 'C': c, 'D': d, 'E': e}
    good = [door for door in range(1, 6) if list(honest(door).values()).count(False) == 2]
    ok = good == [4]
    door4 = next((e for e in evs if e.get('name') == 'Quiet Door 4'), None)
    if not door4 or 'S363' not in str(door4) and '363' not in str(door4):
        ok = False
    return ok, ['%s g12_353 (Quiet Room, MASTERY): doors with exactly two liars: %r (door 4 sets S363)' % ('ok  ' if ok else 'FAIL', good)]


def check(mid):
    return lambda: proof_pane(mid)


def room_check(mid):
    return lambda: proof_room(mid)


CHECKS = []
EXTRA = [check(350), room_check(350), check(351), room_check(351), check(352), room_check(352), proof_quiet]
ROOMS = {}       # Gemini's rooms keep their own runtime (the Gym12MirrorRuntime events); nothing generated here
RUBY = ''
