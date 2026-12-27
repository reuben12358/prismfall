#!/usr/bin/env python3
"""A menu that tells you to press [Q] has to be listening for Q. (Claude, 2026-12-27: every "[Z] Open" in the PrismNav, the quest log and the
trainer card named a key that did nothing, because Z is ACTION and those menus listen for USE.)

    python3 -I tools/audit/key_hints.py        every hint like [C], [Q / D] or "Press X to" in a plugin's own text, against the keys that file listens for

The keys are the engine's own (mkxp-z src/input/keybindings.cpp, RGSS1; Essentials 008_Input.rb)."""
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
KEYS = {'C': 'USE', 'Enter': 'USE', 'Space': 'USE', 'X': 'BACK', 'Esc': 'BACK', 'Z': 'ACTION', 'Shift': 'ACTION', 'Q': 'AUX1', 'W': 'AUX2', 'D': 'SPECIAL', 'A': 'JUMPUP', 'S': 'JUMPDOWN'}
# said in one file and listened for in another: (file, key) -> the file that listens
ELSEWHERE = {('094_PrismNav.rb', 'W'): 'the speed-up, on every screen'}
HINT = re.compile(r'\[((?:[A-Z]|Enter|Esc|Space|Shift|Arrows|Left|Right|Up|Down)(?: / (?:[A-Z]|Enter|Esc|Space|Shift|Arrows|Left|Right|Up|Down))*)\](?!\+|\*|\?|\{)|Press ([A-Z]) to')


def main():
    bad, n = [], 0
    for path in sorted(glob.glob(os.path.join(ROOT, 'plugins', 'Prismfall*', '*.rb'))):
        text = open(path, encoding='utf-8').read()
        listens = set(re.findall(r'Input::([A-Z0-9]+)', text))
        for no, line in enumerate(text.split('\n'), 1):
            if line.strip().startswith('#') or '_INTL(' not in line: continue
            for m in HINT.finditer(line):
                for key in (m.group(1) or m.group(2)).split(' / '):
                    want = KEYS.get(key)
                    if not want: continue
                    n += 1
                    if want not in listens and (os.path.basename(path), key) not in ELSEWHERE:
                        bad.append('%s:%d says [%s], and nothing in it listens for %s: %s' % (os.path.relpath(path, ROOT), no, key, want, line.strip()[:90]))
    for b in bad: print('key_hints: FAIL:', b)
    print('key_hints: %s (%d hints read)' % ('%d wrong' % len(bad) if bad else 'ok', n))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
