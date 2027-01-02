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


# ---- staging helpers (story_reboot_ch18.py uses them too) --------------------------------------------------------------
def fade_to(who, *steps, wait=True, each=2):
    """opacity in steps: somebody comes out of the mist, or goes back into it"""
    route = []
    for op in steps: route += [{'opacity': op}, 'wait %d' % each]
    return MV(who, ['through_on'] + route[:-1], wait)


def walk_off(who, *route, wait=False):
    """walks away, and isn't there any more once it is off the screen"""
    return MV(who, ['through_on'] + list(route) + [{'opacity': 0}], wait)


# 016_Staging.rb's own: they go easy when the player has asked for no flashing lights
def flash(r, g, b, alpha, frames): return S('pfm_flash(%d, %d, %d, %d, %d)' % (r, g, b, frames, alpha))
def shake(power, speed, frames): return S('pfm_shake(%d, %d, %d)' % (power, speed, frames))


def player_to(x, y, face, first='y'):
    """The scene can start from any tile of its touch strip, or by talking to somebody: walk the player to the scene's mark.
    `face`: 2 down, 4 left, 6 right, 8 up; `first`: which way to go first."""
    order = 'down + across' if first == 'y' else 'across + down'
    return [S('m = PBMoveRoute; dx = %d - $game_player.x; dy = %d - $game_player.y   # walk %d,%d %d %s\n'
              'across = [dx < 0 ? m::LEFT : m::RIGHT] * dx.abs\ndown = [dy < 0 ? m::UP : m::DOWN] * dy.abs\n'
              'pbMoveRoute($game_player, %s + [m::TURN_%s])'
              % (x, y, x, y, face, first, order, {2: 'DOWN', 4: 'LEFT', 6: 'RIGHT', 8: 'UP'}[face])), {'waitmove': True}]


def mist(to, frames):
    """the silver mist thickens or thins (opacity 0-255); mist_gone() takes it off the map again"""
    return S('g = $game_map\ng.fog_opacity = 0 if g.fog_name.to_s == ""\n'
             'g.fog_name = "prismfall_seamist"\ng.fog_zoom = 200\ng.fog_sx = 2\ng.fog_sy = 0\n'
             'g.start_fog_opacity_change(%d, %d)' % (to, frames))


def mist_gone(): return S('$game_map.fog_name = ""')


# ---- 440: Gloaming — Celestine's proof & Ilana's final ambush (Scenes 17.1-17.2) ------------------------------------
C, IL, TE, MI = ('RB %s (Great Tree)' % n for n in ('Celestine', 'Ilana', 'Tessa', 'Mila'))
RE, ST, SY = ('RB %s (Great Tree)' % n for n in ('Reid', 'Stoutland', 'Sylveon'))
COR, FRO = ('RB %s (Great Tree)' % n for n in ('Corviknight', 'Frosmoth'))
OFF, TR1, TR2 = 'RB Directorate Officer (Great Tree)', 'RB Trooper 1 (Great Tree)', 'RB Trooper 2 (Great Tree)'
PLATE, BLADE = 'RB Pixie Plate (Great Tree)', 'RB Light blade (Great Tree)'
FAIRIES = ['RB Fairy %d (Great Tree)' % i for i in (1, 2, 3)]
IC, STEPS = 'RB Ilana (Cloister)', ['RB Spilled Plate %d (Cloister)' % i for i in (1, 2, 3, 4)]


# Orin's forty years, step 3 of 4 (PF-78, SCRIPTBOOK 2.3 as rewritten in REVIEW 94; Gemini's words): the proof, with his name on it. And the Gates' standing
# order, which you found yourself in Gravenmoor if the hospice asked you what to do with it (:ch14_gate_order); a save from before that hears it here first.
# One list: a line for this step is added here.
ROOT_LOGS = [
    P('CELESTINE', 'sad', "Gloaming's root-logs settle it. Saltmere's Tide Stone didn't fade forty years ago."),
    N('Celestine', "The root-imprint holds Orin Vey's own seal, drawn dry to light Zenith's first winter grid."),
    IF('Prismfall::Choices.get(:ch14_gate_order)',
       [P('CELESTINE', 'deadpan', "And the standing order you found in Gravenmoor is real. Crownhaven will blast the Gates.")],
       [P('CELESTINE', 'deadpan', "Worse, when Antumbra's seam frayed, Crownhaven wrote a standing order to blast the Gates.")]),
]


def gloaming():
    # The three Directorate men are in the clover before anybody has stood up. `ally`, `mon`: whoever takes the left flank
    # with Celestine (Tessa and her Corviknight, or Mila and her Frosmoth). They land in a row on the grass by the bench.
    def housework(ally, mon, cry, sound):
        def plop(who, dx, dy, wait): return MV(who, ['through_on', 'dir_fix_off', {'jump': [dx, dy]}, 'turn_down', {'script': '@bush_depth = 14'}], wait)
        spin = [t for _ in range(3) for t in ('turn_right', 'wait 1', 'turn_up', 'wait 1', 'turn_left', 'wait 1', 'turn_down', 'wait 1')]
        return [
            MV(C, ['turn_right', 'wait 14', 'turn_down'], False), MV(ally, ['turn_up', 'wait 14', 'turn_right']),      # one glance
            {'wait': 6},
            SE('Anim/HealBell'), flash(225, 205, 255, 150, 14), fade_to(SY, 120, 255, wait=False), {'wait': 4}, SE('Cries/SYLVEON'),
            MV(OFF, spin + ['wait 2']), plop(OFF, 3, 1, True), SE('Anim/Slam'),
            {'wait': 6},
            SE(cry), fade_to(mon, 120, 255), SE(sound),
            plop(TR1, 2, 1, False), plop(TR2, 2, 2, True), SE('Anim/Slam'), {'wait': 2}, SE('Player bump'),
            {'wait': 20},                                                                                         # nobody says anything
            SE('Battle recall'), fade_to(SY, 120, 0), {'wait': 4}, SE('Battle recall'), fade_to(mon, 120, 0), {'wait': 8},
        ]
    def back_to_the_ferry(who, n): return walk_off(who, 'wait %d' % n, 'up', 'up', {'speed': 4}, 'right 7')
    leave = [back_to_the_ferry(TR2, 0), back_to_the_ferry(TR1, 4), back_to_the_ferry(OFF, 10)]
    comes_up = [MV(TE, [{'opacity': 255}, 'through_on', 'up 6', 'right', 'up', 'turn_right'])]
    joint_slay_tessa = comes_up + [
        P('TESSA', 'deadpan', "Sub-Clause 14-B. Look at that—he even brought a brass clipboard into a fairy wood."),
        P('CELESTINE', 'happy', "Oh, how terribly thorough. Tell me, Miss Tessa—do you prefer the left flank, or the speech?"),
        P('TESSA', 'smug', "Left flank. You handle the clipboard."),
    ] + housework(TE, COR, 'Cries/CORVIKNIGHT', 'Anim/gust') + [
        N('Directorate Officer', "M-my regulation warrant! My brass whistle! We didn't even finish paragraph two!"),
        P('CELESTINE', 'happy', "Not a single ribbon mussed, Captain. Do mind the moss on your walk back to the ferry."),
    ] + leave + [
        P('TESSA', 'smug', "And tell Orin Gloaming's paperwork is filed under 'no'."),
        MV(TE, ['left 3', 'up', 'turn_right'], False),
        P('CELESTINE', 'happy', "What splendid company you keep, \\PN. Now—before the mist brings someone with sharper manners..."),
    ]
    joint_slay_mila = [MV(MI, [{'opacity': 255}, 'through_on', 'right', 'up 6', 'right', 'up', 'turn_right'])] + [
        P('MILA', 'deadpan', "Twelve pages of fine print, and he still forgot to wipe his boots on the moss."),
        P('CELESTINE', 'happy', "Oh, how terribly thorough. Tell me, Miss Mila—do you prefer the front row, or the speech?"),
        P('MILA', 'smug', "Front row. You handle the paperwork."),
    ] + housework(MI, FRO, 'Cries/FROSMOTH', 'Anim/Ice2') + [
        N('Directorate Officer', "M-my laminated warrant! My brass whistle! We didn't even finish paragraph two!"),
        P('CELESTINE', 'happy', "Not a single tassel creased, Captain. Do mind the roots on your walk back to the dock."),
    ] + leave + [
        P('MILA', 'deadpan', "Snow-sleds have better brakes than those guys. Sorry for interrupting your tea, Warden."),
        MV(MI, ['left', 'up', 'turn_up'], False),
        P('CELESTINE', 'happy', "Never apologize for tidy housework, dear. Now—come look beneath the Great Tree with me."),
    ]
    proof = [IF('!pfm?(:rb_ch17_proof_seen)', [
        P('CELESTINE', 'happy', "Welcome to Gloaming, \\PN. The Blindwater carried news of Underveil before your boat even tied up."),
        P('CELESTINE', 'neutral', "I do hope you'll forgive the noise. Crownhaven sent a very loud clerk to collect our roots."),
        MV(OFF, [{'opacity': 255}, 'left 8', 'down', 'turn_left'], False), MV(TR1, [{'opacity': 255}, 'down', 'left 7', 'down', 'turn_left'], False),
        MV(TR2, [{'opacity': 255}, 'left 8']),
        N('Directorate Officer', "Halt! By Emergency Mandate Sub-Clause 14-B, this tree's Pixie Plate is hereby requisitioned!"),
        N('Directorate Officer', "Step aside, barefoot woman, or my three-squad checkpoint will be forced to cite you for—"),
        IF('Prismfall::Tallies.tessa_splits?', joint_slay_mila, joint_slay_tessa),
        mist(70, 200),                                                                                   # it comes in while she talks
        P('CELESTINE', 'neutral', "Saltmere's quieted Tide Stone. Juno's wild moss on Wormwood Lea. Now look at the roots at our feet."),
        {'anim': [PLATE, 7]},
        P('CELESTINE', 'neutral', "Our Pixie Plate has been drifting into sleep for a century—and not one branch of Gloamwood withered."),
        P('CELESTINE', 'happy', "Instead, the roots grew deeper to drink ordinary rain. The forest learned to breathe on its own."),
        P('CELESTINE', 'serious', "Director Orin treats Velmora like a frail child that must be chained to miracles or die. He is wrong."),
        *ROOT_LOGS,
        P('CELESTINE', 'serious', "Return all seventeen Plates freely to Arceus, and the land softens gently across generations."),
        P('CELESTINE', 'neutral', "Nothing breaks overnight. Only cages break when they're pulled too tight."),
        S('pfm_set(:rb_ch17_proof_seen)'),
    ])]
    # A blade of light comes out of the mist along the roots and stops a hand short of the Plate. Then she does.
    ambush = [
        mist(125, 14),
        SE('Anim/HyperBeam'), MV(BLADE, [{'opacity': 255}, {'speed': 6}, 'left 8']),
        flash(255, 255, 255, 190, 10), shake(3, 9, 8), fade_to(BLADE, 170, 90, 0, wait=False, each=1),
        *[MV(f, ['through_on', {'jump': [0, 0]}, 'up', {'opacity': 130}, 'up', {'opacity': 0}], False) for f in FAIRIES],
        {'anim': ['player', 3]}, MV(C, ['turn_right']), {'wait': 12},
        MV(IL, ['through_on', {'opacity': 50}, 'left', {'opacity': 90}, 'left', {'opacity': 140}, 'left', {'opacity': 190}, 'left',
                {'opacity': 230}, 'left', {'opacity': 255}, 'left']),
        MV('player', ['turn_right']),
        P('ILANA', 'serious', "Lovely bedtime story, Warden. Tell it to a mountain town when the winter lamps flicker out."),
        P('CELESTINE', 'deadpan', "Ah. Now *here* is a guest who remembers to knock—even if she uses a beam to do it."),
        P('ILANA', 'serious', "Step away from the Pixie Plate, Celestine. Director Orin requires the outer pair before dusk."),
    ]
    reid_cover = [                                                      # up the steps, over your head, and down between them
        MV(RE, [{'opacity': 255}, 'through_on', {'speed': 5}, 'up 6', {'speed': 3}, {'se': 'Player jump'}, {'jump': [3, -3]}, 'turn_right']),
        SE('Anim/Shiny sparkle'), flash(255, 235, 200, 110, 8), {'anim': [RE, 7]}, {'wait': 8},
        P('REID', 'happy', "Remember Lumen, Ilana?! Six-nothing, right? I've replayed every turn you took since!"),
        P('REID', 'serious', "You told me enthusiasm wasn't preparation. Let's see how you handle BOTH of us now!"),
        P('ILANA', 'serious', "...You stopped rushing in, Reid. Good. Show me what you built!"),
    ]
    reid_defects = [                                                    # out of the mist on the other side, Stoutland first
        SE('Cries/STOUTLAND'),
        MV(ST, ['through_on', {'script': 'moveto(15, 19)'}, {'speed': 4}, {'opacity': 70}, 'right 3', {'opacity': 170}, 'right 2', {'opacity': 255},
                'right 5', 'up 2', 'turn_right'], False),
        MV(RE, ['through_on', {'script': 'moveto(13, 19)'}, {'speed': 4}, {'opacity': 70}, 'right 5', {'opacity': 170}, 'right 2', {'opacity': 255},
                'right 5', 'up', 'turn_right']),
        MV(ST, [{'jump': [0, 0]}]), SE('Cries/STOUTLAND'), {'wait': 8},
        P('ILANA', 'shocked', "Reid. You walked out on me in Cragholm. I thought you'd gone home."),
        P('REID', 'angry', "I watched you nearly drop a cavern roof on Cragholm's refugees, Ilana! I'm not going home while you're still doing this!"),
        MV(RE, ['face_player']),
        P('REID', 'sad', "...I know I've got a lot to answer for, \\PN. Save the lecture for after we beat her."),
        MV(RE, ['turn_right']),
        P('REID', 'serious', "Right now, let's end this together!"),
    ]
    mila_steps_up = [                                                   # she may be here already (the three in the clover)
        IF('$game_map.events[%%EV[%s]%%].opacity == 0' % MI,
           [MV(MI, [{'opacity': 255}, 'through_on', {'speed': 4}, 'right', 'up 8', {'speed': 3}])]),
        MV(MI, ['turn_right', {'jump': [0, 0]}]), SE('Anim/Wind1'), {'wait': 6},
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
        mist(175, 20), {'wait': 10},
        MV(IL, ['through_on', 'turn_right', 'wait 8', 'right', {'opacity': 200}, 'right', {'opacity': 140}, 'right', {'opacity': 80}, 'right',
                {'opacity': 30}, 'right', {'opacity': 0}]),
        {'wait': 14}, mist(0, 50),
        *[MV(f, ['through_on', 'wait %d' % (12 + 8 * i), {'opacity': 130}, 'down', {'opacity': 255}, 'down'], False) for i, f in enumerate(FAIRIES)],
        MV(C, ['turn_down']), {'wait': 24},
        MV(C, [{'graphic': ['CELESTINE', 0, 2, 0]}]), {'wait': 10},                                       # and now she gets up
        P('CELESTINE', 'happy', "Well fought, both of you. Gloaming Gym's lantern doors are open—come earn your seventeenth badge."),
        walk_off(C, 'down', 'right 10'), walk_off(TE, 'turn_right', 'wait 10', 'down 8'), walk_off(MI, 'wait 4', 'down 9'),
        walk_off(ST, 'wait 14', 'left', 'down 9'), walk_off(RE, 'face_player', 'wait 14', 'left', 'down 9', wait=True),
        mist_gone(), {'tone': [0, 0, 0, 0, 40]}, S('pbScrollMapToPlayer(3)'),
        SETV(1),
    ]
    # Gloaming's paving is dark to begin with, and after nightfall the whole cast were shadows on it: the lamps come up for them
    lamps_up = S('$game_screen.start_tone_change(Tone.new(34, 30, 22, 0), 40) if PBDayNight.isNight?')
    canon = [lamps_up, S('pbScrollMapTo(25, 18, 4)')] + proof + ambush + [
        IF('pf_chose?(:ch8_reids_bridge, :cover)', reid_cover,
           [IF('pf_chose?(:ch8_reids_bridge, :let_cross)', reid_defects, mila_steps_up)]),
        S('setBattleRule("field", :FAIRY_TALE)'),
        IF(reid_side, [
            IF('Prismfall::Reboot.partner_battle([:RIVAL_REID, "Reid", 5], %s)' % ILANA_FIGHT, after),
        ], [
            IF('Prismfall::Reboot.partner_battle([:RIVAL_MILA, "Mila", 3], %s)' % ILANA_FIGHT, after),
        ]),
    ]
    # Ruin: she got up for nobody else. The fairies see you first; she looks, gets up, turns her back, and goes.
    ruin = [
        S('pbBGMFade(1.5)'),
        *[MV(f, ['step_anime_off']) for f in FAIRIES], {'wait': 16},
        *[MV(f, ['through_on', {'speed': 4}, 'up', {'opacity': 130}, 'up', {'opacity': 0}], False) for f in FAIRIES], SE('Cries/CUTIEFLY'),
        S('\n'.join('$game_self_switches[[$game_map.map_id, %%EV[%s]%%, "A"]] = true' % f for f in FAIRIES)),    # and they stay away
        {'wait': 34},
        SE('Anim/Saint6'), {'tone': [-40, -44, 6, 70, 24]}, {'wait': 40},                                  # what you are carrying
        MV(C, [{'graphic': ['CELESTINE', 0, 2, 0]}]), {'wait': 30},
        MV(C, ['turn_up']), {'wait': 36},
        MV(C, ['through_on', {'speed': 2}, 'down', 'right 4', {'speed': 3}, 'right 6', {'opacity': 0}]),
        {'tone': [0, 0, 0, 0, 30]}, {'wait': 20}, S('$game_map.autoplay'),
        SETV(1),
    ]
    scene = [IF('$game_variables[166] == 0', player_to(23, 18, 8) + [IF(RUIN, ruin, canon)])]
    t = strips('RB Great Tree roots', [(x, 18) for x in (22, 23, 24, 25)], CH17, scene)
    for e in t:
        e['pages'].append(page([], cond=AT(1), through=True))

    # Ruin, after Gym 17: Ilana's interception on the Cloister steps. What she was carrying goes all over the paving, you
    # pick it up, and then there is one more, back under the tree.
    def picked_up(i, dx, dy):
        return [MV(STEPS[i], ['through_on', {'se': 'Mining item get'}, {'jump': [dx, dy]}, {'opacity': 0}]), {'wait': 3}]
    take_the_tree = BLACK + [
        MV(IC, [{'opacity': 0}]), MV('player', [{'script': 'moveto(25, 20)'}, 'turn_up']),
    ] + FADEIN + [
        MV('player', ['up', 'up', 'up']), {'wait': 14},
        SE('Anim/Saint6'), MV(PLATE, ['through_on', 'dir_fix_on', {'jump': [0, 1]}, {'opacity': 0}]), SE('Mining item get'),
        shake(2, 6, 20), SE('Anim/LeechSeedPlanted'), {'tone': [-38, -38, -24, 150, 30]}, {'wait': 60},
        S('$game_self_switches[[$game_map.map_id, %%EV[%s]%%, "A"]] = true\n$game_map.need_refresh = true' % PLATE),
        {'tone': [0, 0, 0, 0, 40]}, {'wait': 20},
    ]
    ruin_ilana = [IF(RUIN + ' && $game_variables[166] >= 2 && !pfm?(:rb_ruin_ilana_done)', player_to(61, 17, 2) + [
        SE('Anim/HyperBeam'), flash(255, 255, 255, 200, 10), shake(3, 9, 8),
        MV(IC, ['through_on', {'opacity': 90}, {'jump': [0, -3]}, {'opacity': 255}, 'turn_up']), {'wait': 6},
        P('ILANA', 'angry', "Stop right there, \\PN. For once I'm not standing here on Orin's orders."),
        P('ILANA', 'angry', "Orin at least wanted to mend Velmora—you're just hollowing it out piece by piece!"),
        P('ILANA', 'serious', "If you want the Pixie Plate, you're going through me first!"),
        IF('setBattleRule("field", :FAIRY_TALE); TrainerBattle.start(%s)' % ILANA_FIGHT, [
            S('pfm_set(:rb_ruin_ilana_done)'),
            P('ILANA', 'sad', "...Not even a hesitation. Gods help whatever's left at Wyrmrest..."),
            MV(IC, ['through_on', 'dir_fix_on', 'backward', 'dir_fix_off', {'script': '@bush_depth = 10'}]), SE('Anim/Slam'), shake(2, 8, 6),
            *[MV(n, ['through_on', 'dir_fix_on', {'script': 'moveto(61, 20)'}, {'opacity': 255}, {'jump': [dx, dy]}], i == 3)
              for i, (n, (dx, dy)) in enumerate(zip(STEPS, ((-1, -1), (1, -1), (-1, 0), (1, 0))))], SE('Mining ping'), {'wait': 10},
            MV(IC, ['turn_down', {'script': '@bush_depth = 10'}]), {'wait': 10},
            P('ILANA', 'sad', "That's every Plate he had left. ...Go on. You were never going to ask."),
            MV('player', ['down']),
        ] + picked_up(0, 1, -1) + picked_up(1, -1, -1) + picked_up(2, 1, -2) + picked_up(3, -1, -2) + [{'wait': 10}] + take_the_tree),
    ])]
    t2 = strips('RB Cloister steps (Ruin)', [(x, 16) for x in (60, 61, 62)], AT(2), ruin_ilana)

    def actor(name, at, sprite, d='down', cond=CH17, until=AT(1), opacity=0, **kw):
        return ev(name, at, page([]), page([], sprite, d, cond=cond, opacity=opacity, through=True, **kw), page(HIDE, cond=until))
    D = 'trainer_MERIDIAN_DIRECTORATE'
    gone = {'var': ['STORY_CHAPTER', 20]}                                            # by then the Plates have all been given back
    plate = ev(PLATE, (25, 16), page([]),
               page(["The Pixie Plate, tucked in among the roots. It's so faint you have to look twice."], 'pf_mirror_plate', 'up', cond=CH17),
               page(HIDE, cond=gone), page(HIDE, cond={'self': 'A'}))
    return [
        ev(C, (24, 16), page([]), page(scene, 'kneel_CELESTINE', 'down', cond=CH17), page(HIDE, cond=AT(1))),
        actor(IL, (35, 17), 'ILANA', 'left'),
    ] + t + t2 + [
        plate,
        actor(TE, (24, 26), 'TESSA', 'up'), actor(MI, (23, 26), 'MILA', 'up'), actor(RE, (22, 26), 'REID', 'up'),
        actor(ST, (21, 26), 'Followers/STOUTLAND', 'right'),
        actor(OFF, (34, 17), D, 'left'), actor(TR1, (35, 16), D, 'left'), actor(TR2, (37, 17), D, 'left'),
        actor(SY, (25, 17), 'Followers/SYLVEON', 'right', step=True), actor(COR, (26, 19), 'Followers/CORVIKNIGHT', 'right', step=True),
        actor(FRO, (26, 20), 'Followers/FROSMOTH', 'right', step=True),
        actor(BLADE, (34, 16), 'pfw_beam_sea', 'left'),
        *[ev(n, at, page([]), page([], 'Followers/' + sp, 'down', cond=CH17, through=True, step=True), page(HIDE, cond=AT(2)), page(HIDE, cond={'self': 'A'}))
          for n, at, sp in zip(FAIRIES, ((21, 17), (26, 16), (19, 18)), ('FLABEBE', 'FLABEBE', 'CUTIEFLY'))],
        actor(IC, (61, 22), 'ILANA', 'up', cond=AT(2), until=gone),
        *[actor(n, (58 + i + i // 3, 22), 'pf_mirror_plate', d, cond=AT(2), until=gone) for i, (n, d) in enumerate(zip(STEPS, ('left', 'right', 'down', 'up')))],
    ]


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
