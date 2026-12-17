"""Story reboot, Chapter 9 "The Siege of Verdance": story/58_REBOOT_SCRIPT_CH9.md on the maps.

Every event here is named "RB ..." and only exists on a save with S195 REBOOT_ACT1 on (plugins/Prismfall Core/
053_StoryReboot.rb).

Steps (V158 RB_CH9_STEP, Cap 59, Juno Gym 9):
  0 The Rootdeep (680): Rook's Mandate Proclamation & Rotom Catalog (:ROTOMCATALOG) call            -> 1
  1 Verdance (280): Two-Front Siege Choice (:ch9_siege -> :vault vs COMMANDER_HOLLIS 1 OR
    :gates vs RIVAL_ROMAN 2)                                                                        -> 2 (Gym 9 opens)
  2 Verdance Gym 9 (293, Juno): badge hook in 053_StoryReboot.rb                                    -> 3 (V102 = 10)

    python3 -I layouts/story_reboot_ch9.py && python3 -I build.py 680 280 --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import P, N, S, IF, CH, MV, SE, HIDE, BACK, page, ev, strips, NAMES

TAG = 'reboot_ch9'
STEP = 'RB_CH9_STEP'
NAMES.update({'ROOK': 'Rook', 'TESSA': 'Tessa', 'JUNO': 'Juno', 'HOLLIS': 'Commander Hollis', 'ROMAN': 'Roman'})


def SETV(n): return {'var': [STEP, n]}
def AT(n): return {'var': [STEP, n]}            # page condition: RB_CH9_STEP >= n
CH9 = {'var': ['STORY_CHAPTER', 9]}


# ---- 680: The Rootdeep — Mandate Proclamation & Rotom Catalog Call (Scene 9.1) -------------------------------------
def rootdeep():
    call = [IF('$game_variables[158] == 0', [
        SE('Phone'),
        P('ROOK', 'serious', "\\PN—keep moving! Orin just pushed an Emergency Containment Mandate through the Festival Council!"),
        P('ROOK', 'angry', "Directorate troops walked straight into Briarwick this morning and boxed up Tamsin's Insect Plate!"),
        N('Rook', "Commander Hollis is already marching into Verdance for the Meadow Plate—and Roman's riding flank!"),
        P('ROOK', 'happy', "Oh—and I beamed the Rotom Catalog over your signal! My Arcade buddy wants to help out!"),
        S('pbReceiveItem(:ROTOMCATALOG) if !$bag.has?(:ROTOMCATALOG)'),
        P('TESSA', 'serious', "Briarwick's Insect Plate is gone... and Juno's holding Verdance right now! Let's run!"),
        SETV(1),
    ])]
    return [
        ev('RB Mandate Call', (2, 1),
           page([]),
           page(call, cond=CH9, trigger='autorun'),
           page(HIDE, cond=AT(1))),
    ]


# ---- 280: Verdance — Two-Front Siege Choice (:ch9_siege, Scene 9.2) ------------------------------------------------
def verdance():
    vault_branch = [
        S('pf_choose(:ch9_siege, :vault)'),
        P('HOLLIS', 'neutral', "Stand aside, \\PN. Under Emergency Mandate Four, this Plate transfers to Crownhaven custody."),
        P('HOLLIS', 'serious', "...Very well. Show me what eight badges look like."),
        IF('setBattleRule("field", :FOREST); TrainerBattle.start(:COMMANDER_HOLLIS, "Hollis", 1)', [
            P('HOLLIS', 'deadpan', "Impressive discipline. Mandate units—withdraw from the vault. We do not waste lives on a stalemate."),
            MV('RB Hollis (Siege)', ['down', 'down', {'opacity': 0}]),
            P('JUNO', 'sad', "The east gate stonework took a beating from Roman's squad, \\PN... but the Meadow Plate is SAFE!"),
            P('JUNO', 'serious', "Either way, I'm Verdance's Warden now. Meet me inside Verdance Gym—earn Badge Nine cleanly!"),
            SETV(2),
        ]),
    ]
    gates_branch = [
        S('pf_choose(:ch9_siege, :gates)'),
        P('ROMAN', 'smug', "Look who chose the crowd over the stone. Fine by me—let's see if you learned anything since Duneholt!"),
        IF('setBattleRule("field", :CITY); TrainerBattle.start(:RIVAL_ROMAN, "Roman", 2)', [
            P('ROMAN', 'angry', "Tch! Fine—the gate's yours! Hold your breath and look toward the Rootdeep!"),
            MV('RB Roman (Siege)', ['right', 'right', {'opacity': 0}]),
            P('JUNO', 'sad', "Not a single civilian hurt at the gates, \\PN... but Hollis got past me to the Meadow Plate."),
            P('JUNO', 'serious', "Either way, I'm Verdance's Warden now. Meet me inside Verdance Gym—earn Badge Nine cleanly!"),
            SETV(2),
        ]),
    ]
    siege = [IF('$game_variables[158] == 1', [
        P('JUNO', 'angry', "\\PN! Hollis split his column—HE'S pushing into the Rootdeep vault for our Meadow Plate!"),
        P('JUNO', 'panic', "And Roman's leading the Directorate vanguard right against the east Market Gates!"),
        P('JUNO', 'serious', "I can hold one front, you take the other—which one are you holding?!"),
        CH(["Hold the Rootdeep Vault against Hollis (Save Meadow Plate)",
            "Hold the Market Gates against Roman (Save Verdance Gates)"],
           [vault_branch, gates_branch], cancel=0),
    ])]

    t = strips('RB Siege trigger', [(x, 50) for x in range(44, 48)], AT(1), siege)
    for e in t:
        e['pages'].append(page([], cond=AT(2), through=True))
    return [
        ev('RB Juno (Siege)', (46, 48), page([]), page(siege, 'JUNO', 'down', cond=AT(1)), page(HIDE, cond=AT(2))),
        ev('RB Hollis (Siege)', (44, 47), page([]), page([], 'HOLLIS', 'down', cond=AT(1)), page(HIDE, cond=AT(2))),
        ev('RB Roman (Siege)', (47, 47), page([]), page([], 'ROMAN', 'down', cond=AT(1)), page(HIDE, cond=AT(2))),
    ] + t


def main():
    SL.patch('680_the_rootdeep.yaml', 680, rootdeep(), tag=TAG)
    SL.patch('280_verdance.yaml', 280, verdance(), tag=TAG)
    print('story_reboot_ch9: 680, 280 patched cleanly')


if __name__ == '__main__':
    main()
