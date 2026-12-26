#!/usr/bin/env python3
"""The Plate ledger (Core 052) over every combination of the Act I-III choices: who gets the Ch16 game over?

    python3 -I tools/audit/plate_ledger.py

Combinations, not real players: nobody knows yet how often each is picked. The rule before 2026-12-23 is kept beside the
one the game uses, to show what changed. tools/harness/run_who_you_become.rb checks Core 052 against the same rule."""
import collections
import itertools

SIDES = dict(stone=['turned_in', 'deal'], lumen=['hold', 'rush'], mire=['strike', 'convoy', 'third'],
             bridge=['turn_in', 'cover', 'let_cross'], siege=['gates', 'vault', 'juno'], throne=['harlan', 'plate', 'zygarde'])


def histories():
    keys = list(SIDES)
    for vs in itertools.product(*SIDES.values()):
        h = dict(zip(keys, vs))
        for f in (['reid', 'stop'] if h['bridge'] == 'cover' else ['save', 'stop']): yield dict(h, frost=f)       # Reid has one sled-pack (2026-12-27)


def lost(h):
    return (4 + (h['throne'] != 'plate') + (h['stone'] == 'turned_in') + (h['bridge'] == 'let_cross') + (h['siege'] == 'gates')
            + (h['frost'] in ('save', 'reid')) + (h['mire'] != 'third'))


def nobody_comes(h): return h['mire'] == 'convoy' and h['siege'] == 'vault' and h['frost'] == 'stop'
def now(h): return nobody_comes(h) and lost(h) >= 7
def before(h): return lost(h) + (h['throne'] == 'plate') >= 8


def main():
    rows = list(histories())
    for name, over in (('before', before), ('now', now)):
        by = collections.Counter(); all_ = collections.Counter()
        for h in rows:
            k = (h['lumen'] == 'hold') + (h['siege'] == 'gates') + (h['frost'] in ('save', 'reid'))
            all_[k] += 1; by[k] += over(h)
        print('%-6s game over in %4.1f%% of %d combinations;' % (name, 100 * sum(by.values()) / len(rows), len(rows)),
              'by how many times out of 3 you chose people:', ', '.join('%d: %.0f%%' % (k, 100 * by[k] / all_[k]) for k in range(4)))
    kind = dict(stone='deal', lumen='hold', mire='strike', bridge='turn_in', siege='gates', throne='harlan', frost='save')
    yes = dict(stone='turned_in', lumen='rush', mire='convoy', bridge='turn_in', siege='vault', throne='harlan', frost='stop')
    for who, h in (('kind to everyone, honest on the bridge', kind), ('gives Crownhaven whatever it asks for', yes)):
        print('%s: %d lost; before: %s, now: %s' % (who, lost(h), *('game over' if f(h) else 'carries on' for f in (before, now))))


if __name__ == '__main__':
    main()
