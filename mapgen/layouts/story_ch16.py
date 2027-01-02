#!/usr/bin/env python3
"""story_ch16: Chapter 16, "Clear Air" (story/35_SCRIPT_CH16.md), on the maps that are built: Gemini's Slag Road
(batch 801 / 811), Cogsworth (layouts/cogsworth_town.py 400-403) and Gym 15 (cogsworth_gym.py 410-413), and the rooms
of layouts/story_places_ch16.py (407 the Workers' Canteen). A STORY LAYER (storylayer.py): events are upserted by
name, Gemini's events get new pages with set_pages (they keep their place), nothing else in those specs changes.
Stage helpers: mapgen/ruby/030_Cogsworth.rb.

Gemini staged these beats as one Ruby blob an event, lines merged and reworded, the canteen scene out on the street
by the canteen wall. Here they are the script's words, one box a line, and the bracketed narration is played (the
chimes, the screen's light, the crowd answering on the beat, the slate's grey footage drawn in code).

CH16_STEP (V137, design/FLAGS.md), map by map:
  801 / 811              the Slag Road: the script's route roster on Gemini's trainer posts; Heatmor
                         "Torch" at the Durant mound (pf_event_battle, the cries played)                 0
  400 Cogsworth          the Unity Rally: by itself in the main plaza, under the screen                   0 -> 1
  400                    the Citadel's gate: the step before the door sends you back until Rook has been
                         heard (the counter is one line); the gateman beside it says why
  407 Workers' Canteen   Rook, off-camera: "Off Camera", the footage, :ch16_rook; Varoom "Lugnut"        1 -> 2
  413 the Warden Arena   Magnus: Prismfall.gym_battle, the TOLERANCE BADGE, TM91                         2 -> 3
PART 2, Strade Works by night (rooms 404-406: layouts/story_places_ch16.py, first pass):
  403 the Foundry Floor  Rook's two rules inside the gate; the bulkhead opens at 3; the script's night roster    3
  404 the Casting Floor  PC + Rook (partner [LEADER_ROOK,Rook,16]) vs Marchetti + Quent, MARCHETTI_TURNED lines  3 -> 4
  405 the Drafting Vault the one blueprint, drawn (pfm_c16_blueprint), the ARBITER BLUEPRINTS, S144              4 -> 5
  406 the Engine Core    Zekrom (Bosses.wild_battle(:ZEKROM_ENGINE), :ch16_zekrom, S145)                         5 -> 6
  406                    GO_OVERTIME, built to the six pillars: the klaxon and the red lamps each beat, the
                         speaker's count, Rook's two warnings, three timed prompts (3 s, a timeout is Go) with the
                         copier's page in each, a WARNING before the third, and staying is played (the bulkhead
                         shuts, Rook on the far side, white fire) before the card. The checkpoint is after Zekrom.
  405 the ruined vault   Magnus, by himself as you come through the bulkhead; :ch16_magnus                       6 -> 7
  400 Sallow's dock      on :expose, before dawn (the arrest is at dawn: with the supply-lift, part 3)
PART 3, Operation Clear Air and Interlude IV:
  400 the plaza          Operation Clear Air, by itself once you are out of the Works: the screens (drawn:
                         pfm_c16_screen), Voss's five lines, "My mum lives down there."; S146                    7 -> 8
                         then the black, the card, the swap (pf_interlude_start(4): Wenlow, V119 4) -> 223
  223 / 220 Interlude IV Wenlow's rounds and the radio; three tasks in any order: six walking patients sent down
                         the back ladder, four Sweetrot patients covered in the Quiet Ward, Officers Grane and Tull
                         on the walk (a lost fight heals and puts you back in the Infirmary); then the doorway by
                         itself: the squad, "This is a hospital.", the cut to black, one shot (pfm_c16_shot), V119 0
  409 (363 if CORVIN_FREED) the aftermath, a cutaway                                                              8 -> 9
  400                    on :expose, Magnus taken across the plaza at dawn; the supply-lift: Rook, the cage down
                         to Midstair (830); STORY_CHAPTER 17                                                     9 -> 10
Not built: 403's step-route patrols (the foremen stand where Gemini put them); the 363 aftermath is written but
has only been walked on the 409 branch (the chain's save has Corvin in the cell).

Run after cogsworth_town.py / cogsworth_gym.py / story_places_ch16.py:
    python3 -I layouts/story_ch16.py          (or: bash ../tools/rerun_story_layers.sh)
    python3 -I build.py 400 407 413 801 811 --no-preview"""
import copy, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from story_early import P, N, S, IF, CH, MV, ITEM, SW, SELF, page, ev
import story_early as SE
import storylayer as SL
import yaml
from story_ch15 import at, walk_on, to, se, uncast, watcher, staged, quest, BACK, flag, chose, cast, fade_walk

TAG = 'ch16'
STEP = 'CH16_STEP'
SE.NAMES.update({'ROOK': 'Rook', 'MAGNUS': 'Magnus', 'MARCHETTI': 'Marchetti', 'QUENT': 'Quent', 'SALLOW': 'Sallow',
                 'WENLOW': 'Wenlow', 'CORVIN': 'Corvin'})
FILES = {400: '400_cogsworth.yaml', 407: '407_cogsworth_canteen.yaml', 413: '413_cogsworth_gym_413.yaml',
         801: '801_the_slag_mesa.yaml', 811: '811_the_smokestack_parade.yaml', 403: '403_strade_works_foundry.yaml',
         404: '404_strade_works_casting_floor.yaml', 405: '405_strade_works_drafting_vault.yaml',
         406: '406_strade_works_engine_core.yaml', 409: '409_directorate_holding_cell.yaml',
         223: '223_corvin_infirmary.yaml', 220: '220_mirefen.yaml', 363: '363_cragholm_lift_galleries.yaml'}
GYM15 = 'pfm_gym(:LEADER_MAGNUS)'


def V(n, **kw): return dict({'var': [STEP, n]}, **kw)
def CHAPTER(**kw): return dict({'var': ['STORY_CHAPTER', 16]}, **kw)
def step_is(n): return '($game_variables[@@%s] == %d)' % (STEP, n)
def names(ns): return '[%s]' % ', '.join('"%s"' % n for n in ns)
def face_player(name): return S('pfm_face("%s", :player)' % name)
def face_event(name): return S('pbTurnTowardEvent($game_player, $game_map.events.values.find { |e| e.name == "%s" })' % name)


# ============================================================================================ 400 the Unity Rally (0 -> 1)
PLAZA = (34, 30, 54, 38)                                    # the main plaza, under the giant screen (44, 29)
CROWD = [('Rally crowd 1', 'NPC 20', 40, 31), ('Rally crowd 2', 'NPC 14', 42, 31), ('Rally crowd 3', 'trainer_FOREMAN', 46, 31),
         ('Rally crowd 4', 'NPC 20', 48, 31), ('Rally crowd 5', 'NPC 19', 41, 33), ('Rally crowd 6', 'NPC 14', 47, 33),
         ('Rally crowd 7', 'trainer_ENGINEER', 38, 32)]
WORKER = 'Rally worker'
RALLY = [
    MV('player', ['turn_up']),
    # Cogsworth: three shifts, and the shift-whistles never quite stop; a clock-tower over every street, all of them
    # chiming the quarter at once
    S('pfm_c16_chimes(4)'), {'wait': 10},
    # the main plaza: a crowd under a giant screen; on the screen Aurelian Voss, in a white suit, filling the sky
    S('pfm_flash(255, 255, 255, 12, 140)'), S('pfm_tone(20, 20, 30, 0, 20)'), {'wait': 24},
    S('pfm_cast({ "%s" => ["NPC 20", $game_player.x + 3, $game_player.y, 4] })' % WORKER),   # a latecomer, next to you
    MV(WORKER, ['left', 'left', 'turn_up'], wait=False),
    N('Voss (screen)', 'Order. Light. Unity.'),
    N('Voss (screen)', 'For three hundred years the Bleed has eaten our children.'),
    N('Voss (screen)', 'Strade Works is building the machine that ends it.'),
    N('Voss (screen)', 'Every rivet you set this shift is a child who never turns to glass.'),
    N('Voss (screen)', 'Order. Light. Unity.'),
    # the crowd says it back; not loud; on time
    S('pfm_c16_together(%s)' % names([c[0] for c in CROWD] + [WORKER])),
    N('The crowd', 'Order. Light. Unity.'),
    {'wait': 20},
    N('Worker', "Don't know what we're building."),                              # next to you, quietly, to nobody
    N('Worker', 'Big, whatever it is. Round. Eighteen of something.'),
    S('pfm_tone(0, 0, 0, 0, 20)'),
    {'var': [STEP, 1]},
    MV(WORKER, ['through_on', 'right', {'opacity': 170}, 'right', {'opacity': 80}, 'right', {'opacity': 0}]),
    uncast([WORKER]),
    {'selfswitch': ['B', True]}]
GATEMAN = 'Citadel gateman'


def events_400():
    crowd = [at(ev(n, page([], sheet, 'up'), page([], cond=V(2), through=True), page([], sheet, 'up', cond=V(7)),
                   page([], cond=V(9), through=True)), x, y) for n, sheet, x, y in CROWD]
    rally = staged('Unity Rally', '%s && pfm_in?(%d, %d, %d, %d)' % ((step_is(0),) + PLAZA), RALLY, CHAPTER(), V(1), 2)
    # the gate is a step, not a wall: the square in front of the door sends you back until Rook has been heard (the
    # gateman stands beside it; nothing ever blocks the gym's way out)
    shut0 = [N('Gateman', "Gate's shut for the Director's address. Nobody clocks in over the Director. Plaza's south.")]
    shut1 = [N('Gateman', "Shift change. Mr. Strade walks the line himself at every change."),
             N('Gateman', "Go and have your soup. Canteen's west.")]
    man = at(ev(GATEMAN, page(shut0, 'trainer_FOREMAN', 'down'), page(shut1, 'trainer_FOREMAN', 'down', cond=V(1)),
                page([N('Gateman', "Mr. Strade's in. Mind the line: it moves when you move.")], 'trainer_FOREMAN', 'down', cond=V(2))), 45, 18)
    gate = at(ev('Citadel gate (shut)',
                 page([S('pfm_face("%s", :player)' % GATEMAN)] + shut0 + [BACK], trigger='touch', through=True),
                 page([S('pfm_face("%s", :player)' % GATEMAN)] + shut1 + [BACK], trigger='touch', through=True, cond=V(1)),
                 page([], cond=V(2), through=True)), 44, 18)
    sallow = staged("Sallow's dock", '(pfm?(:c16_sallow) && !pfm?(:c16_sallow_done))', SALLOW_DOCK, V(7), V(8), 4)
    clear = staged('Operation Clear Air', '(%s && (!pfm?(:c16_sallow) || pfm?(:c16_sallow_done)))' % step_is(7), CLEAR_AIR, V(7), V(8), 5)
    arrest = staged('The arrest', '(%s && %s && !pfm?(:c16_arrest))' % (step_is(9), chose('ch16_magnus', 'expose')), ARREST, V(9), V(10), 6)
    lift = staged('The supply-lift', '(%s && (!%s || pfm?(:c16_arrest)) && pfm_in?(54, 60, 62, 66))' % (step_is(9), chose('ch16_magnus', 'expose')),
                  LIFT, V(9), V(10), 7)
    return crowd + [rally, man, gate, walk_on(WORKER, 3, 0), sallow, clear, arrest, lift,
                    walk_on(ROOK_LIFT, 8, 0), walk_on(MAG_DAWN, 9, 0), walk_on('Dawn officer 1', 20, 0), walk_on('Dawn officer 2', 21, 0)]


# ============================================================================================ 407 Rook, off-camera (1 -> 2)
ROOK, MECH, LUG = 'Rook (back table)', 'Nadir mechanic', 'Varoom (Lugnut)'
LEAK = [
    S('pf_choose(:ch16_rook, :leak_now)'),
    MV(ROOK, ['turn_up', 'wait 30', 'turn_down']),                               # a long breath
    P('ROOK', 'neutral', 'Okay. Okay. Rotom — no. No Rotom.', '', ROOK),
    N('Rook', "I'll do it myself. Old-fashioned. A post on every channel I've got."),
    # he taps the slate; somewhere above Cogsworth, on every screen, the grey footage plays between the Unity Rally clips
    se('GUI sel decision', 70, 130), {'wait': 10}, S('pfm_tone(-24, -24, -24, 255, 16)'),
    S('pbSEPlay("Anim/Bell", 30, 60) rescue nil'), {'wait': 50}, S('pfm_tone(0, 0, 0, 0, 16)'), {'wait': 16},
    # his own slate buzzes forty times in a row
    S('10.times { |i| pbSEPlay("GUI sel buzzer", 50, 150); pbWait(0.07) }'), MV(ROOK, [{'jump': [0, 0]}]),
    P('ROOK', 'shocked', "That's Meridian legal. That's Meridian legal.", '', ROOK),
    N('Rook', "That's — oh, that's my contract. That's my contract being terminated."),
    N('Rook', 'By message. With an emoji.'),
    MV(ROOK, [{'jump': [0, 0]}, 'wait 6', {'jump': [0, 0]}]),                    # laughing, shaky
    P('ROOK', 'happy', "I'm fired. I'm blacklisted from the Spire.", '', ROOK),
    N('Rook', "I'm — I think I'm free? Is this what it feels like?")]
HOLD = [
    S('pf_choose(:ch16_rook, :hold)'),
    se('GUI storage put down', 60, 140),                                         # pocketing the slate
    P('ROOK', 'happy', 'The worst possible moment. Opening ceremony.', '', ROOK),
    N('Rook', 'Forty thousand people and Voss on the dais.'),
    N('Rook', "I can do that. I'm good at moments. It's the only thing I'm good at."),
    P('ROOK', 'sad', 'And I keep my keycards. All of them.', '', ROOK),
    N('Rook', 'Including the ones that open Strade Works.'),
    {'wait': 40},                                                                # a beat
    N('Rook', "Want to see what they're building?")]
ROOK_SCENE = [
    face_event(ROOK), {'wait': 10},
    # the workers' canteen: steam, noise, long tables, soup; at the back, alone, unshaven, in a borrowed work-coat:
    # Rook Calder; no drone; nobody's recording
    MV(ROOK, [{'jump': [0, 0]}]), face_player(ROOK),
    P('ROOK', 'neutral', "Hey. Hey. Don't — don't say my name.", '', ROOK),
    N('Rook', 'Sit down. Please.'),
    {'wait': 16},
    # 15_COMEDY, Ch16 "Off Camera"
    P('ROOK', 'sad', "I'm off-camera. I haven't been off-camera since I was fourteen.", '', ROOK),
    P('ROOK', 'panic', "How do people eat when nobody's watching? What's the angle?", 'sweat', ROOK),
    CH(['You just eat.'], [[]]),
    P('ROOK', 'shocked', 'That\'s it? No "first bite reaction"?', 'shock', ROOK),
    MV(ROOK, ['turn_down', 'wait 8']), se('GUI storage put down', 40, 160), {'wait': 24},   # he eats
    P('ROOK', 'neutral', '...', '', ROOK),
    P('ROOK', 'happy', "Okay, that's a nine out of ten, the crust has — I'm doing it again.", '', ROOK),
    P('ROOK', 'deadpan', 'It IS a nine, though.', '', ROOK),
    se('GUI storage put down', 60, 90), {'wait': 20},                            # pushing the bowl away
    P('ROOK', 'neutral', "I've been going to the Spire every night since the Lowlight.", '', ROOK),
    N('Rook', 'To see them. Dex. The other eleven.'),
    N('Rook', 'I just stand there. Nobody films that.'),
    P('ROOK', 'sad', "And I've been doing something else.", '', ROOK),
    N('Rook', "The Spire's security system backs up to the building I'm contracted to."),
    N('Rook', "I've got the password. They never changed it."),
    N('Rook', "I've been copying the footage."),
    # he slides a small Lattice-glass slate across the table and taps it: grey, silent footage; a Spire service
    # corridor, night; a figure in a long coat swipes a keycard at the Plate Vault door; the light goes green; the
    # figure turns, and it's Sable
    se('GUI storage put down', 60, 150), {'wait': 12}, se('GUI sel decision', 60, 140), {'wait': 8},
    S('pfm_c16_footage'),
    N('Rook', 'Sable. With a Meridian keycard. The night of the Lowlight.'),
    N('Rook', "I've had it for months."),
    N('Rook', "I was scared. I'm still scared."),
    N('Rook', "You're the only person I know who isn't scared of anything."),
    MV('player', ['wait 30']),                                                   # you are, actually; he doesn't need to know
    P('ROOK', 'neutral', 'So. Tell me what to do.', '', ROOK),
    N('Rook', 'Put it out now?'),
    N('Rook', 'Or sit on it, smile for the cameras, and wait for the worst possible moment?'),
    CH(['Leak it now.', 'Hold it for the Festival.'], [LEAK, HOLD]),
    {'var': [STEP, 2]},
    {'selfswitch': ['B', True]}]
ROOK_AGAIN = [P('ROOK', 'neutral', "The side gate, on the night shift. Do the gym first: Strade's on the day line till the whistle.", '', ROOK),
              N('Rook', "Nobody cancels the cards. Nobody ever cancels the cards.")]
LUGNUT_GIFT = [
    face_player(MECH),
    N('Mechanic', "It lives in my lunch-tin. It's outgrown the lunch-tin. You look like someone with a bigger lunch-tin."),
    S('if pf_event_gift(:CH16_LUGNUT)\n  pbSetSelfSwitch(@event_id, "A", true)\n'
      '  lug = $game_map.events.values.find { |e| e.name == "%s" }\n'
      '  pbSetSelfSwitch(lug.id, "A", true) if lug\nend' % LUG)]


def events_407():
    rook = at(ev(ROOK,
                 page([], 'ROOK', 'down'),
                 page(ROOK_AGAIN, 'ROOK', 'down', cond=V(2)),
                 page([], cond=V(3), through=True)), 16, 4)               # after Gym 15 he is at the works' side gate
    scene = staged('Off Camera', '%s && pfm_in?(13, 2, 19, 7)' % step_is(1), ROOK_SCENE, V(1), V(2), 2)
    mech = at(ev(MECH,
                 page([], 'NPC 20', 'down'),                              # he's been listening
                 page(LUGNUT_GIFT, 'NPC 20', 'down', cond=V(2)),
                 page([N('Mechanic', 'You look like someone with a bigger lunch-tin.')], 'NPC 20', 'down', cond={'self': 'A'})), 12, 8)
    lug = at(ev(LUG, page([S('pbSEPlay("Cries/VAROOM", 70, 100) rescue nil')], 'Followers/VAROOM', 'down', step=True),
                page([], cond={'self': 'A'}, through=True)), 11, 8)
    diners = [at(ev('Canteen diner %d' % (i + 1), page([], sheet, d)), x, y)
              for i, (sheet, d, x, y) in enumerate([('NPC 14', 'down', 4, 5), ('NPC 20', 'up', 6, 7), ('trainer_FOREMAN', 'down', 5, 8),
                                                    ('NPC 19', 'up', 13, 10), ('NPC 14', 'right', 2, 2)])]
    return [rook, scene, mech, lug] + diners


CANTEEN_DOOR = [page([se('Door enter'), to(407, 10, 13, 'up')], trigger='touch')]
OFF_STREET = [page([], through=True)]                                     # Gemini's street copies of the canteen's people


# ============================================================================================ 413 Magnus (2 -> 3)
MAG, ENGINE = 'Warden Magnus', 'Metagross Engine'
MAG_WIN = [
    se('GUI storage put down', 60, 150),                                         # closing the watch
    P('MAGNUS', 'neutral', 'Within tolerance. Yours, not mine.', '', MAG),
    S('Prismfall.award_badge(%s)' % GYM15),
    "\\PN received the TOLERANCE BADGE.",
    S('pbReceiveItem(:TM91)'),
    N('Magnus', 'The bathysphere works will fit you for a diving suit.'),
    N('Magnus', 'The canals here go down further than people think. Most things do.'),
    IF('($game_variables[@@%s] < 3)' % STEP, [{'var': [STEP, 3]}]),              # "V137 = 3" (never back down)
    {'selfswitch': ['A', True]}]
MAG_PAGES = [
    page([
        # a clean white arena in the middle of the foundry; a man in an immaculate grey suit, a prosthetic right hand
        # of polished steel, consulting a pocket watch
        MV(MAG, ['turn_right', 'wait 6']), S('3.times { pbSEPlay("GUI sel cursor", 50, 160); pbWait(0.3) }'), face_player(MAG),
        P('MAGNUS', 'neutral', 'Four minutes and twelve seconds through the Crane Bay.', '', MAG),
        N('Magnus', 'Two seconds over tolerance. Acceptable.'),
        N('Magnus', 'Faith gave us three hundred years of the Bleed.'),
        N('Magnus', 'Engineering will give us the next three hundred without it.'),
        N('Magnus', "I'm told that's a slogan now. I wrote it as a sentence."),
        N('Magnus', "Begin when ready. I'm always ready. It saves time."),
        IF('(Prismfall.gym_battle(%s) ? true : false)' % GYM15, MAG_WIN)],       # LOSE: whiteout to the Pokemon Center
        'MAGNUS', 'down'),
    page([N('Magnus', 'The bathysphere works will fit you for a diving suit.'),
          N('Magnus', 'The canals here go down further than people think. Most things do.')], 'MAGNUS', 'down', cond={'self': 'A'})]


# ============================================================================================ 403 the night shift (3)
ROOK403, BULKHEAD = 'Rook Calder (Night Shift)', 'Casting Floor Bulkhead (404)'
def beside(name, sheet, dx, dy, d):
    """an actor placed relative to the player (pfm_cast: look, place, facing; through)"""
    return S('pfm_cast({ "%s" => ["%s", $game_player.x + (%d), $game_player.y + (%d), %d] })' % (name, sheet, dx, dy, d))
RULES = [
    face_event(ROOK403), face_player(ROOK403), {'wait': 10},
    # night; the works' side gate; Rook in his borrowed work-coat, with a lanyard of keycards
    P('ROOK', 'neutral', 'Rule one. We go when the whistle goes. No heroics.', '', ROOK403),
    N('Rook', "Rule two. I'm in charge of rule one."),
    # he swipes; green; the gate opens onto the night shift: three hundred workers, sparks, a noise like the inside of a bell
    se('GUI sel decision', 70, 140), S('pfm_flash(60, 220, 110, 8, 90)'), {'wait': 12},
    se('Door slide', 80, 70), S('pfm_shake(1, 6, 20)'), S('pbSEPlay("Anim/Bell", 40, 50) rescue nil'), {'wait': 20},
    S('pfm_set(:c16_rules)'), {'selfswitch': ['B', True]}]
ROOK403_PAGES = [page([], through=True),
                 page([P('ROOK', 'neutral', 'Rule one. We go when the whistle goes. No heroics.', '', ROOK403)], 'ROOK', 'right', cond=V(3)),
                 page([], cond=V(4), through=True)]


# ============================================================================================ 404 the casting floor (3 -> 4)
MAR, QUE, ROOK404 = 'Marchetti (gantry)', 'Quent (gantry)', 'Rook (floor)'
TURNED = flag('MARCHETTI_TURNED')
TAG_WIN = [
    S('pbDeregisterPartner rescue nil'),
    IF(TURNED, [
        MV(MAR, ['turn_right', 'wait 8']),                                           # to her troopers, flat
        P('MARCHETTI', 'neutral', 'They went up the east stair. Go up the east stair.', '', MAR),
        se('Player bump', 50, 70), {'wait': 30}],                                    # they go up the east stair; you're on the west one
       [P('MARCHETTI', 'angry', "Get the doctor out. The floor's going.", '', MAR)]),     # Houndoom down, breathing hard
    MV(QUE, ['right', 'turn_down'], wait=False), {'wait': 16},                       # being helped away, smiling at you over a shoulder
    P('QUENT', 'neutral', 'Such interesting readings. You really should let me look.', '', QUE),
    N('Quent', 'It would save everybody a great deal of trouble.'),
    MV(QUE, ['through_on', 'right', {'opacity': 150}, 'right', {'opacity': 0}], wait=False),
    MV(MAR, ['through_on', 'right', 'right', {'opacity': 150}, 'right', {'opacity': 0}]),
    S('pfm_tone(0, 0, 0, 0, 20)'),
    {'var': [STEP, 4]},
    uncast([ROOK404]),
    {'selfswitch': ['B', True]}]
CASTING = [
    S('pbDeregisterPartner rescue nil'),
    MV('player', ['turn_up']), beside(ROOK404, 'ROOK', -1, 1, 8),
    # the Casting Floor: a hall the size of a cathedral, molten metal running in channels, ladles the size of houses on
    # chains overhead; on a gantry, waiting, Director Marchetti and Doctor Quent
    S('pfm_tone(34, 8, -24, 0, 20)'), S('pbSEPlay("Anim/Fire4", 50, 60) rescue nil'), {'wait': 24},
    IF(TURNED, [
        MV(MAR, ['turn_left', 'wait 10']),                                           # not quite looking at you
        P('MARCHETTI', 'neutral', "I'm here because he's here. Don't read anything into it.", '', MAR),
        {'wait': 30}, MV(MAR, ['turn_down']),
        N('Marchetti', 'Read something into it.')],
       [P('MARCHETTI', 'neutral', 'The Spire logged a contractor card at the side gate.', '', MAR),
        N('Marchetti', "Forty minutes ago. I didn't think it'd be you, Calder.")]),
    P('QUENT', 'happy', 'And the young person! You never came for your medical.', '', QUE),
    N('Quent', 'I\'ll take that as a "later". Most people mean later.'),
    MV(ROOK404, ['up', {'jump': [0, 0]}]),                                           # stepping up beside you, voice shaking, standing anyway
    P('ROOK', 'angry', "Hey. Doctor. Chat says you're creepy.", '', ROOK404),
    N('Rook', "Chat's right for once."),
    S('pbRegisterPartner(:LEADER_ROOK, "Rook", 16)'),
    IF('(TrainerBattle.start(:MERIDIAN_MARCHETTI, "Helene", 2, :MERIDIAN_QUENT, "Percival", 1) ? true : false)', TAG_WIN,
       [S('pbDeregisterPartner rescue nil'), {'selfswitch': ['A', False]}])]         # LOSE: whiteout; the floor waits


def events_404():
    scene = staged('The casting floor', '%s && pfm_in?(9, 7, 21, 10)' % step_is(3), CASTING, V(3), V(4), 2)
    mar = at(ev(MAR, page([], through=True), page([], 'MARCHETTI', 'down', cond=V(3)), page([], cond=V(4), through=True)), 13, 4)
    que = at(ev(QUE, page([], through=True), page([], 'QUENT', 'down', cond=V(3)), page([], cond=V(4), through=True)), 17, 4)
    stair = at(ev('Stair to the Drafting Vault',
                  page([se('GUI sel buzzer', 60, 80), BACK], trigger='touch', through=True),
                  page([se('Door enter'), to(405, 12, 16, 'up')], trigger='touch', through=True, cond=V(4))), 15, 2)
    return [scene, mar, que, stair, walk_on(ROOK404, 3, 0)]


# ============================================================================================ 405 the blueprints (4 -> 5)
ROOK405, MAG405, CORE_DOOR = 'Rook (vault)', 'Magnus (vault)', 'Engine Core door'
BLUEPRINTS = [
    MV('player', ['turn_up']), beside(ROOK405, 'ROOK', 1, 1, 8),
    # the Drafting Vault: tall cabinets, drafting lamps, blueprint-paper hung on lines like washing; silent; at its
    # centre, a table as long as a ship with one blueprint pinned across all of it
    {'wait': 30},
    # a ring of eighteen locks in the bowl of a new arena; the title block; the cradle and its margin note; the box at
    # the bottom of the sheet; you read it twice; it doesn't change  (the sheet's own lettering, drawn)
    S('pfm_c16_blueprint'),
    MV(ROOK405, ['up', 'turn_left']),                                            # reading over your shoulder
    P('ROOK', 'shocked', '"Unimprinted"... that\'s — that\'s you.', '', ROOK405),
    N('Rook', "That's what they call you on the screens."),
    N('Rook', '"Retention"? What\'s "retention"?'),
    # the copier at the end of the table is already running; Rook set it going when you came in; sheet by sheet
    S('5.times { pbSEPlay("GUI summary change page", 60, 80); pbWait(0.32) }'),
    ITEM('ARBITERBLUEPRINTS', 1, 'the Arbiter Blueprints'),
    SW('CH16_BLUEPRINTS_GOT'), {'var': [STEP, 5]},
    MV(ROOK405, ['through_on', 'up', 'up', {'opacity': 0}]), uncast([ROOK405]),  # he's at the door at the back already
    {'selfswitch': ['B', True]}]
CORE_GO = [IF('!pfm?(:c16_engineers)', [
               'ENGINE CORE — AUTHORISED ENGINEERS ONLY.',                          # the door's own plate
               N('Rook', "We're engineers. We're engineering this."), S('pfm_set(:c16_engineers)')]),
           se('Door enter'), to(406, 10, 18, 'up')]


# ============================================================================================ 406 Zekrom, GO_OVERTIME (5 -> 6)
ZEK, ROOK406 = 'Zekrom (bound)', 'Rook (core)'
def copy_prompt(page_no):
    """one timed prompt (Core 029: 3 s, a draining bar, a timeout is Go); true when the player stays"""
    return '(pf_timed_choice("Page %d of 40. Finish copying?", ["Stay.", "Go."], seconds: 3, default: 1) == 0)' % page_no
def beat(count, rook):
    out = [S('pfm_c16_klaxon'), N('Speaker', count)]
    if rook: out += [MV(ROOK406, [{'jump': [0, 0]}]), P('ROOK', 'panic', rook, '', ROOK406)]
    return out
OUT = [
    # you dive through the bulkhead as it slams behind you; through the porthole: white fire filling the chamber, the
    # copier going with it
    MV('player', ['through_on', 'turn_down', 'down', 'down', 'through_off'], wait=False), {'wait': 14},
    se('Door slide', 100, 60), S('pfm_shake(5, 14, 14)'), S('pfm_flash(255, 255, 255, 14, 255)'), se('Mining collapse', 90, 70),
    uncast([ROOK406, ZEK]), S('pfm_tone(0, 0, 0, 0, 0)'),
    {'selfswitch': ['B', True]},
    to(405, 12, 4, 'down')]
STAYED = [
    # the bulkhead shuts with you on the wrong side of it; Rook on the far side; the vent
    se('Door slide', 100, 55), S('pfm_shake(6, 14, 16)'), MV(ROOK406, ['through_on', 'down', {'opacity': 0}]), {'wait': 20},
    S('3.times { pbSEPlay("Player bump", 90, 70); pbWait(0.35) }'),                # his fists on the steel
    MV('player', ['turn_down', 'wait 16', 'turn_up']),
    S('pfm_tone(160, 120, 120, 0, 30)'), se('Mining collapse', 100, 50), {'wait': 30},
    S('pfm_tone(255, 255, 255, 0, 24)'), {'wait': 50},                             # white fire filling the chamber
    S('Prismfall.game_over(:GO_OVERTIME)')]
OVERTIME = (
    [S('pfm_cast({ "%s" => ["ROOK", 10, 17, 8] })' % ROOK406)]
    + beat('CORE BREACH. CONTAINMENT VENT IN THREE.', "That's the whistle! That's the whistle! No heroics!")
    + [IF(copy_prompt(31), [
        se('GUI summary change page', 70, 80), {'wait': 10}]
        + beat('CONTAINMENT VENT IN TWO.', "I said no heroics! I'm not saying it a third time!")
        + [IF(copy_prompt(34), [
            se('GUI summary change page', 70, 80), {'wait': 10}]
            + beat('CONTAINMENT VENT IN ONE.', None)
            + [S('pf_warn("The bulkhead is closing. One more page and you are on the wrong side of it.")'),
               IF(copy_prompt(38), STAYED, OUT)], OUT)], OUT)])
FREED = [
    # the last cable goes; Zekrom rises out of the stone, slowly, the turbine of its tail spinning up into a scream; it
    # looks at you once, the long flat look you're starting to know
    S('pbSEPlay("Cries/ZEKROM", 90, 80) rescue nil'), MV(ZEK, [{'jump': [0, 0]}, 'wait 20', 'turn_down', 'wait 50']),
    # then it goes straight up, through three storeys of Strade Works, through the foundry roof, into the night; far
    # above Cogsworth, the Stormfront lights up from inside
    MV(ZEK, ['through_on', {'opacity': 200}, 'up', {'opacity': 120}, 'up', {'opacity': 0}]),
    se('Mining collapse', 100, 60), S('pfm_shake(6, 12, 30)'), S('pfm_flash(255, 255, 255, 12, 200)'), {'wait': 40},
    S('pfm_flash(90, 160, 255, 10, 120)'), S('pbSEPlay("Anim/Wind8", 70, 60) rescue nil'), {'wait': 30},
    S('pf_choose(:ch16_zekrom, :freed)'), SW('CH16_ZEKROM_DONE'), {'var': [STEP, 6]},
    S('Prismfall.checkpoint(false)')] + OVERTIME                                   # a reload starts at the first klaxon
ZEKROM = [
    MV('player', ['turn_up']), beside(ROOK406, 'ROOK', 1, 1, 8),
    # a round chamber three storeys high; a cage of Lattice-glass bars; in the cage a great black stone, split open like
    # an egg; half out of the stone a dragon, black as the stone, its tail a turbine of blue light; bound in golden cable
    S('pbSEPlay("Cries/ZEKROM", 60, 70) rescue nil'), S('pfm_flash(90, 160, 255, 10, 110)'), S('pfm_shake(2, 6, 24)'), {'wait': 30},
    P('ROOK', 'shocked', "That's... that's not a stabiliser.", '', ROOK406),
    # the dragon opens one eye; it looks at the cables; it looks at you: it isn't asking you to fight it; it's asking
    # you to help it pull
    MV(ZEK, ['turn_left', 'wait 24', 'turn_down', 'wait 30']), S('pfm_glow(60, 110, 255, 30, 30)'), {'wait': 40},
    IF('(Prismfall::Bosses.wild_battle(:ZEKROM_ENGINE) ? true : false)', FREED,
       [uncast([ROOK406]), {'selfswitch': ['A', False]}])]                          # LOSE: whiteout; from the vault again


def events_406():
    scene = staged('The cage', '%s && pfm_in?(7, 12, 13, 14)' % step_is(5), ZEKROM, V(5), V(6), 2)
    zek = at(ev(ZEK, page([], 'Followers/ZEKROM', 'up'), page([], cond={'switch': 'CH16_ZEKROM_DONE'}, through=True)), 10, 8)
    door = at(ev('Core bulkhead', page([se('Door exit'), to(405, 12, 3, 'down')], trigger='touch', through=True)), 10, 20)
    return [scene, zek, door, walk_on(ROOK406, 3, 0)]


# ============================================================================================ 405 Magnus (6 -> 7)
EXPOSE = [
    S('pf_choose(:ch16_magnus, :expose)'),
    {'var': [STEP, 7]}, S('pfm_set(:c16_sallow)'), {'selfswitch': ['B', True]},
    # you take the blueprints to Councillor Renata Sallow, at her house's airship dock on Cogsworth's heights, before dawn
    S('$game_screen.weather(:None, 0, 0)'), S('pfm_fade_out(30)'), {'wait': 30},
    to(400, 69, 12, 'right')]
CONSCIENCE = [
    S('pf_choose(:ch16_magnus, :conscience)'),
    # you hold up the sheet with your designation on it; you don't say anything; the question is on the paper
    MV('player', ['down', 'wait 20']), se('GUI storage pick up', 60, 90), {'wait': 50},
    MV(MAG405, ['turn_up', 'wait 90']),                                          # he looks at it for a long time
    P('MAGNUS', 'neutral', '...Will I let it take a child.', '', MAG405),
    # he says nothing; he winds his watch; click, click, click; he puts it away; he picks up the next wet sheet, and
    # the next, and starts to put the vault back in order, by himself, in the rain
    {'wait': 30}, S('3.times { pbSEPlay("GUI sel cursor", 60, 160); pbWait(0.45) }'), {'wait': 20},
    MV(MAG405, ['turn_down', 'wait 20', 'right', 'turn_down', 'wait 20', 'right', 'turn_down']),
    se('GUI storage put down', 50, 110), {'wait': 30},
    {'var': [STEP, 7]}, {'selfswitch': ['B', True]}]
MAGNUS = [
    # the Drafting Vault, wrecked; Zekrom's exit has torn a hole through the ceiling to the night sky; rain is coming in;
    # blueprint-paper everywhere, soaking, blowing about; Rook's gone ahead to hold the lift
    S('$game_screen.weather(:Rain, 6, 20)'), S('pfm_tone(-30, -26, 6, 20, 30)'), se('Mining collapse', 40, 60), {'wait': 30},
    # in the middle of it, picking up a sheet of wet paper with his steel hand, smoothing it on a ruined table: Magnus
    MV('player', ['down', 'down', 'turn_down']), se('GUI storage put down', 50, 110), {'wait': 30},
    P('MAGNUS', 'neutral', "Don't run. I haven't called security. I'm not going to.", '', MAG405),     # without looking up
    N('Magnus', "I don't build weapons. I build tolerances. When they came to me, I was told it was a Plate stabiliser."),
    N('Magnus', 'Eighteen Plates, one cradle, the Bleed ended for ever.'),
    N('Magnus', 'I believed it. It was beautiful.'),
    P('MAGNUS', 'sad', 'I learned the truth two years ago. That box at the bottom of the sheet.', '', MAG405),
    N('Magnus', 'I kept building.'),
    N('Magnus', 'Because the mathematics was beautiful, and the alternative was the Bleed.'),
    # he holds up the sheet: CALIBRATION SUBJECT: UNIMPRINTED-01
    MV(MAG405, ['turn_up', 'wait 10']), se('GUI storage pick up', 60, 90), {'wait': 40},
    P('MAGNUS', 'neutral', "I didn't know it was a child until I saw you in the gym.", '', MAG405),
    N('Magnus', 'Four minutes twelve through the Crane Bay.'),
    N('Magnus', "I thought, that's a person who would have been very good at my job."),
    S('3.times { pbSEPlay("GUI sel cursor", 60, 160); pbWait(0.45) }'),            # he winds his pocket watch: click, click, click
    N('Magnus', 'What will you do with me?'),
    CH(['Expose him.', 'Appeal to his conscience.'], [EXPOSE, CONSCIENCE])]
SALLOW = 'Councillor Sallow'
SALLOW_DOCK = [
    S('pfm_fade_in(30)'), S('pfm_face("%s", :player)' % SALLOW), {'wait': 20},
    # reading by a gas-lamp, in a dressing-gown, very awake
    se('GUI summary change page', 60, 70), {'wait': 30},
    P('SALLOW', 'neutral', 'Oh, Aurelian. Oh, you *fool*.', '', SALLOW),
    N('Sallow', "The Council sits at nine. He'll lose the board vote."),               # to you
    N('Sallow', "He'll lose half the city. He won't lose the war."),
    {'wait': 40},                                                                # a beat
    N('Sallow', 'And Strade?'),
    S('pfm_set(:c16_sallow_done)'), {'selfswitch': ['B', True]}]


def events_405():
    prints = staged('The blueprint', '%s && pfm_in?(6, 10, 18, 11)' % step_is(4), BLUEPRINTS, V(4), V(5), 2)
    magnus = staged('The ruined vault', step_is(6), MAGNUS, V(6), V(7), 3)
    mag = at(ev(MAG405, page([], through=True),
                page([N('Magnus', 'What will you do with me?')], 'MAGNUS', 'down', cond={'switch': 'CH16_ZEKROM_DONE'}),
                page([], 'MAGNUS', 'down', cond=V(7)),                              # he doesn't look up again
                page([], cond=V(8), through=True)), 12, 8)
    door = at(ev(CORE_DOOR,
                 page([se('GUI sel buzzer', 60, 80), BACK], trigger='touch', through=True),
                 page(CORE_GO, trigger='touch', through=True, cond=V(5)),
                 page([se('GUI sel buzzer', 60, 80), BACK], trigger='touch', through=True, cond={'switch': 'CH16_ZEKROM_DONE'})), 12, 2)
    return [prints, magnus, mag, door, walk_on(ROOK405, 4, 0)]


# ============================================================================================ 400 Operation Clear Air (7 -> 8)
ROOK_LIFT, MAG_DAWN = 'Rook (lift-head)', 'Magnus (dawn)'
CLEAR_AIR = [
    S('pfm_fade_out(24)'), {'wait': 24}, S('$game_screen.weather(:None, 0, 0)'),
    # the plaza, past midnight; the third shift has stopped; everyone is looking at the screens
    MV('player', [{'script': 'moveto(44, 34)'}, 'turn_up']),
    S('pfm_tone(-50, -46, -10, 20, 30)'), {'wait': 34},
    # on every screen in Cogsworth, a white sunburst on black, and two words
    S('pfm_c16_screen(:sunburst)'),
    N('Voss (screen)', "Since the Fault drained the Sump, Nadir's lower districts have fallen into lawlessness."),
    N('Voss (screen)', 'Sweetrot gangs. Hollow terror cells.'),
    N('Voss (screen)', 'Tonight the Directorate restores order to the Underveil and the Mirefen.'),
    N('Voss (screen)', 'Topside, you have nothing to fear. Go home. Sleep.'),
    N('Voss (screen)', 'In the morning the air will be clear.'),
    # on the screen: a column of grey coats marching into a lift; the lift going down
    S('pfm_c16_screen(:lift)'),
    # around you, nobody says anything; a man next to you finishes his soup
    beside(WORKER, 'NPC 20', 1, 0, 8), {'wait': 50}, se('GUI storage put down', 40, 120), {'wait': 40},
    N('Worker', 'My mum lives down there.'),                                     # quietly, to nobody
    SW('CH16_PURGE_BEGUN'), {'var': [STEP, 8]},
    {'wait': 40},
    # INTERLUDE IV: fade to black, the title card, the swap
    S('pfm_fade_out(40)'), {'wait': 44}, uncast([WORKER]),
    {'selfswitch': ['B', True]},
    IF('pf_interlude_start(4) == true', [
        S('pfm_card(:PF_IL4_CARD, "INTERLUDE IV — Clear Air")'),
        to(223, 11, 13, 'down')], [
        {'var': [STEP, 9]}, S('pfm_tone(-8, -4, 8, 16, 40)')])]                    # the swap could not start: don't strand the save


# ============================================================================================ Interlude IV (223 / 220)
IL = {'var': ['INTERLUDE_ACTIVE', 4], 'switch': 'CH16_PURGE_BEGUN'}
def W(expr, text): return '\\pf[WENLOW,%s]Wenlow: %s' % (expr, text)
def count(key): return S('pfm_set(:%s, pfm_count(:%s) + 1)' % (key, key))
ROUNDS = [
    S('pfm_fade_in(40)'),
    # Corvin's Infirmary in the Mirefen; night; rain on the tin roof; rows of cots; at the back, behind a curtain of
    # hanging glass-beads, the Quiet Ward: forty patients who don't move, dreaming
    S('pbSEPlay("Anim/Rain", 40, 80) rescue nil'), {'wait': 40},
    # a young man of seventeen in a too-big oilcloth coat, carrying three trays at once, about to drop all of them
    MV('player', [{'jump': [0, 0]}, 'turn_left', 'wait 6', 'turn_right', 'wait 6', 'turn_down']), se('GUI storage pick up', 50, 130),
    W('happy', 'Right! Evening rounds! Mrs. Pell, water.'),                         # to the room
    N('Wenlow', "Old Fisk, the green one, not the brown one, the brown one's for the — yes, that one."),
    MV('player', ['left', 'left', 'left', 'left', 'up', 'left', 'turn_up']),
    IF(flag('CORVIN_FREED'), [
        se('GUI sel decision', 50, 70),                                              # at the radio on the shelf
        W('neutral', "Infirmary to Cragholm, Infirmary to Cragholm. Doctor? It's me."),
        N('Wenlow', "I'm back with the medicine. Everyone's turned."),
        N('Wenlow', "The glass ones are fine. They're always fine."),
        {'wait': 40},
        N('Wenlow', 'That\'s a joke. You never laugh at that one.')], [
        # to a photo pinned over the desk: Corvin, masked, scowling
        W('neutral', "I'm back from the seams, Doctor. Sack of medicine, like I promised."),
        N('Wenlow', 'Somebody has to turn the glass ones.'),
        N('Wenlow', "You'd be furious if nobody turned the glass ones.")]),
    # the radio crackles; a voice, not Corvin's: a fisher on the stilt-walks, out of breath
    S('3.times { pbSEPlay("GUI sel buzzer", 30, 160); pbWait(0.12) }'), {'wait': 10},
    N('Radio', 'Infirmary? Grey coats at the east walks. Lots.'),
    N('Radio', "They're going house to house. They've got the Sweetrot list."),
    # Wenlow puts down the trays; all three; without dropping any of them
    S('3.times { |i| pbSEPlay("GUI storage put down", 60, 90 + (i * 12)); pbWait(0.35) }'), {'wait': 16},
    W('neutral', '...Okay. Okay.'),
    N('Wenlow', "I've read the book twice."),
    {'selfswitch': ['A', True]}]
WALKERS = [('Walking patient 1', 'NPC 19', 9, 14), ('Walking patient 2', 'NPC 14', 3, 14), ('Walking patient 3', 'NPC 25', 6, 14),
           ('Walking patient 4', 'NPC 19', 15, 14), ('Walking patient 5', 'NPC 14', 18, 14), ('Walking patient 6', 'NPC 25', 21, 14)]
SWEETROT = [('Sweetrot patient 1', 3, 6), ('Sweetrot patient 2', 8, 6), ('Sweetrot patient 3', 13, 6), ('Sweetrot patient 4', 18, 6)]
SQUAD = [('Lieutenant', 12, 16), ('Grey coat 1', 11, 17), ('Grey coat 2', 13, 17), ('Grey coat 3', 10, 17), ('Grey coat 4', 14, 17),
         ('Grey coat 5', 15, 17), ('Grey coat 6', 16, 17)]
DOORWAY = [
    S('pbBGMFade(0.5) rescue nil'), {'wait': 40},                                # the BGM cuts; only the rain
    S('pfm_fade_out(10)'), {'wait': 10}, MV('player', [{'script': 'moveto(12, 9)'}, 'turn_down']), S('pfm_fade_in(10)'), {'wait': 14},
    # the front door opens; a Directorate squad: six grey coats, a lieutenant with a list, lamps
    se('Door enter', 90, 80), cast({n: ('trainer_MERIDIAN_DIRECTORATE', x, y, 8) for n, x, y in SQUAD}),
    S('pfm_flash(255, 240, 200, 6, 70)'), {'wait': 30},
    N('Lieutenant', 'Medical facility.'),
    N('Lieutenant', 'We have reason to believe Sweetrot users are being harboured on these premises.'),
    # Wenlow is standing in the Ward's doorway, in front of the bead curtain; behind him, forty patients dreaming; four
    # of them breathing; the mask pushed up, his hands open
    {'wait': 30},
    W('neutral', 'This is a hospital.'),
    N('Wenlow', 'You have to —'),
    S('pfm_tone(-255, -255, -255, 0, 0)'),                                        # cut to black, 0 frames
    S('pfm_c16_shot'),                                                             # a single shot; nothing else; hold the black
    uncast([n for n, _, _ in SQUAD]),
    S('pf_interlude_end'),                                                         # V119 0: the PC's party and charset, in the black
    {'selfswitch': ['B', True]},
    IF(flag('CORVIN_FREED'), [to(363, 39, 37, 'up')], [to(409, 5, 7, 'up')])]
TASKS_DONE = '(pf_interlude?(4) == true && pfm_count(:il4_walked) >= 6 && pfm_count(:il4_hidden) >= 4 && pfm_count(:il4_officers) >= 2)'
def officer(name, key, x, y, d, after=()):
    lost = [S('pf_interlude_heal'), S('pfm_fade_out(16)'), {'wait': 16}, to(223, 11, 13, 'down'), S('pfm_fade_in(20)')]   # LOSE: the task resets
    return at(ev(name, page([], through=True),
                 page([S('setBattleRule("canLose")'),
                       IF('(TrainerBattle.start(:MERIDIAN_DIRECTORATE, "%s") ? true : false)' % key,
                          list(after) + [count('il4_officers'), {'selfswitch': ['A', True]}], lost)],
                      'trainer_MERIDIAN_DIRECTORATE', d, cond=IL),
                 page([], cond={'self': 'A'}, through=True)), x, y)


def hide_for_interlude(spec_events, names):
    """Gemini's standing Ch7 people are not in the Infirmary on this night: one more page, empty, while the interlude runs"""
    out = {}
    for n in names:
        e = next(e for e in spec_events if e.get('name') == n)
        if any(p.get('cond') == IL for p in e['pages']): continue          # already there (the other pages are Ch7's layer's)
        keep = [{k: v for k, v in p.items() if k != 'story'} for p in e['pages'] if p.get('cond') != IL]
        out[n] = keep + [page([], cond=IL, through=True)]
    return out


AFTERMATH = '(%s && $game_switches[@@CH16_PURGE_BEGUN] && pf_interlude?(4) != true)' % step_is(8)


def to_dawn():
    return [S('pfm_fade_out(40)'), {'wait': 44}, MV('player', [{'opacity': 255}, 'through_off']), {'selfswitch': ['B', True]},
            IF(chose('ch16_magnus', 'expose'), [to(400, 44, 34, 'up')], [to(400, 58, 63, 'up')])]


CORVIN_DAWN = [
    S('pbBGMFade(0.5) rescue nil'),
    MV('player', [{'opacity': 0}, 'through_on']),
    S('["Corvin Mott", "Juno Hale", "Recovering Sump-Worker", "Quest: Hot Soup on the Desk", "Quest: The Gem It Won\'t Eat"].each { |n| e = pfm_event(n); e.erase if e.is_a?(Game_Event) }'),
    S('$game_screen.weather(:Rain, 5, 0) rescue nil\npbBGSPlay("Rain", 65)'),
    cast({'Corvin (dawn)': ('CORVIN', 12, 11, 2), 'Wenlow Tin (dawn)': ('pf_wenlow_tin', 12, 12, 2),
          'Chansey (dawn)': ('Followers/CHANSEY', 11, 11, 6)}),
    S('pfm_tone(-28, -24, -10, 40, 40)'), {'wait': 40},
    se('GUI storage pick up', 65, 95), {'wait': 20},
    se('GUI trainer card open', 60, 100), {'wait': 16},
    S('pfm_flash(255, 225, 160, 12, 70)'),
    "Inside the scorched bandage tin, tucked beneath three rolls of clean white gauze, lies a single slightly damp Polaroid: four laughing kids over bowls of marsh noodles, Chansey waving a wooden spoon.",
    "Scrawled in crooked pencil along the white margin: \"For when the clinic gets too dark. — W.\"",
    {'wait': 60},
    se('GUI storage put down', 50, 85), {'wait': 30},
    MV('Corvin (dawn)', ['turn_left', 'wait 14', 'turn_down', 'wait 20']),
    S('$game_screen.weather(:None, 0, 0) rescue nil\npbBGSFade(1.0) rescue nil\npfm_set(:c16_corvin_dawn, 2)'),
    uncast(['Corvin (dawn)', 'Wenlow Tin (dawn)', 'Chansey (dawn)']),
    {'var': [STEP, 9]}] + to_dawn()


def events_223():
    rounds = at(ev('Clear Air (rounds)', page([]), page(ROUNDS, cond=IL, trigger='autorun'), page([], cond={'self': 'A'})), 5, 0)
    walkers = []
    for i, (n, sheet, x, y) in enumerate(WALKERS):
        go = [count('il4_walked'), fade_walk(n, 3, 'right' if x < 14 else 'left'), {'selfswitch': ['A', True]}]
        talk = ([N('Mrs. Pell', 'Is it the gangs?'), W('neutral', "No, Mrs. Pell. It's the government."), N('Mrs. Pell', "Oh, that's worse.")]
                if i == 0 else [MV(n, [{'jump': [0, 0]}])])
        walkers.append(at(ev(n, page([], through=True), page([S('pfm_face("%s", :player)' % n)] + talk + go, sheet, 'down', cond=IL),
                             page([], cond={'self': 'A'}, through=True)), x, y))
    sweet = []
    for n, x, y in SWEETROT:
        cover = [se('GUI storage put down', 50, 70), {'wait': 20}, count('il4_hidden'), {'selfswitch': ['A', True]},
                 IF('(pfm_count(:il4_hidden) >= 4)', [                               # laying the last sheet
                     W('neutral', "They won't search the glass ones."), N('Wenlow', 'Nobody ever looks at the glass ones.')])]
        sweet.append(at(ev(n, page([], through=True), page(cover, 'pf_sweetrot_cot', 'down', cond=IL, step=False),
                           page([], 'pf_sweetrot_cot', 'left', cond=dict(IL, self='A'))), x, y))
    wenlow_bed = at(ev("Wenlow's Empty Cot",
                       page([], through=True),
                       page(['An iron cot with folded linen and a brass medicine tin. Wenlow always kept a spare corner ready.'],
                            'pf_wenlow_bed', 'down', cond=V(9))), 10, 6)
    door = staged('The Ward doorway', '(%s && pfm_in?(1, 10, 22, 18))' % TASKS_DONE, DOORWAY, IL, {'var': [STEP, 9]}, 6)   # the door's own tile too
    corvin_dawn = staged('Corvin Dawn (Polaroid)', '(%s && pfm_get(:c16_corvin_dawn).to_i == 1)' % AFTERMATH, CORVIN_DAWN, V(8), V(9), 14)
    return ([rounds, door, corvin_dawn, wenlow_bed] + walkers + sweet
            + [walk_on(n, 7 + i, 0) for i, (n, _, _) in enumerate(SQUAD)]
            + [walk_on('Corvin (dawn)', 15, 0), walk_on('Wenlow Tin (dawn)', 16, 0), walk_on('Chansey (dawn)', 17, 0)])


def events_220():
    tull = [N('Officer Tull', "Medic. You're obstructing. There's a list."),             # recalling his Pokemon, irritated
            N('Officer Tull', "Stand aside, or you're on it."),
            W('neutral', "I'm not on any lists. I'm not important enough for lists.")]
    return [officer('Officer Grane', 'Grane', 31, 15, 'up'), officer('Officer Tull', 'Tull', 34, 16, 'left', tull)]


# ============================================================================================ the aftermath (8 -> 9), dawn (9 -> 10)
CELL = [
    S('pbBGMFade(0.5) rescue nil'),
    MV('player', [{'opacity': 0}, 'through_on']), S('pfm_tone(-20, -16, -4, 20, 40)'), {'wait': 50},
    se('GUI storage put down', 30, 140), {'wait': 20},
    N('Guard', 'Cleared Mirefen last night. Your little clinic.'),
    se('GUI storage put down', 30, 150), {'wait': 16},
    N('Guard', "Some medic kid wouldn't get out of the doorway."),
    MV('Guard (cell)', ['right', 'right', 'turn_right']), {'wait': 24},
    cast({'Nurse (cell)': ('NPC 11', 4, 6, 8)}), {'wait': 14},
    cast({'Wenlow Tin (cell)': ('pf_wenlow_tin', 6, 4, 2)}),
    se('GUI storage put down', 60, 85), {'wait': 16},
    uncast(['Nurse (cell)']),
    MV('Corvin (cell)', ['down', 'turn_down']), {'wait': 18},
    se('GUI storage pick up', 65, 95), {'wait': 18},
    se('GUI trainer card open', 60, 100), {'wait': 14},
    S('pfm_flash(255, 225, 160, 12, 70)'),
    "Inside the dented bandage tin, tucked beneath clean white gauze, lies a single slightly damp Polaroid: four smiling kids over bowls of marsh noodles.",
    "Scrawled in crooked pencil along the margin: \"For when the clinic gets too dark. — W.\"",
    {'wait': 60},
    se('GUI storage put down', 50, 85), {'wait': 20},
    MV('Corvin (cell)', ['down', 'turn_down', 'wait 20']),
    MV('Guard (cell)', ['left', 'left', 'turn_up', {'jump': [0, 0]}]), {'wait': 70},
    uncast(['Wenlow Tin (cell)']),
    {'var': [STEP, 9]}] + to_dawn()
HOSPITAL = [
    S('pbBGMFade(0.5) rescue nil'),
    MV('player', [{'opacity': 0}, 'through_on']),
    cast({'Corvin (radio)': ('CORVIN', 38, 33, 2), 'Pip (doorway)': ('PIP', 44, 36, 4), 'Bastian (doorway)': ('BASTIAN', 45, 36, 4)}),
    S('pfm_tone(-30, -26, -6, 20, 40)'), {'wait': 50},
    S('3.times { pbSEPlay("GUI sel buzzer", 30, 160); pbWait(0.12) }'),
    N('Radio', '...Infirmary to Cragholm. Infirmary to — is anyone —'),
    N('Radio', '...Doctor... the boy... the boy held the doorway for Ama...'),
    {'wait': 40}, MV('Pip (doorway)', ['left', 'wait 6']), MV('Bastian (doorway)', ['left']), se('Player bump', 30, 120), {'wait': 80},
    S('pfm_fade_out(30)'), {'wait': 34},
    uncast(['Corvin (radio)', 'Pip (doorway)', 'Bastian (doorway)']),
    S('pfm_set(:c16_corvin_dawn, 1)'), {'selfswitch': ['B', True]},
    to(223, 12, 12, 'down')]


def events_409():
    return [staged('The aftermath (cell)', AFTERMATH, CELL, V(8), V(9), 2),
            at(ev('Corvin (cell)', page([], 'CORVIN', 'down')), 6, 2),
            at(ev('Guard (cell)', page([], 'trainer_MERIDIAN_DIRECTORATE', 'right')), 5, 5),
            walk_on('Wenlow Tin (cell)', 6, 4),
            walk_on('Nurse (cell)', 4, 6)]


def events_363():
    return [staged('The aftermath (Cragholm)', AFTERMATH, HOSPITAL, V(8), V(9), 30),
            walk_on('Corvin (radio)', 31, 0), walk_on('Pip (doorway)', 32, 0), walk_on('Bastian (doorway)', 33, 0)]


ARREST = [
    S('pfm_tone(-8, -4, 8, 16, 40)'), {'wait': 44},
    # Magnus is arrested at dawn, in his suit, in the plaza, under the screen with Voss on it; he doesn't resist; he
    # winds his watch as they take him
    cast({MAG_DAWN: ('MAGNUS', 38, 34, 6), 'Dawn officer 1': ('trainer_MERIDIAN_DIRECTORATE', 37, 34, 6),
          'Dawn officer 2': ('trainer_MERIDIAN_DIRECTORATE', 39, 35, 6)}),
    MV('player', ['turn_left']),
    MV('Dawn officer 1', ['right', 'right', 'right', 'right'], wait=False), MV('Dawn officer 2', ['right', 'right', 'right', 'right'], wait=False),
    MV(MAG_DAWN, ['right', 'right', 'right', 'right']),
    S('3.times { pbSEPlay("GUI sel cursor", 60, 160); pbWait(0.45) }'),
    P('MAGNUS', 'neutral', 'Correct. Unpleasant. Correct.', '', MAG_DAWN),          # passing you, in irons
    MV('Dawn officer 1', ['through_on', 'right', 'right', 'right', {'opacity': 0}], wait=False),
    MV('Dawn officer 2', ['through_on', 'right', 'right', 'right', {'opacity': 0}], wait=False),
    MV(MAG_DAWN, ['through_on', 'down', 'right', 'right', 'right', {'opacity': 0}]),
    uncast([MAG_DAWN, 'Dawn officer 1', 'Dawn officer 2']),
    S('pfm_set(:c16_arrest)'), {'selfswitch': ['B', True]},
    S('pfm_fade_out(30)'), {'wait': 34}, MV('player', [{'script': 'moveto(58, 63)'}, 'turn_up'])]
LIFT = [
    cast({ROOK_LIFT: ('ROOK', 59, 62, 4)}),
    S('pfm_tone(-8, -4, 8, 16, 40)'), {'wait': 50},
    P('ROOK', 'sad', 'Heard it over the lift-union band ten minutes ago. Mirefen Infirmary.', '', ROOK_LIFT),
    N('Rook', "Corvin's kid. He jumped straight in front of an overclocked Magnezone beam for a little girl's stretcher."),
    P('ROOK', 'crying', "We ate noodles with him on that boardwalk, \\PN... Rotom took a picture of him talking about a sunny beach clinic...", '', ROOK_LIFT),
    N('Rook', "He wasn't even a fighter. He just carried gauze in a dented tin and refused to move."),
    CH(["He saved every person in that ward. We're not letting Voss call that order.",
        "I'm not going to forget him. Not one inch of the way to Crownhaven."], [
        ['\\pf[PLAYER,angry]\\PN: He saved every single person in that ward. We\'re not letting Voss call this order.',
         P('ROOK', 'neutral', "...Yeah. Right. No more waiting for the right camera angle. Let's tear the floor out from under him.", '', ROOK_LIFT)],
        ['\\pf[PLAYER,sad]\\PN: I\'m not going to forget him. Not one inch of the way to Crownhaven.',
         P('ROOK', 'sad', "...Neither am I. Come on—Nyx and Mother Gutter are still holding Underveil down there.", '', ROOK_LIFT)]], cancel=0),
    {'wait': 30},
    se('Door slide', 70, 80), MV('player', ['through_on', 'up', 'through_off', 'turn_down']), {'wait': 20},
    S('pfm_fade_out(40)'), S('pbSEPlay("Elevator moving", 70, 80) rescue nil'), {'wait': 130},
    S('pbSEPlay("Elevator end", 70, 80) rescue nil'), {'wait': 30},
    uncast([ROOK_LIFT]),
    {'var': [STEP, 10]}, {'var': ['STORY_CHAPTER', 17]},
    {'selfswitch': ['B', True]},
    quest("Down into Nadir. The Underveil is burning. Gym 16."),
    to(830, 15, 4, 'down'),
    S('pfm_tone(0, 0, 0, 0, 40)')]


# ============================================================================================ 801 Heatmor "Torch"
# the Slagglass: a Heatmor at a Durant mound, eating the colony one at a time, very politely; Durant cries from inside
# the mound (Gemini's event printed this as a bracketed box and started a plain wild battle)
TORCH = 'Heatmor "Torch" (Slagglass Static)'
# 811, the tallest chimney (Gemini's Stack 5 crown, ladder landing at (53,7) / (54,7)): the Weezing in its mouth
WEEZING_811 = 'Galarian Weezing "Clear Air" (chimney mouth)'      # (CLEAR_AIR is the broadcast scene's command list)
def events_811():
    return [at(ev(WEEZING_811,
                  page([se('Anim/Wind8', 60, 70), S('Pokemon.play_cry(:WEEZING, 1, 80, 90) rescue nil'), {'wait': 16},
                        IF('((r = pf_event_battle(:CH16_CLEAR_AIR)) == :caught || r == :won)', [{'selfswitch': ['A', True]}])],
                       'Followers/WEEZING_1', 'down', step=True),
                  page([], cond={'self': 'A'}, through=True)), 54, 4)]
TORCH_PAGES = [
    page([S('Pokemon.play_cry(:DURANT, 0, 70, 120) rescue nil'), {'wait': 14}, S('Pokemon.play_cry(:DURANT, 0, 50, 135) rescue nil'), {'wait': 20},
          MV(TORCH, [{'jump': [0, 0]}, 'wait 6']), S("pfm_face('%s', :player)" % TORCH), S('Pokemon.play_cry(:HEATMOR, 0, 80, 100) rescue nil'), {'wait': 16},
          S('r = pf_event_battle(:CH16_TORCH)\n$game_switches[906] = true if r == :caught || r == :won\n$game_map.need_refresh = true')],
         'Followers/HEATMOR', 'right'),
    page([S('Pokemon.play_cry(:DURANT, 0, 40, 130) rescue nil')], cond={'switch': 906}, through=True)]    # the mound, left in peace


# ============================================================================================ the script's rosters
# story/35 "Trainer roster" (routes.py, PBS in 3 versions) on Gemini's posts. Gemini's were stand-ins: other chapters'
# officers (Kade and Mallory are Ch17's, the Terrace Warden automaton is Aurelia's) and three names of its own.
RETRAIN = {
    801: [((16, 28), 'SCIENTIST', 'Hale', '', '', 'trainer_SCIENTIST'),          # Surveyor Hale (the Meridian survey: Gemini's lines fit)
          ((31, 42), 'ROCKER', 'Rigg', '', '', None,
           {'intro': "Hear that hum? That's the glass. I'm louder.", 'after': "...Okay. The glass is louder."}),
          ((55, 28), 'BIKER', 'Ratchet', '', '', None,
           {'intro': "Road's ours after the whistle. Toll's a battle.", 'after': "Paid in full. Road's yours."}),
          ((72, 27), 'ENGINEER', 'Doyle', '', '', None,
           {'intro': "Finders keepers on the mesa. I found you.", 'after': "Keep it, whatever it is you came for."})],
    811: [((19, 31), 'ENGINEER', 'Maeve', '', '', None),                         # Stoker Maeve (the shift-whistle lines fit)
          ((68, 31), 'SCIENTIST', 'Ilkley', '', '', None,
           {'intro': "Stand still. I'm measuring the smoke. You're in the smoke.", 'after': "Reading's spoiled. Worth it."}),
          ((96, 31), 'MERIDIAN_DIRECTORATE', 'Penrose', '', '', None,
           {'intro': "Papers. ...You're the ferry child. The Director said you'd come. The Director says a lot of things.",
            'after': "Go on. He'll be pleased. He's always pleased."})],
    403: [((5, 25), 'FOREMAN', 'Briggs', '', '', None, {'intro': 'Papers!', 'after': "Quality doesn't come at night."}),
          ((25, 21), 'SCIENTIST', 'Pask', 'Shift Inspector Emeric', 'Engineer Pask', None),
          ((9, 10), 'FOREMAN', 'Oyelaran', '', '', None,
           {'intro': 'Papers! Who signed you onto this floor?', 'after': '...Quality. At night. Fine.'})],
    400: [((39, 43), 'GENTLEMAN', 'Cardew', 'Gentleman Hatta', 'Mr. Cardew', None),
          ((12, 64), 'COOLTRAINER_F', 'Delphine', 'Ace Trainer Vela', 'Ace Trainer Delphine', None)]}


def _rewrite(mid, fn):
    """load map `mid`'s spec, let fn(events) change it (return how many changes), write the events block back"""
    path = os.path.join(SL.HERE, 'specs', FILES[mid])
    chunks = open(path, encoding='utf-8').read().split('\n---\n')
    for i, chunk in enumerate(chunks):
        doc = yaml.safe_load(chunk)
        if not doc or doc.get('id') != mid: continue
        n = fn(doc['events'])
        if n:
            lines = chunk.split('\n')
            k = max(j for j, l in enumerate(lines) if l.startswith('events:'))
            chunks[i] = SL._events_chunk(lines, k, doc['events'], i == len(chunks) - 1)
            open(path, 'w', encoding='utf-8').write('\n---\n'.join(chunks))
        return n
    raise SystemExit('story_ch16: no map %d in %s' % (mid, path))


def retrain(mid):
    """swap the PBS key (and the speaker in the intro / after lines) of a trainer event found by its position"""
    def fn(events):
        n = 0
        for (x, y), tt, name, old, new, sprite, *lines in RETRAIN[mid]:
            e = next((e for e in events if e.get('type') == 'trainer' and list(e.get('at')) == [x, y]), None)
            if e is None: raise SystemExit('story_ch16: no trainer at %r on map %d' % ((x, y), mid))
            if list(e['trainer'][:2]) == [tt, name]: continue
            e['trainer'] = [tt, name]; e['sprite'] = sprite or 'trainer_' + tt; e['story_trainer'] = TAG
            for k in ('intro', 'after'):
                if e.get(k) and old: e[k] = e[k].replace(old, new)
            if lines: e.update(lines[0])
            n += 1
        return n
    return _rewrite(mid, fn)


def events_403():
    return [staged('Two rules', '%s && !pfm?(:c16_rules) && pfm_in?(17, 28, 27, 32)' % step_is(3), RULES, V(3), V(4), 2)]


def main():
    def spec_events(mid):
        return next(d for d in yaml.safe_load_all(open(os.path.join(SL.HERE, 'specs', FILES[mid]), encoding='utf-8')) if d and d.get('id') == mid)['events']
    def sets(mid, table):
        for name, pages in table.items():
            n = SL.set_pages(FILES[mid], mid, name, pages, TAG)
            if not n and not any(e.get('name') == name for e in spec_events(mid)):
                raise SystemExit('story_ch16: no event %r on map %d' % (name, mid))
            print('map %d: %-36s %d changed' % (mid, name, n))
    for mid, evs in ((400, events_400()), (407, events_407()), (403, events_403()), (404, events_404()), (405, events_405()), (406, events_406()),
                     (223, events_223()), (220, events_220()), (409, events_409()), (363, events_363()), (811, events_811())):
        print('map %d: %d events' % (mid, SL.patch(FILES[mid], mid, evs, None, TAG)))
    sets(400, dict({'Unity Rally Trigger %d' % x: OFF_STREET for x in (43, 44, 45)},
                   **{'Rook Calder (Canteen)': OFF_STREET, 'Nadir Mechanic (Varoom Gift)': OFF_STREET, 'Varoom Lugnut': OFF_STREET}))
    print('map 400: canteen door %d changed' % SL.set_pages_at(FILES[400], 400, [13, 34], CANTEEN_DOOR, TAG, name="Workers' Canteen Door"))
    sets(413, {MAG: MAG_PAGES})
    sets(223, hide_for_interlude(spec_events(223), ['Corvin Mott', 'Juno Hale']))
    sets(801, {TORCH: TORCH_PAGES})
    # 403: Rook inside the gate (only on the night, CH16_STEP 3); the bulkhead keeps Gemini's look and opens at 3
    # leaving the vault: the rain and the dark stay in the room
    print('map 405: the stair down %d changed' % SL.set_pages_at(FILES[405], 405, [12, 18], [page(
        [S('$game_screen.weather(:None, 0, 0)'), S('pfm_tone(0, 0, 0, 0, 10)'), se('Door exit'), to(404, 15, 3, 'down')],
        trigger='touch', through=True)], TAG, name='Stair to the Casting Floor'))
    sets(403, {ROOK403: ROOK403_PAGES})
    bulk = next(e for e in spec_events(403) if e.get('name') == BULKHEAD)
    look = {k: v for k, v in bulk['pages'][0].items() if k not in ('story', 'commands', 'cond')}
    sets(403, {BULKHEAD: [dict(copy.deepcopy(look), commands=[se('GUI sel buzzer', 60, 80), BACK]),
                          dict(copy.deepcopy(look), commands=[se('Door enter'), to(404, 15, 22, 'up')], cond=V(3))]})
    for mid in sorted(RETRAIN):
        print('map %d: %d trainer(s) given the Ch16 roster' % (mid, retrain(mid)))


if __name__ == '__main__':
    main()
