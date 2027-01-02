"""Story reboot, Chapter 13 "Deep Seam, Living Stone": story/62_REBOOT_SCRIPT_CH13.md on the maps.

Every event here is named "RB ..." and only exists on a save with S195 REBOOT_ACT1 on (plugins/Prismfall Core/
053_StoryReboot.rb). No narration boxes (Claude, 2026-12-23): the script's bracketed lines happen on the map, or somebody
says them.

Steps (V162 RB_CH13_STEP, Cap 74, Bastian Gym 13):
  0 Cragholm Lift Galleries (363): Bastian holds the refugee lifts (Canon welcome / Ruin cold)         -> 1
  1 Cragholm Gym 13 (373, Bastian): badge hook in 053_StoryReboot.rb                                  -> 2
  2 Darkglass Mine B1F (785): Ilana's raid (FIXER_ILANA 2, Volcanic) -> StageTableau
    "pf_stage_ch13_groudon" -> Groudon boss (:GROUDON_UNDERSANDS)                                     -> 3 (V102 = 14)

Side road:
  - Bone-Carters' Camp (930): the White Banner escort (ASHKAAR_SOLDIER_M "Sled-Raider", Lv 75-78) ->
    pfm_set(:sq_bone_carters_banner_done); Ch18 reads it through Prismfall::Tallies.astrid_respect?.

Note: the script asks for Field :SUPERHEATED, which FieldEffects never registers; :VOLCANIC is the registered match.

    python3 -I layouts/story_reboot_ch13.py && python3 -I build.py 363 785 930 --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import P, N, S, IF, CH, MV, SE, HIDE, BACK, page, ev, strips, NAMES

TAG = 'reboot_ch13'
STEP = 'RB_CH13_STEP'
NAMES.update({'BASTIAN': 'Bastian', 'ILANA': 'Ilana', 'REID': 'Reid', 'TESSA': 'Tessa'})
RUIN = 'Prismfall::Tallies.ruin?'


# For whoever draws this map: who stands where, what they walk over, and the squares that start the scene. Nobody may be able to get from `start` to
# `goal` without stepping on one of those. story_zzz_sightings.py --squares reads this table.
GALLERY = {'map': 363, 'tessa': (24, 21), 'you': (24, 20), 'trigger': [(x, 20) for x in range(21, 28)],                          # the way down, under the landing
           'walked': [(24, 21), (25, 21)] + [(26, y) for y in range(17, 22)] + [(x, 17) for x in range(26, 31)], 'start': [(24, 9)], 'goal': (39, 45)}


def SETV(n): return {'var': [STEP, n]}
def AT(n): return {'var': [STEP, n]}            # page condition: RB_CH13_STEP >= n
CH13 = {'var': ['STORY_CHAPTER', 13]}


# ---- stage business (Claude, 2026-12-23): nothing in these scenes is told in a box, it happens on the map. Chapter 14 uses
# the same handful. The pfm_ calls (mapgen/ruby/016_Staging.rb) soften themselves for photosensitive players. -------------
def SHAKE(power, speed, frames):
    a = '%d, %d, %d' % (power, speed, frames)
    return S('defined?(pfm_shake) ? pfm_shake(%s) : $game_screen.start_shake(%s)' % (a, a))


def FLASH(r, g, b, alpha, frames):
    return S('defined?(pfm_flash) ? pfm_flash(%d, %d, %d, %d, %d) : $game_screen.start_flash(Color.new(%d, %d, %d, %d), %d)'
             % (r, g, b, frames, alpha, r, g, b, alpha, frames))


def SHOW(who, wait=True, slow=1): return MV(who, [{'opacity': 70}, 'wait %d' % slow, {'opacity': 140}, 'wait %d' % slow, {'opacity': 200}, 'wait %d' % slow, {'opacity': 255}], wait)
def GONE(who, wait=True, slow=1): return MV(who, [{'opacity': 190}, 'wait %d' % slow, {'opacity': 120}, 'wait %d' % slow, {'opacity': 50}, 'wait %d' % slow, {'opacity': 0}], wait)
def BUBBLE(who, kind=3): return {'anim': [who, kind]}                             # over somebody's head: 3 "!", 4 "?"
def TURN(who, d, wait=True): return MV(who, [d if d.startswith('face') else 'turn_' + d], wait)


def WALK(x, y, d, first='y'):
    """the player walks to (x, y) from wherever the scene caught them, and ends facing `d`"""
    legs = ['(py - %d).abs.times { r.push((py > %d) ? PBMoveRoute::UP : PBMoveRoute::DOWN) }' % (y, y),
            '(px - %d).abs.times { r.push((px > %d) ? PBMoveRoute::LEFT : PBMoveRoute::RIGHT) }' % (x, x)]
    return [S('\n'.join(['# walk %d %d %s %s' % (x, y, d, first), 'px, py, r = $game_player.x, $game_player.y, []']
                        + (legs if first == 'y' else legs[::-1])
                        + ['pbMoveRoute($game_player, r + [PBMoveRoute::TURN_%s])' % d.upper()])), {'waitmove': True}]


FADE = [{'tone': [-255, -255, -255, 0, 18]}, {'wait': 20}]
BACK_IN = [{'tone': [0, 0, 0, 0, 18]}, {'wait': 18}]


def extra(name, at, sprite, d, start, until, cond=None, hidden=True, step=False, through=True, cmds=None):
    """somebody or something that is only there for a scene: `cond` a Condition: line, `hidden` = not on stage yet"""
    look = ([{'comment': 'Condition: ' + cond}] if cond else []) + (cmds or [])
    return ev('RB ' + name, at, page([]), page(look, sprite, d, cond=start, through=through, opacity=0 if hidden else 255, step=step),
              page(HIDE, cond=until))


# ---- 363: Cragholm - Lift Galleries: Bastian holds the refugee lifts (Scene 13.1) ------------------------------------
# The landing is packed: a queue at the west cage, a miner calling the loads, and Kettle Uncle leaning on the brake of the
# winch Bastian is hauling on. Newcomers step out of the middle cage and go down the west stairs. Rows 8 and 9 stay clear.
WINCH, BAS = 'RB Winch (Lifts)', 'RB Bastian (Lifts)'
UNCLE, MUM, GIRL, GOAT = 'RB Kettle Uncle (Lifts)', 'RB Refugee Mother (Lifts)', 'RB Refugee Girl (Lifts)', 'RB Skiddo (Lifts)'
CARTER, MULE, LAD = 'RB Carter (Lifts)', 'RB Mudbray (Lifts)', 'RB Refugee Lad (Lifts)'
CALLER, ELDER = 'RB Lift Foreman (Lifts)', 'RB Old Man (Lifts)'
STANDER, AUNT, BOY = 'RB Refugee Man (Lifts)', 'RB Refugee Aunt (Lifts)', 'RB Small Boy (Lifts)'
NEW1, NEW2 = 'RB Newcomer 1 (Lifts)', 'RB Newcomer 2 (Lifts)'
CROWD = [MUM, GIRL, GOAT, CARTER, MULE, LAD, CALLER, ELDER, UNCLE, STANDER, AUNT, BOY]


def lift_galleries():
    canon = [
        TURN(BAS, 'right'),
        SE('Elevator moving'), SHAKE(3, 9, 14), {'wait': 8},
        SE('Anim/metal'), MV(WINCH, ['step_anime_on'], wait=False),
        MV(GIRL, [{'jump': [0, 0]}], wait=False), MV(GOAT, [{'jump': [0, 0]}], wait=False), MV(ELDER, ['turn_up'], wait=False),
        MV(MUM, ['turn_right'], wait=False), MV(CARTER, ['turn_right']),
        MV(WINCH, ['step_anime_off']), {'wait': 10},
        P('BASTIAN', 'serious', "Easy now, folks! These cables hauled three hundred tons of iron before the Mandate had a name."),
        N('Bastian', "They'll hold your carts, your goats, and your uncle's tea kettle—just stop leaning on the brake!"),
        MV(UNCLE, [{'jump': [0, 0]}, 'right', 'turn_left']),
        SE('Elevator end'), MV(WINCH, ['step_anime_on'], wait=False), MV(BAS, ['step_anime_off']), {'wait': 8},
        SE('Cries/SKIDDO'), {'wait': 12},
        SE('Elevator moving'), MV(LAD, [{'speed': 4}, 'down', 'left', 'down', 'turn_left']),
        N('Refugee', "Warden, the east cage is creaking—and someone's coming down the Spinefall stairs!"),
        {'wait': 10}, BUBBLE(BAS, 4), {'wait': 14}, TURN(BAS, 'up'),
        P('BASTIAN', 'neutral', "Eh? Speak to my right side, young 'un! Left ear stayed down in Seam Four when I was your age!"),
        TURN(LAD, 'face_player', wait=False), TURN(BAS, 'face_player'),
        P('BASTIAN', 'happy', "Hah! \\PN! Heard Orin plastered fugitive notices across Zenith with your face on 'em."),
        N('Bastian', "Good! They spelled my name wrong on the last safety citation, too. Might frame yours beside it."),
        P('BASTIAN', 'serious', "Jokes aside... word reached us from Lucent. Harlan's hurt, the glass throne's down, and Orin's running hot."),
        SE('Elevator end'),                                                      # another cage in: more of them, and down they go
        MV(NEW1, [{'opacity': 120}, 'wait 2', {'opacity': 255}, 'down', 'left 4', 'down', 'left 2', 'down 3', {'opacity': 0}], wait=False),
        MV(NEW2, ['wait 10', {'opacity': 120}, 'wait 2', {'opacity': 255}, 'down', 'left 6', 'down', 'left 2', 'down 3', {'opacity': 0}], wait=False),
        {'wait': 16},
        N('Bastian', "Half the Dune road is pouring into Cragholm looking for roof-stone thick enough to wait out a war."),
        P('BASTIAN', 'neutral', "Rock's patient, \\PN. Empires shout themselves hoarse; granite just waits for 'em to run out of breath."),
        N('Bastian', "Orin thinks if he hammers Velmora hard enough, it'll sit still. Every miner knows what a hammered fault does."),
        P('BASTIAN', 'happy', "Step into Cragholm Gym when you're ready for Badge Thirteen. Show me if your footing holds on real shale."),
        SE('Anim/Earth1'), SHAKE(1, 5, 20), MV(GIRL, ['turn_down'], wait=False), MV(GOAT, [{'jump': [0, 0]}], wait=False), TURN(LAD, 'down'),
        {'wait': 20}, TURN(BAS, 'down'), {'wait': 8}, TURN(BAS, 'face_player'),
        P('BASTIAN', 'serious', "Then we talk business—the lower seam under Darkglass Mine's been humming wrong since dawn."),
        MV(LAD, ['up', 'right', 'up', 'turn_down'], wait=False), TURN(BAS, 'right'), {'waitmove': True},
    ]
    ruin = [
        TURN(BAS, 'right'),
        SE('Elevator end'), {'wait': 6},
    ] + [TURN(who, 'face_player', wait=False) for who in CROWD] + [
        {'waitmove': True}, {'wait': 24},                                        # nobody on the landing says a word
        MV(MUM, ['down', 'right', 'face_player'], wait=False), MV(UNCLE, ['turn_left', 'backward'], wait=False),
        MV(CARTER, ['turn_right', 'backward'], wait=False), TURN(LAD, 'up', wait=False), TURN(GIRL, 'up', wait=False), {'waitmove': True},
        {'wait': 16},
        P('BASTIAN', 'angry', "My left ear's half-gone, kid, and even I can hear Lucent's stolen Mind Plate screaming in your pack."),
        N('Bastian', "You've got nerve bringing that rattle onto my decks while Ossaria's refugees are catching their breath."),
        TURN(BAS, 'face_player'),
        P('BASTIAN', 'serious', "League law says a challenger gets a badge match. Fine—I'll meet you on the Cragholm shale."),
        P('BASTIAN', 'angry', "Don't ask for soup, blankets, or a hand on the stairs after. Rock's patient, \\PN—and it remembers who cracked it."),
        TURN(BAS, 'right'), {'wait': 6},
    ]
    scene = [IF('$game_variables[162] == 0', [IF(RUIN, ruin, canon), SETV(1)])]
    wait_gym = [IF(RUIN,
                   [P('BASTIAN', 'angry', "Arena's down the hall. Take your match and get off my lifts.")],
                   [P('BASTIAN', 'serious', "Cragholm Gym's open, \\PN. Badge Thirteen first—then we check why Darkglass is groaning.")])]
    bells = [IF(RUIN,
                [P('BASTIAN', 'angry', "Seismic bells just blew out under Darkglass Mine. If that's your doing, I swear on the bedrock—"),
                 P('BASTIAN', 'angry', "...Go. My miners are already hauling out. Pray the roof's kinder to you than Lucent was.")],
                [P('BASTIAN', 'happy', "Hard as bedrock, kid—and not a minute too soon! Wait—hear that brass clanging?!"),
                 P('BASTIAN', 'serious', "If *I* can hear the seismic bells from Seam Six, half of Darkglass is already shaking loose!"),
                 N('Bastian', "Someone's running heavy bore-drills straight into the Stone Plate vein beneath the refugee galleries!"),
                 P('BASTIAN', 'angry', "Take the seam passage down to B1F—hurry! I'll hold these lift cables till my arms snap!")])]

    def folk(name, at, sprite, d, says, step=False):                             # on the Ruin Route they turn their backs on you
        return ev(name, at, page([]), page([IF(RUIN, [MV('self', ['face_away'])], says)], sprite, d, cond=CH13, step=step), page(HIDE, cond=AT(3)))
    crowd = [
        folk(UNCLE, (26, 10), 'NPC 18', 'left', [IF('$game_variables[162] == 0', [N('Kettle Uncle', "Don't mind me. I'm only having a lean.")],
                                                        [N('Kettle Uncle', "I wasn't leaning on it. I was standing near it, heavily.")])]),
        folk(MUM, (20, 7), 'NPC 19', 'up', [N('Refugee', "Nine days, from the Dune road. She carried the goat for two of them.")]),
        folk(GIRL, (21, 7), 'trainer_TWINS', 'right', [N('Refugee Girl', "This is Button. He doesn't like the lift. I told him it's only a room that falls slowly.")]),
        folk(GOAT, (22, 7), 'Followers/SKIDDO', 'left', [SE('Cries/SKIDDO'), MV('self', [{'jump': [0, 0]}])], step=True),
        folk(CARTER, (21, 10), 'trainer_SIDE_CARTER', 'up', [N('Carter', "Lost a wheel at Spinefall. I went back for it. You don't leave a good wheel.")]),
        folk(MULE, (22, 10), 'Followers/MUDBRAY', 'right', [SE('Cries/MUDBRAY')], step=True),
        folk(LAD, (27, 7), 'NPC 25', 'down', [N('Refugee', "I count every time it creaks. I'm up to two hundred.")]),
        folk(CALLER, (28, 7), 'trainer_FOREMAN', 'left', [N('Lift Foreman', "Carts in the west cage, people in the east. Goats, I don't know. Ask the Warden.")]),
        folk(ELDER, (29, 10), 'NPC 10', 'left', [N('Old Man', "Couldn't tell you which army it was. They'd both brought torches.")]),
        folk(STANDER, (19, 10), 'NPC 13', 'right', [N('Refugee', "I'm all right standing. If I sit down I'll start thinking about the house.")]),
        folk(BOY, (31, 8), 'NPC 02', 'left', [N('Small Boy', "It's warm if you stand here.")]),
        folk(AUNT, (32, 8), 'NPC 04', 'left', [N('Refugee', "He's been stood at that lamp since we got in. I'm not moving him.")]),
        ev(WINCH, (25, 10), page([]), page([], 'pf_mirefen_crane', 'down', cond=CH13), page(HIDE, cond=AT(3))),
        extra(NEW1[3:], (23, 7), 'NPC 17', 'down', CH13, AT(1)),
        extra(NEW2[3:], (25, 7), 'NPC 14', 'down', CH13, AT(1)),
    ]
    # Tessa, in the gallery under the landing, with something she copied off a mule (PF-79, SCRIPTBOOK 4.4; the words are Gemini's). Everybody bound for
    # Darkglass goes down past her: GALLERY has the squares.
    TES = 'RB Tessa (Lifts)'

    def manifests(came_down): return [IF('$game_variables[162] >= 1 && !%s && !pfm?(:rb_ch13_tessa)' % RUIN, [
        S('pfm_set(:rb_ch13_tessa)'), *(WALK(*GALLERY['you'], 'down', first='x') if came_down else []), TURN(TES, 'face_player'), {'wait': 6},
        IF('Prismfall::Tallies.tessa_splits?', [
            P('TESSA', 'deadpan', "Don't get excited, \\PN. I followed Orin's drill crates down Spinefall, not you."),
        ], [
            P('TESSA', 'happy', "Good, you made it out of Lucent in one piece. Bastian's lifts are packed solid."),
        ]),
        SE('GUI summary change page'), {'wait': 8},
        P('TESSA', 'neutral', "I copied two Directorate bore manifests off a freight mule outside the west shaft."),
        P('TESSA', 'angry', "Ilana's crews aren't stopping at Darkglass. Half those crates were stamped Gravenmoor."),
        P('TESSA', 'deadpan', "That's Ysolde's hospice road behind Antumbra's gate. Sick beds right over a Plate."),
        TURN(TES, 'left'), {'wait': 10}, TURN(TES, 'face_player'),
        P('TESSA', 'neutral', "You handle Bastian's seam down here. I'm going on ahead to beat their scouts there."),
        P('TESSA', 'smug', "Try not to bring the ceiling down on yourself before you reach Lantern Hospice."),
        MV(TES, ['through_on', {'speed': 4}, 'right 2', 'up 4', 'right 4', {'opacity': 0}]),
        S('$game_map.need_refresh = true'),
    ])]
    way_down = strips('RB Gallery way down', GALLERY['trigger'], AT(1), manifests(True))
    for e in way_down: e['pages'].append(page([], cond=AT(3), through=True))
    way_down.append(extra(TES[3:], GALLERY['tessa'], 'TESSA', 'up', AT(1), AT(3), cond='choice(:ch12_ruin_ponr) != :ruin && !map_flag(:rb_ch13_tessa)', hidden=False, through=False, cmds=manifests(False)))
    t = strips('RB Lift landing', [(x, 9) for x in (23, 24, 25)], CH13, scene)
    for e in t:
        e['pages'].append(page([], cond=AT(1), through=True))
    return [
        ev(BAS, (24, 10),
           page([]),
           page(scene, 'BASTIAN', 'right', cond=CH13, step=True),
           page(wait_gym, 'BASTIAN', 'right', cond=AT(1)),
           page(bells, 'BASTIAN', 'right', cond=AT(2)),
           page(HIDE, cond=AT(3))),
    ] + t + crowd + way_down


# ---- 785: Darkglass Mine B1F: Ilana's raid, and Groudon (Scene 13.2) --------------------------------------------------
# North wall of the vault, seen from (27,12): the Stone Plate at (27,10) between two basalt blocks, a collared Excadrill
# boring at each, Ilana timing them from (26,12), Groudon coming up behind the Plate at (27,9) through a ring of fire.
ILANA, ILANA_W = 'RB Ilana (Darkglass)', 'RB Ilana (west tunnel)'
PLATE, ROCK_L, ROCK_R = 'RB Stone Plate (Darkglass)', 'RB Basalt 1 (Darkglass)', 'RB Basalt 2 (Darkglass)'
BORE_L, BORE_R, LEVER = 'RB Bore 1 (Darkglass)', 'RB Bore 2 (Darkglass)', 'RB Bore throttle (Darkglass)'
AGENT1, AGENT2 = 'RB Agent 1 (Darkglass)', 'RB Agent 2 (Darkglass)'
REID, MINER_A, MINER_B, SLAB = 'RB Reid (Darkglass)', 'RB Miner 1 (Darkglass)', 'RB Miner 2 (Darkglass)', 'RB Slag (Darkglass)'
GROUDON = 'RB Groudon (Darkglass)'
FIRES = ['RB Fissure %d (Darkglass)' % i for i in (1, 2, 3, 4)]
JACK1, JACK2, BOSS = 'RB Jack Miner 1 (Darkglass)', 'RB Jack Miner 2 (Darkglass)', 'RB Foreman (Darkglass)'
BAS_E, HAND1, HAND2 = 'RB Bastian (east tunnel)', 'RB Miner 1 (east tunnel)', 'RB Miner 2 (east tunnel)'
LET_CROSS = 'pf_chose?(:ch8_reids_bridge, :let_cross)'
HEAT = {'tone': [36, -22, -46, 20, 24]}


def darkglass_b1f():
    # the drills stop by themselves and bolt; the floor opens; it comes up
    wakes = [
        MV(BORE_L, ['step_anime_off'], wait=False), MV(BORE_R, ['step_anime_off']), {'wait': 18},
        SE('Earth4'), {'wait': 12},
        SHAKE(3, 4, 60), {'tone': [18, -26, -30, 24, 30]},
        MV(BORE_L, [{'jump': [0, 0]}, {'speed': 5}, 'left 7', {'opacity': 0}], wait=False),
        MV(BORE_R, [{'jump': [0, 0]}, {'speed': 5}, 'right 7', {'opacity': 0}]),
    ]
    rises = [
        SE('Anim/Fire1'), SHOW(FIRES[0], wait=False), {'wait': 6}, SE('Anim/Fire1'), SHOW(FIRES[1], wait=False), {'wait': 5},
        SE('Anim/Fire2'), SHOW(FIRES[2], wait=False), {'wait': 4}, SHOW(FIRES[3]),
        MV(ROCK_L, ['turn_right'], wait=False), MV(ROCK_R, ['turn_right'], wait=False),
        SE('Anim/Explosion3'), FLASH(255, 120, 50, 210, 16), SHAKE(8, 12, 30), HEAT, {'wait': 10}, SE('Cries/GROUDON'),
    ]
    stands = [MV(GROUDON, [{'opacity': 255}])] + [MV(f, ['turn_left'], wait=False) for f in FIRES] + [{'waitmove': True}]
    sinks = [
        {'wait': 10}, SE('Cries/GROUDON'), SHAKE(3, 4, 60), {'wait': 20},
        MV(GROUDON, [{'opacity': 200}, 'wait 6', {'opacity': 150}, 'wait 6', {'opacity': 100}, 'wait 6', {'opacity': 50}, 'wait 6', {'opacity': 0}], wait=False),
        {'tone': [0, 0, 0, 0, 40]}, SE('Anim/Smokescreen'),
    ] + [GONE(f, wait=False, slow=4) for f in FIRES] + [{'waitmove': True}, {'wait': 16}]
    canon_end = [                                                                # up the stairs with jacks and wet cloths
        MV(JACK1, [{'opacity': 255}, {'speed': 4}, 'up 8'], wait=False),
        MV(JACK2, ['wait 3', {'opacity': 255}, {'speed': 4}, 'up 8'], wait=False),
        MV(BOSS, ['wait 6', {'opacity': 255}, {'speed': 4}, 'up 5', 'left', 'turn_up']),
        N('Foreman', "Jacks up! Get that arch braced! And wet cloths on the lamps, it's an oven in here!"),
        SE('Mining hammer'), MV(JACK1, [{'jump': [0, 0]}], wait=False), {'wait': 8}, SE('Mining hammer'), MV(JACK2, [{'jump': [0, 0]}]), {'wait': 10},
        TURN(JACK1, 'down', wait=False), TURN(JACK2, 'down'),
        N('Miner', "It's holding! And the Plate's all right! There's not a scratch on it!"),
        MV(JACK1, [{'jump': [0, 0]}, {'jump': [0, 0]}], wait=False), MV(JACK2, ['wait 2', {'jump': [0, 0]}, {'jump': [0, 0]}], wait=False),
        MV(BOSS, [{'jump': [0, 0]}]), {'waitmove': True},
        N('Foreman', "That's going back up to the Warden. If Orin wants it, he can come down here and ask him for it."),
    ]
    ruin_end = WALK(27, 11, 'up', first='x') + [
        {'wait': 12}, SE('Rock Smash'), SHAKE(2, 8, 8), MV(ROCK_L, ['turn_up'], wait=False), MV(ROCK_R, ['turn_up']), {'wait': 8},
        SE('GUI storage pick up'), GONE(PLATE), {'wait': 24},
        SE('Elevator moving'), {'wait': 36},                                      # an empty cage, a long way up
    ]
    boss = [IF('Prismfall::Bosses.wild_battle(:GROUDON_UNDERSANDS)',
               sinks + [IF(RUIN, ruin_end, canon_end)] + FADE + [S('pbScrollMapToPlayer(0)'), SETV(3), {'var': ['STORY_CHAPTER', 14]}] + BACK_IN)]
    canon = [
        SE('Anim/metal'), SHAKE(1, 9, 40), S('pbScrollMapTo(27, 12, 4)'),
    ] + WALK(27, 14, 'up') + [
        SE('Rock Smash'), SHAKE(2, 10, 10), MV(ROCK_L, ['turn_left'], wait=False), MV(ROCK_R, ['turn_left']), {'wait': 16},
        TURN(ILANA, 'down'), {'wait': 6},
        P('ILANA', 'neutral', "Right on schedule, \\PN. Lucent's glass barely cooled and you're already climbing into the next shaft."),
        N('Ilana', "Tell me honestly—do you think you're saving Velmora, or only dragging out the winter?"),
        IF(LET_CROSS, [
            SE('Anim/rock1'), SHAKE(3, 10, 10), {'wait': 8},
            MV(SLAB, [{'opacity': 255}, {'jump': [0, 2]}]), SE('Anim/rock2'), SHAKE(6, 12, 8),
            MV(MINER_A, [{'jump': [-1, 0]}], wait=False), MV(MINER_B, [{'jump': [0, 1]}, 'turn_up']), {'wait': 6}, BUBBLE(REID), {'wait': 12},
            MV(REID, [{'speed': 4}, 'left', 'up', 'left']),
            P('REID', 'panic', "Ilana—CUT THE BORE! Those aren't empty galleries—there are kids on the lift deck right above us!"),
            TURN(ILANA, 'right'),
            P('ILANA', 'serious', "Structural tolerance holds for ninety more seconds, Reid. Hold your post and stop shouting."),
            SE('Anim/metal'), SHAKE(2, 9, 12), TURN(REID, 'up'), {'wait': 10}, TURN(REID, 'left'),
            P('REID', 'angry', "Ninety seconds?! Look up, Ilana—the damn struts are bending over those kids' heads!"),
        ]),
    ] + wakes + [
        MV(ILANA, ['turn_up', 'backward']),
    ] + rises + [
        S('Prismfall::StageTableau.show("pf_stage_ch13_groudon", 2.5)'),
    ] + stands + [
        S('Prismfall::StageTableau.hide'), {'wait': 8},
        P('ILANA', 'shocked', "...Impossible. Dr. Solis's readings swore this caldera had been dormant for three centuries!"),
        TURN(ILANA, 'face_player'),
        P('ILANA', 'serious', "That tremor isn't our drill. Stand back, \\PN—we're settling this before the vault drops!"),
        IF('setBattleRule("field", :VOLCANIC); TrainerBattle.start(:FIXER_ILANA, "Ilana", 2)', [
            SHAKE(3, 8, 20), TURN(ILANA, 'left'),
            P('ILANA', 'angry', "...Enough! Abort extraction! Leave the Stone Plate—every unit up the north shaft before the ceiling goes!"),
            MV(AGENT2, ['through_on', {'speed': 4}, 'up', 'right 6', {'opacity': 0}], wait=False),
            MV(AGENT1, ['through_on', {'speed': 4}, 'down 2', 'left 6', {'opacity': 0}], wait=False),
            MV(ILANA, ['through_on', {'speed': 4}, 'left 2', 'down', 'left 6', {'opacity': 0}]),
            IF(LET_CROSS, [
                {'wait': 26},                                                    # he watches the tunnel. She doesn't come back
                P('REID', 'angry', "She didn't even look up to see if those miners got clear... Not a single word."),
                TURN(REID, 'face_player'),
                P('REID', 'sad', "I bought her whole speech on the Ironway Bridge. Never again. Tell Tessa I'm done."),
                MV(REID, ['through_on', {'speed': 4}, 'right 3', 'down 2', 'right 4', {'opacity': 0}], wait=False),
                MV(MINER_B, ['through_on', {'speed': 4}, 'wait 4', 'down', 'right 3', {'opacity': 0}], wait=False),
                MV(MINER_A, ['through_on', {'speed': 4}, 'wait 2', 'down 3', 'right 5', {'opacity': 0}]), {'waitmove': True},
            ]),
            {'wait': 10}, TURN(GROUDON, 'down'), {'wait': 6}, SE('Cries/GROUDON'), SHAKE(6, 9, 26),
            MV(GROUDON, [{'jump': [0, 0]}]), {'wait': 14},
        ] + boss),
    ]
    ruin = [
        S('pbScrollMapTo(27, 12, 4)'),
    ] + WALK(24, 12, 'up') + [
        S('pbScrollMapTo(27, 12, 5)'), {'wait': 8}, SE('Switch'), TURN(LEVER, 'right'), {'wait': 6},
        MV(BORE_L, [{'speed': 5}], wait=False), MV(BORE_R, [{'speed': 5}], wait=False),
        SE('Anim/metal'), SHAKE(3, 10, 24), MV(ROCK_L, ['turn_left'], wait=False), MV(ROCK_R, ['turn_left']), {'wait': 14},
        SE('Rock Smash'), SE('Anim/metal'), SHAKE(5, 12, 40), {'tone': [24, -20, -34, 16, 20]},
        MV(ILANA_W, [{'opacity': 255}, {'speed': 4}, 'right 6', 'turn_up'], wait=False),
        MV(HAND1, ['wait 5', {'opacity': 255}, {'speed': 4}, 'left 8', 'up'], wait=False),
        MV(HAND2, ['wait 7', {'opacity': 255}, {'speed': 4}, 'left 8', 'up'], wait=False),
        TURN('player', 'down', wait=False),
        MV(BAS_E, [{'opacity': 255}, {'speed': 4}, 'left 8', 'up 3', 'left']), {'waitmove': True},
        TURN(ILANA_W, 'right', wait=False), TURN(BAS_E, 'down'), {'wait': 18},     # the two of them see who else has come
        TURN(ILANA_W, 'up', wait=False), TURN(BAS_E, 'left'), {'wait': 6},
        P('ILANA', 'shocked', "Stop—you're over-pressurizing the caldera shelf! Even Orin wouldn't wake what sleeps beneath Darkglass!"),
        TURN('player', 'right'),
        P('BASTIAN', 'angry', "Back off that throttle, \\PN! You'll drop the whole mountain on those refugees!"),
        TURN('player', 'down'),
        P('ILANA', 'angry', "I won't let a fanatic bury this entire seam! Out of my way!"),
        IF('setBattleRule("field", :VOLCANIC); TrainerBattle.start(:FIXER_ILANA, "Ilana", 2)', [
            SE('Anim/rock1'), SHAKE(4, 9, 30),
            P('ILANA', 'shocked', "Tch—get the miners back up the shaft! The shelf is shearing!"),
            MV(HAND1, ['through_on', 'down', 'right 8', {'opacity': 0}], wait=False), MV(HAND2, ['through_on', 'down', 'right 8', {'opacity': 0}], wait=False),
            MV(ILANA_W, ['through_on', 'left 6', {'opacity': 0}]),
            TURN('player', 'right'), {'wait': 18},                               # Bastian is the last to go
            MV(BAS_E, ['through_on', 'right', 'down 3', 'right 8', {'opacity': 0}]),
        ] + wakes + [
            TURN('player', 'up'),
        ] + rises + [
            S('Prismfall::StageTableau.show("pf_stage_ch13_groudon", 2.4)'),
        ] + stands + [
            TURN(GROUDON, 'down'), S('Prismfall::StageTableau.hide'), {'wait': 10}, SHAKE(6, 9, 20), MV(GROUDON, [{'jump': [0, 0]}]), {'wait': 10},
        ] + boss),
    ]
    scene = [IF('$game_variables[162] == 2', [IF(RUIN, ruin, canon)])]
    t = strips('RB Darkglass vault', [(x, 18) for x in (25, 26, 27, 28, 29)], AT(2), scene)      # the stair is five wide
    for e in t:
        e['pages'].append(page([], cond=AT(3), through=True))
    on, off = AT(2), AT(3)
    never, always = 'choice(:ch12_ruin_ponr) != :ruin', 'choice(:ch12_ruin_ponr) == :ruin'
    stood = never + ' && choice(:ch8_reids_bridge) == :let_cross'                # Reid is on her side of it, and the two miners
    return [
        ev(ILANA, (26, 12), page([]), page(scene, 'ILANA', 'up', cond=on),
           page([{'comment': 'Condition: ' + always}], cond=on, through=True), page(HIDE, cond=off)),
    ] + t + [
        extra(PLATE[3:], (27, 10), 'pf_road_plate', 'down', on, off, hidden=False),
        extra(ROCK_L[3:], (26, 10), 'pf_cave_rock_L', 'down', on, off, hidden=False, through=False),
        extra(ROCK_R[3:], (28, 10), 'pf_cave_rock_L', 'down', on, off, hidden=False, through=False),
        extra(BORE_L[3:], (25, 10), 'pf_excadrill_collar', 'right', on, off, hidden=False, step=True),
        extra(BORE_R[3:], (29, 10), 'pf_excadrill_collar', 'left', on, off, hidden=False, step=True),
        extra(LEVER[3:], (24, 11), 'pf_box_lever', 'left', on, off, hidden=False, through=False),
        extra(AGENT1[3:], (24, 12), 'trainer_MERIDIAN_AGENT_M', 'up', on, off, never, hidden=False, through=False),
        extra(AGENT2[3:], (30, 11), 'trainer_MERIDIAN_AGENT_F', 'left', on, off, never, hidden=False, through=False),
        extra(REID[3:], (31, 14), 'REID', 'right', on, off, stood, hidden=False, through=False),
        extra(MINER_A[3:], (32, 12), 'trainer_HIKER', 'down', on, off, stood, hidden=False, through=False),
        extra(MINER_B[3:], (33, 13), 'trainer_ENGINEER', 'left', on, off, stood, hidden=False, through=False),
        extra(SLAB[3:], (33, 10), 'pf_cave_boulder_L', 'down', on, off, stood),
        extra(GROUDON[3:], (27, 9), 'Followers/GROUDON', 'right', on, off, step=True),
    ] + [extra(f[3:], at, 'pf_go_liars_pyre', 'down', on, off, step=True) for f, at in zip(FIRES, ((25, 9), (29, 9), (24, 8), (30, 8)))] + [
        extra(JACK1[3:], (26, 19), 'trainer_HIKER', 'up', on, off, never),
        extra(JACK2[3:], (28, 19), 'trainer_ENGINEER', 'up', on, off, never),
        extra(BOSS[3:], (29, 19), 'trainer_FOREMAN', 'up', on, off, never),
        extra(ILANA_W[3:], (18, 14), 'ILANA', 'right', on, off, always),
        extra(BAS_E[3:], (36, 15), 'BASTIAN', 'left', on, off, always),
        extra(HAND1[3:], (37, 15), 'trainer_HIKER', 'left', on, off, always),
        extra(HAND2[3:], (38, 15), 'trainer_ENGINEER', 'left', on, off, always),
    ]


# ---- 930: Bone-Carters' Camp: the White Banner escort (side road; Ch18's ceasefire reads it) ---------------------------
# The ride is cut on a fade, as it was: the sleds are then out on the west road, the camp's way to the front, and the
# raider comes at them out of the haze. Row 16 stays empty there (Chapter 14's lever box stands in it).
CARAVAN, ON_ROAD = 'RB Bone-Carters White Banner', 'RB Caravan-mother (road)'
SLEDS = [('RB Sled mule 1 (road)', (8, 15), 'Followers/MUDSDALE'), ('RB Sled 1 (road)', (9, 15), 'pf_minecart'),
         ('RB Isenmar boy (road)', (10, 15), 'pfw_soldier_isenmar'), ('RB Sled mule 2 (road)', (11, 15), 'Followers/MUDSDALE'),
         ('RB Sled 2 (road)', (12, 15), 'pf_minecart'), ('RB Ashkaar boy (road)', (13, 15), 'pfw_soldier_ashkaar'),
         ('RB Sled mule 3 (road)', (14, 15), 'Followers/MUDSDALE'), ('RB Sled 3 (road)', (15, 15), 'pf_minecart')]
RAIDER, HOUND, CAMEL = 'RB Sled-Raider (road)', 'RB Houndoom (road)', 'RB Camerupt (road)'
CONVOY = [ON_ROAD] + [n for n, _at, _s in SLEDS]
MULES = [n for n, _at, s in SLEDS if 'MUDSDALE' in s]


def bone_carters():
    ride_out = [MV(CARAVAN, [{'opacity': 0}])] + [MV(n, [{'opacity': 255}, {'speed': 2}], wait=False) for n in CONVOY] + [
        {'transfer': {'map': 930, 'x': 10, 'y': 17, 'dir': 'left'}}, SE('Strength push')]
    ride_back = FADE + [MV(n, [{'opacity': 0}], wait=False) for n in CONVOY + [RAIDER, HOUND, CAMEL]] + [
        MV(CARAVAN, [{'opacity': 255}]), {'transfer': {'map': 930, 'x': 10, 'y': 13, 'dir': 'up'}}] + BACK_IN
    rolls = [MV(n, ['left 2'], wait=False) for n in CONVOY] + [
        MV('player', [{'speed': 2}, 'left 2', {'speed': 3}]), {'waitmove': True}, SE('Strength push'), {'wait': 10},
        {'tone': [70, 34, -20, 0, 8]}, SE('Anim/Wind1'), SE('Cries/HOUNDOOM'),    # the haze opens
        MV(HOUND, [{'speed': 5}, {'opacity': 110}, 'right', {'opacity': 255}, 'right 2'], wait=False),
        MV(CAMEL, [{'speed': 4}, {'opacity': 110}, 'right', {'opacity': 255}, 'right'], wait=False),
        MV(RAIDER, [{'speed': 4}, {'opacity': 110}, 'right', {'opacity': 255}, 'right 3']),
    ] + [MV(n, [{'jump': [0, 0]}], wait=False) for n in MULES] + [{'waitmove': True}, {'tone': [0, 0, 0, 0, 12]}, {'wait': 8}]
    talk = [IF('pfm?(:sq_bone_carters_banner_done)',
               [N('Caravan-mother', "The White Banner flies over every sled we run now, patched canvas and all."),
                N('Caravan-mother', "Isenmar spears dip when they see it, and even Ashkaar's raiders think twice—thanks to you.")],
               [N('Caravan-mother', "Three medical sleds, two whining axles, and a cratered strip of sand between Isenmar and Ashkaar."),
                N('Caravan-mother', "Normally folks respect a red-cross tarp, except Ashkaar sled-raiders shoot first and learn to read after lunch."),
                N('Caravan-mother', "Ride escort to the far dune, keep the raiders off our splints, and the White Banner is yours."),
                N('Caravan-mother', "Captain Astrid honours it without blinking. Half of Ashkaar's medics do too, when their captains aren't looking."),
                CH(['Escort the medical sleds.', 'Not yet.'],
                   [[N('Caravan-mother', "Hah—now that's good sense! Grab a rail, keep your head low, and hang on when we hit the ridge!"),
                     SE('Door enter')] + FADE + ride_out + BACK_IN + rolls + [
                     N('Ashkaar Sled-Raider', "Halt those runners! Everything crossing the Dry Tide pays toll to the Ember Host!"),
                     MV('RB Ashkaar boy (road)', ['turn_down', {'jump': [0, 0]}]),
                     N('Caravan-mother', "Try reading the white cross on the tarp, genius—half the boys on sled two are *yours*!"),
                     MV(RAIDER, ['right']), SE('Cries/CAMERUPT'),
                     N('Ashkaar Sled-Raider', "Save the speeches, carter! Drop the crates or watch your wheels burn!"),
                     MV(ON_ROAD, [{'speed': 3}, 'up', 'turn_left']), MV('player', ['left 2']), {'wait': 6},
                     IF('setBattleRule("field", :DESERT); TrainerBattle.start(:ASHKAAR_SOLDIER_M, "Sled-Raider")',
                        [N('Ashkaar Sled-Raider', "Gah—fine! Pull back! Tell the quartermaster those carters hired a monster!"),
                         MV(CAMEL, [{'speed': 4}, 'left 2', {'opacity': 0}], wait=False), MV(HOUND, [{'speed': 5}, 'left 3', {'opacity': 0}], wait=False),
                         MV(RAIDER, [{'speed': 4}, 'left 5', {'opacity': 0}]), {'waitmove': True}, TURN('RB Ashkaar boy (road)', 'left'),
                         TURN(ON_ROAD, 'face_player', wait=False), TURN('player', 'up'),
                         N('Caravan-mother', "Sleds through, axles intact, every patient still breathing—and that boy's gonna hear it from his own medic!"),
                         N('Caravan-mother', "Here—take the White Banner, \\PN. Fly it where the armies meet, and folks will actually stop to listen."),
                         S('pfm_set(:sq_bone_carters_banner_done)'),
                         SE('Item get'), {'wait': 20}] + ride_back,
                        # after a blackout the game has already carried you off: only ride home if you're still out there
                        [IF('$game_map.map_id == 930', ride_back),
                         N('Caravan-mother', "Easy—we swung the runners wide and made it back to camp in one piece."),
                         N('Caravan-mother', "Patch your team up and grab some tea. The sleds will wait for you.")])],
                    [N('Caravan-mother', "Fair enough. Check your potions first—the sand out there isn't forgiving.")]], cancel=1)])]

    def rider(name, at, sprite, d='left', step=False):                           # unseen, and in nobody's way, except on the ride
        return ev(name, at, page([]), page([], sprite, d, cond=CH13, opacity=0, through=True, step=step))
    return [ev(CARAVAN, (10, 12),
               page([]),
               page(talk, 'NPC 20', 'down', cond=CH13)),
            rider(ON_ROAD, (8, 17), 'NPC 20')] + [rider(n, at, sprite) for n, at, sprite in SLEDS] + [
            rider(HOUND, (0, 16), 'Followers/HOUNDOOM', 'right', step=True), rider(CAMEL, (0, 15), 'Followers/CAMERUPT', 'right', step=True),
            rider(RAIDER, (0, 17), 'trainer_ASHKAAR_SOLDIER_M', 'right')]


def main():
    SL.patch('363_cragholm_lift_galleries.yaml', 363, lift_galleries(), tag=TAG)
    SL.patch('785_darkglass_mine_b1f.yaml', 785, darkglass_b1f(), tag=TAG)
    SL.patch('930_bone_carters_camp.yaml', 930, bone_carters(), tag=TAG)
    print('story_reboot_ch13: 363, 785, 930 patched cleanly')


if __name__ == '__main__':
    main()
