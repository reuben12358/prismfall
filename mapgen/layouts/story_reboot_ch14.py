"""Story reboot, Chapter 14 "The Quiet Vigil": story/63_REBOOT_SCRIPT_CH14.md on the maps.

Every event here is named "RB ..." and only exists on a save with S195 REBOOT_ACT1 on (plugins/Prismfall Core/
053_StoryReboot.rb).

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

TAG = 'reboot_ch14'
STEP = 'RB_CH14_STEP'
NAMES.update({'YSOLDE': 'Ysolde', 'JUNO': 'Juno'})
RUIN = 'Prismfall::Tallies.ruin?'


def SETV(n): return {'var': [STEP, n]}
def AT(n): return {'var': [STEP, n]}            # page condition: RB_CH14_STEP >= n
CH14 = {'var': ['STORY_CHAPTER', 14]}


# ---- 384: Lantern Hospice — Ysolde's Hospice (Scene 14.1, Canon) ----------------------------------------------------
def hospice():
    scene = [IF('$game_variables[163] == 0', [
        N('Narration', "Warm paper lanterns glow beside quiet cots where wild Ghost and Ice Pokémon rest, bruised from recent Plate tremors."),
        P('YSOLDE', 'neutral', "Step softly, \\PN. Every tremor from Lake Rime and Darkglass echoes straight through Antumbra's spirits."),
        P('YSOLDE', 'sad', "People speak of the seventeen Plates like weapons or batteries. Here, we sit beside the creatures who feel them crack."),
        P('YSOLDE', 'happy', "Meet me inside the Hollow Cathedral. Show me whether you fight with anger—or with care."),
        SETV(1),
    ])]
    later = [P('YSOLDE', 'neutral', "The Hollow Cathedral is north of the plaza. I'll be waiting, \\PN.")]
    return [
        ev('RB Ysolde (Hospice)', (14, 11),
           page([]),
           page(scene, 'YSOLDE', 'down', cond=CH14, trigger='autorun'),
           page(later, 'YSOLDE', 'down', cond=AT(1)),
           page(HIDE, cond=AT(2))),
    ]


# ---- 380: Gravenmoor — the barred hospice door (Ruin) & Travelling Octave #6 ---------------------------------------
def gravenmoor():
    barred = [IF(RUIN, [
        IF('$game_variables[163] == 0', [
            P('YSOLDE', 'angry', "My hospice is closed to you, \\PN. My patients tremble the moment you enter town with stolen Plates on your belt."),
            P('YSOLDE', 'angry', "If you want Badge Fourteen, come to the Cathedral. Nothing else in Gravenmoor is yours."),
            SETV(1),
        ], [N('Narration', "The Lantern Hospice door is barred from inside.")]),
        BACK,
    ])]
    octave = [IF('pfm?(:rb_octave6_done)',
                 [N('Octave Singer (Frost)', "Six voices sung, six stones paid. Raise that Eevee well—the last two Octaves wait in Underveil and the Gloamwood.")],
                 [N('Octave Singer (Frost)', "Snow on a graveyard sings the quietest note of all. Can your team keep time with my Glaceon?"),
                  CH(['Accept the Frost test.', 'Not yet.'],
                     [[IF('Prismfall::Reboot.wild_pair([[:GLACEON, 77, 0]], :SNOWY_MOUNTAIN)',
                          [N('Octave Singer (Frost)', "A perfect frost-tempo! The Octave's sixth voice owes you its gift—take this Eevee."),
                           S('Prismfall::Reboot.octave_payoff!'),
                           N('Octave Singer (Frost)', "And every stone the other singers banked for you, all at once. Choose its road freely."),
                           S('pfm_set(:rb_octave6_done)')],
                          [N('Octave Singer (Frost)', "The frost outlasted you. Warm up and try again.")])],
                      []], cancel=1)])]
    return [
        ev('RB Hospice door (barred)', (65, 37),
           page([], through=True),
           page(barred, cond=CH14, trigger='touch', through=True)),
        ev('RB Octave #6 (Frost)', (31, 34), page([]), page(octave, 'trainer_OCTAVE_SINGER', 'down', cond=CH14)),
    ]


# ---- 806: Giratina's Reverse Depths — the Mirror Trial (Scene 14.2) -------------------------------------------------
def reverse_depths():
    done = [SETV(3), {'var': ['STORY_CHAPTER', 15]}]
    canon = [
        S('Prismfall::StageTableau.show("pf_stage_ch14_giratina", 2.6)'),
        N('Narration', "GIRATINA glides out of the violet-indigo rift—crimson eyes fixed steadily on yours."),
        S('Prismfall::StageTableau.hide'),
        N('Echo of the Rift', "(A quiet mirror-voice asks without words: \"Do you carry these Badges to mend Velmora—or only to break Orin?\")"),
        CH(["For Velmora—even if the miracles fade gently.", "For every friend and town caught between the Plates."],
           [[S('pfm_set(:rb_ch14_rift_velmora)')], [S('pfm_set(:rb_ch14_rift_friends)')]], cancel=0),
        N('Narration', "Giratina lowers its bone-gold crest in a silent test of resolve."),
        IF('Prismfall::Bosses.wild_battle(:GIRATINA_DEPTHS)', [
            N('Narration', "Defeated cleanly, Giratina bows once and seals the Spooky Plate inside the rift—out of Orin's reach forever."),
        ] + done),
    ]
    juno = [
        N('Narration', "As you wrench the Spooky Plate free, Juno sprints out of the Barrow portal behind you, breathless and tear-streaked!"),
        P('JUNO', 'angry', "STOP! \\PN—I rode all the way from Verdance hoping the rumors were lies!"),
        P('JUNO', 'sad', "Remember Windfall Row?! Remember how excited we were to just walk the circuit together?!"),
        P('JUNO', 'angry', "Put down the Spooky Plate—or you're going through ME!"),
        IF('setBattleRule("field", :HOLLOW_CATHEDRAL); TrainerBattle.start(:RIVAL_JUNO, "Juno", 7)', [
            P('JUNO', 'crying', "...I couldn't stop you. Even with everything I had..."),
            N('Narration', "You step past Juno's kneeling Tsareena toward the rift."),
        ] + done),
    ]
    ruin = [
        IF('!pfm?(:rb_ch14_ruin_giratina)', [
            S('Prismfall::StageTableau.show("pf_stage_ch14_giratina", 2.6)'),
            N('Narration', "You shatter Giratina's amethyst ward by force."),
            S('Prismfall::StageTableau.hide'),
            IF('Prismfall::Bosses.wild_battle(:GIRATINA_DEPTHS)', [S('pfm_set(:rb_ch14_ruin_giratina)')]),
        ]),
        IF('pfm?(:rb_ch14_ruin_giratina)', juno),
    ]
    scene = [IF('$game_variables[163] == 2', [IF(RUIN, ruin, canon)])]
    t = strips('RB Mirror trial', [(x, 24) for x in (25, 26, 27, 28)], AT(2), scene)
    for e in t:
        e['pages'].append(page([], cond=AT(3), through=True))
    return t


def main():
    SL.patch('384_lantern_hospice.yaml', 384, hospice(), tag=TAG)
    SL.patch('380_gravenmoor.yaml', 380, gravenmoor(), tag=TAG)
    SL.patch('806_giratinas_reverse_depths.yaml', 806, reverse_depths(), tag=TAG)
    print('story_reboot_ch14: 384, 380, 806 patched cleanly')


if __name__ == '__main__':
    main()
