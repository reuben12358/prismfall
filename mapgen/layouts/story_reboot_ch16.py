"""Story reboot, Chapter 16 "Drowned Sanctuary": story/65_REBOOT_SCRIPT_CH16.md on the maps.

Every event here is named "RB ..." and only exists on a save with S195 REBOOT_ACT1 on (plugins/Prismfall Core/
053_StoryReboot.rb).

Steps (V165 RB_CH16_STEP, Cap 85, Nyx Gym 16):
  0 Underveil (420), the lantern-tier arch: Canon: Maren's welcome (happy if you struck / took the third road at
    Mirefen, angry if you ran the convoy) + Nyx's break-in alarm                                        -> 1
    Ruin: the four rivals hold the steps: double RIVAL_ROMAN 5 + RIVAL_TESSA 3, then RIVAL_REID 4 + RIVAL_MILA 2
    (the first win is flagged so a blackout doesn't replay it) -> the Dread Plate                       -> 2
  1 Drowned Cathedral (429), Canon: FIXER_VEX 5 on :NEW_MOON -> Vex locked up, the Dread Plate stays safe -> 2
  2 Underveil Gym 16 (433, Nyx): badge hook in 053_StoryReboot.rb                                        -> 3
  3 Underveil Gym (433): Brann forges the Mega Ring (AS_FORGE_REMEMBERS) -> the Act IV Plates ledger:
    Prismfall::Tallies.ignition? (Canon, 8+ Plates lost) -> WARNING + Earned Game Over :GO_RB_CRUCIBLE_EARLY;
    else the END OF ACT IV card, STORY_ACT 5, STORY_CHAPTER 17                                           -> 4
  Travelling Octave #7 (Umbreon Specialist, Underveil 420 [28,30]) -> a Moon Stone (banked if Octave #6's
    payout hasn't happened yet, otherwise handed over directly).

    python3 -I layouts/story_reboot_ch16.py && python3 -I build.py 420 429 433 --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import P, N, S, IF, CH, MV, SE, HIDE, BACK, page, ev, strips, NAMES

TAG = 'reboot_ch16'
STEP = 'RB_CH16_STEP'
NAMES.update({'MAREN': 'Maren', 'NYX': 'Nyx', 'BRANN': 'Brann', 'VEX': 'Vex', 'REID': 'Reid', 'TESSA': 'Tessa',
              'MILA': 'Mila', 'ROMAN': 'Roman'})
RUIN = 'Prismfall::Tallies.ruin?'


def SETV(n): return {'var': [STEP, n]}
def AT(n): return {'var': [STEP, n]}            # page condition: RB_CH16_STEP >= n
CH16 = {'var': ['STORY_CHAPTER', 16]}
BLACK = [{'tone': [-255, -255, -255, 0, 18]}, {'wait': 18}]
FADEIN = [{'tone': [0, 0, 0, 0, 18]}, {'wait': 18}]


# ---- 420: Underveil — Maren's welcome & Nyx's shelter / the Ruin gauntlet (Scene 16.1) ------------------------------
def underveil():
    canon = [
        N('Narration', "Maren stands beneath the bioluminescent lantern-tier archway alongside Warden Nyx."),
        IF('pf_chose?(:ch6_mirefen_strike, :strike) || pf_chose?(:ch6_mirefen_strike, :third_road)',
           [P('MAREN', 'happy', "Look who dropped down the Hanging Stair! Welcome to Nadir's safe-house, \\PN—beds and supplies are on the house!")],
           [P('MAREN', 'angry', "Only reason I'm letting a Crownhaven lapdog past my lanterns is Nyx vouched for you. Don't push it.")]),
        P('NYX', 'serious', "Save the history lesson—we've got a live break-in at the Drowned Cathedral!"),
        P('NYX', 'angry', "Vex cut ties with Orin's Directorate an hour ago. He's raiding our Dread Plate to buy his own way out of Velmora!"),
        SETV(1),
    ]
    ruin = [
        IF('!pfm?(:rb_ch16_ruin_g1)', [
            N('Narration', "The flooded stone steps are lit by four opposing silhouettes standing shoulder-to-shoulder: Reid, Tessa, Mila, and Roman—with Roman stepping cleanly in front of the other three!"),
            P('ROMAN', 'serious', "Hold the line behind me, all three of you. If \\PN wants the Dread Plate, they're carving through us first."),
            P('REID', 'sad', "\\PN... please. One last time—stop before there's nothing left of us to save!"),
            P('TESSA', 'angry', "Save your breath, Reid! Look at their eyes—they aren't listening anymore!"),
            P('MILA', 'serious', "Together, then. Just like we should've fought from the start!"),
            IF('setBattleRule("field", :NEW_MOON); TrainerBattle.start(:RIVAL_ROMAN, "Roman", 5, :RIVAL_TESSA, "Tessa", 3)',
               [S('pfm_set(:rb_ch16_ruin_g1)'), S('$player.heal_party')]),
        ]),
        IF('pfm?(:rb_ch16_ruin_g1)', [
            IF('setBattleRule("field", :NEW_MOON); TrainerBattle.start(:RIVAL_REID, "Reid", 4, :RIVAL_MILA, "Mila", 2)', [
                P('ROMAN', 'angry', "...Get back to Crownhaven... warn Harlan and Orin..."),
                N('Narration', "You walk past all four fallen rivals into the Drowned Cathedral and claim the Dread Plate!"),
                SETV(2),
            ]),
        ]),
    ]
    scene = [IF('$game_variables[165] == 0', [IF(RUIN, ruin, canon)])]
    t = strips('RB Lantern-tier arch', [(x, 18) for x in (20, 21, 22, 23)], CH16, scene)
    for e in t:
        e['pages'].append(page([], cond=AT(1), through=True))

    octave = [IF('pfm?(:rb_octave7_done)',
                 [N('Octave Singer (Moon)', "Seven voices sung. The last Octave waits where the Gloamwood thins—listen for it.")],
                 [N('Octave Singer (Moon)', "Under the city the moon never sets. Can your team keep time with my Umbreon in the dark?"),
                  CH(['Accept the Moon test.', 'Not yet.'],
                     [[IF('Prismfall::Reboot.wild_pair([[:UMBREON, 84, 0]], :NEW_MOON)',
                          [N('Octave Singer (Moon)', "A perfect moonlit tempo! The Octave's seventh voice owes you its stone."),
                           S('PrismfallMaps.flags[:octave_eevee_awarded] ? pbReceiveItem(:MOONSTONE) : Prismfall::Reboot.octave_bank(7, :MOONSTONE)'),
                           IF('!PrismfallMaps.flags[:octave_eevee_awarded]',
                              [N('Octave Singer (Moon)', "I've banked it with the Frost singer in Gravenmoor. Finish the sixth voice and it's yours.")]),
                           S('pfm_set(:rb_octave7_done)')],
                          [N('Octave Singer (Moon)', "The dark outlasted you. Rest your team and try again.")])],
                      []], cancel=1)])]
    return [
        ev('RB Maren (Lantern tiers)', (20, 16), page([]), page(scene, 'MAREN', 'down', cond=CH16), page(HIDE, cond=AT(1))),
        ev('RB Nyx (Lantern tiers)', (22, 16), page([]), page(scene, 'NYX', 'down', cond=CH16), page(HIDE, cond=AT(1))),
        ev('RB Octave #7 (Moon)', (28, 30), page([]), page(octave, 'OCTAVE_SINGER', 'down', cond=CH16)),
    ] + t


# ---- 429: Drowned Cathedral of Aurel — Vex's rogue final stand (Scene 16.2) -----------------------------------------
def drowned_cathedral():
    scene = [IF('$game_variables[165] == 1 && !' + RUIN, [
        N('Narration', "Vex stands atop the sunken altar beside a cracked siphon box, wild-eyed and cornered as Nyx closes the south arch behind you."),
        P('VEX', 'angry', "Stay back, both of you! Orin's Crucible doesn't have a seat for a street fixer once the Plates are locked!"),
        P('VEX', 'smug', "One Dread Plate buys me passage across the outer sea—and neither of you is taking it off me!"),
        P('NYX', 'serious', "You ran out of tunnels, Vex. Take him down, \\PN!"),
        IF('setBattleRule("field", :NEW_MOON); TrainerBattle.start(:FIXER_VEX, "Vex", 5)', [
            P('VEX', 'panic', "No—no, my team's down! Hey, easy—don't drop me in Nyx's lockup!"),
            P('NYX', 'happy', "You're done running Vex's errands across Velmora. Maren—lock him in the dry cell till the Festival's over."),
        ] + BLACK + [
            MV('RB Vex (Altar)', [{'opacity': 0}]),
        ] + FADEIN + [
            N('Narration', "Vex is gone from the board for good. The Dread Plate stays safe in Underveil."),
            P('NYX', 'happy', "Clean finish, \\PN. Step into Underveil Gym for Badge Sixteen—and Warden Brann's waiting outside with forged steel for your wrist!"),
            SETV(2),
        ]),
    ])]
    t = strips('RB Sunken nave', [(x, 16) for x in (15, 16, 17, 18)], AT(1), scene)
    for e in t:
        e['pages'].append(page([], cond=AT(2), through=True))
    return [
        ev('RB Vex (Altar)', (17, 14), page([]), page(scene, 'VEX', 'down', cond=AT(1)), page(HIDE, cond=AT(2))),
        ev('RB Nyx (Cathedral)', (16, 17), page([]), page([P('NYX', 'serious', "Vex is up on the altar. I've got the south arch—go!")], 'NYX', 'up', cond=AT(1)), page(HIDE, cond=AT(2))),
    ] + t


# ---- 433: Underveil Gym — Brann's Mega Ring & the end-of-Act-IV Plates ledger ---------------------------------------
def underveil_gym():
    scene = [IF('$game_variables[165] == 3', [
        N('Narration', "Warden Brann is waiting by the Gym doors, a small iron box in his scarred hands."),
        P('BRANN', 'happy', "Sixteen badges' worth of grit. Hold out your wrist, \\PN—this one I forged for you."),
        S('Prismfall::Trials.complete(:AS_FORGE_REMEMBERS, nil, false) rescue nil'),
        S('pbReceiveItem(:MEGARING) if !$bag.has?(:MEGARING)'),
        IF('Prismfall::Tallies.ignition?', [
            'WARNING: Eight or more Type Plates have reached Crownhaven. The Bound Jewel is about to fire before you ever reach Gloaming—this is an Earned Game Over.',
            SE('Anim/HyperBeam'), {'wait': 20},
            N('Narration', "A blinding pillar of white-gold energy tears skyward from Crownhaven on the distant horizon—the Crucible fires early!"),
            S('Prismfall.game_over(:GO_RB_CRUCIBLE_EARLY)'),
        ], [
            S('pfm_card(:PF_RB_ACT4_END, "END OF ACT IV", "The Mirror Underground & The Crucible")'),
            SETV(4),
            {'var': ['STORY_ACT', 5]},
            {'var': ['STORY_CHAPTER', 17]},
        ]),
    ])]
    return [
        ev('RB Brann (Underveil Gym)', (11, 10), page([]),
           page(scene, 'BRANN', 'down', cond=AT(3), trigger='autorun'),
           page(HIDE, cond=AT(4))),
    ]


def main():
    SL.patch('420_underveil.yaml', 420, underveil(), tag=TAG)
    SL.patch('429_drowned_cathedral.yaml', 429, drowned_cathedral(), tag=TAG)
    SL.patch('433_underveil_gym_433.yaml', 433, underveil_gym(), tag=TAG)
    print('story_reboot_ch16: 420, 429, 433 patched cleanly')


if __name__ == '__main__':
    main()
