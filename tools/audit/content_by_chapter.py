#!/usr/bin/env python3
"""Side content per chapter on a story-reboot save, against Reborn and Rejuvenation at the same point (Claude, 2026-12-20).

Reuben, 2026-12-20: "at every point i would love for us to have more content than reborn/rejuv at their respective
peaks, ensure this is happening". Chapter n is the stretch walked holding n-1 badges (it ends with Gym n), the same
stretch as badge n's section of a Reborn or Rejuvenation 100% walkthrough. The bar is design/benchmarks/
reborn_rejuv_content.json; the target at each chapter is one more than the higher of the two games.

What counts, and only if it is built and a reboot save can reach it:
  side_puzzles   design/content_ledger.yaml (each entry's events must be on its built map), the puzzle boxes
                 (mapgen/puzzles/boxes.py, placed on built maps), and side quests tagged :puzzle
  side_quests    Trials quests a reboot save can start (tools/harness/run_content_reach.rb), from their chapter
  event_mons     event Pokemon (Trials 006): from a reachable quest, or placed on a built map by an event a reboot
                 save can see (an "RB ..." event, or a page with no old-story switch or variable)
  puzzle_mons    of those, the ones behind a puzzle (an event Pokemon with :puzzle, or one from a :puzzle quest)
  optional_areas built dungeon and Bleed maps (design/maps.json kind), by segment (reported, not part of the check)

    python3 -I tools/audit/content_by_chapter.py            # write design/CONTENT_BY_CHAPTER.md, print the table
    python3 -I tools/audit/content_by_chapter.py --check    # exit 1 if any chapter fell below the committed baseline
    python3 -I tools/audit/content_by_chapter.py --target   # exit 1 if any chapter is short of the target
    python3 -I tools/audit/content_by_chapter.py --baseline # write the baseline (after adding content)
The run copy for the harness: PRISM_RUN_DIR (default /home/claude/run_trhA).
"""
import glob
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'mapgen'))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'audit'))
import rmarshal as M          # noqa: E402
import yaml                   # noqa: E402

BENCH = os.path.join(ROOT, 'design', 'benchmarks', 'reborn_rejuv_content.json')
BASE = os.path.join(ROOT, 'design', 'benchmarks', 'content_baseline.json')
LEDGER = os.path.join(ROOT, 'design', 'content_ledger.yaml')
OUT = os.path.join(ROOT, 'design', 'CONTENT_BY_CHAPTER.md')
CHAPTERS = range(1, 19)
CHECKED = ['side_puzzles', 'side_quests', 'event_mons', 'puzzle_mons']
COLS = CHECKED + ['optional_areas']
GIFT_CALL = re.compile(r'pf_event_(?:gift|battle|join|egg|trade)\(\s*:(\w+)')
DIRECT = re.compile(r'(?:pbAddPokemon|pbAddToParty|pbAddPokemonSilent|pbStartTrade|pbGenerateEgg)\(\s*:?(\w+)')


def s(x):
    return x.decode('utf-8', 'replace') if isinstance(x, bytes) else str(x)


def maps_json():
    return {m['id']: m for m in json.load(open(os.path.join(ROOT, 'design', 'maps.json'), encoding='utf-8'))['maps']}


def chapter_of_map(by, mid):
    seg = (by.get(mid) or {}).get('segment')
    return None if seg is None else seg + 1


_built = {}


def built(mid):
    if mid not in _built:
        p = os.path.join(ROOT, 'maps_out', 'Data', 'Map%03d.rxdata' % mid)
        _built[mid] = M.load_file(p) if os.path.exists(p) else None
    return _built[mid]


def retired():
    from reboot_leftovers import retired as r
    return r()


def ruby_json(cmd, tag=None):
    env = dict(os.environ, PRISM_RUN_DIR=os.environ.get('PRISM_RUN_DIR', '/home/claude/run_trhA'))
    out = subprocess.run(cmd, cwd=ROOT, env=env, capture_output=True, text=True, timeout=900).stdout
    if tag:
        line = next((l for l in out.splitlines() if l.startswith(tag + ' ')), None)
        if not line: raise SystemExit('content_by_chapter: %s printed no %s line' % (' '.join(cmd), tag))
        out = line[len(tag) + 1:]
    return json.loads(out)


def page_reboot_visible(ev_name, pg):
    if ev_name.startswith('RB '): return True
    c = pg.condition
    for valid, sid in ((c.switch1_valid, c.switch1_id), (c.switch2_valid, c.switch2_id)):
        if valid and sid != 195: return False
    if c.variable_valid and c.variable_id not in (101, 102): return False
    return True


def page_chapter(pg):
    c = pg.condition
    return c.variable_value if c.variable_valid and c.variable_id == 102 else 0


def placed_mons(by, gone):
    """event mon id -> first chapter a reboot save can meet it on a built map"""
    out = {}
    for f in glob.glob(os.path.join(ROOT, 'maps_out', 'Data', 'Map[0-9]*.rxdata')):
        mid = int(re.search(r'Map(\d+)', f).group(1))
        base = chapter_of_map(by, mid)
        if base is None: continue
        mp = built(mid)
        for ev in mp.events.values():
            name = s(ev.name)
            if name in gone.get(mid, set()): continue
            for pg in ev.pages:
                if not page_reboot_visible(name, pg): continue
                for cmd in (pg.list or []):
                    if cmd.code in (355, 655): text = s(cmd.parameters[0])
                    elif cmd.code == 111 and cmd.parameters and cmd.parameters[0] == 12: text = s(cmd.parameters[1])
                    else: continue
                    for mon in GIFT_CALL.findall(text):
                        ch = max(base, page_chapter(pg))
                        out[mon] = min(out.get(mon, 99), ch)
                    for sp in DIRECT.findall(text):          # story gifts and trades outside the event-mon registry
                        key = 'direct:%d:%s:%s' % (mid, name, sp)
                        out[key] = min(out.get(key, 99), max(base, page_chapter(pg)))
    return out


def ledger_puzzles(by):
    led = yaml.safe_load(open(LEDGER, encoding='utf-8'))
    ok, missing = [], []
    for e in led.get('puzzles', []):
        mp = built(e['map'])
        names = {s(ev.name) for ev in mp.events.values()} if mp else set()
        if mp is None or not all(any(n.startswith(p) for n in names) for p in e['events']):
            missing.append(e['id'])
            continue
        ok.append((e.get('chapter') or chapter_of_map(by, e['map']), e['id']))
    return ok, missing


def box_puzzles(by):
    try:
        from puzzles import boxes
    except ImportError:
        return [], []
    ok, missing = [], []
    for b in boxes.BOXES:
        mp = built(b['map'])
        names = {s(ev.name) for ev in mp.events.values()} if mp else set()
        if mp is None or not any(n.startswith(b['prefix']) for n in names):
            missing.append(b['id'])
            continue
        ok.append((b['chapter'], b['id'], b.get('mon')))
    return ok, missing


def count():
    by = maps_json()
    gone = retired()
    reach = ruby_json(['ruby', 'tools/harness/run_content_reach.rb'], 'CONTENT_JSON')['quests']
    docs = ruby_json(['ruby', 'tools/trials_docs.rb', '--json'])
    mons = {m['id']: m for m in docs['mons']}
    qmons = {q['id']: q['mons'] for q in docs['quests']}
    tab = {ch: {c: [] for c in COLS} for ch in CHAPTERS}

    def add(ch, col, item):
        if ch is not None and 1 <= ch <= 18: tab[ch][col].append(item)

    puzzle_quests = set()
    for qid, q in reach.items():
        if q['chapter'] is None: continue
        add(q['chapter'], 'side_quests', qid)
        if 'puzzle' in q['tags']:
            puzzle_quests.add(qid)
            add(q['chapter'], 'side_puzzles', 'quest:' + qid)
    mon_ch, mon_puz = {}, {}
    for qid, q in reach.items():
        if q['chapter'] is None: continue
        for m in qmons.get(qid, []):
            if m in mons and not mons[m]['stub']:
                mon_ch[m] = min(mon_ch.get(m, 99), q['chapter'])
                if qid in puzzle_quests: mon_puz[m] = True
    for m, ch in placed_mons(by, gone).items():
        if m.startswith('direct:') or (m in mons and not mons[m]['stub']): mon_ch[m] = min(mon_ch.get(m, 99), ch)
    boxes, box_missing = box_puzzles(by)
    for ch, _bid, m in boxes:                       # a box's Pokemon comes from solving it (Puzzles 009, Trials 144)
        if m and m in mons and not mons[m]['stub']:
            mon_ch[m] = min(mon_ch.get(m, 99), ch); mon_puz[m] = True
    for m, ch in mon_ch.items():
        add(ch, 'event_mons', m)
        if mon_puz.get(m) or (m in mons and mons[m].get('puzzle')): add(ch, 'puzzle_mons', m)
    led, led_missing = ledger_puzzles(by)
    for ch, pid in led: add(ch, 'side_puzzles', pid)
    for ch, bid, _mon in boxes: add(ch, 'side_puzzles', 'box:' + bid)
    for mid, m in by.items():
        if m.get('kind') in ('dungeon', 'bleed_zone') and built(mid) is not None:
            add(chapter_of_map(by, mid), 'optional_areas', mid)
    never = sorted(q for q, v in reach.items() if v['chapter'] is None and not v['stub'])
    return tab, led_missing + box_missing, never


def target():
    b = json.load(open(BENCH, encoding='utf-8'))
    return {ch: {c: max(b['reborn'][str(ch)][c], b['rejuvenation'][str(ch)][c]) + 1 for c in COLS} for ch in CHAPTERS}, b


def main():
    tab, missing, never = count()
    tgt, bench = target()
    n = {ch: {c: len(tab[ch][c]) for c in COLS} for ch in CHAPTERS}
    lines = ['# Side content by chapter (GENERATED by tools/audit/content_by_chapter.py; do not edit by hand)', '',
             'Reuben, 2026-12-20: "at every point i would love for us to have more content than reborn/rejuv at their '
             'respective peaks". Each cell is **ours / target**; the target is one more than the higher of Reborn and '
             'Rejuvenation at that badge (design/benchmarks/reborn_rejuv_content.json, from BIGJRA\'s 100% walkthroughs). '
             'Only built content a story-reboot save can reach counts. Chapter n is played holding n-1 badges.', '',
             '| Ch | side puzzles | side quests | event Pokémon | puzzle-gated Pokémon | optional areas |', '|---|---|---|---|---|---|']
    short = []
    for ch in CHAPTERS:
        cells = []
        for c in COLS:
            ok = n[ch][c] >= tgt[ch][c]
            cells.append(('%d / %d' % (n[ch][c], tgt[ch][c])) if ok else ('**%d / %d**' % (n[ch][c], tgt[ch][c])))
            if not ok and c in CHECKED: short.append((ch, c, tgt[ch][c] - n[ch][c]))
        lines.append('| %d | %s |' % (ch, ' | '.join(cells)))
    tot = {c: sum(n[ch][c] for ch in CHAPTERS) for c in COLS}
    ttot = {c: sum(tgt[ch][c] for ch in CHAPTERS) for c in COLS}
    lines.append('| all | %s |' % ' | '.join('%d / %d' % (tot[c], ttot[c]) for c in COLS))
    lines += ['', 'Short of the target (bold): %d cells, %d items in all.' % (len(short), sum(x[2] for x in short)), '',
              '## What is counted, chapter by chapter', '']
    for ch in CHAPTERS:
        lines.append('- **Ch%d** puzzles: %s; quests: %s; Pokémon: %s' % (
            ch, ', '.join(tab[ch]['side_puzzles']) or '-', ', '.join(tab[ch]['side_quests']) or '-',
            ', '.join(tab[ch]['event_mons']) or '-'))
    lines += ['', '## Not counted', '',
              '- Ledger entries or boxes whose events are not on their built map: %s' % (', '.join(missing) or 'none'),
              '- Side quests a reboot save can never start (%d): %s' % (len(never), ', '.join(never)), '']
    text = '\n'.join(lines) + '\n'
    if '--check' in sys.argv or '--target' in sys.argv:
        bad = []
        if '--check' in sys.argv and os.path.exists(BASE):
            base = json.load(open(BASE, encoding='utf-8'))
            bad = [(ch, c, base[str(ch)][c], n[ch][c]) for ch in CHAPTERS for c in CHECKED if n[ch][c] < base[str(ch)][c]]
            for ch, c, was, now in bad: print('BELOW BASELINE ch%d %s: %d (was %d)' % (ch, c, now, was))
        if '--target' in sys.argv:
            for ch, c, gap in short: print('SHORT ch%d %s: %d to go' % (ch, c, gap))
        ok = not bad and ('--target' not in sys.argv or not short)
        print('content_by_chapter: %s (%d cells short of the target, %d items)' % ('ok' if ok else 'FAIL', len(short),
                                                                                   sum(x[2] for x in short)))
        sys.exit(0 if ok else 1)
    open(OUT, 'w', encoding='utf-8').write(text)
    if '--baseline' in sys.argv:
        json.dump({str(ch): {c: n[ch][c] for c in CHECKED} for ch in CHAPTERS}, open(BASE, 'w'), indent=1)
    print('\n'.join(lines[5:26]))


if __name__ == '__main__':
    main()
