"""Story reboot, Chapter 17 "Roots Under Moonlight": story/66_REBOOT_SCRIPT_CH17.md on the maps (+ the Ruin divergence,
story/70_REBOOT_SCRIPT_RUIN_FINALE.md "Chapters 17-18").

Every event here is named "RB ..." and only exists on a save with S195 REBOOT_ACT1 on (plugins/Prismfall Core/
053_StoryReboot.rb).

Steps (V166 RB_CH17_STEP, Cap 88, Celestine Gym 17):
  0 Gloaming (440), under the Great Tree: Canon: Celestine & Tessa/Mila's deadpan Directorate sweep + Celestine's Third
    Way proof -> Ilana's ambush, a tag battle on :FAIRY_TALE with your partner picked by :ch8_reids_bridge (:cover ->
    Reid allied, :let_cross -> Reid defects, otherwise Mila) vs FIXER_ILANA 3 -> Ilana withdraws               -> 1
    Ruin: Celestine turns her back without a word                                                              -> 1
  1 Gloaming Gym 17 (454, Celestine): badge hook in 053_StoryReboot.rb                         -> 2 (STORY_CHAPTER 18)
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
NAMES.update({'CELESTINE': 'Celestine', 'ILANA': 'Ilana', 'REID': 'Reid', 'MILA': 'Mila', 'TESSA': 'Tessa'})
RUIN = 'Prismfall::Tallies.ruin?'


def SETV(n): return {'var': [STEP, n]}
def AT(n): return {'var': [STEP, n]}            # page condition: RB_CH17_STEP >= n
CH17 = {'var': ['STORY_CHAPTER', 17]}
BLACK = [{'tone': [-255, -255, -255, 0, 18]}, {'wait': 18}]
FADEIN = [{'tone': [0, 0, 0, 0, 18]}, {'wait': 18}]
ILANA_FIGHT = ':FIXER_ILANA, "Ilana", 3'


# ---- 440: Gloaming — Celestine's proof & Ilana's final ambush (Scenes 17.1-17.2) ------------------------------------
def gloaming():
    joint_slay_tessa = [
        P('TESSA', 'deadpan', "Sub-Clause 14-B. Look at that—he even brought a brass clipboard into a fairy wood."),
        P('CELESTINE', 'happy', "Oh, how terribly thorough. Tell me, Miss Tessa—do you prefer the left flank, or the speech?"),
        P('TESSA', 'smug', "Left flank. You handle the clipboard."),
        N('Narration', "Celestine and Tessa share one serene, unhurried glance beneath the silver boughs."),
        SE('Anim/Psychic'), {'wait': 8}, SE('Battle recall'), {'wait': 8}, SE('Battle recall'), {'wait': 8},
        N('Narration', "One bell-chime of moonlight, one crisp gale—and three Directorate troopers sit neatly in the clover."),
        N('Directorate Officer', "M-my regulation warrant! My brass whistle! We didn't even finish paragraph two!"),
        P('CELESTINE', 'happy', "Not a single ribbon mussed, Captain. Do mind the moss on your walk back to the ferry."),
        P('TESSA', 'smug', "And tell Orin Gloaming's paperwork is filed under 'no'."),
        P('CELESTINE', 'happy', "What splendid company you keep, \\PN. Now—before the mist brings someone with sharper manners..."),
    ]
    joint_slay_mila = [
        P('MILA', 'deadpan', "Twelve pages of fine print, and he still forgot to wipe his boots on the moss."),
        P('CELESTINE', 'happy', "Oh, how terribly thorough. Tell me, Miss Mila—do you prefer the front row, or the speech?"),
        P('MILA', 'smug', "Front row. You handle the paperwork."),
        N('Narration', "Celestine and Mila share one calm, wordless glance beneath the drifting petals."),
        SE('Anim/Psychic'), {'wait': 8}, SE('Battle recall'), {'wait': 8}, SE('Battle recall'), {'wait': 8},
        N('Narration', "One chime of moonlight, one brisk Frostwick sweep—and three troopers sit politely in a daisy ring."),
        N('Directorate Officer', "M-my laminated warrant! My brass whistle! We didn't even finish paragraph two!"),
        P('CELESTINE', 'happy', "Not a single tassel creased, Captain. Do mind the roots on your walk back to the dock."),
        P('MILA', 'deadpan', "Snow-sleds have better brakes than those guys. Sorry for interrupting your tea, Warden."),
        P('CELESTINE', 'happy', "Never apologize for tidy housework, dear. Now—come look beneath the Great Tree with me."),
    ]
    proof = [IF('!pfm?(:rb_ch17_proof_seen)', [
        N('Narration', "Luminous petals drift beneath the Great Tree where Warden Celestine waits beside the untouched Pixie Plate."),
        P('CELESTINE', 'happy', "Welcome to Gloaming, \\PN. The Blindwater carried news of Underveil before your boat even tied up."),
        P('CELESTINE', 'neutral', "I do hope you'll forgive the noise. Crownhaven sent a very loud clerk to collect our roots."),
        N('Directorate Officer', "Halt! By Emergency Mandate Sub-Clause 14-B, this tree's Pixie Plate is hereby requisitioned!"),
        N('Directorate Officer', "Step aside, barefoot woman, or my three-squad checkpoint will be forced to cite you for—"),
        IF('Prismfall::Tallies.tessa_splits?', joint_slay_mila, joint_slay_tessa),
        P('CELESTINE', 'neutral', "Saltmere's quieted Tide Stone. Juno's wild moss on Wormwood Lea. Now look at the roots at our feet."),
        P('CELESTINE', 'neutral', "Our Pixie Plate has been drifting into sleep for a century—and not one branch of Gloamwood withered."),
        P('CELESTINE', 'happy', "Instead, the roots grew deeper to drink ordinary rain. The forest learned to breathe on its own."),
        P('CELESTINE', 'serious', "Director Orin treats Velmora like a frail child that must be chained to miracles or die. He is wrong."),
        P('CELESTINE', 'serious', "Return all seventeen Plates freely to Arceus, and the land softens gently across generations."),
        P('CELESTINE', 'neutral', "Nothing breaks overnight. Only cages break when they're pulled too tight."),
        S('pfm_set(:rb_ch17_proof_seen)'),
    ])]
    ambush = [
        SE('Anim/HyperBeam'), {'wait': 12},
        N('Narration', "A razor arc of white light shears cleanly through the drifting petals—stopping an inch from the roots."),
        MV('RB Ilana (Great Tree)', [{'opacity': 255}]),
        P('ILANA', 'serious', "Lovely bedtime story, Warden. Tell it to a mountain town when the winter lamps flicker out."),
        P('CELESTINE', 'deadpan', "Ah. Now *here* is a guest who remembers to knock—even if she uses a beam to do it."),
        P('ILANA', 'serious', "Step away from the Pixie Plate, Celestine. Director Orin requires the outer pair before dusk."),
    ]
    reid_cover = [
        N('Narration', "Reid vaults straight between Celestine and Ilana, Mega-band catching the moonlight on his wrist!"),
        P('REID', 'happy', "Remember Lumen, Ilana?! Six-nothing, right? I've replayed every turn you took since!"),
        P('REID', 'serious', "You told me enthusiasm wasn't preparation. Let's see how you handle BOTH of us now!"),
        P('ILANA', 'serious', "...You stopped rushing in, Reid. Good. Show me what you built!"),
    ]
    reid_defects = [
        N('Narration', "Reid comes out of the silver mist at a run, and his Stoutland plants itself squarely between Ilana and Celestine!"),
        P('ILANA', 'shocked', "Reid. You walked out on me in Cragholm. I thought you'd gone home."),
        P('REID', 'angry', "I watched you nearly drop a cavern roof on Cragholm's refugees, Ilana! I'm not going home while you're still doing this!"),
        P('REID', 'sad', "...I know I've got a lot to answer for, \\PN. Save the lecture for after we beat her."),
        P('REID', 'serious', "Right now, let's end this together!"),
    ]
    mila_steps_up = [
        N('Narration', "Mila plants her boots firmly beside you, scarf snapping in the moonlit wind."),
        P('MILA', 'serious', "Heard Reid tore straight toward Crownhaven alone—eighteen badges and wouldn't look anyone in the eye."),
        P('MILA', 'angry', "Fine by me! He can brood all the way to the gates—YOU and ME are taking Ilana right here!"),
        P('ILANA', 'neutral', "Frostwick's stubborn streak, right to the last mile. Come on, then."),
    ]
    reid_side = 'pf_chose?(:ch8_reids_bridge, :cover) || pf_chose?(:ch8_reids_bridge, :let_cross)'
    after = [
        P('ILANA', 'sad', "...Sixteen badges, seventeen—even with everything we prepared, you kept standing back up."),
        P('ILANA', 'neutral', "I watched you step off that ferry in Ferrow's Landing like any other kid with scuffed boots."),
        P('ILANA', 'serious', "Keep your Pixie Plate. If you reach Crownhaven's floor, tell Orin I held every line he drew."),
        P('ILANA', 'sad', "...Until you walked straight over them."),
        MV('RB Ilana (Great Tree)', [{'opacity': 0}]),
        N('Narration', "Ilana slips quietly back into the silver mist, leaving the Great Tree's clearing undisturbed."),
        P('CELESTINE', 'happy', "Well fought, both of you. Gloaming Gym's lantern doors are open—come earn your seventeenth badge."),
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
        N('Narration', "The luminous petals stop drifting as you step beneath the Great Tree."),
        N('Narration', "Celestine looks once at the stolen Plates humming cold on your belt—no fairytale wit, no welcome."),
        N('Narration', "She closes her eyes in quiet sorrow, then turns her back on you without a single word."),
        SETV(1),
    ]
    scene = [IF('$game_variables[166] == 0', [IF(RUIN, ruin, canon)])]
    t = strips('RB Great Tree roots', [(x, 18) for x in (22, 23, 24, 25)], CH17, scene)
    for e in t:
        e['pages'].append(page([], cond=AT(1), through=True))

    # Ruin, after Gym 17: Ilana's interception on the Cloister steps.
    ruin_ilana = [IF(RUIN + ' && $game_variables[166] >= 2 && !pfm?(:rb_ruin_ilana_done)', [
        SE('Anim/HyperBeam'), {'wait': 10},
        N('Narration', "Ilana drops out of the mist onto the Cloister steps, blades of light already drawn."),
        P('ILANA', 'angry', "Stop right there, \\PN. For once I'm not standing here on Orin's orders."),
        P('ILANA', 'angry', "Orin at least wanted to mend Velmora—you're just hollowing it out piece by piece!"),
        P('ILANA', 'serious', "If you want the Pixie Plate, you're going through me first!"),
        IF('setBattleRule("field", :FAIRY_TALE); TrainerBattle.start(%s)' % ILANA_FIGHT, [
            S('pfm_set(:rb_ruin_ilana_done)'),
            P('ILANA', 'sad', "...Not even a hesitation. Gods help whatever's left at Wyrmrest..."),
            N('Narration', "Ilana falls. In the case behind her is every Plate the Directorate had left. You walk back to the Great Tree and take the Pixie Plate as well."),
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
                 [N('Octave Singer (Ribbon)', "All eight voices sung cleanly across Velmora."),
                  N('Octave Singer (Ribbon)', "When the Festival's over, Crownhaven will want to hear the whole Octave at once.")],
                 [N('Octave Singer (Ribbon)', "The eighth voice of the Octave is the gentlest—and the hardest to keep time with."),
                  N('Octave Singer (Ribbon)', "Every ribbon answers a heartbeat. Will you dance the final measure with my Sylveon?"),
                  CH(['Accept the Ribbon test.', 'Not yet.'],
                     [[IF('Prismfall::Reboot.wild_pair([[:SYLVEON, 86, 0]], :FAIRY_TALE)',
                          [N('Octave Singer (Ribbon)', "A flawless final tempo! Not a single note dropped across all seven kingdoms."),
                           N('Octave Singer (Ribbon)', "Hold that song close. After the Festival, the Crownhaven Gauntlet will open for you."),
                           S('pfm_set(:rb_octave8_done)')],
                          [N('Octave Singer (Ribbon)', "The ribbons slipped this time. Catch your breath under the trees and try again.")])],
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
