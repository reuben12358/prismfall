"""Story reboot, Chapter 17 "Roots Under Moonlight": story/66_REBOOT_SCRIPT_CH17.md on the maps (+ the Ruin divergence,
story/70_REBOOT_SCRIPT_RUIN_FINALE.md "Chapters 17-18").

Every event here is named "RB ..." and only exists on a save with S195 REBOOT_ACT1 on (plugins/Prismfall Core/
053_StoryReboot.rb).

Steps (V166 RB_CH17_STEP, Cap 88, Celestine Gym 17):
  0 Gloaming (440), under the Great Tree: Canon: Celestine's Third Way proof -> Ilana's ambush, a tag battle on
    :FAIRY_TALE with your partner picked by :ch8_reids_bridge (:cover -> Reid allied, :let_cross -> Reid defects,
    otherwise Mila) vs FIXER_ILANA 3 -> Ilana withdraws                                                 -> 1
    Ruin: Celestine turns her back without a word                                                         -> 1
  1 Gloaming Gym 17 (454, Celestine): badge hook in 053_StoryReboot.rb                 -> 2 (STORY_CHAPTER 18)
  Ruin, after Gym 17 (440, the Cloister steps): Ilana's desperate warning -> FIXER_ILANA 3 -> the Pixie Plate
    (pfm flag :rb_ruin_ilana_done).
  Travelling Octave #8 (Sylveon Specialist, Gloamwood Verge 841 [36,24]) -> all eight Octaves sung
    (:rb_octave8_done; the postgame Crownhaven Gauntlet reads it).

    python3 -I layouts/story_reboot_ch17.py && python3 -I build.py 440 841 --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import P, N, S, IF, CH, MV, SE, HIDE, BACK, page, ev, strips, NAMES

TAG = 'reboot_ch17'
STEP = 'RB_CH17_STEP'
NAMES.update({'CELESTINE': 'Celestine', 'ILANA': 'Ilana', 'REID': 'Reid', 'MILA': 'Mila'})
RUIN = 'Prismfall::Tallies.ruin?'


def SETV(n): return {'var': [STEP, n]}
def AT(n): return {'var': [STEP, n]}            # page condition: RB_CH17_STEP >= n
CH17 = {'var': ['STORY_CHAPTER', 17]}
BLACK = [{'tone': [-255, -255, -255, 0, 18]}, {'wait': 18}]
FADEIN = [{'tone': [0, 0, 0, 0, 18]}, {'wait': 18}]
ILANA_FIGHT = ':FIXER_ILANA, "Ilana", 3'


# ---- 440: Gloaming — Celestine's proof & Ilana's final ambush (Scenes 17.1-17.2) ------------------------------------
def gloaming():
    proof = [IF('!pfm?(:rb_ch17_proof_seen)', [
        N('Narration', "Luminous petals drift beneath the Great Tree where Warden Celestine waits calmly beside the untouched Pixie Plate."),
        P('CELESTINE', 'happy', "Welcome to Gloaming, \\PN. The Blindwater carried news of Underveil before your boat even docked."),
        P('CELESTINE', 'neutral', "Saltmere's quieted Tide Stone. Juno's wild moss on Wormwood Lea. Look at the roots beneath this tree."),
        P('CELESTINE', 'neutral', "The Pixie Plate has been resting quieter every year for a century—and our forest didn't wither. It learned to breathe on its own."),
        P('CELESTINE', 'serious', "Director Orin believes Velmora must be chained to permanent miracles or die. He is wrong."),
        P('CELESTINE', 'serious', "Return all seventeen Plates freely to Arceus, and the land softens gently across generations—never breaking overnight."),
        S('pfm_set(:rb_ch17_proof_seen)'),
    ])]
    ambush = [
        SE('Anim/HyperBeam'), {'wait': 12},
        MV('RB Ilana (Great Tree)', [{'opacity': 255}]),
        P('ILANA', 'serious', "Touching botany lesson, Warden. Step away from the Pixie Plate—Director Orin requires the outer pair before dusk."),
    ]
    reid_cover = [
        N('Narration', "Reid leaps between Celestine and Ilana, Mega-band gleaming on his wrist!"),
        P('REID', 'happy', "Remember Lumen's vault, Ilana?! Six-nothing, right? Let's see how you handle BOTH of us now!"),
        P('ILANA', 'serious', "...You've grown, Reid. Show me!"),
    ]
    reid_defects = [
        N('Narration', "Reid steps out beside Ilana—then turns his Stoutland squarely between Ilana and Celestine!"),
        P('ILANA', 'shocked', "Reid?! Stand down—that's an order!"),
        P('REID', 'angry', "I watched you nearly drop a roof on Cragholm's refugees, Ilana! I'm done taking orders!"),
        P('REID', 'serious', "\\PN—let's end this together!"),
    ]
    mila_steps_up = [
        N('Narration', "Mila steps up beside you instead."),
        P('MILA', 'serious', "Heard Reid tore straight to Crownhaven alone with eighteen badges—he won't talk to anyone."),
        P('MILA', 'angry', "That's fine—YOU and ME are taking Ilana right here!"),
    ]
    reid_side = 'pf_chose?(:ch8_reids_bridge, :cover) || pf_chose?(:ch8_reids_bridge, :let_cross)'
    after = [
        P('ILANA', 'sad', "...Even with everything we prepared, you kept standing up."),
        P('ILANA', 'neutral', "Keep your Pixie Plate. If you reach Crownhaven, tell Orin I held the line as long as I could."),
        MV('RB Ilana (Great Tree)', [{'opacity': 0}]),
        N('Narration', "Ilana withdraws quietly into the mist. Gloaming Gym is open—Warden Celestine is waiting."),
        SETV(1),
    ]
    canon = proof + ambush + [
        IF('pf_chose?(:ch8_reids_bridge, :cover)', reid_cover,
           [IF('pf_chose?(:ch8_reids_bridge, :let_cross)', reid_defects, mila_steps_up)]),
        S('setBattleRule("field", :FAIRY_TALE)'),
        IF(reid_side, [
            IF('Prismfall::Reboot.partner_battle([:RIVAL_REID, "Reid", 5], %s)' % ILANA_FIGHT, after),
        ], [
            IF('Prismfall::Reboot.partner_battle([:RIVAL_MILA, "Mila", 3], %s)' % ILANA_FIGHT, after),
        ]),
    ]
    ruin = [
        N('Narration', "Celestine looks at the Plates on your belt, then turns her back on you without a single word."),
        SETV(1),
    ]
    scene = [IF('$game_variables[166] == 0', [IF(RUIN, ruin, canon)])]
    t = strips('RB Great Tree roots', [(x, 18) for x in (22, 23, 24, 25)], CH17, scene)
    for e in t:
        e['pages'].append(page([], cond=AT(1), through=True))

    # Ruin, after Gym 17: Ilana's interception on the Cloister steps.
    ruin_ilana = [IF(RUIN + ' && $game_variables[166] >= 2 && !pfm?(:rb_ruin_ilana_done)', [
        N('Narration', "Ilana drops out of the mist onto the Cloister steps, blades of light already drawn."),
        P('ILANA', 'angry', "Orin wanted to mend Velmora—you're just hollowing it out!"),
        IF('setBattleRule("field", :FAIRY_TALE); TrainerBattle.start(%s)' % ILANA_FIGHT, [
            S('pfm_set(:rb_ruin_ilana_done)'),
            N('Narration', "Ilana falls. You walk back to the Great Tree and seize the Pixie Plate from beneath its roots."),
        ]),
    ])]
    t2 = strips('RB Cloister steps (Ruin)', [(x, 16) for x in (60, 61, 62)], AT(2), ruin_ilana)
    return [
        ev('RB Celestine (Great Tree)', (24, 16), page([]), page(scene, 'CELESTINE', 'down', cond=CH17), page(HIDE, cond=AT(1))),
        ev('RB Ilana (Great Tree)', (26, 16), page([]), page([], 'ILANA', 'left', cond=CH17, opacity=0, through=True),
           page(HIDE, cond=AT(1))),
    ] + t + t2


# ---- 841: The Gloamwood Verge — Travelling Octave #8 ----------------------------------------------------------------
def gloamwood_verge():
    octave = [IF('pfm?(:rb_octave8_done)',
                 [N('Octave Singer (Ribbon)', "All eight voices sung. When the Festival's over, Crownhaven will want to hear the whole Octave at once.")],
                 [N('Octave Singer (Ribbon)', "The last voice of the Octave is the gentlest—and the hardest to keep time with. Will you dance with my Sylveon?"),
                  CH(['Accept the Ribbon test.', 'Not yet.'],
                     [[IF('Prismfall::Reboot.wild_pair([[:SYLVEON, 86, 0]], :FAIRY_TALE)',
                          [N('Octave Singer (Ribbon)', "A flawless final tempo! That's all eight Kingdom Octaves complete."),
                           N('Octave Singer (Ribbon)', "Remember this song. After the Festival, the Crownhaven Gauntlet will open for those who sang it all."),
                           S('pfm_set(:rb_octave8_done)')],
                          [N('Octave Singer (Ribbon)', "The ribbons slipped this time. Breathe, and try again.")])],
                      []], cancel=1)])]
    return [
        ev('RB Octave #8 (Ribbon)', (36, 24), page([]), page(octave, 'trainer_OCTAVE_SINGER', 'down', cond=CH17)),
    ]


def main():
    SL.patch('440_gloaming.yaml', 440, gloaming(), tag=TAG)
    SL.patch('841_the_gloamwood_verge.yaml', 841, gloamwood_verge(), tag=TAG)
    print('story_reboot_ch17: 440, 841 patched cleanly')


if __name__ == '__main__':
    main()
