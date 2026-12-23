"""Story reboot, Chapter 1 "Low Tide, Open Road": Gemini's story/50_REBOOT_SCRIPT_CH1.md on the maps (Claude, 2026-12-16).

Every event here is named "RB ..." and only exists on a save with S195 REBOOT_ACT1 on (plugins/Prismfall Core/
053_StoryReboot.rb leaves "RB " events out of the map otherwise, and leaves the old Act I events it replaces out
instead: Prismfall::Reboot::RETIRED). So the old Act I keeps playing on every save until the cut-over.

Steps (V150 RB_CH1_STEP, the script's numbers):
  0 the ferry: the cabin (110) and Edda at the rail (109)        -> 1
  1 the pier arrival (100)                                        -> 2
  2 the field station starter (103); S103 CH1_STARTER_GOT too     -> 3   (the north gate and lookout open)
  3 Reid and Mina on the pier (100)                               -> 4
  4 Tessa and the bruised Wingull (520, by the west road)         -> 5
  5 Orin on the harbour (146)                                     -> 6
  6 the dock standoff; the tide goes out (146)                    -> 7   (the cave opens: 051_Tide.rb)
  7 the Tide Stone and the choice :ch1_tide_stone (149)           -> 8   (the Playhouse opens)
  8 Gym 1 (154, built): the badge                                 -> 9   (053's badge hook)
  9 Tessa's road check (541); V102 STORY_CHAPTER = 2 at its end
Side content: #6 the Lost Thread cove (527, night), #7 the closed case (100), #8 the orchard Heracross (521),
J0 Juno (521, optional), the Travelling Octave #1 (147, by the Playhouse door).
Side quests #3 (the storm-logs: the Harbor Master on 100, logs on 520 / 527 / 528 / 146) and #5 (the Wooloo, 520) are
on Gemini's places (4666d706), and #10 (the pie-thief Nickit: 140 -> 147 -> 146) on theirs from 1c3db95f.

Lines are the script's. A handful of short lines the script doesn't have (an NPC's repeat line, the Playhouse door
before the harbour settles) are marked `# filler` for Gemini to rewrite.

    python3 -I layouts/story_reboot_ch1.py && python3 -I build.py 100 103 109 140 146 147 149 520 521 527 541 --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL

TAG = 'reboot_ch1'
STEP = 'RB_CH1_STEP'
V = '$game_variables[150]'
NAMES = {'EDDA': 'Edda', 'LARCH': 'Prof. Larch', 'REID': 'Reid', 'TESSA': 'Tessa', 'ORIN': 'Orin', 'DORIAN': 'Dorian',
         'JUNO': 'Juno'}


def P(who, expr, text, emote='', ev=''):
    tag = who + ',' + expr + ((',' + emote) if (emote or ev) else '') + ((',' + ev) if ev else '')
    return '\\pf[%s]%s: %s' % (tag, NAMES.get(who, who.title()), text)


def N(name, text): return '%s: %s' % (name, text)
def S(code): return {'script': code}
def IF(cond, then, els=None): return {'if': cond, 'then': then, **({'else': els} if els is not None else {})}
def CH(opts, branches, cancel=None):
    """`cancel`: what the Back button picks, counted from 0 (left out: the last option); 0: Back does nothing, you have to answer.
    RPG Maker counts from 1. Until 2026-12-23 the number went through as it was, so Back picked the option BEFORE the one
    meant: "Yes" on every yes/no box of the new story, Vex's offers included (tools/audit/back_button.py)"""
    return {'choices': opts, 'branches': branches, 'cancel': len(opts) if cancel is None else cancel and cancel + 1}
def MV(who, route, wait=True): return {'move': {'who': who, 'route': route, 'wait': wait}}
def SE(name): return {'se': name}
def SETV(n): return {'var': [STEP, n]}
def AT(n): return {'var': [STEP, n]}           # page condition: RB_CH1_STEP >= n
HIDE = []                                       # an empty page: the event is gone


def page(cmds, sprite='', d='down', cond=None, trigger='action', through=False, opacity=255, step=False):
    p = {'commands': cmds, 'trigger': trigger, 'move': 'fixed'}
    if sprite: p['graphic'] = {'sprite': sprite, 'dir': d, **({'opacity': opacity} if opacity != 255 else {})}
    if cond: p['cond'] = cond
    if through: p['through'] = True
    if step: p['step_anime'] = True
    return p


def ev(name, at, *pages): return {'type': 'event', 'name': name, 'at': list(at), 'pages': list(pages)}


def strips(base, tiles, cond, scene):
    """touch strips that each play `scene` (once: the scene moves the step on)"""
    return [ev('%s %d' % (base, i + 1), t, page([], through=True),
               page(scene, cond=cond, trigger='touch', through=True)) for i, t in enumerate(tiles)]


BACK = S('pbMoveRoute($game_player, [PBMoveRoute::BACKWARD], true)')


# ---- 110 / 109: the Dovetail ---------------------------------------------------------------------------------------
def cabin():
    wake = [{'tone': [-255, -255, -255, 0, 0]}, {'wait': 20}, {'tone': [0, 0, 0, 0, 30]}, {'wait': 30},
            N('Captain Edda', "Five minutes to Ferrow's Landing!"),
            N('Captain Edda', 'All circuit rookies, get your boots on and haul up to the rail!'),
            S('Prismfall.choose_look'),                       # the porthole glass (Core 026)
            S('pbTrainerName'),                               # the registration slip wants a name
            S('$player.has_running_shoes = true'), S('Prismfall.choose_difficulty'),
            {'var': ['STORY_ACT', 1]}, {'var': ['STORY_CHAPTER', 1]}, {'selfswitch': ['A', True]}]
    slip = ['VELMORA FESTIVAL CIRCUIT — DECENNIAL REGISTRATION. Eighteen Badges. Crownhaven, Autumn Equinox.',
            'Registered: \\PN.']
    return [ev('RB Wake-up', (1, 13), page(wake, trigger='autorun'), page(HIDE, cond={'self': 'A'})),
            ev('RB Registration slip', (4, 7), page(slip))]


def deck():
    scene = [SE('Cries/LAPRAS'), {'wait': 20},
             MV('RB Captain Edda', ['right', 'right', 'right', 'right']),
             P('EDDA', 'happy', "There's the mainland, kid. Smell that? Kelp, tar, and bad decisions."),
             N('Edda', 'First time crossing into Velmora?'),
             CH(['Starting the Gym circuit.', 'Just seeing the region.'],
                [[P('EDDA', 'happy', 'Figured. Every ten years the Festival brings fresh boots off my gangplank.'),
                  N('Edda', 'Eighteen Gyms across seven kingdoms. Most folks stop counting around six.')],
                 [P('EDDA', 'deadpan', 'Nobody rides a salt-soaked packet ferry in spring just for the fog.'),
                  N('Edda', "You've got that circuit itch in your shoulders. I know the look.")]], cancel=0),
             P('EDDA', 'neutral', 'Take one piece of free advice before the bell rings.'),
             N('Edda', "Stop by Imelda Larch's field station up on the headland first—get your starter registered."),
             N('Edda', "Town's half-asleep till noon, and the Strand Road's no place to walk empty-handed."),
             N('Deckhand', "Lines out! Ferrow's Landing, starboard side!"),
             P('EDDA', 'happy', "Mind the gap, \\PN. And don't let the harbor kids talk you out of your lunch."),
             SETV(1), {'selfswitch': ['B', True]}]
    to_cabin = [{'tone': [-255, -255, -255, 0, 0]}, {'selfswitch': ['A', True]},
                {'transfer': {'map': 110, 'x': 5, 'y': 7, 'dir': 'left'}}]
    gangway_shut = [N('Deckhand', "Gangway's not down yet, rookie! Head up to the bow rail — Captain Edda's calling everyone."),
                    MV('player', ['up'])]  # Gemini, the playtest REPORT.md P1
    gangway_open = [SE('Door exit'), {'tone': [-255, -255, -255, 0, 12]}, {'wait': 14},
                    {'transfer': {'map': 100, 'x': 34, 'y': 55, 'dir': 'up'}}, {'tone': [0, 0, 0, 0, 12]}]
    return [ev('RB Opening', (16, 13), page(to_cabin, trigger='autorun'),
               page(scene, cond={'self': 'A'}, trigger='autorun'), page(HIDE, cond={'self': 'B'})),
            ev('RB Captain Edda', (6, 9), page([], 'NPC 14', 'right'),
               page([P('EDDA', 'happy', "Mind the gap, \\PN. And don't let the harbor kids talk you out of your lunch.")],
                    'NPC 14', 'down', cond=AT(1))),
            ev('RB Gangway', (9, 15), page(gangway_shut, trigger='touch'),
               page(gangway_open, cond=AT(1), trigger='touch'))]


# ---- 100: Ferrow's Landing -------------------------------------------------------------------------------------------
def ferrow():
    from story_reboot_ch13 import TURN, extra
    REI, MIN, LIL = 'RB Reid', 'RB Mina', 'RB Lillipup (pier)'
    arrival = [IF('%s == 1' % V, [SE('Cries/WINGULL'),
                                  N('Harbor Guide', "Welcome to Ferrow's Landing!"),
                                  N('Harbor Guide', "Heading up to Professor Larch's field station? Follow the east lane up the headland!"),
                                  SETV(2)]),
               {'selfswitch': ['A', True]}]
    guard = [S('pfm_face("RB Lookout", :player) rescue nil'),
             N('Lookout', "Hold up, rookie—you've got empty belt clips!"),
             N('Lookout', "Wild Pokémon on the Strand Road don't wait for introductions."),
             N('Lookout', 'Head up the east hill to Larch Research Station and pick your partner first.')]
    pier = [MV('player', ['turn_down']), MV(MIN, [{'jump': [0, 0]}, {'jump': [0, 0]}], wait=False), SE('Cries/LILLIPUP'), MV(LIL, ['through_on', {'speed': 5}, 'up 2', {'jump': [0, 0]}]),
            N('Mina', "Reid! Look! Fresh belt clip—that's the ferry kid!"),
            MV('RB Reid', ['up', 'up']),
            P('REID', 'happy', "Hey! You made it off Edda's boat in one piece. I'm Reid—grown up two streets over.", 'exclaim', 'RB Reid'),
            N('Mina', "And I'm Mina. Tell them you're already going to win the Festival, Reid."),
            TURN(REI, 'down'),
            P('REID', 'blush', 'Mina, come on—let them breathe first!'),
            N('Mina', 'You practiced your speech in the mirror for twenty minutes.'),
            MV(MIN, [{'jump': [0, 0]}]), TURN(REI, 'up'),
            P('REID', 'happy', 'That was—look, ignore my sister. I just registered this morning too.'),
            N('Reid', "Got my partner Lillipup ready to roll, and I've been itching for a real first match."),
            SE('Cries/LILLIPUP'), MV(LIL, [{'jump': [0, 0]}, 'turn_up']),
            P('REID', 'neutral', "What do you say, \\PN? One-on-one, right here on the boards before we hit the road?"),
            N('Mina', "Go easy on them, Reid! Their shoes aren't even scuffed yet!"),
            P('REID', 'happy', "Hey, nobody gets better if you pull your punches. Ready? Let's see what you've got!"),
            IF('setBattleRule("canLose"); TrainerBattle.start(:RIVAL_REID, "Reid", 1)',
               [P('REID', 'shocked', 'Whoa—okay! Did NOT see that coming!'),
                P('REID', 'happy', "Ha! Nice work, \\PN! Lillipup, shake it off—you did great, buddy."),
                MV(LIL, ['dir_fix_on', 'down', 'dir_fix_off']), MV(MIN, ['up', 'turn_right', {'jump': [0, 0]}]), TURN(REI, 'left'),
                N('Mina', 'Wait, you lost?! You literally just told Mum you were undefeated!'),
                P('REID', 'blush', 'I WAS undefeated! That was ten minutes ago!'),
                P('REID', 'happy', "Seriously though—that felt awesome. If you're that sharp on day one, this circuit's gonna be fun.")],
               [SE('Cries/LILLIPUP'), MV(LIL, [{'jump': [0, 0]}, {'jump': [0, 0]}]), P('REID', 'happy', 'Yes! Nice finish, Lillipup!'),
                MV(MIN, ['up', 'turn_up', {'jump': [0, 0]}]),
                N('Mina', "See?! Told you! Ferrow's finest, right here!"),
                P('REID', 'neutral', "Hey, don't sweat it—you had me sweating half the fight."),
                N('Reid', 'Here, let me patch your partner up quick so you\'re fresh for the Strand Road.'),
                {'heal': True}]),
            TURN(REI, 'up'),
            P('REID', 'happy', "I'm heading north through the Strand Road toward Saltmere—gonna catch a couple more partners on the way."),
            N('Mina', "Bring me back a Playhouse ticket stub! And don't forget to eat real food!"),
            P('REID', 'happy', "Yeah, yeah, boss. See you in Saltmere, \\PN—don't fall behind!"),
            MV(LIL, ['through_on', 'wait 6', {'speed': 5}, 'up 8', {'opacity': 0}], wait=False), MV(REI, ['through_on', {'speed': 4}, 'up 8', {'opacity': 0}], wait=False), MV('player', ['wait 6', 'turn_up']), MV(MIN, [{'jump': [0, 0]}, 'wait 2', {'jump': [0, 0]}]), {'waitmove': True},
            SETV(4)]
    porch = [N('Net-Mender', '...Afternoon.'),
             N('Net-Mender', "Careful of the hooks by the rail. Tide brings in half the bay's driftwood.")]
    case = [N('Net-Mender', "Don't mind the box. Old habit—easier to keep it by the door than throw it out."),
            N('Net-Mender', 'You starting the circuit?'),
            CH(['Yes.', 'Just passing through.'],
               [[N('Net-Mender', "...Keep your own pace. Crownhaven's loud enough without letting it tell you what you're worth."),
                 N('Net-Mender', "My little sister's already up the road somewhere. Red scarf, sharp mouth."),
                 N('Net-Mender', "If she acts like she doesn't care whether she wins, don't buy it.")],
                [N('Net-Mender', "Smartest thing anyone's said on this porch all week.")]], cancel=1),
            S('pfm_set(:sq07_tessa_porch_found)')]
    return ([ev('RB Pier arrival', (33, 57), page([]), page(arrival, cond=AT(1), trigger='autorun'),
                page(HIDE, cond={'self': 'A'})),
             ev('RB Harbor Guide', (35, 53),
                page([N('Harbor Guide', "Heading up to Professor Larch's field station? Follow the east lane up the headland!")],
                     'NPC 15', 'left')),
             ev('RB Lookout', (36, 2), page(guard[1:], 'NPC 03', 'down'),
                page([N('Lookout', "Wild Pokémon on the Strand Road don't wait for introductions.")], 'NPC 03', 'down', cond=AT(3)))]
            + [ev('RB North gate %d' % (i + 1), (31 + i, 1), page(guard + [BACK], trigger='touch'),
                  page([], cond=AT(3), through=True)) for i in range(5)]
            + [ev('RB Reid', (34, 50), page([]), page([], 'REID', 'up', cond=AT(3)), page(HIDE, cond=AT(4))),
               ev('RB Mina', (33, 50), page([]),
                  page([N('Mina', "Reid's going to win the whole Festival. He practised the speech.")], 'MINA', 'up', cond=AT(3)),  # filler
                  page([N('Mina', "Bring me back a Playhouse ticket stub too!")], 'MINA', 'up', cond=AT(4)))]       # filler
            + [extra(LIL[3:], (35, 50), 'Followers/LILLIPUP', 'up', AT(3), AT(4), hidden=False, step=True)]
            + strips('RB Pier steps', [(33, 47), (34, 47), (35, 47)], AT(3), [IF('%s == 3' % V, pier)])
            # Tessa's brother, on the terrace of the west house, and his case on the rail (a solid tile, used from beside it). Until 2026-12-23 they
            # stood at (2, 32), which was a porch before the town was redrawn and has been the bushes behind the lighthouse since.
            + [ev('RB Net-mender', (13, 31), page(porch, 'NPC 10', 'down')),
               ev('RB Closed case', (13, 33), page(case))]
            + harbor_master())


# ---- side quest #3: the storm-logs (Gemini's places, 4666d706) ------------------------------------------------------
LOGS = {1: (520, (11, 96), '"Oct 4 — Swell rose past the Rest stones. Two Lapras guided the skiff clear of the reef."'),
        2: (527, (77, 46), '"Oct 11 — Chalk arches hummed before the tide turned. Not wind—something deeper."'),
        3: (528, (43, 63), '"Oct 19 — Wild Wingull refuse the eastern shoal. Saltmere\'s old stone is quiet as glass."'),
        4: (146, (74, 60), '"Oct 26 — Leaving the last chart by Saltmere\'s east wall. The cove stays safe without lamps."')}


def storm_log(n):
    _mid, at, text = LOGS[n]
    return ev('RB Storm-Log %d' % n, at, page([]),
              page([{'comment': 'Condition: map_flag(:sq03_storm_logs_started)'}, N('Storm-Log #%d' % n, text),
                    S('pfm_add(:sq03_logs_found)'), {'selfswitch': ['A', True]}], 'Object ball'),
              page(HIDE, cond={'self': 'A'}))


def logs_on(mid): return [storm_log(n) for n, (m, _at, _t) in LOGS.items() if m == mid]


def harbor_master():
    talk = [IF('pfm?(:sq03_storm_logs_done)',
               [N('Harbor Master', "Old Bram's Lapras still sing off that south cove.")],                    # filler
               [IF('!pfm?(:sq03_storm_logs_started)',
                   [N('Harbor Master', "Four storm-logs washed out of Old Bram's skiff last autumn—all up the west coast."),
                    N('Harbor Master', "Bring me all four and I'll mark the hidden cove where his Lapras still shelter."),
                    N('Harbor Master', "First one's snagged down by Ferryman's Rest on the Strand Road if you've got sharp eyes."),
                    S('pfm_set(:sq03_storm_logs_started)')],
                   [IF('pfm_count(:sq03_logs_found) >= 4',
                       [N('Harbor Master', "All four oilskins, dry enough to read! Old Bram's Lapras still sing off that south cove."),
                        N('Harbor Master', 'Take this Mystic Water—and keep an ear out whenever the sea-fog rolls past the headland.'),
                        S('pbReceiveItem(:MYSTICWATER)'), S('pfm_set(:sq03_storm_logs_done)')],
                       [N('Harbor Master', "Still missing pages—check Lacecliff's tide-rock after dark, Marram's dunes, and Saltmere's pier.")])])])]
    return [ev('RB Harbor Master', (44, 45), page(talk, 'NPC 06', 'up'))]


# ---- side quest #5: the stray Wooloo (Gemini's places; replaces the Mile's own Shepherd and Wooloo) -----------------------
def wooloo():
    shep = [IF('pfm?(:sq05_wooloo_done)',
               [N('Coastal Shepherd', "Not a burr on 'em. Bless your boots.")],                                  # filler
               [IF('pfm_count(:sq05_wooloo_count) >= 3',
                   [N('Coastal Shepherd', "Bless your boots! Not a burr on 'em. Take this Silk Scarf and a pocket of Oran Berries!"),
                    S('pbReceiveItem(:SILKSCARF)'), S('pbReceiveItem(:ORANBERRY, 3)'), S('pfm_set(:sq05_wooloo_done)')],
                   [N('Coastal Shepherd', "Three of my Wooloo rolled straight under the stile and won't come back for whistles!"),
                    N('Coastal Shepherd', 'Check the upper ridge, the mid-pasture, and down by the south bend—nudge \'em back!')])])]
    sheep = [SE('Cries/WOOLOO'), N('Wooloo', 'Baa-baa!'), MV('self', [{'jump': [0, 0]}, {'opacity': 0}]),
             S('pfm_add(:sq05_wooloo_count)'), {'selfswitch': ['A', True]}]
    return ([ev('RB Shepherd', (46, 20), page(shep, 'NPC 20', 'down'))]
            + [ev('RB Wooloo %d' % (i + 1), at, page(sheep, 'Followers/WOOLOO', 'down', step=True), page(HIDE, cond={'self': 'A'}))
               for i, at in enumerate([(40, 14), (48, 26), (30, 78)])])


# ---- side quest #10: the pie-thief Nickit (Gemini's places, 1c3db95f; the last stop moved from 146 (28,58), which is walled
# in on the built map, to the breakwater below it, (28,62)) ---------------------------------------------------------------
def nickit_market():
    baker = [IF('pfm?(:sq10_nickit_done)',
                [N('Saltmere Baker', "Half the market owes you lunch. I'm serious.")],                         # filler
                [IF('pfm?(:sq10_nickit_beaten)',
                    [N('Saltmere Baker', 'Caught the little rascal red-pawed? Bless you—take this Amulet Coin! Half the market owes you lunch!'),
                     S('pbReceiveItem(:AMULETCOIN)'), S('pfm_set(:sq10_nickit_done)')],
                    [IF('pfm_count(:sq10_chase) == 0',
                        [SE('Cries/NICKIT'),
                         MV('RB Pie Nickit', ['through_on', {'jump': [0, 1]}, 'down', 'down', 'down', {'opacity': 0}]),
                         N('Saltmere Baker', "Hey! Stop that fox! That's the third pie off my sill today!"),
                         S('pfm_add(:sq10_chase)')],
                        [N('Saltmere Baker', "Hey! Stop that fox! That's the third pie off my sill today!")])])])]   # (the script's line, again)
    return [ev('RB Saltmere Baker', (44, 49), page(baker, 'NPC 11', 'down')),
            ev('RB Pie Nickit', (45, 48), page([], 'Followers/NICKIT', 'down', step=True),
               page([{'comment': 'Condition: map_count(:sq10_chase) >= 1'}]))]


def nickit_oldtown():
    run = [SE('Cries/NICKIT'), MV('self', ['through_on', {'jump': [0, 0]}, 'down', 'down', {'opacity': 0}]),
           S('pfm_add(:sq10_chase)'), {'selfswitch': ['A', True]}]
    return [ev('RB Nickit Stop 1', (44, 17), page([]),
               page([{'comment': 'Condition: map_count(:sq10_chase) == 1'}] + run, 'Followers/NICKIT', 'up', step=True),
               page(HIDE, cond={'self': 'A'}))]


def nickit_breakwater():
    fight = [SE('Cries/NICKIT'),
             S('WildBattle.start(:NICKIT, 18)'),
             IF('[1, 4].include?($game_variables[1])', [S('pfm_set(:sq10_nickit_beaten)'), {'selfswitch': ['A', True]}])]
    return [ev('RB Nickit Final', (28, 62), page([]),
               page([{'comment': 'Condition: map_count(:sq10_chase) >= 2'}] + fight, 'Followers/NICKIT', 'up', step=True),
               page(HIDE, cond={'self': 'A'}))]


# ---- 103: Larch Research Station -----------------------------------------------------------------------------------
PICKER = ("gens = (1..9).to_a\ng = pbMessage(_INTL(\"Which region's partners?\"), gens.map { |n| _INTL(\"Generation {1}\", n) }, -1)\n"
          "if g >= 0\n  gen = gens[g]\n  lines = (0..2).map { |s| Prismfall::Rival.line(gen, s) }\n"
          "  names = lines.each_with_index.map { |l, i| [_INTL(\"Grass: \"), _INTL(\"Fire: \"), _INTL(\"Water: \")][i] + GameData::Species.get(l[0]).name }\n"
          "  s = pbMessage(_INTL(\"Pick a partner.\"), names + [_INTL(\"Back\")], 3)\n"
          "  if s >= 0 && s < 3 && pbAddPokemon(lines[s][0], 5)\n"
          "    Prismfall.record_starter($player.party[-1], gen: gen, slot: s)\n    pfm_set(:starter_picked)\n  end\nend\n")


def station():
    from story_reboot_ch13 import BUBBLE, TURN, WALK, GONE, extra      # the stage business (that file imports this one)
    LAR, BALLS = 'RB Professor Larch', ['RB Partner ball %d (Station)' % i for i in (1, 2, 3)]
    to_table = [MV(LAR, ['through_on', 'up 2', 'right', 'turn_down']), *WALK(19, 11, 'up')]
    back_round = MV(LAR, ['through_on', 'left', 'down 2', 'face_player'])
    scene = [MV(LAR, ['turn_right', 'wait 10']), BUBBLE(LAR, 3), {'wait': 10}, TURN(LAR, 'face_player'),
             P('LARCH', 'happy', "Ah—there's our ferry arrival! Come in, come in. Mind the wet boots on the kelp samples."),
             N('Prof. Larch', 'Imelda Larch. I run the coastal field station here and handle rookie circuit kits.'),
             P('LARCH', 'neutral', "Velmora's seven kingdoms haven't hosted a Festival of Champions in ten years."),
             N('Prof. Larch', 'Eighteen Wardens, eighteen very different ways of raising Pokémon.'),
             TURN(LAR, 'left'),
             N('Prof. Larch', 'And right now, the whole coast is waking up early—spring blooms three weeks off schedule.'),
             TURN(LAR, 'face_player'),
             P('LARCH', 'happy', 'Which is a headache for my notebooks, and a wonderful year to walk the road!'),
             N('Prof. Larch', "Step up to the table, \\PN. Your first partner's waiting."),
             *to_table, SE('GUI storage put down'), *[MV(n, [{'opacity': 255}, {'jump': [0, 0]}], wait=False) for n in BALLS], {'wait': 14},
             S(PICKER),
             IF('!pfm?(:starter_picked)', [N('Prof. Larch', "Take your time. They're not going anywhere."), *[GONE(n, wait=False) for n in BALLS], back_round, {'exit': True}]),  # filler
             SE('GUI storage pick up'), GONE(BALLS[0]),
             P('LARCH', 'happy', "Good eye. Look how steady they are already—that one's going to keep up with you."),
             N('Prof. Larch', 'Take these before you bolt out the door: five Poké Balls and a fresh Pokédex.'),
             S('$player.has_pokedex = true'), '\\me[Key item get]\\PN received the Pokédex!',
             S('pbReceiveItem(:POKEBALL, 5)'),
             # The Exp. All's effect (Player#has_exp_all; the "noexpall" password turns it off). The game never gave one:
             # without it a team of six reaches Gym 1 five to eight levels under its cap of 25 (the real-battle walk
             # of 2026-12-16, design/ACT1_DIFFICULTY.md).
             N('Prof. Larch', "And clip this League Exp. All to your strap—your whole team learns together on Velmora's roads."),
             S('$player.has_exp_all = true'), '\\me[Key item get]\\PN activated the Exp. All! The whole party shares Exp. Points now!',
             *[GONE(n, wait=False) for n in BALLS[1:]], back_round, TURN('player', 'left'),
             P('LARCH', 'neutral', "Saltmere's Playhouse is your first stop north up the Strand Road—Gym One, Dorian Pell."),
             N('Prof. Larch', "Careful down on the pier before you leave; Reid's been pacing the planks since dawn."),
             P('LARCH', 'happy', "Try not to let him talk your ear off. Good luck out there, \\PN!"),
             {'switch': ['CH1_STARTER_GOT', True]}, SETV(3)]
    after = [P('LARCH', 'neutral', "Saltmere's Playhouse is your first stop north up the Strand Road—Gym One, Dorian Pell.")]
    return [ev('RB Professor Larch', (18, 10), page([IF('%s == 2' % V, scene, after)], 'trainer_PROFESSOR', 'down'),
               page(after, 'trainer_PROFESSOR', 'down', cond=AT(3)))] + [extra(n[3:], at, 'Object ball', 'down', AT(2), AT(3))
                                                                         for n, at in zip(BALLS, ((19, 10), (20, 10), (19, 9)))]


# ---- 521: Windfall Row (optional) ------------------------------------------------------------------------------------
def windfall():
    from story_reboot_ch13 import BUBBLE, TURN, extra
    JUN, PET = 'RB Juno', 'RB Petilil (Windfall)'
    spar = [MV(JUN, ['turn_up', 'wait 8']), SE('Cries/PETILIL'), MV(PET, [{'jump': [1, 0]}, {'jump': [-1, 0]}], wait=False),
            P('JUNO', 'neutral', "Three weeks early... and the nectar's twice as sweet as last spring."),
            BUBBLE(JUN, 3), {'wait': 8}, TURN(JUN, 'face_player'),
            P('JUNO', 'happy', 'Oh! Hullo! Another new circuit face—and you actually took the side road!'),
            N('Juno', "I'm Juno Hale. Botanical courier out of Elowen—mostly hauling seed-slips and arguing with weather charts."),
            S('pfm_set(:ch1_juno_met)'),             # Gossamer Wood (story_reboot_ch2.py) greets you as an old face
            P('JUNO', 'neutral', 'The orchards along Windfall Row are blooming way ahead of the frost calendar.'),
            SE('Cries/PETILIL'), MV(PET, [{'jump': [0, 0]}, {'jump': [1, 0]}, {'jump': [0, 0]}, {'jump': [-1, 0]}, 'turn_down'], wait=False),
            N('Juno', "My Petilil's been bouncing off the baskets all morning."),
            P('JUNO', 'happy', 'Want a quick friendly spar before you head back to the coast? Great way to stretch your legs!'),
            CH(["Sure, let's battle!", 'Maybe later.'],
               [[P('JUNO', 'happy', "Lovely! Don't mind the petals—they get everywhere once we start!"),
                 IF('setBattleRule("canLose"); TrainerBattle.start(:RIVAL_JUNO, "Juno", 5)',
                    [P('JUNO', 'happy', "Ooh, crisp footwork! My aunt would've handed you two jars of pear jam for that.")],
                    [P('JUNO', 'happy', 'Petals everywhere! Good match, though—you nearly had me.'), {'heal': True}]),  # filler
                 N('Juno', "Take a couple of Super Potions for the road—Saltmere's sea-wind bites harder than you'd think."),
                 S('pbReceiveItem(:SUPERPOTION, 2)'), S('pfm_set(:ch1_juno_j0_done)'),
                 P('JUNO', 'neutral', "I'm heading up toward Gossamer Wood next to check Tamsin's silk-groves. See you around, \\PN!")],
                [P('JUNO', 'happy', "No rush! I'll be right here arguing with these apple blossoms whenever you're ready.")]])]
    done = [P('JUNO', 'neutral', "I'm heading up toward Gossamer Wood next to check Tamsin's silk-groves. See you around, \\PN!")]
    hera = [SE('Cries/HERACROSS'),
            N('Orchard Keeper', "That bruiser's been hogging our sap-row since sunrise!"),
            N('Orchard Keeper', "Careful—it's way too keyed up for a Poké Ball, just drive it back up into the canopy!"),
            S('Prismfall::Bosses.wild_battle(:WINDFALL_HERACROSS)'),
            IF('$game_variables[1] == 1',
               [MV('RB Orchard Heracross', ['through_on', {'jump': [0, -2]}, 'up', 'up', 'up', {'opacity': 0}]),
                N('Orchard Keeper', "Whew! Look at it go—bet it won't settle down till much deeper in the season."),
                N('Orchard Keeper', 'You just saved half our spring press, kid!'),
                N('Orchard Keeper', "From now on, I'll teach any partner of yours Headbutt, free!"),   # the script's line, less the stall
                S('pfm_set(:sq08_heracross_driven)'), {'selfswitch': ['A', True]}])]
    keeper = [IF('pfm?(:sq08_heracross_driven)',
                 [N('Orchard Keeper', 'Headbutt, then? Free, like I said.'), S('pbMoveTutorChoice(:HEADBUTT)')],   # filler
                 [N('Orchard Keeper', "That bruiser's been hogging our sap-row since sunrise!")])]
    return [ev('RB Juno', (58, 57), page([IF('pfm?(:ch1_juno_j0_done)', done, spar)], 'JUNO', 'down'),
               page(HIDE, cond={'var': ['STORY_CHAPTER', 2]})),
            extra(PET[3:], (59, 57), 'Followers/PETILIL', 'down', None, {'var': ['STORY_CHAPTER', 2]}, hidden=False, step=True),
            ev('RB Orchard Heracross', (41, 24), page(hera, 'Followers/HERACROSS', 'left', step=True),
               page(HIDE, cond={'self': 'A'})),
            ev('RB Orchard Keeper', (44, 25), page(keeper, 'NPC 06', 'left'))]


# ---- 520: the west road (Tessa) --------------------------------------------------------------------------------------
def mile():
    scene = [SE('Cries/WINGULL'),
             MV('RB Reid (road)', [{'opacity': 255}, 'left', 'left', 'left', 'left']),
             P('REID', 'happy', "Hey, \\PN! Beat you to—oh. Hey, Tessa! Didn't know you were running the circuit this year!"),
             MV('RB Wingull (road)', [{'jump': [0, 1]}]),
             SE('Cries/WINGULL'),
             P('TESSA', 'deadpan', 'I\'m not "running" anything, Reid. I\'m walking north.'),
             N('Tessa', 'And one of your bright-eyed Ferrow rookies left a bruised Wingull in the ditch ten minutes ago.'),
             P('REID', 'shocked', "Hey, that wasn't me! I heal my wilds if I knock 'em out!"),
             P('TESSA', 'angry', "Didn't say it was you. Said it's what happens when everyone treats the road like a scoreboard."),
             MV('RB Tessa (road)', ['turn_right']),
             P('TESSA', 'neutral', "You're the ferry kid. \\PN, right?"),
             N('Tessa', "If you're going to fight your way to Saltmere, carry spare potions and watch where you step."),
             P('REID', 'neutral', "Come on, Tessa, loosen up a little! We're finally on the circuit together—"),
             P('TESSA', 'deadpan', 'We\'re heading to the same town. That\'s not "together."'),
             N('Tessa', "Saltmere's tide is acting weird past Marram Down anyway. Try not to get washed off the rocks."),
             MV('RB Tessa (road)', ['through_on', 'left', 'left', 'left', 'left']),
             P('REID', 'sweat', '...Okay, yeah. Still prickly.'),
             P('REID', 'happy', "She's alright once you get past the glare, promise. Come on—race you to Saltmere!"),
             MV('RB Reid (road)', ['through_on', 'left', 'left', 'left', 'left', 'left', 'left', 'left', 'left', 'left']),
             SETV(5)]
    return ([ev('RB Tessa (road)', (4, 73), page([]), page([], 'TESSA', 'down', cond=AT(4)), page(HIDE, cond=AT(5))),
             ev('RB Wingull (road)', (4, 74), page([]), page([], 'Followers/WINGULL', 'up', cond=AT(4), step=True),
                page(HIDE, cond=AT(5))),
             ev('RB Reid (road)', (14, 73), page([]), page([], 'REID', 'left', cond=AT(4), through=True, opacity=0),
                page(HIDE, cond=AT(5)))]
            + strips('RB Road check', [(8, y) for y in range(71, 77)], AT(4), [IF('%s == 4' % V, scene)])
            + logs_on(520) + wooloo())


# ---- 527: the Lost Thread cove (#6, night) ---------------------------------------------------------------------------
def lacecliff():
    crate = [IF('PBDayNight.isNight?',
                [SE('Cries/NICKIT'), S('pbReceiveItem(:BLACKGLASSES)'), {'selfswitch': ['A', True]}],
                ['An old waxed crate, wedged in the rocks. The tide is in over its lid.'])]
    rubbing = [IF('PBDayNight.isNight?',
                  ['A faded rubbing of strange, eye-shaped runes arranged in a ring of seventeen points—one space left blank.',
                   'Scrawled along the margin in fresh ink: "Compare against Duneholt Ossuary wall."',
                   S('pfm_set(:sq06_lost_thread_rubbing)')],
                  ['A sheet of charcoal paper, soaked through. It will dry by dark.'])]
    return [ev('RB Waxed crate', (66, 48), page(crate), page(['An old waxed crate, empty now.'], cond={'self': 'A'})),
            ev('RB Charcoal rubbing', (75, 48), page(rubbing))] + logs_on(527)


# ---- 146: Saltmere harbour -------------------------------------------------------------------------------------------
def harbour():
    from story_reboot_ch13 import SHAKE, BUBBLE, TURN
    HAS, DOC, ORL, SUR, DOR = 'RB Foreman Hask', 'RB Dockworker', 'RB Surveyor Orlo', 'RB Surveyor', 'RB Dorian (standoff)'
    orin = [IF('%s == 5' % V, [
        SE('Cries/FINNEON'), {'wait': 30},
        MV('RB Orin', ['turn_up']),
        P('ORIN', 'happy', 'Good afternoon. You walk quietly—I barely heard your boots on the cobbles.'),
        N('Orin', 'Forgive the damp coat. Low swells have been tossing reef Pokémon up onto the stones all week.'),
        P('ORIN', 'neutral', "Orin Vey. Ecological Directorate—and, this year, patron of Crownhaven's Festival."),
        N('Orin', "You've got a fresh circuit badge clip. Heading for Dorian's Playhouse?"),
        CH(['Yes, challenging Gym 1.', "What's wrong with the tide?"],
           [[P('ORIN', 'happy', 'Good. Dorian puts on a show, yes, but he teaches rookies to read a room.'),
             N('Orin', 'More trainers ought to learn that before they reach the high roads.')],
            [P('ORIN', 'neutral', 'Sharp question. Coastal currents have been pulling harder than our charts predicted.'),
             N('Orin', 'Everything in Velmora leans on an old balance. When it shifts, the small Pokémon feel it first.')]], cancel=0),
        P('ORIN', 'happy', "I have a meeting with the harbour clerk before dusk, so I'll leave you to the sea breeze."),
        N('Orin', 'Mind the wet stone, \\PN. I hope I see your name on the Crownhaven bracket come autumn.'),
        MV('RB Orin', ['through_on', 'up', 'up', 'up', 'up', 'up', 'up', 'up']),
        SETV(6)]), {'selfswitch': ['A', True]}]
    standoff = [
        S('$game_player.turn_generic(($game_player.x < 53) ? 6 : 4)'), MV(HAS, [{'jump': [0, 0]}]), SE('Player bump'), MV(ORL, ['dir_fix_on', 'right', 'dir_fix_off'], wait=False), MV(DOC, [{'jump': [0, 0]}]),
        N('Foreman Hask', "Tell your fancy foundation to read a harbour chart! That grotto's been our nursery forty years!"),
        MV(ORL, ['left']),
        N('Surveyor Orlo', "We have a signed Directorate ecological survey permit—we're only logging baseline stone resonance!"),
        N('Foreman Hask', 'Last time clerks "logged" our rocks, half the reef went quiet for a season!'),
        MV(DOR, ['through_on', {'opacity': 255}, {'speed': 4}, 'right 5', 'up', 'right']), TURN(HAS, 'left'),
        P('DORIAN', 'happy', 'Easy, gentlemen! Save the roaring for my matinee—my ticket holders actually pay for drama!'),
        P('DORIAN', 'neutral', 'Hask, lower the boat-hook. Orlo, put that clipboard away before the gulls eat it.'),
        MV(HAS, [{'jump': [0, 0]}]),
        N('Foreman Hask', "Dorian, stay out of it—this ain't stage business!"),
        P('DORIAN', 'serious', "Everything on Saltmere's quay is my business, Hask. Half my balcony seats belong to your crew."),
        N('Dorian', "And half my town lives off that tide. If the water's pulling wrong, shouting on wet rock fixes nothing."),
        TURN(DOR, 'face_player'), BUBBLE(DOR, 3), {'wait': 12},
        P('DORIAN', 'happy', 'Ah—fresh blood! Just who I needed: an impartial circuit trainer with zero harbour grudges!', '', 'RB Dorian (standoff)'),
        N('Dorian', "The tide's dropping out of the sea-cave mouth right now."),
        N('Dorian', 'Go down, see what\'s stirring up the reef, and bring me back the truth.'),
        N('Dorian', "If you settle my docks, I'll raise the Playhouse curtain for your Gym match myself!"),
        N('Foreman Hask', 'Hmph. Kid steps into our cave, kid meets the crew. Fair warning.'),
        {'tone': [-34, -20, 0, 0, 20]}, {'wait': 24},
        SE('Anim/Water5'), SHAKE(2, 4, 24), S('pf_tide_open!'),
        {'tone': [0, 0, 0, 0, 20]}, {'wait': 20},
        # both sides go in ahead of you, and Dorian goes back to his matinee
        MV(HAS, ['through_on', 'right', 'up', {'opacity': 0}], wait=False), MV(ORL, ['through_on', 'left', 'up', {'opacity': 0}], wait=False), MV(DOC, ['through_on', 'wait 10', 'right', 'up 2', {'opacity': 0}], wait=False),
        MV(SUR, ['through_on', 'wait 10', 'left', 'up 2', {'opacity': 0}], wait=False), MV(DOR, ['through_on', 'left', 'down', 'left 5', {'opacity': 0}]),
        SETV(7)]
    crowd = [('RB Foreman Hask', (52, 61), 'trainer_SAILOR', 'right'), ('RB Dockworker', (52, 62), 'NPC 20', 'right'),
             ('RB Surveyor Orlo', (55, 61), 'trainer_SCIENTIST', 'left'), ('RB Surveyor', (55, 62), 'NPC 21', 'left')]
    return ([ev('RB Orin', (47, 8), page([]), page([], 'ORIN', 'down', cond=AT(5)), page(HIDE, cond=AT(6))),
             ev('RB Orin on the harbour', (1, 2), page([]), page(orin, cond=AT(5), trigger='autorun'),
                page(HIDE, cond={'self': 'A'})),
             ev('RB Dorian (standoff)', (45, 62), page([]), page([], 'DORIAN', 'right', cond=AT(5), through=True, opacity=0),
                page(HIDE, cond=AT(7)))]
            + [ev(n, at, page([]), page([N('Foreman Hask', "Not now, kid.") if 'Hask' in n else (N('Surveyor Orlo', "Not now, kid.") if 'Orlo' in n else "Not now, kid.")], spr, d, cond=AT(5)), page(HIDE, cond=AT(7)))      # filler
               for n, at, spr, d in crowd]
            + strips('RB Standoff W', [(49, 60), (49, 61), (49, 62)], AT(6), [IF('%s == 6' % V, standoff)])
            + strips('RB Standoff E', [(57, 60), (57, 61), (57, 62)], AT(6), [IF('%s == 6' % V, standoff)])
            + logs_on(146) + nickit_breakwater())


# ---- 149: the sea cave -----------------------------------------------------------------------------------------------
def cave():
    from story_reboot_ch13 import SHAKE, FLASH, TURN, extra
    HAS, ORL, KRAB = 'RB Hask (stone)', 'RB Orlo (stone)', ['RB Krabby %d (stone)' % i for i in (1, 2, 3)]
    crabs = [SE('Cries/KRABBY')] + [MV(n, ['wait %d' % (4 * i), {'jump': [0, 0]}, 'wait 3', {'jump': [0, 0]}], wait=False) for i, n in enumerate(KRAB)] + [{'wait': 16}]
    out_l, out_r = ['through_on', 'down 6', {'opacity': 0}], ['through_on', 'down 3', 'left', 'down 3', {'opacity': 0}]
    stone = [IF('%s == 7' % V, [
        MV(HAS, ['through_on', 'up 3'], wait=False), MV(ORL, ['through_on', 'up 3']), {'wait': 6}, SE('PC access'), {'wait': 14}, MV(ORL, [{'jump': [0, 0]}]),       # one each side of you
        N('Scientist Orlo', '...Flatline. Zero active output. Wait—the log stamps say this conduit went dormant forty years ago!'),
        TURN(HAS, 'right'),
        N('Foreman Hask', 'Course it\'s quiet! My grandfather watched the glow fade when I was in short trousers.'),
        N('Scientist Orlo', 'Impossible! Our Directorate models say coastal biomes collapse once a Plate relay dies—'),
        N('Foreman Hask', 'Open your eyes, clipboard! Look at the pools!'),
        TURN(HAS, 'down'), TURN(ORL, 'down'), TURN('player', 'down'), *crabs,
        N('Foreman Hask', "Kelp's thick, Krabby are fat, reef's thriving without a lick of ancient magic!"),
        TURN(ORL, 'up'), TURN('player', 'up'), SE('Anim/Earth1'), FLASH(120, 190, 255, 90, 24), {'wait': 20},
        N('Scientist Orlo', 'Still... the dormant frequency etching is intact.'),
        N('Scientist Orlo', "It maps straight up the coast to Ebbmouth's Splash Plate."),
        TURN(ORL, 'left'), TURN('player', 'right'), SE('GUI storage put down'),
        N('Scientist Orlo', "Hand this slate to the Harbour Office and I'll sign over their dockmaster key."),
        TURN(HAS, 'right'), MV(HAS, [{'jump': [0, 0]}]), TURN('player', 'left'),
        N('Foreman Hask', "Don't do it, kid. Hand that reading to Crownhaven's clerks and they'll dredge our cove by summer."),
        N('Foreman Hask', 'Bury that survey reading and cut a quiet deal with us instead.'),
        N('Foreman Hask', "You'll have every dockhand in Saltmere packing the Playhouse to cheer your Gym match!"),
        CH(['Hand the survey to the Harbour Office.', 'Cut a quiet deal with the dockworkers.'],
           [[S('pf_choose(:ch1_tide_stone, :turned_in)'),
             TURN('player', 'right'), SE('GUI storage pick up'),
             N('Scientist Orlo', 'Sensible choice. The Directorate appreciates lawful reporting. Here—the Harbour Office spare key.'),
             S('pbReceiveItem(:SALTMEREHARBOURKEY)'),
             TURN(HAS, 'left'), {'wait': 14}, TURN(HAS, 'right'), TURN('player', 'left'),
             N('Foreman Hask', "...Should've known better than to trust a shiny badge clip."),
             N('Foreman Hask', "Don't expect the docks to clap when you step on Dorian's stage, kid."),
             MV(HAS, out_l), MV(ORL, out_r)],
            [S('pf_choose(:ch1_tide_stone, :deal)'),
             TURN('player', 'right'), MV(ORL, [{'jump': [0, 0]}]),
             N('Scientist Orlo', "You're obstructing a Directorate ecological log! ...Fine. I'll file the site as empty rock."),
             MV(ORL, out_r), TURN('player', 'left'), MV(HAS, [{'jump': [0, 0]}, {'jump': [0, 0]}]),
             N('Foreman Hask', "Ha! Now THAT'S a trainer with eyes in their head!"),
             N('Foreman Hask', 'Keep that quiet stone between us, kid—and save us front-row seats at the Playhouse!'),
             MV(HAS, out_l)]], cancel=0),
        SETV(8)],
        ['A sea-worn pillar of pale blue stone. Quiet, and the pools around it are full.'])]               # filler
    # sight trainers: Essentials sees a trainer by "Trainer(N)" in the event's name; "RB " first for 053
    trainers = [
        {'type': 'trainer', 'name': 'RB Trainer(3) Sailor Hask', 'at': [20, 25], 'sight': 3, 'dir': 'left', 'sprite': 'trainer_SAILOR',
         'trainer': ['SAILOR', 'Hask'],
         'intro': 'Told Dorian fair and square—outsiders don\'t poke around our nursery unchallenged!',
         'after': "Alright, alright—you've got steady hands. Just don't let those surveyors strip the stone!"},
        {'type': 'trainer', 'name': 'RB Trainer(5) Fisherman Tolly', 'at': [22, 17], 'sight': 5, 'dir': 'left',
         'sprite': 'trainer_FISHERMAN', 'trainer': ['FISHERMAN', 'Tolly'],
         'intro': "Whole grotto's been humming since the swell dropped. Let's see if you can handle reef water!",
         'after': 'Whew! You fight cleaner than the harbour wardens. Go on back to the stone, then.'},
        {'type': 'trainer', 'name': 'RB Trainer(2) Scientist Orlo', 'at': [16, 11], 'sight': 2, 'dir': 'right',
         'sprite': 'trainer_SCIENTIST', 'trainer': ['SCIENTIST', 'Orlo'],
         'intro': 'Hold it! Directorate survey clearance required past this shelf—step back or prove your rank!',
         'after': 'Noted. Survey suspended. Temporarily.'}]
    return (trainers
            + [ev('RB Tide Stone', (18, 5), page(stone)),
               ev('RB Hask (stone)', (17, 9), page([]), page([], 'trainer_SAILOR', 'up', cond=AT(7)), page(HIDE, cond=AT(8))),
               ev('RB Orlo (stone)', (19, 9), page([]), page([], 'trainer_SCIENTIST', 'up', cond=AT(7)), page(HIDE, cond=AT(8)))]
            + [extra(n[3:], at, 'Followers/KRABBY', 'down', None, {'var': ['STORY_CHAPTER', 99]}, hidden=False, step=True, through=False) for n, at in zip(KRAB, ((14, 8), (21, 7), (22, 8)))])


# ---- 147: Old Town, the Playhouse door and the Travelling Octave #1 -------------------------------------------------------
def oldtown():
    wren = [IF('!pfm?(:octave_1_done)', [
        N('Wren', 'Shh—hear how calm she is? People think Mimikyu only rattle when nobody\'s looking.'),
        N('Wren', "I'm Wren—first voice of the Travelling Octave. Eight specialists, seven kingdoms, one harmony."),
        N('Wren', "You've got a good ear for a rookie. I'll bank a Leaf Stone on your Octave tally right now."),
        N('Wren', 'Meet my seven peers across Velmora—in Antumbra, our sixth voice will entrust you with an Eevee!'),
        S('Prismfall::Reboot.octave_bank(1, :LEAFSTONE)'), S('pfm_set(:octave_1_done)')],
        [N('Wren', 'Listen to her. Not a rattle.')])]                                                    # filler
    shut = [IF('%s < 8' % V, [N('Costumed Usher', "Curtain's down till Mr Pell's back from the harbour. Check the breakwater first."),  # filler
                              BACK])]
    return [ev('RB Octave Wren', (29, 34), page(wren, 'NPC 21', 'down')),
            ev('RB Octave Mimikyu', (30, 34), page([], 'Followers/MIMIKYU', 'down')),
            ev('RB Playhouse curtain', (27, 34), page(shut, trigger='touch', through=True),
               page([], cond=AT(8), through=True))] + nickit_oldtown()


# ---- 140: Saltmere's north gate ----------------------------------------------------------------------------------------
def saltmere():
    shut = [N('Gate Warden', "Road north onto the Weavers' Road stays closed till you've earned Saltmere's Badge."),
            N('Gate Warden', "Dorian's curtain goes up once the harbour settles—check the breakwater first.")]
    opened = [N('Gate Warden', "First badge shining bright! Gate's all yours—watch your footing across the Grey Saltings!")]
    return ([ev('RB North Gate bar %d' % (i + 1), (43 + i, 6),
                {'commands': shut, 'trigger': 'action', 'move': 'fixed', 'graphic': {'tile': 18119}},
                page([{'comment': 'Condition: badges >= 1'}], through=True)) for i in range(6)]
            + [ev('RB Gate Warden', (46, 9), page(shut, 'trainer_GENTLEMAN', 'down'),
                  page([{'comment': 'Condition: badges >= 1'}] + opened, 'trainer_GENTLEMAN', 'left'))]
            + nickit_market())


# ---- 541: the Grey Saltings, Tessa's road check -----------------------------------------------------------------------
def saltings():
    scene = [IF('$game_variables[102] < 2', [
        MV('RB Tessa (check)', ['turn_down']),
        P('TESSA', 'neutral', 'Badge One already. Faster than I figured.'),
        IF('pf_chose?(:ch1_tide_stone, :deal)',
           [P('TESSA', 'happy', 'Heard you told the Directorate surveyor to pack his clipboard.'),
            N('Tessa', 'Good call. Half the dockhands bought me cider just talking about it.')],
           [P('TESSA', 'deadpan', 'Heard you handed the cave survey straight to the Harbour Office.'),
            N('Tessa', "Neat and lawful. Hope that shiny key's worth the glare you got from the docks.")]),
        P('TESSA', 'neutral', "Weavers' Road hits harder than the Strand—Bug-types in the reeds and worse past the ford."),
        N('Tessa', 'Want a real road check before you march into Briarwick, or are you saving your potions?'),
        CH(["Test me. Let's battle!", 'Not right now.'],
           [[P('TESSA', 'happy', "Alright. Don't blink."),          # the Saltings' own field (Swamp), not the script's Beach
             IF('setBattleRule("canLose"); TrainerBattle.start(:RIVAL_TESSA, "Tessa", 1)',
                [P('TESSA', 'neutral', '...Fine. You can stay on the road.'),
                 N('Tessa', "You don't panic when your lead takes a hit. Keep that habit—you're gonna need it.")],
                [P('TESSA', 'deadpan', 'Lucky for you it was only a road check.'), {'heal': True}]),        # filler
             S('pfm_set(:ch1_tessa_check_done)')],
            [P('TESSA', 'deadpan', "Suit yourself. I'm heading for Gossamer Wood—something's spooked the moth nests up there.")]],
           cancel=1),
        MV('RB Tessa (check)', ['through_on', 'up', 'up', 'up', 'up', 'up', 'up']),
        {'var': ['STORY_CHAPTER', 2]}])]
    return ([ev('RB Tessa (check)', (33, 105), page([]), page(scene, 'TESSA', 'down', cond=AT(9)),
                page(HIDE, cond={'var': ['STORY_CHAPTER', 2]}))]
            + strips('RB Saltings check', [(x, 108) for x in range(30, 36)], AT(9), scene))


# ---- 145: the Pageant Hall (the old Pageant night is retired; script 1.16 "Replaces Pageant Gate S108 & Mourner") -----
def pageant_hall():
    return [ev('RB Stage manager', (18, 7), page([
        N('Stage manager', "No show tonight, I'm afraid. The company's rehearsing for the Festival season. Come back in the autumn.")],  # filler
        'trainer_GENTLEMAN', 'down'))]


def main():
    SL.patch('109_dovetail.yaml', 110, cabin(), tag=TAG)
    SL.patch('109_dovetail.yaml', 109, deck(), tag=TAG)
    SL.patch('100_ferrows_landing.yaml', 100, ferrow(), tag=TAG)
    SL.patch('101_ferrows_landing_interiors.yaml', 103, station(), tag=TAG)
    SL.patch('521_windfall_row.yaml', 521, windfall(), tag=TAG)
    SL.patch('520_ferrymens_mile.yaml', 520, mile(), tag=TAG)
    SL.patch('527_lacecliff_walk.yaml', 527, lacecliff(), tag=TAG)
    SL.patch('146_saltmere_harbour.yaml', 146, harbour(), tag=TAG)
    SL.patch('528_marram_down.yaml', 528, logs_on(528), tag=TAG)
    SL.patch('149_saltmere_tidal_cave_1f.yaml', 149, cave(), tag=TAG)
    SL.patch('147_saltmere_oldtown.yaml', 147, oldtown(), tag=TAG)
    SL.patch('140_saltmere.yaml', 140, saltmere(), tag=TAG)
    SL.patch('541_grey_saltings.yaml', 541, saltings(), tag=TAG)
    SL.patch('143_saltmere_rooms.yaml', 145, pageant_hall(), tag=TAG)
    print('story_reboot_ch1: Chapter 1 laid on 14 maps')


if __name__ == '__main__':
    main()
