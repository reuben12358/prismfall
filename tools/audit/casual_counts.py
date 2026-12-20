#!/usr/bin/env python3
"""Every Casual boss team has as many Pokemon as its Standard team (Claude, 2026-12-20).

Reuben, 2026-12-20: "for the casual boss fights, please maintain consistency of 6 mons rather than nerfing the fight by
taking out mons, find other ways to do this". Casual is eased by level, IVs, moves and items (tools/content/tune_casual.py
measures it), never by a smaller team. Bosses: the Wardens, the rivals and the named story bosses (BOSS below).
    python3 -I tools/audit/casual_counts.py      (prints "N short"; exit 1 if any)
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BOSS = re.compile(r'^(LEADER_|RIVAL_|DOCTOR_|COMMANDER_|FIXER_|MERIDIAN_(KROLL|MARCHETTI|QUENT)$|HOLLOW_(WICK|MOURNER|TEO|THISTLE|ADMIN)$|'
                  r'SUMP_BARON$|OCTAVE_VESPER$|PUNK_ZARA$|RADICAL_DARO$|GILDER_AUTOMATON$|THORNWATCH$|THORNGUARD$|FESTIVAL_SHELLY$|DIRECTOR_|ARCEUS_CHORUS$|TRIO_KEEPER$|MERIDIAN_VOSS$|CHAMPION_|GILDED_)')
NAMED = {('ASHKAAR_OFFICER', 'Ember-Marshal Kael'), ('ASHKAAR_OFFICER', 'Cage-Warden Hesk'), ('ASHKAAR_OFFICER', 'Orrin'),
         ('ISENMAR_OFFICER', 'Flood-Marshal Yrsa')}


def main():
    text = open(os.path.join(ROOT, 'pbs', 'trainers.txt'), encoding='utf-8').read()
    heads = list(re.finditer(r'^\[([A-Z0-9_]+),([^,\]]+)(?:,(\d+))?\]$', text, re.M))
    n = {}
    for i, m in enumerate(heads):
        end = heads[i + 1].start() if i + 1 < len(heads) else len(text)
        n[(m.group(1), m.group(2), int(m.group(3) or 0))] = len(re.findall(r'^Pokemon = ', text[m.start():end], re.M))
    short = [(k, c, n[(k[0], k[1], k[2] - 200)]) for k, c in n.items() if 200 <= k[2] < 300 and (BOSS.match(k[0]) or k[:2] in NAMED)
             and (k[0], k[1], k[2] - 200) in n and c < n[(k[0], k[1], k[2] - 200)]]
    for k, c, s in short: print('SHORT [%s,%s,%d]: %d Pokemon on Casual, %d on Standard' % (k[0], k[1], k[2], c, s))
    print('casual_counts: %d short' % len(short))
    sys.exit(1 if short else 0)


if __name__ == '__main__':
    main()
