#!/usr/bin/env python3
"""Main-path puzzles per chapter, against Reborn's and Rejuvenation's at the same point (Claude, 2026-12-22).

Reuben, 2026-12-20: "at every point i would love for us to have more content than reborn/rejuv at their respective
peaks". design/benchmarks/main_puzzles.json lists the puzzles on those games' main paths per badge stretch (gym puzzles
and the story's own dungeons, read from BIGJRA's walkthroughs). Side puzzles are counted by content_by_chapter.py.

Ours: every room the puzzle proofs prove (mapgen/puzzle_check.py: solvable, no soft-lock, on the built map), one per
room, by the chapter it is in:
  gym rooms        Gym n's rooms are Chapter n's; its Mastery room (optional, never blocks the badge: GYM_PUZZLES
                   section 0b) and the rooms open only after the badge (the Loomhouse's Upper Lofts, the Playhouse's
                   Backstage) are side puzzles, not counted here
  dungeon rooms    a story dungeon's room (mapgen/puzzles/dungeons.py, manor.py ...) is main-path when its map is on
                   the chapter's walked road, the chapter's story moves there (content_by_chapter.walked /
                   story_step_maps) or the Main Quest sends you there by name (Trials 142), else a side puzzle
  extra rooms, puzzle boxes   side puzzles (X1-X6, mapgen/puzzles/boxes.py)
  road rooms       mapgen/puzzles/road.py: proved, waiting for Gemini to build them; counted as "road rooms to
                   place" by their chapter until their `map` names a built map, then as above

    python3 -I tools/audit/puzzles_by_chapter.py            # print the table, write design/PUZZLES_BY_CHAPTER.md
    python3 -I tools/audit/puzzles_by_chapter.py --list     # and each chapter's rooms
"""
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import content_by_chapter as C  # noqa: E402  (maps, the walked road, the chapters' story steps)
from road_rooms import ROOM_ROAD, STORY_ROAD  # noqa: E402  (the story's own roads; the room that stands on another one)

BENCH = os.path.join(ROOT, 'design', 'benchmarks', 'main_puzzles.json')
OUT = os.path.join(ROOT, 'design', 'PUZZLES_BY_CHAPTER.md')
AFTER_BADGES = 'after_18'            # Reborn's Victory Road: after the last badge, before the League (our 19-20)
SIDE_ROOMS = {'lh_lofts', 'lh_knot', 'pb_stage', 'pb_trap', 'pb_loft'}   # open after the badge (GYM_PUZZLES 132-134, D9)


def proofs():
    """every proved room: the lines mapgen/puzzle_check.py prints as 'PUZZLE ok ...'"""
    out = subprocess.run([sys.executable, '-I', os.path.join(ROOT, 'mapgen', 'puzzle_check.py')], cwd=ROOT,
                         capture_output=True, text=True, timeout=1800).stdout
    return [l[len('PUZZLE ok'):].strip() for l in out.split('\n') if l.startswith('PUZZLE ok')]


def classify(line):
    """(room id, gym number or None, map id or None, kind, rooms) for one proof line; kind: gym / mastery / side /
    dungeon / extra / box"""
    m = re.match(r'road (R\d+) .*\(Chapter (\d+), (?:map (\d+)|planned)\)', line)
    if m:                                                             # mapgen/puzzles/road.py: planned until on a map
        return m.group(1), int(m.group(2)), int(m.group(3)) if m.group(3) else None, 'road', 1
    if line.startswith('box '):
        return line.split()[1], None, None, 'box', 1
    m = re.match(r'X(\d) ', line)
    if m:
        return 'X' + m.group(1), None, None, 'extra', 1
    m = re.match(r'Gym (\d+) (\d+)( \w+)?', line)                      # 'Gym 8 271 west (the pillar)', 'Gym 9 292 Bride Bower'
    if m:
        rid = 'gym%s_%s%s' % (m.group(1), m.group(2), (m.group(3) or '').strip())
        mastery = 'mastery' in line.lower() or 'Bride Bower' in line
        return rid, int(m.group(1)), int(m.group(2)), 'mastery' if mastery else 'gym', 1
    rid = re.split(r'[\s:(]', line, maxsplit=1)[0]
    if rid in SIDE_ROOMS:
        return rid, None, None, 'side', 1
    if rid.startswith('lh_'):
        return rid, 2, None, 'gym', 1
    if rid.startswith('ph_'):
        return rid, 1, None, 'gym', 1
    m = re.match(r'g(\d+)_', rid)
    if m:
        n = int(m.group(1))
        if 'MASTERY' in line:
            return rid + ('_mastery' if 'vault' in line.lower() else ''), n, None, 'mastery', 1
        rooms = 1
        if re.match(r'g\d+_\d+_\d+ ', line) and '+' in line.split(':')[0]:   # one proof for a whole floor of rooms
            rooms = line.split(':')[0].count('+') + 1
        return rid, n, None, 'gym', rooms
    m = re.match(r'd\d+_\w+', rid)
    if m:
        mm = re.search(r'\((\d+)', line)
        return rid, None, int(mm.group(1)) if mm else None, 'dungeon', 1
    return rid, None, None, 'other', 1


def count():
    by = C.maps_json()
    adj = C.map_graph(by)
    # the Main Quest's lines (Trials 142): a map they send you to is on the road too
    src = open(os.path.join(ROOT, 'plugins', 'Prismfall Trials', '142_MainQuest_Reboot.rb'), encoding='utf-8').read()
    quest = ' '.join(re.findall(r'"([^"]*)"', src)).lower()
    req = {}
    for ch in range(1, 21):   # 19-20 (the Festival) have no gym to walk between: their story steps and quest lines
        req[ch] = C.story_step_maps(ch) | {mid for mid, m in by.items() if m.get('segment') == ch - 1 and m['name'].lower() in quest}
        if ch in C.CHAPTERS:
            req[ch] |= C.walked(adj, 109 if ch == 1 else C.GYM_ROOM[ch - 1], C.GYM_ROOM[ch])
        req[ch] |= set(STORY_ROAD.get(ch, []))
    main = {ch: [] for ch in range(1, 21)}
    side = {ch: [] for ch in range(1, 21)}
    planned = {ch: [] for ch in range(1, 21)}
    seen = set()
    for line in proofs():
        rid, gym, mid, kind, rooms = classify(line)
        if rid in seen or kind in ('box', 'extra', 'other'):
            continue
        seen.add(rid)
        label = line.split(':')[0][:70]
        if kind == 'road':
            if mid and C.built(mid) is not None:
                ch = C.chapter_of_map(by, mid)
                on = ch in req and mid in req[ch] and rid not in ROOM_ROAD   # R9: on the Pass, but not on the Festival's road
                (main if on else side)[min(ch, 20)].append(label)
            else:
                planned[gym].append(label)
            continue
        if kind == 'gym':
            main[gym] += [label] * rooms
        elif kind == 'mastery':
            side[gym].append(label)
        elif kind == 'dungeon' and mid:
            ch = C.chapter_of_map(by, mid)
            if ch is None:
                continue
            (main if ch in req and mid in req[ch] else side)[min(ch, 20)].append(label)
    return main, side, planned


def main():
    bench = json.load(open(BENCH, encoding='utf-8'))
    ours, side, planned = count()
    rb, rj = bench['reborn'], bench['rejuvenation']
    rows = []
    cum = [0, 0, 0]
    cum_p = 0
    behind = []
    behind_p = []
    for ch in range(1, 21):
        a = len(rb.get(str(ch), [])); b = len(rj.get(str(ch), []))
        if ch == 19:   # Reborn's Victory Road, after its last badge, is the road to its League: our Festival
            a = len(rb.get(AFTER_BADGES, []))
        n = len(ours[ch])
        cum[0] += n; cum[1] += a; cum[2] += b
        cum_p += n + len(planned[ch])
        if cum[0] <= max(cum[1], cum[2]):
            behind.append(ch)
        if cum_p <= max(cum[1], cum[2]):
            behind_p.append(ch)
        rows.append((ch, n, len(side[ch]), len(planned[ch]), a, b, cum[0], cum_p, cum[1], cum[2]))
    print('Ch  ours (side) +road  Reborn  Rejuv  | running: ours  +road  Reborn  Rejuv')
    for r in rows:
        print('%2d  %4d  (%2d)  %4d  %6d  %5d  | %13d  %5d  %6d  %5d' % r)
    print('INFO main-path puzzles: ours %d, Reborn %d (with Victory Road), Rejuvenation %d' % (cum[0], cum[1], cum[2]))
    print('INFO at or behind the higher running total in chapters: %s (with the road rooms placed: %s)'
          % (', '.join(map(str, behind)) or 'none', ', '.join(map(str, behind_p)) or 'none'))
    print('INFO road rooms not yet on a map: %d (design/PUZZLES_ROAD.md)' % sum(len(v) for v in planned.values()))
    if '--list' in sys.argv:
        for ch in range(1, 21):
            print('CH%d: %s' % (ch, ' ; '.join(ours[ch])))
    L = ['# Main-path puzzles by chapter, against Reborn and Rejuvenation',
         '',
         '`tools/audit/puzzles_by_chapter.py` (generated; side puzzles are in `CONTENT_BY_CHAPTER.md`). The two games\' '
         'lists are `design/benchmarks/main_puzzles.json`, read from BIGJRA\'s walkthroughs; ours are the rooms the '
         'puzzle proofs prove on the built maps. A gym\'s Mastery room and the rooms open only after its badge are side '
         'puzzles (in brackets). Chapter 19 compares the Festival with Reborn\'s Victory Road (after its 18th badge, '
         'before its League).',
         '',
         '| Ch | Ours | (side) | Road rooms to place | Reborn | Rejuvenation | Ours, running | With the road rooms | Reborn, running | Rejuvenation, running |',
         '|---|---|---|---|---|---|---|---|---|---|']
    for r in rows:
        L.append('| %d | %d | (%d) | %d | %d | %d | %d | %d | %d | %d |' % r)
    L += ['', 'At or behind the higher running total: %s. With the road rooms (`mapgen/puzzles/road.py`, '
          '`design/PUZZLES_ROAD.md`) on their maps: %s.' % (', '.join(map(str, behind)) or 'none',
                                                          ', '.join(map(str, behind_p)) or 'none'), '',
          '## Ours, room by room', '']
    for ch in range(1, 21):
        if ours[ch] or side[ch]:
            L.append('- **Chapter %d** (%d): %s%s' % (ch, len(ours[ch]), '; '.join(ours[ch]) or 'none',
                                                    ('. Side: ' + '; '.join(side[ch])) if side[ch] else ''))
    L += ['', '## Reborn and Rejuvenation, stretch by stretch', '']
    for ch in range(1, 19):
        L.append('- **%d**: Reborn: %s. Rejuvenation: %s.' % (ch, '; '.join(rb.get(str(ch), [])) or 'none',
                                                               '; '.join(rj.get(str(ch), [])) or 'none'))
    L.append('- **After the badges**: Reborn: %s.' % '; '.join(rb.get(AFTER_BADGES, [])))
    open(OUT, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('wrote', os.path.relpath(OUT, ROOT))


if __name__ == '__main__':
    main()
