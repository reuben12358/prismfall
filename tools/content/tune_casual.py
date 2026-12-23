#!/usr/bin/env python3
"""Tune the Casual Warden teams to the Casual target without taking a Pokemon away (Claude, 2026-12-20).

Reuben, 2026-12-20: "for the casual boss fights, please maintain consistency of 6 mons rather than nerfing the fight by
taking out mons, find other ways to do this". Every Casual boss team now has its Standard team's count (the missing
Pokemon were added back at the Casual team's own levels, with their level-up moves, IV as the rest, no EVs, no item).
This tool then brings each Warden's Casual win rate (tools/harness/run_winrates.rb, CASUAL, a typical team) to TARGET
by lowering that Casual team's levels one at a time, all six together, re-measuring only the fights still short.

    python3 -I tools/content/tune_casual.py [G5 G7 ...]     (default: RG2-RG4, G5-G18)

The reboot's story bosses (STORY below, the cells of tools/harness/winrates_reboot.rb) are tuned the same way: a
double lowers both foes' Casual teams, and a team two fights share moves once a round. Far-off fights move 3 or 2
levels a round, close ones 1.
"""
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P = os.path.join(ROOT, 'pbs', 'trainers.txt')
RUN = os.environ.get('PRISM_RUN_DIR', '/home/claude/run_trhA')
OUT = '/tmp/tune_casual'
TARGET, SEEDS = 85, int(os.environ.get('TUNE_SEEDS', '20'))
MAX_SHIFT = int(os.environ.get('TUNE_MAX_SHIFT', '8'))
GYMS = {1: ('LEADER_DORIAN', 'Dorian'), 2: ('LEADER_TAMSIN', 'Tamsin'), 3: ('LEADER_MARISOL', 'Marisol'), 4: ('LEADER_ROOK', 'Rook'),
        5: ('LEADER_SAHAR', 'Sahar'), 6: ('LEADER_CORVIN', 'Corvin'), 7: ('LEADER_BRANN', 'Brann'), 8: ('LEADER_KAITO', 'Kaito'),
        9: ('LEADER_JUNO', 'Juno'), 10: ('LEADER_ANJA', 'Anja'), 11: ('LEADER_ODESSA', 'Odessa'), 12: ('LEADER_ILSA', 'Ilsa'),
        13: ('LEADER_BASTIAN', 'Bastian'), 14: ('LEADER_YSOLDE', 'Ysolde'), 15: ('LEADER_MAGNUS', 'Magnus'), 16: ('LEADER_NYX', 'Nyx'),
        17: ('LEADER_CELESTINE', 'Celestine'), 18: ('LEADER_SIGRUN', 'Sigrun')}


# fight key => the Standard teams it fights (Casual is v+200)
STORY = {
    'R5ROM': [('RIVAL_ROMAN', 'Roman', 1)], 'R6JUN': [('RIVAL_JUNO', 'Juno', 6)], 'R6VEX': [('FIXER_VEX', 'Vex', 3)],
    'R7DAR': [('RADICAL_DARO', 'Daro', 1)], 'R9HOL': [('COMMANDER_HOLLIS', 'Hollis', 1)], 'R9ROM': [('RIVAL_ROMAN', 'Roman', 2)],
    'R10TES': [('RIVAL_TESSA', 'Tessa', 2)], 'R11SOL': [('DOCTOR_SOLIS', 'Dr. Solis', 1)],
    'R13ILA': [('FIXER_ILANA', 'Ilana', 2)], 'R14JUN': [('RIVAL_JUNO', 'Juno', 7)], 'R15ROM': [('RIVAL_ROMAN', 'Roman', 3)],
    'R15HOLROM': [('COMMANDER_HOLLIS', 'Hollis', 2), ('RIVAL_ROMAN', 'Roman', 4)],
    'R15HOLMAG': [('COMMANDER_HOLLIS', 'Hollis', 2), ('LEADER_MAGNUS', 'Magnus', 50)],
    'R16ROMTES': [('RIVAL_ROMAN', 'Roman', 5), ('RIVAL_TESSA', 'Tessa', 3)],
    'R16REIMIL': [('RIVAL_REID', 'Reid', 4), ('RIVAL_MILA', 'Mila', 2)], 'R16VEX': [('FIXER_VEX', 'Vex', 5)],
    'R18KAEL': [('ASHKAAR_OFFICER', 'Ember-Marshal Kael', 0)], 'R18YRSA': [('ISENMAR_OFFICER', 'Flood-Marshal Yrsa', 0)],
    'R20TAG': [('DOCTOR_SOLIS', 'Dr. Solis', 2), ('FIXER_ILANA', 'Ilana', 4)],
    'R20ORIN': [('DIRECTOR_ORIN', 'Orin', 1)], 'R20ORIN_R': [('DIRECTOR_ORIN', 'Orin', 2)],
    'R20TESMIL': [('RIVAL_TESSA', 'Tessa', 4), ('RIVAL_MILA', 'Mila', 4)],
    'R20REIROM': [('RIVAL_REID', 'Reid', 6), ('RIVAL_ROMAN', 'Roman', 6)],
    'E18_TIDE': [('ARCEUS_CHORUS', 'the Tide', 0)], 'E18_ECLIPSE': [('ARCEUS_CHORUS', 'the Eclipse', 0)],
    'E18_DAWN': [('ARCEUS_CHORUS', 'the Dawn', 0)],
    'TRIO_KNOW': [('TRIO_KEEPER', 'Knowledge', 0)], 'TRIO_EMO': [('TRIO_KEEPER', 'Emotion', 0)],
    'TRIO_WILL': [('TRIO_KEEPER', 'Willpower', 0)], 'TRIO_KNOW_R': [('TRIO_KEEPER', 'Knowledge', 1)],
    'TRIO_EMO_R': [('TRIO_KEEPER', 'Emotion', 1)], 'TRIO_WILL_R': [('TRIO_KEEPER', 'Willpower', 1)],
}
# Everybody the Festival's web can send (Core 083), 2026-12-23. The levels of the ones tools/content/festival_web.py writes go in its CASUAL table.
STORY.update({'FW_' + n.upper(): [('LEADER_' + n.upper(), n, 95)] for n in ('Dorian Tamsin Marisol Rook Sahar Corvin Brann Kaito Anja Odessa Ilsa '
                                                                            'Bastian Ysolde Magnus Nyx Celestine Sigrun').split()})
STORY.update({'FW_' + n.upper(): [('RIVAL_' + n.upper(), n, 95)] for n in ('Juno', 'Reid', 'Tessa', 'Mila', 'Roman')})
STORY.update({'FW_MAREN': [('BROKER_MAREN', 'Maren', 95)], 'FW_DARO': [('RADICAL_DARO', 'Daro', 95)], 'FW_ASTRID': [('CAPTAIN_ASTRID', 'Astrid', 1)],
              'FW_KAEL': [('ASHKAAR_OFFICER', 'Ember-Marshal Kael', 95)], 'FW_YRSA': [('ISENMAR_OFFICER', 'Flood-Marshal Yrsa', 95)],
              'FW_LARCH': [('LARCH', 'Larch', 95)], 'FW_HARLAN': [('CHAMPION_HARLAN', 'Harlan', 1)]})


def foes(key):
    if key in STORY:
        return [(tt, nm, v + 200) for tt, nm, v in STORY[key]]
    n = int(re.sub(r'\D', '', key))
    tt, nm = GYMS[n]
    return [(tt, nm, 230 if n == 9 else 200)]          # Juno's Warden fight is the rival scheme's third (v30)


def foe(key):
    return foes(key)[0]


def shift(text, tt, nm, v, d):
    head = '[%s,%s,%d]\n' % (tt, nm, v)
    i = text.index(head); j = text.find('\n[', i + 5); j = len(text) if j < 0 else j
    blk = re.sub(r'^Pokemon = ([A-Z0-9_]+),(\d+)', lambda m: 'Pokemon = %s,%d' % (m.group(1), max(2, int(m.group(2)) + d)), text[i:j], flags=re.M)
    return text[:i] + blk + text[j:]


def measure(keys):
    import shutil
    shutil.copy(P, os.path.join(RUN, 'PBS', 'trainers_prismfall.txt'))
    os.makedirs(OUT, exist_ok=True)
    env = dict(os.environ, PRISM_RUN_DIR=RUN, PRISM_OUT=OUT, PRISM_COMPILE='1', PRISM_MODES='CASUAL', PRISM_FIGHTS=','.join(keys),
               PRISM_SEEDS=str(SEEDS))
    subprocess.run(['ruby', 'tools/harness/run_winrates.rb'], cwd=ROOT, env=env, capture_output=True, timeout=5000)
    md = open(os.path.join(OUT, 'WINRATES.md'), encoding='utf-8').read()
    import json
    rows = json.load(open(os.path.join(OUT, 'winrates.json'), encoding='utf-8'))
    out = {}
    for k in keys:
        if k in STORY:
            rs = [r for r in rows if r.get('fight') == k and r.get('mode') == 'CASUAL']
            runs = sum(r['runs'] for r in rs)
            out[k] = round(100.0 * sum(r['wins'] for r in rs) / runs) if runs else None
            continue
        n = int(re.sub(r'\D', '', k))
        tt, nm = GYMS[n]
        m = re.search(r'^\| Gym %d %s[^|]*\| (\d+)%%' % (n, re.escape(nm)), md, re.M)
        out[k] = int(m.group(1)) if m else None
    return out


def main():
    keys = sys.argv[1:] or ['RG2', 'RG3', 'RG4'] + ['G%d' % n for n in range(5, 19)]
    shifted = {k: 0 for k in keys}
    todo = list(keys)
    log = []
    while todo:
        rates = measure(todo)
        print('rates', rates, flush=True); log.append(rates)
        nxt = []
        moved = set()
        for k, r in rates.items():
            if r is None or r >= TARGET or shifted[k] <= -MAX_SHIFT: continue
            d = 3 if r < 40 else 2 if r < 70 else 1
            d = min(d, MAX_SHIFT + shifted[k])
            text = open(P, encoding='utf-8').read()
            for tt, nm, v in foes(k):
                if (tt, nm, v) in moved: continue
                moved.add((tt, nm, v))
                text = shift(text, tt, nm, v, -d)
            open(P, 'w', encoding='utf-8').write(text)
            shifted[k] -= d
            nxt.append(k)
        todo = nxt
    print('shifts', {k: v for k, v in shifted.items() if v})


if __name__ == '__main__':
    main()
