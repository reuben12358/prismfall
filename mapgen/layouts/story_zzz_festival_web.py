#!/usr/bin/env python3
"""The Festival's four rounds are drawn by the web (Claude, 2026-12-23; plugins/Prismfall Core/082-084, design/FESTIVAL_WEB.md).

Reuben, 2026-12-23: "i want all choices to play a part in the decision of which people we fight for our rounds"; "no i dont like
harlan as a default champion, he can be the champion but him being a default final boss isnt something i like"; "I need an entire
complicated web system for this selection". On the Altar Stage (491), each round of story_reboot_ch19.py is now one call: who it
is and what they say are the plugin's, where Gemini's lines are kept. The healing, the walk back to the arena's mouth, Harlan
crowning you and the floor splitting are as they were. Harlan's own line on the dais (491) and on his bench the night before (495)
say whether he's playing. Run after story_reboot_ch19.py; running it again changes nothing.

    python3 -I layouts/story_zzz_festival_web.py && python3 -I build.py 491 495 --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from story_reboot_ch1 import P, N, S, IF, NAMES
from story_zzz_ruin_endings import BLACK, FADEIN, patch

NAMES.update({'HARLAN': 'Champion Harlan'})
PLAYS = 'Prismfall::FestivalWeb.favourite == :HARLAN'
SITS_OUT = "I'm not playing, \\PN. Zygarde never got right after Lucent, and twelve years is a long time to keep a chair warm. Whoever wins this can have it."
PLAYS_ON = "I asked to play from the first round, like anybody. If I'm going to hand this to you, I want to be sure. I'm not sure yet."
EVE_OUT = "I'm not playing tomorrow. I'll just be the old man holding the crown. It's the best seat in the house."
EVE_IN = "I've put my name in the draw. First time in twelve years. You've been guarding the same thing I have, and I need to know something about you."


def next_round(n):
    return [S('$player.heal_party'), {'var': ['RB_CH19_STEP', n]}] + BLACK + [{'transfer': {'map': 491, 'x': 12, 'y': 17, 'dir': 'up'}}] + FADEIN


def rounds(cmds):
    out = []
    for c in cmds:
        if isinstance(c, dict) and isinstance(c.get('if'), str):
            for n in (1, 2, 3):
                if c['if'] == '$game_variables[168] == %d' % n: c = dict(c, then=[IF('Prismfall::FestivalWeb.round(%d)' % n, next_round(n + 1))])
            if c['if'] == '$game_variables[168] == 4':
                fight = c['then'][-1]                       # everything after the win is his: the crowning, and the floor
                c = dict(c, then=[dict(fight, **{'if': 'Prismfall::FestivalWeb.round(4)'})])
        out.append(c)
    return out


def dais(cmds):
    if len(cmds) == 1 and isinstance(cmds[0], str) and 'waiting at the end of the bracket' in cmds[0]:
        return [IF(PLAYS, [P('HARLAN', 'serious', PLAYS_ON)], [P('HARLAN', 'neutral', SITS_OUT)])]
    return cmds


def eve(cmds):
    for i, c in enumerate(cmds):
        if isinstance(c, str) and 'Whatever happens when that bell rings tomorrow' in c and EVE_OUT not in str(cmds):
            return cmds[:i] + [IF(PLAYS, [P('HARLAN', 'neutral', EVE_IN)], [P('HARLAN', 'happy', EVE_OUT)])] + cmds[i:]
    return cmds


def main():
    a = patch('491_temple_arena_altar_stage.yaml', 491, rounds, only=lambda name: name.startswith('RB Festival ring'))
    b = patch('491_temple_arena_altar_stage.yaml', 491, dais, only=lambda name: name == 'RB Harlan (Festival dais)')
    import glob
    spec = os.path.basename(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'specs', '495_*.yaml'))[0])
    c = patch(spec, 495, eve, only=lambda name: name == 'RB Harlan (Processional Plaza)')
    print('story_zzz_festival_web: events changed: 491 %d + %d, 495 %d' % (a, b, c))


if __name__ == '__main__':
    main()
