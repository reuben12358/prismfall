#!/usr/bin/env python3
"""The nine road rooms as BUILT against their proofs (mapgen/puzzles/road.py; Claude, 2026-12-22).

Gemini built R1-R9 on the chapters' roads (mapgen/tools/build_road_puzzles.py). The proofs are over each room's grid;
this reads the built maps (maps_out/Data) and checks that the room on the map is the room that was proved:
  - the floor: every '#' of the grid a wall on the map, every other cell walkable, ice ('I') where the grid has it
    and nowhere else (an opening may be cut in the wall beside the start or the exit: that is the way in and out)
  - the pieces: a crate on each C, a plate on each P, a sinkhole on each H, a gate on each D, a red or blue gate on
    each r / b, a switch on each x, a lantern for each of a lantern room's lights, and none elsewhere in the room;
    a reset lever beside each R
  - the scripts: each crate's list of cells it may be pushed to is the grid's (every floor cell but the start, the
    exit, the reset tile and the gate), its plates are the grid's P; a lantern's rows, columns and starting lights
    are the proof's, and so is the reset's
  - no way round: from the start, with every piece as it starts, the exit can't be reached; with the room solved
    (gates open, sinkholes filled, crates gone from the way), it can, and so can ground beyond it that couldn't be
    reached before
  - the right way round: where the chapter's road arrives on the map (from the map before it on the walked road:
    STORY_ROAD where the story's own way is longer than the shortest one, else tools/audit/content_by_chapter.py), the
    player can walk to the room's start without going through its exit; a room built facing the other way meets the
    player with its shut gate, or lets them play it backwards
  - on the road: from there the next map can't be reached except through the room's exit, and can once it is open
Exit 1 on any failure.

    python3 -I tools/audit/road_rooms.py
"""
import os
import re
import sys

ROOT = os.environ.get('PRISM_ROOT') or os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'mapgen'))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'audit'))
import hub_spots as H          # noqa: E402  (map loading)
from puzzles import road as P  # noqa: E402

RC, R, M = H.RC, H.R, H.M
ICE = 12
BIT = {(0, 1): 1, (-1, 0): 2, (1, 0): 4, (0, -1): 8}
PIECES = {'C': 'Crate', 'P': 'Plate', 'H': 'Hole', 'D': 'Gate', 'r': 'Red Gate', 'b': 'Blue Gate', 'x': 'Switch'}
FAILS = []


def check(label, ok, detail=''):
    print('%s %s%s' % ('ok  ' if ok else 'FAIL', label, (' (%s)' % detail) if detail and not ok else ''))
    if not ok:
        FAILS.append(label)


def nm(ev):
    return ev.name.decode() if isinstance(ev.name, bytes) else str(ev.name)


def scripts(ev, page=0):
    return RC.scripts(ev.pages[page])


MAPS = {}


def load(mid):
    if mid not in MAPS:
        MAPS[mid] = M.load_file(os.path.join(ROOT, 'maps_out', 'Data', 'Map%03d.rxdata' % mid))
    return MAPS[mid]


def rooms_rb():
    src = open(os.path.join(ROOT, 'maps_out', 'Plugins', 'Prismfall Maps', '007_PuzzleRooms.rb'), encoding='utf-8').read()
    return src


def top_tag(V, x, y):
    for z in (2, 1, 0):
        t = int(V.L[z, y, x])
        if t == 0:
            continue
        tg = V.tag(t)
        if tg in (0, 13):
            continue
        return tg
    return 0


def walkable(V, x, y):
    return all(V.layers_ok(x, y, b) or V.layers_ok(x, y, b, bridge=True) for b in (1, 2, 4, 8))


def wall(V, x, y):
    return not any(V.layers_ok(x, y, b) or V.layers_ok(x, y, b, bridge=True) for b in (1, 2, 4, 8))


def view(mid, solved_prefix=None):
    """the map with every event on one page: its first, or (solved_prefix) a room piece's self-switch A page"""
    m = load(mid)
    V = RC.MapView(mid, m, R.tilesets()[m.tileset_id])
    for ev in m.events.values():
        pick = ev.pages[0]
        if solved_prefix and nm(ev).startswith(solved_prefix + ' ') and not nm(ev).startswith(solved_prefix + ' Red Gate'):
            pick = next((pg for pg in ev.pages if pg.condition.self_switch_valid), pick)
        V.opts[ev.id] = {RC.page_option(pick)}
    V._ok = {}
    return V


def most_open(V, m, pre):
    """every piece of the room in whichever of its states lets the player by (gates open, holes filled, crates gone)"""
    for ev in m.events.values():
        if nm(ev).startswith(pre + ' ') and not re.match(r'%s (Lantern|Plaque|Reset)' % pre, nm(ev)):
            V.opts[ev.id] = {RC.page_option(pg) for pg in ev.pages}
    V._ok = {}
    return V


def deck(V, x, y):
    """a plain bridge deck laid over water: the engine asks the topmost tile that lies on the ground, and it is walkable"""
    for z in (2, 1):
        t = int(V.L[z, y, x])
        if t and int(V.pri[t]) == 0:
            return (int(V.pas[t]) & 0x0f) == 0
    return False


def flood(V, start, ice=True, blocked=()):
    """walking (no Surf), sliding on ice as the game does: on an ice tile the player goes on until it can't.
    blocked: cells the player may not enter (the room's exit, to look for a way round it)"""
    seen = {start}
    todo = [start]
    while todo:
        x, y = todo.pop()
        for (dx, dy), b in BIT.items():
            ob = BIT[(-dx, -dy)]
            nx, ny = x + dx, y + dy
            if not V.valid(nx, ny) or V.water(nx, ny) and not deck(V, nx, ny) or (nx, ny) in blocked:
                continue
            if not (V.ok(x, y, b, False) and V.ok(nx, ny, ob, True)):
                continue
            if V.ledge(nx, ny):
                lx, ly = x + 2 * dx, y + 2 * dy
                if V.valid(lx, ly) and V.ok(lx, ly, 0, True):
                    nx, ny = lx, ly
                else:
                    continue
            while ice and top_tag(V, nx, ny) == ICE:
                ux, uy = nx + dx, ny + dy
                if not V.valid(ux, uy) or (ux, uy) in blocked or not (V.ok(nx, ny, b, False) and V.ok(ux, uy, ob, True)):
                    break
                nx, ny = ux, uy
            if (nx, ny) not in seen:
                seen.add((nx, ny))
                todo.append((nx, ny))
    return seen


def cells_in(script, key=None):
    """[[x,y],...] lists in a road_push call: the first is the crate's cells, the second its plates"""
    m = re.search(r'road_push\([^\[]*(\[\[.*?\]\])\s*,\s*(\[(?:\[.*?\])?\])\s*\)', script)
    if not m:
        return None, None
    to_set = lambda s: {tuple(int(v) for v in p) for p in re.findall(r'\[(\d+)\s*,\s*(\d+)\]', s)}
    return to_set(m.group(1)), to_set(m.group(2))


def grid_room(rid, spec, room, src):
    mid = spec['map']
    rows = spec['rows']
    g = P.Grid(rows)
    sx, sy = room['start'][0], room['start'][1]
    ox, oy = sx - g.start[0], sy - g.start[1]
    pre = rid
    m = load(mid)
    V = view(mid)
    W, Hh = len(rows[0]), len(rows)
    inside = lambda x, y: ox <= x < ox + W and oy <= y < oy + Hh
    at = lambda c: (ox + c[0], oy + c[1])
    # openings: a grid wall cell beside S or E that the map leaves open (the way in and the way on)
    ends = {g.start} | g.exit
    gate_cells = {p for p, ch in g.at.items() if ch in 'Drb'}
    bad_floor, bad_wall, bad_ice, openings = [], [], [], []
    for (x, y), ch in g.at.items():
        mx, my = at((x, y))
        if ch == '#':
            if not wall(V, mx, my):
                border = x in (0, W - 1) or y in (0, Hh - 1)
                beside = any((x + dx, y + dy) in ends for dx, dy in BIT)
                (openings if border and beside else bad_wall).append((mx, my))
        else:
            if not walkable(V, mx, my) and (x, y) not in gate_cells:
                bad_floor.append((mx, my, ch))
            if (ch == 'I') != (top_tag(V, mx, my) == ICE):
                bad_ice.append((mx, my, ch))
    name = '%s %s (%d)' % (rid, spec['name'], mid)
    check('%s: the grid\'s walls are walls on the map' % name, not bad_wall, bad_wall[:6])
    check('%s: its floor is floor (%d cells)' % (name, sum(1 for c in g.at.values() if c != '#')), not bad_floor, bad_floor[:6])
    check('%s: ice where the grid has ice, and nowhere else' % name, not bad_ice, bad_ice[:6])
    # pieces
    evs = [e for e in m.events.values() if nm(e).startswith(pre + ' ')]
    bad = []
    for sym, kind in PIECES.items():
        want = {at(p) for p, ch in g.at.items() if ch == sym}
        have = {(e.x, e.y) for e in evs if re.match(r'%s %s \d+$' % (pre, kind), nm(e))}
        if want != have:
            bad.append('%s: grid %s, map %s' % (kind, sorted(want - have), sorted(have - want)))
    levers = [e for e in evs if 'Reset' in nm(e)]
    for p in g.reset:
        mx, my = at(p)
        if not any(abs(e.x - mx) + abs(e.y - my) <= 1 for e in levers):
            bad.append('no reset lever beside R %s' % ((mx, my),))
    check('%s: a piece on every C/P/H/D/r/b/x of the grid, none elsewhere, a reset lever beside R' % name, not bad, bad[:4])
    # the crates' scripts
    crates = [e for e in evs if re.match(r'%s Crate \d+$' % pre, nm(e))]
    if crates:
        want_cells = {at(p) for p, ch in g.at.items() if ch not in '#RSED'}
        want_plates = {at(p) for p in g.plates}
        bad = []
        for e in crates:
            cells, plates = cells_in(scripts(e))
            if cells is None:
                bad.append('%s: no road_push' % nm(e))
                continue
            if cells != want_cells:
                bad.append('%s: cells %s missing, %s extra' % (nm(e), sorted(want_cells - cells)[:4], sorted(cells - want_cells)[:4]))
            if plates != want_plates:
                bad.append('%s: plates %s, grid %s' % (nm(e), sorted(plates), sorted(want_plates)))
        check('%s: each crate may go where the proof lets it (%d cells), onto the proof\'s plates' % (name, len(want_cells)), not bad, bad[:3])
        homes = room.get('home') or []
        check('%s: Reset Puzzle puts the crates back' % name, any(h.startswith(pre + ' Crate') for h in homes), homes)
    # no way round: with every piece as open as it gets and the exit cells shut, the way on (the opening beside the
    # exit) can't be reached from the start
    start = (sx, sy)
    ex = {at(p) for p in g.exit}
    on = [c for c in openings if any(abs(c[0] - e[0]) + abs(c[1] - e[1]) == 1 for e in ex)]
    check('%s: the way on: an opening beside the exit' % name, len(on) > 0, openings)
    round_ = flood(most_open(view(mid), m, pre), start, blocked=ex)
    check('%s: no way round it: the way on only through the exit' % name, not any(c in round_ for c in on),
          'from the start to %s without the exit' % [c for c in on if c in round_])
    gated = any(ch in 'DH' for ch in g.at.values())
    colours = any(ch in 'rb' for ch in g.at.values())
    if gated:
        before = flood(V, start)
        solved = flood(view(mid, pre), start)
        check('%s: the exit can\'t be reached without solving the room' % name, not any(e in before for e in ex),
              [e for e in ex if e in before])
        check('%s: solved, the exit and the way on open' % name, all(e in solved for e in ex) and all(c in solved for c in on))
    elif colours:
        n = colour_search(m, mid, pre, start, ex)
        check('%s: on the map as built, the exit takes %s switch steps (the proof: %s)' % (name, n, spec.get('moves', 4)),
              n == 4, n)
    else:
        solved = flood(V, start)
        check('%s: the exit can be reached (slides on the ice as built)' % name, all(e in solved for e in ex))
    return openings


def colour_search(m, mid, pre, start, ex):
    """the fewest switch steps from the start to the exit with the red and blue gates as the game runs them: red
    open at first, each step onto a switch flips both colours (a 0-1 search over (cell, red))"""
    from collections import deque
    V = view(mid)
    red_c, blue_c, sw = set(), set(), set()
    for ev in m.events.values():
        n = nm(ev)
        if n.startswith(pre + ' Red Gate'): red_c.add((ev.x, ev.y)); V.opts[ev.id] = {RC.NONE}
        elif n.startswith(pre + ' Blue Gate'): blue_c.add((ev.x, ev.y)); V.opts[ev.id] = {RC.NONE}
        elif n.startswith(pre + ' Switch'): sw.add((ev.x, ev.y))
    V._ok = {}
    s0 = (start, True)
    dist = {s0: 0}
    dq = deque([s0])
    while dq:
        (x, y), red = st = dq.popleft()
        if (x, y) in ex:
            return dist[st]
        for (dx, dy), b in BIT.items():
            ob = BIT[(-dx, -dy)]
            nx, ny = x + dx, y + dy
            if not V.valid(nx, ny) or not (V.ok(x, y, b, False) and V.ok(nx, ny, ob, True)):
                continue
            if (nx, ny) in red_c and not red or (nx, ny) in blue_c and red:
                continue
            nred, c = (not red, 1) if (nx, ny) in sw else (red, 0)
            t = ((nx, ny), nred)
            if t not in dist or dist[st] + c < dist[t]:
                dist[t] = dist[st] + c
                (dq.appendleft if c == 0 else dq.append)(t)
    return None


def lantern_room(rid, spec, room, src):
    mid = spec['map']
    nr, nc, start_bits, _moves = spec['lanterns']
    pre = rid
    m = load(mid)
    name = '%s %s (%d)' % (rid, spec['name'], mid)
    evs = [e for e in m.events.values() if nm(e).startswith(pre + ' ')]
    lights = sorted((int(re.search(r'(\d+)$', nm(e)).group(1)), e) for e in evs if re.match(r'%s Lantern \d+$' % pre, nm(e)))
    check('%s: %d lanterns, numbered 0-%d' % (name, nr * nc, nr * nc - 1), [k for k, _e in lights] == list(range(nr * nc)),
          [k for k, _e in lights])
    bad = []
    for k, e in lights:
        s = scripts(e)
        mm = re.search(r'road_lantern\(:%s,\s*%d,\s*(\d+),\s*(\d+),\s*(\d+),\s*\[([\d,\s]*)\]\)' % (rid.lower(), mid), s)
        if not mm:
            bad.append('%s: no road_lantern call' % nm(e))
            continue
        idx, r_, c_ = int(mm.group(1)), int(mm.group(2)), int(mm.group(3))
        bits = tuple(int(v) for v in mm.group(4).split(',') if v.strip())
        if (idx, r_, c_, bits) != (k, nr, nc, tuple(start_bits)):
            bad.append('%s: (%d, %d, %d, %s), proof (%d, %d, %d, %s)' % (nm(e), idx, r_, c_, bits, k, nr, nc, tuple(start_bits)))
    check('%s: each lantern\'s light, rows, columns and starting lights are the proof\'s' % name, not bad, bad[:3])
    # the lanterns sit in the proof's shape: rows and columns in order on the map
    xs = sorted({e.x for _k, e in lights})
    ys = sorted({e.y for _k, e in lights})
    shape = len(xs) == nc and len(ys) == nr and all((e.x, e.y) == (xs[k % nc], ys[k // nc]) for k, e in lights)
    check('%s: laid out %d by %d, numbered row by row (the neighbours on the map are the proof\'s)' % (name, nr, nc), shape)
    rs = re.search(r':%s => proc \{\s*\(\$PokemonGlobal\.pf_puzzle \|\|= \{\}\)\[:%s\] = \[([\d,\s]*)\]' % (rid.lower(), rid.lower()), src)
    check('%s: Reset Puzzle puts the proof\'s starting lights back' % name,
          rs is not None and tuple(int(v) for v in rs.group(1).split(',')) == tuple(start_bits))
    gates = [e for e in evs if nm(e) == pre + ' Gate']
    check('%s: one gate' % name, len(gates) == 1, [nm(e) for e in evs if 'Gate' in nm(e)])
    if not gates:
        return
    start = (room['start'][0], room['start'][1])
    before = flood(view(mid), start)
    solved = flood(view(mid, pre), start)
    gx, gy = gates[0].x, gates[0].y
    reach_all = all(any((e.x + dx, e.y + dy) in before for dx, dy in list(BIT) + [(0, 0)]) for _k, e in lights)
    check('%s: every lantern can be lit from the start' % name, reach_all)
    sides = [(gx + dx, gy + dy) for dx, dy in BIT if walkable(view(mid), gx + dx, gy + dy)]
    near = [c for c in sides if c in before]
    far = [c for c in sides if c not in before]
    check('%s: the gate shuts the way on until every lantern burns (nothing beyond it from the start)' % name,
          len(far) > 0 and (gx, gy) not in before, 'beyond: %s' % far)
    check('%s: lit, the gate lets the player through to the way on' % name,
          len(near) > 0 and all(c in solved for c in far) and len(solved - before) > 0,
          'the gate\'s sides %s; reached from the start %s; gained %d cells once lit' % (sides, near, len(solved - before)))


# The story's own road where it isn't the shortest one between the two Gyms: the maps in the order the real engine's
# walk from New Game crosses them (2026-12-23). Chapter 6's shortest road (363, 223) never touches the Gutterfall, so
# R5 was built facing away from everyone who came down to it from 634 and nothing here said so.
# R9 stands on another road, from Wormwood Lea to the Pilgrim Pass: the Festival's own road (892, 880, 890) passes it by.
STORY_ROAD = {2: [150, 147, 140, 541, 552, 540, 524, 120, 130],
              3: [130, 120, 566, 577, 570, 578, 562, 561, 160, 170],
              6: [625, 624, 620, 632, 621, 630, 634, 633, 220, 230],
              19: [460, 868, 892, 880, 890, 884, 885, 886, 893, 480]}
ROOM_ROAD = {'R9': [634, 880, 890]}


def road_order(ch):
    """the chapter's walked road, in order (STORY_ROAD, or content_by_chapter.walked kept as a list)"""
    if ch in STORY_ROAD:
        return STORY_ROAD[ch]
    import content_by_chapter as C
    from collections import deque
    if ch not in C.CHAPTERS:
        return None
    by = C.maps_json()
    adj = C.map_graph(by)
    a, b = (109 if ch == 1 else C.GYM_ROOM[ch - 1]), C.GYM_ROOM[ch]
    prev, q = {a: None}, deque([a])
    while q:
        x = q.popleft()
        for y in sorted(adj[x]):
            if y not in prev:
                prev[y] = x
                q.append(y)
    out = []
    while b is not None and b in prev:
        out.append(b)
        b = prev[b]
    return out[::-1]


def arrivals(mid, frm):
    """the cells the player arrives on, coming from map frm: an edge connection's border, or a transfer's landing"""
    import yaml
    import glob as _g
    m = load(mid)
    cells = []
    for f in _g.glob(os.path.join(ROOT, 'mapgen', 'specs', '%03d_*.yaml' % mid)):
        sp = yaml.safe_load(open(f, encoding='utf-8')) or {}
        for c in sp.get('connections') or []:
            if c.get('to') != frm:
                continue
            d = c.get('dir')
            if d == 'W': cells += [(0, y) for y in range(m.height)]
            elif d == 'E': cells += [(m.width - 1, y) for y in range(m.height)]
            elif d == 'N': cells += [(x, 0) for x in range(m.width)]
            elif d == 'S': cells += [(x, m.height - 1) for x in range(m.width)]
    path = os.path.join(ROOT, 'maps_out', 'Data', 'Map%03d.rxdata' % frm)
    if os.path.exists(path):
        for ev in load(frm).events.values():
            for pg in ev.pages:
                for c in pg.list:
                    if c.code == 201 and c.parameters[0] == 0 and c.parameters[1] == mid:
                        cells.append((c.parameters[2], c.parameters[3]))
                    elif c.code in (355, 655):                      # a door that moves the player by script
                        txt = ' '.join(str(k.parameters[0].decode() if isinstance(k.parameters[0], bytes) else k.parameters[0])
                                       for k in pg.list if k.code in (355, 655))
                        cells += [(int(x), int(y)) for x, y in re.findall(
                            r'player_new_map_id = %d\s+\$game_temp\.player_new_x = (\d+)\s+\$game_temp\.player_new_y = (\d+)' % mid, txt)]
    return sorted(set(cells))


def oriented(rid, spec, room):
    """the chapter's road arrives on the room's start side"""
    order = ROOM_ROAD.get(rid) or road_order(spec['chapter'])
    mid = spec['map']
    name = '%s %s (%d)' % (rid, spec['name'], mid)
    if not order or mid not in order or order.index(mid) == 0:
        print('INFO %s: not on Chapter %d\'s walked road as the audit finds it; the side it is met from is not checked'
              % (name, spec['chapter']))
        return
    frm = order[order.index(mid) - 1]
    V = view(mid)
    land = [c for c in arrivals(mid, frm) if V.valid(*c) and walkable(V, *c)]
    if not land:
        print('INFO %s: no landing found from %d' % (name, frm))
        return
    start = (room['start'][0], room['start'][1])
    if 'rows' in spec:
        g = P.Grid(spec['rows'])
        ex = {(start[0] - g.start[0] + x, start[1] - g.start[1] + y) for x, y in g.exit}
    else:
        ex = {(e.x, e.y) for e in load(mid).events.values() if nm(e) == rid + ' Gate'}

    def from_road(V, blocked=()):
        seen = set()
        for c in land:
            if c not in seen:
                seen |= flood(V, c, blocked=blocked)
        return seen
    check('%s: the road arrives from %d on the start side (the room is met at its start, not at its way on)'
          % (name, frm), start in from_road(V, ex))
    if order.index(mid) + 1 >= len(order):
        return
    to = order[order.index(mid) + 1]
    out = leaving(mid, to)
    others = [r for r, sp in P.ROAD.items() if sp.get('map') == mid and r != rid]
    Vo = view(mid)
    for r in others + [rid]:
        most_open(Vo, load(mid), r)
    beyond = from_road(Vo, ex)
    check('%s: the road on to %d goes only through the room' % (name, to), not any(c in beyond for c in out),
          'reached without it: %s' % [c for c in out if c in beyond][:3])
    open_ = from_road(Vo)
    check('%s: with the room open the road goes on to %d' % (name, to), any(c in open_ for c in out), out[:3])


def leaving(mid, to):
    """the cells of map mid that take the player to map to: a transfer's own cell, or the border of a connection"""
    import yaml
    import glob as _g
    m = load(mid)
    cells = [(ev.x, ev.y) for ev in m.events.values() for pg in ev.pages for c in pg.list
             if c.code == 201 and c.parameters[0] == 0 and c.parameters[1] == to
             or c.code in (355, 655) and 'player_new_map_id = %d' % to in str(c.parameters)]
    for f in _g.glob(os.path.join(ROOT, 'mapgen', 'specs', '%03d_*.yaml' % mid)):
        for c in (yaml.safe_load(open(f, encoding='utf-8')) or {}).get('connections') or []:
            if c.get('to') == to:
                cells += {'W': [(0, y) for y in range(m.height)], 'E': [(m.width - 1, y) for y in range(m.height)],
                          'N': [(x, 0) for x in range(m.width)], 'S': [(x, m.height - 1) for x in range(m.width)]}[c['dir']]
    return sorted(set(cells))


def main():
    src = rooms_rb()
    for rid, spec in P.ROAD.items():
        room = P.ROOMS.get(rid.lower())
        if not spec.get('map') or not room:
            check('%s %s: built (map set, room registered)' % (rid, spec['name']), False)
            continue
        oriented(rid, spec, room)
        if 'lanterns' in spec:
            lantern_room(rid, spec, room, src)
        else:
            op = grid_room(rid, spec, room, src)
            if op:
                print('     (%s: openings beside the start or exit: %s)' % (rid, op))
    print('\n%d failure(s)' % len(FAILS))
    sys.exit(1 if FAILS else 0)


if __name__ == '__main__':
    main()
