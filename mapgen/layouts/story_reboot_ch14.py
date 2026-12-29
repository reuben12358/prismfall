"""Story reboot, Chapter 14 "The Quiet Vigil": story/63_REBOOT_SCRIPT_CH14.md on the maps.

Every event here is named "RB ..." and only exists on a save with S195 REBOOT_ACT1 on (plugins/Prismfall Core/
053_StoryReboot.rb). No narration boxes (Claude, 2026-12-23): the script's bracketed lines happen on the map, or somebody
says them. The helpers for that are Chapter 13's.

Steps (V163 RB_CH14_STEP, Cap 78, Ysolde Gym 14):
  0 Lantern Hospice (384): Ysolde's hospice (Canon). Ruin: the hospice door on Gravenmoor (380) is barred
    and Ysolde turns you away on the step                                                             -> 1
  1 Gravenmoor Gym 14 (394, Ysolde): badge hook in 053_StoryReboot.rb                                 -> 2
  2 Giratina's Reverse Depths (806): StageTableau "pf_stage_ch14_giratina" -> Canon: the rift's question
    (flavour only) / Ruin: Giratina by force -> Giratina boss (:GIRATINA_DEPTHS) -> Ruin: RIVAL_JUNO 7   -> 3 (V102 = 15)

Side content:
  - Travelling Octave #6 (Glaceon Specialist, Gravenmoor 380) -> Gift Eevee + every banked stone
    (Prismfall::Reboot.octave_payoff!).

    python3 -I layouts/story_reboot_ch14.py && python3 -I build.py 380 384 806 --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import P, N, S, IF, CH, MV, SE, HIDE, BACK, page, ev, strips, NAMES
from story_reboot_ch13 import SHAKE, FLASH, SHOW, GONE, BUBBLE, TURN, WALK, FADE, BACK_IN, extra      # the stage business

TAG = 'reboot_ch14'
STEP = 'RB_CH14_STEP'
NAMES.update({'YSOLDE': 'Ysolde', 'JUNO': 'Juno', 'TESSA': 'Tessa'})
RUIN = 'Prismfall::Tallies.ruin?'


def SETV(n): return {'var': [STEP, n]}
def AT(n): return {'var': [STEP, n]}            # page condition: RB_CH14_STEP >= n
CH14 = {'var': ['STORY_CHAPTER', 14]}


# ---- 384: Lantern Hospice: Ysolde's ward (Scene 14.1, Canon) ----------------------------------------------------------
# Ghost and Ice Pokemon lie on the benches; the Snorunt by the east window shivers until Ysolde has seen to it. A Lampent
# keeps the rounds. Tessa stands dripping by the door, and is off again before the Warden has finished her sentence.
YS, TE, SNORUNT = 'RB Ysolde (Hospice)', 'RB Tessa (Hospice)', 'RB Snorunt (Hospice)'


def hospice():
    tessa_warm = [
        SE('Anim/Water2'), MV(TE, [{'jump': [0, 0]}]), {'wait': 6}, TURN('player', 'left'),
        MV(TE, ['turn_right', 'right', 'up', 'right']),
        P('TESSA', 'neutral', "Glad you made it through the fog, \\PN. Half the trail-markers out on Downflame Road vanished overnight."),
        P('TESSA', 'serious', "I followed Orin's survey flags all the way to the Barrow steps—and found out his teams won't go near the arch."),
        N('Tessa', "Whatever sleeps beneath Gravenmoor actually scares the Directorate. Which tells me we're in the right place."),
        P('TESSA', 'happy', "Win Ysolde's badge and steady your squad. I'll keep an eye on the moor road till you're back."),
        MV(TE, ['through_on', {'speed': 4}, 'down 3', {'opacity': 0}]), SE('Door exit'), {'wait': 10},
    ]
    tessa_cool = [
        SE('Anim/Water2'), MV(TE, [{'jump': [0, 0]}]), {'wait': 6}, TURN('player', 'left'), {'wait': 16},
        TURN(TE, 'right'),
        P('TESSA', 'serious', "Don't look surprised, \\PN. We don't have to walk together to chase the same ghosts through this fog."),
        N('Tessa', "Directorate scouts turned back from the Barrow steps an hour ago. Whatever's down there rattled them badly."),
        P('TESSA', 'neutral', "Earn Ysolde's badge and see for yourself. Just don't expect me to cover your flank on the way out."),
        MV(TE, ['through_on', 'down', 'right 2', 'down', {'opacity': 0}]), SE('Door exit'), {'wait': 10},
    ]
    scene = [IF('$game_variables[163] == 0', [
        MV('player', ['up 2']), {'wait': 14},
        SE('Bell'), {'wait': 12}, MV(SNORUNT, ['step_anime_off']), {'wait': 16}, SE('Cries/SNORUNT'), {'wait': 10},
        MV(YS, ['turn_down', 'wait 4', 'down 3', 'face_player']),
        P('YSOLDE', 'neutral', "Step softly, \\PN. Leave the iron clamor of Cragholm on the threshold."),
        IF('pfm?(:rb_anom_2)', [N('Ysolde', "The kettle is on. I did say it would be.")]),                       # you met her by the water in Ebbmouth (story_zzz_sightings.py)
        N('Ysolde', "Every tremor from Lake Rime and Darkglass rings through Antumbra like a cracked bell."),
        P('YSOLDE', 'sad', "Crownhaven speaks of the seventeen Plates like weapons, or fuel, or crowns."),
        TURN(YS, 'up'),
        N('Ysolde', "Here, we sit in the dark beside the creatures who feel each seam tear open."),
        {'wait': 6}, TURN(YS, 'left'),
        P('YSOLDE', 'neutral', "Another traveller wandered in out of the moor mist an hour ago—stubborn boots, ink-stained sleeves."),
        IF('pfm?(:rb_tessa_split)', tessa_cool, tessa_warm),
        TURN(YS, 'face_player', wait=False), TURN('player', 'right'),
        P('YSOLDE', 'happy', "The living always hurry so loudly through fog. Meet me inside the Hollow Cathedral when your lantern is steady."),
        N('Ysolde', "Let the quiet test whether you carry anger, \\PN—or care."),
        SETV(1),
    ])]
    # The first thing she says once the talk of anger and care is over is about biscuits (PF-77 section 8; Gemini's words)
    SHUPPET = 'RB Shuppet (Hospice)'
    later = [IF('!pfm?(:rb_ch14_biscuits)', [
        S('pfm_set(:rb_ch14_biscuits)'),
        P('YSOLDE', 'happy', "Mind your pockets by the kettle. That Shuppet stole three ginger biscuits off Corvin's coat."),
        SE('Cries/SHUPPET'), MV(SHUPPET, [{'jump': [0, 0]}, 'turn_right', 'wait 4', 'turn_down']), {'wait': 8},
        P('YSOLDE', 'neutral', "He blamed the ghosts. Honestly, I didn't have the heart to tell him it was just greedy."),
    ], [P('YSOLDE', 'neutral', "The Hollow Cathedral waits north of the plaza, \\PN. Listen to the bells before you knock.")])]
    return [
        ev(YS, (14, 8),
           page([]),
           page(scene, 'YSOLDE', 'up', cond=CH14, trigger='autorun'),
           page(later, 'YSOLDE', 'down', cond=AT(1)),
           page(HIDE, cond=AT(2))),
        extra(TE[3:], (9, 13), 'TESSA', 'left', CH14, AT(1), hidden=False, through=False),
        patient(SNORUNT, (14, 7), 'SNORUNT', 'down', trembling=True),
        patient(SHUPPET, (5, 7), 'SHUPPET', 'down'),
        patient('RB Cubchoo (Hospice)', (5, 10), 'CUBCHOO', 'right'),
        patient('RB Phantump (Hospice)', (8, 6), 'PHANTUMP', 'up'),
        ev('RB Lampent (Hospice)', (9, 11), page([]),
           {'commands': [], 'trigger': 'action', 'move': 'custom', 'speed': 1, 'freq': 3, 'through': True, 'step_anime': True, 'cond': CH14,
            'graphic': {'sprite': 'Followers/LAMPENT', 'dir': 'left'},
            'route': ['left 2', 'wait 40', 'up 2', 'wait 30', 'right 2', 'wait 40', 'down 2', 'wait 30']},
           page(HIDE, cond=AT(3))),
    ]


def patient(name, at, species, d, trembling=False):
    cry = [SE('Cries/' + species), MV('self', ['turn_down'])]
    return ev(name, at, page([]), page(cry, 'Followers/' + species, d, cond=CH14, step=trembling),
              page(cry, 'Followers/' + species, d, cond=AT(1)), page(HIDE, cond=AT(3)))


# ---- 380: Gravenmoor: the barred hospice door (Ruin) & Travelling Octave #6 -------------------------------------------
YS_STEP = 'RB Ysolde (Hospice step)'


def gravenmoor():
    barred = [IF(RUIN, [
        IF('$game_variables[163] == 0', [
            SE('Door close'), {'wait': 8}, SE('Switch'), {'tone': [-62, -64, -36, 60, 16]},      # the lamps go down, one house deep
            MV('Hospice Duskull', ['face_player', 'wait 6', 'backward'], wait=False), {'wait': 24},
            MV(YS_STEP, ['down']), SHOW(YS_STEP), {'wait': 8},                                   # out of the dark behind it
            P('YSOLDE', 'angry', "Every paper lamp inside dimmed the moment your shadow crossed the flagstones, \\PN."),
            N('Ysolde', "My patients curl under their cots when stolen Plates rattle on your belt."),
            P('YSOLDE', 'serious', "This roof shelters the bruised—not the hand that bruises them. My hospice is closed to you."),
            P('YSOLDE', 'angry', "If you want Badge Fourteen, come to the Hollow Cathedral. Take your match and leave Gravenmoor to its dead."),
            GONE(YS_STEP), SE('Door close'), {'wait': 6}, SE('Switch'), {'tone': [0, 0, 0, 0, 30]},
            SETV(1),
        ], [SE('Anim/Knock'), {'wait': 20},
            N('Lantern-Sister', "We're not open to you. Please don't knock. They can hear it's you.")]),
        BACK,
    ])]
    octave = [IF('pfm?(:rb_octave6_done)',
                 [N('Octave Singer (Frost)', "Six voices sung in harmony, and six stones paid in full!"),
                  N('Octave Singer (Frost)', "Raise that Eevee boldly, \\PN—the final two Octaves wait in Underveil and the Gloamwood.")],
                 [N('Octave Singer (Frost)', "Meadow, marsh, cinder, tide, gale... five chords carried across Velmora to this frosty stone."),
                  N('Octave Singer (Frost)', "Snow on a graveyard sings the clearest note of all. Can your team keep time with my Glaceon?"),
                  CH(['Accept the Frost test.', 'Not yet.'],
                     [[IF('Prismfall::Reboot.wild_pair([[:GLACEON, 77, 0]], :SNOWY_MOUNTAIN)',
                          [SE('Item get'),
                           N('Octave Singer (Frost)', "Magnificent! A flawless frost-tempo—even the moor-fog hushed to hear that cadence!"),
                           N('Octave Singer (Frost)', "The Travelling Octave's sixth voice keeps its oldest promise. Hold out your hands, \\PN—"),
                           N('Octave Singer (Frost)', "This Eevee has waited across six kingdoms for a trainer who truly listens!"),
                           S('Prismfall::Reboot.octave_payoff!'),
                           N('Octave Singer (Frost)', "And every single Evolution Stone our singers banked along your journey pours into your pack at once!"),
                           N('Octave Singer (Frost)', "Give it a stone, walk it under moonlight, or let it choose its own sky. You earned every note!"),
                           S('pfm_set(:rb_octave6_done)')],
                          [N('Octave Singer (Frost)', "The frost outlasted your rhythm. Warm your hands by a lantern and try again.")])],
                      [N('Octave Singer (Frost)', "No rush. The snow holds its note until you're ready.")]], cancel=1)])]
    return [
        ev('RB Hospice door (barred)', (65, 37),
           page([], through=True),
           page(barred, cond=CH14, trigger='touch', through=True)),
        extra(YS_STEP[3:], (65, 35), 'YSOLDE', 'down', CH14, AT(1)),
        ev('RB Octave #6 (Frost)', (31, 34), page([]), page(octave, 'trainer_OCTAVE_SINGER', 'down', cond=CH14)),
    ]


# ---- 806: Giratina's Reverse Depths: the Mirror Trial (Scene 14.2) ----------------------------------------------------
# You climb the stair and somebody comes down from the altar to meet you, step for step: your reflection. The Spooky Plate
# hangs over the altar at (27,8), Giratina comes out of the rift at (27,10). On the Ruin Route your reflection shakes its
# head at you, and you go through it.
SPOOKY, GIR, MIRROR = 'RB Spooky Plate (Depths)', 'RB Giratina (Depths)', 'RB Reflection (Depths)'
RIPPLES = ['RB Rift ripple %d (Depths)' % i for i in (1, 2, 3, 4)]
STONES = ['RB Drifting stone %d (Depths)' % i for i in (1, 2, 3, 4)]
JUNO, TSAR = 'RB Juno (Depths)', 'RB Tsareena (Depths)'


def reverse_depths():
    done = [SETV(3), {'var': ['STORY_CHAPTER', 15]}]
    still = {'tone': [-104, -110, -34, 80, 50]}
    # the sound goes, the stones leave the floor, and the two of you walk up to each other
    tilt = [still] + [MV(n, [{'speed': 1}, 'dir_fix_on', {'opacity': 90}, 'up', {'opacity': 255}, 'up'], wait=False) for n in STONES] + [
        S('pbScrollMapTo(27, 12, 3)'), {'wait': 24}, MV(MIRROR, [{'opacity': 70}, 'wait 3', {'opacity': 150}, 'wait 3', {'opacity': 230}]),
    ] + WALK(27, 17, 'up') + [MV(MIRROR, ['down 3'], wait=False), MV('player', ['up 3']), {'waitmove': True}, {'wait': 12}]
    parts = [SHOW(r, wait=False, slow=3) for r in RIPPLES] + [SE('Anim/Water3'), {'waitmove': True}, {'wait': 10}]
    closes = [MV(r, ['turn_up'], wait=False) for r in RIPPLES] + [{'waitmove': True}] + [GONE(r, wait=False, slow=3) for r in RIPPLES] + [{'waitmove': True}]
    canon = tilt + [
        TURN(MIRROR, 'left', wait=False), TURN('player', 'left'), {'wait': 12}, TURN(MIRROR, 'right', wait=False), TURN('player', 'right'), {'wait': 12},
        TURN('player', 'up'), {'wait': 20}, TURN(MIRROR, 'down'), {'wait': 14},   # it is a moment late
    ] + parts + [
        SE('Cries/GIRATINA'),
        S('Prismfall::StageTableau.show("pf_stage_ch14_giratina", 2.6)'),
        MV(GIR, [{'opacity': 255}]),
        S('Prismfall::StageTableau.hide'), {'wait': 14},
        N('Echo of the Rift', "No Directorate drums follow you here. No cheering crowd. Only the mirror between what broke and what remains."),
        MV(MIRROR, ['down']), {'wait': 6},
        N('Echo of the Rift', "Do you carry fourteen Badges to mend Velmora—or only to break the man who would cage it?"),
        CH(["For Velmora—even if the miracles fade gently.", "For every friend and town caught between the Plates."],
           [[S('pfm_set(:rb_ch14_rift_velmora)'),
             MV(MIRROR, [{'opacity': 170}, 'wait 8', {'opacity': 110}]),
             N('Echo of the Rift', "Then walk without fear of a quieter world. Even fading light still warms the hands that hold it.")],
            [S('pfm_set(:rb_ch14_rift_friends)'),
             MV(MIRROR, ['turn_left', 'wait 8', 'turn_right', 'wait 8', 'turn_down']),
             N('Echo of the Rift', "Then remember every name you swore to shelter—for a mirror remembers what a crown forgets.")]], cancel=0),
        MV(MIRROR, [{'opacity': 50}, 'wait 4', {'opacity': 0}]), {'wait': 10},
        {'tone': [-150, -154, -88, 120, 40]}, MV(GIR, [{'speed': 1}, 'down']), SHAKE(1, 3, 50), {'wait': 10},
        MV('player', ['backward']), {'wait': 24},                                 # nothing makes a sound. It leans on you
        IF('Prismfall::Bosses.wild_battle(:GIRATINA_DEPTHS)', [
            {'wait': 10}] + [MV(n, [{'speed': 2}, 'dir_fix_on', 'down 2', 'dir_fix_off'], wait=False) for n in STONES] + [
            {'tone': [0, 0, 0, 0, 60]}, {'waitmove': True}, SE('Anim/rock1'), {'wait': 24},
            MV(GIR, [{'speed': 1}, 'down', 'wait 16', 'dir_fix_on', 'up', 'dir_fix_off']), {'wait': 16},      # one bow
            MV(GIR, ['turn_up', {'speed': 2}, 'up 2']), {'wait': 8},
            SE('Anim/Darkness2'), {'tone': [-70, -74, -20, 60, 24]}, {'wait': 16},
            GONE(SPOOKY, wait=False, slow=6), GONE(GIR, slow=6), SE('Anim/Water3'),
        ] + closes + [
            {'tone': [0, 0, 0, 0, 40]}, {'wait': 30},
            N('Echo of the Rift', "It stays below. Let him bring his drums, and ask for it."),
        ] + [GONE(n, wait=False) for n in STONES] + [{'waitmove': True}, S('pbScrollMapToPlayer(4)')] + done),
    ]
    juno = [
        S('pbScrollMapTo(27, 12, 4)'),
    ] + WALK(27, 9, 'up') + [
        S('pbScrollMapTo(27, 12, 4)'), {'wait': 10}, SE('Anim/Ice5'), SHAKE(2, 9, 10), {'wait': 10}, SE('GUI storage pick up'), GONE(SPOOKY), FLASH(170, 90, 230, 150, 12),
        {'tone': [-74, -80, -22, 50, 24]}, {'wait': 30},                          # and the light it gave goes with it
        SE('Anim/Knock'), {'wait': 6}, SE('Anim/Knock'), {'wait': 5}, SE('Anim/Knock'), BUBBLE('player'), {'wait': 6}, TURN('player', 'down'),
        MV(JUNO, [{'opacity': 255}, {'speed': 5}, 'up 7']), {'wait': 8},          # running, all the way up the stair
        P('JUNO', 'angry', "STOP! \\PN—I rode all the way from Verdance hoping every single rumor was a lie!"),
        P('JUNO', 'sad', "Everyone told me you shattered Lucent's throne. I told them they were wrong—I told them I *knew* you!"),
        MV(JUNO, [{'speed': 3}, 'up']),
        N('Juno', "Remember Gossamer Wood?! Remember laughing about who'd hit Crownhaven's gate first?!"),
        {'wait': 14}, MV(JUNO, ['up']),
        P('JUNO', 'angry', "Look at your hands, \\PN! Put down the Spooky Plate—or you're going straight through ME!"),
        IF('setBattleRule("field", :HOLLOW_CATHEDRAL); TrainerBattle.start(:RIVAL_JUNO, "Juno", 7)', [
            SHOW(TSAR), SE('Cries/TSAREENA'), {'wait': 10}, MV(JUNO, [{'graphic': ['kneel_JUNO', 0, 6, 0]}]), {'wait': 20},
            P('JUNO', 'crying', "...I couldn't stop you. Even with everything I learned since Ferrow's Landing..."),
            MV(JUNO, [{'graphic': ['kneel_JUNO', 0, 8, 0]}]),
            P('JUNO', 'sad', "Go on, then. Take the Spooky Plate. Take all of them... Just don't look back at me."),
            MV(JUNO, [{'graphic': ['kneel_JUNO', 0, 6, 0]}]),
            MV('player', ['through_on', 'left', 'down 8', 'through_off'], wait=False), {'wait': 30},              # past the two of them, and you don't
            {'tone': [-255, -255, -255, 0, 30]}, {'waitmove': True}, {'wait': 30}, S('pbScrollMapToPlayer(0)'),
        ] + done + BACK_IN),
    ]
    ruin = [
        IF('!pfm?(:rb_ch14_ruin_giratina)', tilt + [
            MV(MIRROR, ['turn_left', 'wait 4', 'turn_right', 'wait 4', 'turn_left', 'wait 4', 'turn_down']), {'wait': 16},
            SE('Anim/Ice8'), FLASH(200, 150, 255, 200, 14), SHAKE(6, 12, 16), MV(MIRROR, [{'opacity': 0}], wait=False),
            MV('player', [{'speed': 5}, 'up 1', {'speed': 3}]), {'wait': 10},
        ] + parts + [
            S('Prismfall::StageTableau.show("pf_stage_ch14_giratina", 2.6)'),
            MV(GIR, [{'opacity': 255}]),
            S('Prismfall::StageTableau.hide'), {'wait': 6},
            SHAKE(8, 14, 24), MV(GIR, [{'jump': [0, 1]}]), {'wait': 8},           # its mouth is open, and there is no sound
            IF('Prismfall::Bosses.wild_battle(:GIRATINA_DEPTHS)', [
                S('pfm_set(:rb_ch14_ruin_giratina)'),
                {'wait': 10}, SHAKE(3, 8, 30), MV(GIR, ['dir_fix_on', {'speed': 2}, 'up', 'dir_fix_off']), GONE(GIR, slow=5)] + closes
                + [GONE(n, wait=False) for n in STONES] + [{'tone': [0, 0, 0, 0, 40]}, {'wait': 20}]),
        ]),
        IF('pfm?(:rb_ch14_ruin_giratina)', juno),
    ]
    scene = [IF('$game_variables[163] == 2', [IF(RUIN, ruin, canon)])]
    # row 24 as it was, and the stair itself, which is the only way up: the floor under it is eleven tiles wide
    t = strips('RB Mirror trial', [(x, 24) for x in (25, 26, 27, 28)] + [(x, 21) for x in (25, 26, 27, 28, 29)], AT(2), scene)
    for e in t:
        e['pages'].append(page([], cond=AT(3), through=True))
    on, off = AT(2), AT(3)
    return t + [
        extra(SPOOKY[3:], (27, 8), 'pf_mirror_plate', 'up', on, off, hidden=False, step=True),
        extra(GIR[3:], (27, 10), 'Followers/GIRATINA_1', 'down', on, off, step=True),
        extra(MIRROR[3:], (27, 9), 'pf_reflection_pc', 'down', on, off),
    ] + [extra(r[3:], at, 'pf_hush_ripple', 'down', on, off, step=True) for r, at in zip(RIPPLES, ((26, 9), (28, 9), (25, 11), (29, 11)))
    ] + [extra(n[3:], at, 'pf_cave_rock_L', 'down', on, off) for n, at in zip(STONES, ((24, 12), (30, 13), (24, 17), (30, 17)))] + [
        extra(JUNO[3:], (27, 20), 'JUNO', 'up', on, off),
        extra(TSAR[3:], (28, 11), 'Followers/TSAREENA', 'left', on, off),
    ]


def main():
    SL.patch('384_lantern_hospice.yaml', 384, hospice(), tag=TAG)
    SL.patch('380_gravenmoor.yaml', 380, gravenmoor(), tag=TAG)
    SL.patch('806_giratinas_reverse_depths.yaml', 806, reverse_depths(), tag=TAG)
    print('story_reboot_ch14: 384, 380, 806 patched cleanly')


if __name__ == '__main__':
    main()
