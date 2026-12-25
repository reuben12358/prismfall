#!/usr/bin/env python3
"""road_trainers.py - a trainer standing on a map is no stronger than the map's own chapter (Claude, 2026-12-26).

Found walking Chapter 12: Scientist Emeric on the Conductors' Causeway (reached with 11 badges, cap 70) had a Rotom 77
to an Electivire 80. A quest fought the same [SCIENTIST, Emeric, 0] and its board level had been given to the block
in place the day before. Nothing checked a map's own trainers against the cap the map is reached at.

For every event with `trainer: [TYPE, Name, version]` in mapgen/specs, on a map with a `segment` (the badges held when
the road gets there; design/maps.json) that is not post-game: the Standard team's highest level may be at most the
cap of that segment + OVER. Scripted fights (bosses, rivals: TrainerBattle.start in a script) are not read here; the
win-rate harness has those.

A second rule, from Chapter 14 (2026-12-26): tools/audit/reboot_retire.py leaves the Gym maps alone ("the Gyms are the
reboot's"), and Gym 14's Dead Nave had a pre-reboot Hollow acolyte in it with the faction's theme and a line about the
Mourner. On a Gym map, no written trainer may be of an old-plot trainer type (OLD_TYPES there).

    python3 -I tools/audit/road_trainers.py [--all]      exit 1 when a trainer is over, or an old-plot type is in a Gym
"""
import glob, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CAPS = [25, 30, 35, 40, 44, 48, 52, 55, 59, 63, 67, 70, 74, 78, 82, 85, 88, 90, 95]
OLD_TYPES = {'HOLLOW_GRUNT_M', 'HOLLOW_GRUNT_F', 'HOLLOW_ADMIN', 'PUNK_ZARA', 'SUMP_BARON', 'CANTOR'}     # reboot_retire.py's, and the admins
OVER = 2          # the Spire's own trainers sit two over the cap of the chapter that first walks it (as Mila)


def teams():
    out, cur = {}, None
    for l in open(os.path.join(ROOT, 'pbs', 'trainers.txt'), encoding='utf-8'):
        m = re.match(r'\[(\w+),([^,\]]+)(?:,(\d+))?\]', l)
        if m: cur = (m.group(1), m.group(2), int(m.group(3) or 0)); out[cur] = []; continue
        m = re.match(r'Pokemon\s*=\s*\w+,(\d+)', l)
        if m and cur: out[cur].append(int(m.group(1)))
    return out


def main():
    maps = {m['id']: m for m in json.load(open(os.path.join(ROOT, 'design', 'maps.json'), encoding='utf-8'))['maps']}
    tm, bad, n = teams(), [], 0
    for f in sorted(glob.glob(os.path.join(ROOT, 'mapgen', 'specs', '*.yaml'))):
        for chunk in open(f, encoding='utf-8').read().split('\n---\n'):
            head = [l for l in chunk.split('\n') if l.startswith('id:')]
            if not head: continue
            mid = int(head[0][3:].split('#')[0]); info = maps.get(mid) or {}
            if 'Gym' in (info.get('name') or ''):
                for m in re.finditer(r'(?m)^  trainer:\s*\[\s*(\w+),\s*([^,\]]+)', chunk):
                    if m.group(1) in OLD_TYPES: bad.append('%-4d %-34s %s %s: an old-plot trainer type in a Gym' % (mid, (info.get('name') or '')[:34], m.group(1), m.group(2).strip()))
            seg = info.get('segment')
            if not isinstance(seg, int) or info.get('postgame') or info.get('allow_over_cap'): continue
            cap = CAPS[min(seg, len(CAPS) - 1)]
            for ev in re.split(r'(?m)^(?=- )', chunk):
                m = re.search(r'(?m)^  trainer:\s*\[\s*(\w+),\s*([^,\]]+?)(?:,\s*(\d+))?\s*\]', ev)
                if not m: continue
                if re.search(r'(?m)^  cond:', ev): continue          # stands there only once something later is true (the war's soldiers)
                k = (m.group(1), m.group(2).strip().strip('\'"'), int(m.group(3) or 0))
                lv = tm.get(k)
                if not lv: continue
                n += 1
                if max(lv) > cap + OVER or '--all' in sys.argv:
                    line = '%-4d %-34s %-34s ace %d, cap %d (%d badges)' % (mid, (info.get('name') or '')[:34], '%s %s v%d' % k, max(lv), cap, seg)
                    (bad if max(lv) > cap + OVER else []).append(line)
                    if '--all' in sys.argv: print(line)
    for b in bad: print('OVER ' + b)
    print('road_trainers: %d trainers on the maps, %d over their map\'s cap' % (n, len(bad)))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
