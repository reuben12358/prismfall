#!/usr/bin/env python3
"""story_ch11: the Chapter 11 story beats ("The Thaw", story/30_SCRIPT_CH11.md) on the Rimeholt maps that are built:
Gemini's Rimeholt town and Whalebone Keep (layouts/rimeholt_town.py 300-304, layouts/whalebone_keep.py 305-308). A STORY
LAYER (storylayer.py): events are upserted by name, Gemini's NPCs get new pages with set_pages (they keep their place),
and nothing else in those specs changes.

CH11_STEP (V132, design/FLAGS.md), map by map:
  303 the Icewall Gate   arrival: the scanner arch's chime, the gate skald, the city and its towers      1 -> 2
  300 Thane's Harbour    "When the Lake Breathes" (Anja's drill) and "Toes" (Anja meets Juno); Juno stops
                         following and stays on the harbour                                              2 -> 3
  300 / 301 / 304        townsfolk before the Thaw in the script's words (Tage, the fisher at the open hole,
                         Old Torstein, the sled-wright, the fur-trader); 301's Circular (Marisol's post,
                         Rook, Valen's reply on :warn_both)
  306 the Mead Hall      Thane Eirik signing papers (touch, once, before the Thaw)
  301 the Center         "Red and Climbing" on coming in to rest after Gym 10 (night; the checkpoint)    (4)
  300 the second tower   Tage's console, the horn, the ice singing                                      (4)
  300 the platform stair "Securing the Lattice" (the partner battle, once S128 is on) and "It's Proof"
                         (GO_THIN_ICE; the TOWER CACHE)                                                  4 -> 5
  300 tower four         the platform: Anja at the ladder, the warm rain, the Kyogre boss (once 309's
                         sprint has set pfm :ch11_sprint)                                                5 -> 6
  307 the Thane's Seat   the court and :ch11_anja; the evacuation order (:war_warning lines)             6 -> 7
  300 / 301 / 303 / 306  the three days: Super Rod, Rock Climb (TM100), Wenlow's letter (S174), refugees
  300 the south causeway the third day: the screens, the host east, the column south; Juno goes          7 -> 8
Unbuilt (mapgen/REFINE_QUEUE.md, Chapter 11): 309 the Sinking Quarter (the crack line sets S128 / V107 = 1; "The Lake
Breathes" and GO_WEATHER; the sprint ends by setting pfm :ch11_sprint and walking onto 300's tower four, (39, 33)), 310-313
/ 315-316 the Lake Hall (Gym 10 sets V132 = 4), 314 Net Row (dawn, V132 == 6), the roads 700-731. Ebbmouth's strike (160 /
167, V132 8 -> 9) belongs to the Ch4 maps' owner. Gemini's Kyogre scene (016_Movies.rb :CH11_RETHINK, canon 309) plays the
crack, the breathing and the eye on 309; nothing here plays them.

Run after rimeholt_town.py / whalebone_keep.py (which rewrite these specs from scratch):
    python3 -I layouts/story_ch11.py && python3 -I build.py 300 301 303 304 306 307 --no-preview"""
import os, sys, copy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from story_early import P, N, S, IF, CH, MV, ITEM, SW, page, ev
import story_early as SE
import storylayer as SL

TAG = 'ch11'
STEP = 'CH11_STEP'
SE.NAMES.update({'ANJA': 'Anja', 'EIRIK': 'Eirik', 'JUNO': 'Juno', 'VOSS': 'Voss', 'VALEN': 'Valen'})
FILES = {300: '300_rimeholt_thanes_harbour.yaml', 301: '301_rimeholt_pc.yaml', 303: '303_rimeholt_icewall_gate.yaml',
         304: '304_rimeholt_sled_market.yaml', 306: '306_whalebone_keep_mead_hall.yaml', 307: '307_whalebone_keep_thanes_seat.yaml',
         309: '309_rimeholt_sinking_quarter.yaml', 311: '311_rimeholt_gym_ice_hall.yaml', 312: '312_rimeholt_gym_crackwalk.yaml',
         313: '313_rimeholt_gym_warden_arena.yaml', 314: '314_rimeholt_net_row.yaml', 315: '315_rimeholt_gym_the_sounding.yaml',
         308: '308_whalebone_keep_ice_vault.yaml'}
OFFICER, HIRD = 'trainer_MERIDIAN_DIRECTORATE', 'trainer_ISENMAR_HIRDMAN'
KIDS = ['NPC 02', 'NPC 05', 'NPC 08', 'NPC 26', 'NPC 02', 'NPC 05']
EST = 'pf_flag(:JUNO_ESTRANGED)'


def V(n, **kw): return dict({'var': [STEP, n]}, **kw)
def at(e, x, y): e['at'] = [x, y]; return e
def show(sheet, d=2): return [{'graphic': [sheet, 0, d, 0]}, {'opacity': 255}]
def to(x, y, face='turn_up'): return [{'script': 'moveto(%d, %d)' % (x, y)}, face]
def walk_on(name, x, y):
    """an actor with no look of its own: a scene's move route gives it one (and takes it away)"""
    return at(ev(name, page([], through=True)), x, y)
def actor(name, x, y, sheet, d, lines, cond, gone=None, trigger='action'):
    ps = [page([]), page(list(lines), sheet, d, cond=cond, trigger=trigger)]
    if gone: ps.append(page([], cond=gone))
    return at(ev(name, *ps), x, y)
def quest(text):
    """the chapter's one quest line, rewritten (pfm_quest only logs a new id)"""
    return [S('$PokemonGlobal.pf_quests.delete(:ch11_eighteen_roads) rescue nil'),
            S('pfm_quest(:ch11_eighteen_roads, "Eighteen Roads", "%s")' % text.replace('"', '\\"'))]
def se(name, vol=80, pitch=100): return S('pbSEPlay("%s", %d, %d)' % (name, vol, pitch))
CHIME = S('pbSEPlay("Mining ping", 60, 130)\npbWait(0.12)\npbSEPlay("Mining ping", 60, 110)')   # the two-note chime
NIGHT = (-96, -88, -40, 60)
def night(dur=20): return S('pfm_tone(%d, %d, %d, %d, %d)' % (NIGHT + (dur,)))
def watcher(flag):
    """a map flag can't be a page condition: a quiet parallel page turns it into the event's self switch A
    (strictly true / false: in v21 a script branch that returns nil runs neither branch)"""
    return page([IF('pfm_get(:%s) ? true : false' % flag, [{'selfswitch': ['A', True]}], [{'wait': 30}])], trigger='parallel', through=True)


# ============================================================================================ 303 arrival (1 -> 2)
ARRIVAL = [
    MV('player', ['up', 'up']),                                                   # in under the whale ribs
    CHIME,                                                                       # SE: the two-note chime
    "◆ PRIORITY GUEST ◆ Welcome to Rimeholt, \\PN. Warmth is a right. Meridian Heat Services.",
    S('pfm_face("Gate Skald", :player)'),
    N('Gate Skald', "Mind the ice past the towers. It's thin."),
    N('Gate Skald', "It's been thin since the summer. They say it's fine."),
    N('Gate Skald', "They've got a machine that says it's fine."),
    MV('Gate Skald', ['turn_right']),
    # inside the gate, the city: sled-roads, the first tower on its steel piles, the ice round its feet grey and wet like
    # old glass; by it a fishing hole, open, black water, steaming. Nobody is fishing it.
    MV('player', ['turn_right']),
    {'raw': [203, [6, 12, 4]]}, {'wait': 50}, {'raw': [203, [8, 3, 4]]}, {'wait': 24},
    S('pbSEPlay("Anim/Water1", 50, 60)'), {'wait': 30}, S('pbSEPlay("Anim/Water1", 40, 55)'), {'wait': 50},
    S('pfm_pan_home(24)'), MV('player', ['turn_up']),
    {'var': [STEP, 2]},
    *quest('Find Warden Anja Sorrel. The Lake Hall is on the ice past the harbour.'),
    {'selfswitch': ['A', True]}]


def events_303():
    return [at(ev('Icewall Arrival', page([]), page(ARRIVAL, cond=V(1), trigger='autorun'),
                  page([], cond={'self': 'A'}), page([], cond=V(2))), 0, 0)]


# The ice-climbers' wall opens after the court (V132 >= 7): Rock Climb, TM100. Pages added to Gemini's Halvor.
HALVOR = [page([N('Ice-Climber Halvor', "We're climbing down today, not up. Same rope."),
                S('pbReceiveItem(:TM100)'), {'selfswitch': ['A', True]}], 'NPC 18', 'up', cond=V(7)),
          page([N('Ice-Climber Halvor', "We're climbing down today, not up. Same rope.")], 'NPC 18', 'up', cond={'self': 'A'})]


# ============================================================================================ 300 the drill and "Toes" (2 -> 3)
CHILDREN = ['Drill child %d' % i for i in range(1, 7)]
ANJA, JUNO = 'Warden Anja Sorrel', 'Juno Hale'            # Gemini's two harbour NPCs, now the scene's actors
def tap(n): return ['right', 'turn_down', 'wait 10'] * n

DRILL = [
    MV('player', ['up', 'up', 'up', 'up']),                                      # up the causeway onto the harbour ice
    IF(EST, [MV(JUNO, show('JUNO', 8))]),                                         # estranged: already here, with her papers
    # a line of children in fur hoods; a tall woman with an unlit pipe walks down it tapping each one on the hood
    MV(ANJA, ['wait 6'] + tap(6)),
    P('ANJA', 'neutral', "What do you do when the ice sings?", '', ANJA),
    *[MV(c, [{'jump': [0, 0]}], wait=False) for c in CHILDREN], {'waitmove': True},
    N('Children', "Lie down flat!"),
    N('Anja', "What do you do when the ice cracks?"),
    *[MV(c, [{'jump': [0, 0]}], wait=False) for c in CHILDREN], {'waitmove': True},
    N('Children', "Roll to the marker!"),
    N('Anja', "And what do you do when the lake breathes?"),
    *[MV(c, [{'jump': [0, 0]}], wait=False) for c in CHILDREN], {'waitmove': True},
    N('Children', "RUN!"),
    N('Anja', "Run where?"),
    N('Children', "To the TOWERS!"),
    P('ANJA', 'smug', "Good. You'll all live to be as ugly as me. Off to school.", '', ANJA),
    # they scatter
    MV(CHILDREN[0], ['through_on', {'speed': 5}, 'left', 'left', 'left', 'up', 'up', 'left', 'left', {'opacity': 0}], wait=False),
    MV(CHILDREN[1], ['through_on', {'speed': 5}, 'up', 'left', 'up', 'up', 'up', 'left', {'opacity': 0}], wait=False),
    MV(CHILDREN[2], ['through_on', {'speed': 5}, 'left', 'up', 'up', 'up', 'up', 'up', {'opacity': 0}], wait=False),
    MV(CHILDREN[3], ['through_on', {'speed': 5}, 'right', 'up', 'up', 'up', 'up', 'right', {'opacity': 0}], wait=False),
    MV(CHILDREN[4], ['through_on', {'speed': 5}, 'right', 'right', 'up', 'up', 'right', 'right', {'opacity': 0}], wait=False),
    MV(CHILDREN[5], ['through_on', {'speed': 5}, 'right', 'right', 'right', 'up', 'right', 'right', {'opacity': 0}]),
    {'wait': 10},
    # she turns, and sees Juno, and her eyebrows, which have rime in them, go up very slowly
    IF(EST, [], [S('pfm_juno_part("%s")' % JUNO), MV(JUNO, show('JUNO', 8) + ['through_on', 'right', 'up', 'through_off', 'turn_up'])]),
    MV(ANJA, ['down', 'turn_down', 'wait 40']),
    # ============================================================ comedy scene Ch11, "Toes"
    P('JUNO', 'happy', "Warden Sorrel! I'm Juno Hale, Warden of Verdance, and the Greenward bloc believes that sustainable Imprint stewardship—", '', JUNO),
    P('ANJA', 'neutral', "How many toes have you got, girl?", '', ANJA),
    P('JUNO', 'shocked', "...Ten?", 'question', JUNO),
    N('Anja', "Come back in February and tell me your policy."),
    P('JUNO', 'panic', "I had a second page!", '', JUNO),
    P('ANJA', 'smug', "Read it to the fish. They've nowhere to be.", '', ANJA),
    S('pfm_face("%s", :player)' % ANJA),
    P('ANJA', 'neutral', "You're the badge-hunter. The one with no colour.", '', ANJA),
    N('Anja', "I heard. Lake Hall's past the towers. Don't walk on the grey."),
    S('pfm_face("%s", "%s")' % (ANJA, JUNO)),
    N('Anja', "And you, Verdance. You want me to choose between my principles and my grandchildren's toes?"),
    N('Anja', "Easy choice. Toes. Every time. The heaters stay on."),
    # she goes; Juno watches her go
    MV(ANJA, ['through_on', 'right', 'up', 'up', 'up', 'up', 'right', 'up', 'up', 'up', {'opacity': 0}], wait=False),
    MV(JUNO, ['wait 20', 'turn_up', 'wait 50']),
    {'waitmove': True},
    IF(EST, [S('pfm_face("%s", :player)' % JUNO), {'wait': 10},
             N('Juno', "Oh. You came."),
             MV(JUNO, ['through_on', 'up', 'up', 'left', 'up', 'up', 'up', 'up', 'up', {'opacity': 0}]),
             S('pbSetSelfSwitch(%EV[Juno Hale]%, "A", true)')],                    # off toward the Keep without waiting
       [S('pfm_face("%s", :player)' % JUNO), S('pfm_face(:player, "%s")' % JUNO),
        P('JUNO', 'sad', "She's terrifying. I want her to like me so much.", '', JUNO)]),
    {'var': [STEP, 3]}]                                                            # the Lake Hall's doors open

LAKE_HALL_DOOR = [page([
    IF('$game_variables[@@CH11_STEP] >= 3 && pbRgssExists?("Data/Map310.rxdata")',
       [S("pbFadeOutIn do\n  $game_temp.player_new_map_id = 310\n  $game_temp.player_new_x = 10\n  $game_temp.player_new_y = 15\n"
          "  $game_temp.player_new_direction = 8\n  $scene.transfer_player\nend")],
       [S('pbSEPlay("Door slide", 70, 60)'), MV('player', ['dir_fix_on', 'backward', 'dir_fix_off']),
        IF('$game_variables[@@CH11_STEP] >= 3',
           [N('Lake Hall Attendant', "Not yet. The ice in the hall's still setting.")],
           [N('Lake Hall Attendant', "Hall's shut while the Warden's on the harbour ice with the children.")])])],
    trigger='touch', through=True)]


# ============================================================================================ 300 townsfolk (before the Thaw)
TAGE_DAY = [N('Tage', "Tower Three's running at a hundred and twelve percent. It's fine. It's within tolerance."),
            N('Tage', "The tolerance was raised in the spring. Everything's within tolerance if you raise the tolerance.")]
FISHER_DAY = [N('Fisher', "Thirty years I've cut holes. They close by morning. This one's been open since midsummer."),
              N('Fisher', "Fish come up to look at me. Fish shouldn't be curious.")]
FISHER_ROD = [N('Ice-Fisher', "Water's open everywhere. Might as well fish it."), S('pbReceiveItem(:SUPERROD)'), {'selfswitch': ['A', True]}]
TORSTEIN_DAY = [N('Old Torstein', "Eleven years I've fished this exact hole, friend. Eleven winters!"),
                N('Old Torstein', "Something's been nibbling my line since Tuesday. Never takes the hook. Patient fish. I respect it.")]
TORSTEIN_AFTER = [N('Old Torstein', "Something's moving under me. Fish, I expect.")]

def townsfolk_300():
    """Gemini's NPCs, in the script's words; nobody stands about between Gym 10 and the court (no side content then)"""
    return {
        'Technician Tage': [page(TAGE_DAY, 'NPC 18', 'right'), page([], cond=V(4))],
        'Harbour Ice-Fisher': [page(FISHER_DAY, 'NPC 20', 'down'), page([], cond=V(4)),
                               page(FISHER_ROD, 'NPC 20', 'down', cond=V(7)),
                               page([FISHER_ROD[0]], 'NPC 20', 'down', cond={'self': 'A'})],
        'Old Torstein': [page(TORSTEIN_DAY, 'NPC 10', 'down'), page([], cond=V(4)), page(TORSTEIN_AFTER, 'NPC 10', 'down', cond=V(7))],
        'Rimeholt Lake Hall Door (310)': LAKE_HALL_DOOR}


# ============================================================================================ 301 "Red and Climbing" (V132 4, night)
COMPANION = 'Companion (night)'
RED_AND_CLIMBING = [
    S('pfm_fade_out(20)'), {'heal': True},                                       # you sleep at the Center, on the guest bench
    MV('player', to(3, 12, 'turn_up')),
    {'wait': 40}, night(0), S('pfm_fade_in(30)'), night(10),
    # night; the Center's window rattles; somewhere a dog is barking and won't stop
    S('pbSEPlay("Anim/Wind1", 60, 70)\npfm_shake(1, 20, 6)'), {'wait': 16},
    S('3.times { pbSEPlay("Cries/HOUNDOUR", 50, 120) rescue nil; pbWait(0.6) }'), {'wait': 10},
    IF(EST, [
        # it's Anja at the door instead, coat over her nightshirt, pipe in her teeth, not lit
        MV(COMPANION, show('ANJA', 8) + to(12, 15, 'turn_up') + ['through_on', 'up', 'up', 'up'] + ['left'] * 8 + ['turn_left']),
        MV('player', ['turn_down']),
        P('ANJA', 'neutral', "Up. Boots. Now. Something's wrong with my towers and I want somebody who can walk on bad ice.", '', COMPANION)],
       [MV(COMPANION, show('JUNO', 8) + to(4, 12, 'turn_left')),
        # Juno is shaking your shoulder, in her coat and nightdress, her wreath crooked
        MV(COMPANION, [{'jump': [0, 0]}, {'jump': [0, 0]}]), MV('player', ['turn_down']),
        P('JUNO', 'panic', "\\PN. \\PN, get up.", 'exclaim', COMPANION),
        N('Juno', "The lamps on the towers. They've gone from red to white. Is that— is white normal? Nobody's out there. Why is nobody out there?")]),
    S('pfm_set(:ch11_night, true)'),
    S('Prismfall.checkpoint'),
    # fade; the harbour at night; the ice is wet, your boots splash where yesterday they rang
    S('pfm_fade_out(24)'),
    {'transfer': {'map': 300, 'x': 28, 'y': 29, 'dir': 'up'}}]

def events_301():
    return [walk_on(COMPANION, 0, 1)]

# "Red and Climbing" plays when you lie down on the Center's guest bench (Gemini's "Guest Rest Bench", the PC
# redesign of 2026-12) after Gym 10 and before the Thaw: the script's "autorun on sleeping at 301 with V132 == 4".
def bench_pages(spec_events, name):
    e = next(e for e in spec_events if e.get('name') == name)
    own = {k: v for k, v in e['pages'][0].items() if k != 'story'}
    sleep = page([IF('pfm_get(:ch11_night) || $game_switches[@@CH11_THAW]', own['commands'],
                     [{'choices': ['Rest here tonight.', 'Not yet.'], 'cancel': 2,
                       'branches': [RED_AND_CLIMBING, []]}])])
    return [dict(copy.deepcopy(own)), dict(sleep, cond=V(4)), dict(copy.deepcopy(own), cond=V(5))]

# the Center's screen on the third day
SCREEN_301 = {'Accord Broadcast Screen': [page(["◆ ISENMAR AND ASHKAAR AT WAR ◆"], cond=V(8))]}

# 301's Circular: Marisol's post and Rook's (Gemini's clerk, the script's words); Valen's reply if the PC let Juno send
# :warn_both from Frostfang; Wenlow's letter after the court (S174, the hook of "The Doctor's Cell").
CLERK = 'Gale Post Clerk'
CIRCULAR = [N('Gale Post Clerk', "Gale Post — Rimeholt Harbour Relay! Here's the latest Wardens' Circular off the line:"),
            '"EBB GUILD VOTES TO STRIKE IF THE THANE\'S LEVY COMES DOWN THE ROAD. If you\'re a Warden and you\'ve got sleds, don\'t lend them to a war." — Marisol',
            '"Rotom says hi." — Rook',
            IF("pf_choice(:war_warning) == :warn_both", [
                N('Gale Post Clerk', "And one reply to Warden Hale's from Frostfang. In the Sovereign's own hand."),
                P('VALEN', 'neutral', "Received, Warden Hale. Both crowns have it from me as well."),
                N('Valen', "Thank you for looking.")]),
            {'selfswitch': ['A', True]}]
WENLOW = ["A letter on the Circular board, in a child's careful capitals:",
          '"DR CORVIN WAS ARRESTED UNDER THE MANDATE FOR TREATING HOLLOW PEOPLE. THEY HAVE HIM ON A BARGE ON LAKE SALLOW. HE SAID NOT TO TELL YOU. I AM TELLING YOU." — WENLOW',
          SW('DOCTORS_CELL_QUEST'), {'selfswitch': ['B', True]}]
def clerk_pages():
    return [page(CIRCULAR, 'NPC 14', 'right'),
            page([N('Gale Post Clerk', "Airship mail from Skyreach meets our sled-relays out at Anchorhold on the Mast Glacier. Stay warm out there!")],
                 'NPC 14', 'right', cond={'self': 'A'}),
            page(WENLOW, 'NPC 14', 'right', cond=V(7)),
            page([N('Gale Post Clerk', "The child's letter's still pinned up. Nobody's had the heart to take it down.")], 'NPC 14', 'right', cond={'self': 'B'})]


# ============================================================================================ 300 the Thaw night
TAGE_N = 'Tage (console)'
def say_c(juno, anja=None, expr='neutral', emote=''):
    """a line of the night companion: Juno, or Anja when Juno is estranged (None = cut)"""
    j = P('JUNO', expr, juno, emote, COMPANION)
    if anja is None: return IF('!' + EST, [j])
    return IF(EST, [P('ANJA', expr, anja, emote, COMPANION)], [j])

CONSOLE = [
    MV('player', to(28, 29, 'turn_up')),
    IF(EST, [MV(COMPANION, show('ANJA', 8) + to(27, 29, 'turn_up'))], [MV(COMPANION, show('JUNO', 8) + to(27, 29, 'turn_up'))]),
    night(0), S('pfm_fade_in(0)'), night(30),
    # the ice is wet; your boots splash where yesterday they rang
    MV('player', ['up', {'se': 'Anim/Water1'}, 'up', {'se': 'Anim/Water1'}], wait=False),
    MV(COMPANION, ['up', 'up', 'turn_right']), {'waitmove': True},
    # Tage at the console in the tower's hut, alone, in a coat over pyjamas; every number on the screen is red
    MV(TAGE_N, show('NPC 18', 8)), {'wait': 20},
    MV(TAGE_N, ['turn_down']),
    N('Tage', "Don't— don't touch anything. I'm— it's fine. It's a spike."),
    N('Tage', "Tower Three's been spiking all week, it comes back down, it always comes back down."),
    S('pbSEPlay("Voltorb Flip mark", 70, 60) rescue nil\npfm_flash(255, 40, 40, 6, 90)'),
    "DRAW 141% · 148% · 155% · ICE LOAD: — · — · —",
    MV(TAGE_N, ['turn_up']),
    N('Tage', "The ice load sensor stopped answering an hour ago."),
    N('Tage', "I thought it was the cold. It's built for cold."),
    IF(EST, [P('ANJA', 'neutral', "Wake the city.", '', COMPANION)], [P('JUNO', 'neutral', "Wake the city.", '', COMPANION)]),
    MV(TAGE_N, ['turn_down']),
    N('Tage', "I can't, I need authorisation from—"),
    IF(EST, [P('ANJA', 'angry', "I'm the Warden of this lake. That's authorisation.", '', COMPANION)],
            [P('JUNO', 'angry', "I'm a Warden. That's authorisation. WAKE THE CITY.", '', COMPANION)]),
    # his hand hovers over a big brass lever under a glass cap; he breaks the glass (estranged: Anja breaks it herself)
    IF(EST, [MV(COMPANION, ['turn_up', 'wait 10'])], [MV(TAGE_N, ['turn_up', 'wait 24'])]),
    S('pbSEPlay("Glass Shatter Burst", 70, 110)'), {'wait': 16},
    # a horn, long and low, from every tower at once; lights come on across Rimeholt, one window, ten, a hundred
    S('pbSEPlay("Ferry Foghorn", 100, 55)'), {'wait': 30},
    S('pfm_tone(-80, -72, -36, 50, 12)'), {'wait': 8}, S('pfm_tone(-64, -56, -30, 40, 12)'), {'wait': 8},
    S('pfm_tone(-44, -40, -20, 30, 16)'), {'wait': 40},
    # then, under the horn, another sound: deep, everywhere, coming up through your feet. The ice singing.
    S('pbSEPlay("Anim/Earth4", 90, 45)\npfm_shake(2, 6, 40)'), {'wait': 30},
    S('pbSEPlay("Anim/Ice8", 70, 40)'), {'wait': 50},
    MV('player', ['turn_down']), MV(COMPANION, ['turn_down']),
    S('pfm_set(:ch11_night, :horn)'),
    {'selfswitch': ['B', True]},
    # off the tower platform toward the lower town (309: "the ice goes")
    S('pfm_fade_out(16)'),
    {'transfer': {'map': 309, 'x': 37, 'y': 16, 'dir': 'left'}}]

# --- "Securing the Lattice" (the partner battle) and "It's Proof" (GO_THIN_ICE): back on the platform stair once the ice
# has gone on 309 (S128 CH11_THAW, V107 = 1 set there)
OFF_A, OFF_B, CART = 'Directorate Officer (stair)', 'Directorate Officer (cart)', 'Lattice handcart'
PARTNER_END = S('pbDeregisterPartner rescue ($PokemonGlobal.partner = nil)')
LATTICE = [
    S('pfm_fade_out(10)'),
    MV('player', to(28, 27, 'turn_right')),
    IF(EST, [MV(COMPANION, show('ANJA', 4) + to(27, 27, 'turn_right'))], [MV(COMPANION, show('JUNO', 4) + to(27, 27, 'turn_right'))]),
    MV(OFF_A, show(OFFICER, 4) + to(32, 27, 'turn_left')), MV(OFF_B, show(OFFICER, 4) + to(32, 26, 'turn_left')),
    MV(CART, show('pf_minecart', 4) + to(33, 26, 'turn_left')),
    S('pfm_tone(-44, -40, -20, 30, 0)'), S('pfm_fade_in(0)'), S('pfm_tone(-44, -40, -20, 30, 16)'),
    # on the tower platform's stair, two Directorate officers with a handcart full of steel cases; one holds up a hand
    MV(OFF_A, ['left', 'left', 'turn_left']),
    N('Directorate Officer', "Platform's closed. Lattice asset recovery."),
    N('Directorate Officer', "Go back to the shelters."),
    say_c("There are people in the WATER.", None, 'angry'),
    N('Directorate Officer', "And there are forty million crowns of Prism equipment on this platform, Warden, and our orders are very clear about which one we're here for."),
    N('Directorate Officer', "Step back, or be stepped back."),
    IF(EST, [S('pbRegisterPartner(:LEADER_ANJA, "Anja", 1)'),
             P('ANJA', 'angry', "My lake. My city. My platform. With me, southerner.", '', COMPANION)],
            [S('pbRegisterPartner(:RIVAL_JUNO, "Juno", Prismfall::Rival.version_for(5))'),
             P('JUNO', 'angry', "\\PN. With me.", '', COMPANION)]),
    S('setBattleRule("double")\nsetBattleRule("fieldChange", [2, :WATER_SURFACE, "The ice under the battlefield gives way!"])'),
    IF('TrainerBattle.start(:MERIDIAN_DIRECTORATE, "Ostrander", 11, :MERIDIAN_DIRECTORATE, "Vell", 11)', [
        PARTNER_END,
        # the handcart goes over the edge of the stair into the black water, cases and all
        MV(CART, ['through_on', {'speed': 4}, 'right', 'down', {'opacity': 128}, 'down', {'opacity': 0}], wait=False),
        S('pbWait(0.5)\npbSEPlay("Anim/Water5", 90, 70)\npfm_shake(2, 14, 8)'), {'wait': 20},
        MV(OFF_B, ['turn_right', 'wait 40']),                                   # one of them watches it go
        MV(OFF_A, ['turn_down', 'wait 20']),                                    # and sits down on the stair, helmet off
        N('Directorate Officer', "It's not my equipment."),
        N('Directorate Officer', "I don't even know what's in them."),
        {'var': [STEP, 5]},
        {'jump_label': 'proof'}],
       [PARTNER_END, {'exit': True}]),                                            # LOSE: whiteout; the night restarts here
    {'label': 'proof'},
    # ============================================================ "It's Proof" (the platform shakes)
    S('pbSEPlay("Anim/Earth3", 80, 60)\npfm_shake(3, 10, 20)'),
    MV(TAGE_N, show('NPC 18', 2) + to(29, 26, 'turn_down')),
    MV(TAGE_N, [{'speed': 5}, 'down', 'turn_down']),                              # out of the hut, stops dead at the stair
    S('pfm_face(:player, "%s")' % TAGE_N),
    N('Tage', "The core! The data core, I've— no, this is the cache, the core's still in the rack, it's got everything, every reading, every override, who raised the tolerance, it's PROOF—"),
    N('Tage', "Please. Please, I can't— my legs won't— it's two steps. It's right inside the door."),
    N('Tage', "It'll prove who's to blame. It'll prove it wasn't us. It wasn't ME."),
    # through the hut door, the rack; a green light on it; two steps; the ice round the hut is grey and humming
    S('pfm_flash(60, 255, 120, 10, 60)\npbSEPlay("Anim/Ice1", 50, 40)'), {'wait': 20},
    {'label': 'proof_choice'},
    CH(["Go back for it.", "Pull Tage off the platform. Leave it."], [
        ["The hut's on the grey ice. Go in anyway?",
         CH(["Go in.", "No."], [
             [MV('player', ['through_on', 'up', {'se': 'Anim/Ice1'}, 'wait 6', 'right', 'turn_up']),      # (28, 26) -> (29, 26)      # two steps; your hand on the core
              S('pfm_flash(60, 255, 120, 8, 120)'), {'wait': 20},
              # the ice remembers your weight; the floor goes. The hut, the rack, the green light, and you
              S('pbSEPlay("Field Shatter", 90, 60)\npfm_shake(4, 16, 12)'),
              MV('player', [{'opacity': 160}, 'wait 4', {'opacity': 80}, 'wait 4', {'opacity': 0}], wait=False),
              S('pbSEPlay("Anim/Water5", 100, 50)'), S('pfm_tone(-140, -110, -40, 120, 20)'),
              # above you, very far up, a white square that was the door; it gets smaller
              S('pfm_flash(255, 255, 255, 30, 60)'), {'wait': 40}, S('pfm_fade_out(40)'),
              S('Prismfall.game_over(:GO_THIN_ICE)'), {'exit': True}],
             [{'jump_label': 'proof_choice'}]], cancel=2)],
        [MV('player', ['turn_up'], wait=False), MV(COMPANION, ['through_on', 'up', 'turn_right', 'through_off']),
         # you get him by the scarf; Juno by the coat. He's still holding the cache.
         MV(TAGE_N, ['through_on', 'down', 'down', 'turn_up', 'through_off'], wait=False), MV('player', ['down', 'turn_up']),
         {'waitmove': True},
         # behind you the hut leans, and leans, and goes into the lake with a long hiss of steam
         S('pbSEPlay("Mining collapse", 80, 60)\npfm_shake(3, 8, 24)'), {'wait': 24},
         S('pbSEPlay("Anim/Fire2", 80, 50)\npbSEPlay("Anim/Water5", 90, 60)'), {'wait': 10},
         S('pfm_flash(60, 255, 120, 20, 50)'), {'wait': 30},                     # the green light goes down like a coin
         MV(TAGE_N, ['turn_down']),
         N('Tage', "That was everything."),
         N('Tage', "That was everything that happened."),
         say_c("You're everything that happened.", None, 'neutral'),
         IF('!' + EST, [N('Juno', "You saw it. Remember it.")]),
         MV(TAGE_N, ['turn_down']), S('pfm_face("%s", :player)' % TAGE_N),         # he presses the little cylinder into your hands
         N('Tage', "You keep it. They'll search me. They won't search a guest."),
         ITEM('TOWERCACHE', 1, 'Tower Cache')]], cancel=0),
    MV(OFF_A, [{'opacity': 0}], wait=False), MV(OFF_B, [{'opacity': 0}], wait=False),
    {'selfswitch': ['A', True]},
    # the platform shakes; back down to the harbour edge on 309 ("The Lake Breathes")
    S('pfm_fade_out(20)'),
    {'transfer': {'map': 309, 'x': 21, 'y': 17, 'dir': 'down'}}]

# --- the tower-four platform and Kyogre: once 309's sprint (the puzzle engineer's) has set pfm :ch11_sprint and walked
# the player onto the platform. Kyogre's eye and the breathing are 309's (:CH11_RETHINK); this is the ladder and the boss.
PLATFORM = [
    S('pfm_fade_out(10)'),
    MV('player', to(39, 34, 'turn_up')),
    IF(EST, [], [MV(COMPANION, show('JUNO', 2) + to(40, 33, 'turn_down'))]),
    MV('Anja (ladder)', show('ANJA', 2) + to(38, 33, 'turn_down')),
    MV('Platform child 1', show('NPC 02', 2) + to(37, 34, 'turn_down')), MV('Platform child 2', show('NPC 26', 2) + to(41, 34, 'turn_down')),
    S('pfm_tone(-60, -54, -26, 40, 0)'), S('pfm_fade_in(0)'), S('pfm_tone(-60, -54, -26, 40, 16)'),
    # steel, on piles that go down into the bedrock; children in fur hoods lying flat, the way they were taught; Anja
    # at the ladder hauling people up by their collars, one after another
    MV('Anja (ladder)', ['turn_down', 'wait 8', {'jump': [0, 0]}, 'wait 8', 'turn_left', 'wait 8', 'turn_down']),
    MV('Platform child 1', ['turn_left', 'wait 10', 'turn_down'], wait=False),
    P('ANJA', 'neutral', "Good. You ran.", '', 'Anja (ladder)'),
    N('Anja', "Now help from here."),
    # the water at the platform's edge rises again, and doesn't sigh out: a hill of black water with the eye in it, and
    # rain from a clear sky, warm and heavy, on a frozen sea at midnight
    S('pbSEPlay("Anim/Water5", 100, 40)\npfm_shake(2, 4, 50)'), {'wait': 30},
    S('pbSEPlay("Anim/Earth4", 90, 40)'), S('pfm_tone(-70, -60, -10, 50, 20)'),
    S('$game_screen.weather(:HeavyRain, 9, 20) rescue nil'), {'wait': 40},
    IF('Prismfall::Bosses.wild_battle(:KYOGRE_ISENMAR)', [
        IF('(Prismfall::Bosses.last_result || {})[:result] == :calmed', [
            # the scar is warm as a hand; white-gold light through your wet coat, between your fingers, in the rain
            S('pbSEPlay("Anim/Saint7", 70, 70)\npfm_glow(70, 62, 30, 30, 40)'),
            # the great eye looks at it, then at you; then it closes, the hill of water goes down; the rain stops here and
            # goes on out east, a grey wall walking away across the ice
            {'wait': 40}, S('pbSEPlay("Anim/Water2", 80, 50)'),
            S('$game_screen.weather(:Rain, 4, 60) rescue nil'), {'wait': 50}, S('$game_screen.weather(:None, 0, 80) rescue nil'),
            'FIELD NOTES: "It looked at me as if I were very small and very familiar."'],
           [# Kyogre goes under. Not beaten: tired. The water closes over the eye like a lid. The rain moves east.
            S('pbSEPlay("Anim/Water5", 80, 45)'), {'wait': 40},
            S('$game_screen.weather(:Rain, 5, 80) rescue nil'), {'wait': 60}, S('$game_screen.weather(:None, 0, 120) rescue nil'),
            "FIELD NOTES: \"It went back down. I don't think I won. I think it decided I wasn't worth staying up for.\""]),
        SW('CH11_KYOGRE_DONE'), {'var': [STEP, 6]},
        S('pfm_set(:ch11_night, nil)'),
        S('pfm_fade_out(40)'),                                                       # to dawn on Net Row (314)
        *[MV(n, [{'opacity': 0}], wait=False) for n in (COMPANION, 'Anja (ladder)', 'Platform child 1', 'Platform child 2')],
        {'selfswitch': ['B', True]},
        {'transfer': {'map': 314, 'x': 8, 'y': 14, 'dir': 'left'}}],
       [{'exit': True}])]                                                             # LOSE: whiteout; restarts here


# ============================================================================================ 300 the third day (7 -> 8)
HOST = ['Host %d' % i for i in range(1, 5)]
COLUMN = ['Column family %d' % i for i in range(1, 4)]
CROWD = ['Screen crowd %d' % i for i in range(1, 4)]
JUNO_COL = 'Juno (column)'
THIRD_DAY = [
    S('pfm_fade_out(16)'),
    MV('player', to(10, 16, 'turn_up')),
    *[MV(c, show(s, 8) + to(x, 16, 'turn_up')) for c, s, x in zip(CROWD, ('NPC 20', 'NPC 23', 'NPC 21'), (8, 11, 12))],
    S('$game_screen.weather(:None, 0, 0) rescue nil'), S('pfm_tone(-8, -10, -4, 30, 0)'), S('pfm_fade_in(0)'),
    S('pfm_tone(-8, -10, -4, 30, 20)'),
    # morning of the third day; the rain has stopped over Rimeholt at last. Out east, a grey wall three days thick.
    # Every screen in the harbour is on; a crowd under each one, in the cold.
    S('pfm_screens(2)'),
    N('Newsreader', "—catastrophic flooding in the western dunes of Ossaria, where, we can now confirm, the forward camps of the Ashkaar legions have been—"),
    S('pfm_screens(1)'),
    N('Dominar Hrothgar Ashfall', "Isenmar sent its sea-beast against my soldiers sleeping in their tents. Four hundred of my sons drowned on dry land. The Thane will answer for every one."),
    S('pfm_screens(1)'),
    P('EIRIK', 'angry', "My city is under the lake because Ashkaar closed the passes and stopped our heat. Ashkaar starved Rimeholt, and the lake ate what was left. Ashkaar will answer for it."),
    S('pfm_screens(1)'),
    P('VOSS', 'happy', "Meridian deeply regrets the hostilities."),
    N('Voss', "As a neutral partner to every crown in the Accord, the Fellowship stands ready to provide logistics, heat and medical support to both parties, on equal terms, for as long as they're needed."),
    S('pfm_screens(3)'),
    "◆ ISENMAR AND ASHKAAR AT WAR ◆",
    {'wait': 60},                                                                   # nobody in the crowd says anything
    # down the road, east, the Thane's host is already moving: war-sleds, harpooners, skalds with horns
    S('pbSEPlay("Ferry Foghorn", 70, 80)'),
    *[MV(h, ['wait %d' % (i * 10)] + show(s, 6) + ['through_on'] + ['right'] * 22 + [{'opacity': 0}], wait=False)
      for i, (h, s) in enumerate(zip(HOST, ('trainer_HARPOONER', 'trainer_ISENMAR_SOLDIER_M', 'trainer_ISENMAR_SOLDIER_F', 'NPC 22')))],
    {'wait': 90}, S('pbSEPlay("Ferry Foghorn", 50, 70)'), {'wait': 60},
    S('pfm_fade_out(16)'),
    *[MV(c, [{'opacity': 0}], wait=False) for c in CROWD],
    MV('player', to(23, 33, 'turn_down')),
    S('pfm_fade_in(16)'),
    # south, at the Icewall Gate, the other column: families with everything they own on hand-sleds
    *[MV(f, ['wait %d' % (i * 12)] + show(s, 2) + ['through_on'] + ['down'] * 8 + [{'opacity': 0}], wait=False)
      for i, (f, s) in enumerate(zip(COLUMN, ('NPC 11', 'NPC 03', 'NPC 17')))],
    {'wait': 50},
    IF(EST, [
        # Juno is at the head of the column and sees the PC across the gate. She lifts a hand. She doesn't come over.
        MV(JUNO_COL, ['turn_up', 'wait 30', {'jump': [0, 0]}, 'wait 30', 'turn_down', 'through_on', 'down', 'down', 'down', {'opacity': 0}])],
       [S('pfm_face("%s", :player)' % JUNO_COL),
        P('JUNO', 'neutral', "Both ways at once.", '', JUNO_COL),
        N('Juno', "Like the Ebb."),
        N('Juno', "I'm going with them to the border."),
        N('Juno', "Somebody has to stand there with a Warden's sash on while the Thornguard count."),
        N('Juno', "Then I'll come and find you. Wherever you are."),
        P('JUNO', 'sad', "Don't do anything brave without me.", '', JUNO_COL),
        MV(JUNO_COL, ['turn_down', 'through_on', 'down', 'down', 'down', {'opacity': 0}])]),
    {'var': ['WAR_STATE', 2]}, {'var': [STEP, 8]},
    *quest('Walk the column south as far as Ebbmouth. Then back north, east on the Sled-Road, to Anchorhold and the airships.')]


def events_300(spec_events):
    g = {e['name']: e for e in spec_events}
    out = [
        at(ev('When the Lake Breathes', page([]), page(DRILL, cond=V(2), trigger='autorun'), page([], cond=V(3))), 1, 0),
        at(ev(ANJA, page([N('Anja', "What do you do when the ice sings?")], 'ANJA', 'right'), page([], cond=V(3))), 18, 30),
        at(ev(JUNO, page([], through=True), page([P('JUNO', 'sad', "She's terrifying. I want her to like me so much.", '', JUNO)], 'JUNO', 'up', cond=V(3)),
              page([], cond={'self': 'A'}), page([], cond=V(4))), 25, 33),
        *[at(ev(c, page([], KIDS[i], 'up'), page([], cond=V(3))), 19 + i, 31) for i, c in enumerate(CHILDREN)],
        # the night (V132 4): Red and Climbing (301) sets pfm :ch11_night and walks you here
        at(ev('Tower Two Console', page([]), dict(watcher('ch11_night'), cond=V(4)), page(CONSOLE, cond={'self': 'A'}, trigger='autorun'),
              page([], cond={'self': 'B'}), page([], cond=V(5))), 2, 0),
        walk_on(COMPANION, 27, 30), walk_on(TAGE_N, 29, 26),
        at(ev('Securing the Lattice', page([]), page(LATTICE, cond=V(4, switch='CH11_THAW'), trigger='autorun'),
              page([], cond={'self': 'A'}), page([], cond=V(5))), 3, 0),
        walk_on(OFF_A, 35, 27), walk_on(OFF_B, 32, 26), walk_on(CART, 33, 26),
        at(ev('Tower Four Platform', page([]), dict(watcher('ch11_sprint'), cond=V(5)), page(PLATFORM, cond={'self': 'A'}, trigger='autorun'),
              page([], cond={'self': 'B'}), page([], cond=V(6))), 4, 0),
        walk_on('Anja (ladder)', 38, 33), walk_on('Platform child 1', 37, 34), walk_on('Platform child 2', 41, 34),
        # the third day: Juno at the head of the south column (talk to her)
        actor(JUNO_COL, 23, 35, 'JUNO', 'up', THIRD_DAY, V(7), V(8)),
        *[walk_on(c, 9 + i, 18) for i, c in enumerate(CROWD)],
        *[walk_on(h, 4 + i, 20) for i, h in enumerate(HOST)],
        *[walk_on(f, x, 30) for f, x in zip(COLUMN, (21, 22, 25))]]
    return out


def night_pages(spec_events, names):
    """Gemini's other harbour folk are indoors from the badge to the court, and back after it"""
    out = {}
    for e in spec_events:
        if e.get('name') not in names: continue
        base = {k: v for k, v in e['pages'][0].items() if k != 'story'}
        out[e['name']] = [page([], cond=V(4)), dict(copy.deepcopy(base), cond=V(7))]
    return out


# ============================================================================================ 304 the Sled Market
SLED_WRIGHT = [page([IF('$game_variables[@@WAR_STATE] >= 2',
                        [N('Sled-Wright', "Half my stalls are shuttered under wartime rationing — every ash-wood runner we cut goes straight east to Skaldfast.")],
                        [N('Sled-Wright', "The Thane's buying every war-sled in the city. 'Just in case.'"),
                         N('Sled-Wright', "Just in case what, I said. He said 'just in case.'")])], 'NPC 20', 'down')]
STAGE_304 = {"Hoarwood Furrier: Birchwood's dear this winter, and nobody in Rimeholt's buying it because everyone's got Meridian's towers.":
                 [N('Hoarwood Furrier', "Wood's dear this year. Nobody's buying it. Everyone's got the towers.")]}


# ============================================================================================ 306 the Mead Hall: Eirik
EIRIK_HALL = 'Thane Eirik (Mead Hall)'
MEAD_HALL = [
    # a long hall like the inside of a ship, a fire down the middle, whale jaws for rafters; at the end a big tired man
    # with a grey beard plaited in two, signing papers one after another without reading them
    S('3.times { pbSEPlay("GUI storage put down", 50, 120); pbWait(0.5) }'),
    S('pfm_face("%s", :player)' % EIRIK_HALL),
    P('EIRIK', 'neutral', "Warden Hale's friend. Sit. Eat something.", '', EIRIK_HALL),
    N('Eirik', "Everyone who comes in here wants a thing and nobody eats."),
    N('Eirik', "I'll tell you what I tell all the southerners."),
    N('Eirik', "Ten years ago a winter killed four hundred people in this city."),
    N('Eirik', "Old people. Babies."),
    N('Eirik', "I buried them on the ice because the ground was too hard to dig."),
    N('Eirik', "Then Meridian came with the towers, and nobody has died of cold in Rimeholt in eight years. You can say what you like about Meridian. I will sign whatever they put in front of me, as long as nobody dies of cold."),
    MV(EIRIK_HALL, ['turn_down', 'wait 20']), S('pbSEPlay("GUI storage put down", 50, 120)'),     # signing another paper
    P('EIRIK', 'sad', "And now Ashkaar has closed the passes, and the forge-heat doesn't come up the pipe from Cindervault any more, so my towers run on the lake. Meridian says the lake can take it.", '', EIRIK_HALL),
    N('Eirik', "My sister says the lake can take it. So the lake can take it."),
    IF('pf_choice(:ch8_caldera) == :shutdown', [
        N('Eirik', "And Cindervault shut its tap anyway. Somebody down there decided my city could do without. They were right, it turns out. We did without, by drinking the lake.")]),
    {'selfswitch': ['A', True]}]

def events_306():
    refugees = [('Refugee 1', 8, 16, 'NPC 11', 'right'), ('Refugee 2', 22, 16, 'NPC 03', 'left'), ('Refugee 3', 24, 12, 'NPC 02', 'left'),
                ('Refugee 4', 6, 12, 'NPC 17', 'right')]
    return [at(ev(EIRIK_HALL, page(MEAD_HALL, 'EIRIK', 'down', trigger='touch'),
                  page([N('Eirik', "Sit. Eat something. Everyone who comes in here wants a thing and nobody eats.")], 'EIRIK', 'down', cond={'self': 'A'}),
                  page([], cond={'switch': 'CH11_THAW'})), 13, 9)] + \
           [at(ev(n, page([]), page([], s, d, cond=V(6))), x, y) for n, x, y, s, d in refugees]   # the lower town's families, after the Thaw


# ============================================================================================ 307 the court (6 -> 7)
EIRIK = 'Thane Eirik Sorrel'                                                       # Gemini's, on the whale-jaw seat
ANJA_C, DELEGATE, TAGE_C = 'Anja (court)', 'Meridian Envoy', 'Tage (court)'
COURT = [
    MV('player', ['up', 'up', 'up', 'up']),
    # the hall is full: fishers in wet furs, skalds, the Meridian delegate in a dry coat, Directorate officers by the doors.
    # Eirik on the whale-jaw seat; he hasn't slept. Anja alone in the middle of the floor.
    {'wait': 20},
    P('EIRIK', 'angry', "Two hundred and six.", '', EIRIK),
    N('Eirik', "That is how many of my people are not in their beds this morning."),
    N('Eirik', "Some of them are in other people's beds. Some of them are under the lake."),
    MV(DELEGATE, ['left', 'turn_up']),
    N('Meridian Delegate', "Your Majesty, Meridian Heat Services extends its deepest sympathy."),
    N('Meridian Delegate', "The towers operated within the tolerances agreed with your Warden."),
    N('Meridian Delegate', "Responsibility for the—"),
    N('Eirik', "Did you know?"),                                                  # to Anja, not looking at the delegate
    {'wait': 50},                                                                 # Anja doesn't answer. Eirik looks at you.
    S('pfm_face("%s", :player)' % EIRIK),
    P('EIRIK', 'neutral', "You were on the platform. With the technician.", '', EIRIK),
    N('Eirik', "My sister says you saw his console before the ice went."),
    N('Eirik', "Tell me what you saw."),
    # in your bag, Tage's cache; in Tage's head, every number; Anja is looking at the floor
    MV(ANJA_C, ['turn_down', 'wait 30']), MV(TAGE_C, ['turn_up']),
    CH(["Tell the court what the console showed. Every number.", "Say nothing. Let her answer."], [
        [S('pf_choose(:ch11_anja, :expose)'),
         # you say it: the draw at 155%, the sensor dead an hour, the tolerance raised in the spring, the monthly readings
         # signed in the Warden's hand. Tage stands up at the back when you say his name.
         {'wait': 30}, MV(TAGE_C, ['up', 'turn_up']),
         N('Tage', "Yes. That's right. I'll swear to it."),
         {'wait': 40},                                                            # the hall goes very quiet
         P('EIRIK', 'sad', "...Anja.", 'dots', EIRIK),
         MV(ANJA_C, ['turn_up']),
         P('ANJA', 'neutral', "It's true. All of it. I read them.", '', ANJA_C),
         P('EIRIK', 'angry', "Then hear me.", '', EIRIK),
         N('Eirik', "My sister is stripped of her honours, her seat at this table, and her name on the harbour wall."),
         N('Eirik', "Wardens can't be unmade by kings."),
         N('Eirik', "But I can make sure no Isenmar hall ever opens its door to her again."),
         S('pfm_face("%s", "%s")' % (EIRIK, DELEGATE)),
         N('Eirik', "And Meridian."),
         N('Eirik', "Meridian, who wrote \"within tolerance\" on two hundred and six graves."),
         N('Eirik', "You'll hear from my lawyers. You'll hear from every hall on this coast."),
         # the delegate leaves; nobody stops him; nobody bows
         MV(DELEGATE, ['through_on', 'down', 'down', 'down', 'left', 'left', 'left', 'down', 'down', {'opacity': 0}]),
         # Anja walks out past you; she doesn't look at you; at the door she stops
         MV(ANJA_C, ['through_on', 'right', 'down', 'down', 'down', 'down', 'left', 'down', 'down', 'turn_down']),
         P('ANJA', 'neutral', "You did right. I'd have done the same.", '', ANJA_C),
         N('Anja', "I'll never forgive you for it. Both of those."),
         MV(ANJA_C, ['down', {'opacity': 0}])],
        [S('pf_choose(:ch11_anja, :let_confess)'),
         S('pfm_face(:player, "%s")' % ANJA_C), {'wait': 40},                    # the hall looks at you looking at Anja
         MV(ANJA_C, ['turn_up']),                                                 # she lifts her head
         P('ANJA', 'neutral', "I knew.", '', ANJA_C),
         N('Anja', "Every month. The ice load and the draw."),
         N('Anja', "I read them, brother, and I signed them, and I told you the lake could take it. I told you because the babies were warm and I wanted them to stay warm."),
         N('Anja', "I'd tell you again if it was last winter."),
         P('ANJA', 'angry', "But it isn't last winter.", '', ANJA_C),
         S('pfm_face("%s", "%s")' % (ANJA_C, DELEGATE)),                          # she turns to the delegate
         N('Anja', "Meridian Heat Services wrote \"within tolerance\" on that letter every month."),
         N('Anja', "Your tolerance. Your towers. Your lake, you thought."),
         N('Anja', "It's mine. Get out of my hall."),
         MV(DELEGATE, ['turn_up', 'wait 30']), {'wait': 30},                       # he looks at the Thane; the Thane says nothing at all
         MV(DELEGATE, ['through_on', 'down', 'down', 'down', 'left', 'left', 'left', 'down', 'down', {'opacity': 0}]),
         {'wait': 40},
         P('EIRIK', 'sad', "...Sit down, Anja. Sit by me.", '', EIRIK),
         N('Eirik', "We've a city to move."),
         # on her way to the seat she passes you, and puts a hand on your shoulder for one second, hard, like a vice
         MV(ANJA_C, ['through_on', 'down', 'down', 'left', 'turn_right', 'wait 20']),
         S('pbSEPlay("Player bump", 60, 70)\npfm_shake(1, 20, 4)'),
         MV(ANJA_C, ['up', 'up', 'up', 'up', 'up', 'up', 'turn_down', 'through_off'])]], cancel=0),
    # either way Anja breaks with Meridian publicly. The evacuation order:
    S('pfm_face("%s", :player)' % EIRIK), MV(EIRIK, ['turn_down']),
    P('EIRIK', 'neutral', "Martial law, from this hour.", '', EIRIK),
    N('Eirik', "The lower town is gone. The upper town won't hold another freeze on this much water."),
    N('Eirik', "Every family south of the second tower goes south."),
    N('Eirik', "Over Frostfang, down the Icecutters' Haul, into Elowen, to my cousins in the Hoarwood and wherever the Queen will have them."),
    N('Eirik', "Warden Hale. You'll walk with them."),
    N('Eirik', "The Thornguard will want to count them at the border, and they'll count them slower if there's no Warden of Elowen standing there."),
    MV('Juno (court)', show('JUNO', 8) + ['through_on', 'up', 'up', 'turn_up']),   # at the back of the hall
    P('JUNO', 'neutral', "I'll go. Of course I'll go.", '', 'Juno (court)'),
    IF("pf_choice(:war_warning) == :warn_isenmar", [
        P('EIRIK', 'neutral', "And you. Your letter from Frostfang came to my hand last night, two hours before the horn. Fifty fires on Ossarian sand.", '', EIRIK),
        N('Eirik', "My generals said nonsense. They are not saying nonsense this morning.")]),
    IF("pf_choice(:war_warning) == :warn_both", [
        P('EIRIK', 'neutral', "The Sovereign's letter reached me with your Warden's name on it.", '', EIRIK),
        N('Eirik', "Every hall has it. Ashkaar has it."),
        N('Eirik', "So the Dominar can't say he wasn't seen. Good. Let him be seen.")]),
    IF("pf_choice(:war_warning) == :warn_ashkaar", [
        P('EIRIK', 'neutral', "And there's a rumour from the pass that someone told an Ashkaar rider his camps had been spotted.", '', EIRIK),
        N('Eirik', "If I find out who, I'll thank them for nothing.")]),
    # :silent: he doesn't mention the sands. Nobody does. Nobody knows.
    S('pfm_fade_out(24)'),
    *[MV(n, [{'opacity': 0}], wait=False) for n in (ANJA_C, TAGE_C, 'Juno (court)')],
    {'var': [STEP, 7]},
    S('pfm_fade_in(24)')]

def events_307():
    folk = [('Court officer 1', 7, 19, OFFICER, 'up'), ('Court officer 2', 17, 19, OFFICER, 'up'),
            ('Court officer 3', 4, 15, OFFICER, 'right'), ('Court officer 4', 20, 15, OFFICER, 'left'),
            ('Court fisher 1', 5, 13, 'NPC 20', 'right'), ('Court fisher 2', 19, 13, 'NPC 21', 'left'),
            ('Court skald 1', 6, 17, 'NPC 22', 'up'), ('Court skald 2', 18, 17, 'NPC 17', 'up')]
    return [at(ev('The Court', page([]), page(COURT, cond=V(6), trigger='autorun'), page([], cond=V(7))), 0, 0),
            at(ev(EIRIK, page([]),
                  page([N('Eirik', "Every family south of the second tower goes south."), N('Eirik', "We've a city to move.")], 'EIRIK', 'down', cond=V(6)),
                  page([N('Eirik', "Ashkaar starved Rimeholt, and the lake ate what was left. Ashkaar will answer for it.")], 'EIRIK', 'down', cond=V(8))), 12, 8),
            actor(ANJA_C, 12, 13, 'ANJA', 'up', [], V(6), V(7)),
            actor(TAGE_C, 11, 19, 'NPC 18', 'up', [], V(6), V(7)),
            walk_on('Juno (court)', 13, 19)] + \
           [actor(n, x, y, s, d, [], V(6), V(7)) for n, x, y, s, d in folk]


# ============================================================================================ 309 the Sinking Quarter
# Gemini's 309 (layouts/rimeholt_districts.py, Batch 3I): the bell square (21, 14), the two towers on their piles
# (13, 12-15) and (29, 14-17), the black open water between them (x 11-30, rows 18-24) with two plank crossings, the
# lower town south. The Thaw night plays here as the script has it; Kyogre's eye is a map event (016_Movies.rb
# :CH11_RETHINK, canon 309, is not wired to any map: one scene per beat).
LAMPS = ['Lamp-bearer %d' % i for i in range(1, 5)]
GREYS = ['Meridian grey %d' % i for i in (1, 2)]
EYE = 'The eye'
THE_ICE_GOES = [
    MV('player', to(37, 16, 'turn_left')),
    IF(EST, [MV(COMPANION, show('ANJA', 4) + to(38, 16, 'turn_left'))], [MV(COMPANION, show('JUNO', 4) + to(38, 16, 'turn_left'))]),
    night(0), S('pfm_fade_in(0)'), night(20),
    # the lower town all lit up now, people coming out of every door with lamps
    *[MV(n, ['wait %d' % (i * 8)] + show(sp, 2) + [{'script': 'moveto(%d, %d)' % (x, y)}, 'through_on', d1, d1, 'turn_up'], wait=False)
      for i, (n, sp, x, y, d1) in enumerate(zip(LAMPS, ('NPC 11', 'NPC 17', 'NPC 03', 'NPC 21'),
                                                 (8, 20, 33, 6), (16, 15, 24, 25), ('right', 'down', 'up', 'right')))],
    S('pfm_tone(-70, -64, -30, 50, 16)'), {'wait': 40},
    # the ice cracks: not like a window; like a page tearing, a long black line from the second tower's feet out to
    # the far end of Net Row, and the far side tilts the way a table tilts when one leg goes
    S('pbSEPlay("Mirror Crack", 90, 50)\npfm_shake(2, 4, 30)'), {'wait': 24},
    S('pbSEPlay("Mining collapse", 100, 40)\npfm_shake(5, 6, 40)'), {'wait': 20},     # the world's biggest door, opening
    MV(LAMPS[2], ['through_on', 'down', {'opacity': 160}, 'down', {'opacity': 0}], wait=False),   # the lamps on that side slide
    MV(LAMPS[3], ['wait 10', 'through_on', 'left', {'opacity': 160}, 'down', {'opacity': 0}], wait=False),
    S('pbSEPlay("Crowd gasp", 90, 80)'),
    S('6.times { |i| pbSEPlay("Anim/HealBell", 90, (i.even? ? 60 : 55)); pbWait(0.35) }'),    # the harbour bell, over and over
    # across the black line, figures in Meridian grey running the other way, toward the towers, with crates
    *[MV(n, ['wait %d' % (i * 10)] + show(OFFICER, 6) + [{'script': 'moveto(%d, 19)' % (24 + i)}, 'through_on', {'speed': 5},
                                                          'right', 'right', 'up', 'up', 'right', {'opacity': 0}], wait=False)
      for i, n in enumerate(GREYS)],
    {'wait': 40},
    say_c("They're— they're not helping.", None, 'shocked'),
    IF('!' + EST, [N('Juno', "Why aren't they helping?")]),
    SW('CH11_THAW'), {'var': ['RIMEHOLT_STATE', 1]},
    # back up to the tower stair (300), where the officers have the handcart
    S('pfm_fade_out(16)'),
    {'transfer': {'map': 300, 'x': 28, 'y': 27, 'dir': 'right'}}]

BREATHES = [
    MV('player', to(21, 17, 'turn_down')),
    IF(EST, [MV(COMPANION, show('ANJA', 2) + to(20, 17, 'turn_down'))], [MV(COMPANION, show('JUNO', 2) + to(20, 17, 'turn_down'))]),
    S('pfm_tone(-80, -72, -34, 50, 0)'), S('pfm_fade_in(0)'), S('pfm_tone(-80, -72, -34, 50, 16)'),
    # the black line has stopped widening; for a moment everything is still; the bell has stopped
    {'wait': 60},
    # the whole harbour lifts, slowly, like a chest filling, slabs and lamps and people with it; then it lets out,
    # down through the cracks, with a long sigh you feel in your teeth
    S('pbSEPlay("Anim/Water5", 70, 40)\npfm_shake(1, 2, 40)'), {'wait': 40},
    S('pbSEPlay("Anim/Wind8", 80, 45)\npfm_shake(2, 2, 30)'), {'wait': 40},
    # in the black water beyond the second tower something opens: an eye, blue and gold, ridged with red light
    MV(EYE, show('Followers/KYOGRE', 8) + [{'opacity': 0}, 'step_anime_on']),
    S('pfm_appear("%s", 40)' % EYE), {'wait': 30},
    S('pbSEPlay("Cries/KYOGRE", 70, 50) rescue nil'), {'wait': 30},
    # it looks at the city, the towers, and you; under your collar the colourless scar goes cold, then warm
    S('pbSEPlay("Anim/Saint7", 60, 60)\npfm_glow(40, 36, 20, 20, 20)'),
    P('ANJA', 'panic', "That's not a Pokémon, that's WEATHER!"),            # from somewhere across the ice
    N('Anja', "TOWERS! EVERYBODY TO THE TOWERS!"),
    {'label': 'breathe'},
    CH(["Fight it now.", "Get to the towers."], [
        ["Anja said run. Fight it here, on the broken ice?",
         CH(["Fight it.", "No."], [
             [S('Prismfall::Bosses.wild_battle(:KYOGRE_WEATHER)'),
              # it doesn't fight you; it rolls over like a sleeper turning in bed, the harbour turns with it, your slab
              # stands up on its end, and the lamps go out
              S('pbSEPlay("Anim/Water5", 100, 40)\npfm_shake(6, 4, 40)'), MV('player', [{'jump': [0, 0]}, {'opacity': 0}]),
              S('pfm_fade_out(30)'), S('Prismfall.game_over(:GO_WEATHER)'), {'exit': True}],
             [{'jump_label': 'breathe'}]], cancel=2)],
        []], cancel=0),
    S('pfm_vanish("%s", 30)' % EYE)]

# The sprint (309 -> 300's fourth tower). The script's crack-run on Gym 10's rules (a puzzle-engineer layout) needs ice
# tiles 309 doesn't have; until then it runs as a scripted dash with its three rescues: reaching one is a choice, every
# one reached follows you up the ladder (pfm :ch11_rescued, for IS_SINKING_QUARTER), a missed one's slab goes under,
# and there is no fail state. It ends by setting pfm :ch11_sprint and putting you on 300's tower-four platform.
RESCUES = [('Net-mender and child', 'NPC 03', (15, 21), "Go for the net-mender and the child."),
           ('Old man on a sled', 'NPC 10', (22, 23), "Go for the old man on the sled."),
           ('Lapras calf', 'Followers/LAPRAS', (27, 20), "Go for the Lapras calf in the net.")]
def rescue(name, sheet, xy, prompt):
    return [MV(name, show(sheet, 8) + [{'script': 'moveto(%d, %d)' % xy}, 'step_anime_on']),
            MV(name, ['wait 6', {'jump': [0, 0]}, 'wait 6', {'jump': [0, 0]}], wait=False),     # their slab is tilting
            S('pbSEPlay("Mirror Crack", 70, 70)'),
            CH([prompt, "Keep running."], [
                [MV('player', ['through_on', {'speed': 5}, {'se': 'Anim/Ice1'}, 'wait 4', {'se': 'Anim/Ice1'}, 'through_off']),
                 S('pfm_set(:ch11_rescued, (pfm_get(:ch11_rescued) || 0) + 1)'),
                 MV(name, [{'opacity': 128}, 'wait 8', {'opacity': 0}])],                   # carried along to the platform
                [S('pbSEPlay("Anim/Water5", 70, 60)'), S('pfm_vanish("%s", 30)' % name)]], cancel=2)]
SPRINT = [
    S('pfm_set(:ch11_rescued, 0)'),
    MV(COMPANION, ['through_on', {'speed': 5}, 'right', 'right', 'right', {'opacity': 0}], wait=False),
    MV('player', ['through_on', {'speed': 5}, 'down', 'down', {'se': 'Mirror Crack'}, 'right', {'se': 'Mirror Crack'}, 'through_off']),
    *rescue(*RESCUES[0]),
    MV('player', ['through_on', {'speed': 5}, 'right', {'se': 'Mirror Crack'}, 'right', {'se': 'Mirror Crack'}, 'right', 'through_off']),
    *rescue(*RESCUES[1]),
    MV('player', ['through_on', {'speed': 5}, 'right', {'se': 'Mirror Crack'}, 'right', {'se': 'Mirror Crack'}, 'right', 'through_off']),
    *rescue(*RESCUES[2]),
    MV('player', ['through_on', {'speed': 5}, 'right', {'se': 'Mirror Crack'}, 'right', {'se': 'Mirror Crack'}, 'right', 'through_off']),
    S('pfm_set(:ch11_sprint, true)'),
    {'selfswitch': ['A', True]},
    S('pfm_fade_out(12)'),
    {'transfer': {'map': 300, 'x': 39, 'y': 34, 'dir': 'up'}}]

def events_309():
    horn = page([IF('pfm_get(:ch11_night) == :horn', [{'selfswitch': ['A', True]}], [{'wait': 30}])], trigger='parallel', through=True)
    return [at(ev('The Ice Goes', page([]), dict(horn, cond=V(4)), page(THE_ICE_GOES, cond={'self': 'A'}, trigger='autorun'),
                  page([], cond={'switch': 'CH11_THAW'})), 0, 0),
            at(ev('The Lake Breathes', page([]), page(BREATHES + SPRINT, cond=V(5), trigger='autorun'),
                  page([], cond={'self': 'A'}), page([], cond=V(6))), 1, 0),
            walk_on(COMPANION, 2, 0), walk_on(EYE, 21, 21),
            *[walk_on(n, 3 + i, 0) for i, n in enumerate(LAMPS + GREYS)],
            *[walk_on(r[0], 10 + i, 0) for i, r in enumerate(RESCUES)]]

# Alexandra (CAMEOS #5, "Crystal Sleep") is in the Sinking Quarter from the morning after the court (side content
# opens at CH11_STEP 7); Gemini's pre-Thaw page is taken off, its post-Thaw lines kept.
def alexandra_pages(spec_events):
    e = next(e for e in spec_events if e.get('name') == 'Alexandra')
    own = {k: v for k, v in next(pg for pg in e['pages'] if pg.get('graphic')).items() if k not in ('story', 'cond')}
    return [page([]), dict(copy.deepcopy(own), cond=V(7)), page([], cond={'switch': 'CAMEO_ALEXANDRA_DONE'})]   # gone after Crystal Sleep


# ============================================================================================ 314 Net Row: dawn (V132 6)
ANJA_ROOF, JUNO_BABY = 'Anja (roof)', 'Juno (baby)'
HEATERS = [
    S('$game_screen.weather(:Rain, 5, 0) rescue nil'),
    MV('player', to(8, 14, 'turn_left')),
    IF(EST, [MV(JUNO_BABY, show('JUNO', 4) + to(5, 17, 'turn_left'))], [MV(JUNO_BABY, show('JUNO', 4) + to(7, 15, 'turn_left'))]),
    MV(ANJA_ROOF, show('ANJA', 6) + to(2, 13, 'turn_right')),
    S('pfm_tone(-30, -30, -10, 60, 0)'), S('pfm_fade_in(30)'),
    # dawn, if you can call it that; rain; the far end of Net Row ends in black water, roofs standing out of it like
    # the backs of whales; boats out everywhere, pulling people off the roofs
    {'wait': 50},
    # Anja on the roof of a fishing hut that's half under, her coat open in the rain, watching her city
    MV(ANJA_ROOF, ['turn_left', 'wait 40', 'turn_right']),
    P('ANJA', 'sad', "I read the numbers.", '', ANJA_ROOF),
    N('Anja', "Every month Meridian sent me the readings. Ice load. Draw."),
    N('Anja', "Every month the ice got thinner and the draw got bigger and they sent me a letter that said \"within tolerance\", and I signed it."),
    N('Anja', "I put my name under it."),
    N('Anja', "I read them. I *read* them."),
    N('Anja', "And I signed anyway, because the heaters were warm."),
    {'wait': 30},                                                                  # rime melted out of her eyebrows
    P('ANJA', 'neutral', "My brother's holding court at noon. In the Keep.", '', ANJA_ROOF),
    N('Anja', "He'll want to know whose fault it was. Everyone will want to know whose fault it was."),
    N('Anja', "You were on that platform. You saw Tage's console. You'll be asked."),
    # beside you, Juno, wet through and shaking, with somebody's baby still in her arms
    IF(EST, [MV(JUNO_BABY, ['turn_left', 'wait 20'])], [S('pfm_face("%s", :player)' % JUNO_BABY)]),
    P('JUNO', 'sad', "That's what Uncle Rowan meant. Isn't it.", '', JUNO_BABY),
    N('Juno', "The flowers. The heaters. It's all the same thing."),
    P('JUNO', 'crying', "Everything's warm, and everything's growing, and nobody asks what it's drinking.", '', JUNO_BABY),
    {'selfswitch': ['A', True]},
    S('pfm_fade_out(30)'),
    MV(ANJA_ROOF, [{'opacity': 0}], wait=False), MV(JUNO_BABY, [{'opacity': 0}]),
    S('$game_screen.weather(:None, 0, 0) rescue nil'),
    S('pfm_fade_in(30)')]

def events_314():
    return [at(ev('Because the Heaters Were Warm', page([]), page(HEATERS, cond=V(6), trigger='autorun'),
                  page([], cond={'self': 'A'}), page([], cond=V(7))), 0, 0),
            walk_on(ANJA_ROOF, 1, 0), walk_on(JUNO_BABY, 2, 0)]


# ============================================================================================ Gym 10, the Lake Hall
GYM10 = 'pfm_gym(:LEADER_ANJA)'                                                # [LEADER_ANJA,Anja] v0 / 100 / 200
ANJA_W = 'Warden Anja Sorrel'
# Her mid-battle lines (the lake's first crack, Mega Glalie, the Matriarch) are battle hooks:
# plugins/Prismfall Field Effects/014_FieldEffects_WardenLines.rb.
ANJA_WIN = [
    # (LoseText, PBS: "The ice held for you. It doesn't hold for many.")
    P('ANJA', 'neutral', "Here. The SOUNDING BADGE.", '', ANJA_W),
    S('Prismfall.award_badge(%s)' % GYM10),
    S('10.times { |i| pbSEPlay("Anim/HealBell", 65, 60 + i * 6); pbWait(0.2) }\npfm_flash(200, 230, 255, 10, 80)'),   # ten notes
    N('Anja', "My family's line is a hundred fathoms of rope with a knot in it for every name the lake's ever learned."),
    N('Anja', "You're the newest knot."),
    S('pbReceiveItem(:TM13)'),
    N('Anja', "One more thing, and I'll say it to you like I say it to the children."),
    N('Anja', "When the lake breathes, you run. You don't look. You don't help. You run, to the towers, and you help from there."),
    MV(ANJA_W, ['turn_left', 'wait 30']),                                       # quietly, not to the PC
    P('ANJA', 'sad', "...The towers are the only thing out there with legs in the bedrock.", '', ANJA_W),
    MV(ANJA_W, ['turn_down']),
    IF('$game_variables[@@CH11_STEP] < 4', [{'var': [STEP, 4]}]),               # "V132 = 4" (never back down)
    {'selfswitch': ['A', True]}]
ANJA_PAGES = [
    page([P('ANJA', 'neutral', "Ice remembers. Every crack. Every weight.", '', ANJA_W),
          N('Anja', "You walk on my lake, it knows your name by spring."),
          N('Anja', "Southerners think the ice is the enemy. It isn't."),
          N('Anja', "The ice is the only reason we're standing up."),
          N('Anja', "The water's the enemy. Always was."),
          P('ANJA', 'smug', "Show me how heavy you are.", '', ANJA_W),
          IF('Prismfall.gym_battle(%s, double: false)' % GYM10, ANJA_WIN)],     # LOSE: whiteout to the Pokemon Center
         'ANJA', 'down'),
    page([N('Anja', "When the lake breathes, you run.")], 'ANJA', 'down', cond={'self': 'A'})]

# Liv, on the first fall (311 / 312, once across both rooms): the script's line, from where she stands
LIV_FALL = [S('pfm_face("Apprentice Liv", :player)'),
            N('Liv', "Gran says you get one go over each crack. She also says when the lake breathes you run. She says that about everything. She said it about my birthday."),
            S('pfm_set(:g10_liv_fall, true)'), {'selfswitch': ['A', True]}]
def liv_fall():
    return at(ev('Liv (first fall)', page([]),
                 page([IF('pfm_get(:g10_liv_fall) == true', [{'selfswitch': ['A', True]}], LIV_FALL)], cond={'var': ['G10_FALLS', 1]}, trigger='autorun'),
                 page([], cond={'self': 'A'})), 1, 0)

# Liv's tier-2 hint repeated the birthday line in other words: the beat is the fall scene above, so the hint keeps
# only its hint.
LIV_HINT_FIX = (" — Gran also says when the lake breathes you run. She says that about my birthday.", ".")
def liv_pages(spec_events):
    e = next(e for e in spec_events if e.get('name') == 'Apprentice Liv')
    pages = []
    for pg in e['pages']:
        pg = copy.deepcopy({k: v for k, v in pg.items() if k != 'story'})
        for c in pg.get('commands') or []:
            if isinstance(c, dict) and 'script' in c: c['script'] = c['script'].replace(*LIV_HINT_FIX)
        pages.append(pg)
    return pages

# 315's safety lines (mapgen/puzzles/lakehall.py found the west channel, x 4 rows 5-10, holds you with no fall and no
# way to Liv once the blocks have moved): a coiled sled-rope pegged at each end, back to the room's start.
ROPE = 20298                                                                    # Gemini's hb_rope (solid)
def safety_line(name, x, y):
    return at(ev(name, page([IF('pbConfirmMessage(_INTL("Haul yourself back to the start along Liv\'s safety line?"))',
                                [S('PrismfallGym10.safety_line(10, 16) if defined?(PrismfallGym10)')])], tile=ROPE)), x, y)

# ============================================================================================ 308 -> 318 the Vault Depths
# DUNGEON_PUZZLES (the Ice Vault): "The Depths (318) can only be reached after the Thaw". Gemini's south arch was guarded
# only by Map318 existing (its own closed-door line said "only when the lake thaws"); now it opens on S128 CH11_THAW.
# Shut, the arch rings cold and turns you back; the two inscriptions beside it say why.
DEPTHS_ARCH = [page([IF('$game_switches[@@CH11_THAW]',
                        [S("pbFadeOutIn do\n  $game_temp.player_new_map_id = 318\n  $game_temp.player_new_x = 16\n  $game_temp.player_new_y = 4\n"
                           "  $game_temp.player_new_direction = 2\n  $scene.transfer_player\nend")],
                        [S('pbSEPlay("Anim/Ice1", 80, 60)\npfm_flash(170, 210, 255, 8, 70)'),
                         MV('player', ['dir_fix_on', 'backward', 'dir_fix_off'])])], trigger='touch', through=True)]

# ============================================================================================ the Hart Road (2026-12-04)
# 281 "Walking Papers" -> 284's gate (the sergeant) -> 693 -> 682 -> 700 (speech one) -> 701 (the first snow) -> 704 ->
# 705 "Those Aren't Caravans" + :war_warning (V132 0 -> 1) -> 712 -> 303. Gemini's Bryn on 705 (its own war-warning
# page) and its Juno stand-in there are replaced in place: one version per beat. The Sled-Road's harpooners are the
# script's on 720 (routes.py's two `Harpooner` blocks were placed on 712 by Gemini's layout: moved).
import yaml
CH11 = {'var': ['STORY_CHAPTER', 11]}
OFF = page([], through=True)
NOT_EST = '!(%s)' % EST


def r_edit(fname, mid, fns, chunk_index=0):
    path = os.path.join(SL.HERE, 'specs', fname)
    chunks = open(path, encoding='utf-8').read().split('\n---\n')
    for i, chunk in enumerate(chunks):
        doc = yaml.safe_load(chunk)
        if not doc or doc.get('id') != mid: continue
        evs = doc.get('events') or []
        for fn in fns: fn(evs)
        lines = chunk.split('\n')
        k = next(n for n, l in enumerate(lines) if l.startswith('events:'))
        chunks[i] = SL._events_chunk(lines, k, evs, i == len(chunks) - 1)
        open(path, 'w', encoding='utf-8').write('\n---\n'.join(chunks))
        return
    raise SystemExit('story_ch11: no map %d in %s' % (mid, fname))


def r_named(evs, name):
    e = next((e for e in evs if e.get('name') == name), None)
    if e is None: raise SystemExit('story_ch11: no event %r' % name)
    return e


def r_pages(name, pages):
    def fn(evs):
        e = r_named(evs, name)
        for k in ('text', 'post', 'sprite', 'dir', 'move', 'lines'):
            e.pop(k, None)
        e['type'] = 'event'
        e['pages'] = [dict(copy.deepcopy(p), story=TAG) for p in pages]
    return fn


def r_add(*new):
    def fn(evs):
        for n in new:
            old = next((i for i, e in enumerate(evs) if e.get('name') == n['name']), None)
            n = dict(copy.deepcopy(n)); n['story'] = TAG
            if old is None: evs.append(n)
            else: evs[old] = n
    return fn


def r_take(names):
    """remove events by name; returns them (moved to another map)"""
    taken = []
    def fn(evs):
        for n in names:
            i = next((i for i, e in enumerate(evs) if e.get('name') == n and e.get('at') == names[n]), None)
            if i is not None: taken.append(evs.pop(i))
    return fn, taken


def once(flag, cmds): return [IF('!pfm?(:%s)' % flag, [S('pfm_set(:%s)' % flag)] + cmds)]
def lead_cry(): return S('Pokemon.play_cry($player.party[0].species) rescue nil')
QUEST11 = S('$PokemonGlobal.pf_quests.delete(:ch6_eighteen_roads) rescue nil\n'
            'if !pfm_quest(:eighteen_roads, "Eighteen Roads", "North up the Hart Road to Rimeholt, Isenmar\'s capital on the frozen lake.")\n'
            '  $PokemonGlobal.pf_quests[:eighteen_roads][:text] = "North up the Hart Road to Rimeholt, Isenmar\'s capital on the frozen lake."\n'
            '  pbMessage("\\\\se[GUI save choice]" + _INTL("QUEST LOG: \\"Eighteen Roads\\" — North up the Hart Road to Rimeholt, Isenmar\'s capital on the frozen lake."))\n'
            'end')

# --- 281 "Walking Papers" (on waking, V132 0; Juno joins for the Hart Road)
JUNO281 = 'Juno (Walking Papers)'
WALKING_PAPERS = [
    {'wait': 20},
    IF(EST, [
        # (Juno isn't here. On the counter there's a note in green ink, very short.)
        '"Gone ahead to Rimeholt by the mail-sled. Don\'t wait for me. — J."',
        N('Nurse', "She asked me if you'd slept well. Then she said not to tell you she asked.")], [
        # (Juno at the counter in a travelling coat over her Warden's sash, a satchel so full it won't close, reading
        #  from a sheaf of paper under her breath.)
        MV(JUNO281, [{'graphic': ['JUNO', 0, 4, 0]}, {'opacity': 255}]),
        P('JUNO', 'panic', "\"—the Greenward bloc believes that sustainable Imprint stewardship is—\"", '', JUNO281),
        N('Juno', "no. \"—believes in—\" no."),
        S('pfm_face("%s", :player)' % JUNO281), {'anim': [JUNO281, 3]},
        N('Juno', "Hi. Morning. Hi."),
        P('JUNO', 'neutral', "I'm going north.", '', JUNO281),
        N('Juno', "The northern Wardens haven't answered a single letter, so I'm going to stand in their halls till they do."),
        N('Juno', "Anja Sorrel first. Rimeholt."),
        N('Juno', "She signed the heat contract. Her whole city runs on Meridian."),
        P('JUNO', 'sad', "If the Greenward can't talk to her, it can't talk to anybody.", '', JUNO281),
        P('JUNO', 'happy', "And your tenth badge is up there. So. Same road.", '', JUNO281),
        N('Juno', "If you want. You don't have to."),
        MV(JUNO281, ['turn_down']), {'wait': 20},                            # she is already holding the door
        S('pfm_juno_join(:hart_road, "%s")' % JUNO281)]),
    QUEST11,
    {'selfswitch': ['A', True]}]

# --- 284: the Thornguard sergeant at the gate (touch, once, on leaving)
SERGEANT = 'Thornguard Sergeant'
THE_GATE = once('ch11_kingsgate', [
    S('pfm_face("%s", :player)' % SERGEANT), S('pfm_face(:player, "%s")' % SERGEANT),
    N('Thornguard Sergeant', "Isenmar? Hm. Her Majesty's compliments, Warden, and the border's open. For now."),
    N('Thornguard Sergeant', "The Thane's been asking about grazing rights on our side of the Hart's Run, if he has to \"move people\"."),
    N('Thornguard Sergeant', "Move what people, I said. He didn't say."),
    IF(NOT_EST, [{'wait': 20},
                 P('JUNO', 'neutral', "Move people.", '', 'Juno'),
                 P('JUNO', 'neutral', "Why would you need to move people?", 'question', 'Juno')])])

# --- 700 the Hart's Run: Juno's first speech (to your lead Pokémon); 701: the first snow
SPEECH1 = once('ch11_speech1', [IF(NOT_EST, [
    {'wait': 20},
    P('JUNO', 'happy', "Right. You're the Thane. Be the Thane. Look kingly.", '', 'Juno'),
    lead_cry(), {'wait': 20},                                                  # your lead Pokémon looks at her
    P('JUNO', 'neutral', "\"Your Majesty. The Greenward bloc proposes that no Plate should be drawn past the point where its land can—\"", '', 'Juno'),
    N('Juno', "Do you think \"drawn\" sounds rude? It sounds rude."),
    N('Juno', "\"—tapped\"? \"Milked\"?"),
    lead_cry(), {'wait': 30},                                                  # your Pokémon sits down
    P('JUNO', 'sad', "That's what the Thane will do as well, isn't it.", '', 'Juno')])]) + [{'selfswitch': ['A', True]}]
FIRST_SNOW = once('ch11_first_snow', [IF(NOT_EST, [
    S('pfm_tone(-10, -6, 10, 20, 40)'), {'wait': 30},
    P('JUNO', 'happy', "Oh. Oh, it's— I've never— Verdance doesn't—", '', 'Juno'),
    N('Juno', "It's COLD. Why didn't anyone tell me it was this cold?"),
    N('Juno', "You told me. You told me twice. I know."),
    S('pfm_tone(0, 0, 0, 0, 40)')])]) + [{'selfswitch': ['A', True]}]

# --- 705 Frostfang Pass: "Those Aren't Caravans" -> :war_warning (V132 0 -> 1)
BRYN705, RIDER705, FLYGON705 = 'Pass-Warden Bryn (War Warning Ch11)', 'Ashkaar Rider', 'Flygon (rider)'
CARAVANS = [
    {'wait': 16}, S('pfm_walk_to(:player, 27, 15)'), MV('player', ['turn_up']),
    # (The top of the pass. A cairn of black stones, a frozen flag, a stone hut with smoke. North-east, beyond the Mast
    #  Glacier, the land goes the colour of old bone, and along the horizon thin grey threads going straight up.)
    S('$game_map.start_scroll(8, 6, 3)\npbWait(0.05) while $game_map.scrolling?\n$game_map.start_scroll(6, 6, 3)\npbWait(0.05) while $game_map.scrolling?'),
    {'wait': 60}, S('pbSEPlay("Anim/Wind1", 50, 70) rescue nil'), {'wait': 40},  # a slow ring of black specks, turning
    IF(NOT_EST, [P('JUNO', 'neutral', "Are those chimneys? There's no town out there.", '', 'Juno'),
                 N('Juno', "Larch's map says there's no town out there."),
                 P('JUNO', 'shocked', "Those aren't caravans, are they.", 'dots', 'Juno')]),
    S('pfm_pan_home(16)'),
    S('pbSEPlay("Door slide", 70, 70)'), MV(BRYN705, [{'graphic': ['BRYN', 0, 2, 0]}, {'opacity': 255}, 'down', 'turn_right']),
    S('pfm_face(:player, "%s")' % BRYN705),
    N('Bryn', "Cookfires. Four days now. Dragons over them since yesterday. I've counted a hundred and sixty in that ring before the light went."),
    N('Bryn', "That's Ossarian sand, that. Western dunes. Kassan's land."),
    N('Bryn', "Ashkaar's got no business on it unless somebody let them."),
    N('Bryn', "I sent it down the mountain. They sent back: \"Thank you for your diligence. The Thane is aware of all troop movements.\" He isn't. Nobody is."),
    N('Bryn', "You're the only two who've looked."),
    # (Behind the cairn, out of the wind, a young man in a scorched leather coat, a Flygon curled round him like a cat.)
    MV(RIDER705, [{'graphic': ['trainer_ASHKAAR_EMBER_RIDER', 0, 2, 0]}, {'opacity': 255}]),
    MV(FLYGON705, [{'graphic': ['Followers/FLYGON', 0, 4, 0]}, {'opacity': 255}]),
    S('pfm_face(:player, "%s")' % RIDER705), {'anim': [RIDER705, 3]},
    N('Ashkaar Rider', "Don't. Please. I'm not a spy."),
    N('Ashkaar Rider', "My Flygon threw a feather in the wind off the glacier and I came down where I could. I'll be gone when she can fly."),
    MV(RIDER705, ['turn_up']), {'wait': 30},                                    # looking at the smoke
    N('Ashkaar Rider', "...You saw them. Of course you did."),
    N('Ashkaar Rider', "Everyone can see them from here."),
    N('Ashkaar Rider', "That's why the Dominar said not to fly this way."),
    IF(NOT_EST, [P('JUNO', 'neutral', "I'm a Warden now.", '', 'Juno'),             # to the PC, very low
                 N('Juno', "The Circular goes to every Warden and to the Sovereign."),
                 N('Juno', "I could send it. Or you could tell her. Or him. Or... nobody.")]),
    CH(["Tell Bryn to send it again, to the Thane's own hand.", "Tell the rider to take word home: they've been seen.",
        "Juno sends it on the Circular: every Warden, and the Sovereign.", "Say nothing."], [
        [S('pf_choose(:war_warning, :warn_isenmar)'),
         N('Bryn', "To his hand."),
         N('Bryn', "With a Warden's name on it, they'll have to open it. Right."),
         MV(BRYN705, ['turn_up', {'wait': 30}, 'turn_right']), S('Pokemon.play_cry(:CORVISQUIRE) rescue nil'),   # her Corvisquire looks at the wind and sighs
         {'wait': 30}, MV(RIDER705, ['turn_right']), {'wait': 40}],                # his hand on his Flygon's neck
        [S('pf_choose(:war_warning, :warn_ashkaar)'),
         N('Ashkaar Rider', "...Seen. By an Isenmar watch, and a Warden of Elowen, and— you. He'll want to know that. He hates being seen before he's ready. It might make him wait."),
         N('Ashkaar Rider', "Or it might make him hurry. I don't know which. I only carry things."),
         MV(BRYN705, ['turn_up']),                                              # turning her back
         N('Bryn', "I didn't hear any of that."),
         N('Bryn', "I'm deaf on the east side. Always have been.")],
        [S('pf_choose(:war_warning, :warn_both)'),
         IF(NOT_EST, [{'wait': 40},                                              # Juno writes it on her knee, Warden's seal and all
                      P('JUNO', 'neutral', "Everyone gets it. Isenmar. Ashkaar. The Sovereign.", '', 'Juno'),
                      N('Juno', "If anyone's going to start a war, they'll have to start it knowing everyone saw them come."),
                      S('pfm_set(:ch11_valen_reply)')],
            [{'wait': 40}, S('pfm_set(:ch11_valen_reply)')])],                   # estranged: the PC writes it, with Bryn's seal
        [S('pf_choose(:war_warning, :silent)'),
         MV(BRYN705, ['turn_left']), {'wait': 20},                               # you hand Bryn her glass back
         IF(NOT_EST, [P('JUNO', 'sad', "It's not our war. Is it?", '', 'Juno'),
                      N('Juno', "It's not anyone's yet.")]),
         MV(RIDER705, ['turn_right']), MV(FLYGON705, ['through_on', 'right', {'opacity': 0}], wait=False),
         MV(RIDER705, ['through_on', 'right', 'right', {'opacity': 0}])]]),
    {'var': [STEP, 1]}]
BRYN_AFTER = [N('Bryn', "Cookfires. Four days now. Dragons over them since yesterday.")]


def hart_road():
    f281 = '281_verdance_interiors.yaml'
    r_edit(f281, 281, [r_add(
        at(ev('Walking Papers', dict(OFF), page(WALKING_PAPERS, cond=dict(CH11), trigger='autorun', through=True),
              page([], cond={'self': 'A'}, through=True), page([], cond=V(1), through=True)), 1, 1),
        at(ev(JUNO281, dict(OFF), page([], cond=V(1), through=True)), 14, 15))])
    r_edit('284_verdance_kingsgate_barbican.yaml', 284, [r_add(
        at(ev(SERGEANT, page([N('Thornguard Sergeant', "Isenmar? Hm. Her Majesty's compliments, Warden, and the border's open. For now.")],
                             'trainer_THORNGUARD', 'right', cond=dict(CH11))), 17, 20),
        *[at(ev('Kingsgate (leaving) %d' % x, dict(OFF), page(THE_GATE, cond=dict(CH11), trigger='touch', through=True),
                page([], cond=V(1), through=True)), x, 21) for x in (18, 19, 20, 21)])])
    r_edit('700_the_harts_run.yaml', 700, [r_add(
        at(ev("Juno's first speech", dict(OFF), page(SPEECH1, cond=dict(CH11), trigger='autorun', through=True),
              page([], cond={'self': 'A'}, through=True), page([], cond=V(1), through=True)), 1, 1))])
    r_edit('701_the_hoarwood.yaml', 701, [r_add(
        at(ev('The first snow', dict(OFF), page(FIRST_SNOW, cond=dict(CH11), trigger='autorun', through=True),
              page([], cond={'self': 'A'}, through=True), page([], cond=V(1), through=True)), 1, 1))])
    r_edit('705_frostfang_pass_2f.yaml', 705, [
        r_pages(BRYN705, [page(BRYN_AFTER, 'BRYN', 'down')]),
        r_pages('Juno (Frostfang Watch-Cairn)', [dict(OFF)]),                    # Juno is with you (the follower), or not here
        r_add(at(ev("Those Aren't Caravans", dict(OFF), page(CARAVANS, cond=dict(CH11), trigger='autorun', through=True),
                    page([], cond=V(1), through=True)), 1, 1),
              at(ev(RIDER705, dict(OFF), page([], cond=V(1), through=True)), 29, 11),
              at(ev(FLYGON705, dict(OFF), page([], cond=V(1), through=True)), 30, 11))])
    print('maps 281 / 284 / 700 / 701 / 705: the Hart Road staged')


# --- 720 the Thane's Sled-Road: the war-bound harpooners (story/30 "Map 720"), off 712 where Gemini's layout put them
HARPOONERS = {'Isenmar Harpooner M': [39, 50], 'Isenmar Harpooner F': [33, 33]}
HARPOON_AT = {'Isenmar Harpooner M': ([62, 36], 'down'), 'Isenmar Harpooner F': ([95, 34], 'left')}


def sled_road():
    take, taken = r_take(HARPOONERS)
    r_edit('712_the_whalebone_road.yaml', 712, [take])
    def put(evs):
        for e in taken:
            e = copy.deepcopy(e)
            e['at'], e['dir'] = HARPOON_AT[e['name']]
            e['story'] = TAG
            old = next((i for i, x in enumerate(evs) if x.get('name') == e['name']), None)
            if old is None: evs.append(e)
            else: evs[old] = e
    r_edit('720_the_thanes_sled_road.yaml', 720, [put])
    print('maps 712 -> 720: %d harpooners moved' % len(taken))


# ============================================================================================ 8 -> 10 (2026-12-05)
# The column south (705 Bryn's count, 704's fork: Juno parts), the Ebbmouth Strike on 167 (:ch11_strike, 8 -> 9), the
# Sled-Road's harpooner (720), Anchorhold's close (730: 9 -> 10, STORY_CHAPTER 12, aboard the mail-ship to 732, where
# story_ch12.py's mail-ship scene takes over). Gemini's loader page on 730 (its own boarding text) is replaced.
def tsd(): return choice_is11('ch9_teo_sable', 'save_teo')
def choice_is11(key, val): return 'pf_choice(:%s) == :%s' % (key, val)
def show11(sheet, d=2): return [{'graphic': [sheet, 0, d, 0]}, {'opacity': 255}]
def hid(name, x, y, gone=None):
    return at(ev(name, dict(OFF), *([page([], cond=gone, through=True)] if gone else [])), x, y)


BRYN_COUNT = [   # 705, going down this time (V132 8), as you pass the watch-cairn
    {'wait': 20}, S('pfm_face("%s", :player)' % BRYN705),
    N('Bryn', "Four hundred and twelve so far."),
    N('Bryn', "I counted the fires on the sands, and now I'm counting these."),
    N('Bryn', "I'd like to count something nice next."),
    {'selfswitch': ['A', True]}]
JUNO_FORK = 'Juno (the fork)'
THE_FORK = once('ch11_fork', [   # 704's south end: the column splits
    IF(NOT_EST, [
        MV(JUNO_FORK, show11('JUNO', 8)), S('pfm_face("%s", :player)' % JUNO_FORK), S('pfm_face(:player, "%s")' % JUNO_FORK),
        P('JUNO', 'neutral', "This is me.", '', JUNO_FORK),
        S('pfm_walk_to("%s", $game_player.x, $game_player.y)' % JUNO_FORK), {'wait': 30},     # she hugs you, quickly, satchel and all
        N('Juno', "Don't do anything brave without me. I mean it this time."),
        MV(JUNO_FORK, ['through_on', 'left', 'left', 'down', {'opacity': 0}])]),
    S('pfm_fade_out(30)'), {'wait': 30}, S('pfm_fade_in(30)')])

# --- 167 the Mill Quay: the Ebbmouth Strike (8 -> 9)
MARI167, TEO167, FOREMAN167 = 'Marisol (strike)', 'Teo (banner pole)', 'Directorate Foreman'
BREAKERS = ['Strikebreaker 1', 'Strikebreaker 2']
GUILD = [('Guild striker %d' % i, s, x, y) for i, (s, x, y) in enumerate(
    (('NPC 05', 11, 19), ('NPC 14', 13, 19), ('NPC 21', 15, 19), ('NPC 07', 19, 19), ('NPC 09', 21, 19), ('NPC 25', 12, 20),
     ('NPC 18', 20, 20)), 1)]
STRIKE = [
    {'wait': 20}, S('pfm_walk_to(:player, 17, 20)'), MV('player', ['turn_up']),
    S('pbSEPlay("Crowd cheer", 60, 90)'), {'wait': 20},
    IF(tsd(), [MV(TEO167, show11('TEO', 2))]),                                  # he came home alive: up the pole, nailing the banner
    IF(tsd(), [
        # (Teo is up the pole on a rope, nailing a banner with his left hand; the fingers of his right are glass.)
        S('pfm_face("%s", :player)' % TEO167), {'anim': [TEO167, 3]},
        P('TEO', 'happy', "You came! Look at this. Look at all of them.", '', TEO167),
        N('Teo', "I told her. I told her a thousand people would come out if she asked them properly.")],
       ['Under the banner, a photograph under glass. Chalked beneath it: TEO REYES. FIXED AT IRONREACH. CARRIED HOME.']),
    P('MARISOL', 'angry', "This morning the Thane's levy officers took forty of our sleds for his war.", '', MARI167),
    N('Marisol', "Forty. Off our quay, out of our barns, without a vote."),
    N('Marisol', "And for a year Meridian's been drinking our river at night and calling it \"within tolerance\"."),
    N('Marisol', "Well. Rimeholt was within tolerance. Ask them."),
    MV(MARI167, ['turn_right', {'wait': 20}, 'turn_down']),                       # she points at the refugees
    N('Marisol', "Ask them how tolerant the lake was."),
    P('MARISOL', 'neutral', "So here's the motion. We cut the Lattice. Tonight. With our own saws.", '', MARI167),
    N('Marisol', "And the Guild runs food to Skaldfast for the families on the front: on our sleds, on our say. Not on Eirik's. All in favour."),
    *[MV(n, ['turn_up'], wait=False) for n, _s, _x, _y in GUILD], S('pbSEPlay("Crowd cheer", 100, 100)'), {'wait': 50},   # a thousand hands
    # (Dusk. The whole quay goes down to the Lattice intake with saws.)
    S('pfm_tone(-40, -50, -10, 30, 60)'), {'wait': 60},
    S('2.times { pbSEPlay("Anim/Slash10", 80, 50); pbWait(0.9) }\npbSEPlay("Anim/Earth4", 100, 50)\npbBGMFade(1.0)'), {'wait': 40},
    S('pbSEPlay("Anim/Water5", 90, 70) rescue nil\npfm_shake(3, 12, 20)'), {'wait': 40},   # the river turns; the Ebb runs backward, uphill
    {'var': ['EBB_STATE', 3]}, {'switch': ['CH11_EBB_STRIKE', True]},
    S('pbSEPlay("Crowd cheer", 100, 110)'), {'wait': 60},
    # (Lamps on the coast road. A column of grey coats with batons and a wagon of new cable; a foreman with a megaphone.)
    MV(FOREMAN167, show11('trainer_MERIDIAN_DIRECTORATE', 8) + ['through_on', 'up', 'up', 'up', 'through_off'], wait=False),
    *[MV(n, show11('trainer_MERIDIAN_AGENT_M', 8) + ['through_on', 'up', 'up', 'through_off'], wait=False) for n in BREAKERS],
    {'waitmove': True}, S('pfm_face(:player, "%s")' % FOREMAN167),
    N('Directorate Foreman', "By order of the Mandate, this is an unlawful obstruction of critical Fellowship infrastructure."),
    N('Directorate Foreman', "Disperse, and nobody gets hurt."),
    *[MV(n, ['turn_right'], wait=False) for n, _s, _x, _y in GUILD], MV(MARI167, ['turn_right']), {'wait': 20},   # the Guild links arms
    IF(tsd(), [
        P('TEO', 'angry', "Come and take it, then.", '', TEO167),
        P('MARISOL', 'neutral', "Teo. Shut up.", '', MARI167), {'wait': 20},
        N('Marisol', "He's right, though.")],
       [P('MARISOL', 'angry', "Nobody gets hurt.", '', MARI167),
        N('Marisol', "You'll want to look at that pole."),
        P('MARISOL', 'crying', "He was nineteen. Nineteen.", '', MARI167),
        N('Marisol', "Tell me again how the Hollow are the monsters.")]),
    S('pbSEPlay("Anim/Slash1", 70, 80)'), S('pfm_face("%s", :player)' % MARI167), {'wait': 30},   # batons drawn; she finds you
    CH(["Stand on the line with Marisol.", "Talk the foreman down."], [
        [S('pf_choose(:ch11_strike, :stand)'),
         S('pfm_walk_to(:player, 17, 18)'), MV('player', ['turn_right']), {'wait': 10},      # you take her arm
         P('MARISOL', 'happy', "Thought you might.", '', MARI167),
         S('pfm_ch11_strike'),
         MV(FOREMAN167, ['turn_up']), {'wait': 30},
         N('Directorate Foreman', "...I'm writing this up as \"infrastructure unrecoverable\"."),
         *[MV(n, ['through_on', 'down', 'down', 'down', {'opacity': 0}], wait=False) for n in BREAKERS + [FOREMAN167]], {'wait': 60},
         P('MARISOL', 'sad', "You know what Teo used to say?", '', MARI167),
         N('Marisol', "That I'd stand up to anyone but never on anyone's side."),
         S('pfm_face("%s", :player)' % MARI167), {'wait': 20},
         N('Marisol', "You picked a side. I'll remember that till I'm old.")],
        [S('pf_choose(:ch11_strike, :mediate)'),
         S('pfm_walk_to(:player, 24, 20)'), MV('player', ['turn_down']), {'wait': 80},        # hands open, between the lines; you talk
         MV(FOREMAN167, ['turn_up']), {'wait': 30},                                         # he lowers the megaphone
         N('Directorate Foreman', "...Fine. \"Infrastructure under review.\""),
         N('Directorate Foreman', "We'll come back with lawyers instead. That do?"),
         *[MV(n, ['through_on', 'down', 'down', 'down', {'opacity': 0}], wait=False) for n in BREAKERS + [FOREMAN167]], {'wait': 60},
         MV(MARI167, ['turn_down']),
         P('MARISOL', 'neutral', "That was clever. Polite.", '', MARI167),
         N('Marisol', "Nobody got a bruise."),
         N('Marisol', "And you never said which side you were on. Not once."),
         N('Marisol', "I was listening.")]]),
    S('pfm_tone(0, 0, 0, 0, 40)'),
    {'var': [STEP, 9]}]

# --- 720 the harpooner on the resting sled; 730 Anchorhold: "LARCH SPEAKS TONIGHT" (9 -> 10, STORY_CHAPTER 12)
HARPOONER720 = [N('Harpooner', "My nan's house went under in the Thaw. So I'm going to fight Ashkaar."), {'wait': 40},
                N('Harpooner', "That doesn't really follow, does it. Everyone's going, though.")]
LOADER730 = 'Gale Post Loader (Airship to 732)'
QUEST12 = S('if !pfm_quest(:eighteen_roads, "Eighteen Roads", "Skyreach. Odessa Gale\'s eleventh badge, and whatever Larch is going to say.")\n'
            '  $PokemonGlobal.pf_quests[:eighteen_roads][:text] = "Skyreach. Odessa Gale\'s eleventh badge, and whatever Larch is going to say."\n'
            '  pbMessage("\\\\se[GUI save choice]" + _INTL("QUEST LOG: \\"Eighteen Roads\\" — Skyreach. Odessa Gale\'s eleventh badge, and whatever Larch is going to say."))\n'
            'end')
TO_732 = {'transfer': {'map': 732, 'x': 8, 'y': 34, 'dir': 'right'}}
LARCH_SPEAKS = [
    {'wait': 16}, S('pfm_walk_to(:player, 28, 14)'), MV('player', ['turn_up']),
    # (A Gale Post mail-ship loading in a hurry; off its stern, a long banner in red letters.)
    S('pbSEPlay("Anim/Wind1", 60, 90) rescue nil'), 'LARCH SPEAKS TONIGHT.',
    MV(LOADER730, ['turn_left', {'wait': 10}, 'turn_right']),
    N('Gale Post Loader', "All of it! Every sack! Captain wants us over Skyreach by dark!"),
    MV(LOADER730, ['turn_down']), {'anim': [LOADER730, 3]},                         # he sees you
    N('Gale Post Loader', "You! You're the one with no colour. The Professor's lot."),
    N('Gale Post Loader', "Captain Gale said if you turned up to put you on."),
    N('Gale Post Loader', "She didn't say why. She never says why."),
    CH(["Go aboard."], [[]]),
    # (The ship slips its mooring. Anchorhold falls away; the sands and the Thane's host; south, the forest; the Crownwall.)
    S('pfm_fade_out(30)'), S('pbSEPlay("Anim/Wind1", 90, 60) rescue nil'), {'wait': 40},
    {'wait': 60},
    {'var': [STEP, 10]}, {'var': ['STORY_CHAPTER', 12]},
    QUEST12,
    TO_732]
LOADER_FERRY = [N('Gale Post Loader', "All of it! Every sack! Captain wants us over Skyreach by dark!"),
                S('pfm_fade_out(20)'), TO_732]


def the_close():
    r_edit('705_frostfang_pass_2f.yaml', 705, [r_add(
        at(ev("Bryn counts the column", dict(OFF), page(BRYN_COUNT, cond=V(8), trigger='autorun', through=True),
              page([], cond={'self': 'A'}, through=True), page([], cond=V(9), through=True)), 2, 1))])
    r_edit('704_frostfang_pass.yaml', 704, [r_add(
        hid(JUNO_FORK, 32, 58, V(9)),
        *[at(ev('The fork %d' % x, dict(OFF), page(THE_FORK, cond=V(8), trigger='touch', through=True),
                page([], cond=V(9), through=True)), x, 61) for x in (30, 31, 32, 33, 34)])])
    r_edit('167_ebbmouth_mill_quay.yaml', 167, [r_add(
        at(ev('The Ebbmouth Strike', dict(OFF), page(STRIKE, cond=V(8), trigger='autorun', through=True),
              page([], cond=V(9), through=True)), 3, 1),
        at(ev(MARI167, dict(OFF), page([], 'MARISOL', 'down', cond=V(8)), page([], cond=V(9), through=True)), 16, 17),
        at(ev(TEO167, dict(OFF), page([IF(tsd(), [P('TEO', 'happy', "You came! Look at this. Look at all of them.", '', TEO167)],
                                          ['TEO REYES. FIXED AT IRONREACH. CARRIED HOME.'])], cond=V(8)),
              page([], cond=V(9), through=True)), 14, 17),
        hid(FOREMAN167, 26, 26, V(9)), hid(BREAKERS[0], 25, 26, V(9)), hid(BREAKERS[1], 27, 26, V(9)),
        *[at(ev(n, dict(OFF), page([], s, 'up', cond=V(8)), page([], cond=V(9), through=True)), x, y) for n, s, x, y in GUILD])])
    r_edit('720_the_thanes_sled_road.yaml', 720, [r_pages('Young War-Sled Harpooner', [page(HARPOONER720, 'trainer_ISENMAR_SOLDIER_M', 'down')])])
    r_edit('730_anchorhold.yaml', 730, [
        r_pages(LOADER730, [page([N('Gale Post Loader', "All of it! Every sack! Captain wants us over Skyreach by dark!")], 'NPC 18', 'down'),
                            page(LOADER_FERRY, 'NPC 18', 'down', cond=V(10))]),
        r_add(at(ev('Larch Speaks Tonight', dict(OFF), page(LARCH_SPEAKS, cond=V(9), trigger='autorun', through=True),
                    page([], cond=V(10), through=True)), 1, 1))])
    print('maps 705 / 704 / 167 / 720 / 730: the column south, the Strike, the close staged')


def main():
    hart_road()
    sled_road()
    the_close()
    import yaml
    def spec_events(mid):
        return next(d for d in yaml.safe_load_all(open(os.path.join(SL.HERE, 'specs', FILES[mid]))) if d and d.get('id') == mid)['events']
    s300 = spec_events(300)
    print('map 303: %d events' % SL.patch(FILES[303], 303, events_303(), {'Ice-Climber Halvor': HALVOR}, TAG))
    print('map 300: %d events' % SL.patch(FILES[300], 300, events_300(s300), night_pages(s300, ('Harpooner Watch', 'Harbour Skater')), TAG))
    print('map 301: %d events' % SL.patch(FILES[301], 301, events_301(), None, TAG))
    print('map 306: %d events' % SL.patch(FILES[306], 306, events_306(), None, TAG))
    print('map 307: %d events' % SL.patch(FILES[307], 307, events_307(), {DELEGATE: [page([], cond=V(7))]}, TAG))
    sets = {300: townsfolk_300(), 301: {CLERK: clerk_pages()}, 304: {'Sled-Wright': SLED_WRIGHT}}
    for mid, table in sorted(sets.items()):
        for name, pages in table.items():
            n = SL.set_pages(FILES[mid], mid, name, pages, TAG)
            if not n and not any(e.get('name') == name for e in spec_events(mid)):
                raise SystemExit('story_ch11: no event %r on map %d' % (name, mid))
            print('map %d: %-32s %d changed' % (mid, name, n))
    print('map 304: stage %s' % sorted(SL.replace_lines(FILES[304], 304, STAGE_304, TAG).values()))
    # 301: the guest bench is the night's bed; the Center's screen on the third day
    s301 = spec_events(301)
    for name in ('Guest Rest Bench', 'Guest Rest Bench East'):
        print('map 301: %-32s %d changed' % (name, SL.set_pages(FILES[301], 301, name, bench_pages(s301, name), TAG)))
    print('map 301: %d events (screen)' % SL.patch(FILES[301], 301, events_301(), SCREEN_301, TAG))
    # 309 the Thaw night; Alexandra after the court
    print('map 309: %d events' % SL.patch(FILES[309], 309, events_309(), None, TAG))
    print('map 309: Alexandra %d changed' % SL.set_pages(FILES[309], 309, 'Alexandra', alexandra_pages(spec_events(309)), TAG))
    # 314 dawn
    print('map 314: %d events' % SL.patch(FILES[314], 314, events_314(), None, TAG))
    for x in (15, 16, 17):
        print('map 308: South to Ice Vault Depths %d: %d changed' % (x, SL.set_pages(FILES[308], 308, 'South to Ice Vault Depths %d' % x, DEPTHS_ARCH, TAG)))
    # Gym 10: Anja's words and fight (313), Liv's first-fall line and her hint (311 / 312 / 315), 315's safety lines
    print('map 313: %s %d changed' % (ANJA_W, SL.set_pages(FILES[313], 313, ANJA_W, ANJA_PAGES, TAG)))
    for mid in (311, 312, 315):
        evs = [liv_fall()] if mid in (311, 312) else [safety_line('Safety line (north)', 4, 4), safety_line('Safety line (south)', 4, 11)]
        print('map %d: %d events' % (mid, SL.patch(FILES[mid], mid, evs, None, TAG)))
        print('map %d: Apprentice Liv %d changed' % (mid, SL.set_pages(FILES[mid], mid, 'Apprentice Liv', liv_pages(spec_events(mid)), TAG)))


if __name__ == '__main__':
    main()
