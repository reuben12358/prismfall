#!/usr/bin/env python3
"""One law for the length of a spoken line: 95 characters (PF-56; Gemini's ruling, REVIEW 71.5, 2026-12-27). It was 150 in one
document, 105 in another and 95 in a third.

95 was meant to be two rows. It isn't: measured in the engine (2026-12-27), the name is drawn on the first row with the words and a row
holds about 40 characters, so two rows are about 72. The law stays at 95 until that's settled (REVIEW 76).

    python3 -I tools/audit/line_length.py            how many built lines are over, chapter by chapter
    python3 -I tools/audit/line_length.py --check    exit 1 if a line over 95 is not on the old list: it is new, or was edited
    python3 -I tools/audit/line_length.py --write    rewrite the old list (it may only get shorter; the voice passes shorten it)

Reads every P(who, mood, text) and N(name, text) (and the two helpers like them) in mapgen/layouts/story_*.py, where the reboot's speech is written. The
speaker's name isn't counted, nor are \\\\PN (counted as 8, a long name) and the other codes."""
import ast
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OLD = os.path.join(ROOT, 'tools', 'audit', 'line_length_old.txt')
LAW = 95
TEXT_AT = {'P': 2, 'N': 1, 'SAID': 3, 'counted': 3}      # which argument of each helper is what's said


def rendered(text):
    text = text.replace('\\PN', 'X' * 8)
    text = re.sub(r'\\[a-zA-Z]+\[[^\]]*\]|\\[a-zA-Z.|!<>^]', '', text)
    return len(text)


def lines():
    for path in sorted(glob.glob(os.path.join(ROOT, 'mapgen', 'layouts', 'story_*.py'))):
        if re.search(r'story_ch\d', os.path.basename(path)):          # the story before the reboot
            continue
        for node in ast.walk(ast.parse(open(path, encoding='utf-8').read())):
            if not isinstance(node, ast.Call) or not isinstance(node.func, ast.Name) or node.func.id not in TEXT_AT:
                continue
            want = TEXT_AT[node.func.id]
            if len(node.args) > want and isinstance(node.args[want], ast.Constant) and isinstance(node.args[want].value, str):
                yield os.path.basename(path), node.lineno, node.args[want].value


def main(argv):
    said = list(lines())
    over = [(f, n, t) for f, n, t in said if rendered(t) > LAW]
    old = set(open(OLD, encoding='utf-8').read().split('\n')) if os.path.exists(OLD) else set()
    if '--write' in argv:
        now = sorted({t for _f, _n, t in over})
        if old and '--force' not in argv and [t for t in now if t not in old]:
            print('line_length: FAIL: the old list may only get shorter; split the new lines instead')
            return 1
        open(OLD, 'w', encoding='utf-8').write('\n'.join(now) + '\n')
        print('line_length: %d lines on the old list' % len(now))
        return 0
    new = [(f, n, t) for f, n, t in over if t not in old]
    if '--check' in argv:
        for f, n, t in new:
            print('  %s:%d is %d characters: %s' % (f, n, rendered(t), t[:70]))
        print('line_length: %s (%d lines, %d over %d on the old list, %d new)' % ('FAIL' if new else 'ok', len(said), len(over) - len(new), LAW, len(new)))
        return 1 if new else 0
    by = {}
    for f, _n, t in said:
        a = by.setdefault(f, [0, 0, 0])
        a[0] += 1; a[1] += rendered(t) > LAW; a[2] = max(a[2], rendered(t))
    for f, (n, o, m) in by.items():
        if o:
            print('%-44s %4d lines, %3d over %d, longest %d' % (f, n, o, LAW, m))
    print('%d lines, %d over %d' % (len(said), len(over), LAW))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
