#!/usr/bin/env python3
"""Where can a story-reboot save walk on one built map, and which exits can it use?

mapgen/reach.py answers "can this ever be reached, in any story state". This answers it for ONE state: a reboot save
(S195 on, every old switch off, every old variable 0, self switches off) at a given chapter. Each event shows the
page that state picks; old events retired in 053_StoryReboot.rb are gone. The fill is on foot (no Surf).

  python3 -I tools/audit/reboot_reach.py 612 57 61 --ch 5              # from the Lumen arrival on the Mainline
  python3 -I tools/audit/reboot_reach.py 612 57 61 --ch 5 --var 154=3  # with RB_CH5_STEP 3
Prints the reachable area and, for every exit of the map, whether it can be used from there.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "mapgen"))
sys.path.insert(0, os.path.join(ROOT, "tools", "audit"))
import reach as RC          # noqa: E402
import render as R          # noqa: E402
import rmarshal as M        # noqa: E402
from reboot_leftovers import retired   # noqa: E402


def main():
    a = sys.argv[1:]
    mid, sx, sy = int(a[0]), int(a[1]), int(a[2])
    ch = int(a[a.index("--ch") + 1]) if "--ch" in a else 5
    var = {101: 2 if ch <= 8 else 3 if ch <= 12 else 4, 102: ch}
    for i, x in enumerate(a):
        if x == "--var":
            k, v = a[i + 1].split("=")
            var[int(k)] = int(v)
    m = M.load_file(os.path.join(ROOT, "maps_out", "Data", "Map%03d.rxdata" % mid))
    V = RC.MapView(mid, m, R.tilesets()[m.tileset_id])
    gone = retired().get(mid, set())

    def live(ev):
        if ev.name in gone:
            return None
        pick = None
        for pg in ev.pages:
            c = pg.condition
            ok = True
            if c.switch1_valid: ok = ok and c.switch1_id == 195
            if c.switch2_valid: ok = ok and c.switch2_id == 195
            if c.variable_valid: ok = ok and var.get(c.variable_id, 0) >= c.variable_value
            if c.self_switch_valid: ok = False
            if ok: pick = pg
        return pick

    pages = {}
    for ev in m.events.values():
        pg = live(ev)
        pages[ev.id] = pg
        V.opts[ev.id] = {RC.page_option(pg)} if pg else {RC.NONE}
    V._ok = {}
    seen, todo = set(), [(sx, sy)]
    while todo:
        c = todo.pop()
        if c in seen: continue
        seen.add(c)
        for n in V.steps(*c):
            if n not in seen and not V.water(*n): todo.append(n)
    xs = [c[0] for c in seen]; ys = [c[1] for c in seen]
    print(f"map {mid} {m.width}x{m.height}: from {sx},{sy} at chapter {ch} a reboot save reaches {len(seen)} tiles "
          f"(x {min(xs)}-{max(xs)}, y {min(ys)}-{max(ys)})")
    exits = {}
    for ev in m.events.values():
        for pg in ev.pages:
            for c in pg.list:
                to = None
                if c.code == 201 and c.parameters[0] == 0: to = c.parameters[1]
                elif c.code in (355, 655):
                    mm = re.search(r"player_new_map_id\s*=\s*(\d+)", str(c.parameters[0]))
                    if mm: to = int(mm.group(1))
                if to and to != mid:
                    lp = pages[ev.id]
                    is_live = lp is pg
                    usable = is_live and RC.reached(V, ev, seen, [pg])
                    inside = is_live and any(k.code == 111 and k.indent < c.indent for k in pg.list[:pg.list.index(c)])
                    exits.setdefault(to, []).append((ev.name, ev.x, ev.y, is_live, usable, inside))
    for to in sorted(exits):
        rows = exits[to]
        ok = [r for r in rows if r[4]]
        livecount = sum(1 for r in rows if r[3])
        state = "USABLE" if ok else ("live but out of reach" if livecount else "not live in this state")
        e = (ok or rows)[0]
        note = " (inside a condition: check its test)" if ok and all(r[5] for r in ok) else ""
        print(f"  exit to {to}: {state}{note} - {len(rows)} event page(s), e.g. \"{e[0]}\" at {e[1]},{e[2]}")
    blockers = []
    for ev in m.events.values():
        pg = pages[ev.id]
        if pg and RC.page_option(pg) != RC.NONE and any(((ev.x + dx, ev.y + dy) in seen) for dx, dy in RC.DIRS):
            if any(has for has in [RC.has_cond(p) for p in ev.pages]) or (ev.x, ev.y) not in seen:
                later = [p for p in ev.pages if p is not pg and RC.page_option(p) == RC.NONE]
                if later: blockers.append(f"\"{ev.name}\" at {ev.x},{ev.y}")
    if blockers:
        print("  stands in the way now, and has a page that would let you through: " + ", ".join(blockers[:12]))


if __name__ == "__main__":
    main()
