"""Story reboot, Chapter 18 "Fire Meets Flood": story/67_REBOOT_SCRIPT_CH18.md on the maps (+ the Ruin divergence,
story/70_REBOOT_SCRIPT_RUIN_FINALE.md "Chapters 17-18").

Every event here is named "RB ..." and only exists on a save with S195 REBOOT_ACT1 on (plugins/Prismfall Core/
053_StoryReboot.rb).

Steps (V167 RB_CH18_STEP, Cap 90 -> 95, Sigrun Gym 18):
  0 Wyrmrest Gym 18 (474, Sigrun): badge hook in 053_StoryReboot.rb                                       -> 1
  1 Wyrmscar Depths (865): a Banner-Runner has news of the front, on the causeway (Canon, once: :rb_ch18_wyrmscar_brief), then
    the White-Flame altar: StageTableau "pf_stage_ch18_reshiram" -> Reshiram boss (:RESHIRAM_WYRMREST).
    Canon: Tessa's front card -> Interlude 10 (Tessa, Loadout 10) -> the Rimed Sands (920)                -> 2
    Ruin: Sigrun bars the altar in grim silence; Reshiram by force, the Draco Plate, straight on to the
    Pilgrim Pass                                                                     -> 4 (STORY_CHAPTER 19)
  2 Rimed Sands (920, Tessa POV, autorun): loyal / split line (Prismfall::Tallies.tessa_splits?) -> the
    Vanguard patrol (canLose) -> "Reshiram?!" -> interlude ends                                           -> 3
  3 Rimed Sands (920, the Battle of the Glass Dunes): Astrid's respect + the Bone-Carters' White Banner
    (Prismfall::Tallies.astrid_respect?) -> the live ceasefire; otherwise :ch18_front
    (:hold_line -> Ember-Marshal Kael, then Flood-Marshal Yrsa / :push_through -> Earned Game Over
    :GO_RB_WARFRONT)                                                                 -> 4
  4 the same night, by the skald's fire: what goes round the pot, and then a friend says who you've been, from three things you really
    did (:ch18_fire, Prismfall::Beliefs in Core 085). You own it or you push back (:rb_ch18_fire_defied, which Chapter 19 reads).
    The morning after, and Sigrun flies you south or doesn't                         -> STORY_CHAPTER 19. One scene from the battle on:
    there is nowhere in it to walk off, and a save that was already in Chapter 19 is never asked.
    The sand really turns to glass: the scene writes 926's glass tiles into the map as it runs, and "RB Glass (Rimed
    Sands)" writes them again on every later visit (with the White Banner, if there was a ceasefire; not on Ruin).

Staging: everybody who isn't on the map before the scene is an "RB ... " event with a blank first page and opacity 0 on the
scene's page.

    python3 -I layouts/story_reboot_ch18.py && python3 -I build.py 865 920 --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np

import storylayer as SL
import war_craft as W                      # the war maps' own glass and flood tiles
from story_reboot_ch1 import P, N, S, IF, CH, MV, SE, HIDE, BACK, page, ev, strips, NAMES
from story_reboot_ch13 import TURN, extra
from story_reboot_ch15 import NOT_RUIN
from story_reboot_ch17 import fade_to, walk_off, flash, shake, player_to

TAG = 'reboot_ch18'
STEP = 'RB_CH18_STEP'
NAMES.update({'SIGRUN': 'Sigrun', 'TESSA': 'Tessa', 'ASTRID': 'Captain Astrid', 'BRANN': 'Brann', 'HROTHGAR': 'Dominar Hrothgar',
              'MILA': 'Mila', 'ROMAN': 'Roman', 'REID': 'Reid'})
RUIN = 'Prismfall::Tallies.ruin?'


def SETV(n): return {'var': [STEP, n]}
def AT(n): return {'var': [STEP, n]}            # page condition: RB_CH18_STEP >= n
INTER10 = {'var': ['INTERLUDE_ACTIVE', 10]}
BLACK = [{'tone': [-255, -255, -255, 0, 18]}, {'wait': 18}]
FADEIN = [{'tone': [0, 0, 0, 0, 18]}, {'wait': 18}]
DONE = [SETV(4), {'var': ['STORY_CHAPTER', 19]}]


def actor(name, at, sprite, d='down', cond=None, until=None, opacity=0, **kw):
    """somebody who is only there for the scene: nobody, then `sprite` (not to be seen until the scene shows it), then nobody"""
    return ev(name, at, page([]), page([], sprite, d, cond=cond, opacity=opacity, through=True, **kw), page(HIDE, cond=until))


# ---- 865: Wyrmscar Depths — what the front looks like, and Reshiram over the Draco Plate (Scenes 18.0 and 18.1) ------
SIG, RESH, DRACO = 'RB Sigrun (White-Flame altar)', 'RB Reshiram (White-Flame altar)', 'RB Draco Plate (White-Flame altar)'
SIG_E, RUNNER = 'RB Sigrun (Causeway)', 'RB Banner-Runner (Causeway)'


def wyrmscar():
    # Scene 18.0: row 18 of the causeway, five squares wide with a drop on both sides, so nobody goes round it. The other Sigrun is seven rows
    # up, by the altar, and off the top of the screen from here.
    N_RUN = 'Ashkaar Banner-Runner'
    briefing = [IF('$game_variables[167] == 1 && !pfm?(:rb_ch18_wyrmscar_brief)', [
        S('pfm_set(:rb_ch18_wyrmscar_brief)'),
        *player_to(19, 18, 8), MV(RUNNER, ['turn_left', {'jump': [0, 0]}]),
        N(N_RUN, "Lady Sigrun! Your father's vanguard already crossed onto Ossaria's dunes!"),
        N(N_RUN, "Isenmar's flood-line is cresting the west berm. Medical sleds are pinned between them!"),
        MV(SIG_E, ['turn_right']),
        P('SIGRUN', 'angry', "Medical sleds? Tell Marshal Kael I gave zero orders to ride down evacuees!"),
        N(N_RUN, "The Dominar holds the banner himself, my lady. He says Ashkaar yields no sand to ice."),
        P('SIGRUN', 'deadpan', "Pride in a sleet storm. My father would burn the whole coast to win an argument."),
        N(N_RUN, "What answer do I carry back to the ridge?"),
        P('SIGRUN', 'neutral', "Tell Brann to keep his boots near the front rank. Help is dropping from above."),
        N(N_RUN, "From above? Lady Sigrun, the blizzard grounded every wyvern in Wyrmrest!"),
        P('SIGRUN', 'smug', "Not every wing answers to a saddle. Ride fast and stay off the center berm."),
        MV(RUNNER, ['through_on', {'speed': 5}, 'down 7', {'opacity': 0}], False), {'wait': 14}, MV(SIG_E, ['turn_down']), {'wait': 6},
        P('SIGRUN', 'neutral', "You heard him, \\PN. My father's pride is about to hand Orin's Crucible a bonfire."),
        P('SIGRUN', 'angry', "I won't watch refugees roasted for an old feud. Come up to the altar stone."),
        P('SIGRUN', 'happy', "Time to wake the one witness even Dominar Hrothgar cannot shout down."),
        MV(SIG_E, ['through_on', {'speed': 4}, 'up 5', {'opacity': 0}]), S('$game_map.need_refresh = true'),
    ])]
    said = '!map_flag(:rb_ch18_wyrmscar_brief) && ' + NOT_RUIN
    brief = [ev('RB Causeway %d' % (i + 1), (x, 18), page([]), page([{'comment': 'Condition: ' + said}] + briefing, cond=AT(1), trigger='touch', through=True),
                page([], cond=AT(2), through=True)) for i, x in enumerate((17, 18, 19, 20, 21))]
    # from Sigrun's far side (16,10) the straight way to the mark goes through her
    def to_mark(x, y): return [IF('$game_player.y == 10', [MV('player', ['right'])])] + player_to(x, y, 8)
    wakes = [                                                        # it comes down out of the fire, over the Plate
        shake(4, 9, 34), flash(255, 240, 205, 220, 16), {'tone': [80, 66, 40, 0, 14]},
        MV(RESH, ['through_on', {'opacity': 90}, 'down', {'opacity': 180}, 'down', {'opacity': 255}]), SE('Cries/RESHIRAM'), {'wait': 14},
        shake(5, 10, 40), SE('Anim/Fire5'),
        S('Prismfall::StageTableau.show("pf_stage_ch18_reshiram", 2.6)'),
    ]
    canon = to_mark(19, 13) + [
        S('pbScrollMapTo(19, 11, 3)'),
        {'tone': [40, 18, -22, 0, 24]}, SE('Anim/Saint7'), {'anim': [DRACO, 7]}, {'wait': 20},
        MV(SIG, ['down', 'right', 'turn_up']),
        P('SIGRUN', 'neutral', "Ashkaar lords swore oaths on this slab, \\PN. The White Flame strips every lie bare."),
        P('SIGRUN', 'deadpan', "Hrothgar marched onto those dunes thinking steel makes a king. Let's wake an older judge."),
        SE('Anim/HyperBeam'), {'wait': 10},
    ] + wakes + [
        P('SIGRUN', 'happy', "Truth doesn't burn to ruin! It clears the smoke. Reshiram sees eighteen honest badges!"),
        P('SIGRUN', 'angry', "Hold your ground, Challenger! Answer the White Flame with everything you brought here!"),
        S('Prismfall::StageTableau.hide'),
        IF('Prismfall::Bosses.wild_battle(:RESHIRAM_WYRMREST)', [
            {'tone': [44, 26, -8, 0, 30]}, {'wait': 30},                                                      # the fire goes gentle,
            *[MV(RESH, [{'script': 'self.y_offset = %d' % y}, 'wait 2']) for y in (5, 11, 16, 19)], {'wait': 24},      # and it bows
            *[MV(RESH, [{'script': 'self.y_offset = %d' % y}, 'wait 2']) for y in (14, 7, 0)],
            P('SIGRUN', 'happy', "Not one step back. Even my father would have dropped his lance watching that."),
            MV(SIG, ['turn_right']),
            P('SIGRUN', 'neutral', "Climb aboard, \\PN! Reshiram's wings can drop us straight onto Ossaria's war-front!"),
            MV(SIG, ['through_on', 'up', 'up', 'right', {'se': 'Player jump'}, {'jump': [1, -1]}, {'opacity': 0}], False),
            MV('player', ['through_on', 'left', 'up', 'up', 'up', {'se': 'Player jump'}, {'jump': [1, -1]}, 'through_off']), {'transparent': 0},
            {'wait': 8}, SE('Cries/RESHIRAM'), {'wait': 16},
            shake(4, 9, 16), SE('Anim/Whirlwind'), flash(255, 250, 235, 180, 12),
            MV(RESH, ['turn_up', {'speed': 4}, 'up', 'up', {'speed': 5}, 'up 8', {'opacity': 0}]), SE('Fly'),
            SETV(2),
            S('pfm_fade_out(18)'), {'transparent': 1},                                      # black until Tessa's scene lifts it (it has the snow to bring in)
            S('pfm_card(:PF_RB_TESSA_FRONT_CARD, "SIDE STORY — THE GLASS DUNES FRONT", "TESSA")'),
            S('pf_interlude_start(10)'),
            {'transfer': {'map': 920, 'x': 20, 'y': 24, 'dir': 'up'}},
        ]),
    ]
    ruin = to_mark(19, 14) + [
        S('pbScrollMapTo(19, 11, 3)'),
        MV(SIG, ['through_on', 'down', 'down', 'right 3', 'turn_down']),                                      # between you and the altar
        {'tone': [34, 10, -22, 0, 30]}, SE('Anim/Wind1'), {'wait': 26},
        P('SIGRUN', 'angry', "Sixteen stolen Plates weren't enough. Even a dragon smells when a hunter rots inside."),
        SE('Anim/HyperBeam'), flash(255, 180, 80, 230, 18), shake(6, 10, 24),
        MV(SIG, ['dir_fix_on', {'jump': [-2, 0]}, 'dir_fix_off', {'graphic': ['kneel_SIGRUN', 0, 6, 0]}]), SE('Anim/Slam'), {'wait': 10},
    ] + wakes + [
        S('Prismfall::StageTableau.hide'),
        SE('Cries/RESHIRAM'), MV(RESH, [{'speed': 5}, 'down']), flash(255, 245, 225, 210, 10), shake(6, 11, 12), {'wait': 8},
        IF('Prismfall::Bosses.wild_battle(:RESHIRAM_WYRMREST)', [
            {'tone': [-10, -16, -20, 90, 24]},                                                                # it comes apart
            *[c for op, back in ((150, 210), (90, 160), (50, 0)) for c in (SE('Anim/Fire1'), fade_to(RESH, op, back, each=3), {'wait': 3})],
            {'wait': 16},
            MV('player', ['through_on', 'left', 'up 4', 'turn_right', 'through_off']), {'wait': 8},
            SE('Rock Smash'), shake(3, 9, 8), MV(DRACO, ['through_on', 'dir_fix_on', {'jump': [0, 0]}, 'wait 4', {'jump': [-1, 0]}, {'opacity': 0}]),
            SE('Mining item get'), {'tone': [-46, -44, -34, 110, 30]}, {'wait': 30},
            MV(SIG, ['turn_right']),
            P('SIGRUN', 'sad', "My father's down on those dunes. They're burning. You aren't even going to look."),
            MV('player', ['through_on', 'down 4', 'through_off']),
            P('SIGRUN', 'neutral', "All seventeen, then. Pilgrim Pass is open. I told them to step aside so some live."),
            MV('player', ['right', 'down', 'down', 'down']),
        ] + BLACK + DONE + FADEIN),
    ]
    scene = [IF('$game_variables[167] == 1', [IF(RUIN, ruin, canon)])]
    t = strips('RB White-Flame altar', [(x, 14) for x in (15, 16, 17, 18, 19, 20)], AT(1), scene)
    for e in t:
        e['pages'].append(page([], cond=AT(2), through=True))
    return [
        ev(SIG, (16, 11), page([]), page(scene, 'SIGRUN', 'down', cond=AT(1)), page(HIDE, cond=AT(2))),
        extra(SIG_E[3:], (18, 16), 'SIGRUN', 'right', AT(1), AT(2), cond=said, hidden=False),
        extra(RUNNER[3:], (20, 16), 'trainer_ASHKAAR_EMBER_RIDER', 'left', AT(1), AT(2), cond=said, hidden=False),
    ] + brief + t + [
        actor(RESH, (19, 7), 'pfw_reshiram', 'down', cond=AT(1), until=AT(2), step=True),
        actor(DRACO, (19, 10), 'pf_g14_plate', 'left', cond=AT(1), until=AT(2), opacity=255),
    ]


# ---- 920: Rimed Sands — Tessa's POV & the Battle of the Glass Dunes (Scenes 18.2-18.3) ------------------------------
# The ground itself changes: the flood comes in over the trench wall, Reshiram's fire meets it, and what is left is glass.
# Same tiles as the Glass Dunes next door (926, layouts/war_craft.py), written into the map as the scene runs, and put
# back by "RB Glass (Rimed Sands)" every time you come here afterwards.
GLASS_ROWS = {22: (22, 26), 23: (19, 28), 24: (19, 29), 25: (19, 29), 26: (19, 29), 27: (19, 28), 28: (21, 27)}
FLOOD_ROWS = {23: -1, 24: 0, 25: 1, 26: 0, 27: -1}                         # how far each row runs ahead of the others
# Linden drew the sands again on 2026-12-30 (natural/drawn/rimed_sands_920.py) with this field left bare for the battle: rows 19 to 31, columns 19 to 38.
# The boards on the near side (column 18, rows 22 to 27) are still what the flood breaks over and what Isenmar jumps. The far side has none any more:
# Ashkaar comes down off the third ice line, forty paces east, and just walks on.


def ground():
    """[glass], [the flood, five steps], put-back for anything the flood wets and the glass doesn't cover: rows of (x, y, three layers)"""
    was = np.load(os.path.join(SL.HERE, 'data', 'raw', '920.npy'))
    P1 = W.P1
    solid = set()                                                          # anything standing on the glass: the ground under it changes, it stays
    def shape(mask, x, y): return W.NB2AUTO[W.CK.nbits(mask, x, y)]
    g = np.zeros(was.shape[1:], bool)
    for y, (x0, x1) in GLASS_ROWS.items(): g[y, x0:x1 + 1] = True
    glass = []
    for y, x in np.argwhere(g):
        n, top = shape(g, x, y), 0
        fill = P1('gd_g%d' % ((x * 3 + y * 5) % 4))
        if n == 0 and (x * 7 + y * 3) % 5 == 0: top = P1('gd_sheen%d' % ((x + y) % 2))
        if (x, y) in solid: glass.append((x, y, fill, int(was[1, y, x]), 0))
        elif n == 0: glass.append((x, y, fill, 0, top))
        else: glass.append((x, y, 336, P1('gd_floor_%02d' % n), 0))
    flood = []
    for front in (19, 20, 21, 22, 23):
        f = np.zeros_like(g)
        for y, d in FLOOD_ROWS.items(): f[y, 17:front + d + 1] = True      # it runs in from behind the wall
        cells = []
        for y, x in np.argwhere(f):
            n = shape(f, x, y)
            if x <= 18: continue
            if (x, y) not in solid: cells.append((x, y, 336, P1('gd_flood_%02d' % n), 0))
            elif n == 0: cells.append((x, y, P1('gd_flood_00'), int(was[1, y, x]), 0))      # under it once the water is all round it
        flood.append(cells)
    return glass, flood, was


def lay(cells):
    """tiles written into the map while it is on the screen: (x, y, layer 1, layer 2, layer 3)"""
    rows = ['[%d, %d, %d, %d, %d]' % tuple(int(v) for v in c) for c in cells]
    lines = [', '.join(rows[i:i + 4]) for i in range(0, len(rows), 4)]
    return S('d = $game_map.data\n[' + ',\n '.join(lines) + '].each { |x, y, a, b, c| d[x, y, 0] = a; d[x, y, 1] = b; d[x, y, 2] = c }')


def tiles(*cells):
    """single tiles: (x, y, layer, tile)"""
    return S('d = $game_map.data\n' + '; '.join('d[%d, %d, %d] = %d' % tuple(int(v) for v in c) for c in cells))


def banner(kind, x, y):
    """one of the war's banners, planted: three tiles, the pole's foot on (x, y)"""
    top, mid = {'ashkaar': (23006, 23007), 'isenmar': (23009, 23010), 'bone': (23011, 23012)}[kind]
    return [(x, y - 2, 2, top), (x, y - 1, 2, mid), (x, y, 2, 23008)]


ROWS = (23, 24, 25, 26)
ICE = [('RB Isenmar %s %d (Dunes)' % (r, y - 22), r, y) for y in ROWS for r in ('front', 'rear')]
ASH = [('RB Ashkaar %s %d (Dunes)' % (r, y - 22), r, y) for y in ROWS for r in ('front', 'rear')]
TES, SGR, KAEL, YRSA = ('RB %s (Dunes)' % n for n in ('Tessa', 'Sigrun', 'Ember-Marshal Kael', 'Flood-Marshal Yrsa'))
AST, BRA, HRO, WHITE = ('RB %s (Dunes)' % n for n in ('Astrid', 'Brann', 'Hrothgar', 'Reshiram'))
SLEDS = ['RB Sled %d (Dunes)' % i for i in (1, 2)]
FOLK = ['RB Evacuee %d (Dunes)' % i for i in (1, 2, 3)]
FIRE, SEA, SPRAY = ['RB Fire %d (Dunes)' % i for i in (1, 2, 3)], ['RB Flood %d (Dunes)' % i for i in range(1, 8)], 'RB Spray (Dunes)'
GLASS = 'RB Glass (Rimed Sands)'
ELSEWHERE = ['Skald', 'RB Kingambit']          # they're here on any other day, and they'd be standing in the shot. Both are back in the morning
# The clock in the game is the player's own. The night by the fire is dark whatever it says, and no darker if it's night already; the morning is a morning.
FIRELIGHT = S('$game_screen.start_tone_change(PBDayNight.isNight? ? Tone.new(18, 2, -14, 20) : Tone.new(-46, -52, -8, 30), 26)')
MORNING = S('n = PBDayNight.isNight? ? 70 : 0\n$game_screen.start_tone_change(Tone.new(n + 14, n + 2, n - 12, 0), 24)')
# Reshiram's light stays on the field while the armies are on it. After dark they'd be black on black glass otherwise.
FLAMELIGHT = S('n = PBDayNight.isNight? ? 62 : 6\n$game_screen.start_tone_change(Tone.new(n + 8, n + 4, n, 0), 40)')


# ---- the same night, by the fire (EX-17; Gemini, REVIEW 71, 74 and 93): the quiet before Crownhaven ------------------------------
# Gemini wrote it for all four of them, and no save has all four. Reid and Roman are never in one camp (Roman only turns Orin down if you
# gave Reid up on the bridge, and then Reid is walking on his own), and Tessa went her own way if you covered for him. So the same
# argument goes round whoever is there, and Mila has cooked one too many.
# Who is there is who Core 053 says is beside you (finale_partner): Reid if you covered for him or let him cross; Roman if he turned Orin down, which
# takes giving Reid up AND beating Roman in Cogsworth; and neither of them if you gave Reid up and then lost that fight, because Roman took Orin's chair
# (story_reboot_ch15.py) and isn't seen again. Until 2026-12-31 Roman sat at this fire in that story too: the Chapter 19 engineer caught it.
# It's the skald's fire, on the edge of the field: a ring of stones with a log to sit on (29,17). Until 2026-12-30 there was a brazier at (22,18).
# The ring on the map has an ember in it and the warm glow every fire has (Core 038), and that is all the fire there is: a flame to stand in it is art, and art
# is drawn, not made by a script (Reuben, 2026-12-31). When Gemini has drawn one, it's an actor on FIRE_AT, shown and hidden with the rest of CAMP.
FIRE_AT = (29, 17)
CAMP = {'MILA': ('RB Mila (Camp)', (30, 17), 'left'), 'ROMAN': ('RB Roman (Camp)', (28, 17), 'right'), 'REID': ('RB Reid (Camp)', (28, 17), 'right'), 'TESSA': ('RB Tessa (Camp)', (29, 19), 'up'),
        'BRANN': ('RB Brann (Camp)', (28, 19), 'up'), 'Followers/ROTOM_1': ('RB Rotom (Camp)', (28, 16), 'right')}       # these two only if the war stopped
CEASEFIRE = 'Prismfall::Tallies.astrid_respect?(pfm?(:sq_bone_carters_banner_done))'
WITH_ROMAN, WITH_REID, NO_TESSA = 'pf_chose?(:ch15_roman_deal, :clean)', '!pf_chose?(:ch8_reids_bridge, :turn_in)', 'Prismfall::Tallies.tessa_splits?'
MIL, ROM, REI, TESS, BRN, OVEN = (CAMP[k][0] for k in ('MILA', 'ROMAN', 'REID', 'TESSA', 'BRANN', 'Followers/ROTOM_1'))


# Who you've been, said out loud, once, before the Festival (PF-79; Gemini's REVIEW 93 and 94, and Reuben said yes to it on 2026-12-30). Three things you
# really did (Prismfall::Beliefs.say_campfire_deeds, Core 085), what a friend makes of them, a friend who doesn't agree, and it's yours to own or not.
# Owning it costs you a word from the one who doesn't agree. Pushing back costs more, and in the world (REVIEW 94, after FEEDBACK_V3 2.4): you do something
# about it there and then, whoever told you walks out of the firelight and isn't there for the rest of the night, and the one who stays doesn't agree with them.
# Chapter 19 picks each of the three up (story_reboot_ch19.py reads :rb_ch18_fire_defied with :ch18_fire).
# The words are Gemini's. The ones marked + are stand-ins, for Gemini. What the reader says depends on whether it was true: if you were close to it
# already they own up to that (Beliefs.turned?), and if you weren't they don't believe you, and nor does the ending.
PAID = '[pf_chose?(:ch9_siege, :gates), pf_chose?(:ch10_mila_split, :save_frostwick), pf_chose?(:ch12_throne, :harlan)].count(true)'      # Plates that went because you went to somebody
NO = {'people': "No. Tomorrow I put the people in front of me first.", 'sums': "No. Tomorrow somebody has to make the hard call.",
      'land': "No. Tomorrow nobody gets to own Velmora's answer."}
OUT = {MIL: ['through_on', {'speed': 4}, 'right', 'down 3', {'opacity': 0}], ROM: ['through_on', {'speed': 4}, 'left', 'down 3', {'opacity': 0}]}       # out of the light, round the fire


def mirror():
    def cuts_in(expr, text): return IF(NO_TESSA, [], [P('TESSA', expr, text)])

    # What you do about it, there and then, in the reader's mouth (REVIEW 94). `:sums`, from Roman, ends on a promise about Chapter 19,
    # which that chapter keeps.
    SKIPS_HUDDLE = ' You skip the Plaza huddle then.'              # kept: on 495 that player gets two lines and everybody walks off (story_reboot_ch19.py)
    act = {
        MIL: {'land': [SE('Anim/Fire1'), {'wait': 10}, P('MILA', 'shocked', "Did you just drop your League Challenger ribbon straight into the ash?!")],
              'sums': [SE('GUI storage pick up'), {'wait': 8}, P('MILA', 'sad', "Already grabbing Harlan's advance watch clipboard... fine. Go walk the perimeter.")],
              'people': [P('MILA', 'surprised', "Giving Sigrun's vanguard seat to the evacuee sleds? You'll hit the gate soaked and late.")]},
        ROM: {'land': [SE('Anim/Fire1'), {'wait': 10}, P('ROMAN', 'shocked', "Dropping your League ribbon into the ash? Bold. Now enter Crownhaven without it.")],
              'sums': [SE('GUI storage pick up'), {'wait': 8}, P('ROMAN', 'deadpan', "Picking up Harlan's watch clipboard before sunrise?" + SKIPS_HUDDLE)],
              'people': [P('ROMAN', 'deadpan', "Yielding the dawn vanguard seat to the evacuee sleds? You'll reach the gate half-frozen.")]},
    }
    # the reader: [you were close, and they know it] / [you weren't], and then what they say as they go
    doubts = {
        ROM: ([P('ROMAN', 'deadpan', "That's closer than it sounds, \\PN. You were halfway there already. It's in the notes.")],                    # +
              [P('ROMAN', 'deadpan', "Easy to say over a tin of stew, \\PN. Eighteen badges don't flip on one sentence.")],
              P('ROMAN', 'smug', "Prove me wrong on Crownhaven's marble tomorrow. I'm taking my bedroll off this ridge.")),
        MIL: ([P('MILA', 'neutral', "...You do mean it. I've seen you do it, too. I just didn't bring those ones up.")],                           # +
              [P('MILA', 'serious', "Easy to say over a warm bowl, \\PN. Folks judge by your boots, not midnight oaths.")],
              P('MILA', 'sad', "Mean it upstairs tomorrow. I'm walking the sled line till dawn. Keep the fire.")),
    }

    def ask(reader, me, own, stays):
        """`me`: who you've been. Own it: `own`. Push back: what you do, what the reader makes of it, the reader goes, and whoever stays (`stays`) calls after them"""
        if reader == MIL: own, stays = [IF(WITH_REID, own)], [IF(WITH_REID, stays)]                  # it's Reid who answers her, if he's here
        rest = [b for b in ('people', 'sums', 'land') if b != me]
        close, far, going = doubts[reader]
        so = P('ROMAN', 'neutral', "So that's you, is it?") if reader == ROM else P('MILA', 'neutral', "Is that who you are, \\PN?")                # +
        no = [[S('pf_choose(:ch18_fire, :%s)' % b), S('pfm_set(:rb_ch18_fire_defied)'), {'wait': 14}] + act[reader][b]
              + [{'wait': 10}, IF('Prismfall::Beliefs.turned?', close, far), going, MV(reader, OUT[reader], False), {'wait': 22}] + stays + [{'waitmove': True}, {'wait': 16}]
              for b in rest]
        return [so, CH(["That's who I've been. I'm not changing now."] + [NO[b] for b in rest], [[S('pf_choose(:ch18_fire, :%s)' % me)] + own] + no, cancel=0)]

    # -- you gave Reid up, so it's Roman, and it's Mila who won't have it
    roman_reads = {
        'people': [
            P('ROMAN', 'deadpan', "See the pattern? Somebody's bleeding on the floor, and you throw your whole plan out."),
            TURN(MIL, 'up'), P('MILA', 'happy', "Good! If Crownhaven had more folks like that, half these towns wouldn't be in tents."),
            cuts_in('neutral', "Until Orin drops two fires at once and makes you pick which friend gets left."),
            *ask(ROM, 'people', [P('MILA', 'sad', "Careful, \\PN. Sprint in front of every blow and you'll miss who falls behind you.")],
                 [P('MILA', 'sad', "I don't want it proved, Roman. I liked it the way it was.")])],                                              # +
        'sums': [
            P('ROMAN', 'smug', "Clean pattern, \\PN. You swallow the ugly bill today so tomorrow doesn't collapse."),
            TURN(MIL, 'left'), MV(MIL, [{'jump': [0, 0]}]),
            IF('pf_chose?(:ch10_mila_split, :stop_solis)', [P('MILA', 'angry', "You call that clean?! Ask the folks whose roof dropped while you worked the math!")],
               [P('MILA', 'angry', "You call that clean?! Ask whoever got handed the bill while you worked the math!")]),
            cuts_in('deadpan', "Sounds a little too tidy for my taste. Just make sure you don't sound like Orin."),
            *ask(ROM, 'sums', [P('MILA', 'angry', "Keep tallying people like firewood, \\PN, and watch who answers your knock.")],
                 [P('MILA', 'happy', "Don't you talk \\PN out of it, Roman! I've been waiting all year to hear that.")])],                         # +
        'land': [
            P('ROMAN', 'deadpan', "Notice what you keep doing? You break the cage and refuse to take the keys yourself."),
            TURN(MIL, 'up'), P('MILA', 'neutral', "Maybe nobody should sit on that chair. Maybe towns were meant to run their own stoves."),
            cuts_in('smug', "Gutsy call in a storm. Let's see if the wind plays nice once the bell rings."),
            *ask(ROM, 'land', [P('ROMAN', 'neutral', "Walking away from the helm sounds noble till winter hits and no one pulls the rope.")],
                 [P('MILA', 'angry', "Don't go proving things to Roman, \\PN. Somebody has to leave people alone.")])],                             # +
    }
    # -- everybody else has Mila tell them, with Reid across the fire if he's with you. If he isn't, the other voice is Tessa's (the lines Gemini gave her to cut in
    # with), and if she went her own way too, it's only Mila: she says it, and if you push back she goes, and you have the fire to yourself
    mila_reads = {
        'people': [
            P('MILA', 'serious', "When a door slams, \\PN, you run straight for the folks stuck inside."),
            IF(WITH_REID, [TURN(REI, 'up'),
                IF(PAID + ' == 0', [P('REID', 'deadpan', "Yeah, and some night it'll cost us a Plate. I get why, I just worry when the bill lands.")],
                   [IF(PAID + ' == 1', [P('REID', 'deadpan', "Yeah, and once it cost us a Plate. I get why, I just worry when the bill lands.")],
                       [IF(PAID + ' == 2', [P('REID', 'deadpan', "Yeah, and twice it cost us a Plate. I get why, I just worry when the bill lands.")],
                           [P('REID', 'deadpan', "Yeah, and three times it cost us a Plate. I get why, I just worry when the bill lands.")])])])]),
            cuts_in('neutral', "At least people know whose side you're on. Just don't burn yourself to ash for them."),
            *ask(MIL, 'people', [P('REID', 'sad', "Easy to say till two roofs drop at once. You can't catch everyone by yourself.")],
                 [P('REID', 'neutral', "Let it go, Mila. I'd sleep better if somebody stopped running at every fire.")])],                          # +
        'sums': [
            P('MILA', 'sad', "You keep taking the cold cut, \\PN. The larger count over the nearest face."),
            IF(WITH_REID, [TURN(REI, 'up'), P('REID', 'neutral', "Hey, somebody had to keep their head while the rest of us swung wild. I can't fault it.")]),
            cuts_in('deadpan', "Cold nerve wins brackets. Just remember who lives under the roofs you trade away."),
            *ask(MIL, 'sums', [P('REID', 'sad', "Numbers look clean on paper until it's your own block sitting in the dark.")],
                 [P('REID', 'angry', "Don't hold \\PN to it, Mila. Somebody here has to be able to count.")])],                                     # +
        'land': [
            P('MILA', 'serious', "You won't let anyone own the call, \\PN. Not Orin, and not even yourself."),
            IF(WITH_REID, [TURN(REI, 'up'), MV(REI, [{'jump': [0, 0]}]),
                           P('REID', 'angry', "Sounds great till the floor cracks! Sometimes a room needs somebody willing to grab the wheel!")]),
            cuts_in('smug', "I actually respect the nerve. Nobody in Velmora turns down a crown by accident."),
            *ask(MIL, 'land', [P('REID', 'deadpan', "Kicking every lock off is half the job. Somebody still has to patch the hinge.")],
                 [P('REID', 'happy', "Well, I'm with \\PN. Better a wrong turn than nobody at the wheel.")])],                                      # +
    }
    def by_lead(said): return IF('Prismfall::Beliefs.before_fire == :people', said['people'], [IF('Prismfall::Beliefs.before_fire == :sums', said['sums'], said['land'])])
    return [IF('Prismfall::Beliefs.before_fire', [
        {'wait': 18},
        IF(WITH_ROMAN, [
            TURN(ROM, 'up'), P('ROMAN', 'neutral', "Hold on, \\PN. Before we sleep. I've read Tessa's notes. You're in them from Saltmere on."),
            S('Prismfall::Beliefs.say_campfire_deeds(:ROMAN, :deadpan)'), {'wait': 8}, by_lead(roman_reads),
        ], [
            TURN(MIL, 'up'), P('MILA', 'serious', "Wait a second, \\PN. Sitting here, I keep thinking about how you got us this far."),
            S('Prismfall::Beliefs.say_campfire_deeds(:MILA, :neutral)'), {'wait': 8}, by_lead(mila_reads),
        ]),
        cuts_in('deadpan', "Talk's cheap by a fire. Get some sleep before Crownhaven puts you on the scales."),
    ])]


def camp():
    here = lambda n: MV(n, [{'opacity': 255}], False)
    eat = lambda who: IF(NO_TESSA, [P('MILA', 'happy', "Sit down, %s. Eat one before tomorrow ruins everyone's appetite." % who)],
                         [P('TESSA', 'neutral', "Sit down, %s. Eat one before tomorrow ruins everyone's appetite." % who)])
    salt = "...Pass the salt. Don't look at me like that, \\PN."
    with_roman = [
        IF(NO_TESSA, [P('MILA', 'smug', "Spite. Same thing keeping Roman awake over those match brackets.")],
           [P('TESSA', 'deadpan', "Spite. Same thing keeping Roman awake over those match brackets.")]),
        P('ROMAN', 'deadpan', "Someone has to read Harlan's tapes while you lot roast salted tubers."),
        eat('Roman'), MV(ROM, [{'jump': [0, 0]}]), {'wait': 16},
        P('ROMAN', 'neutral', salt), {'wait': 24},
        P('MILA', 'sad', "There's one over. I keep doing one for Reid.")]
    with_reid = [
        P('REID', 'happy', "Spite. It's got to be spite. It's in my socks and I haven't taken my boots off."),
        eat('Reid'), MV(REI, [{'jump': [0, 0]}]), {'wait': 16},
        P('REID', 'neutral', salt), {'wait': 24},
        IF(NO_TESSA, [P('MILA', 'sad', "There's one over. I keep doing one for Tessa.")])]
    # Roman is in Orin's chair and Reid hasn't been seen since the bridge. Tessa's line is cut at its first word (the rest is about Roman and the brackets)
    on_their_own = [IF(NO_TESSA, [], [P('TESSA', 'deadpan', "Spite."), {'wait': 10}]), {'wait': 24}, P('MILA', 'sad', "There's one over. I keep doing one for Reid.")]
    bowls = "Set extra bowls by your pack too, \\PN. Let your team eat warm before tomorrow."
    return [
        S('$game_player.moveto(29, 16)'), MV('player', ['turn_down']), S('pbScrollMapToPlayer(0)'), here(MIL), IF(WITH_ROMAN, [here(ROM)], [IF(WITH_REID, [here(REI)])]), IF(NO_TESSA, [], [here(TESS)]),
        IF(CEASEFIRE, [here(BRN), here(OVEN)]), SE('Anim/Fire1'), FIRELIGHT, {'wait': 40},
        # Brann walked over with his army when both sides stopped, and he brought the canteen's oven (PF-77 section 8; Gemini's words)
        IF(CEASEFIRE, [
            P('MILA', 'deadpan', "Brann lent us his Rotom to heat the stew. It's glaring at me like I owe it coal."),
            SE('Cries/ROTOM'), MV(OVEN, [{'jump': [0, 0]}]), {'wait': 8},
            P('BRANN', 'happy', "It's the oven from the canteen! Compliment its simmer or it'll burn your carrots."), {'wait': 20},
        ]),
        P('MILA', 'neutral', "Official verdict: Ashkaar sand gets inside sealed canteens. How?"),
        IF(WITH_ROMAN, with_roman, [IF(WITH_REID, with_reid, on_their_own)]),
    ] + mirror() + [
        {'wait': 14},                                                        # and somebody has thought of yours as well (PF-78, 3.3; Gemini's words)
        IF('pfm?(:rb_ch18_fire_defied)', [IF(WITH_ROMAN, [TURN(MIL, 'up'), P('MILA', 'neutral', bowls)],    # she's still here: it was Roman who went
                                             [IF(WITH_REID, [TURN(REI, 'up'), P('REID', 'neutral', "Still set extra bowls by your pack, \\PN. Your team didn't pick that fight.")])])],
           [TURN(MIL, 'up'), P('MILA', 'happy', bowls)]),                    # nobody says it if Mila went and Reid isn't here. They eat all the same
        {'wait': 30}, S('$player.heal_party'),
    ] + BLACK + [S('Prismfall::WarmLights.put_out')] + [MV(n, [{'opacity': 0}], False) for n in (MIL, ROM, REI, TESS, BRN, OVEN)]


def dawn():
    """the morning after (18.5, PF-79): Sigrun, and whoever stayed to say goodbye. It's still black when it starts, and you're at the glass"""
    there = [{'script': 'moveto(22, 20)'}, 'turn_down', {'opacity': 255}]
    def says(mila, tessa): return IF(NO_TESSA, [P('MILA', *mila)], [P('TESSA', *tessa)])
    ahead = "We're going on ahead, \\PN! Don't make me wave these cowbells alone!"
    return [
        IF(NO_TESSA, [MV(MIL, there, False)], [MV(TESS, there, False)]), MV('RB Sigrun (Flight)', ['turn_right']),
        S('Prismfall::WarmLights.light_up'), MORNING, {'wait': 24},
        SE('Anim/Ice8'), {'wait': 20},
        P('SIGRUN', 'neutral', "Morning, \\PN. Hear that popping sound? Four acres of dune glass cooling in the frost."),
        IF(CEASEFIRE, [
            P('SIGRUN', 'happy', "My father's cooks shared kettle-broth with Astrid's outriders at sunrise. Imagine that."),
            says(('happy', "White Banner still snaps over the ridge. Feels good leaving a front quieter than we found it."),
                 ('smug', "Two armies packing up without burning a single tent. Might be the weirdest miracle yet.")),
        ], [
            P('SIGRUN', 'sad', "Both marshals pulled back past the salt flats before dawn. Every medical sled made it west."),
            says(('serious', "Bruised shins and cracked axles, sure, but every patient is breathing. That's what counts."),
                 ('deadpan', "Bruised flanks, zero dead civilians. Not pretty, \\PN, just enough to reach Crownhaven.")),
        ]),
        IF('pfm?(:rb_ch18_fire_defied)', [
            says(('neutral', "Still standing by what you swore over the pot, \\PN? Good. Crownhaven's waiting."),
                 ('neutral', "Still standing by that midnight pivot, \\PN? Save the nerve for the marble floor."))]),
        # you gave the first flight to the sleds (the fire, :people): she's been and come back, so the flight below is still hers to offer, and you are late
        IF('pfm?(:rb_ch18_fire_defied) && pf_chose?(:ch18_fire, :people)', [
            P('SIGRUN', 'neutral', "Your seat went out with the sleds at first light, \\PN. We fly last, into the sleet.")]),                     # +
        P('SIGRUN', 'neutral', "Hollis closed the Eighteen Gates for inspections. Crownhaven's Festival opens tomorrow."),
        IF(NO_TESSA, [IF('pfm?(:rb_ch18_fire_defied) && !' + WITH_ROMAN, [P('MILA', 'neutral', ahead)], [P('MILA', 'happy', ahead)])],       # she walked out on you last night
           [P('TESSA', 'happy', "I'm heading up Pilgrim Pass ahead of you. Try not to get lost in the clouds, \\PN.")]),
        IF(NO_TESSA, [MV(MIL, ['through_on', {'speed': 4}, 'up 8', {'opacity': 0}])], [MV(TESS, ['through_on', {'speed': 4}, 'up 8', {'opacity': 0}])]), {'wait': 8},
    ]


def rimed_sands():
    glass, flood, was = ground()
    ceasefire = CEASEFIRE
    fly_offer = [
        P('SIGRUN', 'neutral', "My Salamence can fly us straight south to Crownhaven's Coronation Road."),
        P('SIGRUN', 'happy', "Or we can linger here a while if you still have business on the dunes."),
        CH(['Fly with Sigrun to the Coronation Road (Crownhaven)', 'Stay on the Rimed Sands for now'],
           [BLACK + [{'transfer': {'map': 893, 'x': 52, 'y': 50, 'dir': 'up'}}] + FADEIN,
            [P('SIGRUN', 'neutral', "I'll wait by the glass ridge whenever you're ready to fly south."), {'tone': [0, 0, 0, 0, 30]}]], cancel=1),
    ]

    # -- the two armies: two ranks of four a side. Isenmar comes over its own boards (column 18), Ashkaar in off the open sand; they close, they
    # stop, they go.
    def every(host, route, last=True):
        """the same order to a whole host; `route(rank, row)`"""
        n = len(host)
        return [MV(name, ['through_on'] + route(rank, y), last and i == n - 1) for i, (name, rank, y) in enumerate(host)]
    def march_in(host, inward, wait):
        west = host is ICE
        d, over = ('right', {'jump': [2, 0]}) if west else ('left', 'left 2')
        return every(host, lambda rank, y: [{'script': 'moveto(%d, %d)' % ((14 if rank == 'front' else 13) if west else (36 if rank == 'front' else 37), y)},
                                            {'opacity': 255}, 'wait %d' % (1 + (y * 5 + (rank == 'rear') * 3) % 6), '%s %d' % (d, 3 if rank == 'front' else 4),
                                            over, '%s %d' % (d, inward + (rank == 'front'))], wait)
    def step(host, how, wait=True): return every(host, lambda rank, y: ['wait %d' % (y - 22)] + how, wait)
    def fall_back(host, n, wait=True): return every(host, lambda rank, y: ['wait %d' % (y - 22), 'dir_fix_on'] + ['backward'] * n + ['dir_fix_off'], wait)
    def go_home(host, wait=True):
        west = host is ICE
        d, over = ('left', {'jump': [-2, 0]}) if west else ('right', 'right 2')
        return every(host, lambda rank, y: ['turn_' + d, 'wait %d' % (2 + (y * 3 + (rank == 'front') * 7) % 9), '%s %d' % (d, 2 if rank == 'front' or not west else 1),
                                            over, '%s 4' % d, {'opacity': 0}], wait)

    # -- the shot: the flood comes over the wall, Reshiram answers it, and when the steam thins the sand is glass
    set_the_stage = [
        *[MV(n, [{'opacity': 0}], False) for n in ELSEWHERE],
        S('$game_screen.weather(:None, 0, 0)'),
        MV('player', [{'script': 'moveto(23, 21)'}, 'turn_down']), S('pbScrollMapTo(24, 23, 0)'),
        *[MV(n, [{'opacity': 255}], False) for n in (TES, SGR, *SLEDS, *FOLK)],
        MV(TES, [{'opacity': 255}]),
    ]
    fire_meets_flood = [
        {'tone': [-26, -18, 14, 20, 18]}, {'wait': 18},
        SE('Anim/Earth4'), shake(3, 8, 50), {'wait': 6}, SE('Anim/Water5'),
        *[c for i, cells in enumerate(flood) for c in ([lay(cells)] + ([SE('Anim/Water3')] if i == 2 else []) + [{'wait': 5}])],
        *[MV(n, ['wait %d' % (1 + i // 3), {'opacity': 235}], n == SEA[-1]) for i, n in enumerate(SEA)],
        SE('Cries/RESHIRAM'),
        MV(WHITE, ['through_on', {'script': 'moveto(36, 26)'}, {'opacity': 255}, {'speed': 5}, 'left 4', {'speed': 3}, 'left', 'left']), {'wait': 6},
        SE('Anim/HyperBeam'), flash(255, 245, 215, 190, 10), {'tone': [46, 30, 4, 0, 8]},
        *[c for n in FIRE for c in (MV(n, [{'opacity': 255}], False), {'wait': 1})], MV(SPRAY, [{'opacity': 255}], False),
        shake(6, 11, 60), SE('Anim/Explosion3'),
    ] + [c for d in ('left', 'right', 'right', 'left') for c in (                                          # neither gives way
        [MV(n, ['through_on', 'dir_fix_on', 'walk_anime_off', {'speed': 4}, d], False) for n in (*FIRE, *SEA)]
        + [MV(SPRAY, ['through_on', 'dir_fix_on', {'speed': 4}, d]), {'wait': 7}])] + [
        SE('Anim/Smokescreen'), SE('Anim/Explosion6'), {'tone': [255, 255, 255, 0, 10]}, {'wait': 12},
        lay(glass), *[MV(n, [{'opacity': 0}], False) for n in (*FIRE, *SEA)], MV(SPRAY, [{'opacity': 0}]),
        MV(WHITE, [{'graphic': ['pfw_reshiram', 0, 2, 0]}, {'script': 'moveto(29, 20)'}]),
        S('$game_map.fog_opacity = 190'), {'wait': 8},
        SE('Anim/Ice2'), {'tone': [30, 40, 36, 0, 30]}, {'wait': 24}, SE('Anim/Ice8'),
        S('$game_map.start_fog_opacity_change(24, 90)'), FLAMELIGHT, {'wait': 24},
    ]

    # -- after: the field is empty and the glass isn't going anywhere. The night, the morning, and Sigrun where she'll be waiting
    over = BLACK + [
        lay(glass), S('$game_map.fog_opacity = 24'), SETV(4),
    ] + camp() + [
        *[MV(n, [{'opacity': 255}], False) for n in ELSEWHERE], MV('player', [{'script': 'moveto(22, 21)'}, 'turn_left']), S('pbScrollMapToPlayer(0)'),
        {'var': ['STORY_CHAPTER', 19]}, {'wait': 1},
    ] + dawn() + fly_offer

    # -- the live ceasefire: row by row, the lances go into the glass and stay there
    def grounded(y):
        i, a = (next(n for n, r, yy in host if r == 'front' and yy == y) for host in (ICE, ASH))
        i2, a2 = (next(n for n, r, yy in host if r == 'rear' and yy == y) for host in (ICE, ASH))
        stack = [tiles((26, y - 1, 2, 23268), (26, y, 1, 23269))] if y % 2 == 0 else []                     # a stack of lances for every two rows
        back = ['through_on', 'dir_fix_on', 'backward', 'dir_fix_off']
        return [
            SE('Anim/metal'), MV(a2, back + ['turn_down'], False), MV(i2, back + ['turn_down'], False), MV(a, back, False), MV(i, back),
        ] + stack + [{'wait': 5}]
    red, blue, white = banner('ashkaar', 29, 24), banner('isenmar', 19, 24), banner('bone', 24, 23)
    under = {(x, y): (a, b, c) for x, y, a, b, c in glass}
    def struck(cells): return [(x, y, z, under[(x, y)][z] if (x, y) in under else was[z, y, x]) for x, y, z, _t in cells]
    peace = [
        *march_in(ICE, 1, False), *march_in(ASH, 3, True), tiles(*red), tiles(*blue), SE('Anim/Sword1'),
        *step(ICE, ['right'], wait=False), *step(ASH, ['left']), {'wait': 16},
        # Astrid comes out between them, on her own, with a white flag
        MV(AST, ['through_on', {'opacity': 255}, 'right 3', {'jump': [2, 0]}, 'right 4', 'down', 'down', 'turn_right']), {'wait': 6},
        SE('Anim/Ice8'), shake(2, 8, 6), tiles(*white), {'wait': 6}, SE('Anim/Wind1'), {'wait': 20},
        MV(HRO, ['through_on', {'opacity': 255}, 'left 10'], False),
        MV(BRA, ['through_on', {'opacity': 255}, 'wait 6', 'left 10']), {'wait': 6},
        P('ASTRID', 'happy', "Look at the glass under your boots, Hrothgar! That's what stubborn pride bought us!"),
        P('ASTRID', 'angry', "I'm not bleeding Isenmar kids in this fucking sleet just to feed Orin's Crucible!"),
        MV(BRA, ['turn_right']),
        P('BRANN', 'angry', "Lower your lances, Ashkaar! Look up! Even the White Flame told us to drop the iron!"),
        SE('Cries/RESHIRAM'), *step(ICE, ['turn_up'], wait=False), *step(ASH, ['turn_up'], wait=False), MV(HRO, ['turn_up']), {'wait': 24},
        MV(BRA, ['turn_left']),
        P('BRANN', 'happy', "Both kingdoms march on Crownhaven's Festival, NOT on each other!"),
        *step(ICE, ['turn_right'], wait=False), *step(ASH, ['turn_left']), {'wait': 14},
        *[c for y in ROWS for c in grounded(y)], {'wait': 14},
        P('HROTHGAR', 'deadpan', "Ashkaar does not kneel to snow, Astrid. Nor to Crownhaven's clerks."),
        MV(HRO, ['turn_right', 'wait 10']),
        P('HROTHGAR', 'neutral', "I lower this banner for the White Flame, and for the trainer who didn't blink under it."),
        SE('Anim/metal'), tiles(*struck(red)), {'wait': 10}, tiles(*struck(blue)),
        MV(HRO, ['turn_left', 'left']), {'wait': 10},                                                        # and he crosses to her
        P('HROTHGAR', 'angry', "Keep your shields off my flanks, Captain. We settle accounts with Orin first."), {'wait': 6},
        P('SIGRUN', 'happy', "...My father actually lowered his banner. I didn't think I'd live to see it."),
        MV(SGR, ['turn_right']), MV('player', ['turn_left']),
        P('SIGRUN', 'happy', "You saved thousands today, \\PN. Not just by winning battles, by earning their trust!"),
        SE('Cries/RESHIRAM'), MV(WHITE, ['through_on', 'turn_up', {'speed': 4}, 'up 8', {'opacity': 0}], False),
        MV(TES, ['turn_left']), MV('player', ['turn_right']),
        P('TESSA', 'happy', "Looks like the pass to Crownhaven's open after all. Don't keep the Festival waiting."),
        S('$game_self_switches[[$game_map.map_id, %%EV[%s]%%, "A"]] = true' % GLASS),                          # the flag stays up
    ] + over

    # -- nobody stops. They come on from both sides, and the sleds are in the middle
    ash_waits = IF('pfm?(:rb_ch18_kael_done)', [MV(KAEL, [{'script': 'moveto(29, 21)'}, {'opacity': 255}])] + march_in(ASH, 1, True), march_in(ASH, 3, True))   # beaten once already
    sleds_out = [
        *[MV(n, ['through_on', 'wait %d' % (4 * i), 'up 5', {'opacity': 0}], False) for i, n in enumerate((*SLEDS, *FOLK))],
        MV(TES, ['through_on', 'wait 26', 'up 5', {'opacity': 0}]),
    ]
    war = [
        SE('Cries/RESHIRAM'), MV(WHITE, ['through_on', 'turn_up', {'speed': 4}, 'up 7', {'opacity': 0}], False),
        *march_in(ICE, 1, False), ash_waits, SE('Anim/Sword1'), {'wait': 6},
        *[c for k in range(2) for c in ([SE('Anim/Take Down')] + step(ICE, ['right'], wait=False)
                                        + [IF('pfm?(:rb_ch18_kael_done)', [], step(ASH, ['left'], wait=False)), {'wait': 14}])],
        *[MV(n, [{'jump': [0, 0]}], False) for n in FOLK], {'wait': 8},
        P('TESSA', 'angry', "Their flanks are pinching the sleds! Bolt through the center and those civilians get crushed!"),
        MV(SGR, ['turn_right']), MV('player', ['turn_left']),
        P('SIGRUN', 'neutral', "Two marshals on the ridge, \\PN. Do we dig in for the sleds, or force the center?"),
        CH(['Hold the evacuation line with Tessa and Sigrun', 'Push straight through the center line to Crownhaven'],
           [[S('pf_choose(:ch18_front, :hold_line)'),
             IF('!pfm?(:rb_ch18_kael_done)', [
                 P('SIGRUN', 'happy', "That's eighteen-badge nerve! Take Ashkaar's flank while I screen the sleds!"),
                 MV(SGR, ['through_on', 'up', 'right 2', 'turn_down'], False),
                 MV(KAEL, ['through_on', {'opacity': 255}, 'left 5', 'turn_left'], False),
                 *player_to(25, 21, 6),
                 N('Ember-Marshal Kael', "Out of the way, runner! Nobody halts Ashkaar's spearhead on glass or snow!"),
                 IF('setBattleRule("field", :GLASS_DUNES); TrainerBattle.start(:ASHKAAR_OFFICER, "Ember-Marshal Kael")', [
                     S('pfm_set(:rb_ch18_kael_done)'),
                     N('Ember-Marshal Kael', "...Tch. Hold the column! That kid just broke our whole spearhead!"),
                     SE('Anim/metal'), *fall_back(ASH, 3, False), MV(KAEL, ['through_on', 'dir_fix_on', 'backward 2', 'dir_fix_off']),
                     S('$player.heal_party'),
                 ]),
             ]),
             IF('pfm?(:rb_ch18_kael_done)', [
                 MV(YRSA, ['through_on', {'opacity': 255}, 'right 2', {'jump': [2, 0]}, 'right', 'turn_right'], False),
                 *player_to(22, 21, 4), MV('player', ['down', 'turn_left']), S('pbScrollMapTo(24, 23, 4)'),
                 N('Flood-Marshal Yrsa', "Ashkaar stalled. Clear the berm or Isenmar's shields push right over you!"),
                 IF('setBattleRule("field", :GLASS_DUNES); TrainerBattle.start(:ISENMAR_OFFICER, "Flood-Marshal Yrsa")', [
                     N('Flood-Marshal Yrsa', "...Hold shields! Let the sleds pass! Even Isenmar knows when it's outmatched."),
                     SE('Anim/metal'), *fall_back(ICE, 2), MV('player', ['turn_up']), *sleds_out, {'wait': 10},
                     # the last one is over the ridge. Nobody has anything left to say; they go home
                     MV(YRSA, ['through_on', 'turn_left', 'wait 6', 'left', {'jump': [-2, 0]}, 'left 4', {'opacity': 0}], False),
                     MV(KAEL, ['through_on', 'turn_right', 'wait 10', 'right 8', {'opacity': 0}], False),
                     *go_home(ICE, False), *go_home(ASH), {'wait': 6},
                     MV(SGR, ['through_on', 'left 2', 'turn_down']), MV('player', ['turn_up']),
                     P('SIGRUN', 'happy', "Every last sled is clear. You held a war-front on grit alone, \\PN."),
                 ] + over),
             ])],
            [S('pf_choose(:ch18_front, :push_through)'),
             MV('player', ['right', 'turn_down'], False),
             P('TESSA', 'shocked', "\\PN, NO! The evacuation berm can't hold without you!"),
             # you get through. Look back, and the two lines have met where the sleds were
             MV('player', ['through_on', {'speed': 5}, 'down 8', {'speed': 3}, 'through_off']), SE('Anim/Take Down'),
             *every(ICE, lambda rank, y: ['wait 4', {'speed': 4}, 'up', 'up', 'right', 'up'], False),
             *every(ASH, lambda rank, y: ['wait 4', {'speed': 4}, 'up', 'up', 'wait 2', 'up'], False),
             S('pbScrollMapTo(24, 21, 5)'),
             SE('Anim/Crash'), flash(255, 210, 170, 230, 10), shake(8, 12, 60), SE('Anim/Explosion3'),
             *every(ICE, lambda rank, y: ['dir_fix_on', {'speed': 5}] + ['left', 'right'] * 3, False),
             *every(ASH, lambda rank, y: ['dir_fix_on', {'speed': 5}] + ['right', 'left'] * 3, False), {'wait': 8},
             *[MV(n, [{'opacity': 0}], False) for n in (*SLEDS, *FOLK, TES, SGR)],
             flash(255, 255, 255, 220, 12), SE('Anim/Explosion6'), {'tone': [90, -30, -60, 60, 12]}, {'wait': 24},
             SE('Anim/Wind5'), *BLACK, {'wait': 16},
             S('Prismfall.game_over(:GO_RB_WARFRONT)')]], cancel=0),
    ]
    def battle_of_dunes(first):
        return [IF('$game_variables[167] == 3 && !' + RUIN, first + set_the_stage + fire_meets_flood + [IF(ceasefire, peace, war)])]

    # -- Tessa's side of it: the sleds come up the trench road, the spearhead comes over the wall
    sled = ['RB Sled %d (Evacuation)' % i for i in (1, 2, 3)]
    folk = ['RB Evacuee %d (Evacuation)' % i for i in (1, 2, 3)]
    van = ['RB Vanguard %d (Evacuation)' % i for i in (1, 2, 3)]
    sky = ['RB Sky fire %d (Evacuation)' % i for i in range(1, 9)]
    over_there = 'RB Reshiram (Evacuation)'
    def rattle(n): return [m for _ in range(n) for m in ('up', 'up', {'script': 'self.y_offset = -2'}, 'wait 1', {'script': 'self.y_offset = 0'})]
    # nothing here waits for the sleds: they are on the road whatever anybody is saying
    tessa = [IF('$game_variables[167] == 2 && pf_interlude?(10)', [
        *[MV(n, [{'opacity': 0}], False) for n in ELSEWHERE], S('$game_screen.weather(:Blizzard, 3, 0)'), SE('Anim/Wind8'),
        *[MV(n, ['through_on', {'speed': 2}] + rattle(k) + [{'opacity': 0}], False) for n, k in ((sled[0], 5), (sled[1], 7))],
        *[MV(n, ['through_on', {'speed': 2}, 'wait %d' % w, 'up %d' % k, {'opacity': 0}], False) for n, w, k in ((folk[0], 2, 10), (folk[1], 6, 13))],
        S('pfm_fade_in(18)'),
        SE('Strength push'), {'wait': 14}, player_to(23, 24, 6)[0], {'wait': 26}, SE('Strength push'),
        IF('Prismfall::Tallies.tessa_splits?',
           [P('TESSA', 'angry', "Outer resistance, lock this berm! Neither army tramples civilians on my watch!"),
            P('TESSA', 'deadpan', "Don't wait on Crownhaven's heroes to save us. We hold our own ridge right here!")],
           [P('TESSA', 'angry', "Keep those medical sleds rolling west! Drop that crate and you haul it yourself!"),
            P('TESSA', 'happy', "Hold tight! \\PN and Sigrun are coming off Wyrmrest's peak any minute now!")]),
        # the last sled is still in the trench when they come over the wall in front of it
        MV(sled[2], ['through_on', 'up 4'], False), MV(folk[2], ['through_on', 'wait 2', 'up 4', 'turn_left'], False), {'wait': 34}, SE('Anim/Crash'), MV('player', ['turn_right'], False),
        N('Rimed Sands Medic', "Rear runner cracked on the salt-crust! Two frostbite patients are still strapped in!"),
        P('TESSA', 'angry', "Lash it with a halter rope and keep pulling! Nobody gets dumped on this ridge!"),
        N('Rimed Sands Medic', "Ashkaar torches are coming over the east wall! You can't screen three soldiers alone!"),
        P('TESSA', 'smug', "Watch me. Get that sled up the trench before I dock your tea ration!"),
        *[MV(n, ['through_on', {'opacity': 255}, {'speed': 4}, 'wait %d' % w, 'left %d' % (7 + k)], False)
          for n, w, k in ((van[0], 0, 5), (van[1], 5, 4), (van[2], 8, 4))],
        {'wait': 30}, {'anim': ['player', 3]}, SE('Anim/Sword1'), {'wait': 12}, MV(folk[2], [{'speed': 4}, 'left', 'left', 'turn_right'], False), {'wait': 10},
        N('Vanguard', "Clear the berm! Ashkaar's spearhead doesn't stop for stray trainers!"),
        S('setBattleRule("field", :GLASS_DUNES); setBattleRule("canLose"); TrainerBattle.start(:ASHKAAR_SOLDIER_M, "Vanguard")'),
        SE('Anim/HyperBeam'), {'wait': 12},
        # a line of fire goes over, right across the sky, and the snow just stops
        *[c for i in reversed(range(8)) for c in (MV(sky[i], [{'script': 'moveto(%d, 20)' % (13 + 2 * i)}, {'opacity': 255}], False), {'wait': 1})],
        shake(5, 10, 40), flash(255, 245, 220, 230, 16), {'tone': [40, 30, 14, 0, 10]}, S('$game_screen.weather(:None, 0, 10)'),
        *[MV(n, ['turn_up'], False) for n in van], MV('player', ['turn_up'], False), {'wait': 18},
        *[c for i in reversed(range(8)) for c in (fade_to(sky[i], 150, 60, 0, wait=False, each=1), {'wait': 1})],
        SE('Cries/RESHIRAM'), MV(over_there, ['through_on', {'opacity': 255}, {'speed': 5}, 'left 22', {'opacity': 0}], False), {'wait': 14},
        P('TESSA', 'shocked', "...Reshiram?! Wait, \\PN actually brought the White Flame?!"),
        *[MV(n, ['through_on', {'speed': 4}, 'turn_right', {'jump': [0, 0]}, 'right %d' % (6 + k), {'opacity': 0}], False)
          for n, k in zip(van, (5, 4, 4))],
        MV(sled[2], ['through_on', {'speed': 4}, 'up 5'], False), MV(folk[2], ['through_on', {'speed': 4}, 'up 3', 'turn_down'], False),
        P('TESSA', 'happy', "Everybody down behind the ridge! Here comes the heat!"),
        MV('player', ['through_on', {'speed': 4}, 'up 3', 'turn_down', {'speed': 3}, 'through_off'], False),
    ] + BLACK + [
        S('pf_interlude_end'),
        S('$player.heal_party'),
        SETV(3),
    ] + battle_of_dunes([]))]
    # If you lost to one of the marshals you come back over the sands, and they're all still here. It was a strip of five squares under the old brazier;
    # the field is open on every side now, so it starts when you do.
    again = [ev('RB Glass Dunes front 1', (18, 24), page([]), page([{'comment': 'Condition: ' + NOT_RUIN}] + battle_of_dunes(BLACK), cond=AT(3), trigger='autorun', through=True),
                page([], cond=AT(4), through=True))]

    def host(rows, base, x, d):                                            # men and women, turn about
        return [actor(n, (x[rank], y), base + ('F' if (y + (rank == 'rear')) % 2 else 'M'), d, cond=AT(3), until=AT(4)) for n, rank, y in rows]
    a = dict(cond=AT(3), until=AT(4))
    e2 = dict(cond=AT(2), until=AT(3))
    SLEDGE = 'pf_steamline_sledge'
    return [
        ev('RB Tessa POV (Rimed Sands)', (20, 20), page([]),
           page(tessa, cond=INTER10, trigger='autorun'),
           page(HIDE, cond=AT(3))),
        ev('RB Sigrun (Flight)', (21, 21), page([]),
           page([{'comment': 'Condition: ' + NOT_RUIN}] + fly_offer, 'SIGRUN', 'down', cond={'var': ['STORY_CHAPTER', 19]})),
    ] + again + [
        *[actor(n, at, k, d, cond=AT(4), until={'var': ['STORY_CHAPTER', 20]}, step=k == 'Followers/ROTOM_1') for k, (n, at, d) in CAMP.items()],
        ev(GLASS, (14, 0), page([]),
           page([IF('!' + RUIN, [lay(glass)]), {'wait': 1200}], cond=AT(4), trigger='parallel', through=True),
           page([IF('!' + RUIN, [lay(glass), tiles(*white)]), {'wait': 1200}], cond=dict(AT(4), self='A'), trigger='parallel', through=True)),
        # Tessa's side story
        *[actor(n, at, SLEDGE, 'up', step=True, opacity=255, **e2) for n, at in zip(sled, ((26, 26), (26, 29), (26, 31)))],
        *[actor(n, at, sp, 'up', opacity=255, **e2) for n, at, sp in zip(folk, ((27, 27), (25, 30), (26, 32)), ('NPC 21', 'NPC 22', 'NPC 20'))],
        *[actor(n, at, 'trainer_ASHKAAR_SOLDIER_' + g, 'left', **e2) for n, at, g in zip(van, ((38, 24), (38, 23), (38, 25)), 'MFM')],
        *[actor(n, (15 + 2 * i, 31), 'pfw_beam_fire', 'left', **e2) for i, n in enumerate(sky)],
        actor(over_there, (35, 21), 'pfw_reshiram', 'left', step=True, **e2),
        # the Battle of the Glass Dunes
        actor(TES, (25, 20), 'TESSA', 'down', **a), actor(SGR, (22, 21), 'SIGRUN', 'down', **a),
        *[actor(n, at, SLEDGE, 'left', step=True, **a) for n, at in zip(SLEDS, ((26, 18), (23, 18)))],
        *[actor(n, at, sp, 'down', **a) for n, at, sp in zip(FOLK, ((27, 19), (22, 19), (24, 19)), ('NPC 21', 'NPC 22', 'NPC 20'))],
        *host(ICE, 'trainer_ISENMAR_SOLDIER_', {'front': 14, 'rear': 13}, 'right'),
        *host(ASH, 'trainer_ASHKAAR_SOLDIER_', {'front': 36, 'rear': 37}, 'left'),
        actor(KAEL, (33, 21), 'trainer_ASHKAAR_OFFICER', 'left', **a), actor(YRSA, (15, 22), 'trainer_ISENMAR_OFFICER', 'right', **a),
        actor(AST, (14, 22), 'ASTRID', 'right', **a), actor(HRO, (35, 24), 'HROTHGAR', 'left', **a), actor(BRA, (35, 25), 'BRANN', 'left', **a),
        actor(WHITE, (36, 27), 'pfw_reshiram', 'left', step=True, **a),
        *[actor(n, at, 'pfw_beam_fire', 'left', **a) for n, at in zip(FIRE, ((29, 25), (27, 25), (25, 25)))],
        *[actor(n, at, 'pfw_beam_sea', d, **a) for n, at, d in zip(SEA, ((19, 25), (19, 24), (19, 26), (21, 25), (21, 24), (21, 26), (23, 25)),
                                                                   ('left', 'left', 'left', 'left', 'down', 'down', 'down'))],      # facing down: the end of a jet
        actor(SPRAY, (24, 26), 'pfw_kyogre_rise', 'right', step=True, **a),
    ]


def main():
    SL.patch('865_wyrmscar_depths.yaml', 865, wyrmscar(), tag=TAG)
    SL.patch('920_rimed_sands.yaml', 920, rimed_sands(), tag=TAG)
    print('story_reboot_ch18: 865, 920 patched cleanly')


if __name__ == '__main__':
    main()
