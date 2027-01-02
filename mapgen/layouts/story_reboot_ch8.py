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
from story_reboot_ch13 import SHAKE, FLASH, BUBBLE, TURN, WALK, extra      # the stage business

TAG = 'reboot_ch8'
STEP = 'RB_CH8_STEP'
NAMES.update({'HOLLIS': 'Commander Hollis', 'KAITO': 'Kaito', 'REID': 'Reid', 'ILANA': 'Ilana', 'TESSA': 'Tessa'})


def SETV(n): return {'var': [STEP, n]}
def AT(n): return {'var': [STEP, n]}            # page condition: RB_CH8_STEP >= n
CH8 = {'var': ['STORY_CHAPTER', 8]}
NIGHT = {'tone': [-72, -72, -48, 32, 16]}
CLEAR = {'tone': [0, 0, 0, 0, 20]}


# ---- 260: Ironreach — Kaito & Commander Hollis (Scene 8.1) ---------------------------------------------------------
KAITO_I, HOLLIS_I = 'RB Kaito (Ironreach)', 'RB Hollis (Ironreach)'
MINERS, ESCORT = ['RB Miner %d (Ironreach)' % i for i in (1, 2)], ['RB Trooper %d (Ironreach)' % i for i in (1, 2)]


def ironreach():
    scene = [IF('$game_variables[157] == 0', [
        *WALK(33, 14, 'up', first='x'), {'wait': 6},
        P('HOLLIS', 'neutral', "Warden Kaito. Under Crownhaven's Emergency Charter, the Directorate is inspecting every deep-shaft Plate."),
        N('Commander Hollis', "Your signature on this transfer ledger saves everyone ink, delay, and unnecessary friction."),
        SE('GUI storage put down'), MV(HOLLIS_I, ['left', 'wait 12']), {'wait': 14},                # he holds it out. Nobody takes it
        *[MV(n, ['through_on', 'wait %d' % (4 * i), {'opacity': 130}, 'down', {'opacity': 255}, 'turn_right'], wait=False) for i, n in enumerate(MINERS)], SE('Mining hammer'), {'waitmove': True},
        P('KAITO', 'serious', "My miners cut these shafts by lantern-light, Commander. Three generations of Ironreach bone in this rock."),
        N('Kaito', "No outside boots ride my cage down to the Fist Plate without my seal—and my hand isn't signing."),
        P('HOLLIS', 'deadpan', "A stirring speech, Warden. Unfortunately, your seal answers to the Festival Council, not sentiment."),
        MV(HOLLIS_I, ['dir_fix_on', 'right', 'dir_fix_off']), SE('GUI storage pick up'), {'wait': 6},
        N('Commander Hollis', "You have forty-eight hours to reconsider before my engineers bring their own keys."),
        TURN(HOLLIS_I, 'face_player'),
        P('HOLLIS', 'neutral', "Ah—\\PN. Clean footwork in Lumen. Keep your paperwork current; the Mandate moves quickly."),
        MV(HOLLIS_I, ['through_on', 'right', 'down 4', {'opacity': 0}], wait=False), *[MV(n, ['through_on', 'wait %d' % (6 + 4 * i), 'left', 'down 4', {'opacity': 0}], wait=(i == 1)) for i, n in enumerate(ESCORT)],
        {'waitmove': True}, *[MV(n, ['turn_down', 'wait 6', 'up', {'opacity': 0}], wait=False) for n in MINERS], TURN(KAITO_I, 'face_player'),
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
    t = strips('RB Kaito Hollis trigger', [(x, 14) for x in range(31, 43)], CH8, scene)             # from the rock on the west to the rock on the east: the forecourt is wider than it was
    for e in t:
        e['pages'].append(page([], cond=AT(1), through=True))
    return [
        ev('RB Kaito (Ironreach)', (32, 13), page([], 'KAITO', 'down'), page(scene, 'KAITO', 'right', cond=CH8), page(HIDE, cond=AT(1))),
        ev('RB Hollis (Ironreach)', (34, 13), page([]), page(scene, 'HOLLIS', 'left', cond=CH8), page(HIDE, cond=AT(1))),
        extra(MINERS[0][3:], (31, 12), 'trainer_HIKER', 'down', CH8, AT(1)), extra(MINERS[1][3:], (33, 11), 'trainer_ENGINEER', 'down', CH8, AT(1)),
        extra(ESCORT[0][3:], (36, 13), 'trainer_MERIDIAN_AGENT_M', 'left', CH8, AT(1), hidden=False), extra(ESCORT[1][3:], (36, 14), 'trainer_MERIDIAN_AGENT_F', 'left', CH8, AT(1), hidden=False),
        ev('RB Gym 8 gate', (21, 36), page(gym_shut, cond=CH8, trigger='touch', through=True), page([], cond=AT(1), through=True)),
    ] + t


# ---- 635: The Ironway Ore-Bridge — Night Rain Climax (Scene 8.3) & Signal Box --------------------------------------
LAMP = 'RB Signal lantern (Bridge)'            # Kaito's, on the corner of the middle pier. It's what fetches his patrol


def ore_bridge():
    turn_in = [
        S('pf_choose(:ch8_reids_bridge, :turn_in)'),
        SE('Switch'), MV(LAMP, [{'opacity': 70}, 'wait 4', {'opacity': 255}, 'wait 4', {'opacity': 70}, 'wait 4', {'opacity': 255}]),      # dark, light, dark, light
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
        P('TESSA', 'angry', '"Just Directorate scouts," huh? Don\'t lie to my face, \\PN. I saw Reid\'s orange jacket from the treeline.'),
        P('TESSA', 'sad', "You saved the Fist Plate—I'll grant you that. And you let the thief slip away because he's your friend."),
        P('TESSA', 'serious', "We'll still move north to Verdance. Just don't think I'm forgetting what you hid from me tonight."),
    ]
    let_cross = [
        S('pf_choose(:ch8_reids_bridge, :let_cross)'),
        *WALK(27, 13, 'left'), SE('Anim/metal'), MV(LAMP, ['through_on', {'jump': [0, -2]}, {'opacity': 0}]), SE('Anim/Water3'),
        {'tone': [-100, -100, -72, 36, 8]}, {'wait': 12}, TURN('RB Reid (Bridge)', 'up'), {'wait': 8}, TURN('RB Reid (Bridge)', 'right'),
        P('REID', 'shocked', "You kicked the signal lantern over the rail?! You're really making me own this myself..."),
        P('ILANA', 'happy', "Pragmatic. Even you can read a failing grid when it's staring you in the face, \\PN."),
        N('Ilana', "Lumen's south wards will have steady light by sunrise. Come, Reid—we have work up north."),
        P('REID', 'sad', "...Tell Mina I'm okay, \\PN. Tell her I'm fixing this from inside—even if you hate me for it."),
        MV('RB Reid (Bridge)', ['right', 'right', 'right', {'opacity': 0}]),
        MV('RB Ilana (Bridge)', ['right', 'right', 'right', {'opacity': 0}]),
        P('TESSA', 'angry', "You cut Kaito's alarm on purpose?! You just handed her Ironreach's Plate on a silver tray!"),
        P('TESSA', 'angry', "And Reid walked off WITH her?! What the hell is wrong with you, \\PN?!"),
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
        # She's wrong, and she doesn't know it. Orin's core is going to draw on Antumbra, which is where she's from (story/00, section 4)
        SE('PC access'), TURN('RB Ilana (Bridge)', 'right'),
        P('ILANA', 'serious', "Solis's load curve, Phase One. It draws on Zenith and Elowen. The outer towns stay untouched."),
        P('ILANA', 'neutral', "Not a volt off Antumbra's seam, either. I had that clause in writing before I signed on."),
        P('REID', 'serious', "She let me read it, \\PN! All of it! If those numbers check out, Lumen stops freezing!"),
        S('pfm_set(:rb_ilana_ch8_seen)'),
        P('REID', 'panic', "And I can't keep trailing two towns behind you like a shadow, \\PN! Just once, let me fix something!"),
        P('REID', 'sad', "Please... don't look at me like a stranger. Tell me what you're going to do."),
        S('Prismfall::StageTableau.hide'),
        CH(["Turn Reid in — stop the handoff",
            "Cover for Reid — tell him to vanish",
            "Put out the signal lantern and let Reid cross",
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
        extra(LAMP[3:], (26, 13), 'pf_road_lantern_lit', 'down', AT(2), AT(3), hidden=False),
    ] + t


def main():
    SL.patch('260_ironreach.yaml', 260, ironreach(), tag=TAG)
    SL.patch('635_ironway_ore_bridge.yaml', 635, ore_bridge(), tag=TAG)
    print('story_reboot_ch8: 260, 635 patched cleanly')


if __name__ == '__main__':
    main()
