"""Story reboot, Chapter 8 "Reid's Bridge" (Act II Climax): story/57_REBOOT_SCRIPT_CH8.md on the maps.

Every event here is named "RB ..." and only exists on a save with S195 REBOOT_ACT1 on (plugins/Prismfall Core/
053_StoryReboot.rb).

Steps (V157 RB_CH8_STEP, Cap 55, Kaito Gym 8):
  0 Ironreach (260): Kaito & Commander Hollis at Pit Arch                                           -> 1 (Gym 8 opens)
  1 Ironreach Gym 8 (274, Kaito): badge hook in 053_StoryReboot.rb                                  -> 2
  2 The Ironway Ore-Bridge (635): Night Rain Climax, StageTableau("pf_stage_ch08_ore_bridge"),
    :ch8_reids_bridge (:turn_in / :cover / :let_cross), END OF ACT II                               -> 3 (V101=3, V102=9)

Side content:
  - Ironway Signal-Box Mystery on Map 635 [41, 11] (post-climax: Metal Coat + TM73 Thunder Wave).

    python3 -I layouts/story_reboot_ch8.py && python3 -I build.py 260 635 --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import P, N, S, IF, CH, MV, SE, HIDE, BACK, page, ev, strips, NAMES

TAG = 'reboot_ch8'
STEP = 'RB_CH8_STEP'
NAMES.update({'HOLLIS': 'Commander Hollis', 'KAITO': 'Kaito', 'REID': 'Reid', 'ILANA': 'Ilana', 'TESSA': 'Tessa'})


def SETV(n): return {'var': [STEP, n]}
def AT(n): return {'var': [STEP, n]}            # page condition: RB_CH8_STEP >= n
CH8 = {'var': ['STORY_CHAPTER', 8]}
NIGHT = {'tone': [-72, -72, -48, 32, 16]}
CLEAR = {'tone': [0, 0, 0, 0, 20]}


# ---- 260: Ironreach — Kaito & Commander Hollis (Scene 8.1) ---------------------------------------------------------
def ironreach():
    scene = [IF('$game_variables[157] == 0', [
        P('HOLLIS', 'neutral', "Warden Kaito. Crownhaven's Emergency Charter authorizes Directorate inspection of all deep-shaft Plates."),
        P('KAITO', 'serious', "My miners dug these shafts with their own backs, Commander. No outside boots go down without my seal."),
        P('HOLLIS', 'deadpan', "Your seal answers to the Festival Council, Warden. You have forty-eight hours to reconsider."),
        N('Commander Hollis', "Ah—\\PN. Good form in Lumen. Keep your paperwork current; the Mandate moves quickly."),
        MV('RB Hollis (Ironreach)', ['down', 'down', 'down', {'opacity': 0}]),
        P('KAITO', 'serious', "Polite soldiers are the most dangerous kind. They never raise their voice while they lock the gate."),
        P('KAITO', 'happy', "Come into the Iron Pit, \\PN. Let's see if your stance holds better than Hollis's paperwork!"),
        SETV(1),
    ])]
    gym_shut = [
        N('Pit Foreman', "Warden Kaito's dealing with a Crownhaven Commander by the Pit Forecourt right now."),
        BACK,
    ]
    t = strips('RB Kaito Hollis trigger', [(x, 14) for x in range(32, 36)], CH8, scene)
    for e in t:
        e['pages'].append(page([], cond=AT(1), through=True))
    return [
        ev('RB Kaito (Ironreach)', (32, 13), page([], 'KAITO', 'down'), page(scene, 'KAITO', 'down', cond=CH8), page(HIDE, cond=AT(1))),
        ev('RB Hollis (Ironreach)', (34, 13), page([]), page(scene, 'HOLLIS', 'down', cond=CH8), page(HIDE, cond=AT(1))),
        ev('RB Gym 8 gate', (21, 36), page(gym_shut, cond=CH8, trigger='touch', through=True), page([], cond=AT(1), through=True)),
    ] + t


# ---- 635: The Ironway Ore-Bridge — Night Rain Climax (Scene 8.3) & Signal Box --------------------------------------
def ore_bridge():
    turn_in = [
        S('pf_choose(:ch8_reids_bridge, :turn_in)'),
        P('REID', 'angry', "...Yeah. Should've known. Golden rookie never bends, even for the guy who walked off the ferry with you!"),
        P('ILANA', 'neutral', "Pity. Keep the codes, Warden's pet."),
        MV('RB Reid (Bridge)', ['left', 'left', 'left', 'left', {'opacity': 0}]),
        MV('RB Ilana (Bridge)', ['right', 'right', 'right', {'opacity': 0}]),
        P('TESSA', 'sad', "That hurt to watch, \\PN... but you didn't lie to save a friend's pride. I respect that."),
    ]
    cover = [
        S('pf_choose(:ch8_reids_bridge, :cover)'),
        P('REID', 'shocked', "You're—covering for me?! Why?!"),
        P('REID', 'sad', "...I owe you everything, \\PN. Next time you see me, I'll earn it back. I swear!"),
        MV('RB Reid (Bridge)', ['left', 'left', 'left', 'left', {'opacity': 0}]),
        MV('RB Ilana (Bridge)', ['right', 'right', 'right', {'opacity': 0}]),
        P('TESSA', 'angry', '"Just Directorate scouts," huh? Don\'t lie to my face, \\PN. I saw Reid\'s scarf from the treeline.'),
        P('TESSA', 'serious', "We'll keep moving north to Verdance. But don't think I'm forgetting you hid that from me."),
    ]
    let_cross = [
        S('pf_choose(:ch8_reids_bridge, :let_cross)'),
        P('ILANA', 'happy', "Pragmatic. Lumen's south wards will have light by sunrise. Come, Reid."),
        P('REID', 'sad', "...Tell Mina I'm okay, \\PN. I'll fix this from inside."),
        MV('RB Reid (Bridge)', ['right', 'right', 'right', {'opacity': 0}]),
        MV('RB Ilana (Bridge)', ['right', 'right', 'right', {'opacity': 0}]),
        P('TESSA', 'angry', "You just let her walk off with Ironreach's Fist Plate codes?! What is WRONG with you?!"),
    ]

    climax = [IF('$game_variables[157] == 2', [
        NIGHT, S('$game_screen.weather(:Rain, 6, 12)'),
        S('Prismfall::StageTableau.show("pf_stage_ch08_ore_bridge", 2.4)'),
        P('REID', 'shocked', "\\PN?! Wait—stop! It's not what it looks like—"),
        P('ILANA', 'neutral', "Calm down, Reid. Let your friend decide whether they care more about rules or Lumen's grid."),
        P('REID', 'sad', "Look, Ilana promised the Fist Plate power restores Lumen's south wards—Mina's whole block is still on backup lamps!"),
        P('REID', 'panic', "And I'm tired of losing to you, \\PN! Please—don't look at me like that!"),
        S('Prismfall::StageTableau.hide'),
        CH(["Turn Reid in — stop the handoff (Save Fist Plate)",
            "Cover for Reid — tell him to vanish (Save Fist Plate)",
            "Let Reid cross to Ilana (Fist Plate Lost)"],
           [turn_in, cover, let_cross], cancel=0),
        S('$game_screen.weather(:None, 0, 16)'), CLEAR,
        S('pfm_card(:PF_RB_ACT2_END, "END OF ACT II", "Fault Lines")'),
        SETV(3),
        {'var': ['STORY_ACT', 3]},
        {'var': ['STORY_CHAPTER', 9]},
    ])]

    sig_box = [IF('pfm?(:rb_ch8_sigbox_done)',
                  ['The quarry signal box clicks cleanly on its backup relay.'],
                  ['Ilana\'s brass frequency cipher is still jammed inside the relay housing!',
                   S('pbReceiveItem(:METALCOAT)'),
                   S('pbReceiveItem(:TM73)'),
                   S('pfm_set(:rb_ch8_sigbox_done)')])]

    t = strips('RB Bridge climax', [(27, y) for y in range(13, 18)], AT(2), climax)
    for e in t:
        e['pages'].append(page([], cond=AT(3), through=True))
    return [
        ev('RB Reid (Bridge)', (23, 15), page([]), page(climax, 'REID', 'right', cond=AT(2)), page(HIDE, cond=AT(3))),
        ev('RB Ilana (Bridge)', (25, 15), page([]), page(climax, 'ILANA', 'left', cond=AT(2)), page(HIDE, cond=AT(3))),
        ev('RB Tessa (Treeline)', (8, 10), page([]), page([], 'TESSA', 'right', cond=AT(2)), page(HIDE, cond=AT(3))),
        ev('RB Quarry Signal Box', (42, 11), page([]), page(sig_box, cond=AT(3))),
    ] + t


def main():
    SL.patch('260_ironreach.yaml', 260, ironreach(), tag=TAG)
    SL.patch('635_ironway_ore_bridge.yaml', 635, ore_bridge(), tag=TAG)
    print('story_reboot_ch8: 260, 635 patched cleanly')


if __name__ == '__main__':
    main()
