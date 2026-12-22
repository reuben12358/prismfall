#!/usr/bin/env python3
"""Ruin's other two endings, and the fight in front of the first (Claude, 2026-12-23; design/RUIN_OUTLINE.md, ENDINGS.md).

Reuben, 2026-12-23, asked whether both should go in: "sure, whatever u think is correct".

  * Underveil (420): after the two pairs on the steps, the Dread Plate isn't simply lying there. The step goes to 1, as on the
    road to Orin, and the Drowned Cathedral is where it's decided.
  * The Drowned Cathedral (429): Vex has the Plate, a buyer and a boat. "Get in the boat" is a game over (:GO_RB_THE_BOAT).
    "Give me the Plate" is a fight (FIXER_VEX 6, tools/content/ruin_vex.py; his rule is in Bosses 134). Nyx isn't there.
  * The Altar Stage (491): Orin is down, and before Arceus, Reid gets up and asks you to put them back. Yes is an ending
    (:END_RB_PUT_IT_BACK). No is "Step over him", and he asks only once.

Everything else in those scenes is Gemini's, word for word. Lines here are stand-ins. Run after story_reboot_ch16.py and
story_reboot_ch20.py (it patches those layers' events in the specs; running it again changes nothing).

    python3 -I layouts/story_zzz_ruin_endings.py && python3 -I build.py 420 429 491 --no-preview
"""
import os
import sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import P, N, S, IF, CH, SE, NAMES, page

NAMES.update({'VEX': 'Vex', 'REID': 'Reid', 'TESSA': 'Tessa', 'ORIN': 'Orin'})
RUIN = 'Prismfall::Tallies.ruin?'
BLACK = [{'tone': [-255, -255, -255, 0, 18]}, {'wait': 18}]
FADEIN = [{'tone': [0, 0, 0, 0, 18]}, {'wait': 18}]
TO_THE_CATHEDRAL = 'Narration: East of the steps, the doors of the Drowned Cathedral are already open. There\'s a lamp lit inside.'
VEX_HAS_IT = "You're late. I already got the Dread Plate. You're welcome."
REID_UP = "...Hang on. I'm not done. Well. I am. I can't feel my arm."


def the_boat():
    return [
        N('Narration', "There's a boat tied up inside the cathedral, between the pews. Vex is loading it."),
        P('VEX', 'smug', VEX_HAS_IT),
        N('Vex', "There's a man across the outer sea who'll take the lot. He didn't even ask what they are. He asked how many."),
        P('VEX', 'neutral', "Think about it. No Harlan. No Orin. Nobody who's ever heard of you. You'd never have to explain any of it."),
        N('Vex', "There's room for two. I checked."),
        CH(['Get in the boat.', 'Give me the Plate.'], [
            [SE('Door close'), 'You get in the boat.'] + BLACK + [S('Prismfall.game_over(:GO_RB_THE_BOAT)')],
            [P('VEX', 'deadpan', "...Yeah. I figured. You never did know when you'd won."),
             P('VEX', 'smug', "Then I'm keeping it. Don't take it personally. I'd rob my own mother, and I like her."),
             IF('setBattleRule("field", :NEW_MOON); Prismfall::Bosses::RuinRoute.empty_bag; TrainerBattle.start(:FIXER_VEX, "Vex", 6)', [
                 P('VEX', 'sad', "You want to know something funny? I'm the only one who'd have stayed.")]
                 + BLACK + [{'var': ['RB_CH16_STEP', 2]}, S('$player.heal_party')] + FADEIN + [
                 N('Narration', "The boat goes out with its lamp off. The Dread Plate is still warm where he was holding it.")])],
        ], cancel=1),
    ]


def put_it_back():
    return IF('!pfm?(:rb_ch20_stepped_over)', [
        N('Narration', "There's nobody left between you and the plinth. Then somebody behind you gets up."),
        P('REID', 'sad', REID_UP),
        N('Reid', "I'm not going to fight you. I just want to ask you something, and then you can do whatever you like. You always do."),
        P('REID', 'neutral', "You could put them back."),
        N('Reid', "That's it. That's the whole speech. Nobody's going to clap, and it won't fix any of it. You could just put them back."),
        CH(['Put them back.', 'Step over him.'], [
            [S('pfm_set(:rb_ending_put_back)'),
             N('Narration', "You take them out one at a time and let go of them. There are seventeen. It takes most of an hour."),
             N('Narration', "Nobody helps. Nobody stops you, either."),
             P('ORIN', 'neutral', "...You could have done that in Lucent."),
             P('REID', 'sad', "Don't. Just let them finish.")]
            + BLACK + [S('pfm_card(:PF_RB_ENDING_PUT_BACK, "PUT IT BACK")')] + FADEIN + [
             N('Narration', "The tides came back first. Then the snow stopped in the places it was never supposed to be."),
             N('Narration', "Harlan went from town to town with a list of who'd been hurt. He didn't ask you to come."),
             P('TESSA', 'neutral', "I wrote it all down. What you did, and then this. I'm not leaving out either one."),
             N('Narration', "The ferry to Ferrow's Landing takes all night. Nobody on it sits next to you."),
             N('Narration', "There's one person on the pier."),
             P('REID', 'neutral', "I'm not here to say it's okay. It isn't."),
             N('Reid', "...You've got bags. I can carry a bag."),
             {'var': ['RB_CH20_STEP', 1]}],
            [P('REID', 'sad', "...Okay."), S('pfm_set(:rb_ch20_stepped_over)')],
        ], cancel=1),
    ])


def walk(cmds, fix):
    """`fix(list)` on every command list of the event, inside out"""
    out = []
    for c in cmds:
        if isinstance(c, dict):
            c = dict(c)
            for k in ('then', 'else'):
                if isinstance(c.get(k), list): c[k] = walk(c[k], fix)
            if 'choices' in c: c['branches'] = [walk(b, fix) for b in c['branches']]
        out.append(c)
    return fix(out)


def steps(cmds):
    """420: the Plate that was simply lying there -> the way to the cathedral, step 1"""
    for i, c in enumerate(cmds):
        if isinstance(c, str) and 'you lift the Dread Plate straight from its sunken cradle' in c and cmds[i + 1] == {'var': ['RB_CH16_STEP', 2]}:
            return cmds[:i] + [TO_THE_CATHEDRAL, {'var': ['RB_CH16_STEP', 1]}] + cmds[i + 2:]
    return cmds


def cathedral(cmds):
    """429: on Ruin, the boat; else the scene as it was"""
    if len(cmds) == 1 and isinstance(cmds[0], dict) and cmds[0].get('if') == '$game_variables[165] == 1 && !' + RUIN:
        return cmds + [IF('$game_variables[165] == 1 && ' + RUIN, the_boat())]
    if len(cmds) == 2 and VEX_HAS_IT in str(cmds): return [cmds[0], IF('$game_variables[165] == 1 && ' + RUIN, the_boat())]
    return cmds


def altar(cmds):
    """491: Reid, between Orin and Arceus. The Arceus half runs only if nothing was put back"""
    for i, c in enumerate(cmds):
        if isinstance(c, dict) and c.get('if') == 'pfm?(:rb_ch20_ruin_f3)':
            then = c['then']
            if REID_UP in str(then[0]): then = then[1]['then']
            return cmds[:i] + [dict(c, then=[put_it_back(), IF('!pfm?(:rb_ending_put_back)', then)])] + cmds[i + 1:]
    return cmds


def patch(spec, mid, fix, only=lambda name: True, extra=None):
    path = os.path.join(SL.HERE, 'specs', spec)
    doc = next(d for d in yaml.safe_load_all(open(path, encoding='utf-8')) if d and d.get('id') == mid)
    tags = {}
    n = 0
    for e in doc['events']:
        if not str(e.get('name', '')).startswith('RB ') or not only(e['name']): continue
        new = dict(e, pages=[dict(p, commands=walk(p.get('commands') or [], fix)) for p in e['pages']])
        if extra: new = extra(new)
        if new != e:
            tags.setdefault(e.get('story'), {})[e['name']] = new
            n += 1
    for tag, changed in tags.items():          # storylayer drops a layer's events it isn't handed: hand it the others as they are
        SL.patch(spec, mid, [changed.get(e['name'], e) for e in doc['events'] if e.get('story') == tag], tag=tag)
    return n


def no_nyx(e):
    """429's Nyx is on the other road: a first page looks once, and on Ruin she isn't here"""
    if e['name'] != 'RB Nyx (Cathedral)' or len(e['pages']) != 3: return e
    blank, nyx, gone = e['pages']
    at1, at2 = nyx['cond'], gone['cond']
    return dict(e, pages=[blank, page([IF(RUIN, [{'selfswitch': ['D', True]}], [{'selfswitch': ['A', True]}])], cond=at1, trigger='parallel', through=True),
                          dict(nyx, cond=dict(at1, self='A')), gone])


def main():
    a = patch('420_underveil.yaml', 420, steps)
    b = patch('429_drowned_cathedral.yaml', 429, cathedral, only=lambda n: n != 'RB Nyx (Cathedral)')
    c = patch('429_drowned_cathedral.yaml', 429, lambda x: x, only=lambda n: n == 'RB Nyx (Cathedral)', extra=no_nyx)
    d = patch('491_temple_arena_altar_stage.yaml', 491, altar, only=lambda n: n == 'RB Crucible finale (Altar Stage)')
    print('story_zzz_ruin_endings: events changed: 420 %d, 429 %d + %d, 491 %d' % (a, b, c, d))


if __name__ == '__main__':
    main()
