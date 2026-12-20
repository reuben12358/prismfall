#!/usr/bin/env python3
"""Tune the Casual Warden teams to the Casual target without taking a Pokemon away (Claude, 2026-12-20).

Reuben, 2026-12-20: "for the casual boss fights, please maintain consistency of 6 mons rather than nerfing the fight by
taking out mons, find other ways to do this". Every Casual boss team now has its Standard team's count (the missing
Pokemon were added back at the Casual team's own levels, with their level-up moves, IV as the rest, no EVs, no item).
This tool then brings each Warden's Casual win rate (tools/harness/run_winrates.rb, CASUAL, a typical team) to TARGET
by lowering that Casual team's levels one at a time, all six together, re-measuring only the fights still short.

    python3 -I tools/content/tune_casual.py [G5 G7 ...]     (default: RG2-RG4, G5-G18)
"""
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P = os.path.join(ROOT, 'pbs', 'trainers.txt')
RUN = os.environ.get('PRISM_RUN_DIR', '/home/claude/run_trhA')
OUT = '/tmp/tune_casual'
TARGET, MAX_SHIFT, SEEDS = 85, 8, int(os.environ.get('TUNE_SEEDS', '20'))
GYMS = {1: ('LEADER_DORIAN', 'Dorian'), 2: ('LEADER_TAMSIN', 'Tamsin'), 3: ('LEADER_MARISOL', 'Marisol'), 4: ('LEADER_ROOK', 'Rook'),
        5: ('LEADER_SAHAR', 'Sahar'), 6: ('LEADER_CORVIN', 'Corvin'), 7: ('LEADER_BRANN', 'Brann'), 8: ('LEADER_KAITO', 'Kaito'),
        9: ('LEADER_JUNO', 'Juno'), 10: ('LEADER_ANJA', 'Anja'), 11: ('LEADER_ODESSA', 'Odessa'), 12: ('LEADER_ILSA', 'Ilsa'),
        13: ('LEADER_BASTIAN', 'Bastian'), 14: ('LEADER_YSOLDE', 'Ysolde'), 15: ('LEADER_MAGNUS', 'Magnus'), 16: ('LEADER_NYX', 'Nyx'),
        17: ('LEADER_CELESTINE', 'Celestine'), 18: ('LEADER_SIGRUN', 'Sigrun')}


def foe(key):
    n = int(re.sub(r'\D', '', key))
    tt, nm = GYMS[n]
    return tt, nm, 230 if n == 9 else 200          # Juno's Warden fight is the rival scheme's third (v30)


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
    out = {}
    for k in keys:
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
        for k, r in rates.items():
            if r is None or r >= TARGET or shifted[k] <= -MAX_SHIFT: continue
            tt, nm, v = foe(k)
            text = open(P, encoding='utf-8').read()
            open(P, 'w', encoding='utf-8').write(shift(text, tt, nm, v, -1))
            shifted[k] -= 1
            nxt.append(k)
        todo = nxt
    print('shifts', {k: v for k, v in shifted.items() if v})


if __name__ == '__main__':
    main()
