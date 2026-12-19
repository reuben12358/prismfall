"""The eighth Plate is never a surprise (Claude, 2026-12-19).

The reboot ends in a Game Over at the end of Act IV (Underveil, after Gym 16) when Orin holds eight Plates
(Prismfall::Tallies.ignition?, PROPOSAL.md section 12). Five are his whatever you do, the Toxic Plate goes unless the
third road was found at Mirefen, and four more hang on a choice each. So a save that turned the Tide Stone in and
missed the third road is one pick from the Game Over at Reid's Bridge, at the siege of Verdance and in the Ice Vault,
and until now nothing said so: the Game Over arrived six to eight chapters after the pick, on a save that could no
longer avoid it. The design always had a WARNING here (052's warn_plate?); no choice ever called it.

This layer puts the WARNING box in front of the three choice menus, shown only when that choice's Plate would be the
eighth (Prismfall::Tallies.plate_risk?(key)):

    635 The Ironway Ore-Bridge       :ch8_reids_bridge    the Fist Plate
    280 Verdance                     :ch9_siege           the Meadow Plate
    308 Whalebone Keep - Ice Vault   :ch10_mila_split     the Icicle Plate

The Tide Stone (Ch1) and Mirefen (Ch6) can never be the eighth, so they get none. The three lines are PLACEHOLDERS
of mine and stand in until Gemini writes them (gemini_recommends/REVIEW.md, 2026-12-19).

The events stay their own layer's: this one only inserts the box before the menu, in place, and is safe to run again
(tools/rerun_story_layers.sh runs it after the chapter layers, which write the events afresh).

    python3 -I layouts/story_zzz_plate_warnings.py && python3 -I build.py 280 308 635 --no-preview
"""
import json
import os
import sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL

LEAD = "WARNING: Seven Plates have reached Crownhaven. Eight are enough to light the Jewel. "
SITES = {
    635: ('ch8_reids_bridge', LEAD + "If Ilana crosses with the Fist Plate's codes, that is the eighth. It cannot be undone later."),
    280: ('ch9_siege', LEAD + "If the Rootdeep Vault falls, the Meadow Plate is the eighth. It cannot be undone later."),
    308: ('ch10_mila_split', LEAD + "If Solis is left alone in the Vault, the Icicle Plate is the eighth. It cannot be undone later."),
}


def risk(key):
    return 'Prismfall::Tallies.plate_risk?(:%s)' % key


def insert(cmds, key, line):
    """the WARNING in front of every menu under `cmds` that makes this choice; returns how many it stands before"""
    n = 0
    i = 0
    while i < len(cmds):
        c = cmds[i]
        if isinstance(c, dict):
            if 'choices' in c and ('pf_choose(:%s,' % key) in json.dumps(c):
                box = {'if': risk(key), 'then': [line]}
                before = cmds[i - 1] if i else None
                if isinstance(before, dict) and before.get('if') == risk(key):
                    cmds[i - 1] = box
                else:
                    cmds.insert(i, box); i += 1
                n += 1
            else:
                for k in ('then', 'else'):
                    if isinstance(c.get(k), list): n += insert(c[k], key, line)
                for b in c.get('branches') or []:
                    if isinstance(b, list): n += insert(b, key, line)
        i += 1
    return n


def spec_of(mid):
    import glob
    for f in sorted(glob.glob(os.path.join(SL.HERE, 'specs', '%03d_*.yaml' % mid))):
        return f
    raise SystemExit('plate_warnings: no spec for map %d' % mid)


def main():
    for mid, (key, line) in SITES.items():
        path = spec_of(mid)
        chunks = open(path, encoding='utf-8').read().split('\n---\n')
        done = 0
        for ci, chunk in enumerate(chunks):
            doc = yaml.safe_load(chunk)
            if not doc or doc.get('id') != mid: continue
            evs = doc.get('events') or []
            for e in evs:
                for p in e.get('pages') or []:
                    done += insert(p.get('commands') or [], key, line)
            lines = chunk.split('\n')
            at = max(n for n, l in enumerate(lines) if l.startswith('events:'))
            chunks[ci] = SL._events_chunk(lines, at, evs, ci == len(chunks) - 1)
        if not done: raise SystemExit('plate_warnings: map %d has no menu for :%s' % (mid, key))
        open(path, 'w', encoding='utf-8').write('\n---\n'.join(chunks))
        print('%d: WARNING before %d menu(s) of :%s' % (mid, done, key))
    print('build:', ' '.join(str(m) for m in sorted(SITES)))


if __name__ == '__main__':
    main()
