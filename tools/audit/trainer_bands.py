#!/usr/bin/env python3
"""trainer_bands.py - every route and gym-floor trainer in the BUILT maps against its map's cap (design/LEVEL_CURVE.md,
"Trainer bands").

Reads maps_out/Data/Map*.rxdata with the safe pure-Python marshal reader (mapgen/rmarshal.py), finds each
battle call (TrainerBattle start: class, name, optional version), looks the team up in pbs/trainers.txt and compares its Standard ace with
the cap of the map's segment (design/maps.json; GYMS in plugins/Prismfall Core/001_Config.rb) and the map's wild median
(pbs/encounters.txt, Land/Cave tables).

    python3 -I tools/audit/trainer_bands.py            flags only
    python3 -I tools/audit/trainer_bands.py --all      every trainer

Flags: UNDER (ace below cap - 7, or below the wild median - 2 before Gym 1), OVER (ace above the cap). Story fights
(Wardens, rivals, villains), the Octave chain, the sister-game Festival cameos and the war-front maps 920-930 (built
for the Ch18 war) are left out: they have their own rules. A family on several maps is judged per map, and the other
maps are listed, because a shared family is fixed with a map-specific version (mapgen/layouts/story_zzz_trainer_bands.py),
not by moving the family. Exit 0 always."""
import collections, glob, json, os, re, statistics, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'mapgen'))
import rmarshal as M  # noqa: E402

STORY = re.compile(r'LEADER_|RIVAL_|HOLLOW|MERIDIAN|DIRECTORATE|REFLECTION|BOSS|CHAMPION|ELITE|WARDEN|ADMIN|VOSS|LIEUT')
SKIP = re.compile(r'OCTAVE|FESTIVAL_|PUNK_ZARA|ARCHSEER')
CALL = re.compile(r'TrainerBattle\.start\(\s*:(\w+)\s*,\s*"([^"]+)"\s*(?:,\s*(\d+))?')


def caps():
    src = open(os.path.join(ROOT, 'plugins', 'Prismfall Core', '001_Config.rb'), encoding='utf-8').read()
    gyms = [int(x) for x in re.findall(r':cap\s*=>\s*(\d+)', src.split('GYMS', 1)[1].split(']', 1)[0] if 'GYMS' in src else '')]
    return gyms + [95] if gyms else [25, 30, 35, 40, 44, 48, 52, 55, 59, 63, 67, 70, 74, 78, 82, 85, 88, 90, 95]


def teams():
    out = {}
    for b in re.split(r'\n(?=\[)', open(os.path.join(ROOT, 'pbs', 'trainers.txt'), encoding='utf-8').read()):
        m = re.match(r'\[(\w+)\s*,\s*([^,\]]+?)\s*(?:,\s*(\d+))?\]', b.split('\n', 1)[0].strip())
        if m:
            out[(m.group(1), m.group(2).strip(), int(m.group(3) or 0))] = \
                [int(x) for x in re.findall(r'^\s*Pokemon\s*=\s*\w+\s*,\s*(\d+)', b, re.M)]
    return out


def wild_medians():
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
        if lv: out[int(m.group(1))] = statistics.median(lv)
    return out


def calls():
    seen = set()
    for f in sorted(glob.glob(os.path.join(ROOT, 'maps_out', 'Data', 'Map*.rxdata'))):
        mid = int(re.search(r'Map(\d+)', f).group(1))
        evs = M.load_file(f).events
        for _, ev in (evs.items() if hasattr(evs, 'items') else enumerate(evs or [])):
            if ev is None: continue
            for pg in ev.pages or []:
                for c in pg.list or []:
                    if c.code in (355, 655): s = str(c.parameters[0])
                    elif c.code == 111 and c.parameters and c.parameters[0] == 12: s = str(c.parameters[1])
                    else: continue
                    for m in CALL.finditer(s):
                        key = (mid, m.group(1), m.group(2), int(m.group(3) or 0))
                        if key not in seen:
                            seen.add(key)
                            yield key


def main():
    show_all = '--all' in sys.argv
    cap_of = caps()
    maps = {v['id']: v for v in json.load(open(os.path.join(ROOT, 'design', 'maps.json'), encoding='utf-8'))['maps']}
    tm, wild = teams(), wild_medians()
    rows, where = [], collections.defaultdict(set)
    for mid, cls, name, v in calls():
        if STORY.search(cls) or SKIP.search(cls) or 920 <= mid <= 930: continue
        seg = (maps.get(mid) or {}).get('segment')
        if seg is None:
            seg = (maps.get((maps.get(mid) or {}).get('parent')) or {}).get('segment')
        lv = tm.get((cls, name, v))
        if seg is None or not lv: continue
        where[(cls, name, v)].add(mid)
        rows.append((seg, mid, cls, name, v, max(lv), cap_of[min(seg, len(cap_of) - 1)], wild.get(mid)))
    flagged = 0
    for seg, mid, cls, name, v, ace, cap, w in sorted(rows):
        if seg == 0: flag = 'UNDER' if (w and ace < w - 2) else ''
        else: flag = 'UNDER' if ace < cap - 7 else ('OVER' if ace > cap else '')
        if flag: flagged += 1
        if flag or show_all:
            others = sorted(where[(cls, name, v)] - {mid})
            print('%-5s s%-2d cap %-3d map %-3d %-28s %-16s %-14s v%-3d ace %-3d wild %s%s' % (
                flag or 'ok', seg, cap, mid, (maps.get(mid) or {}).get('name', '?')[:28], cls, name, v, ace,
                w if w is not None else '-', ('  also on %s' % others) if others else ''))
    print('%d trainers, %d flagged' % (len(rows), flagged))


if __name__ == '__main__':
    main()
