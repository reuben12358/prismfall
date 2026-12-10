#!/usr/bin/env python3
"""story_ch13: the Chapter 13 story beats ("Behind the Glass", story/32_SCRIPT_CH13.md) on Gemini's Lucent maps
(mapgen/layouts/lucent_town.py 340-347, palace_of_glass.py 348/349/355, lucent_gym.py 350-354; commit 788de0ca).
A STORY LAYER (storylayer.py): it upserts its events by name into those specs and replaces the pages of a few of
Gemini's events; the tiles, headers and every other event stay as Gemini built them.

V134 CH13_STEP (design/FLAGS.md) on the built maps:
  751 the Circular (Juno's post, Kaito's reply; from V102 13)
  756 "The Scar"          0 -> 1: the Paddock Keeper at Kingsmead's old paddock (a zone: every way west crosses x 41)
  742 "Behind, Welcome"   1 -> 2: Dask on the landing under the arch (a zone: y <= 13); he walks out onto the water
  743 "Don't Look Back"   2 -> 3, S134: two-thirds across (a zone: row 22); Look back -> GO_LOOKING_BACK
  344 Provost Ilsa Marr   <= 3 -> 4: "Thinking Loudly" (the script's three thoughts; the gym opens)
  354 Warden Ilsa Marr    4 -> 5: Prismfall.gym_battle(pfm_gym(:LEADER_ILSA), double: false), Hush's line through
                          EBDX's lastOpp, the CANDOUR BADGE, TM29. Gated at CH13_STEP >= 4 (the 340 door is too)
  344 Provost Ilsa Marr   5: the Mindscape (key event 1): Ilsa's four lines, checkpoint, white -> the memory's own rooms
                          (layouts/story_places.py): 955 "Memory (street)" Lower Crownhaven AF 290 (a window of 480,
                          over-bright; frosted townsfolk; the child on the chapel steps), :ch13_remember (show / scared /
                          not_yet via pf_choose) -> 956 "Memory (chapel)" (the choir on the loft, Ines, the brass
                          machines, Valen and the Crown, the note, the crack, the veiled woman (MORWEN), "Find the
                          child.", the Mismagius curtain) -> back in the chair: 344 "Mindscape (after)" 5 -> 6 (S135;
                          "The man in white was my father.")
  344 "Veil (cloister)"   6 -> 7: autorun as the evening falls: Juno and the Ralts at the reflecting pool (the
                          JUNO_ESTRANGED version when that flag holds)
  344 Warden Kaito        V134 7: :ch13_kaito (encourage / spare); the 341 bench won't send you to bed without it
  344 Undercroft Jailer   V134 6-7: WICK'S LETTER (pfm :wicks_letter_delivered: Rowan's extra line in the dock)
  341 Scholar Rest Bench  7: sleep; morning; pfm :ch13_court 1 -> the Glass Court
  953 "Glass Court"      7 -> (8): THE TRIBUNAL (key event 2) in the Glass Court (953, story_places.py): V113 = 2, the clerk, Celestine, Valen, Rowan, Kaito's Marrowgate (only on
                          :encourage), the PC's testimony :ch13_rowan_testimony (condemn / mercy / refuse), then the
                          evidence: IRONREACH_EVIDENCE -> Sable unmasked, TrainerBattle :MERIDIAN_KROLL "Sabine"
                          (:MINDSCAPE, can lose: whiteout to 341, the court restarts at the evidence from 343's
                          doors, the testimony kept); else the casing and Ilsa in the corridor (on 343)
  343 "The hour after"    7 -> 8: Voss on every screen; S136
  343 Rotunda Doors       8: the evening session (pfm :ch13_court 4) -> 953
  953 "Glass Court"      8: THE FAULT: the carafes, the hum, the scar, the long shake, the dome's glass rain,
                          the floor goes; checkpoint -> 954
  954 "Undercroft"       8 -> 9: the flooded undercroft (954, story_places.py; 349 / 355 keep their own residents):
                          :ch13_fault (rowan / marchetti), V113 3 or 6, S137
  340 "Dawn Secret Articles Autorun" (Gemini's event, its pages replaced)  9 -> 10: dawn on the Athenaeum steps,
                          SECRET ARTICLES, the six wings; END OF ACT III (pfm_card :PF_ACT3_END) BEFORE V101 = 4 and
                          V102 = 14; Chapter 14's card follows; the quest log
The tribunal's parts hand over through pfm flag :ch13_court (1 = to the court, 2 = the evidence, 3 = the hour
after, 4 = the evening session, 5 = the undercroft); the court is cast in with pfm_cast. The Mindscape's parts hand
over through pfm :ch13_mind (1 = the street, 2 = the chapel, 3 = back in the chair).

Not here: 740 741 750 602 603 752-754 755 748; Gemini's Trials hooks (Vesper, Saffi, the Third Pane) and
the reactive screens / Circular / seismograph lines (lucent_town.py has them).

Run after lucent_town.py / palace_of_glass.py / lucent_gym.py (they rewrite these specs from scratch):
    python3 -I layouts/story_ch13.py && python3 -I build.py 340 341 343 344 349 354 355 953 954 955 956 --no-preview"""
import copy, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from story_early import P, N, S, IF, CH, MV, page, ev
import story_early as SE
import storylayer as SL
import yaml

TAG = 'ch13'
STEP = 'CH13_STEP'
SE.NAMES.update({'ILSA': 'Ilsa', 'JUNO': 'Juno', 'KAITO': 'Kaito', 'VALEN': 'Valen', 'ROWAN': 'Rowan',
                 'CELESTINE': 'Celestine', 'KROLL': 'Kroll', 'MARCHETTI': 'Marchetti', 'VOSS': 'Voss', 'SIGRUN': 'Sigrun'})
FILES = {953: '953_lucent_glass_court.yaml', 954: '954_lucent_court_undercroft.yaml',
         955: '955_mindscape_lower_crownhaven.yaml', 956: '956_mindscape_chapel.yaml',
         756: '756_kingsmead.yaml', 742: '742_mirror_mere.yaml', 751: '751_verdigris_pc.yaml',
         340: '340_lucent_athenaeum_quarter.yaml', 341: '341_lucent_pc.yaml', 343: '343_lucent_tribunal_ward.yaml',
         344: '344_lucent_athenaeum_reading_hall.yaml', 349: '349_palace_veiled_throne.yaml',
         354: '354_lucent_gym_warden_arena.yaml', 355: '355_palace_undercroft_of_echoes.yaml'}
CLERK = 'Clerk of the Court'
COURT_MAP, UNDER_MAP = 953, 954     # the Glass Court and its undercroft (layouts/story_places.py); 349 / 355 keep their own
COURT_TONE = 'pfm_tone(-4, -2, 10, 14, %d)'          # under the dome of clear glass
EVENING = 'pfm_tone(-24, -36, -30, 30, %d)'          # the evening session
DARKWATER = 'pfm_tone(-96, -84, -40, 70, %d)'        # the undercroft, the black pool rising


def V(n, **kw): return dict({'var': [STEP, n]}, **kw)
def at(e, x, y): e['at'] = [x, y]; return e
def show(sheet, d=8): return [{'graphic': [sheet, 0, d, 0]}, {'opacity': 255}]
def hide(): return [{'opacity': 0}]
def walk_on(name, x, y):
    """an actor with no look of its own: pfm_cast / a scene's move route gives it one (and takes it away)"""
    return at(ev(name, page([], through=True)), x, y)
def moveto(who, x, y, face):
    return MV(who, [{'script': 'moveto(%d, %d)' % (x, y)}, 'turn_' + face])
def PC(expr, text): return '\\pf[PLAYER,%s]\\PN: %s' % (expr, text)
def ebdx_ace(line):
    return S('EliteBattle.set(:nextBattleScript, { "lastOpp" => "%s" }) if defined?(EliteBattle)' % line.replace('"', '\\"'))
def pan(d, n, speed=3): return {'raw': [203, [d, n, speed]]}          # 2 down, 4 left, 6 right, 8 up
def cast(actors):
    """{name: (sheet, x, y, dir)} -> one pfm_cast call (the stand-in sets' actors: look, place, facing)"""
    body = ', '.join('"%s" => ["%s", %d, %d, %d]' % (n, s, x, y, d) for n, (s, x, y, d) in actors.items())
    return S('pfm_cast({ %s })' % body)
def gavel(n=1): return S('%d.times { pbSEPlay("Anim/Knock", 90, 70); pbWait(0.3) }' % n)
def murmur(n=3, who='Voice - Player'):
    return S('%d.times { |i| pbSEPlay("%s", 70, 96 + i * 6); pbWait(0.55) }' % (n, who))
def court(v): return S('pfm_set(:ch13_court, %d)' % v)
def to(mid, x, y, d): return {'transfer': {'map': mid, 'x': x, 'y': y, 'dir': d}}


# ============================================================================================ 344 "Thinking Loudly"
THINKING = [
    # (A hall of books so high the top shelves are in cloud. At a desk in the middle, a woman in high-collared robes
    #  with silver-blonde hair pinned up with a pencil, and big padded earmuffs.)
    pan(8, 4, 3), {'wait': 24}, S('pfm_glow(18, 18, 30, 16, 10)'), S('pfm_pan_home(24)'),
    MV('Provost Ilsa Marr', ['turn_down']),
    P('ILSA', 'neutral', "You're thinking very loudly. Please stop.", '', 'Provost Ilsa Marr'),
    CH(['(Think about nothing)', "(Think about Larch's tea)", '(Think about Kestrel buying four eels)'], [
        [P('ILSA', 'neutral', "That's worse. Now it's just a hum.", '', 'Provost Ilsa Marr')],
        [P('ILSA', 'shocked', "Oh, that's vile. Who does that to kelp?", 'exclaim', 'Provost Ilsa Marr'),
         P('ILSA', 'angry', "No— stop— you're thinking about it *more* now—", '', 'Provost Ilsa Marr')],
        [P('ILSA', 'happy', "...Heh.", '', 'Provost Ilsa Marr'),
         P('ILSA', 'neutral', "I didn't laugh. Provosts don't laugh.", '', 'Provost Ilsa Marr'),
         N('Ilsa', "You imagined it, loudly.")]], cancel=1),
    P('ILSA', 'neutral', "Ilsa Marr. Provost. Warden of the Mind Plate, which is upstairs, upside down.", '', 'Provost Ilsa Marr'),
    N('Ilsa', "My gym's through that door. Do it quickly. I have a trial to host, and you have something in you I'd like to look at afterwards, if you'll let me."),
    MV('Provost Ilsa Marr', ['turn_left', 'wait 10', 'turn_down']),                     # quietly, her earmuffs straight
    S('pbSEPlay("GUI storage put down", 40, 130)'),
    P('ILSA', 'sad', "(quietly, putting her earmuffs straight) Someone sealed a memory in you. A long time ago.", '', 'Provost Ilsa Marr'),
    N('Ilsa', "I can hear the seal. It's very well made."),
    S('pbSEPlay("Ring Glass Harmonic", 60, 90)'),                                      # the gym opens
    {'var': [STEP, 4]}]

# ============================================================================================ 344 the Mindscape
BELLS = S('3.times { |i| pbSEPlay("Anim/HealBell", 70 - i * 8, 62 + i * 4); pbWait(0.55) }')
MIND_TOWN, MIND_CHAPEL = 955, 956           # the Mindscape's own rooms (layouts/story_places.py)
WHITE = 'pfm_tone(230, 230, 240, 0, %d)'
def back_to_chair(): return [S('pfm_self_on(344, "Mindscape (after)")'), to(344, 20, 9, 'up')]
REMEMBER = [
    [S('pf_choose(:ch13_remember, :show)'),
     PC('neutral', "Show me."),
     N('Child', "Okay. Hold my hand. Not too tight.")],
    [S('pf_choose(:ch13_remember, :scared)'),
     PC('sad', "I'm scared too."),
     N('Child', "(taking your hand anyway) I know. That's why I waited for you.")],
    [S('pf_choose(:ch13_remember, :not_yet)'),
     PC('sad', "...Not yet."),
     N('Child', "(nodding, very seriously) Okay. I'll keep it. It's heavy, though. Don't leave it too long."),
     # (The child sits back down on the step with the ribbon. The bells go quiet. White.)
     MV('Child', ['turn_down', 'wait 30']), S('pbBGMFade(2.0)'), {'wait': 40},
     S(WHITE % 40), {'wait': 50}]]
TOWN = [   # 955: Lower Crownhaven, AF 290 (the memory's own street)
    S(WHITE % 0), S('pfm_mind_child("Child")'), S('pfm_mind_frost'),
    moveto('player', 17, 23, 'up'),
    # (Bells. A town of narrow streets under a great white wall, hung with Festival banners in eighteen colours. Lower
    #  Crownhaven, AF 290. Everything is a little too bright, like a memory of a summer.)
    S('pfm_tone(44, 40, 30, 0, 40)'), BELLS, pan(8, 8, 3), {'wait': 30}, S('pfm_pan_home(24)'),
    # (The people in the streets are blurred, like figures behind frosted glass. Only one thing is sharp: a child of
    #  five on the steps of a chapel, in a coat too big for them, holding a Choir ribbon in both hands.)
    MV('player', ['up'] * 5 + ['left'] * 7 + ['turn_up']),
    # (The child looks up at you. They have your face. They're not surprised.)
    {'wait': 20}, MV('Child', ['turn_down']), {'wait': 30},
    N('Child', "Mum's singing. Do you want to see the light?"),
    N('Child', "It's going to hurt."),
    CH(['"Show me."', '"I\'m scared too."', '"...Not yet."'], REMEMBER, cancel=0),
    IF('pf_choice(:ch13_remember) != :not_yet', [
        MV('Child', ['turn_up', 'through_on', 'up', {'opacity': 0}]), MV('player', ['up']),   # in, hand in hand
        S('pbSEPlay("Door enter", 70, 90)'), S('pfm_fade_out(20)'),
        S('pfm_set(:ch13_mind, 2)'), to(MIND_CHAPEL, 11, 16, 'up')], back_to_chair())]
CHAPEL = [   # 956: the chapel inside
    S('pfm_mind_child("Child")'), moveto('Child', 10, 16, 'up'), moveto('player', 11, 16, 'up'),
    S('pfm_tone(40, 36, 24, 0, 0)'), S('pfm_fade_in(30)'),
    MV('Child', ['through_on'] + ['up'] * 5, wait=False), MV('player', ['up'] * 5),      # up the aisle, hand in hand
    # (The chapel. Inside, a choir in white on a high loft, singing one long note in eighteen voices. In the front row a
    #  woman with your eyes, singing with her whole body. Ines.)
    S('pbSEPlay("Anim/Sing", 60, 64)'), pan(8, 4, 3), MV('Ines', ['step_anime_on'], wait=False), {'wait': 60},
    # (Behind the choir loft, in the shadow, where nobody in the congregation can see: brass machines. Dials, pipes,
    #  cables running into the floor. On each machine, a small gold plate: a sunburst.)
    pan(8, 2, 2), S('pbSEPlay("Prism Arena Swell", 40, 50)'), {'wait': 50}, S('pfm_pan_home(24)'),
    # (Below the loft, a white-robed man with a crown on his head. The Crown blazes: eighteen colours and one clear stone
    #  in the middle. Valen, younger, upright, holding up the sky.)
    S('pfm_mind_crown(true)'), {'wait': 50},
    # (The note goes higher. The machines hum louder. The child's hand is hot in yours.)
    S('pfm_memory_note'),
    # SE: a crack, like ice on a lake, but inside your head. (The clear stone in the Crown splits. Light comes out of
    # it, all at once, white, everywhere.) (Something comes out of the light, small and sharp and very fast, and goes
    # into the child's chest.) (Pain. Yours. Theirs. The same.)
    S('pfm_mind_crack("Valen", "Child")'),
    # (A woman in black, with a Ghost Warden's veil over her face, throws herself over the child, over you, and the light
    #  breaks on her back like water on a rock.)
    MV('Veiled woman', [{'graphic': ['MORWEN', 0, 6, 0]}, {'opacity': 255}, 'through_on', {'speed': 5}, {'jump': [1, 0]}]),
    S('pfm_mind_splash("Veiled woman")'),
    N('Voice', "(a man's, through the light, very calm) Find the child."),
    # (Darkness. And in the darkness, the shape of a Mismagius, drawing something closed over all of it, slowly, like a
    #  curtain.) (White.)
    S('pfm_memory_curtain'),
    S('pfm_memory_off(40)'), S(WHITE % 0), S('pfm_mind_crown(false)'),
    S('pfm_set(:ch13_mind, 3)')] + back_to_chair()
AFTER_MEMORY = [
    # (The Reading Hall. You're in the chair. Ilsa is on the floor beside it, her earmuffs off, in her hands. She's white.)
    moveto('Provost Ilsa Marr', 21, 9, 'left'), MV('Provost Ilsa Marr', [{'graphic': ['kneel_ILSA', 0, 4, 0]}]),
    MV('player', ['turn_right']),
    S('pfm_tone(14, 14, 20, 60, 30)'), {'wait': 40},
    P('ILSA', 'sad', "(very quietly) The man in white was my father.", 'dots', 'Provost Ilsa Marr'),
    N('Ilsa', "I've known for ten years."),
    N('Ilsa', "I read it out of him at my mother's funeral, the winter after the Glassfall."),
    N('Ilsa', "I was twenty-one. I never said a word."),
    P('ILSA', 'neutral', "The truth is a weapon. I've kept it sheathed.", '', 'Provost Ilsa Marr'),
    N('Ilsa', "Don't mistake that for mercy."),
    MV('Provost Ilsa Marr', [{'graphic': ['ILSA', 0, 4, 0]}, 'turn_down', 'wait 12', 'turn_left']),   # up; the earmuffs back on
    N('Ilsa', "(putting the earmuffs back on) The trial's in the morning."),
    N('Ilsa', "He'll be sitting at the top of the court in that white coat, presiding. And I'll be sitting next to him, and I'll be hosting it, and neither of us will say anything at all. That's the family business."),
    IF('pf_choice(:ch13_remember) == :not_yet', [
        P('ILSA', 'neutral', "You said \"not yet\". That's allowed.", '', 'Provost Ilsa Marr'),
        N('Ilsa', "Not everybody's ready to be five again."),
        N('Ilsa', "I'll keep the door. It'll open by itself one day, somewhere worse."),
        P('ILSA', 'sad', "I'm sorry about that.", '', 'Provost Ilsa Marr')])]
MIND_AFTER = [   # 344 again, handed back from 955 / 956 (pfm_self_on)
    S(WHITE % 0), moveto('player', 20, 9, 'up'),
    {'switch': ['CH13_MINDSCAPE_DONE', True]},
    S('$game_map.autoplay')] + AFTER_MEMORY + [
    S('pfm_fade_out(30)'), moveto('Provost Ilsa Marr', 20, 8, 'down'),
    S('pfm_set(:ch13_mind, 0)'), {'selfswitch': ['A', False]},
    {'var': [STEP, 6]}]                                    # the evening falls (025's tone rule); "Veil" follows
MINDSCAPE = [   # 344: Ilsa opens the door; the memory plays on its own rooms (955 the street, 956 the chapel)
    S('pfm_fade_out(12)'), moveto('player', 20, 9, 'up'), MV('Provost Ilsa Marr', ['turn_down']), S('pfm_fade_in(14)'),
    P('ILSA', 'neutral', "Sit. Close your eyes. I'll be there.", '', 'Provost Ilsa Marr'),
    N('Ilsa', "You won't see me. You'll feel me, like a hand on the back of a chair."),
    P('ILSA', 'sad', "It was a Ghost-type that sealed it. I can feel the shape of the curtain.", '', 'Provost Ilsa Marr'),
    N('Ilsa', "Whoever asked it to do that loved you very much and was very frightened."),
    S('Prismfall.checkpoint'),
    S(WHITE % 30),                                                                         # (White.)
    S('pbBGMFade(2.0)'), {'wait': 30},
    S('pfm_set(:ch13_mind, 1)'), to(MIND_TOWN, 17, 23, 'up')]


def events_955():
    out = [at(ev('Memory (street)', page([]), page([IF('pfm_get(:ch13_mind).to_i == 1', TOWN, [{'erase': True}])], cond=V(5), trigger='autorun'),
                 page([], cond=V(6))), 0, 0),
           at(ev('Child', page([], through=True)), 10, 17)]
    for i, (x, y, sheet, d) in enumerate([(6, 21, 'NPC 03', 'right'), (18, 19, 'NPC 16', 'left'), (22, 21, 'NPC 07', 'up'),
                                          (12, 20, 'NPC 11', 'up'), (24, 18, 'NPC 19', 'left'), (20, 23, 'NPC 22', 'up')], 1):
        out.append(at(ev('Townsfolk %d' % i, page([], sheet, d, move='random', through=True)), x, y))
    return out


def events_956():
    out = [at(ev('Memory (chapel)', page([]), page([IF('pfm_get(:ch13_mind).to_i == 2', CHAPEL, [{'erase': True}])], cond=V(5), trigger='autorun'),
                 page([], cond=V(6))), 0, 0),
           at(ev('Child', page([], through=True)), 10, 16),
           at(ev('Veiled woman', page([], through=True)), 9, 11),
           at(ev('Valen', page([], 'VALEN', 'down', cond=V(5))), 11, 8),
           at(ev('Ines', page([], 'trainer_CANTOR', 'down', cond=V(5))), 11, 5)]
    for i, x in enumerate((7, 9, 13, 15), 1):                  # the choir in white along the loft's front row
        out.append(at(ev('Chorister %d' % i, page([], 'trainer_CANTOR', 'down', cond=V(5))), x, 5))
    for i, x in enumerate((8, 10, 12, 14), 5):
        out.append(at(ev('Chorister %d' % i, page([], 'trainer_CANTOR', 'down', cond=V(5))), x, 4))
    return out


def ilsa_desk():
    return [IF('$game_variables[@@CH13_STEP] <= 3', THINKING, [
        IF('$game_variables[@@CH13_STEP] == 4', [
            N('Ilsa', "The Mind Hall is across the east plaza. Win the Candour Badge, then come back to this desk so we can look at that seal.")], [
            IF('$game_variables[@@CH13_STEP] == 5', MINDSCAPE, [
                IF('$game_variables[@@CH13_STEP] >= 10', [
                    N('Ilsa', "Take the Secret Articles north to Cragholm and find Bastian Ore. He was there in AF 290.")], [
                    N('Ilsa', "The trial's in the morning.")])])])])]


# ============================================================================================ 344 "Veil"
VEIL_FULL = [
    # (The cloister garden at night. Juno sits on the rim of a reflecting pool with a speech in her lap she isn't
    #  reading. Her blossom veil trails in the water. Something in the veil is trembling.)
    MV('Warden Juno', ['turn_up']), moveto('player', 30, 15, 'right'), S('pfm_fade_in(30)'),
    S('pbSEPlay("Anim/Water1", 30, 140)'), {'wait': 20},
    MV('Warden Juno', ['dir_fix_on', {'jump': [0, 0]}, 'dir_fix_off']),                     # the veil trembles
    {'wait': 16}, MV('player', ['right']),
    MV('Warden Juno', ['turn_left']),
    P('JUNO', 'sad', "Don't. I know. I look like a wedding that got lost.", '', 'Warden Juno'),
    N('Juno', "He's in a cell under this building."),
    N('Juno', "Tomorrow I sit in the Wardens' row and listen to them decide what he is."),
    N('Juno', "I've written this speech eleven times. It says \"uncle\" in all of them."),
    # (The veil moves. A small white Pokemon with a green bowl of hair peers out of the blossoms: a Ralts, its red
    #  horn glowing faintly.)
    MV('Juno Ralts Veil', [{'graphic': ['Followers/RALTS', 0, 4, 0]}, {'opacity': 0}, 'through_on']),
    S('pfm_appear("Juno Ralts Veil", 24)\n(GameData::Species.play_cry(:RALTS) rescue nil)'),
    S('pfm_glow(30, 10, 14, 14, 10)'),
    MV('Warden Juno', ['turn_right']),
    P('JUNO', 'shocked', "...Oh. Hello. How long have you been in there?", 'question', 'Warden Juno'),
    P('JUNO', 'happy', "Since the Threshold, I think.", '', 'Warden Juno'),
    N('Juno', "Ilsa says Ralts can feel what you feel. So it's had a horrible week."),
    N('Juno', "Everyone stares at the veil. Nobody looks inside it."),
    N('Juno', "That's actually very clever of you."),
    MV('Warden Juno', ['turn_left']),
    P('JUNO', 'neutral', "They feel it when you're frightened, and they come closer instead of running away. That's backwards. I like it.", '', 'Warden Juno'),
    CH(["It's picked you.", '(Say nothing.)'], [
        [P('JUNO', 'happy', "Has it? ...Then you're Veil.", '', 'Warden Juno'),
         N('Juno', "I name things after where they hide. It's a system.")],
        [P('JUNO', 'happy', "You're right, it's not my decision.", '', 'Warden Juno'),
         MV('Warden Juno', ['turn_right']),
         N('Juno', "...Veil? Do you want to be Veil?"),
         MV('Juno Ralts Veil', ['dir_fix_on', {'jump': [0, 0]}, 'dir_fix_off']),
         MV('Warden Juno', ['turn_left']),
         N('Juno', "It's nodding. Or shivering. I'm counting it.")]], cancel=2),
    P('JUNO', 'sad', "Uncle Rowan's ring still won't talk to me.", '', 'Warden Juno'),
    N('Juno', "Maybe it's waiting for me to stop being scared."),
    N('Juno', "Maybe Veil can teach me how.")]
VEIL_ESTRANGED = [
    # (Juno sees you at the cloister door. She doesn't wave you over. She talks to the Ralts instead, too quietly to
    #  hear, and after a while you go.)
    moveto('player', 29, 14, 'right'), MV('Warden Juno', ['turn_up']),
    MV('Juno Ralts Veil', [{'graphic': ['Followers/RALTS', 0, 4, 0]}, {'opacity': 255}, 'through_on']),
    S('pfm_fade_in(30)'), {'wait': 30},
    MV('Warden Juno', ['turn_left']), {'wait': 40}, MV('Warden Juno', ['turn_right']),
    S('3.times { pbSEPlay("Voice - Juno", 35, 90); pbWait(0.7) }'), {'wait': 50},
    MV('player', ['turn_left', 'left', 'left'])]
VEIL = [
    S('pfm_fade_out(24)'),
    IF('pf_flag(:JUNO_ESTRANGED) == true', VEIL_ESTRANGED, VEIL_FULL),
    {'var': [STEP, 7]}]


# ============================================================================================ 344 Kaito, the colonnade
KAITO_ASK = [
    MV('Warden Kaito', ['face_player']),
    P('KAITO', 'neutral', "You. Sit.", '', 'Warden Kaito'),
    N('Kaito', "Tomorrow they'll ask the Wardens if anyone has anything to add."),
    N('Kaito', "Usually nobody does."),
    MV('Warden Kaito', ['turn_left']),
    P('KAITO', 'neutral', "Fifteen years ago I did something on the Sovereign's order.", 'dots', 'Warden Kaito'),
    N('Kaito', "Nobody knows. My Lucario knows. He could feel them."),
    N('Kaito', "I could say it. In the court. With him sitting there."),
    N('Kaito', "It would end things. It might end me."),
    MV('Warden Kaito', ['face_player']),
    N('Kaito', "You don't owe me an answer. I'm asking anyway. Should I?"),
    CH(['Say it.', "It isn't yours to carry alone. Not tomorrow."], [
        [S('pf_choose(:ch13_kaito, :encourage)'),
         P('KAITO', 'neutral', "...Right.", '', 'Warden Kaito'),
         MV('Warden Kaito', ['left', 'turn_right']),                                         # he stands
         N('Kaito', "A fist is a promise. Don't make one you won't keep.")],
        [S('pf_choose(:ch13_kaito, :spare)'),
         {'wait': 50},                                                                        # after a long time
         P('KAITO', 'neutral', "(after a long time) ...Maybe. Maybe not tomorrow.", '', 'Warden Kaito'),
         # (He doesn't look relieved. He looks like a man putting something heavy back on his shoulders.)
         MV('Warden Kaito', ['turn_up', 'wait 30', 'turn_left'])]], cancel=0)]
KAITO_TALK = [IF('$game_variables[@@CH13_STEP] == 7 && pf_choice(:ch13_kaito).nil?', KAITO_ASK, [
    IF('pf_choice(:ch13_kaito) == :encourage', [N('Kaito', "A fist is a promise. Don't make one you won't keep.")], [
        IF('pf_choice(:ch13_kaito) == :spare', [N('Kaito', "...Maybe. Maybe not tomorrow.")], [
            N('Kaito', "Provost Ilsa's waiting on the reading dais. Talk to me tonight.")])])])]

JUNO_TALK = [IF('$game_variables[@@CH13_STEP] >= 7', [N('Juno', "Maybe Veil can teach me how.")], [
    N('Juno', "I'm sitting by the cloister water trying to cut this speech down from eleven drafts. Go talk to Provost Ilsa up on the reading dais first.")])]

JAILER_TALK = [IF('$game_variables[@@CH13_STEP] >= 6 && $game_variables[@@CH13_STEP] <= 7 && pfm_has?(:WICKS_LETTER) == true && !pfm?(:wicks_letter_delivered)', [
    S('pbSEPlay("GUI storage pick up", 60, 100)'),
    N('Jailer', "From Brother Wick? ...I'll see he gets it. I'll read it first. I'm not a monster; I'm a jailer."),
    S('pfm_take(:WICKS_LETTER)\npfm_set(:wicks_letter_delivered)')], [
    N('Jailer', "These stone stairs drop down into the Sealed Stacks. The Concordance Original is kept under glass down there.")])]


ILSA_SIGRUN_CLASH = [
    MV('Sigrun (Hallway Clash)', ['face_player']),
    MV('Flygon (hallway)', show('Followers/FLYGON', 4) + ['through_on', 'step_anime_on'], wait=False),
    MV('Ilsa (hallway)', show('ILSA', 6) + ['through_on', 'turn_right']),
    S('Pokemon.play_cry(:FLYGON, 0, 75, 100) rescue nil'), {'wait': 12},
    S('Pokemon.play_cry(:HATTERENE, 0, 70, 105) rescue nil\npfm_flash(210, 230, 255, 8, 90)'), {'wait': 14},
    P('ILSA', 'deadpan', "Ashkaar's royal seat is empty for tomorrow's Tribunal, Lady Ashfall. Did your father forget to tell you he's boycotting the Accord?", '', 'Ilsa (hallway)'),
    MV('Sigrun (Hallway Clash)', ['turn_left']),
    P('SIGRUN', 'neutral', "I didn't ride through three days of mountain sleet on my father's orders, Provost Marr.", '', 'Sigrun (Hallway Clash)'),
    N('Sigrun', "I wear the Drake Seal. I'm here to check on Valen before seventy observers tear him apart in your glass dome tomorrow."),
    {'wait': 18},
    P('ILSA', 'angry', "\"Check on Valen.\" Listen to you. Even the way you stand outside his door sounds like him.", '', 'Ilsa (hallway)'),
    N('Ilsa', "Five years he wouldn't answer my letters from Lucent without an Accord clerk reading them first—yet every winter you were riding his courtyard in Crownhaven!"),
    P('ILSA', 'angry', "He taught you how to hold a Dragon, Sigrun. He taught me how to shut a door!", '', 'Ilsa (hallway)'),
    P('SIGRUN', 'angry', "Say true, Ilsa—do you honestly think I begged to be his understudy?!", '', 'Sigrun (Hallway Clash)'),
    N('Sigrun', "My own father calls me the Sovereign's collared hound in front of Wyrmrest's entire legion!"),
    N('Sigrun', "And yours? Your father spent five years drilling me on Accord law and never ONCE let me ask why his left sleeve is buttoned down to his knuckle—until I figured out he was measuring me for his coffin!"),
    {'wait': 30},
    P('ILSA', 'shocked', "...Measuring you? You know about his arm?!", '', 'Ilsa (hallway)'),
    P('SIGRUN', 'sad', "I know he's dying behind that grey glove, Ilsa. And I know the day he realized this ferry child might carry the Crown instead of me...", '', 'Sigrun (Hallway Clash)'),
    N('Sigrun', "I felt relief so ugly it made me sick to my stomach."),
    {'wait': 30},
    P('ILSA', 'sad', "...He still didn't call me inside when he arrived tonight.", '', 'Ilsa (hallway)'),
    P('SIGRUN', 'neutral', "He didn't call me inside either. Take the oath-letter—give it to him yourself, if you can stand opening his door.", '', 'Sigrun (Hallway Clash)'),
    S('pbSEPlay("GUI storage put down", 70, 95)'), {'wait': 14},
    MV('Sigrun (Hallway Clash)', ['face_player', 'wait 16', 'through_on', 'down', 'down', 'down', {'opacity': 0}], wait=False),
    MV('Flygon (hallway)', ['through_on', 'down', 'down', 'down', {'opacity': 0}]),
    {'wait': 18},
    S('pfm_face("Ilsa (hallway)", :player)'),
    P('ILSA', 'neutral', "...Don't say a word, \\PN. Go find Juno in the Cloister Garden. She needs someone who actually knows how to listen.", '', 'Ilsa (hallway)'),
    MV('Ilsa (hallway)', ['through_on', 'up', 'up', {'opacity': 0}]),
    S('pfm_set(:ch13_ilsa_sigrun_clash, true)'),
    {'selfswitch': ['A', True]}]


def events_344():
    return [at(ev('Veil (cloister)', page([]), page(VEIL, cond=V(6), trigger='autorun'), page([], cond=V(7))), 0, 0),
            at(ev('Mindscape (after)', page([]), page(MIND_AFTER, cond=V(5, self='A'), trigger='autorun'), page([], cond=V(6))), 1, 0),
            at(ev('Sigrun (Hallway Clash)',
                  page([], through=True),
                  page(ILSA_SIGRUN_CLASH, 'SIGRUN', 'down', cond=V(7)),
                  page([], cond={'self': 'A'}, through=True),
                  page([], cond=V(8), through=True)), 20, 15),
            walk_on('Flygon (hallway)', 21, 15),
            walk_on('Ilsa (hallway)', 19, 15)]


def pages_344(spec):
    g = {e['name']: e for e in spec['events']}
    gr = lambda n: (g[n]['pages'][0].get('graphic') or {}) if g.get(n, {}).get('pages') else {}
    il, ju, ka, ja = gr('Provost Ilsa Marr'), gr('Warden Juno'), gr('Warden Kaito'), gr('Undercroft Jailer')
    return {
        'Provost Ilsa Marr': [page(ilsa_desk(), il.get('sprite', 'ILSA'), il.get('dir', 'down'))],
        'Warden Juno': [page(JUNO_TALK, ju.get('sprite', 'JUNO'), ju.get('dir', 'up'))],
        'Warden Kaito': [page(KAITO_TALK, ka.get('sprite', 'KAITO'), ka.get('dir', 'left'))],
        'Undercroft Jailer': [page(JAILER_TALK, ja.get('sprite', 'trainer_WARDGUARD'), ja.get('dir', 'down'))],
    }


# ============================================================================================ 354 Gym 12, Ilsa
ILSA_ARENA = 'Warden Ilsa Marr'
G12_WIN = [
    P('ILSA', 'neutral', "...Quiet, for once.", '', ILSA_ARENA),
    N('Ilsa', "Your thoughts were very loud. I liked them."),
    N('Ilsa', "The CANDOUR BADGE. It means you can't lie to Lucent."),
    N('Ilsa', "Nobody can; the badge just admits it."),
    S('Prismfall.award_badge(pfm_gym(:LEADER_ILSA))'),
    S('pbSEPlay("Ring Glass Harmonic", 90, 100)\npfm_glow(40, 50, 80, 14, 10)'),
    S('pbReceiveItem(:TM29)'),
    P('ILSA', 'sad', "Now. The seal.", '', ILSA_ARENA),
    N('Ilsa', "Come to the Reading Hall when you're ready. I won't enjoy it."),
    S('$game_variables[@@CH13_STEP] = 5 if $game_variables[@@CH13_STEP] < 5'),
    {'selfswitch': ['A', True]}]
G12_FIGHT = [
    IF('$game_variables[@@CH13_STEP] < 4', [N('Ilsa', "You're thinking very loudly. Please stop.")], [
        IF('pfm?(:ch13_g12_tried)', [N('Ilsa', "Don't mistake that for mercy. Shall we?")], [
            # (A round room with no corners. The walls are mirrors. In every one, the room is slightly different.)
            S('pfm_glow(20, 40, 60, 20, 10)'), S('pbSEPlay("Ring Glass Harmonic", 50, 70)'),
            MV('player', ['turn_left', 'wait 8', 'turn_right', 'wait 8', 'turn_up']),
            P('ILSA', 'neutral', "The arena reshapes itself to what you remember.", '', ILSA_ARENA),
            N('Ilsa', "I don't choose what it shows. You do."),
            N('Ilsa', "The truth is a weapon. I've kept it sheathed for ten years."),
            N('Ilsa', "Don't mistake that for mercy. Shall we?")]),
        S('pfm_set(:ch13_g12_tried)'),                         # Hush's line: PrismfallSpeech::BARKS (Z-Power 006)
        IF('Prismfall.gym_battle(pfm_gym(:LEADER_ILSA), double: false) == true', G12_WIN)])]


# ============================================================================================ 341 the bench: morning
WAKE = [
    S('pfm_fade_out(30)'), {'heal': 0},
    S('pfm_set(:ch13_court, 1)'),
    moveto('player', 3, 12, 'up'),
    S('pfm_tone(30, 26, 20, 0, 0)'), S('pfm_fade_in(40)'),                                 # morning, white through the panes
    S('4.times { |i| pbSEPlay("Anim/HealBell", 60, 50 + (i % 2) * 6); pbWait(0.7) }'),    # the Glass Court's bells
    {'wait': 20},
    S('pfm_fade_out(30)'),
    to(COURT_MAP, 15, 11, 'up')]
BENCH_REST = [S('if pbConfirmMessage(_INTL("A quiet cushioned alcove for visiting scholars. Take a short breather here?"))\n'
                '  pbFadeOutIn { $player.heal_party if $player }\n'
                '  pbMessage(_INTL("You and your Pokémon feel refreshed and calm."))\nend')]
BENCH = [IF('$game_variables[@@CH13_STEP] == 7 && pfm_get(:ch13_court).to_i == 0', [
    IF('pf_choice(:ch13_kaito).nil?', ["Kaito is still waiting in the Athenaeum's cloister colonnade."], [
        IF('pbConfirmMessage(_INTL("The Tribunal convenes in the morning. Rest until dawn?")) == true', WAKE)])], BENCH_REST)]


# ============================================================================================ 953 the Glass Court
COURT = {   # name: (sheet, x, y, dir)   the PC stands at the witness rail (15, 11); 953 keeps the dais of the old set
    'Valen (court)': ('VALEN', 13, 6, 2), 'Ilsa (court)': ('ILSA', 15, 7, 2), 'Clerk (court)': ('NPC 22', 11, 9, 2),
    'Rowan (court)': ('ROWAN', 13, 10, 8), 'Guard (court) 1': ('trainer_WARDGUARD', 12, 10, 8),
    'Guard (court) 2': ('trainer_WARDGUARD', 14, 10, 8),
    'Juno (court)': ('JUNO', 8, 13, 6), 'Kaito (court)': ('KAITO', 8, 14, 6), 'Celestine (court)': ('CELESTINE', 8, 15, 6),
    'Sigrun (court)': ('SIGRUN', 8, 16, 6),
    'Ellery (court)': ('trainer_CANTOR', 16, 15, 8), 'Chorister (court) 1': ('trainer_CANTOR', 15, 16, 8),
    'Chorister (court) 2': ('trainer_CANTOR', 16, 16, 8), 'Chorister (court) 3': ('trainer_CANTOR', 17, 16, 8),
    'Ossarian (court)': ('trainer_GENTLEMAN', 18, 13, 4), 'Thane observer (court)': ('NPC 26', 19, 14, 4),
    'Dominar envoy (court)': ('NPC 20', 18, 15, 4),
    'Lawyer (court) 1': ('trainer_MERIDIAN_AGENT_M', 19, 12, 4), 'Lawyer (court) 2': ('trainer_MERIDIAN_AGENT_M', 20, 12, 4),
    'Press (court)': ('NPC 14', 21, 14, 4), 'Grey hat (court)': ('NPC 12', 19, 16, 4)}
COURT_EXTRA = [('Sharpedo (court)', 15, 13), ('Ralts (court)', 9, 14), ('Lucario (court)', 7, 14)]

SESSION = [
    # (The Glass Court: a round chamber under a dome of clear glass, with the upside-down city hanging in the sky
    #  beyond it. Tiers of benches. At the top, on a white chair, Valen, in his white coat with one glove on. Beside him,
    #  lower, Ilsa, earmuffs on, hosting.)
    pan(8, 4, 3), S('pfm_glow(10, 24, 40, 20, 16)'), {'wait': 30},
    # (The Wardens' row: Juno with a Ralts in her veil, Kaito with his wraps on, Celestine smiling at nothing, others.
    #  The kings' gallery: two thrones empty, Isenmar's and Ashkaar's, with junior observers at the back rail behind
    #  them; the Ossarian's full. Meridian's lawyers. The press. Hierophant Ellery of the Prism Choir, in white and
    #  gold, with a row of white-robed Accord choristers behind her.)
    S('pfm_pan_home(20)'), pan(4, 4, 3), {'wait': 24}, S('pfm_pan_home(16)'), pan(6, 4, 3), {'wait': 24},
    S('pfm_pan_home(20)'),
    # (In the dock, in chains, a gaunt man with a grey-shot beard. His right hand is wrapped, and where the wrapping
    #  ends the skin is marked with a branching pattern like lightning. Rowan Ashby.)
    S('pbSEPlay("Anim/metal", 50, 60)'), {'wait': 30},
    {'var': ['ROWAN_STATUS', 2]},
    gavel(2),
    N(CLERK, "The Accord's tribunal is in session."),
    N(CLERK, "The Sovereign presides. The Provost of Lucent hosts."),
    N(CLERK, "Witnesses will swear."),
    MV('Clerk (court)', ['through_on', 'down 6', 'left 2', 'turn_left']),                    # to the Wardens' row
    P('CELESTINE', 'happy', "(when the clerk comes to her) I can't lie anyway. It'd be rude to pretend.", '', 'Celestine (court)'),
    MV('Clerk (court)', ['right 2', 'up 6', 'turn_down', 'through_off']),
    P('VALEN', 'neutral', "Rowan Ashby. Warden of the Meadow Plate.", '', 'Valen (court)'),
    N('Valen', "You stand accused of the masked attacks on the Saltmere Pageant, the Ironreach Conclave and the Accord's peace."),
    N('Valen', "Have you anything to say?"),
    MV('Rowan (court)', [{'jump': [0, 0]}]), S('pbSEPlay("Anim/metal", 70, 50)'),           # as far as the chain lets him
    P('ROWAN', 'neutral', "(standing as far as the chain lets him) I wanted to pull the nails.", '', 'Rowan (court)'),
    N('Rowan', "I was wrong about how."),
    N('Rowan', "I was not wrong about why."),
    IF('pfm?(:wicks_letter_delivered)', [
        MV('Rowan (court)', ['turn_left']),
        P('ROWAN', 'sad', "(to the Wardens' row, quieter) Wick says the faithful are fed. Tell him I read it. Tell him twice.", '', 'Rowan (court)'),
        MV('Rowan (court)', ['turn_up'])]),
    # (Juno doesn't look at him. Her hands are white on the speech in her lap.)
    MV('Juno (court)', ['turn_down']), {'wait': 40}]
MARROWGATE = [
    N(CLERK, "Does any Warden wish to add to the record?"),
    {'wait': 40},
    S('pbSEPlay("Glitch Tear Static", 70, 95)\n3.times { pbSEPlay("Anim/Knock", 80, 65); pbWait(0.32) }'), {'wait': 14},
    N('Audio-Crystal (AF 285)', "PLEASE! CAPTAIN! MY DAUGHTER'S STILL BREATHING—OPEN THE GATE—!"),
    N('Audio-Crystal (AF 285)', "...Sovereign's seal holds! Weld the latch! Weld it shut!"),
    S('pfm_cast({ "Lucario (court)" => ["Followers/LUCARIO", 9, 14, 6] })\npfm_flash(80, 160, 255, 10, 140)\n(Pokemon.play_cry(:LUCARIO) rescue nil)'),
    MV('Lucario (court)', [{'jump': [0, 0]}, 'turn_up']), {'wait': 16},
    P('JUNO', 'shocked', "...Kaito? No—Warden Kaito?!", 'exclaim', 'Juno (court)'),
    MV('Kaito (court)', ['through_on', 'right', 'right', 'turn_up', 'through_off']),
    P('KAITO', 'sad', "Turn the crystal off. You don't need a recording. I remember every single knock.", '', 'Kaito (court)'),
    P('KAITO', 'sad', "Marrowgate. Autumn, AF 285. Seventy-four citizens inside the stone perimeter when the Bleed veil closed.", '', 'Kaito (court)'),
    N('Kaito', "The courier brought Sovereign Valen's white wax seal at dusk: \"Seal the iron gate before the fracture reaches Elowen's highway. Let nothing cross out.\""),
    N('Kaito', "My orders. My unit. My hands on the iron crossbar."),
    S('pbSEPlay("GUI storage pick up", 70, 95)'), {'wait': 18},
    P('KAITO', 'sad', "Every rookie in my dojo thinks I took this scar fighting a wild Magmortar on the cliffs.", '', 'Kaito (court)'),
    N('Kaito', "Ten seconds after my men finished welding the iron latch red-hot... my old partner Lucario howled—because he could still feel living Auras pounding on the far side of the bars."),
    P('KAITO', 'crying', "I couldn't stand it. I dropped my cloak, grabbed the red-hot iron bare-handed, and threw my jaw and shoulder against that welded gate trying to pry it back open!", '', 'Kaito (court)'),
    N('Kaito', "Ten seconds too late. The iron held. And the knocking stopped before midnight."),
    N('Kaito', "That's why my new Riolu couldn't bear the sound of an iron latch. He felt it in my hands from the day he hatched."),
    S('pfm_face("Valen (court)", "Kaito (court)")'), {'wait': 50}, MV('Valen (court)', ['turn_down']), {'wait': 36},
    P('ILSA', 'shocked', "...Father? You signed that order? You watched him carry it alone for fifteen years?!", 'exclaim', 'Ilsa (court)'),
    P('SIGRUN', 'sad', "...Say true, Valen. Tell this hall it wasn't your seal!", '', 'Sigrun (court)'),
    {'wait': 40},
    S('pbSEPlay("Crowd gasp", 85, 100)'),
    MV('Thane observer (court)', [{'jump': [0, 0]}, 'turn_up'], wait=False),
    MV('Dominar envoy (court)', ['turn_down', 'turn_up', 'turn_down', 'turn_up'], wait=False),
    S('3.times { pbSEPlay("GUI storage pick up", 40, 160); pbWait(0.2) }'),
    S('pf_emote("Clerk (court)", :exclaim)'),
    gavel(3),
    N(CLERK, "ORDER—"),
    MV('Kaito (court)', ['through_on', 'left', 'left', 'turn_right', 'through_off']),
    MV('Lucario (court)', ['through_on', 'left', 'left', 'turn_right', 'through_off'])]
TOLD = [MV('player', ['up']), murmur(4), {'wait': 30}, MV('player', ['down', 'turn_up'])]
TESTIMONY = [
    N(CLERK, "The court calls the Unimprinted witness."),
    N(CLERK, "You were at the Saltmere Pageant. At Ironreach, in the Pit."),
    N(CLERK, "You saw the mask break. Tell the court what this man is."),
    S('pfm_face("Juno (court)", :player)'), {'wait': 30},                                   # Juno looks at you
    CH(['Condemn him.', 'Plead for mercy.', 'Refuse to testify.'], [
        [S('pf_choose(:ch13_rowan_testimony, :condemn)')] + TOLD + [
            # (You tell them about the Pageant's panic, the Conclave's dead, the glass at Ironreach. All of it true.)
            P('VALEN', 'neutral', "The Pale Gaol. For the rest of his natural life.", '', 'Valen (court)'),
            N('Valen', "The court will seal the sentence at the evening session."),
            # (Juno stands up in the Wardens' row and walks out of the court without a word. The Ralts in her veil
            #  looks back at you over her shoulder.)
            S('pfm_cast({ "Ralts (court)" => ["Followers/RALTS", 8, 13, 2] })\npfm_event("Ralts (court)").opacity = 0'),
            MV('Juno (court)', ['through_on', 'down', 'down', 'down', 'down'], wait=False),
            MV('Ralts (court)', [{'opacity': 255}, 'through_on', 'down', 'down', 'down', 'turn_right', 'wait 24', 'down', {'opacity': 0}]),
            MV('Juno (court)', ['down', 'down', {'opacity': 0}])],
        [S('pf_choose(:ch13_rowan_testimony, :mercy)')] + TOLD + [
            # (You tell them about Phantump at Tidewatch Station, about the mask cracking because he put himself
            #  between a child and the glass, about "everything that grows must be allowed to die".)
            {'wait': 40}, S('pfm_face("Valen (court)", "Ilsa (court)")'), {'wait': 40}, MV('Valen (court)', ['turn_down']),
            P('VALEN', 'neutral', "(after a long pause, and a look at Ilsa, who gives nothing back) House arrest. In Verdance.", '', 'Valen (court)'),
            N('Valen', "In the custody of the Warden of the Meadow Plate."),
            N('Valen', "To be sealed at the evening session."),
            S('pf_emote("Juno (court)", :exclaim)'), {'wait': 30}],                          # both hands over her mouth
        [S('pf_choose(:ch13_rowan_testimony, :refuse)'),
            # (You say you won't. The clerk asks twice. You say it twice.)
            S('pf_headshake(:player) rescue nil'), {'wait': 16},
            S('pbSEPlay("Voice - Player", 40, 90)'), {'wait': 30},
            MV('Clerk (court)', ['turn_right']), S('pbSEPlay("Voice - Player", 60, 110)'), {'wait': 20},
            S('pf_headshake(:player) rescue nil'), {'wait': 20},
            S('pbSEPlay("Voice - Player", 60, 110)'), {'wait': 20},
            S('pf_headshake(:player) rescue nil'), MV('Clerk (court)', ['turn_down']),
            P('VALEN', 'neutral', "The court notes the witness's silence.", '', 'Valen (court)'),
            {'wait': 50},                                                                    # (A pause.)
            N('Valen', "Sentence will be pronounced at the evening session."),
            # (Juno never asks you why. Not today, not ever.)
            S('pfm_face("Juno (court)", :player)'), {'wait': 30}, MV('Juno (court)', ['turn_down']), {'wait': 30}]],
       cancel=0),
    court(2)]
KROLL_WIN = [
    P('KROLL', 'smug', "(as the guards close in) Inquiry. There'll be an inquiry. You'll see.", '', 'Grey hat (court)'),
    # (A smoke pellet. When it clears, there's a broken window high in the dome and a grey hat on the floor.)
    S('pbSEPlay("Anim/Smokescreen", 90, 80)\npfm_glow(70, 70, 76, 10, 24)'),
    MV('Grey hat (court)', [{'opacity': 0}], wait=False), MV('Sharpedo (court)', [{'opacity': 0}]),
    S('pbSEPlay("Mirror Crack", 50, 130)'), pan(8, 4, 4), {'wait': 30}, S('pfm_pan_home(20)')]
KROLL_LOSE = [   # (LOSE: whiteout to 341; the court restarts at the evidence, the testimony kept.)
    S('pfm_fade_out(30)'), {'heal': 0}, to(341, 3, 12, 'up'), S('pfm_fade_in(30)')]
EVIDENCE = [
    N(CLERK, "Has the witness any further evidence for the record?"),
    # (You put the comm-device on the rail. The brass radio-box from the Ironreach Pit, with MERIDIAN SPECIAL ACCOUNTS
    #  under its sunburst. Beside it, the Splitter casing from Skyreach.)
    MV('player', ['up']), S('pbSEPlay("GUI storage put down", 80, 80)'), {'wait': 20},
    S('pbSEPlay("GUI storage put down", 80, 110)'), MV('player', ['down', 'turn_up']),
    # (Ilsa takes her earmuffs off. The whole court goes quiet, the way a room goes quiet when someone opens a window
    #  in winter.)
    MV('Ilsa (court)', ['turn_left', 'wait 8', 'turn_down']), S('pbBGMFade(1.5)'),
    S('pfm_tone(-20, -6, 24, 40, 30)'), {'wait': 40},
    P('ILSA', 'neutral', "(not loudly; everybody hears it) Someone in this room recognises that box.", '', 'Ilsa (court)'),
    S('pfm_face("Ilsa (court)", "Grey hat (court)")'),
    N('Ilsa', "Someone in the public gallery. Third row. Grey hat."),
    P('ILSA', 'angry', "Sable is Sabine Kroll. Meridian Special Accounts.", '', 'Ilsa (court)'),
    N('Ilsa', "She cracked Lumen's Plate. She set the Ironreach charges."),
    N('Ilsa', "She bombed Skyreach. On orders."),
    # (Uproar. In the third row of the public gallery, a woman in a grey hat stands up, takes it off, and shakes out
    #  her hair. She is smiling.)
    S('pbSEPlay("Anim/Uproar", 80, 100)'), {'wait': 20},
    MV('Grey hat (court)', ['turn_up', 'wait 10', {'graphic': ['KROLL', 0, 4, 0]}, 'turn_left', 'wait 6', 'turn_down', 'turn_left']),
    P('KROLL', 'happy', "Light for everyone, right?", '', 'Grey hat (court)'),
    N('Kroll', "...Oh, never mind. You're no fun any more, Provost."),
    # (She vaults the rail into the well of the court. Accord guards go for her. A Sharpedo comes out of a ball
    #  between them.)
    S('pbSEPlay("Player jump", 90, 100)'),
    MV('Grey hat (court)', ['through_on', {'jump': [-3, -3]}, 'turn_left']),
    MV('Guard (court) 2', ['through_on', 'down', 'down', 'turn_right'], wait=False),
    S('pbSEPlay("Battle throw", 90, 100)'), {'wait': 8},
    S('pfm_cast({ "Sharpedo (court)" => ["Followers/SHARPEDO", 15, 13, 4] })\n(GameData::Species.play_cry(:SHARPEDO) rescue nil)\npfm_flash(220, 245, 255, 6, 120)'),
    {'wait': 20},
    IF('pfm_ch13_kroll == true', KROLL_WIN, KROLL_LOSE)]
CASING = [
    N(CLERK, "Has the witness any further evidence for the record?"),
    # (You put the Splitter casing on the rail. It's circumstantial. The Meridian lawyers say so, at length.)
    MV('player', ['up']), S('pbSEPlay("GUI storage put down", 80, 90)'), MV('player', ['down', 'turn_up']),
    MV('Lawyer (court) 1', ['through_on', 'left', 'turn_left'], wait=False), murmur(6, 'Voice - Quent'),
    MV('Lawyer (court) 1', ['right', 'turn_left', 'through_off']), {'wait': 20},
    court(3), S('pfm_set(:ch13_corridor)'),
    S('pfm_fade_out(30)'), to(343, 21, 10, 'down')]
EVIDENCE_PART = [IF('pf_flag(:IRONREACH_EVIDENCE) == true', EVIDENCE + [
    IF('pfm_get(:ch13_court).to_i == 2 && $game_map.map_id == %d' % COURT_MAP, [court(3), S('pfm_fade_out(30)'), to(343, 21, 10, 'down')])],
    CASING)]
CAST_IN = [
    S('pfm_fade_out(0)'),
    cast(COURT),
    S('pfm_event("Juno (court)").opacity = 0 if pf_choice(:ch13_rowan_testimony) == :condemn && pfm_get(:ch13_court).to_i == 2'),
    moveto('player', 15, 11, 'up'), S('$game_player.center($game_player.x, $game_player.y)')]
TRIBUNAL = [IF('pfm_get(:ch13_court).to_i == 1 || pfm_get(:ch13_court).to_i == 2', CAST_IN + [
    S(COURT_TONE % 40),
    IF('pfm_get(:ch13_court).to_i == 1', SESSION + [IF('pf_choice(:ch13_kaito) == :encourage', MARROWGATE)] + TESTIMONY),
    ] + EVIDENCE_PART, [{'erase': True}])]

FAULT = [IF('pfm_get(:ch13_court).to_i == 4', CAST_IN + [
    S('pfm_event("Juno (court)").opacity = 255\npfm_event("Grey hat (court)").opacity = 0 if pf_flag(:IRONREACH_EVIDENCE)'),   # Kroll got away
    S(EVENING % 40),
    # (The evening session. Rowan back in the dock. Valen in the white chair, the seal in his gloved hand, about to
    #  speak.)
    pan(8, 4, 3), {'wait': 40},
    # (The water in the court's carafes shivers. Then the benches. Then the floor.)
    S('pbSEPlay("Ring Glass Harmonic", 40, 180)'), {'wait': 20},
    S('pfm_shake(1, 20, 20)\npbSEPlay("Anim/Earth4", 40, 120)'), {'wait': 24},
    S('pfm_shake(2, 20, 24)\npbSEPlay("Anim/Earth4", 60, 100)'), {'wait': 24},
    S('pfm_pan_home(16)'),
    # (Far away, under everything, something starts. A hum, low and enormous, like eighteen notes played at once by
    #  somebody who doesn't know music.)
    S('pbSEPlay("Void Eat Bass Implosion", 80, 50)\npbSEPlay("Prism Arena Swell", 70, 40)'), {'wait': 50},
    MV('Valen (court)', ['turn_up']), S('pf_emote("Juno (court)", :exclaim)'),
    # (Under your collar, the colourless scar burns so hot it hurts, and you put your hand over it.)
    S('pfm_scar(2)'), MV('player', ['turn_down', 'wait 6', 'turn_up']),
    # SCREEN SHAKE (long).
    S('pfm_shake(7, 22, 70)\npbSEPlay("Mining collapse", 90, 70)'), {'wait': 40},
    # (The dome's glass cracks, in one long line, then a hundred, and comes down in a slow, glittering rain.)
    S('pfm_glass_rain(3.2)'),
    S('pbSEPlay("Crowd gasp", 90, 80)'),
    # (The floor of the Glass Court tilts, and the middle of it goes, into the dark undercroft below, and the water
    #  comes up through it, black and fast.)
    S('pfm_shake(5, 20, 40)\npbSEPlay("Mining collapse", 100, 50)'),
    MV('Rowan (court)', ['through_on', {'jump': [0, 1]}, {'opacity': 0}], wait=False),
    MV('Guard (court) 1', ['through_on', {'jump': [-1, 1]}, {'opacity': 0}], wait=False),
    MV('Guard (court) 2', ['through_on', {'jump': [1, 1]}, {'opacity': 0}], wait=False),
    MV('player', ['through_on', {'jump': [-1, 1]}, 'through_off']),
    S('pbSEPlay("Anim/Water3", 100, 60)'), S(DARKWATER % 20),
    S('Prismfall.checkpoint'),
    court(5), S('pfm_fade_out(20)'), to(UNDER_MAP, 16, 15, 'up')], [{'erase': True}])]


def events_953():
    out = [at(ev('Glass Court', page([]), page(TRIBUNAL, cond=V(7), trigger='autorun'),
                 page(FAULT, cond=V(8), trigger='autorun'), page([], cond=V(9))), 0, 0)]
    for n, (_s, x, y, _d) in COURT.items():
        out.append(walk_on(n, x, y))
    for n, x, y in COURT_EXTRA:
        out.append(walk_on(n, x, y))
    return out


# ============================================================================================ 343 the hour after / doors
CORRIDOR = [
    # (Later, in a corridor, Ilsa stops you with a hand on your sleeve, her earmuffs off.)
    S('pfm_cast({ "Ilsa (corridor)" => ["ILSA", 21, 9, 2] })\npfm_event("Ilsa (corridor)").opacity = 0'),
    S('pfm_appear("Ilsa (corridor)", 14)'),
    MV('player', ['turn_up']),
    P('ILSA', 'neutral', "(very low) The woman in the grey hat, third row.", '', 'Ilsa (corridor)'),
    N('Ilsa', "Sable. Sabine Kroll, Meridian. I read it straight out of her."),
    N('Ilsa', "And I can't say it in there, because a Provost's reading isn't evidence without something to hang it on."),
    N('Ilsa', "Keep that casing. Somebody will believe it, one day."),
    S('pfm_vanish("Ilsa (corridor)", 16)')]
VOSS_SCREENS = [   # Voss on every screen (the hour after; the Tribunal Ward's screens)
    MV('player', ['through_on', 'down', 'down', 'down', 'down', 'down', 'left', 'left', 'through_off', 'turn_left']),
    S('pfm_screens(2)'), S('pbSEPlay("Glitch Tear Static", 50, 90)'), {'wait': 12},
    P('VOSS', 'sad', "If any Meridian contractor acted outside the law, they acted alone. I am appalled.", '', 'Accord Broadcast Screen 2'),
    N('Voss', "I've ordered a full inquiry. The Fellowship will cooperate in every way."),
    'MERIDIAN APPROVAL +4 · "DIRECTOR\'S CANDOUR PRAISED"',
    {'switch': ['CH13_TRIBUNAL_DONE', True]}, {'var': [STEP, 8]}]
HOUR_AFTER = [IF('pfm_get(:ch13_court).to_i == 3', [
    S('pfm_fade_in(30)'),
    IF('pfm?(:ch13_corridor)', CORRIDOR),
    S('pbBGMFade(1.0)')] + VOSS_SCREENS + [S('$game_map.autoplay')], [{'erase': True}])]


# the Glass Court Rotunda Doors keep Gemini's three texts; at CH13_STEP 7 after a lost Kroll fight they take you back to
# the evidence, at 8 to the evening session
GEMINI_DOORS = [{'script': 'if $game_switches[137]\n  pbMessage(_INTL("THE GLASS COURT ROTUNDA — The great glass dome overhead stands spider-webbed with fractures from the Fault. Accord bailiffs are clearing shattered panes from the steps."))\nelsif $game_variables[134].to_i == 7\n  pbMessage(_INTL("THE GLASS COURT ROTUNDA — The gallery doors gleam beneath the clear glass dome. Within, eighteen choristers wait behind Sovereign Valen\'s white chair."))\n  pbMessage(_INTL("(Court Bailiff: \'Witnesses and Wardens are taking their seats — the tribunal docket is set for morning!\')"))\nelse\n  pbMessage(_INTL("THE GLASS COURT ROTUNDA — Accord High Tribunal Chamber. Presiding: Sovereign Valen. Hosting: Provost Ilsa Marr."))\nend'}]
DOORS = [IF('$game_variables[@@CH13_STEP] == 7 && pfm_get(:ch13_court).to_i == 2', [
    S('pbSEPlay("Door enter", 80, 90)'), S('pfm_fade_out(20)'), to(COURT_MAP, 15, 11, 'up')], [
    IF('$game_variables[@@CH13_STEP] == 8 && pfm_get(:ch13_court).to_i < 4', [
        S('pbSEPlay("Door enter", 80, 90)'), court(4), S('pfm_fade_out(24)'), to(COURT_MAP, 15, 11, 'up')],
        GEMINI_DOORS)])]


def events_343():
    return [at(ev('The hour after', page([]), page(HOUR_AFTER, cond=V(7), trigger='autorun'), page([], cond=V(8))), 0, 0),
            walk_on('Ilsa (corridor)', 22, 9)]


# ============================================================================================ 954 the undercroft
UNDER = {'Rowan (undercroft)': ('ROWAN', 8, 17, 6), 'Marchetti (undercroft)': ('MARCHETTI', 24, 17, 4),
         'Manectric (undercroft)': ('Followers/MANECTRIC', 25, 18, 4), 'Wick (undercroft)': ('WICK', 16, 9, 2),
         'Faithful (undercroft) 1': ('trainer_HOLLOW_GRUNT_M', 15, 8, 2), 'Faithful (undercroft) 2': ('trainer_HOLLOW_GRUNT_F', 17, 8, 2),
         'Faithful (undercroft) 3': ('trainer_HOLLOW_GRUNT_M', 16, 8, 2)}
UNDER_LATE = [('Trooper (undercroft) 1', 15, 27), ('Trooper (undercroft) 2', 17, 27), ('Juno (undercroft)', 16, 27)]
FAULT_ROWAN = [
    S('pf_choose(:ch13_fault, :rowan)'),
    # (Your Pokemon at the chain, all of them, and it gives. Rowan comes up out of the water gasping. Wick's people
    #  reach out from the stair and pull him across.)
    MV('player', ['through_on', 'down 2', 'left 7', 'turn_left', 'through_off']),
    S('pbSEPlay("Battle ball drop", 80, 100)\n($player.party.each_with_index { |pk, i| (GameData::Species.play_cry(pk.species) rescue nil) if i < 3; pbWait(0.3) } rescue nil)'),
    S('3.times { pbSEPlay("Anim/metal", 90, 70); pfm_shake(2, 20, 6); pbWait(0.35) }'),
    S('pbSEPlay("Anim/Vice Grip", 90, 80)'),
    MV('Rowan (undercroft)', [{'jump': [0, 0]}]), S('pbSEPlay("Anim/Water1", 90, 70)'),
    MV('Rowan (undercroft)', ['through_on', 'right 7', 'up 6', 'turn_down']),
    MV('Faithful (undercroft) 3', ['down'], wait=False),
    # (Behind you, Directorate troops in the doorway hauling the brass ring up, together, too slowly. When they get
    #  Marchetti out she can't stand. She looks at you once, across the water. Nothing in her face at all.)
    MV('player', ['turn_right']), pan(6, 10, 5),
    S('pfm_cast({ "Trooper (undercroft) 1" => ["trainer_MERIDIAN_DIRECTORATE", 23, 18, 6], '
      '"Trooper (undercroft) 2" => ["trainer_MERIDIAN_DIRECTORATE", 23, 16, 6] })'),
    S('3.times { pbSEPlay("Strength push", 70, 60); pbWait(0.8) }'),
    MV('Marchetti (undercroft)', ['through_on', 'left', 'through_off']),
    S('pfm_face("Marchetti (undercroft)", :player)'), {'wait': 60},
    S('pfm_pan_home(20)'), MV('player', ['turn_up']), pan(8, 4, 4),
    # (Rowan, on the far stair, soaked, before Wick's people pull him away into the dark of the undercroft tunnels:)
    P('ROWAN', 'neutral', "Ask the Drowned Crown.", '', 'Rowan (undercroft)'),
    N('Rowan', "It's awake now. So are you."),
    MV('Rowan (undercroft)', ['up', 'up', {'opacity': 0}], wait=False),
    MV('Wick (undercroft)', ['through_on', 'up', 'up', {'opacity': 0}], wait=False),
    MV('Faithful (undercroft) 1', ['through_on', 'up', 'up', {'opacity': 0}], wait=False),
    MV('Faithful (undercroft) 2', ['through_on', 'up', 'up', {'opacity': 0}], wait=False),
    MV('Faithful (undercroft) 3', ['through_on', 'up', 'up', 'up', {'opacity': 0}]),
    S('pfm_pan_home(20)'),
    {'var': ['ROWAN_STATUS', 3]}]
FAULT_MARCHETTI = [
    S('pf_choose(:ch13_fault, :marchetti)'),
    # (You and your Pokemon get under the brass ring, and push, and it lifts a foot, and Marchetti drags herself out
    #  from under it on her elbows.)
    MV('player', ['through_on', 'down 2', 'right 7', 'turn_right', 'through_off']),
    S('pbSEPlay("Battle ball drop", 80, 100)'),
    S('3.times { pbSEPlay("Strength push", 90, 70); pfm_shake(2, 20, 8); pbWait(0.6) }'),
    MV('Marchetti (undercroft)', ['through_on', 'wait 20', 'down', 'through_off', 'turn_left']),
    # (When you turn round, the dock is under water. All of it. The chain is still taut.)
    MV('player', ['turn_left']), pan(4, 8, 4),
    S('pbSEPlay("Anim/Water3", 80, 50)'), S('pfm_vanish("Rowan (undercroft)", 30)'), {'wait': 40},
    # (Wick's people go in after him. It takes them a long time. When they bring him up the stair, he isn't moving.)
    S('pfm_pan_home(16)'), pan(8, 4, 4),
    MV('Faithful (undercroft) 1', ['through_on', 'down', 'down', 'down', {'opacity': 0}], wait=False),
    MV('Faithful (undercroft) 2', ['through_on', 'down', 'down', 'down', {'opacity': 0}], wait=False),
    MV('Wick (undercroft)', ['through_on', 'down', 'down', 'down', {'opacity': 0}]),
    S('5.times { pbSEPlay("Anim/Water1", 60, 60); pbWait(0.9) }'), {'wait': 60},
    S('pfm_cast({ "Rowan (undercroft)" => ["ROWAN", 16, 10, 4] })'),
    MV('Rowan (undercroft)', ['dir_fix_on', {'opacity': 200}]),
    MV('Wick (undercroft)', [{'opacity': 255}, 'turn_down'], wait=False),
    MV('Faithful (undercroft) 1', [{'opacity': 255}], wait=False), MV('Faithful (undercroft) 2', [{'opacity': 255}]),
    {'wait': 40}, S('pfm_pan_home(16)'),
    # (Juno comes down the broken steps from the court, and sees, and stops.)
    S('pfm_cast({ "Juno (undercroft)" => ["JUNO", 16, 26, 8] })'),
    MV('Juno (undercroft)', ['through_on', 'up', 'up', 'up', 'up', 'up', 'up', 'up', 'turn_up', 'through_off']),
    {'wait': 30},
    P('JUNO', 'crying', "(not loudly) Uncle Rowan.", '', 'Juno (undercroft)'),
    MV('player', ['turn_right']),
    P('MARCHETTI', 'neutral', "(on the floor, bleeding, to you, only) I owe you a life.", 'dots', 'Marchetti (undercroft)'),
    {'var': ['ROWAN_STATUS', 6]}]
UNDERCROFT = [IF('pfm_get(:ch13_court).to_i == 5', [
    S('pfm_fade_out(0)'),
    cast(UNDER),
    moveto('player', 16, 15, 'up'), S('$game_player.center($game_player.x, $game_player.y)'),
    S('pbBGMFade(1.0)'),
    S(DARKWATER % 40),
    # (The undercroft: the court's broken floor in a black pool, rising. Lamps swinging.)
    S('pbSEPlay("Anim/Water3", 80, 50)'), S('pfm_glow(-30, -20, 10, 10, 6)'), {'wait': 20},
    # (On one side, the dock, half under water. Rowan, still chained to its rail, the water at his chest, pulling at the
    #  chain with his good hand.)
    pan(4, 6, 4), S('3.times { pbSEPlay("Anim/metal", 60, 60); pbWait(0.5) }'), {'wait': 20}, S('pfm_pan_home(14)'),
    # (On the other side, the court's great brass orrery has come down, ring and all. Under the ring, pinned at the
    #  waist, Director Marchetti, conscious, grey-faced, her Manectric barking at the brass.)
    pan(6, 6, 4), S('2.times { (GameData::Species.play_cry(:MANECTRIC) rescue nil); pbWait(0.8) }'), {'wait': 10},
    S('pfm_pan_home(14)'),
    # (Across the water, on the far stair, Brother Wick and three Hollow faithful, shouting for Rowan. Too far.)
    pan(8, 4, 4), S('3.times { pbSEPlay("Voice - Teo", 50, 70); pbWait(0.6) }'), {'wait': 10}, S('pfm_pan_home(14)'),
    # (You can reach one. The water's still rising.)
    S('pbSEPlay("Anim/Water3", 90, 40)'), S('pfm_tone(-110, -100, -50, 80, 30)'),
    CH(["Break Rowan's chain.", 'Heave the ring off Marchetti.'], [FAULT_ROWAN, FAULT_MARCHETTI], cancel=0),
    {'switch': ['CH13_FAULT', True]}, {'var': [STEP, 9]},
    S('pfm_fade_out(40)'), to(340, 22, 15, 'up')], [{'erase': True}])]


def events_954():
    out = [at(ev('Undercroft', page([]), page(UNDERCROFT, cond=V(8), trigger='autorun'), page([], cond=V(9))), 0, 0)]
    for n, (_s, x, y, _d) in UNDER.items():
        out.append(walk_on(n, x, y))
    for n, x, y in UNDER_LATE:
        out.append(walk_on(n, x, y))
    return out


# ============================================================================================ 340 dawn: END OF ACT III
QUEST = "Through the Grave Glass at Vigil, north to Cragholm in the Bone Sands. Find Bastian Ore, the oldest Warden. He was there."
DAWN = [
    S('pfm_fade_out(0)'),
    moveto('player', 22, 15, 'up'),
    S('pfm_tone(26, 8, -4, 30, 0)'), S('$game_map.autoplay'),
    # (Dawn. The Athenaeum steps, covered in broken glass. The upside-down city in the sky has a crack across it like
    #  a broken plate. Somewhere, a bell that isn't ringing for anything.)
    {'wait': 20}, pan(8, 5, 2), S('4.times { pfm_flash(230, 240, 255, 4, 70); pbWait(0.4) }'),
    S('pbSEPlay("Anim/HealBell", 45, 48)'), {'wait': 40}, S('pfm_pan_home(24)'),
    # (Ilsa comes down the steps with her earmuffs round her neck and her robes torn at the hem. She has an envelope:
    #  thick, sealed with the Sovereign's own seal, the wax not yet cracked.)
    S('pbSEPlay("Door exit", 70, 90)'), S('pfm_appear("Ilsa (steps)", 14)'),
    MV('Ilsa (steps)', ['down', 'down', 'turn_down']),
    P('ILSA', 'neutral', "Father's Secret Articles.", '', 'Ilsa (steps)'),
    N('Ilsa', "The parts of the Concordance the Accord doesn't teach."),
    N('Ilsa', "I took them out of his desk at four this morning while he was looking at the sky."),
    N('Ilsa', "Don't read them yet. Go and find Bastian Ore first."),
    N('Ilsa', "Cragholm, in the Bone Sands. He was *there*. In AF 290."),
    N('Ilsa', "He'll tell you what the Articles don't."),
    S('pfm_item(:SECRETARTICLES, 1, "Secret Articles (sealed)")'),
    MV('Ilsa (steps)', ['turn_up']),
    P('ILSA', 'sad', "(turning back to the doors) I'm going to go and sit with my father now.", 'dots', 'Ilsa (steps)'),
    N('Ilsa', "Neither of us will say anything at all."),
    # (She goes in. You're alone on the steps.)
    MV('Ilsa (steps)', ['up', 'up', 'up']), S('pbSEPlay("Door exit", 60, 80)'), MV('Ilsa (steps)', [{'opacity': 0}]),
    {'wait': 40},
    # (In every broken pane of glass around you, on every step, hundreds of tiny reflections of the morning, and in
    #  every one of them, at the edge, six black wings fold, and unfold, and fold.)
    S('6.times { pfm_flash(240, 246, 255, 3, 50); pbWait(0.25) }'),
    S('pfm_six_wings(3)'),
    {'wait': 20},
    S('pbBGMFade(2.0)'), S('pfm_fade_out(40)'),
    S('pfm_card(:PF_ACT3_END, "END OF ACT III")'),                                       # the act's closing beat first
    {'var': [STEP, 10]}, {'var': ['STORY_ACT', 4]}, {'var': ['STORY_CHAPTER', 14]},       # then Chapter 14's card
    S('pf_chapter_card(14) if defined?(pf_chapter_card)'),
    S('if !pfm_quest(:eighteen_roads, "Eighteen Roads", "%s")\n'
      '  $PokemonGlobal.pf_quests[:eighteen_roads][:text] = "%s"\n'
      '  pbMessage("\\\\se[GUI save choice]" + _INTL("QUEST LOG: \\"Eighteen Roads\\" — %s"))\n'
      'end' % (QUEST, QUEST, QUEST)),
    S('$game_map.autoplay'), S('pfm_fade_in(40)')]


def events_340():
    ilsa = at(ev('Ilsa (steps)', page([], 'ILSA', 'down', through=True)), 22, 12)
    ilsa['pages'][0]['graphic']['opacity'] = 0
    ilsa['pages'][0]['cond'] = V(9)
    ilsa['pages'].insert(0, page([], through=True))
    ilsa['pages'].append(page([], cond=V(10), through=True))
    return [ilsa]


# ============================================================================================ 751 the Circular
# story/32: the Wardens' Circular is at Verdigris's Center (751), on the road; Gemini had it on 341 in Lucent.
CIRCULAR = ["WARDENS' CIRCULAR — GALE POST RELAY, WARDENS ONLY.",
            "JUNO: LUCENT BY THE MERE. TRIBUNAL IN FIVE DAYS. I'VE WRITTEN THE SPEECH ELEVEN TIMES.",
            "KAITO: Stop at ten."]
CIRCULAR_341 = ["WARDENS' CIRCULAR — Lucent Athenaeum Dispatch. No new posts."]
FAULT_POST_341 = ["WARDENS' CIRCULAR — Lucent Athenaeum Dispatch.",
                  "ILSA: All eighteen needles broke at once. The Speculum is cracked. God help us."]


def board_751(spec):
    """Gemini's Verdigris board keeps its foundry notices (its first page); from Chapter 13 the Circular is over them"""
    e = next(e for e in spec['events'] if e.get('name') == 'Verdigris Circular Board')
    notices = e['pages'][0]['commands']
    return [page(copy.deepcopy(notices)), page(CIRCULAR + copy.deepcopy(notices), cond={'var': ['STORY_CHAPTER', 13]})]


# ============================================================================================ 756 Kingsmead: "The Scar"
KEEPER = 'Paddock Keeper'
SCAR = [   # V134 0 -> 1 (story/32 "The Crown Road"): at the old paddock's north rail, on the way west to the Looking-Glass Wood
    S('if $PokemonGlobal.surfing || !pfm_walk_to(:player, 40, 31)\n  pfm_fade_out(12)\n  pbCancelVehicles\n  $game_player.moveto(40, 31)\n  pfm_fade_in(12)\nend'), MV('player', ['turn_up']),   # (a Surfing player is set ashore)
    # (Kingsmead: old royal paddocks at the foot of the Crownwall's north-west face. The wall goes up, white, forever.
    #  Halfway up it, a wide patch glitters, as if somebody threw a handful of glass at the stone and it stuck.)
    pan(8, 12, 3), {'wait': 24}, S('pfm_glitter(14)'), {'wait': 12},
    S('pfm_face("%s", :player)' % KEEPER),
    N(KEEPER, "The Glassfall Scar. AF 290."),
    N(KEEPER, "Forty people were up on the wall-walk when the Crown cracked, watching the Festival from the top."),
    N(KEEPER, "The light came out over the wall and they're still up there."),
    S('pfm_glitter(6)'),
    N(KEEPER, "In the glitter. You can see a hand, if the sun's right."),
    S('pfm_pan_home(24)'),
    # (Your chest hurts. Not a lot. The star-shaped scar under your collar, the one with no colour, aches like a bruise
    #  somebody pressed.)
    S('pfm_scar(2)'), MV('player', ['turn_left', 'wait 4', 'dir_fix_on', 'backward', 'dir_fix_off']), {'wait': 20},
    S('pf_emote("%s", :question)' % KEEPER),
    N(KEEPER, "You all right? People come over queer sometimes, here."),
    N(KEEPER, "The Synod says the Glass is thin under the Scar."),
    N(KEEPER, "Says some folk can hear it."),
    {'var': [STEP, 1]}]
NEAR_SCAR = '$game_variables[@@CH13_STEP] == 0 && $game_player.x <= 41'   # every way west to 752 crosses x 41


def events_756():
    return [at(ev(KEEPER, page([N(KEEPER, "Kingsmead's paddocks were the Crown's once. Now they're mine and the Ponyta's.")], 'NPC 10', 'right'),
                  page([N(KEEPER, "The Synod says the Glass is thin under the Scar."), N(KEEPER, "Says some folk can hear it.")],
                       'NPC 10', 'right', cond=V(1))), 38, 31),
            at(ev('The Scar', page([]),
                  page([IF(NEAR_SCAR, [{'selfswitch': ['A', True]}]), {'wait': 3}], cond={'var': ['STORY_CHAPTER', 13]},
                       trigger='parallel'),
                  page(SCAR, cond={'var': ['STORY_CHAPTER', 13], 'self': 'A'}, trigger='autorun'),
                  page([], cond=V(1))), 0, 0)]


# ============================================================================================ 742 Mirror Mere: "Behind, Welcome"
DASK_742 = 'Archseer Imre Dask'          # Gemini's, on the stone landing under the arch (33, 12)
WELCOME = [   # V134 1 -> 2 (story/32 "Map 742"): at the Mere's edge, under the arch north to the Threshold
    S('if $PokemonGlobal.surfing || !pfm_walk_to(:player, 33, 14)\n  pfm_fade_out(12)\n  pbCancelVehicles\n  $game_player.moveto(33, 14)\n  pfm_fade_in(12)\nend'), MV('player', ['turn_down']),
    # (A lake so still it isn't a lake. The sky is in it, the birches are in it, you are in it. Halfway across, the
    #  reflection stops matching: in the water, the far shore has a city on it, white colonnades and an upside-down city
    #  hanging over them in the sky. On the real far shore there's nothing.)
    pan(2, 9, 3), {'wait': 30}, S('pfm_mere_city(true)'), {'wait': 70}, S('pfm_mere_city(:off)'), {'wait': 24},
    S('pfm_pan_home(24)'),
    # (On a stone landing, a tall old man in a grey robe with a lantern. One eye brown, one eye white.)
    MV('player', ['turn_up']), MV(DASK_742, ['turn_down']), S('pfm_glow(12, 8, -6, 12, 10)'),
    P('DASK', 'neutral', "Welcome, behind. Behind, welcome.", '', DASK_742),
    N('Dask', "Archseer Imre Dask, of the Veiled Synod."),
    N('Dask', "The Provost sent for you."),
    N('Dask', "Ilsa Marr doesn't send for people. So: here I am, sent."),
    N('Dask', "The Glass is thin this year. It wasn't thin when I was a boy."),
    N('Dask', "Something on your side is pulling at it."),
    N('Dask', "Something on ours is pulling back."),
    N('Dask', "One rule. Only one."),
    N('Dask', "Never look back through the Glass once you've crossed."),
    N('Dask', "Not for a voice. Not for a name. Not for anyone."),
    N('Dask', "Once you're behind, you're behind."),
    MV(DASK_742, ['turn_up']), S('pf_emote("%s", :dots)' % DASK_742),                     # (turning away)
    N('Dask', "Once you're behind, you're behind."),
    N('Dask', "I said it twice. Remember that I said it twice."),
    # (He walks out onto the water. It holds him. It holds you.)
    MV(DASK_742, ['through_on', {'speed': 3}] + sum([['up', {'se': 'Anim/Water1'}] for _ in range(5)], []) +
       [{'opacity': 160}, 'up', {'opacity': 80}, 'up', {'opacity': 0}]),
    S('pfm_flash(220, 235, 255, 10, 60)'),
    MV('player', [{'speed': 3}, 'up', {'se': 'Anim/Water1'}, 'up', {'se': 'Anim/Water1'}, {'speed': 4}]),
    {'var': [STEP, 2]},
    S('Prismfall.checkpoint')]     # GO_LOOKING_BACK's checkpoint (NARRATIVE_KEYS: "Mirror Mere"): the rule is said, the Threshold is next


def events_742():
    return [at(ev('Behind, Welcome', page([]),
                  page([IF('$game_variables[@@CH13_STEP] == 1 && $game_player.y <= 13', [{'selfswitch': ['A', True]}]), {'wait': 3}],
                       cond=V(1), trigger='parallel'),
                  page(WELCOME, cond=V(1, self='A'), trigger='autorun'),
                  page([], cond=V(2))), 0, 0)]


DASK_742_PAGES = [page([P('DASK', 'neutral', "Welcome, behind. Behind, welcome.", '', DASK_742)], 'DASK', 'down'),
                  page([], cond=V(2), through=True)]     # he has crossed: he is ahead of you on the Threshold


# ============================================================================================ 743 the Antumbra Threshold
# "Don't Look Back" (GO_LOOKING_BACK). Gemini's five trigger tiles across the causeway (36-40, 22) keep their place; their
# pages become the script's scene. Dask walks ahead (38, 12), his back to you.
DASK_743 = 'Archseer Dask'
LOOK_BACK = [
    MV('player', ['turn_down']), {'wait': 30},                                              # (You turn.)
    # (On the far shore there's no one. In the water at your feet, there's you, facing the other way, already walking back
    #  toward the shore you came from. It doesn't look round.)
    pan(2, 4, 3), {'wait': 30}, S('pfm_pan_home(20)'),
    S('pfm_cast({ "Reflection (threshold)" => ["pf_reflection_pc", $game_player.x, $game_player.y + 1, 2] })\n'
      'pfm_event("Reflection (threshold)").opacity = 150'),
    MV('Reflection (threshold)', ['through_on', {'speed': 2}, 'down', 'down', 'down', {'opacity': 0}]),
    # (When you try to move, your feet move the wrong way.)
    MV('player', ['turn_up', 'wait 10', 'dir_fix_on', {'speed': 2}, 'backward', 'backward', 'dir_fix_off']),
    S('pbSEPlay("Mirror Crack", 70, 60)\npfm_tone(-60, -40, 20, 120, 30)'),
    S('Prismfall.game_over(:GO_LOOKING_BACK)')]
KEEP_WALKING = [
    # (You keep walking. The voice calls twice more, then stops in the middle of your name.)
    MV('player', ['turn_up', {'speed': 3}, 'up', 'up', {'speed': 4}], wait=False),
    S('pbSEPlay("Voice - Juno", 50, 104)\npbWait(0.9)\npbSEPlay("Voice - Juno", 36, 108)\npbWait(0.35)\npbSEStop'),
    {'waitmove': 0}, {'wait': 30},
    # (On the far side, the ground is ordinary ground again, and there's a city.)
    S('pfm_fade_in(30)'), pan(8, 5, 3), {'wait': 40}, S('pfm_pan_home(24)'),
    {'switch': ['CH13_ANTUMBRA_ENTERED', True]}, {'var': [STEP, 3]}]
THRESHOLD = [IF('$game_variables[@@CH13_STEP] == 2', [
    # (Behind you, very far, from the shore you left, a voice.)
    S('pbBGMFade(1.0)'), {'wait': 20}, S('pbSEPlay("Voice - Juno", 60, 100)'), {'wait': 16},
    N('Juno', "\\PN! \\PN, wait! It's me! I came the long way— wait for me! Please!"),
    # (It's her voice exactly. The catch in it. The way she says your name like a question.)
    S('pbSEPlay("Voice - Juno", 70, 112)'), S('pf_emote(:player, :question)'), {'wait': 40},
    MV(DASK_743, ['turn_up']),
    P('DASK', 'neutral', "(ahead, not turning) Behind, welcome.", '', DASK_743),
    CH(['Look back.', 'Keep walking.'], [
        ['Look back?', CH(['Yes.', 'No.'], [LOOK_BACK, []], cancel=2)],
        []], cancel=2),
    IF('$game_variables[@@CH13_STEP] == 2', KEEP_WALKING + [S('$game_map.autoplay')])])]
SE.NAMES.update({'DASK': 'Dask'})


DASK_743_PAGES = [page([P('DASK', 'neutral', "Behind, welcome.", '', DASK_743)], 'DASK', 'up')]
NEAR_THRESHOLD = '$game_variables[@@CH13_STEP] == 2 && $game_player.y <= 22 && !$PokemonGlobal.surfing'   # two-thirds across: every lane north crosses row 22


def apply_743():
    """Gemini's narration-box strip (36-40, 22) could be walked round (the lanes at x 16-18 and 57-59 cross row 22 too):
    the strip is emptied and the scene starts anywhere on row 22, two-thirds of the way across"""
    f = '743_antumbra_threshold.yaml'
    if not os.path.exists(os.path.join(SL.HERE, 'specs', f)): return
    print('map 743: %d events' % SL.patch(f, 743, [
        walk_on('Reflection (threshold)', 38, 24),
        at(ev("Don't Look Back", page([]),
              page([IF(NEAR_THRESHOLD, [{'selfswitch': ['A', True]}]), {'wait': 3}], cond=V(2), trigger='parallel'),
              page(THRESHOLD, cond=V(2, self='A'), trigger='autorun'),
              page([], cond={'switch': 'CH13_ANTUMBRA_ENTERED'})), 0, 0)], None, TAG))
    n = 0
    for x in range(36, 41):
        n += SL.set_pages(f, 743, 'Dont Look Back Trigger %d' % x, [page([], trigger='touch', through=True)], TAG)
    print('map 743: Gemini\'s strip emptied (%d tiles)' % n)
    print('map 743: Dask (%d)' % SL.set_pages(f, 743, DASK_743, DASK_743_PAGES, TAG))


# ============================================================================================ apply
def spec_of(mid):
    return next(d for d in yaml.safe_load_all(open(os.path.join(SL.HERE, 'specs', FILES[mid]))) if d and d.get('id') == mid)


def main():
    print('map 340: %d events' % SL.patch(FILES[340], 340, events_340(), None, TAG))
    print('map 340: dawn (%d)' % SL.set_pages(FILES[340], 340, 'Dawn Secret Articles Autorun',
                                              [page([]), page(DAWN, cond=V(9), trigger='autorun'), page([], cond=V(10))], TAG))
    for n in ('Scholar Rest Bench', 'Scholar Rest Bench East'):
        print('map 341: %s (%d)' % (n, SL.set_pages(FILES[341], 341, n, [page(BENCH)], TAG)))
    print('map 343: %d events' % SL.patch(FILES[343], 343, events_343(), None, TAG))
    print('map 343: doors (%d)' % SL.set_pages(FILES[343], 343, 'Glass Court Rotunda Doors', [page(DOORS)], TAG))
    print('map 344: %d events' % SL.patch(FILES[344], 344, events_344(), None, TAG))
    for name, pages in pages_344(spec_of(344)).items():
        print('map 344: %s (%d)' % (name, SL.set_pages(FILES[344], 344, name, pages, TAG)))
    # the tribunal, the Fault and the Mindscape play on their own rooms (story_places.py); 349 / 355 get their residents back
    print('map 349: %d events (the stand-in set cleared)' % SL.patch(FILES[349], 349, [], None, TAG))
    print('map 355: %d events (the stand-in set cleared)' % SL.patch(FILES[355], 355, [], None, TAG))
    print('map 953: %d events' % SL.patch(FILES[953], 953, events_953(), None, TAG))
    print('map 954: %d events' % SL.patch(FILES[954], 954, events_954(), None, TAG))
    print('map 955: %d events' % SL.patch(FILES[955], 955, events_955(), None, TAG))
    print('map 956: %d events' % SL.patch(FILES[956], 956, events_956(), None, TAG))
    arena = next(e for e in spec_of(354)['events'] if e.get('name') == ILSA_ARENA)
    gfx = (arena['pages'][0].get('graphic') or {})
    after = page([N('Ilsa', "Come to the Reading Hall when you're ready. I won't enjoy it.")],
                 gfx.get('sprite', 'ILSA'), gfx.get('dir', 'down'), cond={'self': 'A'})
    print('map 354: Ilsa (%d)' % SL.set_pages(FILES[354], 354, ILSA_ARENA,
                                              [page(G12_FIGHT, gfx.get('sprite', 'ILSA'), gfx.get('dir', 'down')), after], TAG))
    # the road to Lucent (Chapter 13 opens on Conductors' Causeway): the Circular at Verdigris, the Scar, the Mere, the Threshold
    take = spec_of(751).get('take_events')
    print('map 751: Circular (%d)' % SL.set_pages(FILES[751], 751, 'Verdigris Circular Board', board_751(spec_of(751)), TAG))
    if spec_of(751).get('take_events') != take: raise SystemExit('story_ch13: 751 lost its take_events')
    print('map 341: Circular (%d)' % SL.set_pages(FILES[341], 341, 'Wardens Circular Board',
                                                  [page(CIRCULAR_341), page(FAULT_POST_341, cond={'switch': 'CH13_FAULT'})], TAG))
    print('map 756: %d events' % SL.patch(FILES[756], 756, events_756(), None, TAG))
    print('map 742: %d events' % SL.patch(FILES[742], 742, events_742(), None, TAG))
    print('map 742: Dask (%d)' % SL.set_pages(FILES[742], 742, DASK_742, DASK_742_PAGES, TAG))
    apply_743()


if __name__ == '__main__':
    main()
