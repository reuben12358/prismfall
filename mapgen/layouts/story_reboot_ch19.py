"""Story reboot, Chapter 19 "The Eighteen Gates & The Festival of Champions": story/68_REBOOT_SCRIPT_CH19.md on the maps
(+ the Ruin finale's first two beats, story/70_REBOOT_SCRIPT_RUIN_FINALE.md sections 1-2).

Every event here is named "RB ..." and only exists on a save with S195 REBOOT_ACT1 on (plugins/Prismfall Core/
053_StoryReboot.rb).

Steps (V168 RB_CH19_STEP, Cap 95):
  0 The Coronation Road (893). Canon: Mila, and Reid or Roman, at its foot (:rb_ch19_landing). Then the Eighteen Gates:
    COMMANDER_HOLLIS 3 on :MOUNTAIN, his salute                                                             -> 1
    Ruin: the Last Alliance of Wardens: double COMMANDER_HOLLIS 4 + CAPTAIN_ASTRID 2 (flagged), then
    RIVAL_JUNO 8                                                                                           -> 1
  1 Canon: Larch, Juno and Tessa at the top of the steps (893, if you ask); all of them on the plaza's steps (495,
    :rb_ch19_huddle), and Harlan by the doors. Then the Festival of Champions (491 Altar Stage), the Round of 16. Every round is one call to the web, which draws who it is
    from everything you've done (Core 082-084)                                                             -> 2
    Ruin: the Basilica steps (495): CHAMPION_HARLAN 2 on :PRISM_ARENA          -> 5 (STORY_CHAPTER 20, story_reboot_ch20)
  2 the quarterfinals                                                                                      -> 3
  3 the semifinals                                                                                         -> 4
  4 the Grand Final -> the floor splits under the Altar Stage
                                                                                 -> 5 (STORY_CHAPTER 20, story_reboot_ch20)
  Every Festival win heals the party and walks you back to the Altar Stage's mouth for the next round.
  Optional eve beat (495, Canon): Harlan's quiet bench conversation.

The eve is Gemini's Chapter 19 (PF-79, SCRIPTBOOK section 3). The places are mine: the road and the plaza were drawn again after it was
written. Three of its scenes can't be walked round (story_zzz_sightings.py --squares 893 495). Who is there is up to you:
  Reid      unless you turned him in on the bridge. Then he came to Crownhaven alone, and he isn't talking to anybody
  Roman     if you did, and he said no to Orin (Ch15). If he took Orin's chair he isn't at the Festival at all (Core 082)
  the bells and the rye loaf    unless you left Frostwick to the storm: Gran's stove is under her roof
What you did at the fire the night before (Chapter 18, :ch18_fire) follows you here if you pushed back (:rb_ch18_fire_defied):
  :land     the Gate-Warden sees you've no League ribbon on
  :people   you flew last, in the sleet, and he sees that too
  :sums     you've Harlan's clipboard, and the five on the plaza's steps leave you to it: you miss that scene
and Harlan has heard you argued. Nothing here says you CHANGED: that's only true behind Prismfall::Beliefs.turned?

    python3 -I layouts/story_reboot_ch19.py && python3 -I build.py 893 495 491 --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import P, N, S, IF, CH, MV, SE, HIDE, BACK, page, ev, strips, NAMES
from story_reboot_ch13 import SHAKE, FLASH, SHOW, GONE, BUBBLE, TURN, WALK, extra      # the stage business
from story_reboot_ch15 import NOT_RUIN, IS_RUIN

TAG = 'reboot_ch19'
STEP = 'RB_CH19_STEP'
NAMES.update({'LARCH': 'Prof. Larch', 'HOLLIS': 'Commander Hollis', 'ASTRID': 'Captain Astrid', 'JUNO': 'Juno', 'HARLAN': 'Champion Harlan',
              'TESSA': 'Tessa', 'MILA': 'Mila', 'REID': 'Reid', 'ROMAN': 'Roman'})
RUIN = 'Prismfall::Tallies.ruin?'
SPLIT = 'Prismfall::Tallies.tessa_splits?'
BELLS = '!pf_chose?(:ch10_mila_split, :stop_solis)'
REID_HERE, ROMAN_HERE = '!pf_chose?(:ch8_reids_bridge, :turn_in)', 'pf_chose?(:ch8_reids_bridge, :turn_in) && pf_chose?(:ch15_roman_deal, :clean)'
IF_REID, IF_ROMAN = 'choice(:ch8_reids_bridge) != :turn_in', 'choice(:ch8_reids_bridge) == :turn_in && choice(:ch15_roman_deal) == :clean'      # the same, for a page
FINALIST = 'Prismfall::FestivalWeb.draw[:foes][3] == :%s'
DEFIED = 'pfm?(:rb_ch18_fire_defied) && pf_chose?(:ch18_fire, :%s)'


# For whoever draws this map: who stands where, what they walk over, and the squares that start the scene. Nobody may be able to get from `start` to
# `goal` without stepping on one of those. story_zzz_sightings.py --squares reads this table.
LANDING = {'map': 893, 'gate-warden': (54, 47), 'mila': (50, 47), 'reid or roman': (52, 47), 'you': (51, 48), 'trigger': [(51, 50), (53, 50), (52, 49), (52, 51)],      # round (52, 50), where you're set down
           'walked': [(50, 48), (50, 49), (52, 48)] + [(x, 49) for x in range(51, 59)] + [(x, 50) for x in range(52, 60)], 'start': [(52, 50)], 'goal': (51, 20)}
GATES = {'map': 893, 'hollis': (51, 14), 'hollis after': (49, 14), 'larch': (45, 15), 'juno': (46, 15), 'tessa': (44, 15), 'you': (51, 16),
         'trigger': [(x, 16) for x in range(48, 56)], 'walked': [(51, 13), (51, 15)], 'start': [(51, 20)], 'goal': (51, 8)}      # the top of the great stair, all of its width
PLAZA = {'map': 495, 'juno': (24, 18), 'mila': (26, 18), 'tessa': (23, 19), 'reid or roman': (27, 19), 'you': (25, 20), 'you, from the Close': (25, 17),
         'trigger': [(x, 20) for x in (23, 24, 25, 26, 27)] + [(22, 14)],         # the stair, and the one square that lets you onto the carpet from the west
         'walked': [(x, y) for x in (23, 24, 25, 26, 27) for y in (17, 18, 19, 20, 21)] + [(23, y) for y in (14, 15, 16)], 'start': [(24, 37), (2, 20)], 'goal': (25, 14)}
DOORS = {'map': 495, 'you': (25, 17), 'trigger': [(x, 17) for x in (23, 24, 25, 26, 27)] + [(22, 14)], 'walked': [], 'start': [(24, 37), (2, 20)], 'goal': (25, 14)}      # Ruin: Harlan bars them from (25, 15)


def SETV(n): return {'var': [STEP, n]}
def AT(n): return {'var': [STEP, n]}            # page condition: RB_CH19_STEP >= n
CH19 = {'var': ['STORY_CHAPTER', 19]}
BLACK = [{'tone': [-255, -255, -255, 0, 18]}, {'wait': 18}]
FADEIN = [{'tone': [0, 0, 0, 0, 18]}, {'wait': 18}]
TO_CHAPTER_20 = [SETV(5), {'var': ['STORY_CHAPTER', 20]}]


def fight(call, field='PRISM_ARENA', looks=''):
    # `looks`: another field's picture behind it. The road's fights are Mountain, whose picture is a meadow with a waterfall; this is Crownhaven
    return ('EliteBattle.set(:nextBattleBack, PrismfallEBDX.environment_for(:%s)) if defined?(PrismfallEBDX) && defined?(EliteBattle); ' % looks if looks else '') + 'setBattleRule("field", :%s); TrainerBattle.start(%s)' % (field, call)


# ---- 893: The Coronation Road: the landing, Hollis's final honorable stand / the Last Alliance of Wardens ------------------------
HOL, AST_G, JUN_G = ('RB %s (Eighteen Gates)' % n for n in ('Hollis', 'Astrid', 'Juno'))
WDN_L, MIL_L, REI_L, ROM_L = ('RB %s (Landing)' % n for n in ('Pilgrim Gate-Warden', 'Mila', 'Reid', 'Roman'))


def landing():
    """The foot of the road. You're set down on (52, 50) whether you flew or walked, and it starts on your first step"""
    WDN = 'Pilgrim Gate-Warden'
    alone = N(WDN, "Dismissed every single trooper at sunrise. He's standing under the arch completely alone.")
    # They go round by the low road, east, where the plaza is. The way up is the challenger's: nine lanterns and a shut gate (R7)
    off = lambda who, route, wait=True: MV(who, ['through_on', {'speed': 4}] + route + [{'opacity': 170}, 'right', {'opacity': 80}, 'right', {'opacity': 0}], wait)
    boys, girl = ['down 3', 'right 5'], ['down 2', 'right 6']
    scene = [IF('$game_variables[168] == 0 && !' + RUIN + ' && !pfm?(:rb_ch19_landing)', [
        S('pfm_set(:rb_ch19_landing)'), *WALK(*LANDING['you'], 'up', first='x'), MV(WDN_L, ['face_player']),
        N(WDN, "Eighteen Warden seals, stamped clean! Welcome to Coronation Road, Challenger."),
        IF(DEFIED % 'land', [N(WDN, "No League ribbon on your coat? Bold.")]),                                   # "unbadged", in the script: he has just counted eighteen
        IF(DEFIED % 'people', [N(WDN, "Soaked to the knees! Gave your vanguard seat to the evacuee sleds, didn't you?")]),      # "Mud": you flew, last, in the sleet
        N(WDN, "Banners from all seven kingdoms have been climbing these steps since first bell."),
        IF('Prismfall::Tallies.astrid_respect?(pfm?(:sq_bone_carters_banner_done))',
           [N(WDN, "Even Ashkaar and Isenmar delegates shared a tea stall without drawing a single Ball.")],
           [N(WDN, "Even Ashkaar and Isenmar delegates kept their hands off their belts inside the arch.")]),
        MV(MIL_L, [{'jump': [0, 0]}, 'face_player']), S('pbTurnTowardEvent($game_player, pfm_event("%s"))' % MIL_L),
        IF(BELLS, [
            P('MILA', 'happy', "\\PN! Thought Sigrun's Salamence dropped you in the orchard! Help me with this sack!"),
            MV(MIL_L, [{'jump': [0, 0]}], wait=False), SE('Anim/metal'), {'wait': 10}, MV(WDN_L, ['turn_left']), TURN(MIL_L, 'right'),
            N(WDN, "Hold on, miss. That flour-sack just clanged like a bronze foundry bell."),
            P('MILA', 'blush', "Gran's dense rye loaves! Lots of crust! Don't shake the sack, sir!"),
            {'wait': 8}, MV(MIL_L, ['face_player']),
            P('MILA', 'happy', "Plus two tins of pine-tar tea for the wait. Half of Frostwick is already up in row three!"),
        ], [P('MILA', 'happy', "\\PN! Thought Sigrun's Salamence dropped you in the orchard!")]),
        IF(ROMAN_HERE, [
            TURN(ROM_L, 'left'), S('pbTurnTowardEvent($game_player, pfm_event("%s"))' % ROM_L),
            IF(BELLS, [P('ROMAN', 'deadpan', "Save the customs comedy for the plaza, Mila. We have bigger news up top.")]),
            MV(ROM_L, ['face_player']),
            P('ROMAN', 'neutral', "I checked the registration board at dawn. Orin's box seats are still empty."),
            P('ROMAN', 'smug', "Either the Director slept in, or he's saving his speech for the final bell."),
        ], [IF(REID_HERE, [
            MV(REI_L, [{'jump': [0, 0]}, 'face_player']), S('pbTurnTowardEvent($game_player, pfm_event("%s"))' % REI_L),
            P('REID', 'happy', "Hah! Made it in one piece, \\PN! Mina's already staked out row three in the stands!"),
            P('REID', 'neutral', "Every road from Saltmere to Rimeholt poured straight onto this hill today."),
            TURN(REI_L, 'up'), {'wait': 12}, MV(REI_L, ['face_player']),
            P('REID', 'smug', "Feels wild, huh? Same boots that stepped off Edda's plank, climbing Crownhaven."),
        ])]),
        MV(WDN_L, ['face_player']), S('pbTurnTowardEvent($game_player, pfm_event("%s"))' % WDN_L),
        N(WDN, "One warning before you take the upper stairs, Challenger. Commander Hollis is up there."),
        alone,
        TURN(MIL_L, 'up'), {'wait': 14}, MV(MIL_L, ['face_player']), TURN('player', 'up'),
        P('MILA', 'serious', "Alone? No barricades, no sirens? Then he's waiting specifically for you, \\PN."),
        IF(ROMAN_HERE, [P('ROMAN', 'neutral', "Go clear the gate, \\PN. We'll meet you and Juno at the Plaza steps."), off(ROM_L, boys, False)],
           [IF(REID_HERE, [P('REID', 'happy', "Show Hollis what eighteen badges look like! We'll wait up by the Plaza!"), off(REI_L, boys, False)])]),
        MV('player', ['wait 10', 'turn_right'], wait=False), off(MIL_L, girl), {'waitmove': True}, TURN('player', 'up'), S('$game_map.need_refresh = true'),
    ])]
    t = strips('RB Coronation landing', LANDING['trigger'], CH19, scene)
    for e in t: e['pages'].append(page([], cond=AT(1), through=True))
    here = NOT_RUIN + ' && !map_flag(:rb_ch19_landing)'
    return t + [
        extra(WDN_L[3:], LANDING['gate-warden'], 'trainer_WARDGUARD', 'down', CH19, AT(1), cond=NOT_RUIN, hidden=False, through=False, cmds=[MV('self', ['face_player']), alone]),
        *[extra(n[3:], at, who, 'down', CH19, AT(1), cond=here + also, hidden=False, through=False)
          for n, at, who, also in ((MIL_L, LANDING['mila'], 'MILA', ''), (REI_L, LANDING['reid or roman'], 'REID', ' && ' + IF_REID), (ROM_L, LANDING['reid or roman'], 'ROMAN', ' && ' + IF_ROMAN))],
    ]


def coronation_road():
    # He's alone in the arch, and he's doing his collar again (Ilsa, down the road, told him it was straight).
    canon = [
        *WALK(*GATES['you'], 'up', first='x'), MV(HOL, [{'graphic': ['pose_HOLLIS', 0, 2, 1]}, 'wait 5', {'graphic': ['pose_HOLLIS', 0, 2, 3]}, 'wait 5', {'graphic': ['HOLLIS', 0, 2, 0]}]), {'wait': 8},
        P('HOLLIS', 'neutral', "Alone this time, \\PN. No charter, no sirens. Just one soldier keeping an old vow."),
        P('HOLLIS', 'sad', "Ten years I stood between seven kingdoms and winter dark. I signed every ugly order."),
        P('HOLLIS', 'neutral', "You didn't flinch at Verdance, or under the whale-ribs. That tells me plenty."),
        TURN(HOL, 'up'), {'wait': 10},
        P('HOLLIS', 'neutral', "Orin trusts a bound Jewel to keep Velmora standing. You trust Velmora on its own."),
        TURN(HOL, 'face_player'),
        P('HOLLIS', 'deadpan', "No paperwork today. If your conviction has real steel behind it, prove it here."),
        MV(HOL, ['down']), MV('player', ['dir_fix_on', 'down', 'dir_fix_off']),
        P('HOLLIS', 'angry', "Beat me at these gates, then earn the right to speak on the Festival floor!"),
        IF(fight(':COMMANDER_HOLLIS, "Hollis", 3', 'MOUNTAIN', 'CITY'), [
            P('HOLLIS', 'deadpan', "...Clean victory. Not a wasted turn, and not one move thrown out of anger."),
            P('HOLLIS', 'neutral', "My men wanted a wall at these stairs. You just proved Velmora needed a door."),
            {'wait': 10}, MV(HOL, ['through_on', 'up', 'left 2', 'turn_right', 'wait 6', {'graphic': ['pose_HOLLIS', 0, 2, 3]}]), {'wait': 14},   # out of your way, and a hand up
            SE('Ferry Foghorn'), SHAKE(2, 4, 24), MV(HOL, [{'graphic': ['HOLLIS', 0, 6, 0]}, 'face_player']),
            P('HOLLIS', 'happy', "The Eighteen Gates are open, Challenger. Go win the Festival and prove me wrong."),
            SETV(1),
        ]),
    ]
    ruin = [
        IF('!pfm?(:rb_ch19_ruin_tag_done)', [
            *WALK(51, 17, 'up', first='x'), {'wait': 10}, SHAKE(1, 4, 30), MV(AST_G, ['down', 'turn_down'], wait=False), MV(HOL, ['down', 'turn_down']), {'wait': 8},
            TURN(AST_G, 'right', wait=False), TURN(HOL, 'left'),
            P('ASTRID', 'deadpan', "Ten years clashing across your barricades, Hollis. Strange place to share cover."),
            P('HOLLIS', 'deadpan', "Don't get used to it, Captain. My boots still outrank yours."),
            P('ASTRID', 'neutral', "Live past \\PN first, Commander. Then we'll argue rank."),
            TURN(AST_G, 'down', wait=False), TURN(HOL, 'down'),
            P('ASTRID', 'angry', "You drained seven kingdoms and didn't blink while refugees burned on the dunes!"),
            MV(JUN_G, ['down', 'turn_down']),
            P('JUNO', 'sad', "Please, \\PN. For the kid who stepped off Edda's ferry, stop right here!"),
            IF(fight(':COMMANDER_HOLLIS, "Hollis", 4, :CAPTAIN_ASTRID, "Astrid", 2', 'MOUNTAIN', 'CITY'), [
                S('pfm_set(:rb_ch19_ruin_tag_done)'),
                SE('Player bump'), MV(AST_G, ['dir_fix_on', 'left', 'dir_fix_off', 'turn_right'], wait=False), MV(HOL, ['dir_fix_on', 'up', 'dir_fix_off', 'turn_down']), TURN(JUN_G, 'left'),
                P('ASTRID', 'sad', "...Hold the arch, Juno... don't let them pass..."),
                MV(JUN_G, ['left', 'turn_down']),                                          # and she stands in the middle of it
                S('$player.heal_party'),
            ]),
        ]),
        IF('pfm?(:rb_ch19_ruin_tag_done)', [
            P('JUNO', 'angry', "You broke every road we walked together. If nobody else can stop you, I have to try!"),
            IF(fight(':RIVAL_JUNO, "Juno", 8', 'MOUNTAIN', 'CITY'), [
                MV(JUN_G, ['through_on', 'dir_fix_on', 'up', 'right', 'dir_fix_off', {'graphic': ['kneel_JUNO', 0, 8, 0]}]), {'wait': 10},
                P('JUNO', 'sad', "...I'm sorry, Velmora..."),
                P('HOLLIS', 'deadpan', "...Gods help Crownhaven."),
                {'wait': 20}, MV('player', ['through_on', 'up 4', {'opacity': 0}]), *BLACK, SETV(1), S('$game_player.moveto(51, 13); $game_player.opacity = 255; $game_player.through = false'), *FADEIN,
            ]),
        ]),
    ]
    scene = [IF('$game_variables[168] == 0', [IF(RUIN, ruin, canon)])]
    # The top of the steps, once the gates are open (Gemini's EX-18, and PF-79): three people who've come to watch, on the stair's
    # shoulder. (47, 15), where the script has Tessa, is a banner post since the road was drawn again: she's on Larch's other side
    LAR, JUN, TES = ('RB %s (Coronation steps)' % n for n in ('Prof. Larch', 'Juno', 'Tessa'))
    puffed = [IF('pfm?(:rb_ch19_steps)', [P('LARCH', 'happy', "Go on, go on. I'll catch you up. I always catch up.")], [
        TURN(LAR, 'right', wait=False), TURN(JUN, 'left', wait=False), TURN(TES, 'right'),
        P('LARCH', 'sad', "Twelve flights of marble. Whoever built Crownhaven hated knees."),
        P('JUNO', 'happy', "You climbed Ironreach's shaft in wool boots, Professor. Don't play fragile."),
        P('LARCH', 'neutral', "That was science. This is a parade. Look at \\PN, though."),
        *[TURN(n, 'face_player', wait=False) for n in (JUN, LAR, TES)], {'wait': 14},
        P('JUNO', 'happy', "Barely even winded. Makes the rest of us look old."),
        IF(SPLIT, [
            P('TESSA', 'deadpan', "Don't grin at me, \\PN. I'm up here watching Orin's doors, not cheering."),
            P('TESSA', 'neutral', "Not one Directorate clerk has come above ground since dawn. Too quiet."),
        ], [
            P('TESSA', 'smug', "Beat Hollis in his dress coat and didn't even scuff your collar. Show-off."),
            P('TESSA', 'neutral', "Still no sign of Orin above ground since dawn. Whole Directorate's underground."),
        ]),
        TURN(JUN, 'left'), {'wait': 6}, MV(JUN, [{'jump': [0, 0]}, 'face_player']),
        P('JUNO', 'surprised', "Did you see the draw glass yet? Sixteen names, zero byes, wide open top to bottom."),
        P('LARCH', 'happy', "No pre-seeded finals this decade. Whoever earns the dais earns it outright."),
        IF(BELLS, [P('TESSA', 'deadpan', "Get into Processional Plaza before Mila's flour-sack starts chiming in public.")]),
        P('JUNO', 'happy', "We'll meet you right by the Plaza steps, \\PN!"),
        S('pfm_set(:rb_ch19_steps)')])]
    watching = lambda n, at, k, d, also='': ev(n, at, page([]), page([{'comment': 'Condition: ' + NOT_RUIN + also}] + puffed, k, d, cond=AT(1)), page(HIDE, cond={'var': ['STORY_CHAPTER', 20]}))
    down_there = ' && !map_flag(:rb_ch19_huddle)'                               # once you've met them on the plaza, that's where they are
    t = strips('RB Eighteen Gates approach', GATES['trigger'], CH19, scene)                         # the stair is eight wide since it was drawn again
    for e in t:
        e['pages'].append(page([], cond=AT(1), through=True))
    return [
        ev(HOL, GATES['hollis'], page([]), page(scene, 'HOLLIS', 'down', cond=CH19), page(HIDE, cond=AT(1))),
        extra(AST_G[3:], (50, 14), 'ASTRID', 'down', CH19, AT(1), cond=IS_RUIN, hidden=False), extra(JUN_G[3:], (52, 14), 'JUNO', 'down', CH19, AT(1), cond=IS_RUIN, hidden=False),
        watching(LAR, GATES['larch'], 'trainer_PROFESSOR', 'right'), watching(JUN, GATES['juno'], 'JUNO', 'left', down_there), watching(TES, GATES['tessa'], 'TESSA', 'right', down_there),
        # where he stepped to, and he's still there on the way back
        ev('RB Hollis stood aside', GATES['hollis after'], page([]),
           page([{'comment': 'Condition: ' + NOT_RUIN}, P('HOLLIS', 'neutral', "Go on. I'm off duty."), N('Hollis', "I've been standing here trying to think what one does.")], 'HOLLIS', 'right', cond=AT(1)),
           page(HIDE, cond={'var': ['STORY_CHAPTER', 20]})),
    ] + t + landing()


# ---- 495: Processional Plaza: all of them on the steps, and Harlan by the doors (Canon) / Harlan & Zygarde Complete on the Basilica steps (Ruin) --
HAR_P, ZY_P, ZYC_P = 'RB Harlan (Processional Plaza)', 'RB Zygarde (Processional Plaza)', 'RB Zygarde whole (Processional Plaza)'


JU_H, MI_H, TE_H, RE_H, RO_H = ('RB %s (Plaza steps)' % n for n in ('Juno', 'Mila', 'Tessa', 'Reid', 'Roman'))
# Two ways onto the plaza: up its own stair from the Festival grounds, or along the terrace from Basilica Close, which comes in past the doors at (22, 14)
FROM_THE_CLOSE = lambda d: [MV('player', ['right', 'down 3', 'right 2', 'turn_' + d])]


def huddle(lead):
    """Everybody who's coming, on the plaza's steps, the night before"""
    down = lambda who, n=0: MV(who, ['through_on', 'wait %d' % (4 * n + 1), {'speed': 4}, 'down 3', {'opacity': 0}], wait=False)
    everybody = (JU_H, MI_H, TE_H, RE_H, RO_H)
    go = [*[down(n, i) for i, n in enumerate(everybody)], {'waitmove': True}, TURN('player', 'up'), S('$game_map.need_refresh = true')]
    # You told them at the fire you'd do the sums, and you've Harlan's clipboard under your arm: two lines, and they leave you to your rounds.
    # The rest of this scene is what that costs (PF-79 as changed on 2026-12-31; Chapter 18's Roman says so at the fire)
    patrol = [
        *[TURN(n, 'face_player', wait=False) for n in everybody], {'waitmove': True}, {'wait': 10},
        P('JUNO', 'sad', "Harlan's watch clipboard already... guess you're skipping the pastries for patrol."),
        TURN(MI_H, 'left'), {'wait': 8}, MV(MI_H, ['face_player']),
        P('MILA', 'deadpan', "Fine. Go check your perimeter, Champion. We'll see you when the bell rings."),
    ]
    return IF('$game_variables[168] == 1 && !' + RUIN + ' && !pfm?(:rb_ch19_huddle)', [S('pfm_set(:rb_ch19_huddle)'), *lead, IF(DEFIED % 'sums', patrol, [
        TURN(JU_H, 'right', wait=False), TURN(MI_H, 'left'),
        IF(BELLS, [
            SE('Anim/metal'), MV(MI_H, [{'jump': [0, 0]}]), {'wait': 6},
            P('JUNO', 'surprised', "Mila! Your bread loaf just rang in B-flat!"),
            P('MILA', 'happy', "Security took two cowbells at the south arch, so Gran baked six more in a rye loaf!"),
            P('TESSA', 'deadpan', "Frostwick treats contraband like a bake sale. Unbelievable."),
            P('MILA', 'smug', "Dense rye dampens the clapper till you break the crust! Gran tested three batches!"),
            P('JUNO', 'happy', "Try not to slice one on camera, Mila. The Choir ushers already look nervous."),
        ]),
        *[TURN(n, 'face_player', wait=False) for n in everybody], {'waitmove': True}, {'wait': 6},
        P('JUNO', 'neutral', "Verdance's cider cart beat the Choir parade up the hill. My town brought banners too."),
        IF(ROMAN_HERE, [
            IF(BELLS, [P('ROMAN', 'smug', "Enjoy the pastries. The glass pairs sixteen names at sunrise, zero seeded byes.")],
               [P('ROMAN', 'smug', "The glass pairs sixteen names at sunrise, zero seeded byes.")]),
            P('ROMAN', 'deadpan', "Four straight bouts, \\PN. Anyone in that draw can take the dais if you blink."),
            TURN(MI_H, 'right'),
            P('MILA', 'smug', "Hear that, Roman? Means even your neat bracket notes can get flipped in Round One."),
            TURN(RO_H, 'left'),
            P('ROMAN', 'neutral', "Then somebody will have to beat six real Pokémon to do it."),
            MV(RO_H, ['face_player'], wait=False), MV(MI_H, ['face_player']),
            P('ROMAN', 'deadpan', "If the glass pairs us early, \\PN, don't expect mercy for old Lumen memories."),
        ], [IF(REID_HERE, [
            MV(RE_H, [{'jump': [0, 0]}]),
            P('REID', 'happy', "Sixteen names on the glass, four bouts to the top! Nobody gets a free pass tomorrow!"),
            P('REID', 'smug', "Hope the draw puts us on opposite sides till the end, \\PN. Mina wants a show."),
            IF(BELLS, [
                TURN(MI_H, 'right'), SE('Anim/metal'), MV(MI_H, [{'jump': [0, 0]}]),
                P('MILA', 'happy', "Speak for yourself, Ferrow! If I draw you first round, I'm ringing every bell!"),
                MV(RE_H, ['turn_left', {'jump': [0, 0]}]),
                P('REID', 'shocked', "Hey, don't rattle those near my team! Save the brass for the stands!"),
                MV(RE_H, ['face_player'], wait=False), MV(MI_H, ['face_player']),
            ]),
            P('REID', 'happy', "Whoever pops up opposite me in Round One better pack full restores! I'm swinging first!"),
        ])]),
        IF(SPLIT, [
            P('TESSA', 'deadpan', "Keep your heads sharp. We aren't on the same team, \\PN, and I'm still watching Orin."),
            P('TESSA', 'neutral', "Win clean tomorrow, or the Director walks straight out from under this floor."),
        ], [
            P('TESSA', 'neutral', "Laugh now, because Orin's crew is sitting right beneath these flagstones."),
            P('TESSA', 'happy', "Win the bracket cleanly, \\PN. Give all seven kingdoms a match they can't ignore."),
        ]),
        TURN(JU_H, 'down'), {'wait': 16}, MV(JU_H, ['face_player']),
        P('JUNO', 'happy', "Look at the eve lanterns, all strung across the plaza. Everybody we met made it up here."),      # "along the Basilica wall": that's another building
        TURN(MI_H, 'up'), {'wait': 10}, MV(MI_H, ['face_player']),
        P('MILA', 'neutral', "One quiet breath before the bell, \\PN. Harlan's standing right up there by the doors."),
        P('JUNO', 'happy', "Go say hello to him before Opening Day. See you in the bracket!"),
    ]), *go])


def processional_plaza():
    ruin = lambda lead: IF(RUIN + ' && $game_variables[168] == 1', [
        *lead, {'wait': 14}, TURN(HAR_P, 'down'), SE('Cries/ZYGARDE'), SHAKE(3, 5, 40), FLASH(90, 230, 130, 150, 16), SHOW(ZYC_P, slow=2), {'wait': 14},
        P('HARLAN', 'angry', "I wished you luck in Lumen, kid. Then I watched you throw every friend into the fire!"),
        P('HARLAN', 'sad', "Eighteen badges meant a pact with every town. You turned them into a crowbar."),
        P('HARLAN', 'angry', "Zygarde is the Guardian of Order. Neither of us lets you cross this threshold!"),
        IF(fight(':CHAMPION_HARLAN, "Harlan", 2'), [
            SE('Cries/ZYGARDE'), GONE(ZYC_P, slow=3), MV(HAR_P, ['through_on', 'dir_fix_on', 'left', 'dir_fix_off', 'turn_right']), {'wait': 8},
            P('HARLAN', 'sad', "...Zygarde... forgive me... I couldn't hold the door..."),
            SE('Door enter'), SHAKE(2, 3, 30), MV('player', ['through_on', 'up 3', {'opacity': 0}]), *BLACK, S('$game_player.moveto(25, 14); $game_player.opacity = 255; $game_player.through = false'),
        ] + TO_CHAPTER_20 + FADEIN),
    ])
    straight_up = WALK(*DOORS['you'], 'up', first='x')
    # Ask him again and it's cowbells (PF-77 section 8; Gemini's words). Not if you left Frostwick to the storm: then he only says the first part.
    bells = [
        TURN(HAR_P, 'face_player'),
        P('HARLAN', 'deadpan', "Fourteen cowbells in row three. Tell Mila her gran's rye loaf fooled nobody at the gate."),
        SE('Cries/ZYGARDE'), MV(ZY_P, [{'jump': [0, 0]}, 'turn_down']), {'wait': 8},
        P('HARLAN', 'happy', "Twelve years Champion, and nothing scares me like Frostwick on a tournament morning."),
    ]
    eve = [IF('!' + RUIN, [IF('pfm?(:rb_ch19_eve) && !pf_chose?(:ch10_mila_split, :stop_solis)', bells, [
        S('pfm_set(:rb_ch19_eve)'),
        SE('Cries/ZYGARDE'), MV(ZY_P, [{'jump': [0, 0]}, 'face_player']), {'wait': 8}, TURN(HAR_P, 'face_player'),
        P('HARLAN', 'happy', "Opening Day tomorrow. Twelve years wearing this coat, and one Opening Day in all of it."),
        N('Champion Harlan', "I still can't sleep the night before."),
        P('HARLAN', 'neutral', "Remember backstage in Lumen, \\PN? Three badges on your clip, ground humming under us."),
        SE('Cries/ZYGARDE'), MV(ZY_P, [{'jump': [0, 0]}, 'face_player']), {'wait': 8}, TURN(HAR_P, 'right'),
        P('HARLAN', 'happy', "Still perks up his ears whenever you walk close. Better judge of character than me."),
        P('HARLAN', 'neutral', "Every winter Orin drew harder on the Plates, this old partner bled cells to keep us whole."),
        {'wait': 10}, TURN(HAR_P, 'face_player'),
        P('HARLAN', 'happy', "I didn't expect you to bring half the continent's noise up these steps."),
        IF('!Prismfall::FestivalWeb.playing?', [P('HARLAN', 'sad', "Truth is, my knees are glad a new crew is stepping onto that floor tomorrow.")]),
        IF('pfm?(:rb_ch18_fire_defied)', [P('HARLAN', 'neutral', "Heard you argued with your own trail by the fire, \\PN. Folks who never doubt scare me.")]),      # story_reboot_ch18.py sets it
        P('HARLAN', 'neutral', "Whatever happens when that bell rings tomorrow, you walked this road straight."),
    ])], [ruin(straight_up)])]
    t = strips('RB Basilica steps (Ruin)', DOORS['trigger'][:-1], AT(1), [ruin(straight_up)])      # the carpet is five wide since it was drawn again
    stair = strips('RB Plaza stair', PLAZA['trigger'][:-1], AT(1), [huddle(WALK(*PLAZA['you'], 'up', first='x'))])
    close = strips('RB Plaza from the Close', PLAZA['trigger'][-1:], AT(1), [ruin(FROM_THE_CLOSE('up')), huddle(FROM_THE_CLOSE('down'))])
    for e in t + close: e['pages'].append(page([], cond=AT(5), through=True))
    for e in stair: e['pages'].append(page([], cond=AT(2), through=True))
    here = NOT_RUIN + ' && !map_flag(:rb_ch19_huddle)'
    return [
        ev(HAR_P, (25, 15), page([]), page(eve, 'HARLAN', 'down', cond=AT(1)), page(HIDE, cond=AT(2))),
        extra(ZY_P[3:], (26, 15), 'Followers/ZYGARDE_1', 'down', AT(1), AT(2), cond=NOT_RUIN, hidden=False, step=True),
        extra(ZYC_P[3:], (25, 14), 'Followers/ZYGARDE', 'down', AT(1), AT(2), cond=IS_RUIN, step=True),
        *[extra(n[3:], at, who, d, AT(1), AT(2), cond=here + also, hidden=False, through=False)
          for n, at, who, d, also in ((JU_H, PLAZA['juno'], 'JUNO', 'right', ''), (MI_H, PLAZA['mila'], 'MILA', 'left', ''), (TE_H, PLAZA['tessa'], 'TESSA', 'right', ''),
                                      (RE_H, PLAZA['reid or roman'], 'REID', 'left', ' && ' + IF_REID), (RO_H, PLAZA['reid or roman'], 'ROMAN', 'left', ' && ' + IF_ROMAN))],
    ] + t + stair + close


# ---- 491: Altar Stage — the Festival of Champions (Scene 19.2) --------------------------------------------------------
JU_A, MI_A, TE_A, LA_A = ('RB %s (ringside)' % n for n in ('Juno', 'Mila', 'Tessa', 'Prof. Larch'))
# in the walk between the ring and the east seats, three squares clear of where your opponent stands. Larch has Juno's place when Juno can't
RINGSIDE = {JU_A: ((15, 14), 'JUNO'), LA_A: ((15, 14), 'trainer_PROFESSOR'), MI_A: ((16, 14), 'MILA'), TE_A: ((17, 14), 'TESSA')}
FOE = 'RB Festival opponent'                                # the web's (story_zzz_festival_web.py): whoever you just beat, back in the tunnel's mouth
ANGRY = 'Prismfall::FestivalWeb.angry?(:%s)'                # they met you earlier today, over something you did to them


def opening_bell():
    """once, before the first round. It has to stand beside the rounds and not in one: story_zzz_festival_web.py writes what's in those"""
    return IF('$game_variables[168] == 1 && !pfm?(:rb_ch19_opening_bell)', [
        S('pfm_set(:rb_ch19_opening_bell)'), SE('Bell'), {'wait': 20},
        N('Stadium Announcer', "Welcome, all seven kingdoms, to the decennial Festival of Champions!"),
        S('Prismfall::FestivalStands.cheer'),
        P('HARLAN', 'happy', "Every town from Saltmere to Wyrmrest sent their finest to this marble today."),
        P('HARLAN', 'neutral', "No politics on this floor, challengers. Let your teams answer the bell!"),
        P('HARLAN', 'happy', "Give all seven kingdoms a bracket they remember long after winter breaks!"),
    ])


def before_the_final():
    """Once, as you step up for the last match: whoever of yours isn't standing across from you is at the ropes.
    Not your opponent (nobody cheers for the one they're about to fight), not Tessa if she left you, not Mila if she came at you angry an hour
    ago ("I'm done for today"), and nobody makes jokes about Frostwick's roof if you left it to the storm. Juno comes anyway: she said she would."""
    fin = lambda who: FINALIST % who
    juno, larch = '!(%s)' % fin('JUNO'), '%s && !%s' % (fin('JUNO'), ANGRY % 'LARCH')
    mila = '%s && !(%s) && !%s' % (BELLS, fin('MILA'), ANGRY % 'MILA')
    tessa = '!%s && !(%s)' % (SPLIT, fin('TESSA'))
    comes = lambda who: MV(who, ['through_on', {'opacity': 90}, 'wait 2', {'opacity': 180}, 'wait 2', {'opacity': 255}, 'face_player'], wait=False)
    return IF('$game_variables[168] == 4 && !pfm?(:rb_ch19_final_breath)', [S('pfm_set(:rb_ch19_final_breath)'), IF('(%s) || (%s) || (%s) || (%s)' % (juno, larch, mila, tessa), [
        IF(juno, [comes(JU_A)], [IF(larch, [comes(LA_A)])]), IF(mila, [comes(MI_A)]), IF(tessa, [comes(TE_A)]), {'waitmove': True}, TURN('player', 'right'), {'wait': 6},
        IF(juno, [P('JUNO', 'happy', "One last match, \\PN! The whole glass dome is shaking from the stands!")],
           [IF(larch, [P('LARCH', 'happy', "One last match, \\PN! Even my knees forgot they hurt watching this draw!")])]),
        IF(mila, [MV(MI_A, [{'jump': [0, 0]}]), P('MILA', 'happy', "Frostwick's section nearly lost its roof! Leave nothing in the bag up there!")]),
        IF(juno, [P('JUNO', 'neutral', "Your team got you through three straight rounds, \\PN. Breathe once and step up.")]),
        IF(tessa, [P('TESSA', 'smug', "Fourteen badges ago you couldn't keep dry boots. Go finish the bracket, \\PN.")]),
        *[TURN(n, 'left', wait=False) for n in RINGSIDE], {'waitmove': True}, TURN('player', 'up'),
    ])])


def festival():
    def next_round(n):
        return [S('$player.heal_party'), SETV(n)] + BLACK + [
            {'transfer': {'map': 491, 'x': 12, 'y': 17, 'dir': 'up'}}] + FADEIN

    # Who it is, how they walk on and what they say are the web's (Core 082-084); an announcer calls the round, out loud. What stays here is
    # what follows a win. (Until 2026-12-23 the four rounds were written out here, with nine narration boxes nobody could hear since.)
    web = lambda n, won: [IF('Prismfall::FestivalWeb.round(%d)' % n, won)]
    r16, qf, semi = web(1, next_round(2)), web(2, next_round(3)), web(3, next_round(4))
    here = [{'opacity': 255}, {'jump': [0, 0]}, 'face_player']
    shouts = lambda who, ropes: [IF(FINALIST % who, [MV(FOE, here), TURN('player', 'left')], [MV(ropes, here), TURN('player', 'right')])]
    final = web(4, [
        P('HARLAN', 'happy', "...Magnificent! Every single turn earned cleanly!"),
        P('HARLAN', 'happy', "Crownhaven, rise to your feet! Velmora has a new Champion!"),
        SE('Earth4'), SHAKE(8, 11, 30), {'wait': 10}, SE('Crash'), FLASH(255, 255, 255, 220, 10), MV('player', ['dir_fix_on', 'down', 'dir_fix_off']), SHAKE(8, 12, 40),
        *[x for _ in range(3) for x in (SE('Battle buzzer'), FLASH(220, 30, 40, 130, 14), {'wait': 14})],              # and that's the alarm, from underneath
        # Mila shouts it from the ropes; or, if it was Mila you just beat, from the tunnel's mouth, where she went off. Tessa the same
        *shouts('MILA', MI_A),
        P('MILA', 'shocked', "The marble! The whole center ring just split open right under the dais!"),
        IF(SPLIT, [P('MILA', 'angry', "Those crimson klaxons are coming from beneath the floor! That's Orin's vault!")],
           [*shouts('TESSA', TE_A), P('TESSA', 'angry', "Red klaxons right under the marble! Orin didn't even wait for the trophy!")]),
        SHAKE(4, 9, 20), TURN('player', 'up'),
        P('HARLAN', 'angry', "Clear the lower stands! \\PN, brace yourself, the Crucible is coming up!"),
        S('Prismfall::FestivalStands.run'), MV(FOE, ['through_on', {'speed': 5}, 'left 3', {'opacity': 0}], wait=False),
        *[MV(n, ['through_on', {'speed': 5}, 'wait 2', 'right 4', {'opacity': 0}], wait=False) for n in (MI_A, TE_A, JU_A, LA_A)], {'wait': 20},
        S('$player.heal_party'),
    ] + TO_CHAPTER_20)
    scene = [IF('!' + RUIN, [
        opening_bell(), before_the_final(),
        IF('$game_variables[168] == 1', r16),
        IF('$game_variables[168] == 2', qf),
        IF('$game_variables[168] == 3', semi),
        IF('$game_variables[168] == 4', final),
    ])]
    t = strips('RB Festival ring', [(x, 16) for x in (11, 12, 13)], AT(1), scene)
    for e in t:
        e['pages'].append(page([], cond=AT(5), through=True))
    return [
        ev('RB Harlan (Festival dais)', (12, 13), page([]),
           page([P('HARLAN', 'happy', "I'll be waiting by the dais, \\PN. Give Crownhaven a show.")], 'HARLAN', 'down', cond=AT(1)),
           page(HIDE, cond=AT(5))),
        *[extra(n[3:], at, look, 'left', AT(4), AT(5), cond=NOT_RUIN) for n, (at, look) in RINGSIDE.items()],
    ] + t


def main():
    SL.patch('893_the_coronation_road.yaml', 893, coronation_road(), tag=TAG)
    SL.patch('495_temple_arena_processional_plaza.yaml', 495, processional_plaza(), tag=TAG)
    SL.patch('491_temple_arena_altar_stage.yaml', 491, festival(), tag=TAG)
    print('story_reboot_ch19: 893, 495, 491 patched cleanly')


if __name__ == '__main__':
    main()
