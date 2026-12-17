#!/usr/bin/env python3
"""level_ramp.py - the level ramp along the road: every map's wild and trainer levels in walking order, and where they jump.

    python3 -I tools/audit/level_ramp.py              the jumps only
    python3 -I tools/audit/level_ramp.py --all        every map with wild Pokémon or trainers, by badge segment
    python3 -I tools/audit/level_ramp.py --md OUT.md  the same as a Markdown table

For each built map (maps_out/Data): its badge segment and act (design/maps.json), how many map hops it is from Ferrow's
Landing (transfers and edge connections of the built maps: the walking order), the levels of its grass / cave table
(pbs/encounters.txt) and the Standard aces of its route and gym-floor trainers (pbs/trainers.txt). Story fights
(Wardens, rivals, villains) are left out, as in trainer_bands.py: they are judged by the win-rate test.

A JUMP is a step between two maps that touch, walking away from the start, where the next map's levels start well above
the last one's: its wild median or its lowest trainer ace is more than STEP (4) levels over the last map's wild median /
highest trainer ace, and the two are in the same badge segment (a new badge is allowed its cap's step).
A SPREAD is one map whose trainers' aces are more than 8 levels apart. OVER is a wild table or a trainer above the cap.
"""
import collections, glob, json, os, re, statistics, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'mapgen'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rmarshal as M  # noqa: E402
import trainer_bands as TB  # noqa: E402
import yaml  # noqa: E402

STEP = 4


def wild_ranges():
    out = {}
    for b in re.split(r'\n(?=\[\d+)', open(os.path.join(ROOT, 'pbs', 'encounters.txt'), encoding='utf-8').read()):
        m = re.match(r'\[(\d+)(?:,(\d+))?\]', b)
        if not m or m.group(2) not in (None, '0'): continue
        sec, lv = None, []
        for line in b.split('\n')[1:]:
            s = line.strip()
            mm = re.match(r'(\d+),([A-Z0-9_]+),(\d+)(?:,(\d+))?', s)
            if mm and sec in ('Land', 'Cave', 'LandDay', 'LandNight', 'LandMorning'):
                lv += [int(mm.group(3)), int(mm.group(4) or mm.group(3))]
            elif s and not mm and not s.startswith('#'):
                sec = s.split(',')[0]
        if lv: out[int(m.group(1))] = (min(lv), max(lv), statistics.median(lv))
    return out


def graph():
    g = collections.defaultdict(set)
    for f in sorted(glob.glob(os.path.join(ROOT, 'maps_out', 'Data', 'Map*.rxdata'))):
        mid = int(re.search(r'Map(\d+)', f).group(1))
        evs = M.load_file(f).events
        for _, ev in (evs.items() if hasattr(evs, 'items') else enumerate(evs or [])):
            if ev is None: continue
            for pg in ev.pages or []:
                for c in pg.list or []:
                    if c.code == 201 and c.parameters[0] == 0:
                        g[mid].add(c.parameters[1]); g[c.parameters[1]].add(mid)
                    elif c.code in (355, 655):
                        for t in re.findall(r'player_new_map_id\s*=\s*(\d+)', str(c.parameters[0])):
                            g[mid].add(int(t)); g[int(t)].add(mid)
    for f in glob.glob(os.path.join(ROOT, 'mapgen', 'specs', '*.yaml')):
        try:
            docs = list(yaml.safe_load_all(open(f, encoding='utf-8')))
        except Exception:
            continue
        for d in docs:
            if not isinstance(d, dict) or 'id' not in d: continue
            for c in d.get('connections') or []:
                if isinstance(c, dict) and c.get('to'):
                    g[d['id']].add(c['to']); g[c['to']].add(d['id'])
    return g


def main():
    cap_of = TB.caps()
    maps = {v['id']: v for v in json.load(open(os.path.join(ROOT, 'design', 'maps.json'), encoding='utf-8'))['maps']}
    tm, wild, g = TB.teams(), wild_ranges(), graph()
    dist = {100: 0}
    q = collections.deque([100])
    while q:
        u = q.popleft()
        for v in g[u]:
            if v not in dist:
                dist[v] = dist[u] + 1; q.append(v)
    aces = collections.defaultdict(list)
    for mid, cls, name, v in TB.calls():
        if TB.STORY.search(cls) or TB.SKIP.search(cls) or 920 <= mid <= 930: continue
        lv = tm.get((cls, name, v))
        if lv: aces[mid].append(max(lv))

    def seg(mid):
        s = (maps.get(mid) or {}).get('segment')
        if s is None: s = (maps.get((maps.get(mid) or {}).get('parent')) or {}).get('segment')
        return s
    rows = []
    for mid in sorted(set(wild) | set(aces)):
        s = seg(mid)
        if s is None or mid not in dist: continue
        rows.append({'id': mid, 'seg': s, 'act': (maps.get(mid) or {}).get('act'), 'name': (maps.get(mid) or {}).get('name', '?'),
                     'dist': dist[mid], 'wild': wild.get(mid), 'aces': sorted(aces.get(mid, [])),
                     'cap': cap_of[min(s, len(cap_of) - 1)]})
    by = {r['id']: r for r in rows}
    flags = collections.defaultdict(list)
    for r in rows:
        if r['wild'] and r['wild'][1] > r['cap']: flags[r['id']].append('OVER wild top %d > cap %d' % (r['wild'][1], r['cap']))
        if r['aces'] and r['aces'][-1] > r['cap']: flags[r['id']].append('OVER trainer %d > cap %d' % (r['aces'][-1], r['cap']))
        if r['aces'] and r['aces'][-1] - r['aces'][0] > 8: flags[r['id']].append('SPREAD trainers %d-%d' % (r['aces'][0], r['aces'][-1]))
        for u in g[r['id']]:                       # the map walked through just before this one
            p = by.get(u)
            if not p or p['dist'] >= r['dist'] or p['seg'] != r['seg']: continue
            prev_top = max([p['wild'][2]] if p['wild'] else []) if p['wild'] else None
            prev_ace = p['aces'][-1] if p['aces'] else None
            base = max([x for x in (prev_top, prev_ace) if x is not None], default=None)
            if base is None: continue
            if r['wild'] and r['wild'][2] - base > STEP:
                flags[r['id']].append('JUMP wild median %g after %s (%g)' % (r['wild'][2], p['name'], base))
            if r['aces'] and r['aces'][0] - base > STEP:
                flags[r['id']].append('JUMP trainers from %d after %s (%g)' % (r['aces'][0], p['name'], base))
    show_all = '--all' in sys.argv or '--md' in sys.argv
    out = []
    last = None
    for r in sorted(rows, key=lambda x: (x['seg'], x['dist'], x['id'])):
        if not (show_all or flags[r['id']]): continue
        if r['seg'] != last:
            last = r['seg']
            out.append('')
            out.append('### Badges %d (act %s): cap %d' % (r['seg'], r['act'], r['cap']))
            out.append('| Map | Hops | Wild | Trainer aces | Flags |')
            out.append('|---|---|---|---|---|')
        w = ('%d-%d' % r['wild'][:2]) if r['wild'] else ''
        a = ('%d-%d (%d)' % (r['aces'][0], r['aces'][-1], len(r['aces']))) if r['aces'] else ''
        out.append('| %d %s | %d | %s | %s | %s |' % (r['id'], r['name'][:30], r['dist'], w, a, '; '.join(flags[r['id']])))
    n = sum(1 for r in rows if flags[r['id']])
    out.append('')
    out.append('%d maps with wild Pokémon or trainers, %d flagged' % (len(rows), n))
    text = '\n'.join(out)
    if '--md' in sys.argv:
        open(sys.argv[sys.argv.index('--md') + 1], 'w', encoding='utf-8').write(text + '\n')
    print(text)


if __name__ == '__main__':
    main()
