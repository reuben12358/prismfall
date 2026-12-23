"""Story reboot, Chapter 8 "Reid's Bridge" (Act II Climax): story/57_REBOOT_SCRIPT_CH8.md on the maps.

Every event here is named "RB ..." and only exists on a save with S195 REBOOT_ACT1 on (plugins/Prismfall Core/
053_StoryReboot.rb).

Steps (V157 RB_CH8_STEP, Cap 55, Kaito Gym 8):
  0 Ironreach (260): Kaito & Commander Hollis at Pit Arch                                           -> 1 (Gym 8 opens)
  1 Ironreach Gym 8 (274, Kaito): badge hook in 053_StoryReboot.rb                                  -> 2
  2 The Ironway Ore-Bridge (635): Night Rain Climax, StageTableau("pf_stage_ch08_ore_bridge"),
    :ch8_reids_bridge (:turn_in / :cover / :let_cross + Choice GO :GO_RB_BRIDGE_LEAP), END OF ACT II -> 3 (V101=3, V102=9)

Side content:
  - Ironway Signal-Box Mystery on Map 635 [42, 11] (post-climax: Metal Coat + TM73 Thunder Wave).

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
        P('HOLLIS', 'neutral', "Warden Kaito. Under Crownhaven's Emergency Charter, the Directorate is inspecting every deep-shaft Plate."),
        N('Commander Hollis', "Your signature on this transfer ledger saves everyone ink, delay, and unnecessary friction."),
        P('KAITO', 'serious', "My miners cut these shafts by lantern-light, Commander. Three generations of Ironreach bone in this rock."),
        N('Kaito', "No outside boots ride my cage down to the Fist Plate without my seal—and my hand isn't signing."),
        P('HOLLIS', 'deadpan', "A stirring speech, Warden. Unfortunately, your seal answers to the Festival Council, not sentiment."),
        N('Commander Hollis', "You have forty-eight hours to reconsider before my engineers bring their own keys."),
        P('HOLLIS', 'neutral', "Ah—\\PN. Clean footwork in Lumen. Keep your paperwork current; the Mandate moves quickly."),
        MV('RB Hollis (Ironreach)', ['down', 'down', 'down', {'opacity': 0}]),
        P('KAITO', 'serious', "Polite soldiers are the most dangerous kind, \\PN. They never raise their voice while they bolt the gate."),
        N('Kaito', "When paper doesn't open a shaft, folks like Hollis send someone quieter after sundown."),
        P('KAITO', 'happy', "Come down into the Iron Pit. Let's see if your stance holds firmer than Hollis's charter!"),
        SETV(1),
    ])]
    gym_shut = [
        N('Pit Foreman', "Warden Kaito's standing toe-to-toe with a Crownhaven Commander by the Pit Forecourt right now."),
        N('Pit Foreman', "Head north to the Pit Arch first—the Iron Pit opens as soon as that brass-coat clears out."),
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
        P('REID', 'shocked', "...You're really flagging Kaito's lanterns? On ME?"),
        P('REID', 'angry', "Yeah. Should've known. Golden rookie never bends—not even for the guy off Ferrow's ferry!"),
        P('REID', 'sad', "Fine. Keep your precious rail key. Keep your clean hands and your eight shiny badges."),
        P('ILANA', 'neutral', "Pity. Miners' lanterns on the east span—we're out of time. Keep the codes, Warden's pet."),
        N('Ilana', "Remember this rain the next time Lumen's south clinics go dark."),
        MV('RB Reid (Bridge)', ['left', 'left', 'left', 'left', {'opacity': 0}]),
        MV('RB Ilana (Bridge)', ['right', 'right', 'right', {'opacity': 0}]),
        P('TESSA', 'sad', "...I heard every word from the treeline, \\PN. That must have felt like swallowing glass."),
        P('TESSA', 'serious', "You kept Ironreach's Fist Plate out of Orin's hands—and you didn't lie to save a friend's pride."),
        N('Tessa', "I respect what that cost you tonight. Come on—Verdance is north, and the Mandate's already moving."),
    ]
    cover = [
        S('pf_choose(:ch8_reids_bridge, :cover)'),
        SE('Switch'),
        P('REID', 'shocked', "You knocked the key clear—and you're shoving ME into the fog?! Why?!"),
        P('ILANA', 'smug', "How touching. Loyalty without conviction—Director Orin will enjoy hearing about this bridge."),
        P('REID', 'sad', "...\\PN, I swear on Mina's name—I won't waste this. Next time you see me, I'll earn it back!"),
        MV('RB Reid (Bridge)', ['left', 'left', 'left', 'left', {'opacity': 0}]),
        MV('RB Ilana (Bridge)', ['right', 'right', 'right', {'opacity': 0}]),
        P('TESSA', 'angry', '"Just Directorate scouts," huh? Don\'t lie to my face, \\PN. I saw Reid\'s red scarf from the treeline.'),
        P('TESSA', 'sad', "You saved the Fist Plate—I'll grant you that. And you let the thief slip away because he's your friend."),
        P('TESSA', 'serious', "We'll still move north to Verdance. Just don't think I'm forgetting what you hid from me tonight."),
    ]
    let_cross = [
        S('pf_choose(:ch8_reids_bridge, :let_cross)'),
        P('REID', 'shocked', "...You're lowering your hand? You're not stopping me?"),
        P('ILANA', 'happy', "Pragmatic. Even you can read a failing grid when it's staring you in the face, \\PN."),
        N('Ilana', "Lumen's south wards will have steady light by sunrise. Come, Reid—we have work up north."),
        P('REID', 'sad', "...Tell Mina I'm okay, \\PN. Tell her I'm fixing this from inside—even if you hate me for it."),
        MV('RB Reid (Bridge)', ['right', 'right', 'right', {'opacity': 0}]),
        MV('RB Ilana (Bridge)', ['right', 'right', 'right', {'opacity': 0}]),
        P('TESSA', 'angry', "You just stood there?! You let her walk off with Ironreach's Fist Plate codes?!"),
        P('TESSA', 'shocked', "And Reid crossed over WITH her?! What is WRONG with you, \\PN?!"),
        P('TESSA', 'serious', "I'm heading north to Verdance to warn Juno myself. Catch up if you remember whose side you're on!"),
    ]
    bridge_leap = [
        SE('Player jump'),
        P('REID', 'panic', "\\PN—NO! That outer iron truss is rusted clean through—!"),
        P('ILANA', 'shocked', "Step back from the stay-cable—!"),
        SE('Anim/Thunder1'), {'wait': 12},
        SE('Earth4'), {'wait': 10},
        SE('Player fall'),
        P('TESSA', 'panic', "\\PN!! Grab the rail—HOLD ON—!"),
        S('$game_screen.weather(:None, 0, 16)'), CLEAR,
        S('Prismfall.game_over(:GO_RB_BRIDGE_LEAP)'),
    ]

    climax = [IF('$game_variables[157] == 2', [
        NIGHT, S('$game_screen.weather(:Rain, 6, 12)'),
        S('Prismfall::StageTableau.show("pf_stage_ch08_ore_bridge", 2.4)'),
        P('REID', 'shocked', "\\PN?! Wait—stop! Take your hand off your belt—it's not what it looks like!"),
        P('ILANA', 'neutral', "Lower your voice, Reid. Rain carries sound straight up to the treeline."),
        N('Ilana', "Good evening, \\PN. Let's see whether you care more about Warden rules or Lumen's grid."),
        P('REID', 'sad', "Listen to me! Lumen's south wards are STILL on dying cells—Mina's block went dark twice this week!"),
        P('REID', 'angry', "Ilana swore the Fist Plate's charge stabilizes the whole south grid by sunrise—nobody in Ironreach gets hurt!"),
        P('ILANA', 'happy', "Precisely. One brass cipher, zero casualties, and warm lamps on your friend's street."),
        P('REID', 'panic', "And I can't keep trailing two towns behind you like a shadow, \\PN! Just once, let me fix something!"),
        P('REID', 'sad', "Please... don't look at me like a stranger. Tell me what you're going to do."),
        S('Prismfall::StageTableau.hide'),
        CH(["Turn Reid in — stop the handoff",
            "Cover for Reid — tell him to vanish",
            "Let Reid cross to Ilana",
            "Vault the broken iron truss to snatch the cipher yourself"],
           [turn_in, cover, let_cross, bridge_leap], cancel=0),
        S('$game_screen.weather(:None, 0, 16)'), CLEAR,
        S('pfm_card(:PF_RB_ACT2_END, "END OF ACT II", "Fault Lines")'),
        SETV(3),
        {'var': ['STORY_ACT', 3]},
        {'var': ['STORY_CHAPTER', 9]},
    ])]

    sig_box = [IF('pfm?(:rb_ch8_sigbox_done)',
                  ['The quarry signal box clicks cleanly on its backup relay.'],
                  [IF('pf_chose?(:ch8_reids_bridge, :let_cross)', ["There's an empty slot in the relay housing, where a cipher was. Somebody left their tools."],
                      ['Ilana\'s brass frequency cipher is still jammed inside the relay housing!']),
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
