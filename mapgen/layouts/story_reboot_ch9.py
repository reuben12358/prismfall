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
from story_reboot_ch13 import SHAKE, FLASH, BUBBLE, TURN, WALK, extra      # the stage business

TAG = 'reboot_ch9'
STEP = 'RB_CH9_STEP'
NAMES.update({'ROOK': 'Rook', 'TESSA': 'Tessa', 'JUNO': 'Juno', 'HOLLIS': 'Commander Hollis', 'ROMAN': 'Roman'})


def SETV(n): return {'var': [STEP, n]}
def AT(n): return {'var': [STEP, n]}            # page condition: RB_CH9_STEP >= n
CH9 = {'var': ['STORY_CHAPTER', 9]}


# ---- 680: The Rootdeep — Mandate Proclamation & Rotom Catalog Call (Scene 9.1) -------------------------------------
TESSA_DEEP = 'RB Tessa (Rootdeep)'
# she comes up beside you, on whichever side there's floor
BESIDE_YOU = '''e = $game_map.events[%%EV[%s]%%]
d = [4, 6, 2, 8].find { |k| $game_player.passable?($game_player.x, $game_player.y, k) } || 4
e.moveto($game_player.x + { 4 => -1, 6 => 1 }.fetch(d, 0), $game_player.y + { 2 => 1, 8 => -1 }.fetch(d, 0))''' % TESSA_DEEP


def rootdeep():
    call = [IF('$game_variables[158] == 0', [
        SE('Phone'), {'wait': 10},
        SE('Cries/ROTOM'), BUBBLE('player'), {'wait': 12}, TURN('player', 'down'),
        P('ROOK', 'panic', "Hey—get off the mic, little gremlin! \\PN, can you hear me through the static?!"),
        P('ROOK', 'serious', "Keep moving—don't stop to catch your breath! Orin just rammed an Emergency Mandate through the Council!"),
        P('ROOK', 'angry', "Called a dawn quorum while half the outer delegates were still on the sleepers. Didn't even let them vote!"),
        N('Rook', "Directorate troops walked straight into Briarwick at sunrise and crated up Tamsin's Insect Plate."),
        P('ROOK', 'sad', "Didn't even break a lock—just handed Tamsin a stamped receipt and called it protective custody."),
        N('Rook', "Same in Duneholt. Sahar went for her lunch, and the Earth Plate was gone."),
        IF('pf_chose?(:ch1_tide_stone, :turned_in)', [N('Rook', "And Ebbmouth. Somebody had given them a survey, so they knew where to dig.")]),
        IF('pf_chose?(:ch8_reids_bridge, :let_cross)', [N('Rook', "And Ironreach. They already had the codes.")]),
        P('ROOK', 'serious', "Worse: Commander Hollis is already crossing the Root Road into Verdance for the Meadow Plate!"),
        N('Rook', "And get this—Roman's riding flank on his east column. I don't think he's there for the scenery."),
        P('ROOK', 'happy', "Oh—before my Arcade buddy hijacks the speaker again, I beamed the Rotom Catalog over your signal!"),
        N('Rook', "That third plasma gremlin from Lumen kept pinging your Pokédex. Figure you need the backup more than my tills!"),
        S('pbReceiveItem(:ROTOMCATALOG) if !$bag.has?(:ROTOMCATALOG)'),
        P('ROOK', 'serious', "Give Hollis hell for me, \\PN. And tell Juno Lumen's keeping a lantern lit for Verdance."),
        SE('Phone'), {'wait': 8}, S(BESIDE_YOU), MV(TESSA_DEEP, ['face_player', {'opacity': 90}, 'wait 3', {'opacity': 180}, 'wait 3', {'opacity': 255}]), S('pbTurnTowardEvent($game_player, $game_map.events[%EV[RB Tessa (Rootdeep)]%])'),
        IF('pf_chose?(:ch8_reids_bridge, :let_cross)', [N('Tessa', "I got as far as the Rootdeep on my own. Don't say anything. We'll do this, and then we'll talk about the bridge.")]),
        P('TESSA', 'angry', "Tamsin didn't even get a warning... Orin's done pretending the Festival Council is a partnership."),
        P('TESSA', 'serious', "Juno just stepped into Verdance's mantle, and Hollis is already on her bridge. No detours—let's run!"),
        MV(TESSA_DEEP, ['through_on', {'speed': 5}, 'turn_up', 'up 3', {'opacity': 130}, 'up', {'opacity': 0}]),
        SETV(1),
    ])]
    return [
        ev('RB Mandate Call', (2, 1),
           page([]),
           page(call, cond=CH9, trigger='autorun'),
           page(HIDE, cond=AT(1))),
        extra(TESSA_DEEP[3:], (3, 2), 'TESSA', 'right', CH9, AT(1)),
    ]


# ---- 280: Verdance — Two-Front Siege Choice (:ch9_siege, Scene 9.2) ------------------------------------------------
# Hollis has come up the west road with four of his column behind him, and Juno and Tsareena are standing in it. Roman
# strolls in off the market. Whoever you don't choose goes, and comes back.
JUNO_S, HOLLIS_S, ROMAN_S, TSAR_S, WEAV_S = ('RB %s (Siege)' % n for n in ('Juno', 'Hollis', 'Roman', 'Tsareena', 'Weavile'))
COLUMN = ['RB Trooper %d (Siege)' % i for i in (1, 2, 3, 4)]


def march(who, route, wait=True):
    return [MV(n, ['through_on', 'wait %d' % (i * 2)] + route, wait and n == who[-1]) for i, n in enumerate(who)]


OUT_WEST = march(COLUMN, ['turn_left', 'left 7', {'opacity': 0}], wait=False) + [MV(HOLLIS_S, ['through_on', 'wait 6', 'turn_left', 'left 8', {'opacity': 0}])]


def comes_back(route):
    """Juno and Tsareena again, out of breath"""
    return [MV(TSAR_S, ['through_on', 'wait 3', {'opacity': 255}, {'speed': 4}] + route, wait=False),
            MV(JUNO_S, ['through_on', {'opacity': 255}, {'speed': 5}] + route + ['face_player']), {'wait': 6}]


def verdance():
    vault_branch = [
        S('pf_choose(:ch9_siege, :vault)'),
        P('JUNO', 'serious', "Then the Market Gates are mine! Hold the roots, \\PN—don't let him set one boot on that stone!"),
        MV(TSAR_S, ['through_on', 'wait 2', {'speed': 5}, 'up 2', 'right 6', {'opacity': 0}], wait=False), MV(JUNO_S, ['through_on', {'speed': 5}, 'up 3', 'right 7', {'opacity': 0}]),
        P('ROMAN', 'smug', "Oh good—I get the Warden herself. Try to keep up with the stonework, Juno."),
        MV(WEAV_S, ['through_on', 'wait 3', 'up', 'right 6', {'opacity': 0}], wait=False), MV(ROMAN_S, ['through_on', 'turn_up', 'up', 'right 7', {'opacity': 0}]),
        MV(HOLLIS_S, ['turn_right', 'right', 'face_player']), TURN('player', 'left'),
        P('HOLLIS', 'neutral', "Clean triage, \\PN. You went straight for the strategic heart instead of the loud distraction."),
        P('HOLLIS', 'serious', "Under Emergency Mandate Four, the Meadow Plate transfers to Crownhaven custody. Step aside."),
        N('Commander Hollis', "I have no quarrel with you. I served beside Wardens before you owned a pair of road boots."),
        SE('Anim/metal'), *march(COLUMN, ['right', 'turn_right']),
        P('HOLLIS', 'deadpan', "...Very well. Let us see what eight badges look like against a standing column."),
        IF('setBattleRule("field", :MEADOW); TrainerBattle.start(:COMMANDER_HOLLIS, "Hollis", 1)', [
            P('HOLLIS', 'deadpan', "Impressive discipline. Four minutes past schedule, and your line still hasn't buckled."),
            P('HOLLIS', 'neutral', "Mandate units—withdraw from the vault. We do not spend good soldiers on a stalemate."),
            N('Commander Hollis', "Hold your ground well, \\PN. Shame you are defending a house whose foundations are already sinking."),
            *OUT_WEST, SE('Anim/Explosion1'), SHAKE(2, 6, 14), {'wait': 14}, TURN('player', 'up'),
            *comes_back(['left 7', 'down 3']),
            P('JUNO', 'sad', "Hah... you actually pushed him back! Sorry—I'm covered in gate soot."),
            P('JUNO', 'angry', "Roman's squad chewed up the old cedar arches at the east gate, and the bakers are ready to riot..."),
            P('JUNO', 'happy', "...but the Meadow Plate is STILL rooted in Verdance's earth! You held the vault, \\PN!"),
            P('JUNO', 'serious', "No tears, no favours. I'm Verdance's Warden now—meet me inside Verdance Gym and earn Badge Nine cleanly!"),
            SETV(2),
        ]),
    ]
    gates_branch = [
        S('pf_choose(:ch9_siege, :gates)'),
        P('JUNO', 'serious', "Keep Roman off the market stalls, \\PN! I'm diving south to the Rootdeep—he's NOT getting our Plate!"),
        MV(TSAR_S, ['through_on', 'wait 2', {'speed': 5}, 'left', 'down 7', {'opacity': 0}], wait=False), MV(JUNO_S, ['through_on', {'speed': 5}, 'left', 'down 8', {'opacity': 0}]),
        P('HOLLIS', 'neutral', "Predictable. Proceed to the Rootdeep vault—maintain formation."), *OUT_WEST,
        MV(ROMAN_S, ['through_on', 'down', 'face_player', 'through_off']), TURN('player', 'right'),
        P('ROMAN', 'smug', "Look who sprinted straight for the crowd over the stone. Eight badges and you still can't help yourself."),
        P('ROMAN', 'deadpan', "Relax—I'm not wearing Orin's badge. I just wanted a front-row seat to see if you grew teeth since Duneholt."),
        P('ROMAN', 'serious', "You want to play hero for the fruit stalls, \\PN? Fine. Show me you're more than speeches!"),
        IF('setBattleRule("field", :CITY); TrainerBattle.start(:RIVAL_ROMAN, "Roman", 2)', [
            P('ROMAN', 'shocked', "...Tch. Alright—that switch-in was actually sharp."),
            P('ROMAN', 'angry', "Fine, fine—the gate's yours! Vanguard, fall back—nobody's touching their precious lanterns."),
            P('ROMAN', 'smug', "Catch your breath and listen toward the Rootdeep, hero. Hollis doesn't miss appointments."),
            MV(WEAV_S, ['through_on', 'wait 4', 'up', 'right 6', {'opacity': 0}], wait=False), MV(ROMAN_S, ['through_on', 'turn_right', 'up 2', 'right 7', {'opacity': 0}]),
            SE('Earthquake'), SHAKE(4, 5, 30), {'wait': 24}, TURN('player', 'down'), {'wait': 14}, *comes_back(['up 7']),
            P('JUNO', 'sad', "\\PN... not a single townsfolk took a scratch at the gates. Every stall on the terrace is standing."),
            P('JUNO', 'angry', "I threw everything Tsareena had at his flank—and Hollis still walked clean past me to the Meadow Plate."),
            P('JUNO', 'serious', "It burns, \\PN. It really burns. But Verdance didn't fold today, and neither am I."),
            N('Juno', "I'm Verdance's Warden now—not the nervous kid from the orchard. Meet me inside Verdance Gym for Badge Nine!"),
            SETV(2),
        ]),
    ]
    siege = [IF('$game_variables[158] == 1', [
    ] + WALK(46, 50, 'up', first='x') + [
        MV('Bridge warden', ['through_on', 'up 2', 'turn_down', 'through_off'], wait=False),                       # nobody asked him to stand between those two
        SE('Anim/metal'), *march(COLUMN, ['right'], wait=False), MV(HOLLIS_S, ['right']), SE('Cries/TSAREENA'), MV(TSAR_S, [{'jump': [0, 0]}], wait=False), MV(JUNO_S, ['turn_left', {'jump': [0, 0]}]),
        P('JUNO', 'angry', "Not one step further across this bridge, Hollis! Verdance doesn't sign its roots over to a clipboard!"),
        P('HOLLIS', 'neutral', "Lower your voice, Warden Hale. Mandate Four is already sealed by the Festival Council."),
        SE('Anim/Explosion1'), FLASH(255, 190, 120, 70, 12), SHAKE(3, 8, 18), TURN(JUNO_S, 'right', wait=False), TURN(TSAR_S, 'right'), {'wait': 8},      # the gates, over there
        P('HOLLIS', 'deadpan', "My vanguard is at your east gates, and my breach team is heading for the Rootdeep. Choose wisely."),
        MV(WEAV_S, ['through_on', 'wait 2', {'opacity': 255}, 'left 4', 'down', 'turn_down'], wait=False), MV(ROMAN_S, ['through_on', {'opacity': 255}, 'left 4', 'down 2', 'face_player', 'through_off']),
        P('ROMAN', 'smug', "Aw, look—our rising star arrived right on cue. Tough spot, \\PN: save the stone or save the people?"),
        TURN(JUNO_S, 'face_player'),
        P('JUNO', 'panic', "\\PN! Hollis split his column on purpose—he's pushing into the Rootdeep vault for our Meadow Plate!"),
        P('JUNO', 'angry', "And Roman's leading the Directorate vanguard straight against the east Market Gates!"),
        P('JUNO', 'serious', "I can hold one front with Tsareena, you hold the other. Call your line—and don't look back!"),
        CH(["Hold the Rootdeep Vault against Hollis",
            "Hold the Market Gates against Roman"],
           [vault_branch, gates_branch], cancel=0),
    ])]

    t = strips('RB Siege trigger', [(x, 50) for x in range(44, 48)], AT(1), siege)
    for e in t:
        e['pages'].append(page([], cond=AT(2), through=True))
    return [
        ev('RB Juno (Siege)', (46, 48), page([]), page(siege, 'JUNO', 'left', cond=AT(1)), page(HIDE, cond=AT(2))),
        ev('RB Hollis (Siege)', (43, 48), page([]), page(siege, 'HOLLIS', 'right', cond=AT(1)), page(HIDE, cond=AT(2))),
        extra(ROMAN_S[3:], (51, 45), 'ROMAN', 'left', AT(1), AT(2)),
        extra(WEAV_S[3:], (52, 46), 'Followers/WEAVILE', 'left', AT(1), AT(2), step=True),
        extra(TSAR_S[3:], (46, 47), 'Followers/TSAREENA', 'left', AT(1), AT(2), hidden=False, step=True, through=False),
    ] + [extra(n[3:], (42 - i, 48), ('trainer_MERIDIAN_AGENT_M', 'trainer_MERIDIAN_AGENT_F')[i % 2], 'right', AT(1), AT(2), hidden=False) for i, n in enumerate(COLUMN)] + t


def main():
    SL.patch('680_the_rootdeep.yaml', 680, rootdeep(), tag=TAG)
    SL.patch('280_verdance.yaml', 280, verdance(), tag=TAG)
    print('story_reboot_ch9: 680, 280 patched cleanly')


if __name__ == '__main__':
    main()
