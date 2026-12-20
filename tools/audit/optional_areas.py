#!/usr/bin/env python3
"""The optional areas, checked as built (design/content/optional_areas.yaml; Claude, 2026-12-20).

For each side cave: its map is built and in design/maps.json (segment = the host's); its wild table is in
pbs/encounters.txt; the host's "OA way in" is on the planned cell, shown from the area's chapter, and sends you to the
cave's arrival; the cave's "OA way out" sends you back to the cell below the way in, which is walkable on the host; the
arrival is walkable and the item balls are there.   python3 -I tools/audit/optional_areas.py   (prints "N failure(s)")
"""
import json
import os
import re
import sys

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'mapgen'))
import rmarshal as M      # noqa: E402
import reach as RC        # noqa: E402
import render as R        # noqa: E402


def s(v): return v.decode('utf-8', 'replace') if isinstance(v, bytes) else str(v)


def load(mid):
    p = os.path.join(ROOT, 'maps_out', 'Data', 'Map%03d.rxdata' % mid)
    return M.load_file(p) if os.path.exists(p) else None


def transfer(ev):
    for pg in ev.pages:
        for c in pg.list:
            if c.code in (355, 655):
                t = s(c.parameters[0])
                m = re.search(r'player_new_map_id = (\d+)\s+\$game_temp.player_new_x = (\d+)\s+\$game_temp.player_new_y = (\d+)',
                              ' '.join(s(x.parameters[0]) for x in pg.list if x.code in (355, 655)))
                if m: return tuple(int(x) for x in m.groups())
    return None


def main():
    areas = (yaml.safe_load(open(os.path.join(ROOT, 'design', 'content', 'optional_areas.yaml'), encoding='utf-8')) or {}).get('areas') or []
    by = {m['id']: m for m in json.load(open(os.path.join(ROOT, 'design', 'maps.json'), encoding='utf-8'))['maps']}
    enc = set(int(x) for x in re.findall(r'^\[(\d+)\]', open(os.path.join(ROOT, 'pbs', 'encounters.txt'), encoding='utf-8').read(), re.M))
    bad = []
    for a in areas:
        mid, host = a['id'], a['host']
        cave, hm = load(mid), load(host)
        if cave is None or hm is None: bad.append('%d: not built (or host %d)' % (mid, host)); continue
        if mid not in by or by[mid].get('segment') != by[host].get('segment'): bad.append('%d: maps.json entry/segment' % mid)
        if mid not in enc: bad.append('%d: no wild table' % mid)
        ins = [ev for ev in hm.events.values() if s(ev.name) == 'OA way in %s' % a['name']]
        if len(ins) != 1 or (ins[0].x, ins[0].y) != tuple(a['door']): bad.append('%d: way in on %d' % (mid, host)); continue
        pg = ins[0].pages[-1]
        if not (pg.condition.variable_valid and pg.condition.variable_id == 102 and pg.condition.variable_value == a['chapter']):
            bad.append('%d: way in not from Chapter %d' % (mid, a['chapter']))
        if transfer(ins[0]) != (mid, a['arrive'][0], a['arrive'][1]): bad.append('%d: way in leads to %s' % (mid, transfer(ins[0])))
        outs = [ev for ev in cave.events.values() if s(ev.name) == 'OA way out']
        if len(outs) != 1 or transfer(outs[0]) != (host, a['door'][0], a['door'][1] + 1): bad.append('%d: way out' % mid)
        V = RC.MapView(host, hm, R.tilesets()[hm.tileset_id])
        if not V.steps(a['door'][0], a['door'][1] + 1): bad.append('%d: nowhere to stand below the way in on %d' % (mid, host))
        balls = [ev for ev in cave.events.values() if s(ev.name).startswith('OA item')]
        if len(balls) != len(a['items']): bad.append('%d: %d item balls for %d' % (mid, len(balls), len(a['items'])))
    for b in bad: print('FAIL', b)
    print('optional_areas: %d areas, %d failure(s)' % (len(areas), len(bad)))
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
