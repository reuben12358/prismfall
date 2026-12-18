#!/usr/bin/env python3
"""What a reboot save will run into on maps the reboot has not been built for yet (Claude, 2026-12-18).

Acts II-III shipped with every static check green and could not be played: doors, gyms and gifts waited on the old
story's step variables and switches, which a reboot save (S195) never moves. This lists the same things ahead of
time for the maps of the acts still to build, so the reboot's layers can key them to its own steps:

  GYMS    the Wardens' arenas: what their fight page waits on, and their gym's door
  DOORS   transfers and turn-backs that test an old step variable, an old switch, or a map flag of the old story
  LOCKS   'door' events with a 'locked: until' switch
  GIFTS   HM and key-item hand-overs behind an old condition
  AUTO    autorun / parallel pages a reboot save would start (no condition, or STORY_CHAPTER / STORY_ACT alone)
  CAST    named characters (their own charset) who stand there whatever the story says
  ENTRY   ways in from maps outside the set (the acts already built), and what each tests: one with no test is open
          to a reboot save in any chapter

    python3 -I tools/audit/reboot_preflight.py                 # Acts IV-V: map ids 360-499 and 760 up
    python3 -I tools/audit/reboot_preflight.py --maps 360-379  # one kingdom
    python3 -I tools/audit/reboot_preflight.py --only GYMS,DOORS

"RB ..." events and events retired on reboot saves are left out. It reads the specs; the walker
(tools/harness/visual/rb_ch1) is the proof.
"""
import argparse
import glob
import json
import os
import re
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from reboot_leftovers import retired  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(HERE))
OLD = re.compile(r"\$game_variables\[(?:@@CH\d+_STEP|1[0-4]\d)\]|@@CH\d+_STEP|\$game_switches\[(?:@@\w+|1[0-8]\d)\]|"
                 r"pfm_get\(:(?:ch\d+|gym\d+)\w*\)|pfm\?\(:(?:ch\d+|gym\d+)\w*\)|pf_choice\(:ch\d+\w*\)")
MOVE = re.compile(r"player_new_map_id\s*=\s*(\d+)|BACKWARD|backward")
GIFT = re.compile(r"pbReceiveItem\(:(HM\d+|\w*(?:KEY|PASS|TICKET|CARD|RING|PERMIT)\w*)")
STORYVAR = re.compile(r"STORY_CHAPTER|STORY_ACT")


def walk(cmds):
    for c in cmds or []:
        yield c
        if isinstance(c, dict):
            for k in ('then', 'else'):
                yield from walk(c.get(k))


def dump(x):
    return json.dumps(x, ensure_ascii=False)


def cond_old(cond):
    """a page condition that names an old-story step or switch"""
    if not cond:
        return None
    s = dump(cond)
    if re.search(r'"RB_|STORY_CHAPTER|STORY_ACT|"self"', s) and not re.search(r'CH\d+_STEP|CH\d+_[A-Z]', s):
        return None
    m = re.search(r'CH\d+_STEP", \d+|CH\d+_[A-Z0-9_]+|"var": \[1[0-4]\d, \d+\]|"switch": "[A-Z0-9_]+"', s)
    return m.group(0).replace('"', '') if m else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--maps')
    ap.add_argument('--only')
    a = ap.parse_args()
    if a.maps:
        lo, _, hi = a.maps.partition('-')
        ids = lambda m: int(lo) <= m <= int(hi or lo)
    else:
        ids = lambda m: 360 <= m < 500 or m >= 760
    only = set(a.only.split(',')) if a.only else None
    ret = retired()
    rows = {k: [] for k in ('GYMS', 'DOORS', 'LOCKS', 'GIFTS', 'AUTO', 'CAST', 'ENTRY')}
    entry_seen = set()
    for f in sorted(glob.glob(os.path.join(ROOT, 'mapgen', 'specs', '*.yaml'))):
        for m in yaml.safe_load_all(open(f, encoding='utf-8')):
            if not isinstance(m, dict) or 'id' not in m:
                continue
            if not ids(m['id']):          # a map outside the set: only its ways in
                for e in m.get('events') or []:
                    name = str(e.get('name', ''))
                    if name in ret.get(m['id'], ()):
                        continue
                    s = dump(e)
                    to = {int(x) for x in re.findall(r'player_new_map_id = (\d+)', s)} | \
                         {int(x) for x in re.findall(r'"(?:transfer|to)": \{"map": (\d+)', s)}
                    to = sorted(t for t in to if ids(t))
                    key = (m['id'], re.sub(r'\s*\d+$', '', name), tuple(to))
                    if not to or key in entry_seen:
                        continue
                    entry_seen.add(key)
                    tests = sorted(set(re.findall(r'CH\d+_STEP", \d+|STORY_CHAPTER", \d+|RB_CH\d+_STEP", \d+|"switch": "\w+"|'
                                                  r'game_variables\[[^\]]+\][^"\\]{0,12}|game_switches\[[^\]]+\]|pfm\??\(:\w+\)', s)))
                    rows['ENTRY'].append('%4d %-30s %-34s -> %s  %s' % (m['id'], str(m.get('name', ''))[:30], key[1][:34], to,
                                                                       ('tests ' + ', '.join(tests)[:100]) if tests else 'OPEN (no test)'))
                continue
            mid, mname = m['id'], str(m.get('name', ''))[:30]
            for e in m.get('events') or []:
                name = str(e.get('name', ''))
                if name.startswith('RB ') or name in ret.get(mid, ()):
                    continue
                where = '%4d %-30s %-34s' % (mid, mname, name[:34])
                lk = e.get('locked')
                if isinstance(lk, dict) and lk.get('until'):
                    rows['LOCKS'].append('%s locked until %s -> %s' % (where, lk['until'], (e.get('to') or {}).get('map')))
                pages = e.get('pages') or []
                whole = dump(pages)
                if 'gym_battle' in whole:
                    waits = sorted(set(OLD.findall(whole)) | {c for c in (cond_old(p.get('cond')) for p in pages) if c})
                    rows['GYMS'].append('%s fights on: %s' % (where, ', '.join(waits)[:150] or 'no old condition'))
                for i, p in enumerate(pages):
                    cmds = list(walk(p.get('commands')))
                    scripts = [str(c.get('script', '')) + ' ' + str(c.get('if', '')) for c in cmds if isinstance(c, dict)]
                    text = ' '.join(scripts)
                    pc = cond_old(p.get('cond'))
                    moves = MOVE.search(text) or any(isinstance(c, dict) and ('transfer' in c or 'move' in c) for c in cmds)
                    tests = sorted(set(OLD.findall(text)))
                    if p.get('trigger') in ('touch', 'action', None) and moves and (tests or pc) and 'gym_battle' not in whole:
                        to = re.search(r'player_new_map_id\s*=\s*(\d+)', text)
                        to = to.group(1) if to else next((str(c['transfer'].get('map')) for c in cmds
                                                          if isinstance(c, dict) and isinstance(c.get('transfer'), dict)), '-')
                        rows['DOORS'].append('%s p%d -> %-4s tests %s' % (where, i, to, ', '.join(tests + ([pc] if pc else []))[:110]))
                    g = GIFT.search(text)
                    if g and (tests or pc):
                        rows['GIFTS'].append('%s p%d %s behind %s' % (where, i, g.group(1), ', '.join(tests + ([pc] if pc else []))[:110]))
                    if p.get('trigger') in ('autorun', 'parallel') and p.get('commands'):
                        c = p.get('cond')
                        cs = dump(c) if c else ''
                        if not c or (STORYVAR.search(cs) and not re.search(r'CH\d+_STEP|"switch"|"self"|RB_', cs)):
                            cm = [x.get('comment') for x in p.get('commands') if isinstance(x, dict) and 'comment' in x]
                            if not any('Condition' in str(x) for x in cm):
                                rows['AUTO'].append('%s p%d %s, cond %s' % (where, i, p.get('trigger'), cs or 'none'))
                if pages and not pages[0].get('cond'):
                    g = pages[0].get('graphic') or {}
                    sheet = str(g.get('sprite', ''))
                    if re.fullmatch(r'[A-Z][A-Z_]+', sheet) and not sheet.startswith('NPC') and g.get('opacity') != 0:
                        quest = 'pf_trial_talk' in dump(pages[0].get('commands'))
                        rows['CAST'].append('%s %s%s' % (where, sheet, ' (quest giver)' if quest else ''))
    for k, v in rows.items():
        if only and k not in only:
            continue
        print('== %s (%d)' % (k, len(v)))
        for r in v:
            print('  ' + r)


if __name__ == '__main__':
    main()
