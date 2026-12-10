#!/usr/bin/env python3
"""story_ch15: Chapter 15, "The Hollow Cathedral" (story/34_SCRIPT_CH15.md), on the maps that are built: Gemini's
Gravenmoor and Gym 14 (layouts/gravenmoor_town.py 380-384, gravenmoor_gym.py 390-394), Vigil (batch6d_waystations.py
770 / 771), the Barrow, the Reverse Depths and the Hush (batch6d_antumbra_crypts.py 804-806, 808), Duneholt's Terrace
Bazaar (duneholt_exterior.py 200) and the war maps (war_craft.py 920 925 926 928 930). A STORY LAYER (storylayer.py):
events are upserted by name, Gemini's events get new pages with set_pages (they keep their place), nothing else in
those specs changes. Stage helpers: mapgen/ruby/027_Gravenmoor.rb.

Gemini staged most of these beats as one Ruby blob an event, with the bracketed narration printed as boxes, lines
merged and reworded, and some invented ones ("Ysolde (voice from the porch)"). Here they are the script's words, one
box a line, and the bracketed narration is played (move routes, tones, sounds, the code-drawn echo plates).

CH15_STEP (V136, design/FLAGS.md), map by map:
  200 Terrace Bazaar     War 2, the War Convoy: the caravan-mother, Marisol's letter, :war_convoy        0 (-> 1 on :refuse)
  930 / 926 / 925        the walk: the line west, the Convoy marker, the sledges in your footprints
                         (pf_echo_follow), the Steamline patrol (Torvald + Esk, double, :BLEED)
  920 the Rimed Sands    the trench-head: Teo (TEO_SAVED), Frigibax "Sledge"                              0 -> 1
  920 (200 on :refuse)   Odessa's skiff; it sets you down on the Jawbone Ridge (780), by the boarded headframe;
                         from there on foot: 780 -> 770 Vigil -> 771
  771 Vigil's Center     the Siege news                                                                   1 -> 2
  770 -> 781 -> 790      Hindmoor and the Downflame Road, on foot (the script's route trainers on 780 781 790 800)
  380 Gravenmoor         "Louder" (Dask, then Ysolde)                                                     2 -> 3
  380                    "The Dead Are Bad at This" (3-5), AN_ALDOUS_DOOR, the Cathedral doors (shut until 4)
  383 Vane Hall          Kestrel; the five rooms in the night's order; the hall                           3 -> 4
  390 / 394 Gym 14       Ysolde's Narthex line; the Warden Arena: gym_battle(pfm_gym(:LEADER_YSOLDE), double: true),
                         the Knell Badge, TM30 (the rooms' proof: mapgen/puzzles/cathedral.py)            4 -> 5
  391 the Living Nave    CE-1 "AF 290, Through Her Eyes" (S141)                                           5 -> 6
  391                    GO_ECHO in the Choir loft; K6 by itself when you leave the loft or the altar step
                         (or speak to him), :ch15_kestrel (S142, V114 = 3)                                6 -> 7
  380                    the moor's edge (from the Cathedral steps); Morwen's grave, MORWEN'S RING        7 -> 8
  380 -> 926 -> 928      War 3, The Taken: the Dominar, Anja's cage, :war_prisoner (the cage guard on
                         :free and the Isenmar lines on 920; on :exchange the caravan well between the
                         lines, which is 926's own well at (36, 33): the script's "or staged on 926")      8 -> 9
  805 Barrow Sanctum     the barrow-door into the sky                                                     9 -> 10
  806 Reverse Depths     Giratina (S143); the black pane (:ch15_look_back, only ruin_unlocked)            10 -> 11
  808 the Hush           the far edge: the sound comes back; STORY_CHAPTER 16                             11 -> 12
The chapter opens where Ch14 closed, on Hindmoor's border stones (781): the quest log sends you south by the track,
810 the Dry Tide, to Duneholt's bazaar (200). The convoy's follow sequence cuts 200 -> 930 -> 926 -> 925 (the maps are
joined on foot too: 200 - 810 - 930 - 926 - 925 - 920). No step is set on 780, 781, 790, 800 or 810.
Not built: 395 Morwen's Chapel (Gemini put the lectern and four candles in 390's side chapel).

One scene per beat: Gemini's 016_Movies.rb :CH15_GLASSFALL (canon 391, staged on the stand-in 295, with Juno and
reworded lines) is not wired to any map; CE-1 is the map event here.

Run after gravenmoor_town.py / gravenmoor_gym.py / batch6d_*.py / duneholt_exterior.py / war_craft.py:
    python3 -I layouts/story_ch15.py
    python3 -I build.py 200 380 383 390 391 392 393 394 770 771 780 781 790 800 804 805 806 808 920 925 926 928 930 --no-preview"""
import copy, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from story_early import P, N, S, IF, CH, MV, ITEM, SW, page, ev
import story_early as SE
import storylayer as SL
import yaml

TAG = 'ch15'
STEP = 'CH15_STEP'
SE.NAMES.update({'YSOLDE': 'Ysolde', 'KESTREL': 'Kestrel', 'DASK': 'Dask', 'ODESSA': 'Odessa', 'TEO': 'Teo', 'ANJA': 'Anja',
                 'MORWEN': 'Morwen', 'EDDA': 'Edda', 'HROTHGAR': 'Dominar'})     # [name: Dominar] keeps Hrothgar's face
FILES = {200: '200_duneholt_terrace_bazaar.yaml', 380: '380_gravenmoor.yaml', 383: '383_vane_hall.yaml',
         390: '390_gravenmoor_gym_entrance.yaml', 391: '391_gravenmoor_gym_living_nave.yaml',
         392: '392_gravenmoor_gym_dead_nave.yaml', 393: '393_gravenmoor_gym_requiem_crypt.yaml',
         394: '394_gravenmoor_gym_warden_arena.yaml', 770: '770_vigil.yaml', 771: '771_vigil_pc.yaml',
         780: '780_the_jawbone_ridge.yaml', 781: '781_hindmoor.yaml', 790: '790_downflame_road.yaml',
         800: '800_the_noonless_road.yaml', 804: '804_barrow_of_the_wardens.yaml', 805: '805_barrow_sanctum.yaml', 806: '806_giratinas_reverse_depths.yaml',
         808: '808_the_hush.yaml', 920: '920_rimed_sands.yaml', 925: '925_steamline.yaml', 926: '926_glass_dunes.yaml',
         928: '928_command_pavilion.yaml', 930: '930_bone_carters_camp.yaml'}
GYM14 = 'pfm_gym(:LEADER_YSOLDE)'                     # [LEADER_YSOLDE,Ysolde] v0 / 100 / 200; the script's double: the event
                                                      # passes double: true (Core's GYMS row has no :double key: "whatever
                                                      # the event set"); the team is not touched
SHADE = 'pf_reflection_shade'
SLEDGE = 'pf_minecart'                                # stands in for a sand-runner sledge (no sledge sheet yet)


def V(n, **kw): return dict({'var': [STEP, n]}, **kw)
def CHAPTER(**kw): return dict({'var': ['STORY_CHAPTER', 15]}, **kw)
def at(e, x, y): e['at'] = [x, y]; return e
def show(sheet, d=2, op=255): return [{'graphic': [sheet, 0, d, 0]}, {'opacity': op}]
def walk_on(name, x, y):
    """an actor with no look of its own: a scene's move route or pfm_cast gives it one (and takes it away)"""
    return at(ev(name, page([], through=True)), x, y)
def moveto(who, x, y, face):
    return MV(who, [{'script': 'moveto(%d, %d)' % (x, y)}, 'turn_' + face])
def PC(expr, text): return '\\pf[PLAYER,%s]\\PN: %s' % (expr, text)
def pan(d, n, speed=3): return {'raw': [203, [d, n, speed]]}          # 2 down, 4 left, 6 right, 8 up
def cast(actors):
    """{name: (sheet, x, y, dir)} -> one pfm_cast call (025_Lucent.rb: look, place, facing; through, opacity 255)"""
    body = ', '.join('"%s" => ["%s", %d, %d, %d]' % (n, s, x, y, d) for n, (s, x, y, d) in actors.items())
    return S('pfm_cast({ %s })' % body)
def uncast(names): return cast({n: ('', 0, 0, 2) for n in names})
def to(mid, x, y, d): return {'transfer': {'map': mid, 'x': x, 'y': y, 'dir': d}}
def se(name, vol=80, pitch=100): return S('pbSEPlay("%s", %d, %d) rescue nil' % (name, vol, pitch))
def flag(name): return '(pf_flag(:%s) == true)' % name                 # strictly true / false (Essentials v21 IF)
def chose(key, val): return '(pf_choice(:%s) == :%s)' % (key, val)
def step_is(n): return '($game_variables[@@%s] == %d)' % (STEP, n)
def quest(text):
    """Eighteen Roads, the act's one quest line, rewritten (pfm_quest only logs a new id)"""
    t = text.replace('"', '\\"')
    return S('if !pfm_quest(:eighteen_roads, "Eighteen Roads", "%s")\n'
             '  $PokemonGlobal.pf_quests[:eighteen_roads][:text] = "%s"\n'
             '  pbMessage("\\\\se[GUI save choice]" + _INTL("QUEST LOG: \\"Eighteen Roads\\" — %s"))\n'
             'end' % (t, t, t))
BACK = MV('player', ['dir_fix_on', 'backward', 'dir_fix_off'])
def watcher(expr, wait=10):
    """a flag or a place can't be a page condition: a quiet parallel page turns it into the event's self switch A
    (the expression is strictly true / false: in v21 a script branch that returns nil runs neither branch)"""
    return page([IF('((%s) ? true : false)' % expr, [{'selfswitch': ['A', True]}], [{'wait': wait}])], trigger='parallel', through=True)
def staged(name, expr, scene, start, done, x):
    """a scene that starts by itself when `expr` holds: nothing / the watcher (from `start`) / the scene (autorun on
    self switch A; it must end by setting self switch B, or by turning A off again) / done"""
    return at(ev(name, page([]), dict(watcher(expr), cond=start), page(scene, cond={'self': 'A'}, trigger='autorun'),
                 page([], cond={'self': 'B'}), page([], cond=done)), x, 0)
def convoy_is(what): return 'pfm_get(:ch15_convoy) == :%s && $game_variables[@@%s] == 0' % (what, STEP)
def fade_walk(name, steps, d='left'):
    """walks off and thins out: into the fog, into the steam"""
    r = ['through_on']
    for i in range(steps): r += [d, {'opacity': max(0, 255 - (i + 1) * (255 // steps))}]
    return MV(name, r + [{'opacity': 0}])


# ============================================================================================ 200 War 2, the War Convoy
CM, RUNNER = 'Caravan-mother (convoy)', 'Sled-runner (convoy)'
SLEDGES_200 = ['Bazaar sledge %d' % i for i in range(1, 5)]
LETTER = [
    se('GUI storage put down', 60, 130),                                         # a letter, handed over
    '"Two cargoes in the bazaar. I bought both. Under the left tarps, food: grain, salt-fish, milk powder for the Skaldfast creche. Under the right, Frost-Plate shards and Never-Melt Ice from the Ebb yards."',
    '"Skaldfast\'s walls hold three days on either. Not both: the sledges won\'t take both through the steam."',
    '"Whichever you walk in, I\'ll stand behind. Whichever you leave, my people sell back to the bazaar, and the caravan-mothers give it to the refugees here."',
    '"Nobody strikes the Unimprinted. Prove it. — M."']
TO_THE_WALK = [S('pfm_set(:ch15_convoy, :walk)'), S('pfm_fade_out(20)'), to(930, 40, 16, 'left')]
CONVOY = [
    IF('(pf_choice(:war_convoy) != nil)', [                                       # after a lost patrol: the convoy waits
        S('pfm_face("%s", :player)' % RUNNER), {'wait': 10},
        S('pfm_set(:ch15_convoy, :marker)'), S('pfm_fade_out(20)'), to(925, 22, 15, 'left'), {'exit': True}]),
    # the Terrace Bazaar before the stalls open; under green awnings twelve sledges on sand-runners, roped and tarped;
    # at the head of the line an old caravan-mother, veiled, holding a lantern that's already out
    MV('player', ['turn_left']), S('pfm_face("%s", :player)' % CM), {'wait': 16},
    N('Caravan-mother', "The Unimprinted. Good."),
    N('Caravan-mother', "My house leads you to the glass. Past the glass, the glass is yours."),
    S('pfm_face("%s", :player)' % RUNNER), MV(RUNNER, [{'jump': [0, 0]}]),
    N('Sled-runner', "Captain Reyes says read it before you decide."),
    N('Sled-runner', "Then decide quick. Siege closes tonight."),
    *LETTER,
    CH(["Walk the food in.", "Walk the Frost-Plate shards in.", "I won't walk a war."], [
        [S('pf_choose(:war_convoy, :relief)'),
         MV(RUNNER, ['turn_down', 'wait 12']), se('Anim/Wind1', 50, 130),         # uncovering the left tarps
         N('Sled-runner', "Milk powder. Fifty sacks of it."),
         N('Sled-runner', "The Thane'll hate it. The creche won't."),
         *TO_THE_WALK],
        [S('pf_choose(:war_convoy, :arms)'),
         MV(RUNNER, ['turn_down', 'wait 12']),
         N('Sled-runner', "Right. Harpoons. Skaldfast'll hold."),
         {'wait': 30},
         N('Sled-runner', "Somebody on the other side won't."),
         *TO_THE_WALK],
        [S('pf_choose(:war_convoy, :refuse)'),
         N('Caravan-mother', "Then the bazaar eats today. That's not nothing, child."),
         MV(CM, ['turn_left', 'wait 20']),                                       # she turns the camel
         N('Caravan-mother', "Marisol will be angry. Marisol is often angry."),
         N('Caravan-mother', "The bazaar is often hungry."),
         S('pfm_fade_out(16)'), {'var': [STEP, 1]}, {'wait': 10}, S('pfm_fade_in(16)')]], cancel=0)]

def events_200():
    line = [at(ev(n, page([]), page([], SLEDGE, 'left', cond=CHAPTER()), page([], cond=V(1))), 10 + 2 * i, 24)
            for i, n in enumerate(SLEDGES_200)]
    strip = [at(ev('Green awnings %d' % (i + 1), page([]), page(CONVOY, cond=CHAPTER(), trigger='touch', through=True),
                   page([], cond=V(1))), 8, 22 + i) for i in range(2)]
    return line + strip + [
        at(ev(CM, page([]), page(CONVOY, 'NPC 04', 'left', cond=CHAPTER()), page([], cond=V(1))), 5, 23),
        at(ev(RUNNER, page([]), page(CONVOY, 'NPC 20', 'right', cond=CHAPTER()), page([], cond=V(1))), 7, 24),
        # on :refuse Odessa's skiff comes down outside the Gale Post
        at(ev("Odessa's skiff (Duneholt)", page([]),
              page([{'selfswitch': ['A', True]}, IF(chose('war_convoy', 'refuse') + ' && ' + step_is(1), skiff('Odessa (Duneholt)'))],
                   cond=V(1), trigger='autorun'),
              page([], cond={'self': 'A'}), page([], cond=V(2))), 14, 0),
        walk_on('Odessa (Duneholt)', 15, 0)]


# ============================================================================================ the walk: 930 -> 926 -> 925
def line_walk(n, mother, sledges):
    return [MV(mother, ['left'] * n, wait=False),
            *[MV(s, ['wait %d' % (4 * (i + 1))] + ['left'] * n, wait=False) for i, s in enumerate(sledges)],
            MV('player', ['left'] * n), {'waitmove': True}]

CM930, SL930 = 'Caravan-mother (camp)', ['Camp sledge %d' % i for i in (1, 2, 3)]
CAMP = [                                                                          # the convoy line passes the carters' camp
    {'selfswitch': ['A', False]},
    cast({CM930: ('NPC 04', 37, 16, 4), **{s: (SLEDGE, 41 + i, 16, 4) for i, s in enumerate(SL930)}}),
    moveto('player', 39, 16, 'left'), S('pfm_fade_in(20)'),
    *line_walk(9, CM930, SL930),
    S('pfm_set(:ch15_convoy, :dunes)'), S('pfm_fade_out(16)'), uncast([CM930] + SL930), to(926, 57, 30, 'left')]

CM926, SL926 = 'Caravan-mother (dunes)', ['Dunes sledge %d' % i for i in (1, 2, 3)]
DUNES = [                                                                         # west across the Glass Dunes
    {'selfswitch': ['A', False]},
    cast({CM926: ('NPC 04', 55, 30, 4), **{s: (SLEDGE, 58 + i, 30, 4) for i, s in enumerate(SL926)}}),
    moveto('player', 57, 30, 'left'), S('pfm_fade_in(20)'), se('Anim/Wind1', 50, 80),
    *line_walk(12, CM926, SL926),
    S('pfm_set(:ch15_convoy, :marker)'), S('pfm_fade_out(16)'), uncast([CM926] + SL926), to(925, 22, 15, 'left')]

CM925, SL925 = 'Caravan-mother (marker)', ['Sledge %d' % i for i in (1, 2, 3)]
MARKER = [
    {'selfswitch': ['A', False]},
    cast({CM925: ('NPC 04', 20, 15, 4)}),
    moveto('player', 22, 15, 'left'),
    *[moveto(s, 23 + i, 15, 'left') for i, s in enumerate(SL925)],
    *[S('pfm_selfsw("%s", "A", true)' % s) for s in SL925],
    S('pfm_fade_in(20)'), {'wait': 10},
    # at the Convoy marker she stops and turns her camel round
    MV(CM925, ['turn_right', 'wait 10']),
    N('Caravan-mother', "Past the glass, the glass is yours."),
    MV(CM925, ['through_on', 'down', 'right', 'right', {'opacity': 160}, 'right', 'right', {'opacity': 0}]),
    uncast([CM925]),
    # the PC walks point into the steam; the sledges follow the PC's footprints exactly
    S('pf_echo_follow(:convoy, %s, spacing: 1)' % str(SL925).replace("'", '"')),
    S('pfm_set(:ch15_convoy, :steam)')]

DRAGON, TORVALD, ESK = 'Patrol Dragonite', 'Rider Torvald', 'Rider Esk'
PATROL = [
    {'selfswitch': ['A', False]},                                                 # re-armed: a loss whites out to the Center
    # wingbeats; a Dragonite lands across the path, steam boiling off its wings; two riders in dragonhide
    se('Anim/Wind8', 90, 70), {'wait': 12}, se('Anim/Wind8', 90, 60),
    S('x = $game_player.x; y = $game_player.y\n'
      'pfm_cast({ "%s" => ["Followers/DRAGONITE", x - 3, y, 6], "%s" => ["trainer_ASHKAAR_OFFICER", x - 2, y - 1, 6], '
      '"%s" => ["trainer_ASHKAAR_SOLDIER_M", x - 2, y + 1, 6] })' % (DRAGON, TORVALD, ESK)),
    MV('player', ['turn_left']),
    MV(DRAGON, [{'jump': [0, 0]}]), S('pfm_shake(4, 14, 10)'), se('Anim/Earth1', 80, 80),
    S('pbSEPlay("Cries/DRAGONITE", 80, 100) rescue nil'), S('pfm_flash(255, 255, 255, 6, 90)'), {'wait': 10},
    N('Ashkaar Rider', "Halt! Sledges into Skaldfast. Under whose banner?"),
    IF(chose('war_convoy', 'relief'),
       [N('Ashkaar Rider', "Food, the runners say. Everyone says food."),
        N('Ashkaar Rider', "Show me, or show me your Pokémon.")],
       [N('Ashkaar Rider', "Food, the runners say."),
        MV(TORVALD, ['through_on', 'right', 'wait 16']), se('Anim/Sword1', 60, 120),   # he lifts a tarp with his spear
        MV(TORVALD, ['dir_fix_on', 'left', 'dir_fix_off']),
        N('Ashkaar Rider', "...Food. Draw.")]),
    IF('pfm_ch15_patrol', [
        IF(chose('war_convoy', 'relief'),
           [MV(TORVALD, ['wait 20']),                                             # looking at the milk powder
            N('Ashkaar Rider', "...Go on."),
            N('Ashkaar Rider', "Dominar's orders are \"no arms past the glass\"."),
            N('Ashkaar Rider', "He never said anything about milk.")],
           [N('Ashkaar Rider', "The Dominar will hear the Unimprinted carry harpoons now."),
            N('Ashkaar Rider', "Remember who you used to be.")]),
        # they go up into the steam
        se('Anim/Wind8', 80, 80),
        MV(TORVALD, ['through_on', 'up', {'opacity': 120}, 'up', {'opacity': 0}], wait=False),
        MV(ESK, ['through_on', 'up', {'opacity': 120}, 'up', {'opacity': 0}], wait=False),
        MV(DRAGON, ['through_on', {'jump': [0, -3]}, {'opacity': 0}]), {'waitmove': True},
        uncast([DRAGON, TORVALD, ESK]),
        S('pfm_set(:ch15_convoy, :through)'), {'selfswitch': ['B', True]}],
       [{'exit': True}])]                                                         # LOSE: whiteout; the convoy waits at the marker

def events_925():
    sledges = [at(ev(s, page([], through=True), page([], SLEDGE, 'left', cond={'self': 'A'}, through=True), page([], cond=V(1))), 2 + i, 31)
               for i, s in enumerate(SL925)]
    return sledges + [
        staged('The Convoy marker (Ch15)', convoy_is('marker'), MARKER, CHAPTER(), V(1), 6),
        staged('The Steamline patrol', convoy_is('steam') + ' && $game_player.x <= 11', PATROL, CHAPTER(), V(1), 7),
        walk_on(CM925, 8, 0), walk_on(DRAGON, 9, 0), walk_on(TORVALD, 10, 0), walk_on(ESK, 11, 0)]


# ============================================================================================ 920 the trench-head (0 -> 1)
TEO, RUN1, RUN2, FRIG = 'Teo (trench-head)', 'Sled-runner (trench) 1', 'Sled-runner (trench) 2', 'Frigibax (Sledge)'
SL920 = ['Trench sledge %d' % i for i in (1, 2, 3)]
TRENCH = [
    S('pf_echo_follow(:stop)'), S('pfm_fade_out(12)'),
    moveto('player', 54, 14, 'left'),
    cast({RUN1: ('NPC 20', 53, 13, 2), RUN2: ('NPC 21', 53, 15, 8), FRIG: ('Followers/FRIGIBAX', 52, 15, 6),
          **{s: (SLEDGE, 55 + i, 14, 4) for i, s in enumerate(SL920)}}),
    IF(flag('TEO_SAVED'), [cast({TEO: ('TEO', 52, 14, 6)})]),
    S('pfm_fade_in(20)'),
    # the sledges come out of the steam into the trenches; sled-runners cheer, very quietly, because there are snipers
    MV(RUN1, [{'jump': [0, 0]}], wait=False), MV(RUN2, [{'jump': [0, 0]}]), se('Crowd gasp', 25, 120), {'wait': 16},
    IF(flag('TEO_SAVED'), [
        P('TEO', 'neutral', "Marisol said you'd come. She said it like a threat.", '', TEO),
        N('Teo', "Get the sledges into the ditch, I'll get them over the glacier tonight."),
        {'wait': 30},
        P('TEO', 'sad', "...Thanks. For the Fault, too. If that was you.", '', TEO),
        N('Teo', "Somebody said it was you.")]),
    S('pfm_face("%s", :player)' % RUN2), MV('player', ['turn_down']),
    N('Sled-runner', "Ashkaar's got dragons. Isenmar's got one."),
    N('Sled-runner', "It hates the cold, and it hates dragons, and it pulled a sledge all the way here out of spite."),
    N('Sled-runner', "Take it. It likes you, and I'm not sure it likes anybody."),
    MV(FRIG, [{'jump': [0, 0]}]),
    S('pf_event_gift(:CH15_SLEDGE)'),
    {'var': [STEP, 1]}, S('pfm_set(:ch15_convoy, :done)'),
    S('pfm_fade_out(12)'), uncast([TEO, RUN1, RUN2, FRIG] + SL920), {'selfswitch': ['B', True]}, S('pfm_fade_in(12)')]

# Odessa's skiff (the Rimed Sands lookout; on :refuse outside Duneholt's Gale Post). She sets you down on the Jawbone
# Ridge (780), on the crest under the boarded Darkglass headframe; Vigil is the west gate, on foot.
def skiff(odessa):
    return [
        # a Gale Post skiff comes down out of the white sky on a long rope, rocking; Odessa leans over the gunwale
        S('pfm_shadow_pass(50, 80)'), se('Anim/Wind1', 70, 90),
        S('pfm_cast({ "%s" => ["ODESSA", $game_player.x, $game_player.y - 1, 2] })' % odessa),
        MV(odessa, [{'jump': [0, 0]}]), MV('player', ['turn_up']),
        P('ODESSA', 'happy', "Mail's mail! Get in.", '', odessa),
        N('Odessa', "You're overdue at a graveyard, and I've a sack for Vigil that won't deliver itself."),
        # the skiff lifts; she looks west at the smoke
        S('pfm_tone(90, 90, 100, 40, 24)'), se('Anim/Wind8', 70, 110), MV(odessa, ['turn_left', 'wait 20']),
        P('ODESSA', 'neutral', "I fly both sides' mail now.", '', odessa),
        N('Odessa', "Same sack. I read nothing. I know everything."),
        N('Odessa', "You'd be amazed what a war says in its letters home."),
        MV(odessa, ['turn_down']),                                               # the Jawbone Ridge comes up under you
        N('Odessa', "If they take somebody worth fetching, I'll come back for you."),
        N('Odessa', "Don't make that face. They will."),
        S('pfm_fade_out(24)'), uncast([odessa]),
        to(780, 48, 16, 'left')]

ANJA_920 = 'Anja (Isenmar lines)'
SKIFF_HOME = [S('pfm_fade_out(20)'),
              P('ODESSA', 'neutral', "Mail's mail. People are mail too, if you squint."),
              to(380, 68, 57, 'right')]
FREED = [                                                                         # :free, after the cage guard
    {'selfswitch': ['B', True]}, S('pfm_set(:ch15_taken, :done)'),
    # you walk her out through the Steamline the way you walked the sledges, in your own footsteps
    moveto('player', 54, 14, 'left'), cast({ANJA_920: ('ANJA', 53, 14, 4)}),
    S('pfm_fade_in(24)'), {'wait': 20},
    P('ANJA', 'neutral', "Every time someone saves me, I owe them a count I can't pay.", '', ANJA_920),   # not looking back
    {'wait': 30},
    N('Anja', "I'll start a new ledger. Yours is the first line."),
    fade_walk(ANJA_920, 5), uncast([ANJA_920]),
    *SKIFF_HOME]

def events_920():
    return [staged('The trench-head (Ch15)', convoy_is('through'), TRENCH, CHAPTER(), V(1), 2),
            at(ev("Odessa's skiff (Rimed Sands)", page([]),
                  page([{'selfswitch': ['A', True]}, IF('!' + chose('war_convoy', 'refuse') + ' && ' + step_is(1), skiff('Odessa (Rimed Sands)'))],
                       cond=V(1), trigger='autorun'),
                  page([], cond={'self': 'A'}), page([], cond=V(2))), 3, 0),
            staged('The Isenmar lines (Anja)', 'pfm_get(:ch15_taken) == :free', FREED, V(9), V(10), 4),
            walk_on('Odessa (Rimed Sands)', 5, 0), walk_on(TEO, 6, 0), walk_on(RUN1, 7, 0), walk_on(RUN2, 8, 0),
            walk_on(FRIG, 9, 0), walk_on(ANJA_920, 10, 0), *[walk_on(s, 11 + i, 0) for i, s in enumerate(SL920)]]


# ============================================================================================ 771 the Siege news (1 -> 2)
COURIER, CROWD = 'Gale Post courier (board)', ['Board crowd %d' % i for i in (1, 2, 3)]
SIEGE = [
    cast({COURIER: ('NPC 20', 15, 13, 8), CROWD[0]: ('NPC 10', 14, 13, 6), CROWD[1]: ('NPC 22', 16, 13, 4), CROWD[2]: ('NPC 03', 17, 13, 4)}),
    # a Gale Post courier, white with road dust, is pinning a sheet to the board while a crowd reads over his shoulders
    MV('player', ['up', 'right', 'right', 'turn_right']),
    se('GUI storage put down', 60, 120), {'wait': 12},
    N('Courier', "THE SIEGE OF SKALDFAST."),
    N('Courier', "Ashkaar's dragons have ringed the fortress and burned the sled-road on the Mast Glacier. The Ebb Guild is running sleds over the glacier from Anchorhold by night."),
    N('Courier', "A sortie on the Rimed Sands, repulsed. Taken by Ashkaar..."),
    # he reads the list; the crowd goes quiet at one name
    {'wait': 30}, *[MV(c, ['turn_down', 'wait 4', 'turn_up'], wait=False) for c in CROWD], {'wait': 30},
    N('Courier', "...Warden Anja Sorrel of Rimeholt."),
    S('pfm_face("%s", :player)' % COURIER), {'wait': 10},
    N('Courier', "Gale Post says you knew her. I'm sorry."),
    N('Courier', "She went west from the seams, didn't she. With a list."),
    S('pfm_quest(:ch15_the_taken, "The Taken", "Anja is held in the Ashkaar Siege Camp. Odessa says she\'ll come back for you.")'),
    {'var': [STEP, 2]}, {'var': ['WAR_STATE', 3]},
    S('pfm_fade_out(12)'), uncast([COURIER] + CROWD), S('pfm_fade_in(12)')]
CIRCULAR_771 = [page([IF('($game_variables[@@%s] >= 1 || $game_switches[@@CH14_GROUDON_DONE])' % STEP,
                         ["WARDENS' CIRCULAR",
                          N('Sahar', "Duneholt's well is at four feet and rising. I'm not crying, it's the dust."),
                          N('Kaito', "Congratulations."),
                          N('Sahar', "I said it's the dust.")],
                         ["WARDENS' CIRCULAR",
                          N('Juno', "IS ANYONE ELSE'S MIRROR DOING THE WINGS THING."),
                          N('Kaito', "Yes. Ignore it."), N('Celestine', "Do NOT ignore it.")])])]

def events_771():
    return [at(ev('The Siege news', page([]), page(SIEGE, cond=V(1), trigger='autorun'), page([], cond=V(2))), 0, 0),
            walk_on(COURIER, 1, 0), *[walk_on(c, 2 + i, 0) for i, c in enumerate(CROWD)]]

# Gemini's courier in the square read the news (merged, and from the wrong map): the script's is the Center's board
COURIER_770 = [page([N('Gale Post Courier', "Every dispatch from the front passes through Vigil's board before heading into Antumbra.")], 'NPC 20', 'down')]


# ============================================================================================ 380 "Louder" (2 -> 3)
DASK, YSO_GATE = 'Dask (gate)', 'Ysolde (lantern)'
LOUDER = [
    S('pfm_fade_out(1)'), moveto('player', 42, 64, 'up'),
    cast({DASK: ('DASK', 42, 61, 4), YSO_GATE: ('YSOLDE', 42, 53, 2)}),
    S('pfm_fade_in(24)'),
    # Gravenmoor: grey slate and lanterns, built among barrows; fog thick enough to lose your feet in; everywhere,
    # faint and grey, the echoes
    se('Anim/HealBell', 50, 60), pan(8, 5), {'wait': 50}, S('pfm_pan_home(24)'),
    MV('player', ['up', 'up']),
    # at the gate, waiting, an old man in a veil of mirror-chips
    P('DASK', 'neutral', "You came by the road. Good.", '', DASK),
    N('Dask', "Roads are honest. Mirrors are not."),
    P('DASK', 'sad', "The echoes are louder. Louder, the echoes.", '', DASK),
    N('Dask', "Since the Fault, since the boy came with his brass glove."),
    N('Dask', "Something behind the Glass is listening back."),
    MV(DASK, ['turn_down', 'wait 20']),                                          # looking at you, which he never does
    P('DASK', 'neutral', "You still haven't looked back.", '', DASK),
    N('Dask', "Good. Keep not doing it."),
    N('Dask', "One day you'll have to decide whether that's a rule or a habit."),
    fade_walk(DASK, 5),                                                           # into the fog, and the fog doesn't notice
    {'wait': 20},
    # further in, under a lit lantern on a pole, a pale woman in layered black lace, the lantern held up
    MV('player', ['up'] * 7), S('pfm_flash(255, 230, 170, 10, 50)'),
    P('YSOLDE', 'neutral', "You're the ferry child. I've been waiting for you. And for him. He's come in on the white ship. He went straight up the hill.", '', YSO_GATE),
    P('YSOLDE', 'sad', "Vane Hall. His home.", '', YSO_GATE),
    N('Ysolde', "Nobody's lived there since AF 290 except the dust and the... well. You'll see."),
    P('YSOLDE', 'neutral', "The dead aren't gone here.", '', YSO_GATE),
    N('Ysolde', "They're just very bad at conversation."),
    {'var': [STEP, 3]},
    quest("Gravenmoor. Kestrel went up the hill to Vane Hall."),
    S('pfm_fade_out(12)'), uncast([DASK, YSO_GATE]), S('pfm_fade_in(12)')]

# the echoes don't speak: Gemini's examine boxes become a small cold sound (their looping move routes stay)
def silent(spec_events, name, pitch):
    e = next(e for e in spec_events if e.get('name') == name)
    own = {k: v for k, v in e['pages'][0].items() if k != 'story'}
    return [dict(copy.deepcopy(own), commands=[se('Anim/HealBell', 35, pitch)])]

# ---- comedy scene Ch15, "The Dead Are Bad at This" (V136 3-5; 15_COMEDY) and AN_ALDOUS_DOOR (Gemini's flags)
ALDOUS = 'Echo: Aldous'
COMEDY = [
    IF('pfm?(:an_aldous_done)', [P('YSOLDE', 'sad', "Oh. Oh, he's gone. That's — I'll miss him. Isn't that ridiculous. Nobody's ever left before.")],
       [IF('pfm?(:an_aldous_started)',
           [N('Ysolde', "The town plan of AF 211 is in the Hospice archive. His door is somewhere in Vane Hall.")],
           [P('YSOLDE', 'neutral', "This is Aldous. He died in AF 211. He'd like to say hello."),
            MV(ALDOUS, ['step_anime_on', 'wait 30', 'step_anime_off']),              # an echo of a man waves at a wall
            P('YSOLDE', 'sad', "He's waving at where the door used to be. They do that."),
            CH(["Hello, Aldous."], [[]], cancel=1),
            MV(ALDOUS, [{'jump': [0, 0]}]),
            P('YSOLDE', 'happy', "Oh, he's delighted. He'll talk about that for decades."),
            P('YSOLDE', 'deadpan', "He will, literally, say \"someone said hello\" every evening at six until the moor wears away. I do apologize in advance to my successors."),
            S('pfm_set(:an_aldous_started)'),
            S('pfm_quest(:an_aldous_door, "Aldous\'s Door", "Aldous waves at where his door used to be. The town plan of AF 211 is in the Hospice archive.")')])])]
ALDOUS_DOOR = [
    IF('(pfm?(:an_aldous_door_item) && pfm?(:an_aldous_plan))',
       [IF('pbConfirmMessage(_INTL("Lean the old door against the barrow-stone?"))', [
            se('Door enter', 80, 80), {'wait': 20},
            S('6.times { |i| pbSEPlay("Anim/HealBell", 70, 70); pbWait(0.5) }'),          # six o'clock
            MV(ALDOUS, ['step_anime_on', 'wait 30', 'step_anime_off']),              # Aldous waves at the door
            se('Door exit', 80, 70), S('pfm_flash(255, 220, 150, 16, 90)'),           # and it opens
            MV(ALDOUS, ['through_on', 'up', {'opacity': 80}, 'up', {'opacity': 0}]),    # and he goes through
            se('Door enter', 60, 70), {'wait': 30},
            P('YSOLDE', 'sad', "Oh. Oh, he's gone. That's — I'll miss him. Isn't that ridiculous. Nobody's ever left before."),
            S('pfm_set(:an_aldous_done)'), S('pfm_take(:ALDOUS_OLD_DOOR)'), S('pfm_quest_done(:an_aldous_door)'),
            S('pbReceiveItem(:REAPERCLOTH)'), S('pbReceiveItem(:CLEANSETAG, 2)'), {'selfswitch': ['A', True]}])],
       [se('Anim/HealBell', 35, 90)])]

# the Cathedral's doors: shut until Vane Hall has been walked
GYM_DOOR = [page([IF('($game_variables[@@%s] >= 4 || pfm_gym_won?(:LEADER_YSOLDE))' % STEP,
                     [se('Door enter', 80, 100), S('pfm_fade_out(8)'), to(390, 12, 19, 'up')],
                     [se('Door slide', 70, 60), BACK])], trigger='touch', through=True)]

# ---- the moor's edge (V136 7; from the Cathedral steps)
KES_MOOR, YSO_MOOR, HAT = 'Kestrel (moor)', 'Ysolde (moor)', 'Mismagius (ball)'
MOOR = [
    S('pfm_fade_out(1)'), moveto('player', 43, 17, 'down'),
    cast({KES_MOOR: ('KESTREL', 38, 26, 4), YSO_MOOR: ('YSOLDE', 45, 25, 4)}),
    S('pfm_fade_in(24)'), pan(2, 6), {'wait': 30},
    # down the hill, at the edge of the moor, in the fog: Kestrel walking fast; Ysolde catching him up with her lantern
    MV(KES_MOOR, [{'speed': 4}, 'left', 'left', 'left', 'left'], wait=False),
    MV(YSO_MOOR, [{'speed': 5}, 'left', 'down', 'left', 'left', 'left', 'left', 'left', 'left', 'left', 'left', 'left']),
    {'waitmove': True}, MV(KES_MOOR, ['turn_right']), {'wait': 20},
    # she holds out a Poké Ball; he looks at it; he takes it; inside, for a second, a shape in a witch's hat
    MV(YSO_MOOR, [{'jump': [0, 0]}]), {'wait': 30}, se('Battle ball drop', 50, 90),
    cast({HAT: ('Followers/MISMAGIUS', 34, 25, 2)}), MV(HAT, [{'opacity': 110}, 'wait 16', {'opacity': 0}]), uncast([HAT]),
    # she holds out a sealed letter; he looks at it for a long time; he doesn't take it; he walks on into the fog
    {'wait': 20}, MV(YSO_MOOR, [{'jump': [0, 0]}]), {'wait': 90},
    MV(KES_MOOR, ['turn_left']), fade_walk(KES_MOOR, 6),
    # Ysolde stands there with the letter; then she puts it inside her coat, very carefully
    {'wait': 50}, MV(YSO_MOOR, ['turn_down', 'wait 30', 'turn_up']), {'wait': 20},
    S('pfm_pan_home(24)'),
    S('pfm_fade_out(20)'), moveto(YSO_MOOR, 43, 18, 'up'), {'wait': 20}, S('pfm_fade_in(20)'),       # later, on the steps
    P('YSOLDE', 'sad', "She made me swear. \"When he's ready.\"", '', YSO_MOOR),
    N('Ysolde', "I don't think anyone is ever ready. I'm sorry I waited."),
    {'wait': 40},
    N('Ysolde', "I'll keep it. I'm good at keeping things."),
    N('Ysolde', "It's the only thing I'm good at."),
    {'selfswitch': ['A', True]},
    MV(YSO_MOOR, ['turn_down']), fade_walk(YSO_MOOR, 4, 'down'), uncast([KES_MOOR, YSO_MOOR])]

# ---- Morwen's grave (7 -> 8)
EDDA = 'Captain Edda at Morwens Grave'
GRAVE = [
    # a squat old woman in a sea-coat kneeling at the stone cut M.V., laying kelp-flowers, wet and green
    se('Anim/Water1', 40, 120), {'wait': 16},
    P('EDDA', 'neutral', "Sprog.", '', EDDA),
    N('Edda', "I took you out on the night ferry. Brought you back on the last one."),     # not getting up
    N('Edda', "Tide's got a sense of humour."),
    {'wait': 30},
    N('Edda', "She paid me in her Warden's ring. Hers. Off her own hand."),
    N('Edda', "I never sold it. Twenty different times I nearly did. Couldn't."),
    # she holds it out: black glass and silver; in the black glass, very faint, the same colourless chip as yours
    S('pfm_face("%s", :player)' % EDDA), se('Mining ping', 60, 140), S('pfm_flash(230, 240, 255, 8, 60)'), {'wait': 16},
    P('EDDA', 'sad', "Her boy should have it. I'm a coward about boys.", '', EDDA),
    N('Edda', "You give it to him. When you think he'll not throw it in the sea."),
    ITEM('MORWENSRING', 1, "Morwen's Ring"),
    MV(EDDA, [{'jump': [0, 0]}]), se('Player bump', 50, 60), {'wait': 6}, se('Player bump', 50, 50),   # knees cracking
    P('EDDA', 'neutral', "The Dovetail's at the Hindmoor staithe.", '', EDDA),
    N('Edda', "Smuggling, these days, since they took my licence."),
    N('Edda', "Mail, medicine, the odd Warden. Come and see me."),
    N('Edda', "Don't tell anyone. Tell everyone."),
    {'var': [STEP, 8]},
    MV(EDDA, ['through_on', 'down', {'opacity': 160}, 'down', {'opacity': 60}, 'down', {'opacity': 0}])]

# ---- Odessa at the mooring: Mail Call (from 3), War 3 (8 -> 9)
ODESSA = 'Odessa at Gale Post Skiff'
MAIL = [                                                                          # Gemini's three letters, a box a line
    S('pfm_add(:odessa_mail_call, 1)'),
    P('ODESSA', 'happy', "Mail's mail!", '', ODESSA),
    IF('(pfm_count(:odessa_mail_call) % 3 == 1)', [N('Odessa', "An Isenmar sled-runner wrote his mother in Ebbmouth for dry wool socks and a jar of Larch's kelp tea."),
                                                    N('Odessa', "To thaw boot-laces with.")]),
    IF('(pfm_count(:odessa_mail_call) % 3 == 2)', [N('Odessa', "An Ashkaar dragon-rider sent three charcoal sketches of a Trapinch back to Cindervault."),
                                                    N('Odessa', "Signed it \"still grounded, don't tell Dad.\"")]),
    IF('(pfm_count(:odessa_mail_call) % 3 == 0)', [P('ODESSA', 'sad', "Both bags weigh the same.", '', ODESSA),
                                                    N('Odessa', "Half the letters are asking when the trains run again.")]),
    CH(["To Duneholt.", "To the Rimed Sands.", "Stay."], [
        [S('pfm_fade_out(16)'), to(200, 12, 22, 'down')], [S('pfm_fade_out(16)'), to(920, 54, 14, 'left')], []], cancel=3)]
TAKEN_START = [
    P('ODESSA', 'neutral', "Told you. Somebody worth fetching. Get in.", '', ODESSA),
    N('Odessa', "We'll fly over the lines; from the drop it's a short walk across the sands."),
    N('Odessa', "I don't land in camps. Camps shoot at things that land."),
    S('pfm_shadow_pass(40, 80)'), S('pfm_fade_out(20)'), to(926, 51, 3, 'up')]


def events_380():
    return [walk_on(DASK, 2, 0), walk_on(YSO_GATE, 3, 0), walk_on(KES_MOOR, 4, 0), walk_on(YSO_MOOR, 5, 0), walk_on(HAT, 6, 0)]

def setpages_380(spec_events):
    comedy = page(COMEDY, 'YSOLDE', 'right', cond=V(3))
    return {
        'Gravenmoor Gate Autorun (Louder)': [page([]), page(LOUDER, cond=V(2), trigger='autorun'), page([], cond=V(3))],
        'Moors Edge Post-K6 Autorun': [page([]), page(MOOR, cond=V(7), trigger='autorun'), page([], cond={'self': 'A'}), page([], cond=V(8))],
        'Echo: Sweeping Woman': silent(spec_events, 'Echo: Sweeping Woman', 80),
        'Echo: Child A': silent(spec_events, 'Echo: Child A', 130),
        'Echo: Child B': silent(spec_events, 'Echo: Child B', 140),
        ALDOUS: [dict(silent(spec_events, ALDOUS, 90)[0], commands=ALDOUS_DOOR), page([], cond={'self': 'A'}, trigger='touch', through=True)],
        'Ysolde by Aldous (Ch15 Comedy)': [page([]), comedy, page([], cond=V(6))],
        'Hollow Cathedral Gym 14 Door (390)': GYM_DOOR,
        EDDA: [page([]), page(GRAVE, 'EDDA', 'left', cond=V(7)), page([], cond=V(8))],
        ODESSA: [page([]), page(MAIL, 'ODESSA', 'down', cond=V(3)), page(TAKEN_START, 'ODESSA', 'down', cond=V(8)),
                 page(MAIL, 'ODESSA', 'down', cond=V(9))]}


# ============================================================================================ 383 Vane Hall (3 -> 4)
KES = 'Kestrel in Vane Hall'
E1, E2, E3, E4 = 'Echo 1: Parlour (11:00)', 'Echo 2: Nursery Morwen (11:10)', 'Echo 3: Study Morwen (11:25)', 'Echo 4: Servants Stair Maid (11:35)'
BOY = 'Echo: the boy (nursery)'
def echo_in(name, sheet, d, extra=()):
    return [MV(name, show(sheet, d, 0) + list(extra) + [{'opacity': 50}, 'wait 4', {'opacity': 110}, 'wait 4', {'opacity': 165}])]
def echo_out(*names):
    return [MV(n, [{'opacity': 90}, 'wait 6', {'opacity': 0}], wait=n == names[-1]) for n in names]
def clock(n): return [se('Mining ping', 70, 60), {'wait': 10}, S('pfm_set(:vane_step, %d)' % n), {'selfswitch': ['B', True]}]
def vane_is(n, x1, y1, x2, y2): return 'pfm_get(:vane_step).to_i == %d && pfm_in?(%d, %d, %d, %d)' % (n, x1, y1, x2, y2)
VANE_IN = [
    # Kestrel in the entrance hall in his sponsor jacket, the Gauntlet on his left arm, looking at the stairs
    moveto(KES, 16, 17, 'up'), MV('player', ['up', 'up', 'up']), {'wait': 20},
    P('KESTREL', 'neutral', "Go away.", '', KES),
    {'wait': 60},                                                                # he doesn't move; neither do you
    P('KESTREL', 'angry', "Fine. Don't touch anything.", '', KES),
    S('pfm_set(:vane_step, 0)'), {'selfswitch': ['A', True]}]
ROOM1 = [                                                                         # the parlour, 11:00
    *echo_in(E1, SHADE, 4), se('Anim/HealBell', 60, 95),
    MV(E1, [{'jump': [0, 0]}, 'wait 8', {'jump': [0, 0]}]), se('Anim/Sing', 40, 140),   # a grandmother, younger, laughing at a card game
    S('pfm_behind("%s")' % KES), {'wait': 16},
    P('KESTREL', 'sad', "...She laughed. I forgot she did that.", '', KES),
    *echo_out(E1), *clock(1)]
ROOM2 = [                                                                         # the nursery, 11:10
    *echo_in(BOY, 'NPC 02', 6), *echo_in(E2, 'MORWEN', 4), se('Anim/HealBell', 60, 100),
    se('GUI storage put down', 40, 140), {'wait': 30},                           # Morwen in a chair, reading to a boy of six
    S('pfm_behind("%s")' % KES), {'wait': 10},                                   # Kestrel stops in the doorway
    P('KESTREL', 'angry', "That's my room. That's — don't touch that.", '', KES),
    *echo_out(BOY, E2), *clock(2)]
ROOM3 = [                                                                         # the study, 11:25
    *echo_in(E3, 'MORWEN', 8), se('Anim/HealBell', 60, 105),
    S('3.times { pbSEPlay("GUI storage put down", 40, 150); pbWait(0.5) }'),      # writing a letter, crying without a sound
    {'wait': 20}, se('Mining ping', 40, 90),                                      # she seals it
    'On the front, in her hand: "Kestrel, when he\'s ready."',
    S('pfm_behind("%s")' % KES), S('pfm_face("%s", "%s")' % (KES, E3)), {'wait': 10},
    MV(KES, ['forward']), MV(E3, [{'opacity': 0}]),                               # a step towards the desk and the echo is gone
    {'wait': 30}, *clock(3)]
ROOM4 = [                                                                         # the servants' stair, 11:35
    *echo_in(E4, SHADE, 8), se('Anim/HealBell', 60, 90), S('pfm_behind("%s")' % KES),
    N('Maid', "The Warden's not back yet. Ma'am, the Warden's not back yet."),
    {'wait': 20},
    N('Old woman', "Then lock the doors."),                                       # from offstage
    *echo_out(E4), *clock(4)]
HALL = [                                                                          # the hall, 11:40
    S('pfm_behind("%s")' % KES),
    se('Door exit', 100, 60), S('pfm_shake(5, 14, 10)'), S('pfm_flash(200, 210, 230, 6, 80)'),   # the front door bangs open
    MV('player', ['turn_down']), MV(KES, ['turn_down']), se('Anim/Wind1', 60, 80), {'wait': 50},   # nobody comes through it
    se('Mining ping', 80, 50), {'wait': 30},                                      # the clock stops
    P('KESTREL', 'sad', "She never came back.", '', KES),
    N('Kestrel', "They said she was at the Festival. They said she did a terrible thing."),
    N('Kestrel', "Then they sold the horses."),
    # back in the hall; Kestrel, at the door, without looking at you
    S('pfm_fade_out(12)'), moveto('player', 16, 20, 'down'), moveto(KES, 16, 23, 'down'), S('pfm_fade_in(12)'),
    P('KESTREL', 'neutral', "Voss says it's all in the Cathedral. The whole night. Recorded.", '', KES),
    N('Kestrel', "And I've got a glove that can play it back."),
    P('KESTREL', 'angry', "Go and get your badge. I'll be waiting at the altar.", '', KES),
    N('Kestrel', "You're going to watch it with me."),
    MV(KES, ['through_on', 'down', {'opacity': 0}]), se('Door exit', 60, 100),
    {'var': [STEP, 4]}, SW('VANE_HALL_DONE'), {'selfswitch': ['B', True]},
    quest("The Hollow Cathedral: Gym 14. Kestrel is waiting at the altar.")]
FERRY = [page([IF('(pfm_get(:vane_step).to_i >= 3 || $game_variables[@@%s] >= 4)' % STEP,
                  [ITEM('GLASSFALL_SLIVER', 1, 'Glassfall Sliver'), S('pfm_add(:glassfall_slivers, 1)'), {'selfswitch': ['A', True]}],
                  [se('Player bump', 60, 80), S('pfm_face("%s", :player)' % KES), S('pfm_emote("%s", 3)' % KES)])]),
         page([], cond={'self': 'A'})]
TEACUP = [page(['A tea service on a dust-sheeted piano. One cup is warm.', 'Under it, the maker\'s mark: "V.H. AF 211".',
                IF('pbConfirmMessage(_INTL("Lift the cup?"))',
                   [S('r = pf_event_battle(:CH15_SINISTEA)\npbSetSelfSwitch(@event_id, "A", true) if r == :caught || r == :won')])]),
          page(['A tea service on a dust-sheeted piano. The cups are cold.'], cond={'self': 'A'})]

def events_383():
    def room(name, n, box, scene, x): return staged(name, vane_is(n, *box), scene, V(3), V(4), x)
    return [at(ev('Vane Hall (entrance)', page([]), page(VANE_IN, cond=V(3), trigger='autorun'), page([], cond={'self': 'A'}), page([], cond=V(4))), 0, 0),
            room('Vane Hall 11:00', 0, (2, 14, 9, 23), ROOM1, 1), room('Vane Hall 11:10', 1, (11, 6, 21, 10), ROOM2, 2),
            room('Vane Hall 11:25', 2, (23, 6, 30, 10), ROOM3, 3), room('Vane Hall 11:35', 3, (23, 14, 30, 23), ROOM4, 4),
            room('Vane Hall 11:40', 4, (11, 14, 21, 22), HALL, 5),
            at(walk_on(BOY, 0, 0), 15, 7)]

def setpages_383():
    quiet = [page([], through=True)]
    return {KES: [page([]), page([], 'KESTREL', 'up', cond=V(3), through=True), page([], cond=V(4))],
            E1: quiet, E2: quiet, E3: quiet, E4: quiet,
            'Nursery Model Ferry (Sliver #3)': FERRY, 'Warm Teacup (Sinistea Antique)': TEACUP}


# ============================================================================================ Gym 14 (390-394)
NARTHEX = {'Warden Ysolde Narthex Welcome': [
    page([P('YSOLDE', 'neutral', "Whatever you move among the living, the dead must walk around."),
          N('Ysolde', "Mind the candles. Some of them are people.")], 'YSOLDE', 'down'),
    page([], cond=V(5))]}
# Gym 14 is the script's double (story/34: "Gym 14 is a double", "394 the Warden Arena (double)"): Gemini's lines that
# promise one stand (an earlier pass of this layer had taken them out; put back here). 393: the script's stage direction
# for the echo's first walk was a message box; it is played instead (pfm_g14_echo_stays: she turns, a beat, a low bell).
GREY = ("pbMessage(_INTL(\"(The grey figure that follows your steps is a woman in a Warden's coat. She has no face you can see. "
        "She stops on %s and stays, patiently, as if she's done this before.)\"))")
RETEXT = {
    390: [("Bring something that can take a Shadow Ball and a Ghost's priority, and use",
           "Better still — Ysolde fights a DOUBLE BATTLE! Bring a partner who can cover Shadow Ball and Ghost priority, and use"),
          ("YSOLDE ASHGRAVE (Ghost)", "YSOLDE ASHGRAVE (Ghost · Double Battle)")],
    393: [("ready for Warden Ysolde!", "ready for Ysolde's Double Battle!"),
          (GREY % 'Plate C', 'pfm_g14_echo_stays'), (GREY % 'the plate', 'pfm_g14_echo_stays')],
    804: [("Revenant Lord Faraday: Three centuries", "Barrow Steward: Three centuries")]}
YSO = 'Warden Ysolde Ashgrave'
YSO_WIN = [
    # (LoseText, PBS: "The candles are still lit. ...Morwen would have liked you.")
    P('YSOLDE', 'neutral', "There. Morwen's room has a new name in it.", '', YSO),
    S('Prismfall.award_badge(%s)' % GYM14),
    "\\PN received the KNELL BADGE.",
    S('pbReceiveItem(:TM30)'),
    # up in the nave, very faint, a Choir is tuning; Ysolde's lantern flickers
    S('3.times { |i| pbSEPlay("Anim/Sing", 30, 80 + (i * 12)); pbWait(0.5) }'),
    S('pfm_flash(255, 230, 170, 4, 50)'), {'wait': 6}, S('pfm_flash(255, 230, 170, 4, 40)'), MV(YSO, ['turn_up', 'wait 10', 'turn_down']),
    P('YSOLDE', 'panic', "He's started. Come on.", 'exclaim', YSO),
    IF('($game_variables[@@%s] < 5)' % STEP, [{'var': [STEP, 5]}]),              # "V136 = 5" (never back down)
    {'selfswitch': ['A', True]},
    S('pfm_fade_out(16)'), to(391, 14, 10, 'up')]
YSO_PAGES = [
    page([P('YSOLDE', 'neutral', "Morwen taught me in this room. She'd stand there, where you are.", '', YSO),
          N('Ysolde', "She said the dead fight beside the living here, so you'd better be worth fighting beside."),
          P('YSOLDE', 'sad', "I'm going to fight you, and then he's going to do something I can't stop.", '', YSO),
          N('Ysolde', "I want you to know I tried. Win, please. It'll be easier for you after."),
          IF('(Prismfall.gym_battle(%s, double: true) ? true : false)' % GYM14, YSO_WIN)],   # LOSE: whiteout to the Pokemon Center
         'YSOLDE', 'down'),
    page([], cond={'self': 'A'})]

# Gym 14's six from routes.py (the script's roster, Lv 61-66); Gemini's positions, sight and hint lines. Gemini's were
# other maps' route trainers (708 / 728 / 743 / 752 / 755, Lv 47-55). 804's Channeler Umbra was 755's: the script's
# Barrow trainer is Gentleman "Revenant Lord" Faraday.
RETRAIN = {391: [((5, 14), 'CHANNELER', 'Edwina', 'Channeler Maud', 'Channeler Edwina', None),
                 ((23, 14), 'GENTLEMAN', 'Mortimer', 'Gentleman Hatta', 'Gentleman Mortimer', None)],
           392: [((18, 19), 'CHANNELER', 'Beatrix', 'Channeler Drusilla', 'Channeler Beatrix', None),
                 ((10, 15), 'CHANNELER', 'Grizel', 'Channeler Umbra', 'Channeler Grizel', None),
                 ((18, 8), 'HOLLOW_GRUNT_F', 'Acolyte', 'Mourner-Acolyte Gloam', 'Mourner-Acolyte', 'trainer_HOLLOW_MOURNER')],
           393: [((7, 19), 'LADY', 'Ermengarde', 'Channeler Runa', 'Lady Ermengarde', None)],
           804: [((24, 24), 'GENTLEMAN', 'Faraday', 'Channeler Umbra', 'Revenant Lord Faraday', None)],
           # the script's route roster (routes.py, PBS in 3 versions) on Gemini's positions; Gemini's were stand-ins
           # (Njal, Wilbur, Vela; Morgane, Baz, Gloam; Hatta, Orla; Ione, Drusilla). The deserter says the script's line.
           780: [((29, 28), 'HIKER', 'Gunnar', '', '', None),
                 ((62, 28), 'COOLTRAINER_F', 'Rosalind', '', '', None),
                 ((52, 43), 'COOLTRAINER_M', 'Brask', '', '', None, {'intro': "I'm not deserting. I'm going home the long way."})],
           781: [((46, 47), 'CHANNELER', 'Morag', '', '', None), ((23, 47), 'BLACKBELT', 'Ansel', '', '', None),
                 ((11, 30), 'ROCKER', 'Cassidy', '', '', None)],
           790: [((20, 37), 'GENTLEMAN', 'Ashby', '', '', None), ((63, 37), 'PSYCHIC_F', 'Seren', '', '', None)],
           800: [((22, 16), 'CHANNELER', 'Wenna', '', '', None), ((61, 35), 'CHANNELER', 'Ilse', '', '', None)]}

# 780's hiker with the telescope, 781's deepest pool and the staithe, in the script's words. The pool's vision is played
# (pfm_pool_vision: a ferry, small and far off; somebody at the rail holding a child), not printed. Edda is at the
# staithe only after the grave (V136 >= 8): "Sprog" is the grave's line.
TELESCOPE = [page([N('Hiker', "That's Skaldfast under the smoke. You can see the dragons go round it, very small, like flies round a lamp."),
                   N('Hiker', "I can't stop watching. I've tried.")], 'trainer_HIKER', 'left')]
DEEP_POOL = [page([se('Anim/Water1', 40, 80), {'wait': 10}, S('pfm_pool_vision'), {'wait': 20}], through=True)]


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
    raise SystemExit('story_ch15: no map %d in %s' % (mid, path))


def retrain(mid):
    """swap the PBS key (and the speaker in the intro / after lines) of a trainer event found by its position"""
    def fn(events):
        n = 0
        for (x, y), tt, name, old, new, sprite, *lines in RETRAIN[mid]:
            e = next((e for e in events if e.get('type') == 'trainer' and list(e.get('at')) == [x, y]), None)
            if e is None: raise SystemExit('story_ch15: no trainer at %r on map %d' % ((x, y), mid))
            if list(e['trainer'][:2]) == [tt, name]: continue
            e['trainer'] = [tt, name]; e['sprite'] = sprite or 'trainer_' + tt; e['story_trainer'] = TAG
            for k in ('intro', 'after'):
                if e.get(k) and old: e[k] = e[k].replace(old, new)
            if lines: e.update(lines[0])
            n += 1
        return n
    return _rewrite(mid, fn)


def retext(mid):
    """exact substring swaps in Gemini's message lines and event scripts (re-runnable: the old text is gone after)"""
    def sub(c, hits):
        if isinstance(c, str):
            for old, new in RETEXT[mid]:
                if old in c: c = c.replace(old, new); hits[0] += 1
            return c
        if isinstance(c, dict):
            return {k: (sub(v, hits) if k == 'script' else [sub(x, hits) for x in v] if k in ('then', 'else', 'commands')
                        else [[sub(x, hits) for x in b] for b in v] if k == 'branches' else v) for k, v in c.items()}
        return c
    def fn(events):
        hits = [0]
        for e in events:
            if 'pages' in e: e['pages'] = [sub(p, hits) for p in e['pages']]
        return hits[0]
    return _rewrite(mid, fn)


# ============================================================================================ 391 CE-1 (5 -> 6)
KES_N, YSO_N, MOR_N, LOFT = 'Kestrel at Altar Step (K6)', 'Ysolde (nave)', 'Morwen (echo)', 'Choir Loft Ines Echo (GO_ECHO)'
CE1 = [
    S('pfm_fade_out(1)'), S('pfm_g14_pews_home'), moveto('player', 14, 10, 'up'), cast({YSO_N: ('YSOLDE', 16, 10, 8)}),
    S('pfm_fade_in(24)'),
    # the nave; candles; Kestrel at the altar, the Gauntlet on his raised left arm, its lattice of glass glowing white;
    # the Spooky Plate's niche behind the altar glows back at it
    se('Anim/Saint7', 60, 120), S('pfm_flash(230, 244, 255, 12, 90)'), {'wait': 20},
    P('YSOLDE', 'sad', "Kestrel. Not like this.", '', YSO_N),
    N('Ysolde', "She made me swear — when you were ready —"),
    MV(KES_N, ['turn_down']),
    P('KESTREL', 'angry', "Ten years, Ysolde. \"When he's ready.\"", '', KES_N),
    N('Kestrel', "I'm ready. Watch me be ready."),
    # he closes his fist; the Gauntlet screams like a tuning fork; every candle in the Cathedral leans towards the altar
    MV(KES_N, ['turn_up', {'jump': [0, 0]}]), se('Anim/Saint7', 100, 160), S('pfm_shake(3, 20, 14)'),
    S('pfm_flash(255, 240, 200, 10, 110)'), {'wait': 16},
    # [anim: screen tone -> grey-sepia; letterbox in; the nave's walls dissolve into an arena]
    S('pfm_tone(-20, -30, -50, 200, 24)'), S('pfm_letterbox(true, 20)'),
    IF(chose('ch13_remember', 'not_yet'), ["(You said 'not yet'. The Cathedral doesn't ask.)"]),
    S('pfm_echo(:arena, 30)'),
    S('3.times { |i| pbSEPlay("Anim/HealBell", 70, 70 + (i * 10)); pbWait(0.6) }'),   # bells; the Choir in white; Ines
    {'wait': 30},
    S('pfm_echo_voss'),                                                           # the eyes turn: the dials; a young Voss
    S('pfm_echo_rise'),                                                           # the Crown glows; the note rises; the dials climb
    S('pfm_echo_break'),                                                          # [anim: white flash; bell-crack SE]; the splinter
    {'wait': 30},
    S('pfm_echo_glassfall'),                                                      # [anim: the Glassfall]
    S('pfm_echo_run'),                                                            # the eyes run; the coat over both; the light goes over
    S('pfm_echo_valen'),
    N('Valen', "Find the child. Whatever it costs. Find the child."),
    S('pfm_echo(:vestry, 24)'),                                                   # [anim: cut; tone darker; a small stone room]
    {'wait': 20},
    P('MORWEN', 'neutral', "Take them. Edda's boat is at the Landing at midnight."),
    N('Morwen', "I'll carry the name. Go."),
    se('Anim/Sing', 50, 55), {'wait': 24},                                        # Ines: a sound, not a word
    P('MORWEN', 'sad', "Go."),
    S('pfm_echo_curtain'),                                                        # the Mismagius, like closing a curtain
    S('pfm_echo_door'),                                                           # Ines takes the child; the door closes
    {'wait': 20},
    N('Morwen', "Kestrel. I'm sorry."),                                           # alone in the vestry, kneeling, to no one
    {'wait': 60},                                                                 # [anim: silence, 60 frames]
    MV(KES_N, [{'opacity': 0}]), cast({MOR_N: ('MORWEN', 14, 8, 8)}), MV(MOR_N, [{'opacity': 175}]),
    S('pfm_echo_off(30)'), S('pfm_tone(-14, -20, -30, 110, 20)'),                 # the echo stays and the tone half-returns
    {'wait': 30},
    MV(MOR_N, ['turn_down']), {'wait': 30},                                       # across the nave, across ten years
    P('MORWEN', 'neutral', "Little one. You came back.", 'dots', MOR_N),
    N('Morwen', "I told her not to let you."),
    MV(MOR_N, [{'opacity': 120}, 'wait 8', {'opacity': 60}, 'wait 8', {'opacity': 0}]),   # [anim: the echo fades; letterbox out; tone back]
    S('pfm_letterbox(false, 20)'), uncast([MOR_N, YSO_N]),
    SW('CH15_ECHO_DONE'), {'var': [STEP, 6]},
    S('pfm_fade_in(24)'),
    S('Prismfall.checkpoint')]     # GO_ECHO's checkpoint (NARRATIVE_KEYS: "Hollow Cathedral nave"): the loft's echo is next

# ---- GO_ECHO "Echo" (the Choir loft; only between the echo and K6)
def listen(more):
    return CH(["Stay.", "Go."], [more, [S('pfm_translucent(255)'), S('pfm_set(:ch15_loft_left)')]], cancel=2)
LOFT_CMDS = [
    # an echo is still singing in the Choir loft: a young woman with her hair pinned up, the note from before it broke
    S('pbSEPlay("Anim/Sing", 70, 110) rescue nil'), {'wait': 20},
    "Stay and listen?",
    listen([S('3.times { |i| pbSEPlay("Anim/Sing", 80, 110); pbWait(0.8) }'), S('pfm_glow(40, 36, 20, 30, 20)'),   # you stay
            "Stay and listen?",
            P('YSOLDE', 'panic', "Echoes are a door that only opens one way —"),            # from very far off
            S('pfm_translucent(140)'), {'wait': 20},                                     # your hand on the rail: you can see the rail through it
            listen(["Stay and listen?",
                    S('pfm_translucent(70)'),
                    listen([S('pfm_translucent(20)'), S('pfm_fade_out(40)'), S('Prismfall.game_over(:GO_ECHO)'),
                            S('pfm_translucent(255)'), S('pfm_fade_in(10)')])])])]

# ---- K6 (6 -> 7) and :ch15_kestrel
K6 = [
    # Kestrel is standing where the echo was; the Gauntlet is smoking; he's looking at you
    S('if ($game_player.x - 14).abs > 5 || $game_player.y > 13 || $game_player.y < 9\n'
      '  pfm_fade_out(12)\n  $game_player.moveto(14, 11)\n  pfm_fade_in(12)\nend'),
    S('pfm_face(:player, "%s")' % KES_N), S('pfm_face("%s", :player)' % KES_N), {'wait': 20},
    IF(chose('ch12_letter', 'send'), [
        P('KESTREL', 'angry', "You sent me her *letter*. Her letter to that woman.", '', KES_N),
        N('Kestrel', "And you still came here.")]),
    P('KESTREL', 'angry', "My whole life for you.", '', KES_N),
    N('Kestrel', "Do you know what they called me in school? The Glassfall boy."),
    N('Kestrel', "My grandmother spat on her grave. Spat on it. I watched."),
    N('Kestrel', "And she was saving YOU."),
    se('Anim/Saint7', 90, 150), S('pfm_flash(255, 240, 200, 8, 120)'), S('pfm_tone(-50, -50, -30, 40, 10)'),   # the candles gutter
    IF('pfm_ch15_k6', [], [
        P('KESTREL', 'sad', "Stay down. Stay down. She'd have wanted you to stay down.", '', KES_N)]),      # the rival rule
    S('pfm_fade_in(20)'),
    # he's on his knees on the altar step, recalling Aegislash; he doesn't look up
    se('Battle recall', 70, 90), MV(KES_N, ['turn_up', 'wait 30']),
    CH(["I'm sorry. I didn't know.", "I was five. She chose.", "Your mother saved my life."], [
        [S('pf_choose(:ch15_kestrel, :sorry)'),
         PC('sad', "I'm sorry. I didn't know. I'd give it back if I could."),
         {'wait': 60},
         P('KESTREL', 'sad', "...You can't.", '', KES_N),
         N('Kestrel', "That's the whole problem. You can't.")],
        [S('pf_choose(:ch15_kestrel, :she_chose)'),
         PC('angry', "I was five. She chose. Don't you dare make her choice my crime."),
         MV(KES_N, ['turn_down', 'wait 16']),                                    # he looks up: almost relief
         P('KESTREL', 'angry', "...There you are.", '', KES_N),
         N('Kestrel', "I wondered if there was anybody in there.")],
        [S('pf_choose(:ch15_kestrel, :resolve)'),
         PC('neutral', "...Your mother saved my life. I'm going to make it worth it."),
         MV(KES_N, ['turn_down', {'jump': [0, 0]}]),                             # he stands up
         P('KESTREL', 'neutral', "Then you'd better. You'd better.", '', KES_N)]], cancel=0),
    # he walks out of the Cathedral without another word; the door doesn't bang; that's worse
    MV(KES_N, ['through_on', 'left', 'down', 'down', 'down', 'down', 'down', 'down', {'opacity': 120}, 'down', 'down', {'opacity': 0}]),
    se('Door exit', 30, 80), {'wait': 30},
    SW('CH15_K6_DONE'), {'var': ['KESTREL_STAGE', 3]}, {'var': [STEP, 7]}]

# "autorun when the PC leaves the loft or the altar step": the chancel is the rows north of the first pews
K6_LEAVING = 'pfm?(:ch15_loft_left) || $game_player.y >= 12'

def events_391():
    return [walk_on(YSO_N, 2, 0), walk_on(MOR_N, 3, 0),
            staged('K6 (leaving the altar step)', K6_LEAVING, K6, V(6), V(7), 4)]

def setpages_391():
    loft = page(LOFT_CMDS, SHADE, 'down', cond=V(6)); loft['graphic']['opacity'] = 155
    return {'Cathedral Echo CE-1 Autorun': [page([]), page(CE1, cond=V(5), trigger='autorun'), page([], cond=V(6))],
            KES_N: [page([]), page([], 'KESTREL', 'up', cond=V(4), through=True), page(K6, 'KESTREL', 'down', cond=V(6)), page([], cond=V(7))],
            LOFT: [page([]), loft, page([], cond=V(7))]}


# ============================================================================================ 928 War 3, The Taken (8 -> 9)
# Anja stands in the event the pavilion's layout made for her ('Anja (cage)', war.py / war_craft.py: "owner ...
# :war_prisoner"). Until 2026-12-09 this layer put a second event, 'Anja (taken)', on the same tile (build warning
# "two events at 6,3"); now it gives the cage event its pages (ANJA_PAGES, set in main()).
DOM, ANJA_C, HESK = 'Dominar Hrothgar', 'Anja (cage)', 'Cage-Warden Hesk'
TAKEN = [
    IF(chose('war_prisoner', 'free'), [{'jump_label': 'night'}]),                 # back after a lost fight at the cage
    # the Command Pavilion: the lacquer map table, the oath-brazier, the empty stand; in the iron cage, Anja, very straight
    MV('player', ['up', 'up', 'up', 'up', 'up']), {'wait': 16},
    P('HROTHGAR', 'neutral', "Speak plainly. The brazier is lit.", '', DOM),
    N('Dominar', "In this tent a lie is a death sentence, and I have signed eleven."),
    N('Dominar', "The Unimprinted. My daughter's friend, they tell me, and the Thane's sister's."),
    N('Dominar', "Everyone's friend. Have you come to buy a Warden?"),
    P('ANJA', 'neutral', "Tell my brother I'd have signed for the heaters again.", '', ANJA_C),    # from the cage, without turning
    N('Anja', "Tell him that first. Then whatever this is."),
    CH(["Free her.", "Broker an exchange.", "Leave it."], [
        [S('pf_choose(:war_prisoner, :free)'), {'jump_label': 'night'}],
        [S('pf_choose(:war_prisoner, :exchange)'), S('pfm_set(:ch15_taken, :exchange)'),
         {'var': [STEP, 9]}, S('pfm_fade_out(24)'), to(926, 36, 35, 'up')],
        [S('pf_choose(:war_prisoner, :leave)'),
         P('HROTHGAR', 'neutral', "Wise. Or cold.", '', DOM),
         N('Dominar', "The brazier can't tell the difference. Neither can I."),
         MV('player', ['turn_down', 'down']),
         P('ANJA', 'sad', "Count it. Somebody should.", '', ANJA_C),                 # as you go, very quietly
         {'var': [STEP, 9]}, *SKIFF_HOME]], cancel=0),
    {'exit': True},
    {'label': 'night'},
    # night; the camp asleep, apart from the guard at the cage, who isn't
    S('pfm_fade_out(20)'), S('pfm_set(:ch15_night, true)'),
    moveto('player', 7, 7, 'up'), cast({HESK: ('trainer_ASHKAAR_OFFICER', 7, 5, 2)}), MV(DOM, [{'opacity': 0}]),
    S('pfm_fade_in(24)'), {'wait': 10}, S('pfm_emote("%s", 3)' % HESK),
    IF('pfm_ch15_cage', [
        S('pfm_fade_out(24)'), S('pfm_set(:ch15_night, nil)'), S('pfm_set(:ch15_taken, :free)'), uncast([HESK]),
        {'var': [STEP, 9]}, to(920, 54, 14, 'left')],
       [S('pfm_set(:ch15_night, nil)'), {'exit': True}])]                           # LOSE: whiteout; Odessa will fly you back

def events_928():
    return [at(ev('The Taken', page([]), page(TAKEN, cond=V(8), trigger='autorun'), page([], cond=V(9))), 0, 0),
            walk_on(HESK, 1, 0)]

ANJA_PAGES = [page([], through=True), page([], 'ANJA', 'up', cond=V(8)), page([], cond=V(9))]

# ---- :exchange, the caravan well between the lines (926 (36, 33), built)
OSSA, ZAINAB, NEPHEW, ANJA_W = 'Elder Ossa (well)', 'Zainab (well)', "The Dominar's nephew", 'Anja (well)'
RIDERS = ['Isenmar rider (well)', 'Ashkaar rider (well)']
WELL = [
    {'selfswitch': ['B', True]}, S('pfm_set(:ch15_taken, :done)'),
    moveto('player', 36, 35, 'up'),
    cast({OSSA: ('NPC 10', 34, 32, 2), ZAINAB: ('NPC 23', 37, 32, 2), NEPHEW: ('trainer_ASHKAAR_SOLDIER_M', 31, 33, 6),
          RIDERS[0]: ('trainer_ISENMAR_SOLDIER_M', 30, 33, 6), ANJA_W: ('ANJA', 41, 33, 4), RIDERS[1]: ('trainer_ASHKAAR_OFFICER', 42, 33, 4)}),
    # dawn, a caravan well between the lines; the bone-carters' white banner over it
    S('pfm_tone(40, 10, -20, 30, 0)'), S('pfm_fade_in(30)'), S('pfm_tone(40, 10, -20, 30, 20)'),
    N('Zainab', "No blood at a well. That's the oldest law in the sand, older than both your crowns. Walk them across. Slowly."),
    N('Zainab', "I'm writing this down."),
    # the Dominar's nephew walks east; Anja walks west; they pass each other at the well; both of them look at the water
    MV(NEPHEW, ['through_on', {'speed': 2}, 'right', 'right', 'right', 'right'], wait=False),
    MV(ANJA_W, ['through_on', {'speed': 2}, 'left', 'left', 'left', 'left']), {'waitmove': True},
    {'wait': 40},                                                                # each of them looking at the well between them
    MV(NEPHEW, ['right', 'right', 'right', 'right', 'right'], wait=False), {'wait': 10},
    S('pfm_face("%s", :player)' % ANJA_W),
    P('ANJA', 'neutral', "That's the first time those two crowns have agreed on anything since AF 290.", '', ANJA_W),   # passing you
    N('Anja', "Write that down too."),
    MV(ANJA_W, ['left', 'left', 'left', 'left', 'left']),
    S('pfm_fade_out(20)'), uncast([OSSA, ZAINAB, NEPHEW, ANJA_W] + RIDERS),
    P('ODESSA', 'neutral', "Mail's mail. People are mail too, if you squint."),
    to(380, 68, 57, 'right')]

def events_926():
    return [staged('The line across the dunes (Ch15)', convoy_is('dunes'), DUNES, CHAPTER(), V(1), 2),
            staged('The caravan well (exchange)', 'pfm_get(:ch15_taken) == :exchange', WELL, V(9), V(10), 3),
            walk_on(CM926, 4, 0), *[walk_on(s, 5 + i, 0) for i, s in enumerate(SL926)],
            walk_on(OSSA, 8, 0), walk_on(ZAINAB, 9, 0), walk_on(NEPHEW, 10, 0), walk_on(ANJA_W, 11, 0),
            walk_on(RIDERS[0], 12, 0), walk_on(RIDERS[1], 13, 0)]

def events_930():
    return [staged('The convoy passes (Ch15)', convoy_is('walk'), CAMP, CHAPTER(), V(1), 2),
            walk_on(CM930, 3, 0), *[walk_on(s, 4 + i, 0) for i, s in enumerate(SL930)]]


# ============================================================================================ 805 / 806 / 808
SKY_DOOR = [page([IF('($game_variables[@@%s] >= 9)' % STEP,
                     [IF('($game_variables[@@%s] < 10)' % STEP, [
                          # a stone door in the floor; it opens downward; below your feet is sky, grey, upside-down, going down forever
                          se('Mining collapse', 80, 60), S('pfm_shake(3, 10, 12)'), {'wait': 16},
                          S('pfm_flash(170, 176, 190, 16, 120)'), se('Anim/Wind8', 80, 50), {'wait': 30},
                          # and somewhere in that sky, something enormous is moving
                          S('Pokemon.play_cry(:GIRATINA, 0, 50, 55) rescue nil'), S('pfm_shake(2, 4, 30)'), {'wait': 30},
                          {'var': [STEP, 10]}]),
                      IF('pbConfirmMessage(_INTL("Go down?"))', [S('pfm_fade_out(16)'), to(806, 27, 46, 'up')], [BACK])],
                     [se('Door slide', 70, 50), BACK])], trigger='touch', through=True)]
BELL = [page(['A bronze bell hung from the barrow roof. Cast AF 211. At six o\'clock it rings itself once.',
              IF('(pbGetTimeNow.hour == 18)',
                 [se('Anim/HealBell', 100, 45), {'wait': 20}, S('Pokemon.play_cry(:BRONZONG, 0, 80, 90) rescue nil'),   # it opens its eyes
                  S('r = pf_event_battle(:CH15_SIX_OCLOCK)\n$game_switches[765] = true if r == :caught || r == :won\n$game_map.need_refresh = true')],
                 [se('Anim/HealBell', 40, 45)])], 'Followers/BRONZONG', 'down'),
        page(['Where the bell hung: a hook, and a ring of clean stone.'], cond={'switch': 765})]

GIRA = 'Giratina Reverse Depths Boss'
GIRATINA = [
    # the tear is open; through it, the Cathedral nave, the candles, an altar step; something pulls it wider
    S('pbSEPlay("Mirror Crack", 90, 50) rescue nil'), S('pfm_flash(170, 176, 190, 12, 120)'), S('pfm_shake(3, 8, 20)'), {'wait': 20},
    # a shape like a shadow with a crown of ribs drags itself halfway through and turns its red eyes on you
    MV(GIRA, [{'jump': [0, 0]}, 'wait 10', 'turn_down']), S('Pokemon.play_cry(:GIRATINA, 0, 90, 90) rescue nil'),
    S('pfm_flash(200, 30, 40, 8, 90)'), {'wait': 20},
    IF('(Prismfall::Bosses.wild_battle(:GIRATINA_DEPTHS) ? true : false)', [
        {'wait': 40},                                                             # it doesn't flee
        # it looks at you: a long, flat look; it knows what you carry
        S('pfm_face("%s", :player)' % GIRA), {'wait': 60}, S('pfm_glow(40, 36, 20, 30, 20)'), {'wait': 30},
        # it turns its back, takes the edges of the tear in its claws, and pulls them shut, like a sailor mending a net
        MV(GIRA, ['turn_up', 'wait 20']),
        S('4.times { |i| pbSEPlay("Mirror Crack", 60, 60 + (i * 12)); pfm_tone(-12 * (i + 1), -12 * (i + 1), -8 * (i + 1), 0, 10) }'),
        {'wait': 20}, S('pfm_fade_in(30)'),                                       # the grey light goes out
        # the wound along its side doesn't close; it goes back into the dark with it still open
        MV(GIRA, ['through_on', {'opacity': 170}, 'up', {'opacity': 90}, 'up', {'opacity': 0}]),
        SW('CH15_GIRATINA_DONE'), {'var': [STEP, 11]}],
       [{'exit': True}])]                                                           # LOSE: whiteout; the boss restarts at bar 1
JUNO_PANE = 'Juno (the pane)'
PANE = [page([IF('(pfm_ruin_unlocked? && !$game_switches[774])', [
    # a pane of black glass, like a door with no wall; in it, Juno, on the other side, calling your name, waving
    S('pfm_cast({ "%s" => ["JUNO", $game_player.x, $game_player.y - 1, 2] })' % JUNO_PANE), MV(JUNO_PANE, [{'opacity': 150}]),
    MV(JUNO_PANE, [{'jump': [0, 0]}, 'wait 10', {'jump': [0, 0]}]), se('Anim/Sing', 50, 130), {'wait': 30},
    "Look back?",
    CH(["Look.", "Don't."], [
        [S('pf_choose(:ch15_look_back, :yes)'), S('$game_switches[774] = true'),
         {'wait': 60},                                                            # you look; nothing happens to you
         MV(JUNO_PANE, [{'graphic': [SHADE, 0, 2, 0]}, {'opacity': 150}, 'wait 30', 'through_on', 'right', 'wait 20']),   # it isn't Juno
         uncast([JUNO_PANE]),
         S('Prismfall::Ledger.start_ruin_route')],
        [S('pf_choose(:ch15_look_back, :no)'), S('$game_switches[774] = true'),
         MV('player', ['through_on', 'left', 'left', 'left', 'through_off']),      # you walk past; the glass goes on calling
         se('Anim/Sing', 40, 130), {'wait': 30}, se('Anim/Sing', 20, 130), {'wait': 40},
         uncast([JUNO_PANE])]], cancel=2)])])]

HUSH = [page([IF(step_is(11), [
    # where the sound starts again, you stop and listen to it come back: wind, then a bird, then far off, hammers
    S('pfm_hush_lift'), {'wait': 30}, se('Anim/Wind1', 60, 90), {'wait': 50},
    S('pbSEPlay("Cries/PIDGEY", 50, 110) rescue nil'), {'wait': 50},
    S('6.times { |i| pbSEPlay("Mining ping", 35 + (i * 4), 55); pbWait(0.3) }'), {'wait': 20},
    # in your pocket, Morwen's Ring is cold; under your collar, the scar is warm
    S('pfm_glow(40, 30, 10, 30, 20)'),
    {'var': [STEP, 12]}, {'var': ['STORY_CHAPTER', 16]},
    quest("North-east to Cogsworth and the Slag Mesa. Gym 15. Somebody in the Strade Works has been building something with Voss's name on the blueprints.")])],
    trigger='touch', through=True)]


def main():
    def spec_events(mid):
        return next(d for d in yaml.safe_load_all(open(os.path.join(SL.HERE, 'specs', FILES[mid]), encoding='utf-8')) if d and d.get('id') == mid)['events']
    def sets(mid, table):
        for name, pages in table.items():
            n = SL.set_pages(FILES[mid], mid, name, pages, TAG)
            if not n and not any(e.get('name') == name for e in spec_events(mid)):
                raise SystemExit('story_ch15: no event %r on map %d' % (name, mid))
            print('map %d: %-36s %d changed' % (mid, name, n))
    for mid, evs in ((200, events_200()), (930, events_930()), (926, events_926()), (925, events_925()), (920, events_920()),
                     (771, events_771()), (380, events_380()), (383, events_383()), (391, events_391()), (928, events_928()),
                     (806, [walk_on(JUNO_PANE, 1, 0)])):
        print('map %d: %d events' % (mid, SL.patch(FILES[mid], mid, evs, None, TAG)))
    sets(928, {ANJA_C: ANJA_PAGES})
    sets(770, {'Gale Post Siege Courier': COURIER_770})
    sets(771, {'Vigil Wardens Circular': CIRCULAR_771})
    sets(380, setpages_380(spec_events(380)))
    sets(383, setpages_383())
    sets(390, NARTHEX)
    sets(391, setpages_391())
    # 391's pews: pushed through pfm_g14_pew_push (027_Gravenmoor.rb: the nave zone; the proof is puzzles/cathedral.py)
    pews = {}
    for k in (1, 2, 3):
        for half in 'LR':
            e = next(e for e in spec_events(391) if e.get('name') == 'Pew%d%s' % (k, half))
            look = {a: b for a, b in e['pages'][0].items() if a not in ('story', 'commands')}
            pews[e['name']] = [dict(copy.deepcopy(look), commands=[S('pfm_g14_pew_push("Pew%dL", "Pew%dR")' % (k, k))])]
    sets(391, pews)
    sets(394, {YSO: YSO_PAGES})
    sets(780, {'Telescope Hiker (War-Smoke Watch)': TELESCOPE})
    staithe = next(e for e in spec_events(781) if e.get('name') == 'Captain Edda (Hindmoor Staithe)')['pages']
    hold = copy.deepcopy(next(p for p in staithe if p.get('commands')))
    hold.pop('story', None); hold['cond'] = V(8)
    sets(781, {'Deep Mirror-Pool Vision': DEEP_POOL, 'Captain Edda (Hindmoor Staithe)': [page([], through=True), hold]})
    sets(805, {'Barrow-Door Into the Sky %d' % x: SKY_DOOR for x in (18, 19, 20)})
    sets(805, {'Bell of AF 211 (Bronzong)': BELL})
    gira = next(e for e in spec_events(806) if e.get('name') == GIRA)
    look = {k: v for k, v in gira['pages'][0].items() if k not in ('story', 'commands')}
    sets(806, {GIRA: [dict(copy.deepcopy(look), commands=GIRATINA), page([], cond={'switch': 'CH15_GIRATINA_DONE'})],
               'Black Glass Pane (Ruin Door)': PANE})
    sets(808, {'Hush Sound Return Trigger %d' % x: HUSH for x in range(32, 37)})
    for mid in sorted(RETRAIN):
        print('map %d: %d trainer(s) given the Ch15 roster' % (mid, retrain(mid)))
    for mid in sorted(RETEXT):
        print('map %d: %d line(s) retexted' % (mid, retext(mid)))


if __name__ == '__main__':
    main()
