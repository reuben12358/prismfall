"""Story reboot, Chapter 12 "The Palace of Glass" (Act III Climax & Ruin PONR): story/61_REBOOT_SCRIPT_CH12.md.

Every event here is named "RB ..." and only exists on a save with S195 REBOOT_ACT1 on (plugins/Prismfall Core/
053_StoryReboot.rb).

Steps (V161 RB_CH12_STEP, Cap 70, Ilsa Gym 12):
  0 Lucent Gym 12 (354, Ilsa): badge hook in 053_StoryReboot.rb                                     -> 1
  1 Palace of Glass Veiled Throne (349): StageTableau("pf_stage_ch12_glass_palace"), Orin Unmasked
    vs Champion Harlan & Zygarde 50%, WARNING confirmation box, :ch12_ruin_ponr (:canon / :ruin /
    choice game over :GO_RB_ORIN_COMPACT), END OF ACT III card                                      -> 2 (V101=4, V102=13)

    python3 -I layouts/story_reboot_ch12.py && python3 -I build.py 340 349 --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import P, N, S, IF, CH, MV, SE, HIDE, BACK, page, ev, strips, NAMES
from story_reboot_ch13 import SHOW, TURN, WALK, extra

TAG = 'reboot_ch12'
STEP = 'RB_CH12_STEP'
NAMES.update({'ILSA': 'Ilsa', 'HARLAN': 'Champion Harlan', 'ORIN': 'Director Orin', 'MILA': 'Mila', 'ROMAN': 'Roman'})


# For whoever draws this map: who stands where, what they walk over, and the squares that start the scene. Nobody may be able to get from `start` to
# `goal` without stepping on one of those. story_zzz_sightings.py --squares reads this table.
STEPS = {'map': 340, 'roman': (35, 23), 'you': (35, 22), 'trigger': [(x, 22) for x in (33, 34, 35, 36)], 'walked': [(x, 23) for x in range(28, 36)],
         'start': [(35, 17)], 'goal': (44, 24)}                                   # the foot of the gym's steps


def SETV(n): return {'var': [STEP, n]}
def AT(n): return {'var': [STEP, n]}            # page condition: RB_CH12_STEP >= n
CH12 = {'var': ['STORY_CHAPTER', 12]}


# ---- 340: Lucent — Ilsa Post-Gym Directive to Palace of Glass ------------------------------------------------------
def lucent():
    note = [
        P('ILSA', 'serious', "Do not linger in the courtyard, \\PN. The glass bells of Lucent have been humming out of key for an hour."),
        IF('pfm?(:rb_anom_3)', [N('Ilsa', "I told you by that fountain. When they go flat, come and find me. They have gone flat.")]),      # story_zzz_sightings.py
        P('ILSA', 'neutral', "Champion Harlan crossed the Gate of Veils ten minutes ago—with Zygarde's emerald light trailing his heels."),
        P('ILSA', 'serious', "And Director Orin Vey walked right behind him... without a single escort, clerk, or guard."),
        N('Ilsa', "When two old colleagues who held the same sky for twelve years meet alone, someone is about to break the glass. Go!"),
    ]
    # Before the gym, once: she has heard you coming, and opens the door to see whose boots those are (PF-77 section 8; Gemini's words)
    ILS, flag = 'RB Ilsa (gym door)', 'pfm?(:rb_ch12_boot)'
    boot = [IF('!' + flag, [
        S('pfm_set(:rb_ch12_boot)'),
        SE('Door enter'), SHOW(ILS), S('pbTurnTowardEvent($game_player, pfm_event("%s"))' % ILS), TURN(ILS, 'face_player'), {'wait': 10},
        P('ILSA', 'deadpan', "Your left boot squeaks on wet marble, \\PN. Two blocks out, and my earmuffs failed."),
        TURN('player', 'down'), {'wait': 16}, S('pbTurnTowardEvent($game_player, pfm_event("%s"))' % ILS), {'wait': 6},
        P('ILSA', 'happy', "Don't apologize. At least you're quieter than Roman's lectures on fiscal triage."),
        TURN(ILS, 'up'), {'wait': 6}, SE('Door exit'), MV(ILS, [{'opacity': 0}]),
    ])]
    steps = strips('RB Gym door step', [(34, 17), (35, 18), (36, 17)], CH12, boot)
    for e in steps:
        e['pages'].append(page([], cond=AT(1), through=True))
    # Roman's waiting at the foot of the gym's steps with his opinion of the pair of them (PF-79, SCRIPTBOOK 4.3; the words are Gemini's). STEPS
    # has the squares. He'll say it to somebody who flew over them, too.
    ROM = 'RB Roman (Lucent)'

    def bill(came_down): return [IF('$game_variables[161] == 1 && !pfm?(:rb_ch12_roman_lucent)', [
        S('pfm_set(:rb_ch12_roman_lucent)'), *(WALK(*STEPS['you'], 'down', first='x') if came_down else []), TURN(ROM, 'face_player'),
        SE('Bell'), {'wait': 14},
        P('ROMAN', 'deadpan', "Hear Lucent's glass bells ringing flat, \\PN? Means two stubborn men are inside."),
        TURN(ROM, 'right'), {'wait': 8},
        P('ROMAN', 'neutral', "Harlan spent twelve years patching leaks by hand. Orin wants to weld the pipes shut."),
        TURN(ROM, 'face_player'),
        P('ROMAN', 'smug', "Everybody treats it like a sermon. It's an engineering question with an ugly bill."),
        P('ROMAN', 'deadpan', "Mila already bolted up the steps behind Harlan. Typical Frostwick reflex."),
        P('ROMAN', 'neutral', "Watch both of their hands inside the Veiled Throne. Neither old man blinks first."),
        MV(ROM, ['turn_left', 'wait 6', 'face_player']),
        P('ROMAN', 'smug', "Don't fold in there, \\PN. I still want a clean six-on-six when we hit Cogsworth."),
        MV(ROM, ['through_on', {'speed': 4}, 'left 7', {'opacity': 0}]),
        S('$game_map.need_refresh = true'),
    ])]
    foot = strips('RB Gym steps', STEPS['trigger'], AT(1), bill(True))
    for e in foot: e['pages'].append(page([], cond=AT(2), through=True))
    foot.append(extra(ROM[3:], STEPS['roman'], 'ROMAN', 'up', AT(1), AT(2), cond='!map_flag(:rb_ch12_roman_lucent)', hidden=False, through=False, cmds=bill(False)))
    return [
        ev('RB Ilsa (Palace Cue)', (34, 18),
           page([]),
           page(note, 'ILSA', 'down', cond=AT(1)),
           page(HIDE, cond=AT(2))),
        ev(ILS, (35, 17), page([]), page([], 'ILSA', 'down', cond=CH12, through=True, opacity=0), page(HIDE, cond=AT(1))),
    ] + steps + foot


# ---- 349: Palace of Glass - Veiled Throne — Act III Climax & Ruin Route PONR (Scene 12.2) --------------------------
# Orin's forty years, step 2 of 4 (PF-78, SCRIPTBOOK 2.2 as rewritten in REVIEW 94; Gemini's words): Harlan puts it to his face, by Mirefen's slip if
# you were there when Maren picked it up, and says what Zygarde has been doing for twelve years. Orin doesn't own it and doesn't deny it. A save from
# before the slip existed gets Harlan's own ledger, and the scene stands without Mirefen. One list: a line for this step is added here.
LEDGER = [
    IF('pfm?(:rb_ch6_manifest_seen)',
       [P('HARLAN', 'angry', "Mirefen's salvage slip matched my ledger from forty years ago, Orin. Your mark on Saltmere!")],
       [P('HARLAN', 'angry', "I pulled the sealed harbour ledger from forty years ago, Orin. Your initials on Saltmere.")]),
    # "fed cells into the seam holding the seam shut", in the script: it said "the seam" twice to match a check that needs it once
    N('Champion Harlan', "Twelve years my Zygarde fed its cells into the seam, holding it shut after your leak!"),
    P('ORIN', 'deadpan', "Harbour gossip under a cracking sky, Harlan? Look up at the glass, not forty-year ink."),
    P('ORIN', 'neutral', "Believe whatever ledger comforts you. I built a vessel to stop seven kingdoms freezing."),
]


def veiled_throne():
    canon_branch = [
        S('pf_choose(:ch12_ruin_ponr, :canon)'),
        SE('Cries/ZYGARDE'), {'wait': 12},
        P('HARLAN', 'shocked', "Whoa—\\PN! You stepped straight under that falling mirror arch—!"),
        P('ORIN', 'neutral', "Still choosing one battered man over the arithmetic of a whole continent, \\PN?"),
        P('ORIN', 'serious', "I respect the reflex—truly. Keep running south to Ossaria. The Crucible finishes either way."),
        MV('RB Orin (Throne)', ['up', 'up', {'opacity': 0}]),
        P('HARLAN', 'sad', "...Hah. You saved Zygarde's core, kid. If that dampener had finished its cycle, it would've stayed split."),
        P('HARLAN', 'serious', "Orin's got the Mind Plate now—and once he carries it south, his Crucible moves into endgame."),
        N('Champion Harlan', "Take Antumbra Gate B south into Cragholm and Ossaria. Rally the Wardens before he binds all seventeen!"),
        S('pfm_card(:PF_RB_ACT3_END, "END OF ACT III", "The Mandate & The Thaw")'),
    ]
    ruin_branch = [
        S('pf_choose(:ch12_ruin_ponr, :ruin)'),
        S('Prismfall.start_ruin_route(true)'),
        SE('Anim/Psychic'), {'wait': 14},
        P('HARLAN', 'shocked', "\\PN—?! What are you DOING?! Drop it—that raw resonance will tear Velmora right down the seam!"),
        P('ORIN', 'shocked', "...No. That isn't mercy, and it isn't order. You don't want to save them OR rebuild the Jewel."),
        P('ORIN', 'angry', "You're shattering both of our hands... because you want the throne for yourself!"),
        P('MILA', 'panic', "\\PN—STOP! Look at me—drop the Plate! That's NOT the trainer I walked out of Frostwick with!"),
        P('HARLAN', 'angry', "...Hear me, \\PN. Every Warden, every rival, and even Orin himself will stand in your path from tonight on."),
        S('pfm_card(:PF_RB_ACT3_RUIN, "END OF ACT III — RUIN", "The Hollow Jewel")'),
    ]
    orin_compact_go = [
        P('HARLAN', 'shocked', "...\\PN? No—stand up! Twelve badges of storm and snow, and you're laying your belt at his feet?!"),
        P('HARLAN', 'sad', "I thought you were the one who wouldn't trade Velmora's voice for a quiet cage..."),
        P('ORIN', 'happy', "A remarkably wise surrender, \\PN. Few challengers recognize the shape of history before it crushes them."),
        P('ORIN', 'neutral', "Rise. Seal Zygarde's cells in brass. The Mandate holds, and you can all go home now."),
        S('Prismfall.game_over(:GO_RB_ORIN_COMPACT)'),
    ]

    climax = [IF('$game_variables[161] == 1', [
        S('Prismfall::StageTableau.show("pf_stage_ch12_glass_palace", 2.6)'),
        P('HARLAN', 'angry', "That's enough, Orin! Twelve years we held the balance together without stripping a single town bare!"),
        P('ORIN', 'neutral', "You kept the roof from caving in, Harlan. Nobody else in Velmora could have—that's why I came alone."),
        P('ORIN', 'serious', "Twelve years of watching the Plates bleed quieter every winter. You call that balance—I call it hospice care."),
        P('HARLAN', 'angry', "Draining outer towns, waking Kyogre under Lake Rime—that's your damn cure, Orin?!"),
        *LEDGER,
        P('ORIN', 'neutral', "A cage keeps people breathing until spring. Pride won't warm a drowned harbour, old friend."),
        P('ORIN', 'serious', "I didn't walk up these glass stairs to win an argument. I came for the Mind Plate."),
        SE('Anim/HyperBeam'), {'wait': 20},
        SE('Cries/ZYGARDE'), {'wait': 12},
        P('HARLAN', 'shocked', "Zygarde—! No, that dampener's tearing its cells apart—hold together!!"),
        P('ORIN', 'neutral', "Even the Guardian of Order answers to the full Jewel. Step aside, Harlan—don't make me break you too."),
        S('Prismfall::StageTableau.hide'),
        'WARNING: This is the ONLY Point of No Return for the Ruin Route ("The Hollow Jewel"). Seizing the Mind Plate permanently turns every rival, Warden, and Director Orin against you across Acts IV–V!',
        CH(["Pull Champion Harlan clear and retreat",
            "Shatter both barriers and SEIZE the Mind Plate",
            "Lower your Poké Balls and kneel to Orin's Mandate"],
           [canon_branch, ruin_branch, orin_compact_go], cancel=0),
        SETV(2),
        {'var': ['STORY_ACT', 4]},
        {'var': ['STORY_CHAPTER', 13]},
    ])]

    t = strips('RB Throne climax', [(x, 18) for x in (12, 13, 14)], AT(1), climax)
    for e in t:
        e['pages'].append(page([], cond=AT(2), through=True))
    return [
        ev('RB Harlan (Throne)', (12, 14), page([]), page(climax, 'HARLAN', 'right', cond=AT(1)), page(HIDE, cond=AT(2))),
        ev('RB Zygarde (Throne)', (11, 14), page([]), page([SE('Cries/ZYGARDE')], 'Followers/ZYGARDE', 'right', cond=AT(1)), page(HIDE, cond=AT(2))),
        ev('RB Orin (Throne)', (14, 14), page([]), page(climax, 'ORIN', 'left', cond=AT(1)), page(HIDE, cond=AT(2))),
    ] + t


def main():
    SL.patch('340_lucent_athenaeum_quarter.yaml', 340, lucent(), tag=TAG)
    SL.patch('349_palace_veiled_throne.yaml', 349, veiled_throne(), tag=TAG)
    print('story_reboot_ch12: 340, 349 patched cleanly')


if __name__ == '__main__':
    main()
