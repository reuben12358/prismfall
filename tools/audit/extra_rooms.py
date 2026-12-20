#!/usr/bin/env python3
"""The six optional rooms as BUILT (maps 940-945) against their proofs (mapgen/puzzles/extra.py).

The proofs are machines over the room's state; what they assume of the floor is which pieces a player can reach in
which state. This walks the built maps (maps_out/Data, events solid or through as their first page, or their
self-switch page where a gate is open) from each room's door and checks exactly that:
  X6  only Floor 0's lifts, bulb and terminal from the door (the floors are apart: lifts only)
  X3  levers C/D/E each need their OWN aisle's gate open (both mouths); the vault needs one aisle; with all open
      every lever is in reach
  X2  crystals 1-4 from the door; 5 only through Green Gate g2, 6 and 7 only through Blue Gate g1, the chest only
      through the Crystal Seal
  X1  the chest only through the Chained Chamber Gate; every stone and plate from the door
  X4  one way onto the glyph: from the threshold only the proof's first cracked tile, and the walk's cells are the
      proof's (no extra floor inside the glyph)
  X5  every panel slot from the door
Exit 1 on any failure.

    python3 -I tools/audit/extra_rooms.py
"""
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'mapgen'))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'audit'))
import hub_spots as H          # noqa: E402  (map loading, MapView)
from puzzles import extra as P  # noqa: E402

RC, R, M = H.RC, H.R, H.M
MAPS = {}


def nm(ev):
    return ev.name.decode() if isinstance(ev.name, bytes) else str(ev.name)


def load(mid):
    if mid not in MAPS:
        MAPS[mid] = M.load_file(os.path.join(ROOT, 'maps_out', 'Data', 'Map%03d.rxdata' % mid))
    return MAPS[mid]


def reach(mid, opened=()):
    """cells walkable from the door, and the named events next to them; `opened` = name prefixes on their A page"""
    m = load(mid)
    V = RC.MapView(mid, m, R.tilesets()[m.tileset_id])
    for ev in m.events.values():
        pick = ev.pages[0]
        if any(nm(ev).startswith(p) for p in opened):
            pick = next((pg for pg in ev.pages if pg.condition.self_switch_valid), pick)
        V.opts[ev.id] = {RC.page_option(pick)}
    V._ok = {}
    doors = [e for e in m.events.values() if nm(e).startswith('Exit')]
    todo = [(e.x + dx, e.y + dy) for e in doors for dx, dy in ((0, -1), (1, 0), (-1, 0)) if V.steps(e.x + dx, e.y + dy)]
    seen = set()
    while todo:
        c = todo.pop()
        if c in seen: continue
        seen.add(c)
        for nb in V.steps(*c):
            if nb not in seen and not V.water(*nb): todo.append(nb)
    near = set()
    for ev in m.events.values():
        if any((ev.x + dx, ev.y + dy) in seen for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1))):
            near.add(nm(ev))
    return seen, near


FAILS = []


def check(label, ok, detail=''):
    print('%s %s%s' % ('ok  ' if ok else 'FAIL', label, (' (%s)' % detail) if detail and not ok else ''))
    if not ok: FAILS.append(label)


def x6():
    _s, near = reach(940)
    floor0 = {'Lift A (F0 to F1)', 'Lift D (F0 to F3)', 'Relay Bulb F0 (C+D)', 'Shaft Reset Terminal'}
    others = {n for n in (nm(e) for e in load(940).events.values()) if n.startswith(('Lift ', 'Relay', 'X6')) and 'Plaque' not in n} - floor0
    check('X6 the Lift Shafts (940): from the door only Floor 0 (the floors join by lift only)',
          floor0 <= near and not (others & near), sorted(others & near))


def x3():
    aisle = {'C': 2, 'D': 3, 'E': 2}
    for lever, a in aisle.items():
        _s, near = reach(941, ['Shelf Gate %d' % k for k in range(1, 6) if k != a])
        check('X3 the Shelf Ledger (941): Lever %s shut out while its aisle (%d) is shut, every other aisle open' % (lever, a),
              'Lever %s' % lever not in near)
        _s, near = reach(941, ['Shelf Gate %d' % a])
        check('X3: Lever %s in reach through its own aisle (%d) alone' % (lever, a), 'Lever %s' % lever in near)
    _s, near = reach(941)
    check('X3: at the start only the hall (Levers A and B, the librarian)',
          {'Lever A', 'Lever B', 'Archive Librarian (Reset)'} <= near and not ({'Lever C', 'Lever D', 'Lever E'} & near))
    _s, near = reach(941, ['Shelf Gate'])
    check('X3: every aisle open: every lever and the vault in reach',
          {'Lever %s' % k for k in 'ABCDE'} | {'X3 Ledger Vault (Ability Capsule)'} <= near)


def x2():
    names = {'Crystal %d' % i for i in range(1, 8)}
    chest = 'X2 Crystal Chest (4 Mints)'
    _s, near = reach(942)
    check('X2 the Seven Crystals (942): from the door crystals 1-4 only, no chest',
          {'Crystal %d' % i for i in range(1, 5)} <= near and not ({'Crystal 5', 'Crystal 6', 'Crystal 7', chest} & near),
          sorted(near & names))
    _s, near = reach(942, ['Green Gate g2'])
    check('X2: Green Gate g2 open: crystal 5, not 6 or 7', 'Crystal 5' in near and not ({'Crystal 6', 'Crystal 7', chest} & near))
    _s, near = reach(942, ['Blue Gate g1'])
    check('X2: Blue Gate g1 open: crystals 6 and 7, not 5', {'Crystal 6', 'Crystal 7'} <= near and not ({'Crystal 5', chest} & near))
    _s, near = reach(942, ['Green Gate g2', 'Blue Gate g1'])
    check('X2: the chest only through the Crystal Seal', chest not in near)
    _s, near = reach(942, ['Crystal Seal'])
    check('X2: the seal open: the chest', chest in near)


def x1():
    _s, near = reach(943)
    want = {'Chained Stone A', 'Chained Stone B', 'Loose Stone L', 'Twin Plate 1', 'Twin Plate 2', 'Twin Stones Reset Rune'}
    check('X1 the Twin Stones (943): stones, plates and rune from the door; the chest shut',
          want <= near and 'X1 Chamber Chest (Leftovers)' not in near, sorted(want - near))
    _s, near = reach(943, ['Chained Chamber Gate'])
    check('X1: the gate open: the chest', 'X1 Chamber Chest (Leftovers)' in near)


def x4():
    m = load(944)
    cracked = {(e.x, e.y) for e in m.events.values() if nm(e).startswith('Cracked_')}
    pc = {(x, y) for y, r in enumerate(P.X4_ROWS) for x, ch in enumerate(r) if ch == 'c'}
    off = next(((ox, oy) for ox in range(12) for oy in range(12) if {(x + ox, y + oy) for x, y in pc} == cracked), None)
    check('X4 the Cracked Glyph (944): the 29 cracked tiles are the proof\'s', off is not None)
    if off is None: return
    walk = {(x + off[0], y + off[1]): ch for y, r in enumerate(P.X4_ROWS) for x, ch in enumerate(r) if ch != '#'}
    seen, _near = reach(944)
    box = {(x + off[0], y + off[1]) for y in range(len(P.X4_ROWS) - 1) for x in range(len(P.X4_ROWS[0]))}
    extra = sorted(c for c in seen & box if c not in walk)
    check('X4: no floor inside the glyph but the proof\'s', not extra, extra)
    E = next(c for c, ch in walk.items() if ch == 'E')
    porch = {c for c in seen if c not in walk and abs(c[0] - E[0]) + abs(c[1] - E[1]) <= 3}
    into = sorted({(c[0] + dx, c[1] + dy) for c in porch | {E} for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))} & cracked)
    first = (E[0], E[1] - 1)
    check('X4: one way onto the glyph, the proof\'s first tile %s' % (first,), into == [first], into)


def x5():
    _s, near = reach(945)
    check('X5 the Sliding Mural (945): every panel slot from the door', {'Mural Slot %d' % i for i in range(1, 10)} <= near)


def main():
    for f in (x6, x3, x2, x1, x4, x5):
        f()
    print('extra_rooms: %d failure(s)' % len(FAILS))
    return 1 if FAILS else 0


if __name__ == '__main__':
    sys.exit(main())
