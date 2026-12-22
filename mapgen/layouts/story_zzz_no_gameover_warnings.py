"""No warning before a game over (Reuben, 2026-12-19: "we should remove away warnings for game over, its more fun
that way").

Three of the reboot's chapter layers put a WARNING: box in front of a Game Over:

    433 Underveil Gym         "Eight or more Type Plates have reached Crownhaven ... this is an Earned Game Over."
    920 The Rimed Sands       "Pushing blindly straight through both armies ... (Game Over)!"
    491 The Altar Stage       "Accepting Director Orin Vey's Gilded Seat ... (Earned Game Over)!"

This layer takes those boxes out of the built events, wherever they are, and is safe to run again (it runs after the
chapter layers, which write them afresh, until the lines are deleted there: gemini_recommends/REVIEW.md, 2026-12-19).
The Ruin Route's WARNING: at the Veiled Throne (349) went on 2026-12-22: story_zzz_tipping_point.py, which puts the
tipping point in its place.

A game over earned chapters earlier is not a dead save: the game keeps a save per chapter and the Game Over screen
offers "Go back to a chapter" (plugins/Prismfall Core/056_ChapterSaves.rb).

    python3 -I layouts/story_zzz_no_gameover_warnings.py && python3 -I build.py 433 491 920 --no-preview
"""
import glob
import os
import sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL


def is_warning(c):
    return isinstance(c, str) and c.lstrip().startswith('WARNING:') and 'game over' in c.lower()


def strip(cmds):
    """drop the boxes from this command list and everything under it; returns how many"""
    n = 0
    i = 0
    while i < len(cmds):
        c = cmds[i]
        if is_warning(c):
            del cmds[i]; n += 1
            continue
        if isinstance(c, dict):
            for k in ('then', 'else'):
                if isinstance(c.get(k), list): n += strip(c[k])
            for b in c.get('branches') or []:
                if isinstance(b, list): n += strip(b)
        i += 1
    return n


def main():
    touched = []
    for path in sorted(glob.glob(os.path.join(SL.HERE, 'specs', '*.yaml'))):
        text = open(path, encoding='utf-8').read()
        if 'WARNING:' not in text: continue
        chunks = text.split('\n---\n')
        total = 0
        for ci, chunk in enumerate(chunks):
            if 'WARNING:' not in chunk: continue
            doc = yaml.safe_load(chunk)
            if not isinstance(doc, dict): continue
            evs = doc.get('events') or []
            n = 0
            for e in evs:
                for p in e.get('pages') or []: n += strip(p.get('commands') or [])
            if not n: continue
            lines = chunk.split('\n')
            at = max(k for k, l in enumerate(lines) if l.startswith('events:'))
            chunks[ci] = SL._events_chunk(lines, at, evs, ci == len(chunks) - 1)
            total += n
            touched.append(doc.get('id'))
        if total:
            open(path, 'w', encoding='utf-8').write('\n---\n'.join(chunks))
            print('%s: %d warning box(es) removed' % (os.path.basename(path), total))
    print('build:', ' '.join(str(m) for m in sorted(set(touched))) or '(nothing to do)')


if __name__ == '__main__':
    main()
