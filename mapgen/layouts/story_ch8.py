#!/usr/bin/env python3
"""story_ch8: the Chapter 8 story beats on Gemini's Cindervault maps (mapgen/layouts/cindervault_town.py), from
story/29_SCRIPT_CH8.md. A STORY LAYER (storylayer.py): it upserts its events by name into the specs of

  244 Hearthguild Hall   "My Father" (CH8_STEP 4: Envoy Haskar in Brann's chair, Sigrun from the yard, the four
                         bells; the step stays 4 and Gym 7 opens), "Whose Is It" (CH8_STEP 6 with S120: the
                         :ch8_lightstone choice, -> 7) and "Chestnuts" (-> 8, Brann's slip about the Crown's stone)
  249 Slag Ward          the Five Bells evacuation while the crisis runs (CH8_STEP 5-6: families up the stairs
                         against you, the child with the Litwick jar) and the ward afterwards by V110 (vent / dampers /
                         shutdown)

and leaves the tiles, the headers and Gemini's own events alone (pages are only ADDED to three of its NPCs).

CH8_STEP agreement with 255 (layouts/cindervault.py): the Tap Chamber crisis runs at CH8_STEP >= 5 (the script's
Five Bells may already have set 6) and ends with S120 on, CH8_STEP 6 and a transfer to 244 (10,8). "Whose Is It"
needs BOTH CH8_STEP >= 6 and S120, so passing through the Hall during the crisis plays nothing.

The Foundry's doors on 240 open on :gym7_open (set by "My Father") and lead to Gemini's crafted Gym 7, maps 250-253
(layouts/cindervault_gym.py; arrival 250 (12, 22); puzzle proofs puzzles/foundry.py). On 253 this layer gives Gemini's
"Warden Brann" the script's pages (portraits, the seven notes, the quest line, CH8_STEP 4 -> 5, then out into the square
at 240 (21, 3) for the Five Bells); his fight is LOCKED and the battle call is Gemini's, unchanged. Not here: the Ch17
Trials quest AS_FORGE_REMEMBERS (the Trials owner's).

It also plays the bracketed narrator boxes of Gemini's guarded exits and NPCs on 240 / 243 / 249 (STAGE below), and
puts the :ashkaar_watched oath-guard on 240 (its setter is the "(Say nothing.)" branch of 652's oath-gate, "Say True", below).

Run after cindervault_town.py / cindervault_core.py / cindervault_gym.py (which rewrite these specs from scratch):
    python3 -I layouts/story_ch8.py && python3 -I build.py 240 243 244 249 253 --no-preview"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from story_early import P, N, S, IF, CH, MV, page, ev
import story_early as SE
import storylayer as SL

TAG = 'ch8'
STEP = 'CH8_STEP'
SE.NAMES.update({'BRANN': 'Brann', 'SIGRUN': 'Sigrun', 'LARCH': 'Larch',
                 'WENLOW': 'Wenlow', 'ROOK': 'Rook', 'JUNO': 'Juno'})
HASKAR, GUARD_M, GUARD_F = 'trainer_ASHKAAR_OFFICER', 'trainer_ASHKAAR_SOLDIER_M', 'trainer_ASHKAAR_SOLDIER_F'


def V(n, **kw): return dict({'var': [STEP, n]}, **kw)
def at(e, x, y): e['at'] = [x, y]; return e
def show(sheet, d=8): return [{'graphic': [sheet, 0, d, 0]}, {'opacity': 255}]
def bells(n, pitch=70): return S('%d.times { pbSEPlay("Anim/HealBell", 90, %d); pbWait(0.9) }' % (n, pitch))
def walk_on(name, x, y):
    """an actor with no look of its own: a scene's move route gives it one (and takes it away)"""
    return at(ev(name, page([], through=True)), x, y)
def actor(name, x, y, sheet, d, lines, cond, gone):
    return at(ev(name, page([]), page(list(lines), sheet, d, cond=cond), page([], cond=gone)), x, y)


# ============================================================================================ 244 "My Father"
MY_FATHER = [
    MV('player', ['up', 'up']),                                                   # in from the yard, up the hall
    MV('Larch', show('LARCH') + ['up', 'up', 'turn_up'], wait=False),
    MV('Brann', show('BRANN') + ['up', 'up', 'right', 'right', 'right', 'up', 'up', 'up', 'turn_left']),
    {'raw': [203, [8, 4, 3]]}, {'wait': 30}, {'raw': [203, [2, 4, 3]]}, {'wait': 20},   # the Light Stone behind its grille
    N('Envoy Haskar', "Warden. The Dominar's patience is a coal."),
    N('Envoy Haskar', "It glows a long while. It is not endless."),
    P('BRANN', 'angry', "And my answer's a hammer, Haskar. It doesn't glow at all.", '', 'Brann'),
    N('Brann', "The Light Stone is the Hearthguild's."),
    N('Brann', "It's been the Hearthguild's since before your Dominar's great-grandmother learned to ride."),
    N('Envoy Haskar', "The Stone is Reshiram's. Reshiram is Ashkaar's."),
    N('Envoy Haskar', "The Hearthguild is in Ashkaar. You see how it follows."),
    N('Brann', "The Concordance says a Warden keeps what was put in their keeping."),
    N('Brann', "Say true, Haskar."),
    N('Brann', "Was the Stone put in your keeping?"),
    {'wait': 30},
    N('Envoy Haskar', "...No."),
    P('BRANN', 'happy', "There! See! Honesty! Isn't it marvellous!", '', 'Brann'),
    # wingbeats, close, like a sail cracking; dust from the rafters
    S('pbSEPlay("Fly", 100, 70)\npfm_shake(3, 10, 12)'), {'wait': 20},
    MV('player', ['turn_down'], wait=False), MV('Larch', ['turn_down'], wait=False),
    MV('Sigrun', show('SIGRUN') + ['up', 'left', 'left', 'left', 'up', 'up', 'up', 'turn_up'], wait=False),
    {'wait': 6}, MV('Salamence', show('Followers/SALAMENCE') + ['step_anime_on', 'turn_up']),
    {'waitmove': True},
    P('SIGRUN', 'neutral', "Haskar. Get out of the Warden's chair.", '', 'Sigrun'),
    MV('Envoy Haskar', ['left', 'turn_right']),                                    # he gets out of the chair
    N('Envoy Haskar', "Wardeness. The Dominar sent me to—"),
    P('SIGRUN', 'angry', "I know what my father sent you to do.", '', 'Sigrun'),
    N('Sigrun', "I read the letter before he sealed it. Sit somewhere else."),
    S('pfm_face("Sigrun", :player)'), S('pfm_face(:player, "Sigrun")'), {'wait': 40},   # a rider sizing up a horse
    N('Sigrun', "So you're the ferry child everyone's whispering about."),
    N('Sigrun', "Hm. Smaller than I expected."),
    CH(["I've been told.", "Smaller than what?", "..."], [
        [P('SIGRUN', 'smug', "By Brann, I imagine. Loudly.", '', 'Sigrun')],
        [P('SIGRUN', 'smug', "Than the whispering.", '', 'Sigrun')],
        [P('SIGRUN', 'smug', "Good. You don't talk to fill the air. Neither do I.", '', 'Sigrun')]], cancel=3),
    P('SIGRUN', 'smug', "I'm Sigrun Ashfall. Wyrmrest. The Dragon Warden.", '', 'Sigrun'),
    N('Sigrun', "I'm here to keep two stubborn men from starting a war over a rock, which is the most Ashkaar sentence anyone will say to you this week."),
    P('BRANN', 'happy', "She's very good. She's been doing it since she was nine.", '', 'Brann'),
    N('Sigrun', "Since I was eleven. At nine I was starting them."),
    MV('Larch', ['turn_right']), S('pfm_face(:player, "Larch")'),
    P('LARCH', 'neutral', "Watch her.", '', 'Larch'),
    N('Larch', "She's the only person in this room who isn't scared of the mountain."),
    N('Larch', "That's either very brave or she knows something."),
    bells(4), {'wait': 10},                                                       # four bells
    P('BRANN', 'sad', "Four. That's four.", '', 'Brann'),
    S('pfm_face(:player, "Brann")'),
    N('Brann', "Go and get your badge while I've still got a gym that isn't on fire."),
    N('Brann', "I'll be down in the Foundry."),
    N('Brann', "Sigrun, keep him out of my chair."),
    MV('Brann', ['through_on', {'speed': 4}, 'down', 'down', 'down', 'left', 'left', 'left', 'down', 'down', 'down',
                 {'se': 'Door exit'}, {'opacity': 0}, 'through_off']),
    S('pfm_set(:gym7_open)'),                                                    # V129 stays 4: "Gym 7 opens"
    {'selfswitch': ['A', True]}]

# ============================================================================================ 244 "Whose Is It"
WHOSE = [
    S('pfm_tone(-58, -56, -30, 46, 20)'),                                          # after midnight
    {'wait': 20},
    N('Envoy Haskar', "The Warden was occupied. The city was in danger."),
    N('Envoy Haskar', "The Stone was safest with—"),
    S('pbSEPlay("Cries/SALAMENCE", 90, 60)\npfm_shake(2, 12, 8)'),                 # a Salamence's growl, very close
    MV('Sigrun', show('SIGRUN')), MV('Haskar (night)', ['turn_down']),
    P('SIGRUN', 'angry', "Say true, Haskar.", '', 'Sigrun'),
    {'wait': 20},
    N('Envoy Haskar', "...The Dominar told me to take it while everyone was looking at the mountain."),
    N('Sigrun', "Thank you. Put it down."),
    MV('Haskar (night)', ['left', 'turn_right'], wait=False), MV('Sigrun', ['up'], wait=False),
    MV('Oath-guard (night) 1', ['down', 'down', 'down', 'down', 'turn_down'], wait=False),
    MV('Oath-guard (night) 2', ['down', 'down', 'down', 'turn_down']),
    S('pbSEPlay("GUI storage put down", 90, 70)\npfm_glow(70, 76, 96, 16, 30)'),  # on the basalt, cold and white
    MV('Brann', show('BRANN') + ['up', 'up', 'right', 'right', 'up', 'up', 'turn_left']),   # in, and down on the bench
    {'wait': 24},
    P('BRANN', 'sad', "Thirty years it's been on that wall. Nobody touched it.", '', 'Brann'),
    N('Brann', "And tonight I'd have let them, if they'd asked nicely."),
    N('Brann', "I was carrying a woman's grandmother up four hundred steps."),
    N('Sigrun', "This won't stop."),
    N('Sigrun', "My father will send another envoy, and another, and one day he'll send a legion."),
    S('pfm_face("Sigrun", :player)'), S('pfm_face(:player, "Sigrun")'),
    N('Sigrun', "You've stood in three kingdoms' business this year."),
    N('Sigrun', "You might as well stand in a fourth."),
    N('Sigrun', "Say it. Who should keep it?"),
    CH(["The Hearthguild. It's Brann's to keep.", "Wyrmrest. A Warden's neutral ground.", "The Dominar. It's his people's."], [
        [S('pf_choose(:ch8_lightstone, :hearthguild)'),
         P('BRANN', 'crying', "Thank you.", '', 'Brann'),
         # he puts it back in the cradle and closes the grille himself
         MV('Brann', ['through_on', 'right', 'up', 'up', 'up', 'left', 'left', 'left', 'up', 'up', 'up', 'left', 'turn_up', 'through_off']),
         S('pbSEPlay("Door slide", 90, 60)\npfm_glow(50, 54, 70, 10, 10)'),
         P('SIGRUN', 'neutral', "Then my father's grudge gets heavier, and Brann carries it.", '', 'Sigrun'),
         N('Sigrun', "He's strong."),
         MV('Sigrun', ['turn_left']),
         N('Sigrun', "Go home and say true."),
         MV('Haskar (night)', ['through_on', 'down', 'right', 'down', {'se': 'Door exit'}, {'opacity': 0}])],
        [S('pf_choose(:ch8_lightstone, :wyrmrest)'),
         P('SIGRUN', 'shocked', "...Mine?", '', 'Sigrun'),
         MV('Brann', ['turn_down', 'wait 16', 'turn_left']),
         P('BRANN', 'neutral', "Hers. Aye. Not the Dominar's. Not mine. A Warden's, with dragons round it.", '', 'Brann'),
         N('Brann', "That's the Concordance done properly. I'm too fond of the thing to have thought of it."),
         N('Sigrun', "My father will hate it. He can't argue with it."),
         P('SIGRUN', 'smug', "You think like a rider.", '', 'Sigrun')],
        [S('pf_choose(:ch8_lightstone, :dominar)'),
         # Brann looks at the PC for a long time, then at the stone, then at his hands
         S('pfm_face("Brann", :player)'), {'wait': 50}, MV('Brann', ['turn_left']), {'wait': 40}, MV('Brann', ['turn_down']), {'wait': 40},
         P('BRANN', 'crying', "...Take it, then, Haskar.", '', 'Brann'),
         N('Brann', "Tell him the ferry child said."),
         MV('Oath-guard (night) 1', ['through_on', {'speed': 4}, 'up', 'left', 'left', 'left', 'down', 'down', 'down', 'down', 'down',
                                     'right', 'right', 'down', {'opacity': 0}], wait=False),
         MV('Haskar (night)', ['through_on', 'down', 'right', 'down', {'se': 'Door exit'}, {'opacity': 0}], wait=False),
         P('SIGRUN', 'angry', "You've just told a man who wants a war that the war's right.", '', 'Sigrun'),
         N('Sigrun', "Remember you did."),
         S('pfm_fade_out(20)'), {'wait': 16},                                    # later, on the steps
         P('LARCH', 'sad', "He'll forgive you. He forgives everybody."),
         N('Larch', "He won't forget, though. Smiths don't.")]], cancel=0),
    S('pfm_fade_out(30)'),                                                        # "Chestnuts" takes it from here, in the dark
    MV('Brann', [{'opacity': 0}], wait=False), MV('Sigrun', [{'opacity': 0}], wait=False),
    MV('Haskar (night)', [{'opacity': 0}], wait=False), MV('Oath-guard (night) 1', [{'opacity': 0}]),
    {'var': [STEP, 7]}]

# ============================================================================================ 244 "Chestnuts"
CHESTNUTS = [
    MV('player', [{'script': 'moveto(12, 5)'}, 'turn_right']),
    IF('$game_variables[@@CINDERVAULT_STATE] == 1',                              # :vent: the forge is out, a brazier
       [S('pfm_tone(-70, -66, -48, 60, 30)')], [S('pfm_tone(-30, -52, -72, 30, 30)')]),
    {'wait': 20},
    MV('Brann (chestnuts)', ['turn_left']),
    P('BRANN', 'happy', "I'll tell you a thing about chestnuts, ferry child.", '', 'Brann (chestnuts)'),
    N('Brann', "You've to cut a cross in 'em first."),
    N('Brann', "Else they go off like a Voltorb."),
    S('pbSEPlay("Anim/Explosion7", 35, 160)'),
    P('LARCH', 'deadpan', "He told me that in AF 271. And AF 280. And AF 288.", '', 'Larch (chestnuts)'),
    N('Brann', "And it's still TRUE!"),
    S('pbSEPlay("Water1", 60, 120)'), {'wait': 14},                               # he pours; three cups in
    MV('Brann (chestnuts)', ['turn_up']), {'wait': 60},                           # he looks at the forge for a while
    N('Brann', "Thirty years at this anvil. You know the best thing I ever made?"),
    N('Brann', "Not a blade. A setting."),
    N('Brann', "A little gold setting for a little white stone."),
    P('BRANN', 'sad', "I reset the Crown's stone myself, y'know. After the accident. Ten years back.", '', 'Brann (chestnuts)'),
    N('Brann', "It was smaller than it should've been."),
    # under the PC's ribs, as if flicked with a fingernail: a single note, too low to hear. Then nothing.
    S('pbSEPlay("Anim/Saint7", 50, 40)\npfm_shake(1, 20, 4)'), {'wait': 30},
    MV('Larch (chestnuts)', ['turn_right']),
    P('LARCH', 'neutral', "...", 'dots', 'Larch (chestnuts)'),
    MV('Brann (chestnuts)', ['turn_left']),
    P('BRANN', 'shocked', "Ach. Ach, I'm an old fool.", '', 'Brann (chestnuts)'),
    N('Brann', "Forget it. Cider talking. Forget it."),
    P('BRANN', 'neutral', "Have a chestnut. Cross on top.", '', 'Brann (chestnuts)'),
    MV('Brann (chestnuts)', ['turn_up']), {'wait': 50},                           # he doesn't look at either of them
    S('pfm_fade_out(20)'),                                                        # later, alone, at the door
    MV('player', [{'script': 'moveto(10, 14)'}, 'turn_right']),
    MV('Larch (chestnuts)', [{'script': 'moveto(11, 14)'}, 'turn_left']),
    IF('$game_variables[@@CINDERVAULT_STATE] == 1', [S('pfm_tone(-70, -66, -48, 60, 20)')], [S('pfm_tone(-30, -52, -72, 30, 20)')]),
    P('LARCH', 'neutral', "You flinched. Just then. When he said \"smaller\".", '', 'Larch (chestnuts)'),
    CH(["It was nothing.", "I don't know what it was.", "..."], [
        [P('LARCH', 'neutral', "It's always nothing.", '', 'Larch (chestnuts)'),
         N('Larch', "I've got a notebook full of nothings. They're starting to rhyme.")],
        [P('LARCH', 'sad', "No. Neither do I. That's the bit I don't like.", '', 'Larch (chestnuts)')],
        [P('LARCH', 'sad', "All right. Go to bed.", '', 'Larch (chestnuts)'),
         N('Larch', "I'm going to write something down and then pretend I didn't.")]], cancel=3),
    "FIELD NOTES: \"Brann reset the Crown's stone ten years ago. It was 'smaller than it should've been'. Something in me answered when he said it. I don't know what that means. I'm writing it down so I can't pretend I didn't hear it.\"",
    {'var': [STEP, 8]},
    S('pfm_fade_in(30)')]


def events_244():
    return [
        at(ev('My Father', page([]), page(MY_FATHER, cond=V(4), trigger='autorun'), page([], cond={'self': 'A'}),
              page([], cond=V(5))), 0, 0),
        actor('Envoy Haskar', 6, 10, HASKAR, 'right', [N('Envoy Haskar', "The Dominar's patience is a coal. I am merely holding it.")], V(4), V(5)),
        actor('Oath-guard 1', 5, 9, GUARD_M, 'right', [N('Oath-guard', "I'm not here. I'm the Envoy's nothing's escort.")], V(4), V(5)),
        actor('Oath-guard 2', 5, 11, GUARD_F, 'right', [N('Oath-guard', "Lying's a crime. So I'll just say nothing. Loudly.")], V(4), V(5)),
        walk_on('Brann', 11, 15), walk_on('Larch', 9, 15), walk_on('Sigrun', 10, 15), walk_on('Salamence', 11, 16),
        # "Whose Is It": after the crisis (S120) and only then; the night actors are there for it alone
        at(ev('Whose Is It', page([]), page(WHOSE, cond=V(6, switch='CH8_CALDERA_DONE'), trigger='autorun'),
              page([], cond=V(7))), 1, 0),
        actor('Haskar (night)', 10, 14, HASKAR, 'down', [], V(6, switch='CH8_CALDERA_DONE'), V(7)),
        actor('Oath-guard (night) 1', 9, 5, GUARD_M, 'up', [], V(6, switch='CH8_CALDERA_DONE'), V(7)),
        actor('Oath-guard (night) 2', 11, 6, GUARD_F, 'up', [], V(6, switch='CH8_CALDERA_DONE'), V(7)),
        # "Chestnuts": two in the morning
        at(ev('Chestnuts', page([]), page(CHESTNUTS, cond=V(7), trigger='autorun'), page([], cond=V(8))), 2, 0),
        actor('Brann (chestnuts)', 13, 5, 'BRANN', 'up', [], V(7), V(8)),
        actor('Larch (chestnuts)', 11, 5, 'LARCH', 'right', [], V(7), V(8)),
    ]


# ============================================================================================ 249 the Slag Ward
UP_AND_OUT = lambda up, left: (['through_on', {'speed': 4}] + ['up'] * up + ['left'] * left + ['up'] * 5 + [{'opacity': 0}])
FIVE_BELLS = [
    S('pfm_tone(40, -12, -40, 20, 20)'),                                           # dusk, the wrong colour
    bells(5, 60),
    MV('Hearthguild Watchman', ['turn_down']),
    N('Hearthguild Watchman', "Five. FIVE! Up the stairs! Leave the bundles if they're heavy! UP!"),
    # families coming up the stairs against you, with bundles; a child with a Litwick in a jam jar like a lantern
    MV('Evacuee 1', show('NPC 13') + UP_AND_OUT(3, 8), wait=False),
    MV('Evacuee 2', show('NPC 21') + UP_AND_OUT(2, 9), wait=False),
    MV('Evacuating Mother', UP_AND_OUT(4, 7), wait=False),
    MV('Evacuee 3', show('NPC 26') + UP_AND_OUT(4, 9), wait=False),
    MV('Child with Litwick Jar', ['wait 20'] + UP_AND_OUT(4, 10), wait=False),
    MV('Litwick jar', ['wait 20', 'through_on', {'speed': 4}, {'opacity': 255}] + ['up'] * 5 + ['left'] * 10 + ['up'] * 5 + [{'opacity': 0}], wait=False),
    {'selfswitch': ['A', True]}]

AFTER_LINES = {
    'Evacuating Mother': ["Mother: Ash on the shutters, ash in the broth. Better than the alternative.",
                          "Mother: The grates hum all night now. The Warden says it'll hold. The Warden says.",
                          "Mother: The channels have gone quiet. First quiet night in a month. I keep waking up for it."],
    'Child with Litwick Jar': ["Child: It snowed grey! My Litwick ate some. He's fine. He's a bit grey.",
                               "Child: The steps are still warm! My Litwick likes it. Mama doesn't.",
                               "Child: My Litwick's sulking. Everything's gone cold and he liked the warm steps."],
    'Hearthguild Watchman': ["Hearthguild Watchman: One bell. Then nothing, all night. Forges are cold for a season. We'll live.",
                             "Hearthguild Watchman: One bell. The tap's still drawing, mind. Meridian's got brass rings on it now.",
                             "Hearthguild Watchman: One bell. Somebody shut Tap Seven. With their hands, they say."]}


def by_state(lines):
    vent, dampers, shutdown = lines
    return [IF('$game_variables[@@CINDERVAULT_STATE] == 1', [vent],
               [IF('$game_variables[@@CINDERVAULT_STATE] == 2', [dampers], [shutdown])])]


def events_249():
    out = [at(ev('Five Bells (ward)', page([]), page(FIVE_BELLS, cond=V(5), trigger='autorun'),
                 page([], cond={'self': 'A'}), page([], cond=V(7))), 0, 0),
           walk_on('Evacuee 1', 13, 12), walk_on('Evacuee 2', 14, 11), walk_on('Evacuee 3', 14, 13),
           at(ev('Litwick jar', page([], 'Followers/LITWICK', 'up', through=True, step=True)), 15, 14)]
    out[-1]['pages'][0]['graphic']['opacity'] = 0
    return out


def pages_249(spec_events):
    """pages for Gemini's NPCs: crisis lines while the bells ring (CH8_STEP 5-6), the ward afterwards by V110"""
    g = {e['name']: e['pages'][0].get('graphic') for e in spec_events if e.get('name') in AFTER_LINES}
    crisis = {'Evacuating Mother': ["Mother: Five bells! Up, love, up! Don't look at the grates!"],
              'Child with Litwick Jar': ["Child: My Litwick's not scared. I am. A bit."],
              'Hearthguild Watchman': ["Hearthguild Watchman: Five bells! Everyone up to the terraces! You — not DOWN, up!"]}
    out = {}
    for name, lines in AFTER_LINES.items():
        gr = g.get(name) or {}
        out[name] = [dict(page(crisis[name], gr.get('sprite', ''), gr.get('dir', 'down'), cond=V(5))),
                     dict(page(by_state(lines), gr.get('sprite', ''), gr.get('dir', 'down'), cond=V(7)))]
    return out


# ============================================================================================ 243 / 240: the town's beats
# the quest log's one "Eighteen Roads" entry, updated in place (pfm_quest only creates; Ch6 kept its own id)
QUEST = lambda text: S('$PokemonGlobal.pf_quests.delete(:ch6_eighteen_roads) rescue nil\n'
                       'if !pfm_quest(:eighteen_roads, "Eighteen Roads", "%s")\n'
                       '  $PokemonGlobal.pf_quests[:eighteen_roads][:text] = "%s"\n'
                       '  pbMessage("\\\\se[GUI save choice]" + _INTL("QUEST LOG: \\"Eighteen Roads\\" — %s"))\n'
                       'end' % (text, text, text))
DRUMS = S('6.times { |i| pbSEPlay("Anim/Earth4", 90, (i.even? ? 60 : 50)); pfm_shake(1, 20, 3); pbWait(0.42) }')

THE_HUG = [   # 243, CH8_STEP 3 -> 4: in through the gate
    S('pfm_fade_out(8)'), MV('player', [{'script': 'moveto(20, 18)'}, 'turn_up']),
    MV('Larch (gate)', show('LARCH') + [{'script': 'moveto(21, 18)'}, 'turn_up']), S('pfm_fade_in(16)'),
    bells(3), {'wait': 6},
    MV('Gate Smith', ['turn_right']),
    N('Gate Smith', "Three bells! Off the forges! It's not even noon!"),
    # a man the size of a doorframe comes down the gate stair two at a time
    MV('Brann (gate)', show('BRANN') + ['through_on', {'speed': 5}] + ['down'] * 9 + ['turn_down', 'through_off']),
    P('BRANN', 'happy', "IMELDA!", 'exclaim', 'Brann (gate)'),
    MV('Brann (gate)', ['right', 'turn_down']), MV('Larch (gate)', [{'jump': [0, 0]}, {'jump': [0, 0]}]),   # off the ground
    P('LARCH', 'panic', "Ribs. Brann. Those are my ribs.", '', 'Larch (gate)'),
    MV('Brann (gate)', ['left', 'turn_down']),
    N('Brann', "And THIS is the ferry child! Come here!"),
    CH(["(Dodge.)", "(Accept your fate.)"], [
        [MV('player', [{'speed': 5}, 'left', 'turn_right', {'speed': 3}]),
         P('BRANN', 'shocked', "Quick! Good! A smith respects reflexes!", '', 'Brann (gate)'),
         MV('Brann (gate)', ['left', 'down', 'turn_left']), MV('player', [{'jump': [0, 0]}]), MV('Brann (gate)', ['up', 'right', 'turn_down'])],   # hugs anyway
        [MV('Brann (gate)', ['down', 'turn_down']), MV('player', [{'jump': [0, 0]}]), MV('Brann (gate)', ['up', 'turn_down']),
         P('BRANN', 'crying', "So small! Imelda, they're so SMALL!", '', 'Brann (gate)'),
         N('Brann', "Are you feeding them?")]], cancel=0),
    P('LARCH', 'deadpan', "I offer tea.", '', 'Larch (gate)'),
    P('BRANN', 'shocked', "The kelp one?", '', 'Brann (gate)'),
    N('Brann', "I quenched a blade in that once."),
    P('LARCH', 'angry', "You did WHAT.", '', 'Larch (gate)'),
    P('BRANN', 'smug', "Best edge I ever got.", '', 'Brann (gate)'),
    S('pfm_face("Brann (gate)", :player)'),
    P('BRANN', 'neutral', "You picked a bad week. The mountain's running a fever, and two lots of people want to be the doctor, and neither of them's a doctor.", '', 'Brann (gate)'),
    N('Brann', "Come up to the Hall."),
    N('Brann', "There's an Ashkaar envoy in my best chair and I'd like witnesses."),
    MV('Brann (gate)', ['through_on', 'up', 'up', 'up'], wait=False), MV('Larch (gate)', ['through_on', 'up', 'up', 'up']),
    {'var': [STEP, 4]},                                                        # "V129 = 4 (on arrival at 244)"
    S('pfm_fade_out(20)'),
    {'transfer': {'map': 244, 'x': 10, 'y': 15, 'dir': 'up'}},
    S('pfm_fade_in(20)')]

FIVE_BELLS_SQUARE = [   # 240, CH8_STEP 5 -> 6: out of the Foundry into the square, at a dusk the wrong colour
    S('pfm_fade_out(10)'), MV('player', [{'script': 'moveto(22, 23)'}, 'turn_up']),
    MV('Larch (square)', show('LARCH') + [{'script': 'moveto(23, 23)'}, 'turn_up']),
    S('pfm_tone(46, -10, -44, 20, 20)'), {'wait': 10},
    S('4.times { pbSEPlay("Anim/HealBell", 90, 60); pbWait(1.0) }'), {'wait': 50},   # a bell. Two. Three. Four. Silence.
    S('pbSEPlay("Anim/HealBell", 100, 52)'), {'wait': 30},                             # then, slowly: five
    MV('Hearthguild Bell-Ringer', ['turn_down']),
    N('Bell-Ringer', "FIVE! Off the mountain! FIVE!"),
    MV('Brann (square)', show('BRANN') + ['through_on', {'speed': 5}, 'up', 'up', 'right', 'turn_up', 'through_off'], wait=False),   # up from the Hall at a run
    MV('Sigrun (square)', ['wait 8'] + show('SIGRUN') + ['through_on', {'speed': 5}, 'up', 'up', 'turn_up', 'through_off']),
    P('BRANN', 'angry', "That's the tap. That's the TAP. Imelda, the gauge on the bell-tower, what's it say?", '', 'Brann (square)'),
    MV('Larch (square)', ['turn_up']), {'wait': 16},
    P('LARCH', 'shocked', "It's in the red and still climbing.", '', 'Larch (square)'),
    N('Larch', "Brann, at this rate it's under an hour."),
    P('SIGRUN', 'angry', "Under an hour to what?", '', 'Sigrun (square)'),
    P('BRANN', 'sad', "To the mountain doing what mountains do.", '', 'Brann (square)'),
    N('Sigrun', "Then I'll get the Roosts' riders to the lower terraces."),
    N('Sigrun', "Children first. Brann, your smiths."),
    S('pfm_face("Sigrun (square)", :player)'),
    N('Sigrun', "You. Can you fight?"),
    N('Brann', "They just beat me."),
    N('Sigrun', "Then go down to that tap and find out who's making it worse."),
    MV('Sigrun (square)', ['through_on', {'speed': 5}, 'up', 'up', 'up', 'up', {'opacity': 0}], wait=False),
    MV('Brann (square)', ['through_on', {'speed': 5}, 'down', 'down', 'down', {'opacity': 0}]),
    {'var': [STEP, 6]}]                                                        # "V129 = 6 (begin)": the crisis (255) runs at >= 5

HERALD = [   # 240, CH8_STEP 8 -> 9: next morning
    S('pfm_fade_out(8)'), MV('player', [{'script': 'moveto(22, 25)'}, 'turn_right']),
    MV('Brann (square)', show('BRANN') + [{'script': 'moveto(21, 25)'}, 'turn_right']),
    MV('Larch (square)', show('LARCH') + [{'script': 'moveto(23, 25)'}, 'turn_right']),
    IF('$game_variables[@@CINDERVAULT_STATE] == 1', [S('pfm_tone(-20, -20, -14, 120, 20)')], [S('pfm_tone(14, 8, -6, 0, 20)')]),   # ash, or a loud forge morning
    {'wait': 20}, DRUMS, {'wait': 10}, DRUMS,                                  # war-drums, big ones, up the Pyre Road
    MV('Herald', show('Followers/RAPIDASH', 8) + ['step_anime_on', 'through_on'] + ['up'] * 10 + ['turn_left'], wait=False),
    MV('Standard-bearer', ['wait 12'] + show(HASKAR) + ['through_on'] + ['up'] * 10 + ['turn_left'], wait=False),
    MV('Column guard 1', ['wait 24'] + show(GUARD_M) + ['through_on'] + ['up'] * 10 + ['turn_left'], wait=False),
    MV('Column guard 2', ['wait 36'] + show(GUARD_F) + ['through_on'] + ['up'] * 10 + ['turn_left']),
    {'wait': 20},
    N("Dominar's Herald", "By the Dominar of Ashkaar, the Dragonfire, Keeper of the Flame and the Oath."),
    N("Dominar's Herald", "Say true, and hear true."),
    N("Dominar's Herald", "Last night the Sovereign of Zenith put a pipe into the Flame of Ashkaar and near-burned a city of the Dominion to the rock."),
    IF('pf_choice(:ch8_caldera) == :shutdown', [N("Dominar's Herald", "It was shut by a child from Elowen with their own two hands, while Zenith's soldiers stood in front of the lever. The Dominar has marked it.")]),
    IF('pf_choice(:ch8_caldera) == :dampers', [N("Dominar's Herald", "Zenith's engineers have since bound the Flame with brass and call it mended. The Dominar does not.")]),
    IF('pf_choice(:ch8_caldera) == :vent', [N("Dominar's Herald", "The Flame was quenched by the Hollow's faithful to save the city, and Cindervault's forges are cold. The Dominar holds Zenith accountable for every one.")]),
    N("Dominar's Herald", "Therefore. The Dominar holds Zenith responsible for this assault upon the Flame."),
    N("Dominar's Herald", "From this hour the eastern passes of Ashkaar are closed to Meridian, to its rails, its taps and its soldiers."),
    N("Dominar's Herald", "And the Flame of Ashkaar will no longer warm the beds of Isenmar."),
    N("Dominar's Herald", "Let the Thane find his heat in his own cold lake."),
    N("Dominar's Herald", "Say true: this is not war."), {'wait': 30},
    N("Dominar's Herald", "It is the door to it."),
    DRUMS,                                                                     # the drums again; the column goes down toward the Ashmarch
    MV('Herald', [{'speed': 3}] + ['left'] * 24 + [{'opacity': 0}], wait=False),
    MV('Standard-bearer', ['wait 8'] + ['left'] * 24 + [{'opacity': 0}], wait=False),
    MV('Column guard 1', ['wait 16'] + ['left'] * 24 + [{'opacity': 0}], wait=False),
    MV('Column guard 2', ['wait 24'] + ['left'] * 24 + [{'opacity': 0}], wait=False),
    {'wait': 30},
    # Sigrun on the bell-tower balcony, watching her father's banner go. She says nothing at all.
    MV('Sigrun (balcony)', show('SIGRUN', 2) + ['turn_left']), {'raw': [203, [8, 7, 3]]}, {'wait': 70}, S('pfm_pan_home(24)'),
    {'waitmove': True},
    MV('Brann (square)', ['turn_right']),
    P('BRANN', 'sad', "Well. There it is.", '', 'Brann (square)'),
    N('Brann', "I've seen that standard come up that road twice in my life."),
    N('Brann', "Both times it took ten years to go home."),
    P('LARCH', 'neutral', "The Sovereign's called the Wardens to Ironreach. A Conclave.", '', 'Larch (square)'),
    N('Larch', "Every Warden in the realm in one room."),
    N('Brann', "Aye. I'll see you there."),
    N('Brann', "Sigrun will too, if her father lets her, and he won't, and she'll come anyway."),
    {'switch': ['CH8_WAR_DRUMS', True]}, {'var': ['WAR_STATE', 1]}, {'var': [STEP, 9]},
    S('pfm_fade_in(30)')]

LEAVING = [   # 243, CH8_STEP 9 -> 10
    S('pfm_face("Gate Smith", :player)'),
    N('Gate Smith', "West gate's open. East's shut."),
    N('Gate Smith', "First time in my life the mountain's been on the right side of a door."),
    IF('pf_choice(:ch8_lightstone) == :wyrmrest', [
        MV('Gate rider', show('trainer_ASHKAAR_EMBER_RIDER', 2)),
        N('Roost Rider', "The Wardeness flew the Light Stone to Wyrmrest at dawn. She held it like an egg. I've never seen her hold anything like that.")]),
    IF('pf_choice(:ch8_lightstone) == :dominar', [
        MV('Gate rider', show('NPC 25', 2)), S('3.times { pbSEPlay("Mining hammer", 60, 70); pbWait(0.5) }'),   # just hitting it
        N('Hearthguild Smith', "The Stone's gone east with the envoy. The Warden's been at the anvil since dawn. Not making anything. Just hitting it.")]),
    IF('pf_choice(:ch8_lightstone) == :hearthguild', [
        MV('Gate rider', show('NPC 25', 2)),
        N('Hearthguild Smith', "The Warden's put a second grille on the Stone. And a third. He's making a fourth. We've told him that's enough grilles.")]),
    QUEST('Attend the Iron Conclave in Ironreach and reunite with Warden Kaito. West out of Ashkaar, along the Ashmarch and down the Long Drop.'),
    {'var': [STEP, 10]}, {'var': ['STORY_CHAPTER', 9]}]


def events_243():
    return [at(ev('The Hug', page([]), page(THE_HUG, cond=V(3), trigger='autorun'), page([], cond=V(4))), 0, 0),
            walk_on('Brann (gate)', 20, 8), walk_on('Larch (gate)', 21, 18),
            at(ev('Leaving Cindervault', page([]), page(LEAVING, cond=V(9), trigger='autorun'), page([], cond=V(10))), 1, 0),
            walk_on('Gate rider', 33, 11)]


# "[if pfm_get(:ashkaar_watched)]": the PC said nothing at the Pyre Road's oath-gate (652, "Say True"; that map is not
# built yet, and its "(Say nothing.)" branch is what calls pfm_set(:ashkaar_watched)). An oath-guard then keeps the
# PC company in the town, by the way in from the Caldera Gate, until the chapter closes. A map flag can't be a page
# condition, so a quiet parallel page turns it into the event's self switch A.
ESCORT = 'Oath-Guard (escort)'
def escort_240():
    return at(ev(ESCORT,
                 page([IF('pfm_get(:ashkaar_watched)', [{'selfswitch': ['A', True]}], [{'wait': 40}])], trigger='parallel', through=True),
                 page([N('Oath-Guard', "Don't mind me. You said nothing at the gate."),
                       N('Oath-Guard', "I'm the nothing's escort.")], GUARD_M, 'left', cond={'self': 'A'}),
                 page([], cond=V(10))), 31, 38)


def events_240():
    return [escort_240(),
            at(ev('Five Bells (square)', page([]), page(FIVE_BELLS_SQUARE, cond=V(5), trigger='autorun'), page([], cond=V(6))), 0, 0),
            at(ev('The Herald', page([]), page(HERALD, cond=V(8), trigger='autorun'), page([], cond=V(9))), 1, 0),
            walk_on('Brann (square)', 21, 27), walk_on('Larch (square)', 23, 23), walk_on('Sigrun (square)', 23, 27),
            walk_on('Sigrun (balcony)', 22, 15),
            walk_on('Herald', 27, 34), walk_on('Standard-bearer', 27, 35), walk_on('Column guard 1', 27, 36), walk_on('Column guard 2', 27, 37)]


# ============================================================================================ 253 Brann (Gym 7)
# Gemini's crafted Warden Arena (layouts/cindervault_gym.py) places "Warden Brann" at (10, 6). These are his pages, from
# story/29_SCRIPT_CH8.md "253 - the Warden Arena". The fight is LOCKED: the battle call below is Gemini's, unchanged
# ([LEADER_BRANN,Brann] and its Hard / Casual versions; GYMS has no :double for him, so double: false changes nothing).
BRANN = 'Warden Brann'
GYM7 = 'pfm_gym(:LEADER_BRANN)'
S_G7_VAULT = 339                                                               # G7_VAULT_DONE: the cracked-mould vault
BRANN_WIN = [
    P('BRANN', 'crying', "HA! Broke me right! That's the harder craft!", '', BRANN),
    S('Prismfall.award_badge(%s)' % GYM7),                                     # the Quench Badge
    S('7.times { |i| pbSEPlay("Anim/HealBell", 70, 70 + i * 9); pbWait(0.22) }\npfm_flash(255, 250, 230, 10, 80)'),   # seven notes; the case's seams
    MV(BRANN, ['turn_down']), {'wait': 30},                                    # his hand half-raised for a slap on the back
    P('BRANN', 'shocked', "...Your case sings. Huh.", 'dots', BRANN), {'wait': 30},
    N('Brann', "Don't let Imelda take it apart."),
    S('pbReceiveItem(:TM61)'),
    N('Brann', "The Quench Badge. Quench is the moment a blade decides what it's going to be."),
    N('Brann', "Too slow, it's soft. Too fast, it cracks."),
    N('Brann', "There's a joke in there about Wardens."),
    N('Brann', "I'm not going to make it, there's a Sovereign's man in town."),
    IF('$game_switches[%d]' % S_G7_VAULT, [P('BRANN', 'happy', "Ha! Found the cracked one. Aye. Some things you break on purpose.", '', BRANN)]),
    QUEST('Seven badges. The road west goes down to Ironreach and the Conclave.'),
    IF('$game_variables[129] < 5', [{'var': [STEP, 5]}]),                      # "V129 = 5" (never back down)
    {'selfswitch': ['A', True]},
    S('pfm_fade_out(20)'),                                                      # out of the Foundry into the square: the Five Bells
    {'transfer': {'map': 240, 'x': 21, 'y': 3, 'dir': 'down'}},
    S('pfm_fade_in(10)')]
BRANN_PAGES = [
    page([P('BRANN', 'neutral', "Some things you forge to last.", '', BRANN),
          N('Brann', "Some things you forge to BREAK right."),
          N('Brann', "That's the harder craft. Took me thirty years to learn the second one."),
          P('BRANN', 'happy', "Let's see which one you are!", '', BRANN),
          IF('Prismfall.gym_battle(%s, double: false)' % GYM7, BRANN_WIN)],      # LOSE: whiteout to the Pokemon Center
         'BRANN', 'down'),
    page([IF('$game_switches[%d]' % S_G7_VAULT, [P('BRANN', 'happy', "Found the cracked one down in the Mould Floor, did you? Some things you break on purpose.", '', BRANN)]),
          P('BRANN', 'happy', "Go on, then! The bridge you don't finish is the one that carries you.", '', BRANN),
          N('Brann', "The east lift'll take you straight down to the lobby, if your legs are done.")],
         'BRANN', 'down', cond={'self': 'A'})]


# ============================================================================================ stage directions
# The guarded exits Gemini's layouts write print a bracketed narrator box when the next map isn't built. Played
# instead: the player is turned back a step with a sound, and somebody on the spot says why (no brackets).
BACK = MV('player', ['dir_fix_on', 'backward', 'dir_fix_off'])
def shut(se, line, pitch=80): return [S('pbSEPlay("%s", 80, %d)' % (se, pitch)), BACK, line]
STAGE = {
    240: {"(Red-lacquered Oath-Guards bar the stair to Pyre Keep Rampart until the Dominar's envoys conclude their audience.)":
              shut('Player bump', N('Oath-Guard', "The Rampart's closed while the Dominar's envoys are in audience. Say true: I'd let you up if I could.")),
          "(A Roost-keeper waves you back—updrafts off the caldera rim are too fierce for climbers without a wing-pass.)":
              [S('pbSEPlay("Anim/Wind1", 70, 90)\npfm_shake(2, 10, 6)')] + shut('Player bump', N('Roost-keeper', "Back! Back! The updrafts off the rim'll have you over the edge without a wing-pass!")),
          "(The West Pass out onto the Ashmarch is chained while the Hearthguild bells ring out the caldera heat.)":
              shut('Door slide', N('Hearthguild Warden', "West Pass is chained till the bells stop. Nobody out on the Ashmarch with the mountain like this."), 60),
          "(An old smith sits beside a cold anvil, turning a piece of slag over in calloused fingers.)":
              [MV('Old Smith', ['face_player']), {'wait': 20}, S('pbSEPlay("Mining pick", 50, 70)'), MV('Old Smith', ['turn_down']), {'wait': 16}]},
    243: {"(The Caldera Gate's great iron portcullis groans on its chains—The Pyre Road south is sealed for ash-fall clearance.)":
              [S('pbSEPlay("Door slide", 90, 45)\npfm_shake(2, 8, 10)')] + shut('Player bump', N('Gate Smith', "Pyre Road's shut. Ash clearance. That portcullis weighs more than my mother's opinions."), 70),
          "(Ashkaar Oath-Guards have barred the West Pass out onto the Ashmarch while the caldera bells ring.)":
              shut('Player bump', N('Oath-Guard', "West Pass is barred while the bells ring. Say true: I don't like it either."))},
    249: {"(Hearthguild wardens have roped off the stair up to the Forge Terraces while the caldera bells clear.)":
              shut('Player bump', N('Hearthguild Warden', "Stair's roped till the bells clear. Up's for families first.")),
          "(The slag-cart track out toward the Caldera Gate is barricaded against falling ash.)":
              shut('Player bump', N('Hearthguild Warden', "Cart track's barricaded. Ash is coming down faster than we can sweep it.")),
          "(The child holds a glass jam jar up like a lantern. Inside, a tiny purple flame bobs cheerfully.)":
              [S('pbSEPlay("Cries/LITWICK", 70, 110)'), MV('Litwick jar', [{'opacity': 255}, {'jump': [0, 0]}, 'wait 24', {'opacity': 0}], wait=False),
               MV('Child with Litwick Jar', ['face_player', {'jump': [0, 0]}])]},
}


def elder_smith_244(spec_events):
    """mapgen/reach.py REACH (2026-11-27): Gemini's Elder Smith stood at (17, 11), the only tile the Cider Cask (17, 10)
    can be used from, so the cask could never be read. He moves two steps west, (15, 12); his page is Gemini's, copied
    from the spec as it stands."""
    e = next((e for e in spec_events if e.get('name') == 'Elder Smith'), None)
    if e is None: return []
    e = {k: v for k, v in e.items() if k != 'story'}
    e['at'] = [15, 12]
    return [e]


# ============================================================================================ the Sulfur Road (Gemini's batch 6E / 6F)
# 220 -> 640 Leechman's Walk (Larch on the first platform, 0 -> 1) -> 641 Lake Sallow (she takes the barge round) ->
# 650 Scaldwater (the Hollow faithful in the low bath, 1 -> 2) -> 652 the Pyre Road ("Say True" at the oath-gate, 2 -> 3;
# "(Say nothing.)" sets :ashkaar_watched, read by 240's Oath-Guard escort) -> 243 "The Hug". The script's words replace
# Gemini's versions of these beats on the same events (one version per beat).
import copy, yaml
RF = {640: '640_leechmans_walk.yaml', 641: '641_lake_sallow.yaml', 650: '650_scaldwater.yaml', 652: '652_the_pyre_road.yaml'}
CH8 = {'var': ['STORY_CHAPTER', 8]}


def r_edit(mid, fns):
    path = os.path.join(SL.HERE, 'specs', RF[mid])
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
    raise SystemExit('story_ch8: no map %d' % mid)


def r_named(evs, name):
    e = next((e for e in evs if e.get('name') == name), None)
    if e is None: raise SystemExit('story_ch8: no event %r' % name)
    return e


def r_talk(name, commands):
    """Gemini's NPC keeps its graphic; its first page says the script's lines"""
    def fn(evs):
        e = r_named(evs, name)
        if e.get('type') != 'event': raise SystemExit('story_ch8: %r is not a paged event' % name)
        e['pages'][0]['commands'] = copy.deepcopy(commands); e['pages'][0]['story'] = TAG
    return fn


def r_sign(name, text):
    def fn(evs): r_named(evs, name)['text'] = text
    return fn


def r_pages(name, pages_fn):
    """pages_fn(gemini's first-page graphic) -> the event's new pages (tagged)"""
    def fn(evs):
        e = r_named(evs, name)
        g = (e.get('pages') or [{}])[0].get('graphic') or {}
        e['type'] = 'event'
        e['pages'] = [dict(copy.deepcopy(p), story=TAG) for p in pages_fn(g.get('sprite', ''), g.get('dir', 'down'))]
    return fn


def r_ghost(name, x, y, sheet, d='down'):
    e = at(ev(name, page([], sheet, d, through=True)), x, y)
    e['pages'][0]['graphic']['opacity'] = 0
    return e


# --- 640 Leechman's Walk: Larch on the first platform (0 -> 1)
LARCH640 = "Larch (Ch8 Leechman's Walk)"
LARCH_WAITS = [
    # (Larch is waiting on the first platform with her carpet-bag, a fresh notebook and a thermos.)
    {'wait': 20}, S('pfm_walk_to(:player, 10, 35)'), MV(LARCH640, ['face_player']), S('pfm_face(:player, "%s")' % LARCH640),
    P('LARCH', 'neutral', "There you are.", '', LARCH640),
    N('Larch', "I've borrowed six books from Corvin's library and told him about four of them."),
    N('Larch', "Brann's expecting me. I wrote to say I'd come with you."),
    N('Larch', "He wrote back in capitals. That's how he writes."),
    N('Larch', "That's also how he talks."),
    P('LARCH', 'deadpan', "He's going to hug you.", '', LARCH640),
    N('Larch', "I'm telling you now so you can make your peace with it."),
    MV(LARCH640, ['through_on', 'right', 'right', 'right', 'right', {'opacity': 0}]),     # on ahead along the boards
    {'var': [STEP, 1]}]
ROAD640 = {
    'Leech-Gatherer': [N('Leech-gatherer', "Leeches for the Infirmary. Sixpence a jar."),
                       N('Leech-gatherer', "The Doctor says they're medicine."),
                       N('Leech-gatherer', "I say they're the only things in Nadir that work for food.")],
    'Peat-Cutter': [N('Peat-cutter', "The Lattice runoff's in the peat now."),
                    N('Peat-cutter', "Burns blue. Pretty. You wouldn't want to cook on it.")]}

# --- 641 Lake Sallow: the steaming lake; Larch goes round by barge
LARCH641 = 'Larch (Lake Sallow Shore)'
LAKE = [
    # (A wide green lake that steams. In the shallows, sulfur crusts like yellow lace. Out in the middle, Lantern Isle's
    #  one tower, unlit.)
    {'wait': 16}, {'raw': [203, [6, 14, 4]]}, S('pbSEPlay("Anim/Water1", 50, 55)'), {'wait': 40},
    {'raw': [203, [2, 12, 4]]}, {'wait': 50}, S('pfm_pan_home(30)'),
    # (The road east runs out at the water, and the ferry-stage has a sign: FERRY SUSPENDED (HOT).)
    S('pfm_walk_to("%s", $game_player.x, $game_player.y)' % LARCH641), MV(LARCH641, ['face_player']),
    S('pfm_face(:player, "%s")' % LARCH641),
    P('LARCH', 'neutral', "Two years ago you could swim this in October.", '', LARCH641),
    N('Larch', "Now the fish come up cooked."),
    N('Larch', "Something's warming it from underneath."),
    N('Larch', "I'll take the Scaldwater barge round. You go across."),
    N('Larch', "Meet me at the bath-house, and don't fall in."),
    N('Larch', "You'll come out as soup."),
    MV(LARCH641, ['through_on', 'away_player', 'away_player', 'away_player', {'opacity': 0}]),
    S('pfm_selfsw("%s", "A")' % LARCH641), {'selfswitch': ['A', True]}]

# --- 650 Scaldwater: the Hollow faithful in the low bath (1 -> 2), Larch from the barge
FAITHFUL = 'Hollow Faithful (Low Bath)'
WRING = [MV(FAITHFUL, ['turn_left']), S('2.times { pbSEPlay("Anim/Water2", 40, 110); pbWait(0.5) }'), {'wait': 12}]
LOW_BATH = WRING + [
    # (A woman in a grey cowl with the hood down, wringing cloths into a bucket of lake water and cooling them on a
    #  slate. One of Wick's faithful from the Weeping Fen.)
    MV(FAITHFUL, ['face_player']), {'wait': 10},
    N('Hollow Faithful', "You're the one Brother Wick talks about."),
    N('Hollow Faithful', "The one the Fen let through."),
    N('Hollow Faithful', "He's gone up to Cindervault."),
    N('Hollow Faithful', "He says the mountain's got a fever, and you don't cure a fever by stoking it."),
    N('Hollow Faithful', "...He also says hello."),
    N('Hollow Faithful', "He said to say it like that: \"hello\". He's not good at messages."),
    S('pfm_approach("Larch (low bath)", 3, 1)'),                                   # in off the barge
    {'var': [STEP, 2]},
    P('LARCH', 'sad', "Wick. Of course he's gone up.", '', 'Larch (low bath)'),
    N('Larch', "Everyone I ever liked is walking toward that mountain."),
    MV('Larch (low bath)', ['through_on', 'away_player', 'away_player', {'opacity': 0}])]
FAITHFUL_TALK = [IF('$game_variables[@@CH8_STEP] == 1', LOW_BATH, [
    IF('$game_variables[@@CH8_STEP] >= 2',
       [N('Hollow Faithful', "He said to say it like that: \"hello\". He's not good at messages.")], WRING)])]
ROAD650 = {
    'Scaldwater Bath-Keeper': [N('Bath-keeper', "The springs run hotter every week."),
                               N('Bath-keeper', "Used to be you sat in them."),
                               N('Bath-keeper', "Now you lower yourself in on a rope and pray."),
                               N('Bath-keeper', "Cindervault's tap, they say. Up the mountain."),
                               N('Bath-keeper', "Meridian put a pipe in the Flame and now the whole lake's a kettle.")],
    'Elowen Pilgrim': [N('Elowen Pilgrim', "There's a Hollow woman in the low bath, giving out cool cloths to anyone who walks in from the east."),
                       N('Elowen Pilgrim', "She won't say her name. She smells of the Fen.")]}

# --- 652 the Pyre Road: "Say True" (2 -> 3). The road north is open on three sides of the gate's ridge, so a touch
# strip across every way up from the switchbacks (row 37: x 18-22, 54-58, 77-79) brings the PC to the gate once.
GUARD1 = 'Ashkaar Oath-Gate Guard'
OATH_STRIP = [(x, 37) for x in list(range(18, 23)) + list(range(54, 59)) + list(range(77, 80))]
SAY_TRUE = [
    # (The land climbs out of the steam onto black basalt. Red lacquer banners on the cliffs. Overhead, too high to
    #  hear, a dragon-rider circles.)
    S('pfm_shadow_pass(70, 60)'),
    # (At the oath-gate: a brazier as tall as a door, two guards in red lacquer, and a stone plinth with a bronze hand on it.)
    S('pfm_walk_to(:player, 40, 29)'), MV('player', ['turn_up']), MV(GUARD1, ['turn_down']),
    S('pfm_approach("Larch (oath-gate)", 2, 1)'), MV('player', ['turn_up']),
    S('pbSEPlay("Anim/Fire2", 50, 70)'),
    N('Oath-Guard', "Hand on the bronze. Say true or say nothing."),
    N('Oath-Guard', "Are you here to do harm in the Dominion?"),
    CH(['(Hand on the bronze.) No.', '(Say nothing.)'], [
        [S('pfm_glow(30, 14, -10, 16, 24)'),                   # (The bronze is warm. The brazier doesn't change.)
         MV(GUARD1, ['turn_left', 'wait 4', 'turn_down']),     # (The guard nods.)
         N('Oath-Guard', "True. Walk on.")],
        [N('Oath-Guard', "Nothing is allowed. Nothing is also noticed."),
         N('Oath-Guard', "Walk on, and be watched."),
         S('pfm_set(:ashkaar_watched)')]], cancel=2),
    S('pfm_face("%s", "Larch (oath-gate)")' % GUARD1),         # (to Larch)
    N('Oath-Guard', "And you, Elowen woman. Are you here to do harm?"),
    P('LARCH', 'deadpan', "I'm here to be hugged against my will. Does that count?", '', 'Larch (oath-gate)'),
    {'wait': 20},
    N('Oath-Guard', "...True. Walk on."),
    MV(GUARD1, ['turn_down']),
    MV('Larch (oath-gate)', ['through_on', 'up', 'up', 'up', {'opacity': 0}]),            # on through the gate
    {'var': [STEP, 3]}]
ROAD652 = {
    'Legion Recruit Tamm': [N('Legion Recruit', "I'm a dragon-rider."),
                            N('Legion Recruit', "They gave me a Trapinch until I'm ready."),
                            N('Legion Recruit', "I'm afraid of heights. They don't know. Don't tell them."),
                            N('Legion Recruit', "...I just told you. I can't lie. It's the law. It's awful.")],
    'Pilgrim Smith': [N('Pilgrim Smith', "Cindervault's bells used to ring the hours. Now they ring the heat."),
                      N('Pilgrim Smith', "Three bells, you take your Pokémon off the forges."),
                      N('Pilgrim Smith', "Four, you take yourself.")]}


def road_main():
    r_edit(640, [r_sign('Leechmans Walk West Sign', "LEECHMAN'S WALK — ← Mirefen & the Sweet Market · → Lake Sallow & the "
                        "Sulfur Road. Boards only. The boards know where the bottom is. You don't.")]
           + [r_talk(n, c) for n, c in ROAD640.items()]
           + [r_pages(LARCH640, lambda sp, d: [page([]), page([], 'LARCH', 'left', cond=CH8), page([], cond=V(1))])])
    print('map 640: %d events (Larch waits)' % SL.patch(RF[640], 640, [
        at(ev('Larch waits (640)', page([]), page(LARCH_WAITS, cond=CH8, trigger='autorun'), page([], cond=V(1))), 0, 0)], None, TAG))
    r_edit(641, [r_sign('Lake Sallow West Sign', "LAKE SALLOW — Elowen's last water. ↑ Scaldwater (the baths) · → the Pyre "
                        "Road & Ashkaar. Warm water. Do not drink. Do not boil. It's already boiling."),
                 r_sign('Ferry Suspended Notice', "FERRY SUSPENDED (HOT)."),
                 r_pages(LARCH641, lambda sp, d: [page([]), page([], 'LARCH', 'right', cond=V(1)), page([], cond={'self': 'A'}),
                                                  page([], cond=V(2))])])
    print('map 641: %d events (the lake, Larch)' % SL.patch(RF[641], 641, [
        at(ev('Lake Sallow (Larch)', page([]), page(LAKE, cond=V(1), trigger='autorun'), page([], cond={'self': 'A'}),
              page([], cond=V(2))), 0, 0)], None, TAG))
    r_edit(650, [r_talk(n, c) for n, c in ROAD650.items()]
           + [r_pages(FAITHFUL, lambda sp, d: [page([]), page(FAITHFUL_TALK, sp or 'trainer_HOLLOW_GRUNT_F', d, cond=CH8)]),
              r_pages('Larch at Truce Bathhouse', lambda sp, d: [page([])])])
    print('map 650: %d events (the low bath)' % SL.patch(RF[650], 650, [r_ghost('Larch (low bath)', 33, 46, 'LARCH', 'up')], None, TAG))
    strip = [at(ev('Oath-gate' if i == 0 else 'Oath-gate %d' % i, page([], through=True),
                   page(SAY_TRUE, cond=V(2), trigger='touch', through=True), page([], cond=V(3), through=True)), x, y)
             for i, (x, y) in enumerate(OATH_STRIP)]
    r_edit(652, [r_sign('Pyre Road Border Sign', "THE PYRE ROAD — Ashkaar, the Dragonfire Dominion. ← Lake Sallow (Elowen) · "
                        "↑ Cindervault. At the gate, say true or say nothing.")]
           + [r_talk(n, c) for n, c in ROAD652.items()]
           + [r_pages(GUARD1, lambda sp, d: [page([IF('$game_variables[@@CH8_STEP] >= 3', [N('Oath-Guard', "True. Walk on.")],
                                                      [N('Oath-Guard', "Hand on the bronze. Say true or say nothing.")])],
                                                   sp or 'trainer_ASHKAAR_SOLDIER_M', d)])])
    print('map 652: %d events (Say True)' % SL.patch(RF[652], 652, strip + [r_ghost('Larch (oath-gate)', 37, 31, 'LARCH', 'up')],
                                                      None, TAG))


# ============================================================================================ 220 Four-Friend Noodle Supper & Rotom's Polaroid (Ch8 Reboot)
NOODLE_SUPPER = [
    MV('Four-Friend Noodle Supper', ['face_player']),
    MV('Juno (noodle supper)', show('JUNO', 8) + ['through_on', 'turn_up'], wait=False),
    MV('Rook (noodle supper)', show('ROOK', 8) + ['through_on', 'turn_up']),
    S('pfm_tone(-18, -14, 14, 16, 20)'), {'wait': 14},
    N('Noodle-Cart Cook', "Hoodie boy: three-point-five out of ten. You blow on broth like a Zenith tourist."),
    P('ROOK', 'panic', "Hey! It's boiling! Wait—no, I'm not rating your broth back, I'm in recovery!", 'sweat', 'Rook (noodle supper)'),
    N('Noodle-Cart Cook', "Apprentice kid: five out of ten. Dropped a chopstick in the marsh, grabbed a spare, didn't stop grinning. Better than Doctor Mott's two."),
    P('WENLOW', 'happy', "Five out of ten! Hear that, Chansey?! We're practically local celebrities!", '', 'Four-Friend Noodle Supper'),
    S('Pokemon.play_cry(:CHANSEY) rescue nil'),
    MV('Chansey (noodle supper)', [{'jump': [0, 0]}]),
    P('JUNO', 'happy', "Look at your Happiny all grown up into a Chansey, Wenlow! She's already half a head taller than Sweetpea!", '', 'Juno (noodle supper)'),
    P('WENLOW', 'blush', "Evolved right after our first week in the Quiet Ward! Whenever a kid's scared of the glass lamps, she hums and hands 'em a warm egg—never drops a single one, unlike me!", '', 'Four-Friend Noodle Supper'),
    {'wait': 24},
    P('JUNO', 'sad', "...Hey. Can I ask something weird? Suppose one day... all eighteen Plates just stopped pulling so hard.", '', 'Juno (noodle supper)'),
    N('Juno', "No Bleed. No Fixing. No Wardens having to carry whole cities on their backs. What would you guys actually do?"),
    P('JUNO', 'happy', "Me? I'd plant an orchard where leaves actually turn orange in October and fall off the branches. And I'd make Aunt Elin show me how to bake plum cake properly.", '', 'Juno (noodle supper)'),
    P('ROOK', 'neutral', "...Huh. Nobody's ever asked me what happens after the stream ends.", '', 'Rook (noodle supper)'),
    P('ROOK', 'blush', "Probably reopen my folks' old appliance shop on fourth tier. Fix kettles and radios by hand. Maybe... hang some decent curtains—if I know a weaver who stops yelling at me about my socks.", '', 'Rook (noodle supper)'),
    P('JUNO', 'smug', "Oh, Tamsin would charge you double AND fix your posture! What about you, Wenlow?", '', 'Juno (noodle supper)'),
    P('WENLOW', 'happy', "Easy! A sunny clinic right by a real beach—like Ebbmouth without the stuttering river!", '', 'Four-Friend Noodle Supper'),
    N('Wenlow', "Wide open windows, zero leaks in the ceiling, sand tracked all across the doormat—and locking Dr. Mott's clinic door so we force him to actually take Sundays off!"),
    N('Wenlow', "You'd come visit too, right, \\PN? We'll keep four chairs on the porch!"),
    MV('Rotom (noodle supper)', show('Followers/ROTOM', 2) + ['through_on', 'step_anime_on', {'jump': [0, 0]}]),
    S('Pokemon.play_cry(:ROTOM) rescue nil'), {'wait': 12},
    S('pfm_flash(255, 225, 160, 8, 180)\npbSEPlay("GUI trainer card open", 85, 125)'), {'wait': 18},
    P('ROOK', 'shocked', "Whoa—hey, Rotom! Strictly off-air, buddy, I told you—", 'sweat', 'Rook (noodle supper)'),
    {'wait': 16},
    P('ROOK', 'happy', "...Actually? Hang on. That came out kinda great.", '', 'Rook (noodle supper)'),
    P('JUNO', 'happy', "Look at Wenlow's noodles halfway up his nose! Can I—no, wait, Wenlow, YOU keep it!", '', 'Juno (noodle supper)'),
    S('pbSEPlay("GUI storage pick up", 70, 105)'), {'wait': 10},
    S('pbSEPlay("GUI storage put down", 70, 95)'), {'wait': 12},
    P('WENLOW', 'happy', "Right under the bandages so the marsh damp can't touch it!", '', 'Four-Friend Noodle Supper'),
    N('Wenlow', "For when the clinic gets too dark. Thanks, guys—best supper I've had all year!"),
    MV('Juno (noodle supper)', [{'opacity': 0}], wait=False),
    MV('Rook (noodle supper)', [{'opacity': 0}], wait=False),
    MV('Rotom (noodle supper)', [{'opacity': 0}]),
    S('pfm_tone(0, 0, 0, 0, 20)\npfm_set(:ch8_polaroid_taken, true)\npf_bond_add(:JUNO, 1)\npbSetSelfSwitch(%EV[Chansey (noodle supper)]%, "A", true)'),
    {'selfswitch': ['A', True]}]


def events_220_supper():
    return [
        at(ev('Four-Friend Noodle Supper',
              page([], through=True),
              page(NOODLE_SUPPER, 'WENLOW', 'up', cond={'var': ['CH7_STEP', 2]}),
              page([], cond={'self': 'A'}, through=True),
              page([], cond={'var': ['CH7_STEP', 6]}, through=True)), 14, 27),
        at(ev('Chansey (noodle supper)',
              page([], through=True),
              page([S('Pokemon.play_cry(:CHANSEY) rescue nil'),
                    "Chansey hums warmly, nudging a spare pair of chopsticks toward Wenlow's crate."],
                   'Followers/CHANSEY', 'up', cond={'var': ['CH7_STEP', 2]}, step=True),
              page([], cond={'self': 'A'}, through=True),
              page([], cond={'var': ['CH7_STEP', 6]}, through=True)), 15, 27),
        walk_on('Juno (noodle supper)', 14, 28),
        walk_on('Rook (noodle supper)', 15, 28),
        walk_on('Rotom (noodle supper)', 14, 26)]


def main():
    import yaml
    spec244 = next(d for d in yaml.safe_load_all(open(os.path.join(SL.HERE, 'specs', '244_hearthguild_hall.yaml'))) if d and d.get('id') == 244)
    print('map 244: %d events' % SL.patch('244_hearthguild_hall.yaml', 244, events_244() + elder_smith_244(spec244['events']), None, TAG))
    spec = next(d for d in yaml.safe_load_all(open(os.path.join(SL.HERE, 'specs', '249_slag_ward.yaml'))) if d and d.get('id') == 249)
    print('map 249: %d events' % SL.patch('249_slag_ward.yaml', 249, events_249(), pages_249(spec['events']), TAG))
    print('map 243: %d events' % SL.patch('243_caldera_gate.yaml', 243, events_243(), None, TAG))
    print('map 240: %d events' % SL.patch('240_cindervault_forge.yaml', 240, events_240(), None, TAG))
    # the Foundry's doors (Gym 7, Gemini's layouts/cindervault_gym.py): open once "My Father" has played
    # (pfm_set(:gym7_open); CH8_STEP stays 4 there), and for good once the badge is won (CH8_STEP >= 5). They land on
    # Gemini's arrival tile in 250's entry vestibule, (12, 22), facing up (its exits back to 240 are (11..13, 23)).
    foundry = [page([IF('pfm_get(:gym7_open) || $game_variables[129] >= 5',
                        [{'se': 'Door exit'}, {'transfer': {'map': 250, 'x': 12, 'y': 22, 'dir': 'up'}}],
                        shut('Door enter', "The Foundry's bronze doors are barred from inside. Somewhere behind them, Brann is resetting the casting channels.", 60))],
                    trigger='touch')]
    print('map 240: the Foundry doors (%d)' % SL.set_pages('240_cindervault_forge.yaml', 240, 'To The Foundry (Gym 7)', foundry, TAG))
    n = SL.set_pages('253_cindervault_gym_253.yaml', 253, BRANN, BRANN_PAGES, TAG)
    spec253 = next(d for d in yaml.safe_load_all(open(os.path.join(SL.HERE, 'specs', '253_cindervault_gym_253.yaml'))) if d and d.get('id') == 253)
    if not any(e.get('name') == BRANN for e in spec253['events']): raise SystemExit('story_ch8: no %r on 253' % BRANN)
    print('map 253: %s (%d changed)' % (BRANN, n))
    files = {240: '240_cindervault_forge.yaml', 243: '243_caldera_gate.yaml', 249: '249_slag_ward.yaml'}
    for mid, mapping in STAGE.items():
        print('map %d: stage directions %s' % (mid, sorted(SL.replace_lines(files[mid], mid, mapping, TAG).values())))
    road_main()
    print('map 220: %d events (Four-Friend Noodle Supper & Polaroid)' % SL.patch('220_mirefen.yaml', 220, events_220_supper(), None, 'ch8_noodle_supper'))


if __name__ == '__main__':
    main()
