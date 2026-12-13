#!/usr/bin/env python3
"""story_ch10: Chapter 10 "The Seat That Blooms" (story/28_SCRIPT_CH10.md) on the built Verdance maps (Gemini's
layouts/verdance_wards.py 283/284/294, layouts/verdance_gym.py 290-293; the Market Terraces 280 and the Verdance
interiors 281/282 from the wave crafts) and the Ironreach Pokémon Center 261. A STORY LAYER (storylayer.py).

  261 Ironreach PC       "Morning" (CH10_STEP 0, after Interlude II): Nell on the bench, Juno's note; the Mandate
                         scanner arch on the door (from STORY_ACT 3)
  284 Kingsgate Barbican arrival (2 -> 3): the bloom, the gate clerk's pollen cloth, the unrotted leaf; S165, V106 1
  280 Market Terraces    the florist and the Rootward boy; the royal herald (10, S126); the inbound warps to 283 / 284
                         / 296 Gemini's batch note asked for
  281 Verdance PC        the scanner arch; the Wardens' Circular (post one); the Gazette (10+); sleep (11): the night
  283 Glasshouse Ward    the Thornguard at the Heartgarden way; the gym's doors shut until the Plate (8); "on leaving
                         the gym" (9) -> the Heartgarden
  294 The Heartgarden    "Three Claimants" (3 -> 4: the testament, the ring, Tamsin and the Greenward, "You Knew" on
                         :ch2_tamsin == :keep_secret), "She's Listening" (4 -> 5, the long speech if the PC saw Ama's eyes move in Ch7), "Little
                         Gardener" (9 -> 10, :ch10_succession_stance), "Dear Uncle Rowan" (11 -> 12, STORY_CHAPTER 11)
  290 / 293 Gym 9        the guide's lines; Juno's J3 with the script's words (Prismfall.gym_battle(pfm_gym(:LEADER_JUNO)):
                         GYMS rival_battle 3 = LEADER_JUNO 30 + the starter slot; field stage 1 + min(V345, 4)), the
                         Meadow Badge, TM53, CH10_STEP 9

Not built, so not here (TODO_QUOTA / REFINE_QUEUE): 692 / 688 / 680 / 690 (0 -> 2: the Lift Road branch, Calla /
Wick / the refugees, Kestrel's envelope), 699 / 698 / 684 / 685, 681, 693, 708 the Bride Grove (5 -> 8: the Veil, the
Ogre, the Loyal Three and :ch10_ogre, the Plate accepts Juno: S127, S125, V106 2, S165 off; Valen and Tamsin at the
stairhead), 682 the Royal Chase (10 -> 11: the Queen's garden; "The Royal We"). `pfm_cutscene(:CH10_BRIDE_GROVE)`
belongs to 708 and is not called here. Gemini's 294 "South to Bride Grove" guard stays as the stairhead until 708.

Run after verdance_wards.py / verdance_gym.py / wave10_towns_craft.py 280 / wave16_final12_craft.py / ironreach_town.py:
    python3 -I layouts/story_ch10.py && python3 -I build.py 261 280 281 283 284 290 293 294 --no-preview"""
import copy, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from story_early import P, N, S, IF, CH, MV, SW, page, ev
import story_early as SE
import storylayer as SL
from story_ch9 import V as V9, at, show, to, walk_on, choice_is, by_choice, cam, HOME, act, spec_events, gem_page

TAG = 'ch10'
STEP = 'CH10_STEP'
SE.NAMES.update({'VALEN': 'Valen', 'MAELIS': 'Maelis', 'TAMSIN': 'Tamsin', 'CORVIN': 'Corvin', 'CELESTINE': 'Celestine'})
THORN = 'trainer_THORNGUARD'


def V(n, **kw): return dict({'var': [STEP, n]}, **kw)
def guard(text, se='Door slide'):
    return [S('pbSEPlay("%s", 70, 60)' % se), MV('player', ['dir_fix_on', 'backward', 'dir_fix_off']), text]


# ============================================================================================ the scanner arch
ARCH = [S('pbSEPlay("Mining ping", 60, 130)\npbWait(0.12)\npbSEPlay("Mining ping", 60, 110)'),   # a soft two-note chime
        IF('!pfm?(:pc_arch)', [
            IF(choice_is('pro_fellowship', 'accept'),
               ["◆ FELLOWSHIP PRIORITY GUEST ◆ Welcome back, \\PN. Meridian is glad you're safe."],
               ["◆ PRIORITY GUEST ◆ Welcome back, \\PN. Meridian is glad you're safe."]),
            N('Nurse', "They put them in every Center last week. Under the Mandate."),
            N('Nurse', "It's very polite. It says hello to everyone by name."),
            N('Nurse', "It says hello to me by name."),
            '\\pfe[dots]Nurse: I\'ve never told it my name.',
            S('pfm_set(:pc_arch)')])]


def arch_events(cells):
    return [at(ev('Mandate scanner arch %d' % i, page([], through=True),
                  page(ARCH, cond={'var': ['STORY_ACT', 3]}, trigger='touch', through=True)), x, y)
            for i, (x, y) in enumerate(cells, 1)]


# ============================================================================================ 261 "Morning"
MORNING = [
    S('pfm_fade_out(0)'),
    MV('player', to(5, 13, 'turn_down')),                                            # waking on the guest bench
    S('pfm_fade_in(30)'), {'wait': 20},                                              # morning; the Center is quiet
    S('pfm_face("Nell (morning)", :player)'),
    N('Nell', "You're awake."),
    N('Nell', "Mum said not to wake you. I didn't. I just waited very loudly."),
    N('Nell', "The lady with the flowers. Juno."),
    N('Nell', "She went up with the Sovereign's people in the night. In the Sovereign's own cage."),
    N('Nell', "She didn't want to go and she didn't want to stay."),
    N('Nell', "She left you this."),
    MV('Nell (morning)', ['turn_up', {'jump': [0, 0]}]), S('pbSEPlay("GUI storage pick up", 70, 110)'),
    '"\\PN — They\'re taking me to Verdance. The Sovereign says I have to be there when they open his letter. I don\'t know what letter. I don\'t know anything any more. Come the long way if you want. I\'d understand. I\'d come the long way. — J."',
    act('Nell (morning)', 'hop'),                                                    # holding up her chalk
    N('Nell', "She saved me."),
    N('Nell', "The roots came up and she had her arms round me and I couldn't see anything but flowers."),
    N('Nell', "Tell her I've got the neatest S in Ironreach and she can have it."),
    MV('Nell (morning)', ['turn_up']),
    S('pfm_quest(:eighteen_roads, "Eighteen Roads", "Go to Verdance. Up the Root Road: the Tailings, the Rootdeep\'s Lift Road, then the Crown Road west.")'),
    {'selfswitch': ['A', True]}]


def events_261():
    return [at(ev('Morning', page([]), page(MORNING, cond=V9(12), trigger='autorun'), page([], cond={'self': 'A'}),
                  page([], cond=V(1))), 1, 0),
            at(ev('Nell (morning)', page([], through=True),
                  page([N('Nell', "Tell her I've got the neatest S in Ironreach and she can have it.")], 'NPC 06', 'up', cond=V9(12)),
                  page([], cond=V(1), through=True)), 5, 14)] + arch_events([(x, 16) for x in range(10, 15)])


# ============================================================================================ 284 arrival (2 -> 3)
ARRIVAL = [
    S('pfm_fade_out(0)'),
    MV('player', to(19, 20, 'turn_up')),
    S('pfm_fade_in(24)'),
    S('pbSEPlay("Sweet Scent", 70, 80)\npfm_tone(34, 26, -18, 0, 40)'),             # the air gold with pollen, drifting like snow
    cam('up', 7, 4), {'wait': 50}, HOME,                                             # terraces of white stone under roses and vines
    MV('Gate Clerk', ['through_on', 'right', 'right', 'down', 'down', 'down', 'down', 'through_off', 'turn_down']),
    S('pbSEPlay("GUI storage pick up", 60, 110)'),                                  # a cloth mask, without being asked
    N('Gate Clerk', "Pollen. Wear it. It's not poison. It just won't stop."),
    N('Gate Clerk', "Since the Warden went, the Meadow Plate's had nobody to hold it in."),
    N('Gate Clerk', "It's... spilling. Three days, the whole city."),
    N('Gate Clerk', "The bakers can't keep the bread from sprouting."),
    MV('Gate Clerk', ['through_on', 'up', 'up', 'up', 'up', 'left', 'left', 'through_off', 'turn_down'], wait=False),
    S('pfm_face(:player, "Woman with a Trowel")'),
    S('3.times { pbSEPlay("Mining pick", 45, 140); pbWait(0.35) }'),               # scraping at the bloom on the cobbles
    "Under the flowers the soil is grey and dry. The dead leaf she lifts out of it isn't rotten. It's exactly as it fell.",
    N('Woman with a Trowel', "Nothing rots in Verdance. My nan used to say it like it was a blessing."),
    SW('THORNGUARD_HEARTGARDEN'), {'var': ['VERDANCE_BLOOM', 1]}, {'var': [STEP, 3]},
    S('pfm_quest(:eighteen_roads, "Eighteen Roads", "The Sovereign is in the Heartgarden. Go up through the Market Terraces.")')]


def events_284():
    return [at(ev('Kingsgate Arrival', page([]), page(ARRIVAL, cond=V(2), trigger='autorun'), page([], cond=V(3))), 0, 0)]


# ============================================================================================ 280 the Market Terraces
HERALD = [   # "The next morning" (10): S126
    MV('Royal Herald', show(THORN, 2) + [{'script': 'moveto($game_player.x, $game_player.y - 2)'}, 'turn_down']),
    S('pbSEPlay("Anim/HealBell", 60, 120)'), S('pfm_face(:player, "Royal Herald")'), {'wait': 16},   # a scroll with a lot of ribbon
    N('Royal Herald', "Her Majesty Queen Maelis Thorne, in these troubled times, of Her great love for Her people, throws open to them the Royal Chase, Her Majesty's own hunting reserve, for their recreation and the catching of game."),
    N('Royal Herald', "God save the Queen."),
    N('Florist', "That's for the papers. It's still a lovely park."),
    SW('CH10_ROYAL_CHASE_OPEN'),
    MV('Royal Herald', ['through_on', 'up', 'up', 'up', {'opacity': 0}]),
    {'selfswitch': ['A', True]}]
ROOTWARD_BOY = [N('Rootward Boy', "Mum says the old Warden was a bad man."),
                N('Rootward Boy', "Gran says he watered our street's trees every year for nothing."),
                N('Rootward Boy', "Mum says that's what bad men do, to make you like them."),
                N('Rootward Boy', "Gran says Mum's never watered anything.")]
FLORIST = [N('Florist', "I'm the only florist in Velmora going out of business because of flowers.")]


def warp(name, x, y, to_map, tx, ty, d):
    return {'type': 'warp', 'name': name, 'at': [x, y], 'to': {'map': to_map, 'x': tx, 'y': ty, 'dir': d}, 'se': 'Door exit'}


def events_280():
    return ([at(ev('Royal Herald (scene)', page([]), page(HERALD, cond=V(10), trigger='autorun'), page([], cond={'self': 'A'}),
                   page([], cond=V(11))), 0, 0), walk_on('Royal Herald', 1, 0)] +
            # Gemini's batch note: 283 / 284 / 296 lead back here; these lead there
            [warp('To Glasshouse Ward %d' % y, 99, y, 283, 2, 19, 'right') for y in (66, 67)] +
            [warp('To Kingsgate Barbican %d' % x, x, 87, 284, 19, 8, 'down') for x in range(33, 40)] +
            [warp('To Rootward %d' % y, 4, y, 296, 2, 15, 'right') for y in (74, 75)])


# ============================================================================================ 281 the Verdance PC
CIRCULAR = ["WARDEN CIRCULAR — GALE POST RELAY, WARDENS ONLY. (Somebody has left it on the public board.)",
            "ODESSA: relay test. is this thing on. who's still talking to who after ironreach",
            "DORIAN: *Enter, stage left, seventeen Wardens, not looking at each other.*",
            "ILSA: Corvin, stop composing that. We can all feel you composing it.",
            "CORVIN: I wasn't going to send it.", "CORVIN: I've sent it.", "CORVIN: Disregard.",
            "BASTIAN: Re: Saltmere harvest supper invitation (AF 299). Yes please.",
            "ANJA: Toes."]
GAZETTE = ["GAZETTE: JUNO HALE CONFIRMED: PLATE ACCEPTS 15-YEAR-OLD",
           by_choice('ch10_succession_stance', [('accord', ["GAZETTE: NULL WITNESS BACKS SOVEREIGN"]),
                                                ('kingdoms', ["GAZETTE: NULL WITNESS: GIVE THEM TO THE CROWNS"]),
                                                ('nobody', ["GAZETTE: 'NOBODY', SAYS THE NULL"])])]
SLEEP_281 = [   # "autorun on sleeping at 281 with V131 == 11": the night in the Heartgarden
    S('pfm_fade_out(0)'), MV('player', to(12, 7, 'turn_up')), S('pfm_fade_in(16)'),
    N('Nurse', "You look done in. There's a cot in the back. Go on."),
    S('pfm_fade_out(40)'), {'wait': 20},
    S('pfm_set(:ch10_night)'),
    {'selfswitch': ['A', True]},
    {'transfer': {'map': 294, 'x': 11, 'y': 8, 'dir': 'up'}}]


def events_281():
    return ([at(ev('Sleep (night)', page([]), page(SLEEP_281, cond=V(11), trigger='autorun'), page([], cond={'self': 'A'}),
                   page([], cond=V(12))), 0, 0)] + arch_events([(x, 16) for x in range(11, 14)]))


def pages_281():
    """Gemini's Center has a Wardens' Circular board and an Accord broadcast screen: the script's post one goes on the
    board, the Gazette's headlines (10+) on the screen"""
    return {'Wardens Circular Board': [page(CIRCULAR, cond=V(3))],
            'Accord Broadcast Screen': [page(GAZETTE, cond=V(10))]}


# ============================================================================================ 283 the Glasshouse Ward
TO_HEARTGARDEN = [S('pfm_fade_out(24)'), {'transfer': {'map': 294, 'x': 21, 'y': 8, 'dir': 'right'}}]   # "on leaving the gym"


def events_283():
    return [at(ev('Thornguard (Heartgarden way)', page([], through=True),
                  page([N('Thornguard', "The Heartgarden's closed by order of Her Majesty, Queen Maelis Thorne, pending the succession."),
                        S('pfm_face("Thornguard (Heartgarden way)", :player)'), {'wait': 16},
                        N('Thornguard', "— Oh. You're expected. Go up.")], THORN, 'left', cond=V(3)),
                  page([], cond=V(8), through=True)), 45, 10),
            at(ev('Gym 9 doors (shut)', page(guard("The Heartgarden Gym's glass doors are shut. Nobody has opened them since the Warden went."),
                                             trigger='touch', through=True),
                  page([], cond=V(8), through=True)), 24, 9),
            at(ev('Little Gardener (way up)', page([]), page(TO_HEARTGARDEN, cond=V(9), trigger='autorun'), page([], cond=V(10))), 0, 0)]


# ============================================================================================ 294 "Three Claimants" (3 -> 4)
TESTAMENT = [
    S('pfm_fade_out(0)'),
    MV('player', to(21, 8, 'turn_right')),
    MV('Valen (chapel)', show('VALEN', 2) + to(30, 7)), MV('Juno (chapel)', show('JUNO', 8) + to(30, 8, 'turn_up')),
    MV('Maelis', show('MAELIS', 2) + to(27, 8, 'turn_right')),
    MV('Thornguard 1', show(THORN, 6) + to(25, 8, 'turn_right')), MV('Thornguard 2', show(THORN, 6) + to(26, 8, 'turn_right')),
    MV('Caedmon', show('NPC 21', 4) + to(32, 8, 'turn_left')), MV('Meridian Delegate', show('trainer_MERIDIAN_AGENT_F', 4) + to(33, 8, 'turn_left')),
    MV('Press Clerk', show('NPC 22', 6) + to(22, 7, 'turn_right')),
    S('pfm_tone(30, 22, -16, 0, 0)'),                                                # a jungle of blossom; the air gold
    cam('right', 7, 6),
    S('pfm_fade_in(30)'), {'wait': 20},
    P('MAELIS', 'neutral', "The Meadow Plate lies on Crown soil, Sovereign.", '', 'Maelis'),
    N('Maelis', "It has done since my great-great-grandmother planted this garden."),
    N('Maelis', "A Warden kept it for the Crown. There is no Warden."),
    N('Maelis', "So the Crown will keep it."),
    N('Meridian Delegate', "With respect, Majesty, the Plate is overflowing."),
    N('Meridian Delegate', "Meridian can offer temporary custody, for public safety."),
    N('Meridian Delegate', "Our dampers held the Quiet Ward through worse."),
    N('Meridian Delegate', "We'd ask nothing but the right to keep the city breathing."),
    MV('Caedmon', ['turn_down', 'wait 8', 'turn_left', 'wait 8', 'turn_up', 'wait 8', 'turn_left']),   # smiling at everyone, the Plate too
    N('Prince Caedmon', "Mother, it's a very generous offer."),
    P('MAELIS', 'deadpan', "Caedmon, you've called everything Meridian offers generous since you were twelve.", '', 'Maelis'),
    N('Maelis', "It's how I know what you're for."),
    P('VALEN', 'neutral', "A Warden's testament is law under the Concordance, Majesty.", '', 'Valen (chapel)'),
    N('Valen', "Older than either of us. Rowan Ashby left one."),
    N('Valen', "I'll read it now, in front of everyone, because nobody here trusts anybody to read it privately."),
    S('pbSEPlay("GUI storage pick up", 70, 90)'), {'wait': 16},                    # he breaks the seal: a letter, and a small ring
    P('VALEN', 'neutral', "\"To the Sovereign of the Accord, from the Warden of Verdance. To be opened if.\"", '', 'Valen (chapel)'),
    N('Valen', "\"If you are reading this, I didn't come back from Ironreach, or I came back in irons. Either way, the garden needs a gardener.\""),
    N('Valen', "\"I name as my heir to the seat of Verdance and the keeping of the Meadow Plate my niece, Juno Hale.\""),
    S('pbBGSFade(1.0) rescue nil'), {'wait': 60},                                     # the garden goes very quiet. Even the bees.
    N('Valen', "\"She has been talking to plants since she could talk, and they have been listening. She'll say she isn't ready. She is. She doesn't know it.\""),
    N('Valen', "\"Rowan Ashby, Warden of Verdance, twenty-fourth year.\""),
    P('VALEN', 'sad', "There's a postscript.", '', 'Valen (chapel)'),
    N('Valen', "\"Water Elin at dawn. She likes it before the bees are up.\""),
    act('Juno (chapel)', 'shudder'),                                                 # a stair that isn't there
    P('JUNO', 'crying', "...", 'dots', 'Juno (chapel)'),
    MV('Valen (chapel)', ['through_on', 'down', 'through_off', 'turn_down']),       # down the steps; the ring into her palm
    MV('Juno (chapel)', ['through_on', 'down', 'through_off', 'turn_up']),
    S('pbSEPlay("GUI storage put down", 60, 140)'), {'wait': 20},
    P('VALEN', 'neutral', "His ring. A Warden's ring, cut by the Hearthguild.", '', 'Valen (chapel)'),
    N('Valen', "It'll answer you, or it won't. Mine took a year."),
    P('JUNO', 'sad', "I didn't want this seat. I wanted HIM in it.", '', 'Juno (chapel)'),
    P('VALEN', 'sad', "I know.", '', 'Valen (chapel)'),
    N('Valen', "A Warden is confirmed when the Plate accepts them, Juno."),
    N('Valen', "The Plate is at the bottom of that stair, in the Bride Tree's roots, under that."),
    MV('Valen (chapel)', ['turn_left']), {'wait': 30},                               # at the Veil across the stairhead; then at you
    S('pfm_face("Valen (chapel)", :player)'), {'wait': 20},
    P('VALEN', 'neutral', "And only one person in Verdance can walk through that.", '', 'Valen (chapel)'),
    {'var': [STEP, 4]},
    # Tamsin, up the garden path from the gate at a run, out of breath, a moth-wing shawl and a satchel of thread
    MV('Tamsin', show('TAMSIN', 6) + to(16, 8, 'turn_right') + ['through_on', {'speed': 5}] + ['right'] * 12 + ['through_off', 'turn_right']),
    P('TAMSIN', 'panic', "Sorry — sorry — the Briarwick coach lost a wheel in the briar — sorry.", '', 'Tamsin'),
    N('Tamsin', "Am I late? I'm late."),
    S('pfm_face("Tamsin", "Juno (chapel)")'),
    P('TAMSIN', 'neutral', "Juno. Briarwick stands with Verdance. Whoever sits it.", '', 'Tamsin'),
    N('Tamsin', "That's all. I came to say it in front of people."),
    N('Tamsin', "A thread holds because it's twisted with others. Alone it's just string."),
    P('JUNO', 'sad', "...Thank you.", '', 'Juno (chapel)'),
    S('2.times { pbSEPlay("Mining pick", 30, 170); pbWait(0.2) }'),                 # scribbling at the garden wall
    N('Press Clerk', "\"Small-town Warden backs the niece.\""),
    N('Press Clerk', "Is it a bloc? Are you a bloc? Can I call it the Green Ward?"),
    P('TAMSIN', 'panic', "I— it's not a— we're not—", '', 'Tamsin'),
    N('Press Clerk', "\"The Greenward.\" Lovely. That'll sell."),
    IF(choice_is('ch2_tamsin', 'keep_secret'), [   # "You Knew": three Lowmarsh weavers push to the front
        *[MV('Weaver %d' % i, show('NPC 1%d' % (i + 3), 6) + to(15 + i, 8, 'turn_right') + ['through_on'] + ['right'] * 3 + ['through_off', 'turn_right'], wait=False) for i in (1, 2, 3)],
        {'waitmove': True},
        N('Lowmarsh Weaver', "Briarwick stands with Verdance? Briarwick signed with MERIDIAN."),
        N('Lowmarsh Weaver', "She signed alone. The Glasswood's at our looms because she signed."),
        N('Lowmarsh Weaver', "They took Mara at Lumen. She'd be stood here saying it."),
        N('Lowmarsh Weaver', "So we're saying it. You KNEW, Warden."),
        S('pfm_face("Tamsin", "Weaver 3")'),
        P('TAMSIN', 'sad', "...", 'dots', 'Tamsin'),
        CH(["Step between them.", "Let Tamsin answer."], [
            [P('TAMSIN', 'neutral', "No. No, don't.", '', 'Tamsin'),
             MV('Tamsin', ['through_on', 'left', 'left', 'left', 'left', 'left', 'through_off', 'turn_left'])],   # a hand on your arm; past you
            [MV('player', ['dir_fix_on', 'backward', 'dir_fix_off'])]], cancel=2),     # you step back
        P('TAMSIN', 'sad', "Yes. I knew.", '', 'Tamsin'),
        N('Tamsin', "I signed it alone, in the spring, and I've been sorry every day, and being sorry hasn't moved the glass an inch."),
        N('Tamsin', "I'm not here because I'm good. I'm here because she is."),
        N('Tamsin', "Stand with her too. Then shout at me after."),
        N('Tamsin', "I'll be at the Briarwick coach. It's got three wheels."),
        MV('Weaver 1', ['turn_right', 'wait 10', 'turn_left']), act('Weaver 2', 'nod'),   # one of them nods, once
        *[MV('Weaver %d' % i, ['through_on', 'left', 'left', 'left', 'left', {'opacity': 0}], wait=False) for i in (1, 2, 3)]]),
    S('pfm_fade_out(30)'),                                                           # later: the crowd goes down the hill
    *[MV(n, [{'opacity': 0}], wait=False) for n in ('Valen (chapel)', 'Juno (chapel)', 'Maelis', 'Thornguard 1', 'Thornguard 2',
                                                    'Caedmon', 'Meridian Delegate', 'Press Clerk', 'Tamsin')],
    HOME,
    S('pbBGSPlay($game_map.bgs) rescue nil'),
    S('pfm_fade_in(30)')]

# ---------------------------------------------------------------------------------- "She's Listening" (4 -> 5)
J = 'Juno Hale'
# The long speech used to hang on a cameo's recording (removed 2026-12-06 with the Rejuvenation characters). It hangs on
# the PC's own evidence now: the night in the Quiet Ward when Ama's eyes moved (Ch7, :ch7_ward_night >= 2).
EYES = [P('JUNO', 'sad', "In the Ward? Her eyes MOVED? You saw that?", 'exclaim', J),
        N('Juno', "Then they're in there. They're awake in there."),
        {'wait': 40},                                                                # Juno is very still
        P('JUNO', 'crying', "...Everything? She's heard everything?", 'dots', J),
         MV(J, ['turn_up']), {'wait': 20},                                          # both hands flat on the bark
         N('Juno', "Aunt Elin. It's Juno. I'm fifteen."),
         N('Juno', "I've got a satchel of seeds and a friend who walks into things."),
         N('Juno', "Uncle Rowan's in prison."),
         N('Juno', "He did something terrible and something brave on the same day and I don't know which one he is."),
         P('JUNO', 'sad', "They want me to have your garden. I'm so frightened.", '', J),
         S('pfm_tone(-20, -20, -10, 20, 30)'), {'wait': 40},                         # she talks to the tree a long time; you sit with her
         S('3.times { pbSEPlay("Ring Glass Harmonic", 25, 160); pfm_flash(255, 215, 235, 8, 50); pbWait(0.6) }'),   # petals; they're falling now
         S('pfm_fade_in(30)'), MV(J, ['turn_down'])]
LISTENING = [
    S('pfm_face(:player, "%s")' % J),
    P('JUNO', 'neutral', "You've heard about her. Everyone has. This is her.", '', J),
    N('Juno', "Aunt Elin. AF 288."),
    N('Juno', "She was weeding the Heartgarden and the Bleed came up through the roots like a spring, and she stood up, and she put her arms up, like this, and that's how she stayed."),
    P('JUNO', 'sad', "I was three. They told me she'd gone away.", '', J),
    N('Juno', "I believed them till I was eight, and then he walked me up here at dawn and showed me, and held my hand, and watered her."),
    N('Juno', "Every dawn. Twelve years. He never missed one."),
    N('Juno', "Not even for Ironreach. He must have gone the morning he left."),
    N('Juno', "Sometimes I think she's listening. Isn't that stupid?"),
    IF('(pfm_get(:ch7_ward_night).to_i >= 2)',
       [CH(["Tell her about Ama's eyes.", "Not now."], [EYES, []], cancel=2)],
       [CH(["It isn't stupid.", "..."], [
           [P('JUNO', 'sad', "Dr Mott said they dream. In the Ward.", '', J),
            N('Juno', "He said he'd never said it out loud before. He said it to you."),
            P('JUNO', 'neutral', "So maybe she's dreaming. Maybe it's a nice one.", '', J),
            N('Juno', "I hope I'm in it, a bit.")],
           [P('JUNO', 'neutral', "Yes. That's what I think too, mostly.", '', J)]], cancel=2)]),
    act(J, 'hop'), MV(J, ['turn_down']),                                             # up, wiping her face with a glove (worse)
    P('JUNO', 'neutral', "Right. Right. Down the stairs. Into the horrible black flowers.", '', J),
    N('Juno', "You first, please. I'll be right behind you."),
    P('JUNO', 'sad', "I'll be RIGHT behind you.", '', J),
    {'var': [STEP, 5]}]

# ---------------------------------------------------------------------------------- "Little Gardener" (9 -> 10)
GARDENER = [
    S('pfm_fade_out(0)'),
    MV('player', to(21, 8, 'turn_right')),
    MV('Juno (chapel)', show('JUNO', 6) + to(29, 8, 'turn_right')),
    MV('Maelis', show('MAELIS', 6) + to(26, 8, 'turn_right')),
    MV('Thornguard 1', show(THORN, 6) + to(24, 8, 'turn_right')), MV('Thornguard 2', show(THORN, 6) + to(25, 8, 'turn_right')),
    MV('Caedmon', show('NPC 21', 6) + to(27, 8, 'turn_right')),
    MV('Meridian Delegate', show('trainer_MERIDIAN_AGENT_F', 4) + to(31, 8, 'turn_left')),
    MV('Press Clerk', show('NPC 22', 6) + to(22, 7, 'turn_right')), MV('Press 2', show('NPC 25', 6) + to(23, 7, 'turn_right')),
    cam('right', 6, 6),
    S('pfm_fade_in(30)'), {'wait': 20},                                              # tamed: flowers that know where they're meant to be
    N('Meridian Delegate', "Warden Hale. Congratulations."),
    N('Meridian Delegate', "Meridian's offer stands: a Lattice for Verdance, to draw the excess from the Plate."),
    N('Meridian Delegate', "Verdance would never drown again. Free light for every terrace."),
    {'wait': 20}, MV('Juno (chapel)', ['turn_down', 'wait 20', 'turn_right', 'wait 20', 'turn_down', 'wait 20', 'turn_right']),   # the folder; the delegate; the ring
    P('JUNO', 'neutral', "No, thank you.", '', 'Juno (chapel)'),
    N('Meridian Delegate', "I'm sorry?"),
    P('JUNO', 'neutral', "I've been to Mirefen, where the Lattice runoff makes the marsh glow.", '', 'Juno (chapel)'),
    N('Juno', "I've been to Lumen, where it cracked the Plate."),
    N('Juno', "I've been to Briarwick, where it fed the Glasswood."),
    N('Juno', "I'm fifteen and I've seen three."),
    P('JUNO', 'angry', "Verdance doesn't need a Lattice to stop it drowning.", '', 'Juno (chapel)'),
    N('Juno', "It needed a Warden. It's got one. No, thank you."),
    S('pbSEPlay("GUI storage put down", 60, 80)'),                                  # the delegate closes the folder
    MV('Caedmon', ['turn_right', 'wait 10', 'turn_left', 'wait 10', 'turn_right']),   # Caedmon smiles at all of them, warmly
    MV('Juno (chapel)', ['turn_left']),
    P('JUNO', 'neutral', "And Majesty. Your Thornguard are standing in my garden.", '', 'Juno (chapel)'),
    P('MAELIS', 'neutral', "Our garden, child. The Heartgarden is on Crown soil.", '', 'Maelis'),
    P('JUNO', 'neutral', "Then your soil's in my garden. Please take your men off it.", '', 'Juno (chapel)'),
    N('Juno', "They're standing on the tulips."),
    {'wait': 70},                                                                    # a very long pause; the whole Heartgarden waits
    S('pbSEPlay("Crowd gasp", 40, 140)'),                                           # the Queen laughs, a dry little sound like a seed-pod
    P('MAELIS', 'smug', "Thornguard. Off the tulips.", '', 'Maelis'),
    MV('Thornguard 1', ['through_on', 'left', 'left', 'left', 'left', 'left', 'left', 'left', 'left', {'opacity': 0}], wait=False),
    MV('Thornguard 2', ['through_on', 'wait 8', 'left', 'left', 'left', 'left', 'left', 'left', 'left', 'left', 'left', {'opacity': 0}]),
    P('MAELIS', 'neutral', "Little gardener. We'll see how long you bloom.", '', 'Maelis'),
    MV('Caedmon', ['through_on', 'left', 'turn_right'], wait=False),
    MV('Maelis', ['through_on', {'speed': 2}] + ['left'] * 9 + [{'opacity': 0}], wait=False),   # slowly, on her cane; she doesn't lean on him
    MV('Caedmon', ['through_on', 'wait 4', {'speed': 2}] + ['left'] * 9 + [{'opacity': 0}]),
    {'waitmove': True},
    MV('Press Clerk', ['turn_down']), S('pfm_face("Press Clerk", :player)'), S('pfm_face(:player, "Press Clerk")'),
    N('Press Clerk', "You! You're the one from Ironreach. The one who walked into the glass. You were in the grove with her."),
    N('Press Clerk', "Everyone's asking. The Queen says the Plates are the Crown's. Meridian says they're everybody's, under Meridian. The Accord says they're the Wardens'. Who should own the Plates?"),
    CH(["The Wardens. The Accord.", "The kingdoms. The land they're in.", "Nobody."], [
        [S('pf_choose(:ch10_succession_stance, :accord)'),
         N('Press Clerk', "\"Null Witness Backs Sovereign.\" Good. Solid. Boring. Thank you.")],
        [S('pf_choose(:ch10_succession_stance, :kingdoms)'),
         N('Press Clerk', "\"Null Witness: Give Them to the Crowns.\""),
         N('Press Clerk', "Oh, the Queen'll like that. The Thane'll like that."),
         N('Press Clerk', "The Dominar'll LOVE that.")],
        [S('pf_choose(:ch10_succession_stance, :nobody)'),
         '\\pfe[question]Press Clerk: ...Nobody?',
         N('Press Clerk', "You mean... nobody should HAVE them? Then who keeps them?"),
         {'wait': 40}, S('4.times { pbSEPlay("Mining pick", 25, 170); pbWait(0.25) }'),   # you don't answer; the clerk writes a long time
         N('Press Clerk', "\"Nobody,\" says the null. Well. That's a headline."),
         N('Press Clerk', "I don't know what it means. I don't think I'm supposed to."),
         # at the back of the crowd an old woman in a moth-silk shawl, flowers in her hair, smiling at you
         MV('Old woman in moth-silk', show('NPC 11', 6) + to(17, 8, 'turn_right')),
         MV('player', ['turn_left']), {'wait': 50}, MV('player', ['turn_right']), {'wait': 10},
         MV('Old woman in moth-silk', [{'opacity': 0}]), MV('player', ['turn_left']), {'wait': 20}]], cancel=0),   # when you look again, she's gone
    {'var': [STEP, 10]},
    S('pfm_fade_out(24)'),
    *[MV(n, [{'opacity': 0}], wait=False) for n in ('Juno (chapel)', 'Meridian Delegate', 'Press Clerk', 'Press 2')],
    HOME, S('pfm_fade_in(24)')]

# ---------------------------------------------------------------------------------- "Dear Uncle Rowan" (11 -> 12)
NIGHT = [
    MV('player', [{'opacity': 0}] + to(11, 8, 'turn_up')),
    MV('Juno (night)', show('JUNO', 8) + to(8, 7, 'turn_up')),                       # at the shed bench, in her nightdress and her wreath
    S('pfm_tone(-90, -80, -30, 60, 0)'), {'wait': 10},
    S('pfm_tone(-70, -66, -20, 50, 40)'), {'wait': 30},                              # the flowers closed for the night; a lamp in the shed
    S('pbSEPlay("Mining pick", 25, 180)'), {'wait': 30}, S('pbSEPlay("Mining pick", 25, 180)'), {'wait': 20},   # three words; stop; crossed out
    'Dear Uncle Rowan,',
    'Crossed out: "How could you" — "Are you hurt" — "I took your seat, I\'m sorry" — "I watered her this morning. Before the bees."',
    *[x for _ in range(3) for x in (MV('Juno (night)', ['turn_down', {'jump': [0, 0]}, 'wait 6', 'turn_up']),     # the page, balled up, into the dark
                                    S('pbSEPlay("GUI storage put down", 40, 150)\npbWait(0.4)\npbSEPlay("Ring Glass Harmonic", 20, 170)\npfm_flash(240, 240, 255, 6, 40)'),
                                    {'wait': 24})],                                  # where each lands, a small white flower comes up
    {'wait': 30},
    MV('Juno (night)', ['turn_up']), {'wait': 60},                                   # her head down on the bench beside the lamp
    IF(choice_is('ch10_ogre', 'ogre'), [MV('Ogre (night)', show('Followers/OGERPON', 2) + to(9, 8)), {'wait': 60}]),   # a small masked shape keeps watch
    S('pfm_fade_out(40)'),
    S('pfm_set(:ch10_night, false)'),
    {'var': [STEP, 12]}, {'var': ['STORY_CHAPTER', 11]},
    S('pf_chapter_card(11) if defined?(pf_chapter_card)'),
    S('pfm_quest(:eighteen_roads, "Eighteen Roads", "Earn the tenth badge in Rimeholt, up the Hart Road through the Hoarwood into Isenmar. Juno wants to come.")'),
    MV('player', [{'opacity': 255}]),
    {'selfswitch': ['A', False]},
    {'transfer': {'map': 281, 'x': 3, 'y': 11, 'dir': 'up'}},                         # morning, on the guest bench
    {'heal': 0},
    S('pfm_fade_in(40)')]


VALEN_DUSK_WALK = [
    S('pfm_tone(28, 12, -18, 0, 30)'), {'wait': 18},
    MV('Valen (Dusk Walk)', ['face_player']),
    P('VALEN', 'neutral', "Walk with an old man for five minutes, \\PN? My knees stiffen up after court hours.", '', 'Valen (Dusk Walk)'),
    MV('Valen (Dusk Walk)', ['turn_left', 'wait 16', 'face_player']),
    P('VALEN', 'happy', "Thirty years ago I rode through this exact gate with three badges and a stubborn little Zygarde cell tucked inside my collar.", '', 'Valen (Dusk Walk)'),
    N('Valen', "Maelis told me my boots looked muddy even back then. Some miracles never fade."),
    {'wait': 20},
    MV('Valen (Dusk Walk)', ['turn_left', 'wait 12', 'face_player']),
    P('VALEN', 'sad', "You handled Juno's trial with more grace than half the Wardens I've known in three decades.", '', 'Valen (Dusk Walk)'),
    N('Valen', "Do you know what the hardest part of wearing white robes is, child? Not the treaties. Not the crises."),
    N('Valen', "It's watching the people you love realize you can't put the robe down even for supper."),
    P('VALEN', 'sad', "My own daughter won't sit in the same room with me anymore. Hasn't since she was twenty-one.", '', 'Valen (Dusk Walk)'),
    N('Valen', "I keep telling myself distance keeps her safer than warmth ever would—and every year I believe myself a little less."),
    {'wait': 22},
    P('VALEN', 'neutral', "Next month in Lucent, I have to preside over Rowan Ashby's Tribunal.", '', 'Valen (Dusk Walk)'),
    N('Valen', "Half the Accord wants me to make an example so severe nobody dares touch a Plate again."),
    N('Valen', "Half the lower wards want a martyr. Every adviser in Crownhaven is handing me a different hammer."),
    P('VALEN', 'sad', "You walked through his garden. You watched him throw himself between that blast and his niece.", '', 'Valen (Dusk Walk)'),
    N('Valen', "Tell an exhausted old man honestly, \\PN—what does justice look like to someone who hasn't spent thirty years rationing it?"),
    CH(["Listen to why he broke before you judge how he broke.",
        "He broke the law—but Meridian lit the fuse. Don't punish only the man who tried to stop it.",
        "I don't know if I can judge him—I just don't want Juno to lose everyone."], [
        [S('pf_bond_add(:VALEN, 2)'),
         P('VALEN', 'sad', "...A fair hearing before a sentence. Simple enough to fit in one breath—and somehow the hardest thing in Crownhaven to buy.", '', 'Valen (Dusk Walk)'),
         P('VALEN', 'happy', "Thank you, \\PN. I'm glad you came off that ferry.", '', 'Valen (Dusk Walk)')],
        [S('pf_bond_add(:VALEN, 2)'),
         P('VALEN', 'neutral', "...Sharp eyes. You see the hand behind the curtain better than half my council.", '', 'Valen (Dusk Walk)'),
         N('Valen', "Hold onto that honesty when you reach Lucent. You're going to need it.")],
        [S('pf_bond_add(:VALEN, 1)'),
         P('VALEN', 'sad', "...Neither do I, child. Believe me—neither do I.", '', 'Valen (Dusk Walk)')]], cancel=3),
    {'wait': 24},
    P('VALEN', 'neutral', "Eat a proper supper before you take the Hart Road north. Isenmar's wind doesn't forgive thin coats.", '', 'Valen (Dusk Walk)'),
    N('Valen', "We'll speak again in Lucent, \\PN."),
    MV('Valen (Dusk Walk)', ['through_on', {'speed': 2}, 'left', 'left', 'left', 'up', 'up', {'opacity': 0}]),
    S('pfm_tone(0, 0, 0, 0, 30)\npfm_set(:ch10_valen_dusk_walk, true)'),
    {'selfswitch': ['A', True]}]


def events_294():
    scene = lambda name, cmds, n, x: at(ev(name, page([]), page(cmds, cond=V(n), trigger='autorun'), page([], cond=V(n + 1))), x, 0)
    walk_ons = ['Valen (chapel)', 'Juno (chapel)', 'Maelis', 'Thornguard 1', 'Thornguard 2', 'Caedmon', 'Meridian Delegate',
                'Press Clerk', 'Press 2', 'Tamsin', 'Weaver 1', 'Weaver 2', 'Weaver 3', 'Old woman in moth-silk',
                'Juno (night)', 'Ogre (night)']
    return [scene('Three Claimants', TESTAMENT, 3, 1), scene('Little Gardener', GARDENER, 9, 2),
            # the night: 281's cot sets :ch10_night; a parallel page turns it into this autorun (walking in at 11 by day plays nothing)
            at(ev('Dear Uncle Rowan', page([]),
                  page([IF('pfm?(:ch10_night)', [{'selfswitch': ['A', True]}])], cond=V(11), trigger='parallel'),
                  page(NIGHT, cond=V(11, self='A'), trigger='autorun'),
                  page([], cond=V(12))), 3, 0),
            at(ev('Valen (Dusk Walk)',
                  page([], through=True),
                  page(VALEN_DUSK_WALK, 'VALEN', 'down', cond=V(10)),
                  page([], cond={'self': 'A'}, through=True),
                  page([], cond=V(11), through=True)), 21, 12)] + \
           [walk_on(n, 4 + i, 0) for i, n in enumerate(walk_ons)]


def pages_294(spec_events):
    """Gemini's Juno at the tree: hidden from K4 (S122) until "She's Listening" (4), which plays on her; Gemini's
    own page again once she is Warden (8)"""
    g0 = gem_page(spec_events, J)
    return {J: [page([], cond={'switch': 'CH9_K4_DONE'}, through=True),
                page(LISTENING, 'JUNO', 'up', cond=V(4)),
                page([], cond=V(5), through=True),
                dict(g0, cond=V(8))]}


# ============================================================================================ 290 / 293 Gym 9
GUIDE = [N('Gym Guide', "The Heartgarden Gym. Grass-types on a Flower Garden that grows while you fight."),
         N('Gym Guide', "Fire, Ice, Flying, Poison and Bug go straight through them."),
         N('Gym Guide', "Be honest with yourself about Fire: you'll burn the garden down at full bloom, and that's a strategy."),
         N('Gym Guide', "Every hedge you leave in the beds, the Warden's garden starts one stage taller."),
         N('Gym Guide', "Fewer waterings, harder fight. Your call."),
         N('Gym Guide', "She told me to say \"your call\". She feels very strongly about it being your call.")]
JE = 'Warden Juno Hale'
J3 = [
    IF('pfm?(:ch10_j3_lost)', [P('JUNO', 'happy', "Again! Sorry. That came out bossy. I'm practising being in charge.", '', JE)], [
        IF('$game_variables[345] >= 3', [P('JUNO', 'shocked', "You let it grow? For me?", '', JE),
                                         N('Juno', "...That's either kind or tactical and I'm too nervous to ask which.")]),
        P('JUNO', 'sad', "I didn't want this seat. I wanted him in it.", '', JE),
        P('JUNO', 'neutral', "But the city's drowning in flowers and nobody else is coming, so.", '', JE),
        P('JUNO', 'happy', "Hi. I'm the Warden of Verdance.", '', JE),
        N('Juno', "Please don't go easy on me. I'll cry either way.")]),
    S('setBattleRule("fieldStage", 1 + [$game_variables[345], 4].min)'),
    IF('Prismfall.gym_battle(pfm_gym(:LEADER_JUNO), double: false)', [            # J3: LEADER_JUNO 30 + slot; :FLOWER_GARDEN; cap 47
        P('JUNO', 'crying', "I'm crying. I said I would.", '', JE),
        P('JUNO', 'happy', "...Take it. The Meadow badge is yours.", '', JE),
        S('Prismfall.award_badge(pfm_gym(:LEADER_JUNO))'),
        "You received the MEADOW BADGE!",
        S('9.times { |i| pbSEPlay("Anim/HealBell", 70, 62 + i * 8); pbWait(0.22) }\npfm_tone(30, 40, 10, 0, 20)'),   # nine notes; the light stays, softly
        P('JUNO', 'neutral', "It's singing. Mine never sang.", '', JE),
        N('Juno', "I wrote to Uncle Rowan after Briarwick, about your case doing a chord."),
        N('Juno', "He wrote back: \"That one'll sing in every gym in the realm, Juno, mark me.\""),
        N('Juno', "I didn't know what he meant."),
        P('JUNO', 'sad', "I still don't.", '', JE),
        S('pfm_fade_in(30)'),                                                        # like a pilot light, back to the room's light
        S('pbReceiveItem(:TM53)'),   # [Claude 2026-12-13] TM19 Giga Drain is also two Act I pickups (524, 525)
        P('JUNO', 'neutral', "Energy Ball. It's the first move I ever taught anything.", '', JE),
        N('Juno', "And that badge means Pokémon up to level sixty-four will listen to you."),
        N('Juno', "I checked. Twice. I'm very nervous about getting the numbers wrong."),
        S('$game_variables[@@CH10_STEP] = 9 if $game_variables[@@CH10_STEP] < 9'),
        {'selfswitch': ['A', True]}], [S('pfm_set(:ch10_j3_lost)')])]
J3_AFTER = [P('JUNO', 'neutral', "Energy Ball. It's the first move I ever taught anything.", '', JE)]


# ============================================================================================ the Lift Road, 708, 682
# (2026-12-04) Gemini's 692 / 680 / 690 / 699 / 698 (batch6g), 708 (batch6i) and 682 (batch6h) carry the script's
# words now; Gemini's own versions of these beats (680's five branch triggers, 690's Envelope, 708's root-node / Ogre /
# Plate texts) are replaced in place: one version per beat.
import yaml
CH10 = {'var': ['STORY_CHAPTER', 10]}


def r_edit(fname, mid, fns):
    path = os.path.join(SL.HERE, 'specs', fname)
    chunks = open(path, encoding='utf-8').read().split('\n---\n')
    for i, chunk in enumerate(chunks):
        doc = yaml.safe_load(chunk)
        if not doc or doc.get('id') != mid: continue
        evs = doc.get('events') or []
        for fn in fns: fn(evs)
        lines = chunk.split('\n')
        k = max(n for n, l in enumerate(lines) if l.startswith('events:'))
        chunks[i] = SL._events_chunk(lines, k, evs, i == len(chunks) - 1)
        open(path, 'w', encoding='utf-8').write('\n---\n'.join(chunks))
        return
    raise SystemExit('story_ch10: no map %d in %s' % (mid, fname))


def r_named(evs, name):
    e = next((e for e in evs if e.get('name') == name), None)
    if e is None: raise SystemExit('story_ch10: no event %r' % name)
    return e


def r_look(e):
    if e.get('type') == 'event':
        g = (e.get('pages') or [{}])[0].get('graphic') or {}
        return g.get('sprite', ''), g.get('dir', 'down'), g.get('tile', 0)
    return e.get('sprite', ''), e.get('dir', 'down'), 0


def r_talk(name, commands):
    """Gemini's NPC or sign keeps its look and place and says the script's words"""
    def fn(evs):
        e = r_named(evs, name)
        if e.get('type') == 'sign' and all(isinstance(c, str) for c in commands) and len(commands) == 1:
            e['text'] = commands[0]; return
        sp, d, tile = r_look(e)
        for k in ('text', 'post', 'sprite', 'dir', 'move', 'lines'):
            e.pop(k, None)
        if e.get('type') != 'event':
            e['type'] = 'event'; e['pages'] = [page([], sp, d, tile=tile)]
        e['pages'][0]['commands'] = copy.deepcopy(commands); e['pages'][0]['story'] = TAG
    return fn


def r_pages(name, pages_fn):
    """pages_fn(sprite, dir, tile) -> the event's new pages"""
    def fn(evs):
        e = r_named(evs, name)
        sp, d, tile = r_look(e)
        for k in ('text', 'post', 'sprite', 'dir', 'move', 'lines', 'to', 'link', 'arrive', 'se'):
            e.pop(k, None)
        e['type'] = 'event'
        e['pages'] = [dict(copy.deepcopy(p), story=TAG) for p in pages_fn(sp, d, tile)]
    return fn


def r_add(*new):
    def fn(evs):
        for n in new:
            old = next((i for i, e in enumerate(evs) if e.get('name') == n['name']), None)
            n = dict(copy.deepcopy(n)); n['story'] = TAG
            if old is None: evs.append(n)
            else: evs[old] = n
    return fn


def show(sheet, d=2): return [{'graphic': [sheet, 0, d, 0]}, {'opacity': 255}]
OFF = page([], through=True)
def hidden(name, x, y, gone=None):
    pages = [dict(OFF)] + ([page([], cond=gone, through=True)] if gone else [])
    return at(ev(name, *pages), x, y)


# --- 692 The Tailings
TAILINGS = {
    'Sledging Boy': [N('Sledging Boy', "They put a barrier at the bottom! It's the best jump in Nadir now!"),
                     S('pfm_face("Directorate Barrier Officer", :player) rescue nil'),
                     N('Directorate Officer', "It is NOT a jump."), {'wait': 30},
                     N('Directorate Officer', "...It's quite a good jump.")],
    'Directorate Barrier Officer': [N('Directorate Officer', "It is NOT a jump."), {'wait': 30},
                                    N('Directorate Officer', "...It's quite a good jump.")],
    'Mandate Barrier Notice': ['"BY MANDATE OF THE ACCORD (CONCLAVE OF AF 300): THE DIRECTORATE OPERATES IN ALL LATTICE '
                               'TERRITORIES." Under it, chalked: "NOT OURS. — the Hollow". Under that, a hammer, scrubbed half out.'],
    'Tailings Road Sign': ["THE TAILINGS — Nadir. ← Ironreach · → the Rootdeep & the Lift Road. Mind the cones. They move."]}

# --- 680 The Rootdeep: the Lift Road branch at the lift's foot (0 -> 1), by Standing: A, else B, else C
CALLA680, RUNNER680, WOMAN680, FAMILY680 = 'Calla (lift)', 'Hollow Runner (lift)', 'Refugee Woman', 'Refugee family'
OLDMAN = 'Old Man with Pidove'
UP = [   # C. "Up" (the refugees; also A's "Not today")
    # (The lift-cage comes down empty and goes up full.)
    S('pbSEPlay("Elevator end", 70, 60)\npfm_shake(1, 12, 12)'), {'wait': 20},
    MV(FAMILY680, show('NPC 14', 8) + ['through_on', 'up', 'up', 'through_off', 'turn_up'], wait=False),
    MV(OLDMAN, ['through_on', 'right', 'right', 'up', 'up', 'up', 'up', 'through_off', 'turn_down'], wait=False),
    MV('Lift Pidove', [{'opacity': 0}], wait=False),
    MV(WOMAN680, show('NPC 21', 2)), {'waitmove': True},
    S('pfm_face(:player, "%s")' % WOMAN680),
    N('Refugee Woman', "They put the scanners on the cage-foot the morning after the Conclave."),
    N('Refugee Woman', "Hand on the plate, every time. They said it's for our safety."),
    N('Refugee Woman', "My husband's tint came up \"Hollow-adjacent\"."),
    N('Refugee Woman', "He's never been Hollow anything. He sells noodles."),
    S('pfm_face(:player, "%s")' % OLDMAN),
    N('Old Man with a Pidove', "Sixty years in Nadir. Never been up."),
    N('Old Man with a Pidove', "Is it true the sky's blue? My granddaughter says it's blue."),
    N('Old Man with a Pidove', "I think she's having me on."),
    MV(WOMAN680, ['through_on', 'up', 'up', 'up', {'opacity': 0}], wait=False),
    MV(FAMILY680, ['through_on', 'up', 'up', {'opacity': 0}], wait=False),
    MV(OLDMAN, ['through_on', 'up', {'opacity': 0}]), {'waitmove': True},
    S('pbSEPlay("Elevator end", 60, 80)'), {'wait': 30},
    {'var': [STEP, 1]}]
FELLOWSHIP = [   # A. "A Fellowship Privilege" (standing(:MERIDIAN) >= 4)
    MV(CALLA680, show('CALLA', 2)), S('pfm_face(:player, "%s")' % CALLA680),
    P('CALLA', 'neutral', "\\PN. Calla Wren, from the Chairman's office.", '', CALLA680),
    N('Calla', "We met at the Landing. You won't remember."),
    N('Calla', "Nobody remembers the person holding the scanner."),
    N('Calla', "The Chairman asked me to offer you a tour."),
    N('Calla', "One of our research stations is just off the Lift Road."),
    N('Calla', "It's a Fellowship privilege. Very few people see it."),
    {'wait': 40},                                                    # a pause that's slightly too long
    P('CALLA', 'neutral', "You can say no.", 'dots', CALLA680),
    CH(["Go with her.", "Not today."], [
        [{'switch': ['BLACK_SITE_OPEN', True]},
         # (Through a maintenance door in the root-wall. Behind it, a steel corridor, white light, disinfectant.)
         MV(CALLA680, ['through_on', 'left', 'left', {'opacity': 0}], wait=False),
         S('pfm_walk_to(:player, 34, 21)'), S('pbSEPlay("Door slide", 80, 90)'), S('pfm_fade_out(20)'),
         {'transfer': {'map': 699, 'x': 29, 'y': 49, 'dir': 'up'}}],
        [P('CALLA', 'neutral', "Of course.", '', CALLA680),
         MV(CALLA680, ['turn_down', {'wait': 20}, 'turn_left']), {'wait': 10},   # she writes something down; relieved
         MV(CALLA680, ['through_on', 'left', 'left', {'opacity': 0}])] + UP])]
LEADERLESS680 = [   # B. "The Leaderless" (standing(:HOLLOW) >= 4)
    # (A boy in a grey cowl too big for him steps out from behind an ore cart, an Alolan Grimer in his arms.)
    MV(RUNNER680, show('NPC 07', 6) + ['right']), S('pfm_face(:player, "%s")' % RUNNER680),
    N('Hollow Runner', "You're the one who walks in. Brother Wick wants you."),
    N('Hollow Runner', "Not for anything bad. He said to say \"not for anything bad\" twice."),
    N('Hollow Runner', "Not for anything bad."),
    {'switch': ['HOLLOW_SANCTUARY_OPEN', True]},
    # (He leads you back down to the Tailings and into Grudgestone Quarry by a gap in the fence.)
    MV(RUNNER680, ['through_on', 'down', 'down', {'opacity': 0}], wait=False), S('pfm_fade_out(30)'), {'wait': 20},
    {'transfer': {'map': 698, 'x': 27, 'y': 44, 'dir': 'up'}}]
BRANCH = [IF('pf_cond("standing(:MERIDIAN) >= 4") == true', FELLOWSHIP,
             [IF('pf_cond("standing(:HOLLOW) >= 4") == true', LEADERLESS680, UP)])]
CALLA_AFTER = [   # A, back at the lift: Calla alone
    S('pfm_fade_in(20)'), MV(CALLA680, show('CALLA', 4)), S('pfm_face(:player, "%s")' % CALLA680),
    P('CALLA', 'neutral', "I'm sorry.", '', CALLA680),
    N('Calla', "It isn't a zoo. I don't know what it is."),
    MV(CALLA680, ['through_on', 'up', 'up', {'opacity': 0}]),
    {'var': [STEP, 1]}]
LIFT_HAND = [N('Lift-hand', "Up's free today. Up's been free all week."),
             N('Lift-hand', "Everybody wants to go up. Nobody wants to come down.")]
SIGN680 = "THE ROOTDEEP — where Elowen's roots come through Nadir's roof. ← the Tailings · ↑ the Lift (to Lanternroot & the Crown Road)."


def events_680():
    return [hidden(CALLA680, 35, 20, V(1)), hidden(RUNNER680, 32, 25, V(1)), hidden(WOMAN680, 36, 21, V(1)),
            hidden(FAMILY680, 37, 20, V(1)),
            at(ev('Calla at the lift', dict(OFF), page(CALLA_AFTER, cond={'switch': 'BLACK_SITE_OPEN'}, trigger='autorun', through=True),
                  page([], cond=V(1), through=True)), 1, 1)]


# --- 699 the Meridian Black Site: Project NULL and :ch10_null (A)
QUENT699, CALLA699 = 'Quent (Project NULL)', 'Calla (Black Site)'
PROJECT_NULL = [
    S('pfm_fade_in(20)'), S('pfm_walk_to(:player, 29, 15)'), MV('player', ['turn_up']),
    MV(CALLA699, show('CALLA', 8)),
    # (A white room with a glass cradle; in it a Pokémon in a heavy iron helmet. Behind the console, a giggling man.)
    MV(QUENT699, show('QUENT', 4)), S('pfm_face("%s", :player)' % QUENT699),
    P('QUENT', 'smug', "Oh, it's YOU. The null reading!", '', QUENT699),
    N('Quent', "I've still only got one probe, you know. You broke the other one at the caldera."),
    N('Quent', "This is Project NULL. Well. The first one. It's a Type: Null."),
    N('Quent', "Look at the helmet. That's to keep its strength in."),
    P('QUENT', 'happy', "And look what it does when you come in.", '', QUENT699),
    # (In your bag, the badge case hums. Eight notes, low. The helmet turns toward the sound, slowly, and stays there.)
    S('8.times { |i| pbSEPlay("Anim/HealBell", 50, 50 + i * 3); pbWait(0.25) }'), {'wait': 30},
    P('QUENT', 'smug', "Just like that. Every time.", '', QUENT699),
    N('Quent', "It's modelled on something, you see. We're not allowed to say what."),
    P('CALLA', 'sad', "Doctor.", '', CALLA699),                    # very quietly, by the door
    P('QUENT', 'happy', "Not allowed! I said not allowed. Calla, I'm a model of discretion.", '', QUENT699),
    N('Quent', "The Chairman says it's yours, if you like."),
    N('Quent', "Not today: it can't leave the site uncalibrated before the Festival."),
    N('Quent', "But it's yours. It likes you. Or it likes something about you."),
    N('Quent', "It's very hard to tell with the helmet."),
    CH(["Accept it.", "Leave it."], [
        [S('pf_choose(:ch10_null, :take)'),
         MV(CALLA699, ['face_player']), S('pfm_item(:NULLCRADLEKEY, 1, "Null Cradle Key")'),
         {'switch': ['TYPE_NULL_GIFT', True]},
         MV('player', ['up']), S('pbSEPlay("Anim/HealBell", 30, 40)'), {'wait': 40},   # the badge case goes quiet
         P('QUENT', 'happy', "After the Festival, then. Do come back. We'd love the detail.", '', QUENT699)],
        [S('pf_choose(:ch10_null, :leave)'),
         P('QUENT', 'sad', "Oh. Well. It'll be here. It's always here.", '', QUENT699)]]),
    S('pfm_walk_to(:player, 29, 48)'), S('pfm_fade_out(20)'),     # the helmet follows you all the way to the door
    {'transfer': {'map': 680, 'x': 36, 'y': 22, 'dir': 'down'}}]


def events_699():
    return [hidden(QUENT699, 31, 13), hidden(CALLA699, 27, 16),
            at(ev('Project NULL', dict(OFF), page(PROJECT_NULL, cond={'switch': 'BLACK_SITE_OPEN'}, trigger='autorun', through=True),
                  page([], cond=V(1), through=True)), 1, 1)]


# --- 698 the Hollow Sanctuary: "The Leaderless" (B)
WICK698, WOMAN698 = 'Brother Wick (Hollow Sanctuary)', 'Nadir Refuge Weaver'
THE_LEADERLESS = [
    S('pfm_fade_in(30)'),
    # (Behind a curtain of hanging roots: a cave full of lamps and people. The Hollow, leaderless. A kettle. Children.)
    S('pfm_walk_to(:player, 28, 19)'), S('pfm_face(:player, "%s")' % WICK698), S('pfm_face("%s", :player)' % WICK698),
    P('WICK', 'sad', "Sit, child. You've seen the Gazette. Everyone has.", '', WICK698),
    N('Wick', "He's in their cells, and they've written \"terrorist\" next to his name in letters a yard high."),
    N('Wick', "He was pulling her wires out. I know. You know. The roots know."),
    N('Wick', "The Gazette doesn't print roots."),
    P('WICK', 'neutral', "I was going to give you this at the end.", '', WICK698),
    N('Wick', "There isn't going to be an end the way I thought, so you're having it now."),
    {'wait': 20},                                                     # a fold of old paper out of his sleeve
    N('Wick', "The Hymn the Choir sings at every Festival is half a hymn."),
    N('Wick', "I was defrocked for reading the other half."),
    N('Wick', "This is the verse I could still remember after they took the book."),
    S('pfm_item(:HYMNFRAGMENT, 1, "Hymn Fragment")'),
    P('WICK', 'sad', "I never found the last word. I used to think it was \"kept\".", '', WICK698),
    N('Wick', "It isn't. It doesn't even rhyme. Kept things don't go home."),
    N('Wick', "And this. For whoever holds him."),
    N('Wick', "They'll read it before he does. That's all right. It's for them, too."),
    S('pfm_item(:WICKSLETTER, 1, "Wick\'s Letter")'),
    S('pfm_face(:player, "%s")' % WOMAN698),
    N('Hollow Woman', "They took Mara at Lumen. Thistle."),
    N('Hollow Woman', "She'd want somebody to say thank you for the Ward, in Mirefen."),
    N('Hollow Woman', "So. Thank you."),
    {'var': [STEP, 1]}]


def events_698():
    return [at(ev('The Leaderless', dict(OFF), page(THE_LEADERLESS, cond={'switch': 'HOLLOW_SANCTUARY_OPEN'}, trigger='autorun', through=True),
                  page([], cond=V(1), through=True)), 1, 1)]


# --- 690 Lanternroot: "The Envelope" (on arrival at the top, 1 -> 2)
KESTREL690 = 'Kestrel (The Envelope Ch10)'
ENVELOPE = [
    {'wait': 20}, S('pfm_walk_to(:player, 41, 48)'), MV('player', ['turn_right']),
    # (On the station's bench, a boy in a black coat a size too big, turning a thick envelope over and over.)
    MV(KESTREL690, ['turn_down', {'wait': 16}, 'turn_left', {'wait': 16}, 'turn_down', {'wait': 16}]),
    MV(KESTREL690, ['turn_left']), {'anim': [KESTREL690, 3]}, {'wait': 10},   # he sees you; it goes inside his coat
    S('pbSEPlay("GUI menu close", 50, 80)'),
    P('KESTREL', 'neutral', "Don't.", '', KESTREL690),
    N('Kestrel', "It's post. People get post."),
    {'wait': 30},
    P('KESTREL', 'angry', "I said don't.", '', KESTREL690),
    # MOVE: Kestrel gets up and walks away east along the edge of the downs, the long way round to Zenith.
    MV(KESTREL690, ['through_on', 'right', 'right', 'right', 'right', 'right', 'right', 'right', {'opacity': 0}]),
    {'var': [STEP, 2]}]
LANTERNROOT = {
    'Lanternroot Fungus-Grower': [N('Fungus-grower', "We grow on the roots. The miners dig past the roots."),
                                  N('Fungus-grower', "Every year we argue about it. Every year the roots win, because the roots don't come to the meeting.")],
    "Miner's Wife (Bleeding Root Quest)": [N("Miner's Wife", "There's a root in the low field that bleeds when you cut it."),
                                           N("Miner's Wife", "Red. Real blood, near as anyone can tell."),
                                           N("Miner's Wife", "Nobody's cut it in thirty years. Somebody cut it last week.")]}


def lift_road():
    r_edit('692_the_tailings.yaml', 692, [r_talk(n, c) for n, c in TAILINGS.items()])
    branch = lambda sp, d, tile: [dict(OFF), page(BRANCH, cond=CH10, trigger='touch', through=True), page([], cond=V(1), through=True)]
    r_edit('680_the_rootdeep.yaml', 680, [r_add(*events_680()), r_talk('Rootdeep Lift-Hand', LIFT_HAND),
                                          r_talk('Rootdeep Road Sign', [SIGN680]),
                                          r_pages(OLDMAN, lambda sp, d, t: [page([N('Old Man with a Pidove', "Sixty years in Nadir. Never been up.")], sp, d),
                                                                            page([], cond=V(1), through=True)]),
                                          r_pages('Lift Pidove', lambda sp, d, t: [page([], sp, d), page([], cond=V(1), through=True)])] +
           [r_pages('Lift Road Branch Trigger %d' % i, branch) for i in range(1, 6)])
    r_edit('699_meridian_black_site.yaml', 699, [r_add(*events_699())])
    r_edit('698_hollow_sanctuary.yaml', 698, [r_add(*events_698())])
    r_edit('690_lanternroot.yaml', 690, [r_pages(KESTREL690, lambda sp, d, t: [
        dict(OFF), page(ENVELOPE, 'KESTREL', 'down', cond=V(1), trigger='autorun'), page([], cond=V(2), through=True)])] +
        [r_talk(n, c) for n, c in LANTERNROOT.items()])
    print('maps 692 / 680 / 699 / 698 / 690: the Lift Road staged')


# --- 708 The Bride Grove: Juno's trial (5 -> 6 -> 7 -> 8)
JUNO708, VALEN708, TAMSIN708 = 'Juno (Bride Tree)', 'Sovereign Valen (Witness)', 'Tamsin (Witness)'
OGRE708, SHRINE708 = 'The Masked Ogre (Ogerpon)', 'Meadow Plate Root-Shrine'
THREE = ['Okidogi (Sweetrot Collar)', 'Munkidori (Sweetrot Collar)', 'Fezandipiti (Sweetrot Collar)']
THREE_SHEET = dict(zip(THREE, ('Followers/OKIDOGI', 'Followers/MUNKIDORI', 'Followers/FEZANDIPITI')))
NODE_SW = {1: 846, 2: 847, 3: 848, 4: 849, 5: 850, 6: 851}
PATH_OPEN = 845
PAN_TO_OGRE = S('dx = 28 - $game_player.x; dy = 27 - $game_player.y\n'
                '$game_map.start_scroll(dx > 0 ? 6 : 4, dx.abs, 5) if dx != 0\npbWait(0.05) while $game_map.scrolling?\n'
                '$game_map.start_scroll(dy > 0 ? 2 : 8, dy.abs, 5) if dy != 0\npbWait(0.05) while $game_map.scrolling?')
THE_VEIL = [   # touch at the stairhead (5 -> 6)
    S('Prismfall.checkpoint'),
    # (You walk into the Veil: blossom so thick it's black, petals in drifts to the knee, vines like cables, the light
    #  grey and wrong from every direction.)
    MV('player', ['down', 'down']), S('pbSEPlay("Glass Quench", 60, 120)\npfm_tone(-40, -45, -30, 150, 30)'), {'wait': 30},
    'FIELD NOTES: "THE BRIDE GROVE — BLEED. A garden with nobody holding it. It grows into the space where a person '
    'should be. (Larch, in the margin: \'So does grief. Write that down somewhere else.\')"',
    MV('player', ['turn_up']),
    MV(JUNO708, ['down', {'wait': 4}, 'backward']), S('pbSEPlay("Anim/Fire1", 50, 140)'),   # her hand to the shimmer; snatched back
    P('JUNO', 'shocked', "It burns. It — of course it burns.", '', JUNO708),
    N('Juno', "Sorry. I knew it would. I just hoped I'd be special."),
    P('JUNO', 'neutral', "Go on. Find the way. I'll come when it's quiet.", '', JUNO708),
    N('Juno', "Uncle Rowan says the garden always goes quiet for somebody who knows where they're going."),
    {'var': [STEP, 6]}]


def node_page(n, sp, d, tile, cond=None):
    sw = NODE_SW[n]
    return page([
        S('if !$game_switches[%d]\n  $game_switches[%d] = true\n  pbSEPlay("Mining reveal", 80, 100)\n'
          '  $game_screen.start_flash(Color.new(130, 245, 160, 140), 12)\n  $game_map.need_refresh = true\n'
          '  if (846..851).count { |s| $game_switches[s] } >= 6\n    $game_switches[%d] = true\n    pbSEPlay("Door open", 90, 100)\n'
          '  end\nend' % (sw, sw, PATH_OPEN)),
        "The root under your feet is warm. The bloom round it lies down, the way grass lies down for wind. It stays down.",
        # (Halfway down, on the third node: the bloom ahead torn in a wide circle round the Bride Tree's deepest roots,
        #  and in the middle of the circle, something standing in the dark.)
        IF('(846..851).count { |s| $game_switches[s] } == 3 && !pfm?(:ch10_third_node)',
           [S('pfm_set(:ch10_third_node)'), PAN_TO_OGRE, {'wait': 60}, S('pfm_pan_home(16)')])],
        sp, d, cond=cond, tile=tile)


OGRE_MEET = [IF('!pfm?(:ch10_ogre_met)', [
    S('pfm_set(:ch10_ogre_met)'),
    MV('player', ['turn_up']), PAN_TO_OGRE,
    # (A Pokémon, small and fierce, in a bark mask with a scowl and two horns, a club made of a branch, between you and
    #  the roots where a warm green light pulses under the soil. It sees you, and it roars.)
    S('pfm_glow(120, 255, 140, 30, 30) rescue nil'),
    S('Pokemon.play_cry(:OGERPON) rescue nil\npfm_shake(3, 14, 16)'), {'wait': 30},
    MV(OGRE708, ['turn_down']), S('pbSEPlay("Anim/Earth4", 70, 90)'),               # it plants the club and stays
    'FIELD NOTES: "The Ogre in the Mask. I\'ve seen that mask. On every Hollow cowl in Nadir. On the shrine at Briarwick. '
    'It\'s been here the whole time. It\'s been guarding her."',
    {'wait': 80},                                                                    # you come no closer
    MV(OGRE708, ['turn_left', {'wait': 10}, 'turn_down']), {'wait': 20},            # it lowers the club an inch
    S('pfm_pan_home(16)')])]

JUNO_GO_ON = [P('JUNO', 'neutral', "Go on. Find the way. I'll come when it's quiet.", '', JUNO708)]
JUNO_COMES_DOWN = [   # the PC returns to the stairhead and leads her (V131 stays 6), then the hollow (-> 7 -> 8)
    S('pfm_face("%s", :player)' % JUNO708),
    P('JUNO', 'neutral', "Oh. Oh, it's a path. You made a path.", '', JUNO708),
    MV(JUNO708, ['down']), S('pbSEPlay("Anim/HealBell", 40, 120)'), {'wait': 30},   # the Veil doesn't burn her
    N('Juno', "Step where you step. Right. Right. I can do that."),
    N('Juno', "I've done that my whole life, a bit."),
    # MOVE: Juno follows the PC down the corridor, step for step.
    S('pfm_walk_to(:player, 28, 33)'), S('pfm_walk_to("%s", 28, 34)' % JUNO708),
    MV('player', ['left', 'turn_up']), MV(JUNO708, ['up', 'turn_up']),
    # (At the root-hollow the Ogre sees Juno. It lowers the club all the way, takes one step toward her, and stops.)
    MV(OGRE708, ['turn_down', {'wait': 20}, 'down', 'turn_down']), {'wait': 30},
    P('JUNO', 'shocked', "...It knows me. How does it know me?", 'dots', JUNO708),
    P('JUNO', 'sad', "I used to leave biscuits by the stair when I was little. For the fairies.", '', JUNO708),
    N('Juno', "They were always gone in the morning. Uncle Rowan said it was the badgers."),
    # The Loyal Three: a sweet smell, peaches and something under the peaches
    S('pfm_tone(-10, -40, -20, 120, 40)'), {'wait': 30},
    *[MV(n, [{'graphic': [THREE_SHEET[n], 0, 8, 0]}, 'through_on', {'opacity': 0}, 'up', {'opacity': 128}, 'up', {'opacity': 255}, 'through_off', 'turn_left'], wait=False)
      for n in THREE],
    {'waitmove': True}, S('pfm_flash(255, 150, 190, 20, 120)'),                     # every collar glows pink
    *[MV(n, ['turn_left'], wait=False) for n in THREE], {'wait': 40},              # they kneel, heads bowed, before Juno
    P('JUNO', 'shocked', "It's them. It's the Loyal Three.", 'exclaim', JUNO708),
    N('Juno', "From the shrine. From the pageant—"),
    P('JUNO', 'happy', "They're the heroes! They've come to help!", '', JUNO708),
    S('Pokemon.play_cry(:OGERPON) rescue nil'), S('pbSEPlay("Anim/Earth4", 100, 60)\npfm_shake(6, 14, 20)'),   # a terrible, pleading roar
    {'wait': 30},
    P('JUNO', 'panic', "\\PN— which— who do we—", '', JUNO708),
    CH(["Stand with the Ogre.", "Stand with the Three.", "Hesitate."], [
        [S('pf_choose(:ch10_ogre, :ogre)'),
         MV('player', ['through_on', 'up', 'up', 'up', 'up', 'through_off', 'turn_down']),   # beside it, between the Plate and the Three
         MV(OGRE708, ['turn_up', {'wait': 20}, 'turn_down']),
         S('pfm_flash(255, 120, 170, 16, 200)')],                                   # the Three stand; their collars blaze
        ["...They're the heroes of the story. Stand with them?",
         CH(["Stand with them.", "No."], [
             [MV('player', ['left']), {'wait': 20},
              S('pbSEPlay("Anim/HealBell", 50, 60)\npfm_tone(80, 20, 20, 0, 60)'), {'wait': 60},   # every blossom turns peach
              S('pbSEPlay("Crowd gasp", 80, 130)'), S('Pokemon.play_cry(:OGERPON) rescue nil'), {'wait': 40},
              S('Prismfall.game_over(:GO_LOYAL)')],
             [S('pf_choose(:ch10_ogre, :hesitate)'), MV(OGRE708, ['turn_up', {'wait': 30}, 'turn_down'])]])],
        [S('pf_choose(:ch10_ogre, :hesitate)'),
         MV(OGRE708, ['turn_up', {'wait': 30}, 'turn_down'])]]),                    # it turns its back on you
    # (The Three come for the Plate.)
    S('Prismfall::Bosses.loyal_three'),
    # (The three collars crack. All at once.)
    S('pbSEPlay("Glass Shatter Burst", 90, 110)\npfm_flash(255, 200, 220, 12, 220)'), {'wait': 30},
    *[MV(n, ['turn_down', {'wait': 10}, 'through_on', {'speed': 5}, 'down', 'down', 'down', {'opacity': 0}], wait=False) for n in THREE],
    {'waitmove': True},
    {'switch': ['CH10_LOYAL_THREE_DONE', True]}, {'var': [STEP, 7]},
    IF(choice_is('ch10_ogre', 'ogre'),
       [{'wait': 30}, S('pbSEPlay("Anim/Earth4", 40, 120)'), {'wait': 60},           # it sits down hard; the mask off, and on
        S('pfm_walk_to("%s", 27, 33)' % OGRE708),                                    # it stands beside Juno, and doesn't leave
        P('JUNO', 'crying', "You. You were down here the whole time.", '', JUNO708),
        N('Juno', "Every biscuit. Every single biscuit."),
        P('JUNO', 'sad', "You kept everything away from her. Twelve years. By yourself.", '', JUNO708),
        N('Juno', "Because nobody would believe you weren't the monster.")],
       [{'wait': 60}, MV(OGRE708, ['through_on', 'down', 'down', 'down', 'left', 'down', 'down', {'opacity': 0}]),
        P('JUNO', 'sad', "It saved her.", '', JUNO708),
        N('Juno', "It saved her for twelve years, and we didn't know whose side to be on.")]),
    # "The Plate Accepts Her" (7 -> 8)
    S('pfm_walk_to("%s", 28, 26)' % JUNO708), MV(JUNO708, ['turn_up']), S('pfm_glow(120, 255, 140, 40, 40) rescue nil'),
    P('JUNO', 'sad', "I don't know how. Nobody told me how.", '', JUNO708),
    N('Juno', "Is there a — do I say something?"),
    CH(["Just hold it.", "Say what you'd say to a plant.", "..."], [
        [P('JUNO', 'neutral', "Just hold it. Right.", '', JUNO708)],
        [P('JUNO', 'happy', "Hello, you. Aren't you lovely.", '', JUNO708),
         N('Juno', "...That's all I've got. That's all I've ever said to a plant.")],
        [P('JUNO', 'happy', "Yes. Quiet's better. Plants like quiet.", '', JUNO708)]]),
    {'wait': 30}, {'wait': 40},                                                      # one glove off; her bare hand on the Plate; nothing
    # (Then the grove breathes out. The bloom lies down, all the way up the stair. The Veil goes. Grey to gold.)
    S('pbSEPlay("Ring Glass Harmonic", 80, 80)\npfm_flash(255, 240, 160, 40, 220)'),
    S('pfm_tone(24, 16, -8, 0, 80)'), {'wait': 80},
    P('JUNO', 'shocked', "...Oh.", 'dots', JUNO708),
    P('JUNO', 'crying', "Oh, it's heavy. Nobody said it was heavy.", '', JUNO708),
    N('Juno', "It's so heavy. It's like holding the whole hill."),
    P('JUNO', 'sad', "He held this for twenty-four years. And watered her every morning.", '', JUNO708),
    N('Juno', "And came down here and talked to it."),
    N('Juno', "And I never once asked him if it hurt."),
    {'wait': 40},                                                                    # Rowan's ring: dull, no colour
    {'switch': ['CH10_JUNO_WARDEN', True]}, {'var': ['VERDANCE_BLOOM', 2]}, {'switch': ['THORNGUARD_HEARTGARDEN', False]},
    {'var': [STEP, 8]},
    # (At the head of the stair, the Sovereign. Tamsin beside him with both hands over her mouth.)
    MV(VALEN708, show('VALEN', 2)), MV(TAMSIN708, show('TAMSIN', 2)),
    S('pfm_walk_to("%s", 29, 30, false)' % TAMSIN708), S('pfm_walk_to("%s", 29, 31)' % VALEN708),
    S('pfm_walk_to("%s", 27, 27)' % TAMSIN708), MV(TAMSIN708, ['turn_right']),
    P('VALEN', 'neutral', "Warden Hale.", '', VALEN708),
    {'wait': 40},                                                                    # she can't get up, quite, yet
    S('pfm_face("%s", :player)' % VALEN708), S('pfm_face(:player, "%s")' % VALEN708),
    N('Valen', "Remember how she looked, just now, when it took her."),
    N('Valen', "Every seat looks like that from the inside."),
    N('Valen', "It takes the person who sits in it a little at a time, and it gives back a city. Most days it's a fair trade."),
    P('VALEN', 'sad', "I asked you to come and see what it costs. Now you've seen.", '', VALEN708),
    {'wait': 30},                                                                    # he pulls his glove tighter, though it's warm
    MV(VALEN708, ['through_on', 'down', 'left', 'left', 'left', {'opacity': 0}])]
JUNO_AFTER = [P('JUNO', 'sad', "It's so heavy.", '', JUNO708)]


def bride_grove():
    fns = [r_pages(JUNO708, lambda sp, d, t: [
               page([], through=True),
               page(JUNO_GO_ON, 'JUNO', 'down', cond=V(5)),
               page([IF('pfm?(:ch10_ogre_met)', JUNO_COMES_DOWN, JUNO_GO_ON)], 'JUNO', 'down', cond=V(6)),
               page([], 'JUNO', 'up', cond=V(7)),
               page(JUNO_AFTER, 'JUNO', 'up', cond=V(8))]),
           r_pages(VALEN708, lambda sp, d, t: [dict(OFF), page([], cond=V(8), through=True)]),
           r_pages(TAMSIN708, lambda sp, d, t: [dict(OFF), page([], cond=V(8), through=True)]),
           r_pages(SHRINE708, lambda sp, d, t: [page([], sp, d, tile=t)]),
           r_pages(OGRE708, lambda sp, d, t: [page([], sp, d)])]
    for n in THREE:
        fns.append(r_pages(n, lambda sp, d, t, n=n: [dict(OFF), page([], cond={'switch': 'CH10_LOYAL_THREE_DONE'}, through=True)]))
    for i in range(1, 7):
        fns.append(r_pages('Root-Node %d' % i, lambda sp, d, t, i=i: [node_page(i, sp, d, t)]))
    for x in (27, 28, 29, 30):
        fns.append(r_pages('Bleed Veil Barrier %d' % x, lambda sp, d, t: [
            page([S('pbSEPlay("Glass Quench", 50, 130)')], sp, d, tile=t), page([], cond={'switch': PATH_OPEN}, through=True)]))
    fns.append(r_add(
        at(ev('The Veil', dict(OFF), page(THE_VEIL, cond=V(5), trigger='autorun', through=True), page([], cond=V(6), through=True)), 1, 1),
        *[at(ev('The Ogre (meeting) %d' % x, dict(OFF), page(OGRE_MEET, cond=V(6, switch=PATH_OPEN), trigger='touch', through=True),
                page([], cond=V(7), through=True)), x, 35) for x in (27, 28, 29, 30)]))
    r_edit('708_the_bride_grove.yaml', 708, fns)
    print('map 708: the Bride Grove staged')


# --- 682 the Royal Chase: the Queen's garden (10 -> 11), through the gate in the inner wall (Gemini's NW walled garden)
MAELIS682 = 'Queen Maelis (garden)'
QUEENS_GARDEN = [
    # (A small private garden in the Chase's heart: a sundial, a bench, an old woman alone on it with her crown off in
    #  her lap. No Thornguard. Nobody at all.)
    {'wait': 10}, S('pfm_walk_to(:player, 22, 22)'), MV('player', ['turn_up']), {'wait': 30},
    P('MAELIS', 'neutral', "Sit, child. I don't bite. I used to. My teeth aren't what they were.", '', MAELIS682),
    MV('player', ['up', 'turn_left']), {'wait': 20},                                 # you sit
    N('Maelis', "You stood in that grove with her. The null child."),
    N('Maelis', "Everyone in Velmora's heard of you, and everyone wants you to say something for them."),
    N('Maelis', "I find I don't. I find I'd like to say something to you."),
    N('Maelis', "I've sat on the Thorn Throne sixty-one years. I've buried four Sovereigns."),
    N('Maelis', "Did you know that? Wyndham, and the three before her."),
    N('Maelis', "Every one of them died tired."),
    N('Maelis', "Every Sovereign since Maren has died tired."),
    N('Maelis', "They come to the Festival young and strong, and ten years later they're old men at fifty, and nobody asks why, because the Accord says it's the weight of the office."),
    P('MAELIS', 'smug', "It's a very heavy office, apparently. Heavier than mine.", '', MAELIS682),
    N('Maelis', "I'm eighty-two and I can still climb my own stairs."),
    P('MAELIS', 'neutral', "So ask yourself, little colourless thing, why the Accord needs a new champion so badly this year.", '', MAELIS682),
    N('Maelis', "And why its Sovereign looks at you the way he did on my chapel steps."),
    N('Maelis', "Then come and tell me what you find out. I'll pay well."),
    N('Maelis', "I always pay well. It's how I've outlived everyone who didn't."),
    {'var': [STEP, 11]}]
CHASE_WARDEN = [N('Chase Warden', "Thirty Chase Balls, five hundred steps."),
                N('Chase Warden', "Don't feed the Scatterbug. Don't name the Scatterbug."),
                N('Chase Warden', "They've all got names already. Every one. It's a whole thing.")]


def royal_chase():
    r_edit('682_the_royal_chase.yaml', 682, [
        r_add(at(ev(MAELIS682, dict(OFF), page([], 'MAELIS', 'down', cond=V(10)), page([], cond=V(11), through=True)), 22, 20),
              *[at(ev("The Queen's garden %d" % x, dict(OFF), page(QUEENS_GARDEN, cond=V(10), trigger='touch', through=True),
                      page([], cond=V(11), through=True)), x, 25) for x in (20, 21, 22, 23, 24)]),
        r_talk('Chase Game-Warden', CHASE_WARDEN)])
    print('map 682: the Queen\'s garden staged')


def main():
    lift_road()
    bride_grove()
    royal_chase()
    f261, f280, f281 = '261_ironreach_pc.yaml', '280_verdance.yaml', '281_verdance_interiors.yaml'
    f283, f284, f290 = '283_verdance_glasshouse_ward.yaml', '284_verdance_kingsgate_barbican.yaml', '290_verdance_gym.yaml'
    f293, f294 = '293_verdance_gym_293.yaml', '294_the_heartgarden.yaml'
    print('map 261: %d events' % SL.patch(f261, 261, events_261(), None, TAG))
    print('map 284: %d events' % SL.patch(f284, 284, events_284(), None, TAG))
    print('map 280: %d events' % SL.patch(f280, 280, events_280(), None, TAG))
    # the wave craft's two [TODO story] townsfolk get the script's lines (a paged event in the same spot, same look)
    npcs = {e.get('name'): e for e in spec_events(f280, 280)}
    for name, cmds in (('Flower seller', FLORIST), ('Rootward child', ROOTWARD_BOY)):
        e = npcs[name]
        look = (e['pages'][0].get('graphic') or {}) if e.get('type') == 'event' else {'sprite': e.get('sprite', 'NPC 05'), 'dir': e.get('dir', 'down')}
        mv = (e['pages'][0].get('move') if e.get('type') == 'event' else e.get('move')) or 'fixed'
        print('map 280: %s (%d)' % (name, SL.set_pages(f280, 280, name, [page(cmds, look.get('sprite', 'NPC 05'), look.get('dir', 'down'), move=mv)], TAG)))
    print('map 281: %d events' % SL.patch(f281, 281, events_281(), pages_281(), TAG))
    print('map 283: %d events' % SL.patch(f283, 283, events_283(), None, TAG))
    g290 = spec_events(f290, 290)
    guide = gem_page(g290, 'Gym Guide'); guide['commands'] = GUIDE
    print('map 290: %d events' % SL.patch(f290, 290, [], {'Gym Guide': [guide]}, TAG))
    print('map 293: %d events' % SL.patch(f293, 293, [], {
        JE: [page(J3, 'JUNO', 'down', cond=V(8)), page(J3_AFTER, 'JUNO', 'down', cond=V(8, self='A'))]}, TAG))
    print('map 294: %d events' % SL.patch(f294, 294, events_294(), pages_294(spec_events(f294, 294)), TAG))


if __name__ == '__main__':
    main()
