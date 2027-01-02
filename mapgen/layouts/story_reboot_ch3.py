"""Story reboot, Chapter 3 "Whiteout & Saltwater": Gemini's story/52_REBOOT_SCRIPT_CH3.md on the maps (Claude, 2026-12-16).

Every event here is named "RB ..." and only exists on a save with S195 REBOOT_ACT1 on (plugins/Prismfall Core/
053_StoryReboot.rb). The old Chapter 4 events it replaces (CH4_STEP / V124) are in Prismfall::Reboot::RETIRED.

Steps (V152 RB_CH3_STEP, the script's numbers; Chapter 3 opens at Briarwick's north gate, V102 STORY_CHAPTER 3):
  0 Frostwick (570): the hailstorm, Mila pulls you into the waystation (569); Mila and her grandmother  -> 1
  1 Rimewood Path (578) at dawn: the trapped herd, a wild double beside Mila (RIVAL_MILA 1)             -> 2
  2 Ebbmouth (160): Marisol settles the pier dispute; the Tidelock opens                               -> 3
  3 Gym 3 (174, built): the badge (053's badge hook): -> 4 and V102 STORY_CHAPTER 4; the towpath east opens
Side content: #14 the sled-pack (569 bench, three Snom on 570), #15 the cliff nest (561, the Kilowattrel; the Wattrel is
promised and comes with Badge 3), #17 Maren's scout (564), #16 the harbour cable (160, Lanturn + Electrode; the specialty
clerk opens), #4 the poaching ring part 1 (167, a double; the rescued Velmoran Goldeen), #1 the open-mat dojo coach (160),
and #9's payoff, the Saltmere-Ebbmouth Coastal Packet (146 <-> 160, sails with Badge 3 once the salt-pans are clear).

Lines are the script's; lines it doesn't have are marked `# filler` for Gemini to rewrite.

    python3 -I layouts/story_reboot_ch3.py && python3 -I build.py 146 160 167 561 564 569 570 578 --no-preview
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL
from story_reboot_ch1 import P, N, S, IF, CH, MV, SE, HIDE, BACK, page, ev, strips, NAMES
from story_reboot_ch13 import BUBBLE, TURN, WALK, extra      # the stage business
from story_reboot_ch2 import clone

TAG = 'reboot_ch3'
STEP = 'RB_CH3_STEP'
NAMES.update({'MILA': 'Mila', 'MARISOL': 'Marisol', 'REID': 'Reid'})


# For whoever draws this map: who stands where, what they walk over, and the squares that start the scene. Nobody may be able to get from `start` to
# `goal` without stepping on one of those. story_zzz_sightings.py --squares reads this table.
QUAY = {'map': 160, 'reid': (24, 34), 'mila': (23, 34), 'trigger': [(25, y) for y in (37, 38, 39, 40, 41, 42, 44)],          # the west side of the pier
        'walked': [(x, y) for x in (23, 24) for y in range(29, 38)] + [(24, 38)], 'start': [(28, 41)], 'goal': (46, 14)}


def SETV(n): return {'var': [STEP, n]}
def AT(n): return {'var': [STEP, n]}            # page condition: RB_CH3_STEP >= n
CH3 = {'var': ['STORY_CHAPTER', 3]}
GRAN = "Mila's Grandmother"


def cond_badges(e, old_cond, n):
    """a clone's opening page: the old condition swapped for "Condition: badges >= n" (a page comment)"""
    for p in e['pages']:
        if p.get('cond') == old_cond:
            p.pop('cond')
            p['commands'] = [{'comment': 'Condition: badges >= %d' % n}] + list(p.get('commands') or [])
    return e


# ---- 570 / 569: Frostwick and the storm waystation -----------------------------------------------------------------
def frostwick():
    hail = [IF('$game_variables[152] == 0', [
        SE('Weather/Hail'),
        P('MILA', 'angry', 'Hey! Idiot on the pass! Get inside before your ears snap off!', 'exclaim', 'RB Mila (lantern)'),
        MV('RB Mila (lantern)', ['right']),
        {'tone': [-255, -255, -255, 0, 16]}, {'wait': 16}, SE('Door enter'),
        {'transfer': {'map': 569, 'x': 10, 'y': 13, 'dir': 'up'}}])]
    snom = [SE('Cries/SNOM'), MV('self', ['through_on', {'jump': [0, 0]}, 'left', 'left', {'opacity': 0}]),
            S('pfm_add(:sq14_snom_home)'), {'selfswitch': ['A', True]}]
    wild = [CH(['Battle the stray.', 'Let it be.'],
               [[N('Snom', 'Snom-snom!'), S('WildBattle.start(:SNOM, 30)')], []], cancel=1)]  # Gemini, CH2_4_FILLER_LINES.md
    started = {'comment': 'Condition: map_flag(:sq14_started)'}
    return ([ev('RB Hail on the pass', (2, 2), page([]), page(hail, cond=CH3, trigger='autorun'), page(HIDE, cond=AT(1))),
             # under the east gate's arch, just in from the pass (the player comes in at x 59, y 23-26): on screen when she
             # shouts, clear of the portrait box (bottom left)
             ev('RB Mila (lantern)', (56, 25), page([], 'MILA', 'right', cond=CH3, step=True), page(HIDE, cond=AT(1)))]
            + [ev('RB Stray Snom %d' % (i + 1), at,
                  page([]), page([started] + (snom[:1] + wild + snom[1:] if i == 2 else snom), 'Followers/SNOM', 'down', step=True),
                  page(HIDE, cond={'self': 'A'}))
               for i, at in enumerate([(19, 35), (34, 25), (46, 29)])])


def waystation():
    # the real room: you've come in at the bottom, Mila is in front of you, her gran is at the table and the bunks are along the west wall
    MIL, GRAN_EV = 'RB Mila (waystation)', "Mila's Grandmother"
    night = [{'tone': [0, 0, 0, 0, 16]}, {'wait': 16}, SE('Anim/Wind1'), MV(MIL, ['turn_down', {'jump': [0, 0]}]),
             P('MILA', 'happy', 'Ha! Caught another live one, Gran! Circuit badge clip and everything—still walking upright!'),
             N(GRAN, 'Sit down by the stove before you melt onto my floor, child. Here—drink while it\'s hot.'),
             MV(MIL, ['through_on', 'right 2', 'up', 'turn_left']), *WALK(10, 10, 'up', first='x'), TURN(GRAN_EV, 'face_player'), SE('GUI storage put down'), {'wait': 8}, TURN('player', 'right'),
             P('MILA', 'neutral', "I'm Mila. Gran and I keep the Hoar Road waystation open whenever the sky loses its mind."),
             N('Mila', "Which shouldn't happen in spring! Ice like this belongs on Whalebone Road, not Spinners' Rise."),
             N(GRAN, "Third freak squall since the thaw started. And Crownhaven cut our salt-cart budget last autumn anyway."),
             MV(MIL, ['turn_up', {'jump': [0, 0]}]),
             P('MILA', 'angry', '"Low traffic volume," their letter said! Easy to say from a heated glass tower!'),
             {'wait': 6}, TURN(MIL, 'face_player'),
             P('MILA', 'neutral', "Sorry—didn't mean to shout your boots dry. What's your name, traveller?"),
             P('MILA', 'happy', "\\PN! Good name. Look, Rimewood Path's socked in solid till sunrise—bunk's free tonight."),
             N('Mila', "Rest your team by the fire. Soon as the wind drops at dawn, I've gotta check the ridge trail above town."),
             SE('Anim/Wind1'), TURN(MIL, 'up'), {'wait': 8},
             N('Mila', "Heard a wild herd calling on the ledges before the hail—can't leave 'em boxed in by snowdrifts."),
             TURN(MIL, 'face_player'),
             CH(["I'll come with you at dawn.", 'Are you heading for Ebbmouth too?'],
                [[MV(MIL, [{'jump': [0, 0]}]), P('MILA', 'happy', 'Yeah?! Now you\'re talking! Two trainers clear a ridge drift twice as fast as one!')],
                 [P('MILA', 'neutral', 'Maybe further than Ebbmouth, honestly. Been thinking about it all winter.')]], cancel=0),
             {'tone': [-255, -255, -255, 0, 30]}, {'wait': 40},
             SE('Heal'), {'heal': True}, S('$game_player.moveto(5, 9)'), TURN('player', 'right'),               # up, and out of the bunk
             SETV(1), {'selfswitch': ['A', True]},
             {'tone': [0, 0, 0, 0, 30]}, {'wait': 20}]
    bench = [IF('pfm?(:sq14_sled_pack_done)',
                [N(GRAN, "Every last sled-pup is back by the hearth, snoring like a bellows. Bless you, \\PN.")],  # Gemini, CH2_4_FILLER_LINES.md
                [IF('pfm_count(:sq14_snom_home) >= 3',
                    [N(GRAN, 'Every last icy lump back by the stove! Bless you, \\PN.'),
                     N(GRAN, "Take this Never-Melt Ice—and tell our sled-riders down the line you're a friend of Frostwick."),
                     S('pbReceiveItem(:NEVERMELTICE)'),
                     N(GRAN, "Folks up here don't forget who digs them out of a drift."),
                     S('pfm_set(:sq14_sled_pack_done)')],
                    [N(GRAN, 'Three of our little Snom wandered off chasing warm pine-ash during last night\'s blow.'),
                     N(GRAN, "They'll be curled under the eaves out in Frostwick—check the woodpiles if you've got a minute."),
                     S('pfm_set(:sq14_started)'), S('$game_map.need_refresh = true')])])]
    return [ev('RB Waystation night', (2, 0), page([]), page(night, cond=CH3, trigger='autorun'),
               page(HIDE, cond={'self': 'A'})),
            ev('RB Mila (waystation)', (10, 11), page([], 'MILA', 'down', cond=CH3), page(HIDE, cond=AT(1))),
            ev('RB Sled-Pack Bench', (8, 8), page([]), page(bench, cond=AT(1)))]


# ---- 578: Rimewood Path at dawn -----------------------------------------------------------------------------------
def ridge():
    herd = [IF('$game_variables[152] == 1', [
        P('MILA', 'neutral', 'There they are! Poor things got hemmed in when the drift slid last night!'),
        N('Mila', 'Careful—two big bruisers on the outer rim are panicking and charging anything that moves!'),
        P('MILA', 'happy', 'Stand beside me, \\PN! We clear the ridge together and open a lane down into the valley!'),
        SE('Cries/SNOVER'),
        IF('Prismfall::Reboot.partner_wild_pair([:RIVAL_MILA, "Mila", 1], [[:SNOVER, 30, 0], [:BEARTIC, 32, 0]], :SILKWOOD)',
           [MV('RB Ridge Snover', [{'opacity': 0}], wait=False), MV('RB Ridge Beartic', [{'opacity': 0}]),
            SE('Cries/DEERLING'),
            P('MILA', 'happy', 'We did it! Every last one off the ridge!'),
            N('Mila', "Look at that—didn't even lose a single boot in the slush. You fight clean, \\PN!"),
            P('MILA', 'neutral', "Gran's told me for two years that writing polite letters to Crownhaven changes nothing."),
            N('Mila', 'Nobody in the capital even looks at a map north of Briarwick unless someone forces them to.'),
            P('MILA', 'happy', "So I'm coming with you. Not tagging along—registering for the Festival circuit myself!"),
            N('Mila', "Put Frostwick's storm waystation on Crownhaven's stage, and they'll remember outer towns exist!"),
            P('MILA', 'neutral', "Let me pack my sled-bag and kiss Gran goodbye—I'll catch up to you down in Ebbmouth!"),
            MV('RB Mila (ridge)', ['through_on', 'down', 'down', {'opacity': 0}]),
            SETV(2)],
           [P('MILA', 'angry', "Tch—they're still cornered! Shake it off, \\PN, we're going right back in!"), {'heal': True}])])]  # Gemini, CH2_4_FILLER_LINES.md
    return [ev('RB Dawn ridge', (3, 86), page([]), page(herd, cond=AT(1), trigger='autorun'), page(HIDE, cond=AT(2))),
            # the player comes up from Frostwick at x 40-43, y 87: Mila beside them, the herd in view up the path
            # (the lamp at (42,84) hid her at (42,83); the herd at y 80 was off the top of the screen)
            ev('RB Mila (ridge)', (42, 86), page(HIDE), page([], 'MILA', 'up', cond=AT(1)), page(HIDE, cond=AT(2))),
            ev('RB Ridge Snover', (39, 83), page(HIDE), page([], 'Followers/SNOVER', 'down', cond=AT(1), step=True),
               page(HIDE, cond=AT(2))),
            ev('RB Ridge Beartic', (44, 83), page(HIDE), page([], 'Followers/BEARTIC', 'down', cond=AT(1), step=True),
               page(HIDE, cond=AT(2)))]


# ---- 561 / 564: Gullcry Cliffs and the caves -----------------------------------------------------------------------
def cliffs():
    watcher = [IF('pfm?(:sq15_cliff_nest_done)',
                  [N('Cliff Watcher', 'Nestlings are stretching their wings in peace again. Watch the loose shale down the path.')],  # Gemini, CH2_4_FILLER_LINES.md
                  [N('Cliff Watcher', "That rogue Kilowattrel's been bullying our cliff nests all morning!"),
                   N('Cliff Watcher', 'Knock some sense into it before those young chicks tumble off the ledge!'),
                   MV('RB Nest Kilowattrel', [{'opacity': 255}, {'jump': [0, 0]}]),
                   SE('Cries/KILOWATTREL'),
                   S('Prismfall::Bosses.wild_battle(:GULLCRY_KILOWATTREL)'),
                   IF('$game_variables[1] == 1',
                      [MV('RB Nest Kilowattrel', ['through_on', {'jump': [0, -2]}, 'up', 'up', {'opacity': 0}]),
                       SE('Cries/WATTREL'),
                       N('Cliff Watcher', 'Well look at that—one of the young ones took a shine to you!'),
                       N('Cliff Watcher', "Take these Protective Pads so loose shale never scrapes bare knuckles—and welcome that Wattrel aboard "
                                          "if you've got room!"),
                       S('pbReceiveItem(:PROTECTIVEPADS)'),
                       CH(['Welcome it aboard.', 'Leave it with its flock.'],
                          [[S('pf_event_gift(:RB_GULLCRY_WATTREL)')], []], cancel=1),
                       S('pfm_set(:sq15_cliff_nest_done)')],
                      [MV('RB Nest Kilowattrel', [{'opacity': 0}]),
                       N('Cliff Watcher', "It's banking round for another dive! Patch your team up and drive it off!"), {'heal': True}])])]  # Gemini, CH2_4_FILLER_LINES.md
    return [ev('RB Cliff Watcher', (38, 48), page(watcher, 'NPC 12', 'up')),
            ev('RB Nest Kilowattrel', (38, 47), page([], 'Followers/KILOWATTREL', 'down', through=True, opacity=0, step=True))]


def caves():
    scout = [IF('pfm?(:sq17_maren_scout_done)',
                [N('Hooded Scout', "You've got Maren's seal now—no more free tours. Keep moving, badge-clip.")],  # Gemini, CH2_4_FILLER_LINES.md
                [N('Hooded Scout', "Wrong tunnel for sightseers, badge-clip. This line runs under Nadir's books, not Crownhaven's."),
                 N('Hooded Scout', "Maren likes knowing who's poking around our salt routes. Show me if you can handle yourself!"),
                 CH(["Let's spar.", "I'll leave you to it."],
                    [[IF('setBattleRule("canLose"); TrainerBattle.start(:BURGLAR, "Corvo")',
                         [N('Hooded Scout', "Hah! Sharp eyes, sharper leads. Maren's gonna want to meet you when you hit Mirefen."),
                          N('Hooded Scout', "Take this Black Sludge—and flash this Smuggler's Pass at Nadir's backroom door, if you ever get that far down."),
                          S('pbReceiveItem(:BLACKSLUDGE)'), S('pbReceiveItem(:SMUGGLERSPASS)'),
                          S('pfm_set(:sq17_maren_scout_done)')],
                         [N('Hooded Scout', "Too green for Nadir's tunnels yet. Come back when your team can hold the dark."), {'heal': True}])],  # Gemini, CH2_4_FILLER_LINES.md
                     [N('Hooded Scout', "Smart. Chalk marks aren't for tourists.")]], cancel=1)])]
    return [ev('RB Hooded Scout', (21, 15), page(scout, 'trainer_BURGLAR', 'down'))]


# ---- 160 / 167: Ebbmouth ---------------------------------------------------------------------------------------------
# Once Marisol has sorted the pier out, Reid comes back down from the Tidelock to find you, with Mila two steps behind him: she said she'd catch you up
# here. It's the first time those two meet. (PF-79, SCRIPTBOOK 4.1; the words are Gemini's.) QUAY, above, has the squares.
REI_Q, MIL_Q = 'RB Reid (Ebbmouth quay)', 'RB Mila (Ebbmouth quay)'


def reid_on_the_quay():
    scene = [IF('$game_variables[152] == 3 && !pfm?(:rb_ch3_reid_quay)', [
        S('pfm_set(:rb_ch3_reid_quay)'), SE('Anim/Knock'),
        MV(REI_Q, [{'opacity': 255}, {'speed': 5}, 'down 4', {'jump': [0, 0]}, {'speed': 3}], wait=False), MV(MIL_Q, ['wait 6', {'opacity': 255}, {'speed': 4}, 'down 3', {'speed': 3}, 'face_player'], wait=False),
        {'wait': 8}, S('pbTurnTowardEvent($game_player, pfm_event("%s"))' % REI_Q), {'wait': 6}, SE('Player bump'), {'waitmove': True}, TURN(REI_Q, 'face_player'),
        P('REID', 'happy', "Ha! Beat you here, \\PN! Already logged my pass for Badge Three!"),
        P('MILA', 'smug', "Careful bragging on wet timber, orange jacket. You nearly slid into the eel baskets."),
        TURN(REI_Q, 'left', wait=False), TURN(MIL_Q, 'right'), BUBBLE(REI_Q), {'wait': 6},
        P('REID', 'blush', "Those pilings were slick! Wait, you're the girl who cleared Rimewood's drift with \\PN?"),
        P('MILA', 'happy', "Mila, Frostwick waystation. And yeah, I'm running the Festival circuit too."),
        MV(REI_Q, [{'jump': [0, 0]}, 'face_player']),
        P('REID', 'happy', "Good, more real competition! Race you both past Marisol and straight to Lumen's grid!"),
        MV(REI_Q, ['through_on', {'speed': 5}, 'up 5', {'opacity': 0}], wait=False), {'wait': 6}, TURN(MIL_Q, 'up'), {'wait': 8}, TURN(MIL_Q, 'face_player'),
        P('MILA', 'deadpan', "Try tying both boots first, orange jacket. See you at Tidelock Pool, \\PN!"),
        MV(MIL_Q, ['through_on', {'speed': 4}, 'up 5', {'opacity': 0}]),
        S('$game_map.need_refresh = true'),
    ])]
    t = strips('RB Ebbmouth pier end', QUAY['trigger'], AT(3), scene)
    for e in t: e['pages'].append(page([], cond=AT(4), through=True))
    return [extra(n[3:], at, who, 'down', AT(3), AT(4), cond='!map_flag(:rb_ch3_reid_quay)') for n, at, who in ((REI_Q, QUAY['reid'], 'REID'), (MIL_Q, QUAY['mila'], 'MILA'))] + t


def ebbmouth():
    dispute = [IF('$game_variables[152] == 2', [
        N('Ebbmouth Skipper', 'Three weeks of drifting sea-ice clogging our Lapras lanes, and now Isenmar wants harbour tolls raised?!'),
        N('Northern Factor', "Those manifests came straight off Captain Astrid's desk in Rimeholt!"),
        N('Northern Factor', 'Northern shelves are cracking early—Astrid\'s ships burn double oil just keeping lanes open!'),
        P('MARISOL', 'angry', "Enough shouting over wet ledger paper! You're both screaming at the wrong pier!"),
        P('MARISOL', 'neutral', "Captain Astrid's no pirate. If she's doubling Lake Rime patrols, there's a reason."),
        N('Marisol', 'Deep currents are running hot from the south—same rogue swell Saltmere logged last week!'),
        N('Marisol', 'Look at the tide-marks on my pilings!'),
        S('pfm_face("RB Marisol (pier)", :player) rescue nil'),
        P('MARISOL', 'happy', 'Ah—a challenger with two shiny badges and dry boots. Don\'t stay dry long in Ebbmouth.'),
        N('Marisol', 'Marisol. Warden of Tidelock Gym—and apparently part-time harbour referee this week.'),
        P('MARISOL', 'neutral', "Tell Astrid's clerk I'll sign the toll waiver myself once the cable-crews clear the quay."),
        N('Northern Factor', "Fair enough, Warden. I'll send word north to Rimeholt tonight."),
        MV('RB Ebbmouth Skipper', ['through_on', 'left', 'left', 'left', {'opacity': 0}], wait=False),
        MV('RB Northern Factor', ['through_on', 'down', 'down', 'down', {'opacity': 0}]),
        P('MARISOL', 'happy', 'Come find me inside Tidelock Pool when you\'ve got your sea-legs, \\PN.'),
        N('Marisol', 'Beat my waves, and Badge Three opens the Coastal Packet—and the Lock Road straight to Lumen!'),
        MV('RB Marisol (pier)', ['through_on', 'up', 'up', {'opacity': 0}]),
        SETV(3)])]
    near = [(29, 40), (30, 41), (28, 42), (26, 41), (28, 41)]
    shut = [N('Lock-keeper', "Tidelock's latched while Warden Marisol's down on the quay settling a pier-toll row."), BACK]  # Gemini, CH2_4_FILLER_LINES.md (Marisol for "Brine")
    cable = [IF('pfm?(:sq16_harbor_cable_done)',
                [N('Wharf Mechanic', "Breaker's holding steady! Hit my cousin's stall down the quay—tell her I owe you one.")],  # Gemini, CH2_4_FILLER_LINES.md
                [N('Wharf Mechanic', "Power line snapped into the slipway! Don't throw Balls—the surge'll fry any lock right off 'em!"),
                 N('Wharf Mechanic', "Just knock the static out of 'em so I can throw the breaker!"),
                 SE('Cries/LANTURN'),
                 IF('Prismfall::Reboot.wild_pair([[:LANTURN, 33, 0], [:ELECTRODE, 33, 0]], :WATER_SURFACE)',
                    [N('Wharf Mechanic', 'Breaker\'s down! Lifesaver, kid—half the port was about to go dark!'),
                     N('Wharf Mechanic', 'Take this Volt Switch TM!'),
                     S('pbReceiveItem(:TM43)'),
                     N('Wharf Mechanic', "My cousin's Specialty Ball & Water Stone stall on the quay is officially open for you too!"),
                     S('pfm_set(:sq16_harbor_cable_done)'), S('$game_map.need_refresh = true')],
                    [N('Wharf Mechanic', "Cable's still arcing wild! Catch your breath and jump back in!"), {'heal': True}])])]  # Gemini, CH2_4_FILLER_LINES.md
    clerk = [N('Specialty Clerk', "My cousin said you saved the whole slipway. Specialty Balls and Water Stones—best stock on the quay!"),  # Gemini, CH2_4_FILLER_LINES.md
             S('pbPokemonMart([:NETBALL, :DIVEBALL, :LUREBALL, :WATERSTONE])')]
    coach = [N('Open-Mat Coach', "Welcome to Velmora's Open-Mat Dojo Circuit!"),
             N('Open-Mat Coach', 'Every room inside lets you drill clean EVs for free—no fees, no appointments.'),
             N('Open-Mat Coach', "Our Catch-Up Mentor also keeps fresh recruits battle-ready up to each Act's cap!"),
             N('Open-Mat Coach', 'Step onto any mat whenever your squad needs sharpening!'),
             S('pfm_set(:sq01_dojo_circuit_open)')]
    f = '160_ebbmouth.yaml'
    c7 = {'var': ['CH4_STEP', 7]}                   # the old towpath opened after the old Gym 3; now Badge 3 opens it
    towpath = [cond_badges(clone(f, 160, n, c7, c7), c7, 3) for n in ('Towpath gate 1', 'Towpath gate 2', 'Towpath Gatekeeper')]
    return ([ev('RB Marisol (pier)', (30, 40), page(HIDE), page(dispute, 'MARISOL', 'down', cond=AT(2)), page(HIDE, cond=AT(3))),
             ev('RB Ebbmouth Skipper', (28, 40), page(HIDE), page(dispute, 'NPC 20', 'right', cond=AT(2)), page(HIDE, cond=AT(3))),
             ev('RB Northern Factor', (29, 41), page(HIDE), page(dispute, 'NPC 09', 'up', cond=AT(2)), page(HIDE, cond=AT(3)))]
            + [ev('RB Pier dispute %d' % (i + 1), t, page([], through=True), page(dispute, cond=AT(2), trigger='touch', through=True),
                  page([], cond=AT(3), through=True)) for i, t in enumerate(near) if t != (29, 41)]
            + [ev('RB Tidelock (shut)', (46, 14), page(shut, trigger='touch', through=True), page([], cond=AT(3), through=True)),
               # the script's (41,46) is inside the wall on the built map: the south-east quay's slipway instead
               ev('RB Wharf Mechanic', (51, 46), page(cable, 'NPC 22', 'down')),
               ev('RB Specialty Clerk', (56, 48), page([]), page([{'comment': 'Condition: map_flag(:sq16_harbor_cable_done)'}] + clerk,
                                                                   'NPC 14', 'left')),
               ev('RB Open-Mat Coach', (32, 17), page(coach, 'trainer_BLACKBELT', 'down'))]
            + towpath + packet(160) + reid_on_the_quay())


def mill_quay():
    tank = [IF('pfm?(:sq04_poaching_pt1_done)',
               [N('Harbour Watch', "That rescued Goldeen's already stuck to you like barnacles to a pier. Keep it safe out there.")],  # Gemini, CH2_4_FILLER_LINES.md
               [N('Dock Tough 1', 'Boss Vex wants three coastal variants on the Lumen barge before moonrise—shut that lid!'),
                N('Dock Tough 2', "Hey! Who's nosing behind the barrels?! Shut 'em up!"),
                IF('setBattleRule("canLose"); setBattleRule($player.able_pokemon_count >= 2 ? "2v2" : "1v2"); '
                   'TrainerBattle.start(:SAILOR, "Corran", :BIKER, "Dace")',          # two trainers: a double (1v2 alone)
                   [N('Dock Tough 1', 'Tch—Vex is gonna skin us! Drop the tank and row!'),
                    MV('RB Dock Tough 1', ['through_on', 'right', 'right', 'right', {'opacity': 0}], wait=False),
                    MV('RB Dock Tough 2', ['through_on', 'right', 'right', 'right', {'opacity': 0}]),
                    SE('Cries/GOLDEEN'),
                    N('Harbour Watch', 'Busted a smuggling run single-handed? Give that rescued Velmoran Goldeen a real home!'),
                    S('pf_event_gift(:RB_POACHED_GOLDEEN)'),
                    S('pfm_set(:sq04_poaching_pt1_done)'), S('$game_map.need_refresh = true')],
                   [N('Dock Tough 2', "Ha! Go tattle to the Harbour Watch, kid—we'll be halfway to Lumen!"), {'heal': True}])])]  # Gemini, CH2_4_FILLER_LINES.md
    # the tank (25,25) is a walkable tile: stepping onto it, or talking to either tough, starts the scene
    gone = page([{'comment': 'Condition: map_flag(:sq04_poaching_pt1_done)'}])
    return [ev("RB Poachers' tank", (25, 25), page(tank, trigger='touch', through=True), dict(gone, through=True)),
            ev('RB Dock Tough 1', (24, 24), page(tank, 'trainer_SAILOR', 'right'), gone),
            ev('RB Dock Tough 2', (26, 24), page(tank, 'trainer_BIKER', 'left'), gone)]


# ---- #9's payoff: the Saltmere-Ebbmouth Coastal Packet (146 <-> 160) ----------------------------------------------------
PACKET = {146: ((48, 9), (160, 53, 37, 'up'), 'Ebbmouth'), 160: ((53, 36), (146, 48, 10, 'up'), 'Saltmere')}


def packet(mid):
    at, (tm, tx, ty, td), where = PACKET[mid]
    sail = [IF('$player.badge_count >= 3',
               [N('Packet Skipper', "Saltmere–Ebbmouth Coastal Packet! Next sailing's straight for %s—coming aboard?" % where),  # Gemini, CH2_4_FILLER_LINES.md
                CH(['Board.', 'Not now.'],
                   [[SE('Door exit'), {'tone': [-255, -255, -255, 0, 16]}, {'wait': 16},
                     {'transfer': {'map': tm, 'x': tx, 'y': ty, 'dir': td}}, {'tone': [0, 0, 0, 0, 16]}], []], cancel=1)],
               [N('Packet Skipper', "Salt-pans are clear and my boilers are hot, kid—but I only ship Badge Three trainers across the bay.")])]  # Gemini, CH2_4_FILLER_LINES.md
    return [ev('RB Packet Skipper', at, page([]),
               page([{'comment': 'Condition: map_flag(:sq09_salt_pans_done)'}] + sail, 'trainer_SAILOR', 'down'))]


def main():
    SL.patch('570_frostwick.yaml', 570, frostwick(), tag=TAG)
    SL.patch('569_frostwick_waystation.yaml', 569, waystation(), tag=TAG)
    SL.patch('578_rimewood_path.yaml', 578, ridge(), tag=TAG)
    SL.patch('561_route6.yaml', 561, cliffs(), tag=TAG)
    SL.patch('564_gullcry_caves.yaml', 564, caves(), tag=TAG)
    SL.patch('160_ebbmouth.yaml', 160, ebbmouth(), tag=TAG)
    SL.patch('167_ebbmouth_mill_quay.yaml', 167, mill_quay(), tag=TAG)
    SL.patch('146_saltmere_harbour.yaml', 146, packet(146), tag=TAG)
    print('story_reboot_ch3: Chapter 3 laid on 8 maps')


if __name__ == '__main__':
    main()
