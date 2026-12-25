#!/usr/bin/env python3
"""banned_words.py - "Meridian" in text a player reads, in the plugins (Claude, 2026-12-26).

Reuben, 2026-12-25 (REVIEW 52): the word is gone from everything player-facing; the company is "the Directorate".
tools/harness/run_new_story_text.rb holds the maps and the quest text. This holds the rest of the plugin strings
(game-over epitaphs, finale lines, gauntlet labels, cutscene lines, objectives, field descriptions).

Not text: symbols and their codes (:MERIDIAN_AGENT, "MERIDIAN+2"), the names of music files ("Battle - Meridian"),
and the names of map events, which are what layers find an event by (ALLOWED below).

    python3 -I tools/audit/banned_words.py        exit 1 when a string says it
"""
import glob, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WORD = re.compile(r'(?<![:_A-Za-z])(?:Meridian|MERIDIAN)(?![_+\-A-Za-z])')
ALLOWED = {'Meridian Surveyor', 'Meridian Linesman', 'Meridian Guard (night)', 'Meridian Security', 'Meridian surveyor',
           'To the Meridian Mainline #{y}', 'Meridian Envoy', 'Meridian Foreman', 'Meridian Remediation Sign'}   # event names
MUSIC = re.compile(r'(?:Battle|Theme|War) - [^"]*')


def main():
    bad = []
    for f in sorted(glob.glob(os.path.join(ROOT, 'plugins', '*', '*.rb'))):
        for n, line in enumerate(open(f, encoding='utf-8'), 1):
            if line.lstrip().startswith('#'): continue
            code = line.split(' # ')[0] if '"' not in line.split(' # ')[-1] else line
            for s in re.findall(r'"((?:[^"\\]|\\.)*)"', code):
                if s in ALLOWED or MUSIC.fullmatch(s): continue
                if re.fullmatch(r'[A-Z_]+[+\-]\d+(?: [A-Z_]+[+\-]\d+)*', s): continue      # effect codes
                if WORD.search(s): bad.append('%s:%d: %s' % (os.path.relpath(f, ROOT), n, s[:110]))
    for b in bad: print(b)
    print('banned_words: %d plugin string(s) say "Meridian"' % len(bad))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
