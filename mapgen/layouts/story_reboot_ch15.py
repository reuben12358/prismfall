"""Story reboot, Chapter 15 "The Iron Crucible": story/64_REBOOT_SCRIPT_CH15.md on the maps.

Every event here is named "RB ..." and only exists on a save with S195 REBOOT_ACT1 on (plugins/Prismfall Core/
053_StoryReboot.rb).

Steps (V164 RB_CH15_STEP, Cap 82, Magnus Gym 15):
  0 Cogsworth (400), outside Strade Works: Canon: RIVAL_ROMAN 3 (canLose) -> :ch15_roman_deal computed
    (:clean iff Prismfall::Tallies.roman_clean? AND you beat Roman) -> Roman card -> Interlude 9 (Roman,
    Loadout 9) -> Drafting Vault (405)                                                                -> 1
    Ruin: tag COMMANDER_HOLLIS 2 + RIVAL_ROMAN 4 -> straight to the Foundry Floor (403)               -> 2
  1 Drafting Vault (405, Roman POV): Solis's overdrive blueprint, Orin's offer (:clean -> "Pass." +
    Magnus's sabotage promise / :backs_orin -> Roman takes the seat) -> interlude ends -> 403         -> 2
  2 Foundry Floor (403): :backs_orin -> tag COMMANDER_HOLLIS 2 + LEADER_MAGNUS 50 first; Ruin -> Roman's
    catwalk line; then StageTableau "pf_stage_ch15_zekrom" -> Zekrom boss (:ZEKROM_ENGINE)             -> 3
  3 Cogsworth Gym 15 (413, Magnus): badge hook in 053_StoryReboot.rb                                  -> 4 (V102 = 16)

No narration boxes (2026-12-23): what the script tells in brackets happens on the map. The barricades stand in the street,
Roman comes down the steps, page four is a page you see (Pictures/pf_c16_blueprint, read in close-ups, the last one in red
ink), the folder slides along the table, and Zekrom comes down through the roof onto the Crucible.

    python3 -I layouts/story_reboot_ch15.py && python3 -I build.py 400 403 405 --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import P, N, S, IF, CH, MV, SE, HIDE, BACK, page, ev, strips, NAMES

TAG = 'reboot_ch15'
STEP = 'RB_CH15_STEP'
NAMES.update({'ROMAN': 'Roman', 'HOLLIS': 'Commander Hollis', 'ORIN': 'Director Orin', 'MAGNUS': 'Magnus',
              'SOLIS': 'Dr. Solis', 'MILA': 'Mila'})
RUIN = 'Prismfall::Tallies.ruin?'


# For whoever draws this map: who stands where, what they walk over, and the squares that start the scene. Nobody may be able to get from `start` to
# `goal` without stepping on one of those. story_zzz_sightings.py --squares reads this table.
WORKS = {'map': 400, 'mila': (66, 35), 'trigger': [(63, 36), (68, 35), (68, 36), (68, 37), (67, 38)],                            # a ring round the squares Roman's scene starts on
         'shut': [(63, 34), (64, 34), (68, 34), (63, 35)],                        # his barricades and the Foundry Stoker, who close the rest of it
         'walked': [(67, 35), (67, 36), (67, 37), (68, 38), (68, 39), (68, 40)], 'start': [(52, 34), (71, 46), (62, 28)], 'goal': (66, 36)}


def SETV(n): return {'var': [STEP, n]}
def AT(n): return {'var': [STEP, n]}            # page condition: RB_CH15_STEP >= n
CH15 = {'var': ['STORY_CHAPTER', 15]}
INTER9 = {'var': ['INTERLUDE_ACTIVE', 9]}
BLACK = [{'tone': [-255, -255, -255, 0, 18]}, {'wait': 18}]
FADEIN = [{'tone': [0, 0, 0, 0, 18]}, {'wait': 18}]


# ---- staging (story_reboot_ch16.py uses these too) -------------------------------------------------------------------
# pfm_flash / pfm_shake and not $game_screen: they are gentler for a player who has photosensitive mode on
def FLASH(r, g, b, alpha, frames): return S('pfm_flash(%d, %d, %d, %d, %d) rescue nil' % (r, g, b, frames, alpha))
def SHAKE(power, speed, frames): return S('pfm_shake(%d, %d, %d) rescue nil' % (power, speed, frames))
def SOFT(name, volume, pitch=100): return S('pbSEPlay("%s", %d, %d) rescue nil' % (name, volume, pitch))
def STEPS(n, gap=5, volume=40, pitch=70): return [SOFT('Anim/Knock', volume, pitch), {'wait': gap}] * n      # boots on iron, or stone
def ONLY(cond, cmds=()): return [{'comment': 'Condition: ' + cond}] + list(cmds)      # a page that is only there while `cond`
def PUT(name, x, y): return S('pfm_event("%s").moveto(%d, %d) rescue nil' % (name, x, y))      # a thing nobody can see yet, to where it's needed
COME = [{'opacity': 90}, 'wait 2', {'opacity': 170}, 'wait 2', {'opacity': 255}]
GONE = [{'opacity': 170}, 'wait 2', {'opacity': 85}, 'wait 2', {'opacity': 0}]
NOT_RUIN, IS_RUIN = 'choice(:ch12_ruin_ponr) != :ruin', 'choice(:ch12_ruin_ponr) == :ruin'


def walk(turn, *legs):
    """The player walks to their mark, from whichever tile the scene began on, and turns. legs: ('x', 22), ('y', 25), in order"""
    ruby = ['r = []', 'x, y = $game_player.x, $game_player.y']
    for axis, to in legs:
        less, more = ('LEFT', 'RIGHT') if axis == 'x' else ('UP', 'DOWN')
        ruby.append('r += [PBMoveRoute::%s] * [%d - %s, 0].max + [PBMoveRoute::%s] * [%s - %d, 0].max' % (more, to, axis, less, axis, to))
        ruby.append('%s = %d' % (axis, to))
    return [S('\n'.join(ruby + ['pbMoveRoute($game_player, r + [PBMoveRoute::TURN_%s], true)' % turn.upper()])), {'waitmove': True}]


def prop(name, at, cond, until, sprite='', d='down', tile=None, opacity=255, step=False, only=None):
    """A thing in a scene: there from `cond` to `until`, never in anybody's way. sprite, or a tile of the map's own tileset"""
    p = page(ONLY(only) if only else [], sprite, d, cond=cond, through=True, opacity=opacity, step=step)
    if tile: p['graphic'] = {'tile': tile, 'opacity': opacity}
    return ev('RB ' + name, at, page([]), p, page(HIDE, cond=until))


# ---- 400: Cogsworth — Roman's Crucible Clash (Scene 15.1) -----------------------------------------------------------
GATE_ROMAN, GATE_HOLLIS = 'RB Roman (Strade gate)', 'RB Hollis (Strade gate)'
GRILLES = [(63, 34), (64, 34), (68, 34), (69, 34), (70, 34)]       # along the front of the Works; the door (67,33) stays open


def cogsworth():
    # the furnaces inside take a breath: the light in the street goes orange, and comes back
    furnace = [SE('Anim/Steam'), SHAKE(2, 8, 14), {'tone': [46, 18, -14, 6, 7]}, {'wait': 12}, {'tone': [0, 0, 0, 0, 12]}, {'wait': 6}]
    canon = walk('up', ('y', 36), ('x', 66)) + furnace + [
        MV(GATE_ROMAN, ['wait 6', 'down', 'turn_down']),                    # down off the step, until you're nose to nose
        {'wait': 6},
        P('ROMAN', 'serious', "Look who finally crawled out of Antumbra's fog. Thought Ysolde's ghosts might've slowed you down."),
        MV(GATE_ROMAN, ['turn_up']),
        N('Roman', "Magnus let Dr. Solis bolt Orin's Crucible core straight onto Cogsworth's Iron Plate inside."),
        MV(GATE_ROMAN, ['turn_down']),
        P('ROMAN', 'smug', "Don't look shocked—Magnus doesn't love Crownhaven. He just loves furnaces that don't starve for a century."),
        P('ROMAN', 'neutral', "And Director Orin just invited me up to the Drafting Vault with a shiny brass chair and a neat pitch."),
        P('ROMAN', 'serious', "Before I walk in there and give him my answer, I want one honest metric—not Tessa's notes or Reid's guilt."),
        N('Roman', "Show me what you're actually fighting for, \\PN. No speeches. Full six-on-six right here on the iron!"),
        IF('setBattleRule("field", :FACTORY); setBattleRule("canLose"); TrainerBattle.start(:RIVAL_ROMAN, "Roman", 3)',
           [S('pfm_set(:rb_ch15_beat_roman)'),
            P('ROMAN', 'deadpan', "...Huh. Not a single wasted turn. Fine—you actually mean every word of it."),
            P('ROMAN', 'smug', "Wait outside the gate, \\PN. I've got an appointment upstairs to ruin.")],
           [P('ROMAN', 'smug', "All conviction, half a tempo too slow. That's what I thought—stay behind the barricades.")]),
        S('pf_choose(:ch15_roman_deal, (Prismfall::Tallies.roman_clean? && pfm?(:rb_ch15_beat_roman)) ? :clean : :backs_orin)'),
        S('$player.heal_party'),
        MV(GATE_ROMAN, ['through_on', 'up', 'right', 'turn_up', 'wait 4']), SE('Door enter'), MV(GATE_ROMAN, ['up', {'opacity': 0}]),
    ] + BLACK + [
        S('pfm_card(:PF_RB_ROMAN_CARD, "SIDE STORY — STRADE WORKS FOUNDRY", "ROMAN")'),
        S('pf_interlude_start(9)'),
        SETV(1),
        {'transfer': {'map': 405, 'x': 12, 'y': 16, 'dir': 'up'}},
    ] + FADEIN
    ruin = walk('up', ('y', 36), ('x', 66)) + [
        # Hollis comes out of the Works, Roman comes down off the step, and they stop at the same time
        SE('Door exit'), MV(GATE_HOLLIS, COME + ['down', 'turn_down'], wait=False), MV(GATE_ROMAN, ['wait 6', 'down', 'turn_down']),
        SE('Anim/metal'), {'wait': 8},
        P('HOLLIS', 'angry', "Cogsworth is sealed against you, \\PN. You aren't tearing another Plate out of Velmora!"),
        MV(GATE_ROMAN, ['turn_right']),
        P('ROMAN', 'angry', "Never thought I'd share a barricade with a Mandate brass-hat..."),
        MV(GATE_ROMAN, ['turn_down']),
        P('ROMAN', 'deadpan', "Congratulations, \\PN. You actually managed to make Hollis the reasonable option!"),
        IF('setBattleRule("field", :FACTORY); TrainerBattle.start(:COMMANDER_HOLLIS, "Hollis", 2, :RIVAL_ROMAN, "Roman", 4)', [
            P('HOLLIS', 'angry', "Tch—barricade's breached! Alert the Foundry Floor!"),
            # they go sideways, the iron goes over, and you walk in between them
            SE('Anim/Crash'), SHAKE(5, 9, 16),
            MV(GATE_ROMAN, ['dir_fix_on', 'left', 'dir_fix_off'], wait=False), MV(GATE_HOLLIS, ['dir_fix_on', 'right', 'dir_fix_off'], wait=False),
            MV('RB Barricade 2', ['turn_up'], wait=False), MV('RB Barricade 3', ['turn_up']), {'wait': 10},
            MV('player', ['through_on', 'up', 'up', 'right', 'turn_up'], wait=False),
            MV(GATE_ROMAN, ['wait 8', 'turn_right'], wait=False), MV(GATE_HOLLIS, ['wait 8', 'turn_left']),
            SE('Door enter'), MV('player', ['up', 'through_off']),
        ] + BLACK + [SETV(2), {'transfer': {'map': 403, 'x': 22, 'y': 31, 'dir': 'up'}}] + FADEIN),
    ]
    scene = [IF('$game_variables[164] == 0', [IF(RUIN, ruin, canon)])]
    t = strips('RB Strade Works gate', [(x, 36) for x in (64, 65, 66, 67)], CH15, scene)
    for e in t:
        e['pages'].append(page([], cond=AT(1), through=True))
    # Before you get to him somebody else has: Mila, about Frostwick's coal (PF-79, SCRIPTBOOK 4.5; the words are Gemini's). It starts one step outside
    # the squares his own scene starts on, from whichever side you come. WORKS has the squares.
    MIL = 'RB Mila (Strade gate)'
    coal = [IF('$game_variables[164] == 0 && !%s && !pfm?(:rb_ch15_mila_coal)' % RUIN, [
        S('pfm_set(:rb_ch15_mila_coal)'), S('pbTurnTowardEvent($game_player, pfm_event("%s"))' % MIL),
        SE('Player jump'), MV(MIL, [{'jump': [0, 0]}]),
        P('MILA', 'angry', "Three coal barges rerouted off Frostwick's winter line straight into Strade Works!"),
        P('ROMAN', 'deadpan', "Magnus runs ten thousand looms on coal tonnage, Mila. Not on Frostwick's complaints."),
        SE('Anim/metal'), MV(MIL, [{'jump': [0, 0]}]),
        P('MILA', 'angry', "And Orin's Crucible eats the overflow! People freeze while you tally boiler margins!"),
        MV(GATE_ROMAN, ['face_player']), {'wait': 6},
        P('ROMAN', 'smug', "Save the speech for the Drafting Vault. \\PN's the one who gets to test my math."),
        MV(MIL, ['face_player']), {'wait': 6},
        P('MILA', 'serious', "Watch him up there, \\PN. He looks two steps away from taking Orin's brass chair."),
        P('MILA', 'neutral', "I'm taking the lift down to Underveil to warn Nadir's docks before the grid spikes!"),
        MV(MIL, ['through_on', {'speed': 4}, 'right', 'down 3', 'right', 'down 2', {'opacity': 0}]), MV(GATE_ROMAN, ['turn_down']),
        S('$game_map.need_refresh = true'),
    ])]
    row = strips('RB Strade Works forecourt', WORKS['trigger'], CH15, coal)
    for e in row: e['pages'].append(page([], cond=AT(1), through=True))
    row.append(prop(MIL[3:], WORKS['mila'], CH15, AT(1), 'MILA', 'up', only=NOT_RUIN + ' && !map_flag(:rb_ch15_mila_coal)'))
    irons = [ev('RB Barricade %d' % (i + 1), at, page([]), page([], 'pf_barricade_grille', 'left' if i % 2 else 'down', cond=CH15, step=bool(i % 2)),
                page(HIDE, cond=AT(1))) for i, at in enumerate(GRILLES)]
    return [
        ev(GATE_ROMAN, (66, 34), page([]), page(scene, 'ROMAN', 'down', cond=CH15), page(HIDE, cond=AT(1))),
        prop('Hollis (Strade gate)', (67, 34), CH15, AT(1), 'HOLLIS', opacity=0),
    ] + irons + t + row


# ---- 405: Strade Works - Drafting Vault — Roman POV (Scene 15.2) ----------------------------------------------------
VAULT_ORIN, VAULT_MAGNUS = 'RB Orin (Vault)', 'RB Magnus (Vault)'
SHEET, FOLDER, PAGE4 = 'RB Dust sheet', 'RB Crucible folder', 'RB Page four'
T_SHEET, T_FOLDER, T_PAGES = 24181, 26022, 26021       # PF Rejuv: a dust sheet over something; a black steel-clipped folder; papers, one of them red


def leaf(x, y, zoom=200, red=False):
    """one page of Solis's annex: a close-up of the machine, filling the screen. Page four is the one in red ink"""
    pic = '$game_screen.pictures[Prismfall::StageTableau::PIC_ID]'
    return [SE('GUI summary change page'),
            S('%s.show("pf_c16_blueprint", 0, %d, %d, %d, %d, 255, 0) if pbResolveBitmap("Graphics/Pictures/pf_c16_blueprint")' % (pic, x, y, zoom, zoom))
            ] + ([S('%s.start_tone_change(Tone.new(120, -60, -90, 0), 0)' % pic)] if red else [])


def drafting_vault():
    clean = [
        {'wait': 40},                                                       # one silent beat
        SE('Anim/Knock'), MV(PAGE4, [{'opacity': 0}]), {'wait': 10},
        P('ROMAN', 'deadpan', "...Pass."),
        P('ORIN', 'shocked', "Excuse me?"),
        P('ROMAN', 'smug', "You heard me. If I want the Champion's chair, I'll take it on the bracket—not after you clear \\PN out of my lane."),
        P('ROMAN', 'serious', "Worse, it's sloppy math. Calling three housing blocks 'thermal margin' is damn hackwork."),
        # the folder goes down the table, past Orin, and stops at the end where Magnus is
        MV('player', ['turn_right']), SE('Strength push'),
        MV(PAGE4, [{'speed': 5}, 'right', 'right', 'right'], wait=False), MV(FOLDER, [{'speed': 5}, 'right', 'right', 'right']),
        P('ROMAN', 'serious', "Read page four, Magnus. Your shiny new partner wired your own city to fry."),
        MV(VAULT_MAGNUS, ['up', 'left', 'left', 'left', 'turn_up']), {'wait': 6},
        SE('GUI pokedex open'), MV(PAGE4, [{'opacity': 255}]), {'wait': 36},                                                # he reads it
        P('MAGNUS', 'angry', "...Well, well. Dr. Solis swore up and down she only touched the main busbar."),
        MV(VAULT_MAGNUS, ['turn_left']),
        P('MAGNUS', 'deadpan', "Never trust a shiny theorist with a soldering iron. You call this 'stabilizing' my wards, Director?"),
        MV(VAULT_ORIN, ['turn_right']),
        P('ORIN', 'neutral', "Careful, Warden. Strade Works already signed the Mandate charter."),
        P('MAGNUS', 'smug', "And *my* hands poured every conduit under this floor, Director. I know these relays blindfolded."),
        N('Magnus', "Good luck guessing which secondary breaker I 'accidentally' cross-wire when the real test comes."),
        P('MAGNUS', 'serious', "Thank you, boy. Keep walking straight—you've got sharper eyes than half my foremen."),
        # he goes back the way he came, and the dark has him before he gets to the door
        MV(VAULT_ORIN, ['turn_up', 'up', 'up', {'opacity': 190}, 'up', {'opacity': 110}, 'up', {'opacity': 40}, 'up', {'opacity': 0}]), SE('Door slide'), {'wait': 10},
    ]
    backs = [
        {'wait': 30},
        # he shuts it so slowly you can hear the paper
        SOFT('GUI pokedex open', 45, 70), MV(PAGE4, GONE), {'wait': 10}, SOFT('GUI storage put down', 60, 70), {'wait': 12},
        IF('Prismfall::Tallies.roman_clean?', [P('ROMAN', 'serious', "I watched \\PN play it straight all year, and lose to me anyway. Clean hands don't finish anything.")],
           [P('ROMAN', 'serious', "I watched \\PN bend the rules on that bridge the second it got personal. Everyone preaches clean hands till it hurts.")]),
        P('ROMAN', 'deadpan', "If nobody else on this circuit has the spine to finish the job, fine. Evacuate those blocks—and I'll take the seat."),
        SOFT('Strength push', 45, 80), {'wait': 6}, MV(FOLDER, ['up', {'opacity': 0}]), SOFT('GUI storage pick up', 70), {'wait': 8},       # and gives it back
        P('ORIN', 'happy', "A refreshing lack of theatrics. Commander Hollis will keep the Foundry Floor clear of interruptions."),
        P('MAGNUS', 'serious', "...Hmph. Don't mistake my silence for applause, Director. Just keep my turbines standing."),
        MV(VAULT_MAGNUS, ['turn_right']), {'wait': 16},                     # and he turns his back on the pair of them
    ]
    scene = [IF('$game_variables[164] == 1 && pf_interlude?(9)', FADEIN + walk('up', ('x', 12)) + [
        # Roman pulls the sheet off the table, opens what's under it, and turns the pages
        SE('Anim/Wrap'), PUT(FOLDER, 13, 9), MV(FOLDER, [{'opacity': 255}], wait=False),
        MV(SHEET, [{'speed': 4}, 'right', {'opacity': 170}, 'right', {'opacity': 70}, 'right', {'opacity': 0}]), {'wait': 12},
        SE('GUI pokedex open'), S('Prismfall::StageTableau.show("pf_c16_blueprint", 1.0)'),
        *leaf(-512, -60), {'wait': 13}, *leaf(-60, -150), {'wait': 13},
        *leaf(-690, -768, zoom=300, red=True), SOFT('Anim/Stare', 70, 70), {'wait': 22},      # the box with the arrow, clear of the text
        P('ROMAN', 'shocked', "...Hold on. Page four isn't a load-balancer at all!"),
        N('Roman', "This secondary bypass vents lethal thermal overload straight into Cogsworth's lower foundry wards!"),
        PUT(PAGE4, 13, 9), MV(PAGE4, [{'opacity': 255}]), S('Prismfall::StageTableau.hide'),
        MV(VAULT_MAGNUS, ['wait 4', 'turn_left']), {'wait': 12},             # that was about his wards, and he isn't deaf
        # somebody is walking up there, in no hurry, and then the dark at the far door is Orin
        *STEPS(2, 8), MV(VAULT_ORIN, [{'opacity': 50}, 'down', {'opacity': 110}, 'down', {'opacity': 180}, 'down', {'opacity': 255}, 'down', 'down', 'right', 'turn_down'], wait=False),
        *STEPS(5, 5), {'waitmove': True}, {'wait': 6},
        P('ORIN', 'neutral', "Acceptable thermal margin, Roman. The lower blocks clear in twenty minutes."),
        N('Director Orin', "Once the Bound Jewel locks, no Velmoran furnace will ever starve through winter again."),
        P('ORIN', 'serious', "Harlan failed the test in Lucent because he mistook sentiment for stewardship. Velmora needs spine, not apologies."),
        P('ORIN', 'happy', "You have clarity and zero illusions. Stand with the Mandate, and the Champion's seat is yours before the Equinox."),
        IF('pf_chose?(:ch15_roman_deal, :clean)', clean, backs),
    ] + BLACK + [
        S('pf_interlude_end'),
        SETV(2),
        {'transfer': {'map': 403, 'x': 22, 'y': 31, 'dir': 'up'}},
    ] + FADEIN)]
    t = strips('RB Drafting table', [(x, 10) for x in (11, 12, 13)], INTER9, scene)
    for e in t:
        e['pages'].append(page([], cond=AT(2), through=True))
    return [
        prop('Orin (Vault)', (12, 3), INTER9, AT(2), 'ORIN', opacity=0),    # he isn't there until he walks in, so only the table starts it
        ev(VAULT_MAGNUS, (19, 11), page([]),                                # at his gauges, with his back to the room
           # "your friend's last match" was the one against Roman himself, in the street outside, an hour ago (PF-77 section 8; Gemini's words)
           page([IF('!pfm?(:rb_ch15_rail)', [
               S('pfm_set(:rb_ch15_rail)'), MV('self', ['face_player']), {'wait': 6},
               P('MAGNUS', 'angry', "Four millimeters! Your friend's last match put a four-millimeter bow in my walkway rail!"),
               P('ROMAN', 'deadpan', "Send the invoice to Orin, Warden. Consider it a durability test."),
               {'wait': 6}, MV('self', ['turn_right']),
           ], [P('MAGNUS', 'serious', "Touch my calipers without asking, boy, and I'll weld your boots down. These are my relays—speak plainly.")])],
                'MAGNUS', 'right', cond=INTER9),
           page(HIDE, cond=AT(2))),
        # all three on the table at (13,9), a little to the right, where Roman's head isn't in the way: the sheet, the folder under
        # it, and the papers on the folder when it's open
        prop('Dust sheet', (13, 9), INTER9, AT(2), tile=T_SHEET),
        prop('Crucible folder', (12, 9), INTER9, AT(2), tile=T_FOLDER, opacity=0),
        prop('Page four', (14, 9), INTER9, AT(2), tile=T_PAGES, opacity=0),
    ] + t


# ---- 403: Strade Works - Foundry Floor — the tag battle & Zekrom Awakens (Scene 15.3) -------------------------------
FLOOR_HOLLIS, FLOOR_MAGNUS, FLOOR_SHUTTER = 'RB Hollis (Foundry)', 'RB Magnus (Foundry)', 'RB Shutter (Foundry)'
SOLIS, CATWALK, GIRDER, ZEK = 'RB Solis (Foundry)', 'RB Roman (Catwalk)', 'RB Magnus (girder)', 'RB Zekrom (Foundry)'
PLATE, PYLONS = 'RB Iron Plate', ('RB Crucible pylon W', 'RB Crucible pylon E')
ARCS = [((18, 20), 25966), ((19, 20), 25967), ((25, 19), 25968), ((26, 19), 25969), ((21, 19), 25968), ((22, 19), 25969)]     # two tiles to a bolt
GLASS = [((20, 21), 25824), ((24, 20), 25825), ((21, 24), 25826), ((25, 23), 25824), ((19, 23), 25825)]                       # where each piece comes down


def arcs(*which):
    """bolts across the rafters: these on, a flash of cobalt, and off again"""
    names = ['RB Arc %d' % (2 * w + k) for w in which for k in (1, 2)]
    return ([MV(n, [{'opacity': 255}], wait=False) for n in names] + [SE('Anim/Thunder3'), FLASH(90, 160, 255, 150, 7), SHAKE(4, 10, 9), {'wait': 5}]
            + [MV(n, [{'opacity': 0}], wait=False) for n in names] + [{'wait': 3}])


def foundry_floor():
    tag_needed = 'pf_chose?(:ch15_roman_deal, :backs_orin) && !Prismfall::Tallies.ruin? && !pfm?(:rb_ch15_tag_done)'
    tag = walk('up', ('x', 22)) + STEPS(2, 4) + [
        # they come down the rails, one each side, and a shutter drops across the carpet between them
        MV(FLOOR_HOLLIS, [{'opacity': 255}, 'down', 'down', 'down', 'down', 'right', 'turn_down'], wait=False),
        MV(FLOOR_MAGNUS, [{'opacity': 255}, 'down', 'down', 'down', 'down', 'left', 'turn_down']),
        SE('Anim/metal'), SHAKE(3, 10, 8), MV(FLOOR_SHUTTER, [{'opacity': 255}]), {'wait': 10},
        P('HOLLIS', 'serious', "Orders from the Director, \\PN. The Foundry Floor is sealed until Solis completes the Crucible test-fire."),
        P('MAGNUS', 'serious', "Roman made his call, kid, and my foundries keep ten thousand Cogsworth families fed."),
        P('MAGNUS', 'angry', "I won't let some touring challenger wreck my grid on a hunch. Step off my steel!"),
        MV(FLOOR_HOLLIS, ['turn_right'], wait=False), MV(FLOOR_MAGNUS, ['turn_left']),
        P('HOLLIS', 'deadpan', "Still sure you want the front tile, Warden? My boots are cheaper."),
        P('MAGNUS', 'deadpan', "You've got two kids and a pension, Hollis. I've got cold steel."),
        P('HOLLIS', 'neutral', "Tell my wife I was polite about it."),
        MV(FLOOR_HOLLIS, ['turn_down'], wait=False), MV(FLOOR_MAGNUS, ['turn_down']),
        P('MAGNUS', 'serious', "I'll tell her you ducked late. Step up, \\PN."),
        IF('setBattleRule("field", :FACTORY); TrainerBattle.start(:COMMANDER_HOLLIS, "Hollis", 2, :LEADER_MAGNUS, "Magnus", 50)', [
            S('pfm_set(:rb_ch15_tag_done)'),
            SE('Anim/Crash'), SHAKE(4, 9, 12), MV(FLOOR_SHUTTER, ['turn_up', 'wait 8']),
            MV(FLOOR_HOLLIS, ['turn_left', 'left', 'up', 'left', 'left', 'left', 'left', 'left', 'left', 'left', {'opacity': 0}], wait=False),
            {'wait': 8},
            P('MAGNUS', 'deadpan', "...Hmph. Built like an anvil, aren't you? Fine—go see what Solis actually bolted under my roof."),
            MV(FLOOR_SHUTTER, GONE, wait=False),
            MV(FLOOR_MAGNUS, ['right', 'up', 'right', 'right', 'right', 'right', 'right', 'right', {'opacity': 0}], wait=False), {'wait': 10},
        ]),
    ]
    shards = [MV('RB Skylight glass %d' % (i + 1), [{'speed': 6}, {'opacity': 255}] + ['down'] * 8, wait=False) for i in range(len(GLASS))]
    zekrom = [
        IF(RUIN, walk('up', ('x', 22), ('y', 23)) + [
            # you get your fingers under it, and pull
            SE('Mining iron'), SHAKE(2, 10, 6), MV(PLATE, [{'jump': [0, 0]}]), {'wait': 6},
            SE('Mining iron'), SHAKE(3, 10, 8), MV(PLATE, [{'jump': [0, 0]}]), {'wait': 4},
            # and somebody is up on the gantry, watching you do it
            MV(CATWALK, COME + ['left', 'left', 'down', 'turn_down'], wait=False), S('pbScrollMapTo(20, 13, 5)'), {'waitmove': True}, {'wait': 10},
            P('ROMAN', 'serious', "...Look at what you turned into. Not a Champion—just a louder Orin."),
            P('ROMAN', 'angry', "Fine. I'm done waiting on miracles. Tell Reid and the others I'm meeting them in Underveil."),
            MV(CATWALK, ['turn_up', 'up', 'right', 'right', 'up'] + GONE), SE('Door exit'),
            S('pbScrollMapTo(22, 23, 5)'), {'wait': 4},
            SE('Mining iron'), MV(PLATE, [{'jump': [0, 0]}]),
        ], walk('up', ('x', 22), ('y', 25)) + [
            S('pbScrollMapTo(22, 23, 4)'), {'wait': 6},
            SE('Switch'), MV(SOLIS, ['turn_down', 'wait 6', 'turn_left']), {'wait': 6},      # she sees you, and throws the switch anyway
        ]),
        SE('Thunder1'), {'wait': 12},
        # the coils take, and keep taking: bolts go across the rafters, and the Plate comes away from the frame
        *[MV(p, ['turn_left', 'step_anime_on'], wait=False) for p in PYLONS], *arcs(0), *arcs(1), MV(PLATE, ['turn_left'], wait=False), *arcs(2, 0),
        SE('Anim/metal'), IF(RUIN, [MV(PLATE, [{'jump': [0, 0]}])], [MV(PLATE, ['dir_fix_on', {'jump': [0, 1]}, 'dir_fix_off'])]), *arcs(1),
        # something with wings goes over the skylight. Then there isn't a skylight
        S('pfm_shadow_pass(30, 110) rescue nil'),
        SE('Glass Shatter Burst'), SE('Anim/Ice8'), FLASH(235, 245, 255, 255, 12), *shards,
        MV(ZEK, [{'speed': 6}, {'opacity': 255}] + ['down'] * 7), SE('Mining collapse'), SHAKE(8, 9, 26), FLASH(90, 160, 255, 190, 12), {'wait': 6},
        SE('Cries/ZEKROM'), S('Prismfall::StageTableau.show("pf_stage_ch15_zekrom", 2.6)'),
        MV(ZEK, ['step_anime_on'], wait=False),
        S('Prismfall::StageTableau.hide'),
        IF('!' + RUIN, [
            MV(SOLIS, ['dir_fix_on', 'right', 'right', 'dir_fix_off', 'turn_left']),
            P('SOLIS', 'shocked', "Magnificent—no, the voltage spike is off the chart! The Iron Plate core is resonating with the Dragon of Ideals!"),
            *arcs(0),
            P('SOLIS', 'panic', "Someone ground that arc before it melts the entire Crucible housing—NOW!"),
        ]),
        IF('Prismfall::Bosses.wild_battle(:ZEKROM_ENGINE)', [
            # it looks at you, and goes out the way it came in
            {'wait': 10}, SE('Cries/ZEKROM'), MV(ZEK, ['turn_down', 'wait 20', {'jump': [0, 0]}, 'turn_up']),
            SE('Anim/Thunder9'), FLASH(235, 245, 255, 255, 14), SHAKE(8, 9, 30), MV(ZEK, [{'speed': 6}] + ['up'] * 9 + [{'opacity': 0}]),
            *[MV(p, ['step_anime_off', {'graphic': ['pf_concordance_pylon', 0, 8, 2]}], wait=False) for p in PYLONS], {'wait': 24},
            FLASH(90, 160, 255, 110, 10), SOFT('Anim/Thunder1', 45, 70), {'wait': 20},        # lightning, a long way up
            IF(RUIN, [
                # it's still white hot. You take it anyway
                SE('Mining iron'), SHAKE(3, 10, 8), MV(PLATE, [{'jump': [0, 0]}]), MV('player', ['turn_down']), {'wait': 24},
                SOFT('Anim/Fire1', 60), MV(PLATE, ['dir_fix_on', 'down', {'opacity': 0}]), SE('GUI storage put down'), {'wait': 14},
            ], [
                {'tone': [16, 26, 44, 44, 12]}, SE('Anim/Steam'), {'wait': 14},
                MV(PLATE, ['turn_down'], wait=False), MV(SOLIS, [{'speed': 4}, 'down', 'left', 'left', 'left']),
                SE('Door close'), MV(PLATE, [{'opacity': 0}]), {'wait': 6},
                P('SOLIS', 'happy', "Still warm! Oh, that's lovely. Hold the lift! HOLD the lift!"),
                MV(SOLIS, [{'speed': 5}] + ['right'] * 9 + [{'opacity': 0}]), SE('Door slide'), {'wait': 8}, SE('Elevator end'),
                {'tone': [0, 0, 0, 0, 30]}, {'wait': 16},
                MV(GIRDER, [{'opacity': 255}, 'left', 'left', 'left', 'left', 'wait 6', 'turn_up', 'wait 16', 'turn_left']), MV('player', ['turn_right']),
                P('MAGNUS', 'deadpan', "Eleven tons of glass. I hung that skylight myself."),
                P('MAGNUS', 'serious', "Gym's open, when you've got your breath. I want to hit something."),
            ]),
        ] + BLACK + [S('pbScrollMapToPlayer(0)'), SETV(3)] + FADEIN),
    ]
    scene = [IF('$game_variables[164] == 2', [IF(tag_needed, tag), IF('!(' + tag_needed + ')', zekrom)])]
    # 4 to 7 close the gap beside the carpet: the Crucible stands on the floor now, and you don't get to it without this
    t = strips('RB Foundry floor', [(x, 29) for x in (21, 22, 23, 20, 24, 25, 26)], AT(2), scene)
    for e in t:
        e['pages'].append(page([], cond=AT(3), through=True))
    here = lambda name, at, sprite, d='down', **kw: prop(name[3:], at, AT(2), AT(3), sprite, d, **kw)
    return [
        here(FLOOR_HOLLIS, (20, 23), 'HOLLIS', opacity=0), here(FLOOR_MAGNUS, (24, 23), 'MAGNUS', opacity=0),
        here(FLOOR_SHUTTER, (22, 27), 'pf_barricade_grille', opacity=0),
        here(PYLONS[0], (21, 22), 'pf_concordance_pylon'), here(PYLONS[1], (23, 22), 'pf_concordance_pylon'), here(PLATE, (22, 22), 'pf_mirror_plate'),
        here(SOLIS, (24, 22), 'SOLIS', 'left', only=NOT_RUIN), here(CATWALK, (21, 9), 'ROMAN', opacity=0), here(GIRDER, (30, 25), 'MAGNUS', 'left', opacity=0),
        here(ZEK, (22, 13), 'Followers/ZEKROM', opacity=0),
    ] + [here('RB Arc %d' % (i + 1), at, '', tile=tile, opacity=0) for i, (at, tile) in enumerate(ARCS)] + [
        here('RB Skylight glass %d' % (i + 1), (x, y - 8), '', tile=tile, opacity=0) for i, ((x, y), tile) in enumerate(GLASS)] + t


def main():
    SL.patch('400_cogsworth.yaml', 400, cogsworth(), tag=TAG)
    SL.patch('405_strade_works_drafting_vault.yaml', 405, drafting_vault(), tag=TAG)
    SL.patch('403_strade_works_foundry.yaml', 403, foundry_floor(), tag=TAG)
    print('story_reboot_ch15: 400, 405, 403 patched cleanly')


if __name__ == '__main__':
    main()
