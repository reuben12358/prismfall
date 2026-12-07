"""Chapter 17, "Underveil" (story/36_SCRIPT_CH17.md): the story events, laid over Gemini's maps.

V138 CH17_STEP (design/FLAGS.md). Built so far (stretch A, 0 -> 3):

  830 Midstair            Rook's goodbye on arrival (autorun at STORY_CHAPTER 17); he rides the supply-lift up and is gone
  420 the Lantern Tiers   the first barricade: Mother Gutter and her Muk hold the stair; the tag double beside her against
                          the Directorate pair (Mallory and Kade, on Corrosive Mire); S960 UV_GUTTER_BARRICADE. Until it
                          is held, the Barons' Stair gatehouse turns you back.
  425 the Barons' Stair   the second barricade is mapgen/layouts/story_gameovers.py's (the standoff, GO_INTO_THE_LINE,
                          the bell: 0 -> 1). Nothing of it is here.
  423 the Moon Market     Nyx at the stall with no goods (1 -> 2); independence on the steps (2 -> 3: S149, V111 = 3)

Gemini's own stand-in versions of these scenes (one script per event, the cast standing there at every step) are
replaced page by page; its events keep their names and places. Stage directions are played, never printed.
  430-432 Gym 16          Gemini's rooms and puzzles, untouched
  433 the Warden Arena    Nyx: the double (Prismfall.gym_battle, double), the Veil Badge, TM79 (3 -> 4); then Nyx at the
                          Ledger door: the bargain (:ch17_nyx; the ARENA SCHEMATICS on :trade) and the confession (4 -> 5)
Still to build: the Archive branch (838), the dive (424, 824-826), the Sun Court, Voss, Kroll or Quent, Ysolde's
lanterns, Brann, the END OF ACT IV card.
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from story_early import P, N, S, IF, CH, MV, SW, ITEM, page, ev
import story_early as SE
import storylayer as SL
import yaml
from story_ch15 import at, walk_on, moveto, se, cast, uncast, staged, BACK

TAG = 'ch17'
STEP = 'CH17_STEP'
SE.NAMES.update({'NYX': 'Nyx', 'GUTTER': 'Mother Gutter', 'ROOK': 'Rook', 'SAHAR': 'Sahar', 'EDDA': 'Edda', 'VOSS': 'Voss',
                 'YSOLDE': 'Ysolde', 'BRANN': 'Brann'})
FILES = {830: '830_midstair.yaml', 420: '420_underveil.yaml', 423: '423_underveil_moon_market.yaml',
         433: '433_underveil_gym_433.yaml'}
GYM16 = 'pfm_gym(:LEADER_NYX)'


def V(n, **kw): return dict({'var': [STEP, n]}, **kw)
def CHAPTER(**kw): return dict({'var': ['STORY_CHAPTER', 17]}, **kw)
def step_is(n): return '($game_variables[@@%s] == %d)' % (STEP, n)
def face_player(name): return S('pfm_face("%s", :player)' % name)
def chose(key, val): return '(pf_choice(:%s) == :%s)' % (key, val)


# ============================================================================================ 830 Midstair
# Rook, at the cage, as you arrive from Cogsworth (Ch16's supply-lift sets you down at (15, 4), below the cage at (15, 3))
ROOK = 'Rook Calder (Midstair Goodbye)'
ROOK_GOODBYE = [
    face_player(ROOK), S('pfm_face(:player, "%s")' % ROOK), {'wait': 16},
    P('ROOK', 'neutral', "I'm going back up.", '', ROOK),
    IF(chose('ch16_rook', 'leak_now'),
       [N('Rook', "I leaked it. I've got nowhere to be."),
        N('Rook', "I'll go anyway.")],
       [N('Rook', "I'm holding the footage. I've got to be smiling on a screen by nine.")]),
    P('ROOK', 'sad', 'Somebody should be up there who saw this.', '', ROOK),
    # into the cage and up: he is next on screen at the Festival
    MV(ROOK, ['through_on', 'up', 'up', 'left', {'opacity': 150}, 'left', {'opacity': 0}]),
    se('Door enter', 80, 90), S('pbSEPlay("Anim/Earth4", 45, 140) rescue nil\npfm_shake(1, 6, 24)'), {'wait': 30},
    {'selfswitch': ['A', True]}]
ROOK_PAGES = [page([]), page(ROOK_GOODBYE, 'ROOK', 'left', cond=CHAPTER(), trigger='autorun'), page([], cond={'self': 'A'})]


# ============================================================================================ 420 the Lantern Tiers
# The stair is the two-tile gap at (61..62, 41); Mother Gutter (61, 40) and Collateral the Muk (62, 40) are on top of it.
GUTTER = 'Mother Gutter (First Barricade)'
MUK = 'Collateral the Muk'
D1, D2 = 'Directorate pair 1', 'Directorate pair 2'
HELD = '$game_switches[960]'                                  # S960 UV_GUTTER_BARRICADE (Gemini's own switch for it)
BARRICADE_WIN = [
    S('pbDeregisterPartner rescue nil'),
    MV(D1, ['through_on', 'turn_down', {'speed': 4}, 'down', {'opacity': 120}, 'down', {'opacity': 0}], wait=False),
    MV(D2, ['through_on', 'turn_down', {'speed': 4}, 'down', {'opacity': 120}, 'down', {'opacity': 0}]),
    uncast([D1, D2]),
    MV(MUK, ['step_anime_on', {'jump': [0, 0]}, 'wait 12', 'step_anime_off']),         # the Muk oozing back over the stair
    se('Anim/Poison', 60, 60), {'wait': 20},
    P('GUTTER', 'neutral', 'Held. For now.', '', GUTTER),
    N('Mother Gutter', "They'll come back with the line."),
    SW('UV_GUTTER_BARRICADE'),
    {'selfswitch': ['B', True]}]
BARRICADE = [
    S('pfm_face("%s", :player)' % GUTTER),
    P('GUTTER', 'angry', "Topsider! You're the ferry one. Good. Get up here.", '', GUTTER),
    N('Mother Gutter', "We've got a line coming and I've got one Muk."),
    S('pfm_fade_out(12)'), moveto('player', 60, 40, 'down'), MV(GUTTER, ['turn_down']), S('pfm_fade_in(12)'),
    cast({D1: ('trainer_MERIDIAN_DIRECTORATE', 61, 46, 8), D2: ('trainer_MERIDIAN_DIRECTORATE', 62, 46, 8)}),
    se('Player bump', 80, 70), {'wait': 10}, se('Player bump', 80, 70),                # shields, coming up the stair
    MV(D1, [{'speed': 3}, 'up', 'up', 'up'], wait=False), MV(D2, [{'speed': 3}, 'up', 'up', 'up']),
    S('pbRegisterPartner(:SUMP_BARON, "Mother Gutter", 17)'),
    S('setBattleRule("field", :CORROSIVE_MIRE)'),
    IF('(TrainerBattle.start(:MERIDIAN_DIRECTORATE, "Mallory", :MERIDIAN_DIRECTORATE, "Kade") ? true : false)', BARRICADE_WIN,
       [S('pbDeregisterPartner rescue nil'), uncast([D1, D2]), {'selfswitch': ['A', False]}])]   # LOSE: whiteout; the barricade restarts
GUTTER_PAGES = [
    page([P('GUTTER', 'angry', 'Get up here, topsider!', '', GUTTER)], 'GUTTER', 'down'),
    page([P('GUTTER', 'neutral', 'Held. For now.', '', GUTTER),
          N('Mother Gutter', "They'll come back with the line. It's on the Barons' Stair. East gatehouse.")],
         'GUTTER', 'down', cond={'switch': 'UV_GUTTER_BARRICADE'}),
    page([P('GUTTER', 'neutral', 'Held. For now.', '', GUTTER)], 'GUTTER', 'down', cond=V(1))]
GATEHOUSE = [N('Barricade Fighter', "Not that way! They're coming up THIS stair first!"), BACK]


def events_420():
    first = staged('The first barricade',
                   '(!%s && $game_variables[@@STORY_CHAPTER] >= 17 && %s && pfm_in?(56, 36, 67, 43))' % (HELD, step_is(0)),
                   BARRICADE, CHAPTER(), {'switch': 'UV_GUTTER_BARRICADE'}, 60)
    gate = at(ev('Gatehouse (first barricade)', page(GATEHOUSE, trigger='touch', through=True),
                 page([], cond={'switch': 'UV_GUTTER_BARRICADE'}, through=True)), 68, 36)
    # the Hall of Whispers keeps its door shut while its Warden is out carrying bodies and declaring independence
    hall = at(ev('Citadel door (the Warden is out)',
                 page([se('GUI sel buzzer', 60, 80), BACK, 'THE HALL OF WHISPERS. SHUT. THE WARDEN IS OUT.'], trigger='touch', through=True),
                 page([], cond=V(3), through=True)), 44, 17)
    return [first, gate, hall, walk_on(D1, 61, 46), walk_on(D2, 62, 46)]


# ============================================================================================ 423 the Moon Market
# The upper hall; the steps are the six-wide stair at x 21-26, y 16-18; Gemini's four triggers are across its top (y 14).
NYX = 'Nyx (Stall With No Goods)'
NYX_MARKET = [
    S('pfm_face("%s", :player)' % NYX),
    P('NYX', 'neutral', 'Sweetheart. You came down. Everyone else went up.', '', NYX),
    N('Nyx', "I've been carrying bodies since midnight. Forty-one."),
    N('Nyx', "I've been counting, the way that ice-woman counts."),
    N('Nyx', "It doesn't help. I thought it might."),
    P('NYX', 'angry', "Underveil isn't on the Accord's maps, sweetheart.", '', NYX),
    N('Nyx', "That's the point of Underveil."),
    N('Nyx', "Apparently it's also why nobody comes when they shoot us."),
    MV(NYX, ['turn_left', 'wait 24', 'turn_right', 'wait 24']), S('pfm_face("%s", :player)' % NYX), {'wait': 20},   # wiping her hands, a finger at a time
    P('NYX', 'neutral', "This afternoon we're doing something stupid. Come and watch.", '', NYX),
    N('Nyx', "You'll like it. Everyone likes stupid when it's brave."),
    {'var': [STEP, 2]}]
NYX_PAGES = [
    page([]),                                                                          # still carrying: not at the stall yet
    page(NYX_MARKET, 'NYX', 'down', cond=V(1)),
    page([S('pfm_face("%s", :player)' % NYX),
          P('NYX', 'neutral', "This afternoon we're doing something stupid. Come and watch.", '', NYX),
          N('Nyx', 'The steps, sweetheart.')], 'NYX', 'down', cond=V(2)),
    page([S('pfm_face("%s", :player)' % NYX),
          P('NYX', 'smug', 'It means nothing. No crown will recognise it.', '', NYX),
          N('Nyx', 'We said it anyway.')], 'NYX', 'down', cond=V(3))]

NYX_STEPS = 'Nyx (the steps)'
BARONS = [('Baron 1', 'trainer_SUMP_BARON', 21, 14), ('Baron 2', 'GUTTER', 22, 13), ('Baron 3', 'trainer_SUMP_BARON', 25, 13),
          ('Baron 4', 'trainer_SUMP_BARON', 26, 14)]
CROWD = [('Lantern %d' % (i + 1), s, x, y) for i, (s, x, y) in enumerate([
    ('NPC 04', 21, 16), ('NPC 14', 23, 16), ('NPC 20', 25, 16), ('NPC 15', 22, 17), ('NPC 28', 24, 17), ('NPC 11', 26, 17),
    ('NPC 18', 21, 18), ('NPC 03', 23, 18), ('NPC 04', 25, 18), ('NPC 20', 19, 19), ('NPC 14', 22, 19), ('NPC 15', 24, 19),
    ('NPC 28', 27, 19), ('NPC 11', 20, 20), ('NPC 18', 23, 20), ('NPC 03', 26, 20)])]
EVERYONE = [NYX_STEPS] + [n for n, _, _, _ in BARONS] + [n for n, _, _, _ in CROWD]
INDEPENDENCE = [
    S('pfm_fade_out(24)'), {'wait': 30},                                               # the afternoon
    MV(NYX, [{'opacity': 0}]),
    moveto('player', 27, 12, 'left'),
    cast(dict({NYX_STEPS: ('NYX', 24, 14, 2)},
              **{n: (s, x, y, 2) for n, s, x, y in BARONS}, **{n: (s, x, y, 8) for n, s, x, y in CROWD})),
    S('pfm_tone(30, 14, -28, 0, 0)'),                                                  # every lantern in the cavern, held up
    S('pfm_fade_in(24)'), {'wait': 20},
    P('NYX', 'neutral', "Zenith says we're lawless. Fine. Then we'll have our own law.", '', NYX_STEPS),
    N('Nyx', 'From this hour, Nadir is no part of Zenith.'),
    N('Nyx', 'Not its Sump, not its slag, not its lifts, not its Directorate.'),
    N('Nyx', 'We are the Undercity, and the Undercity is independent.'),
    {'wait': 30},
    P('NYX', 'smug', 'It means nothing. No crown will recognise it.', '', NYX_STEPS),
    N('Nyx', "The Accord won't read it. We know."),
    MV(NYX_STEPS, [{'jump': [0, 0]}]),
    P('NYX', 'angry', 'Say it anyway.', '', NYX_STEPS),
    # the cavern says it back: it doesn't mean anything, and it is the loudest sound you've ever heard
    *[MV(n, [{'jump': [0, 0]}], wait=False) for n, _, _, _ in CROWD + BARONS],
    S('pbSEPlay("Anim/Earth4", 100, 60) rescue nil\npbSEPlay("Crowd cheer", 100, 80) rescue nil\npfm_shake(5, 10, 60)\n'
      'pfm_glow(90, 50, -20, 16, 50)'), {'wait': 36},
    *[MV(n, [{'jump': [0, 0]}], wait=False) for n, _, _, _ in CROWD],
    {'wait': 50},
    SW('CH17_NADIR_INDEPENDENT'), {'var': ['NADIR_STATE', 3]}, {'var': [STEP, 3]},
    S('pfm_fade_out(24)'), uncast(EVERYONE), S('pfm_tone(0, 0, 0, 0, 0)'), {'wait': 20}, S('pfm_fade_in(24)')]
STEPS_PAGES = [page([], through=True), page(INDEPENDENCE, cond=V(2), trigger='touch', through=True), page([], cond=V(3), through=True)]


def events_423():
    return [walk_on(NYX_STEPS, 24, 12)] + [walk_on(n, x, y) for n, _, x, y in BARONS + CROWD]


# ============================================================================================ 433 the Warden Arena
ARENA_NYX, DOOR_NYX = 'Warden Nyx', 'Nyx (the Ledger door)'
NYX_WIN = [
    MV(ARENA_NYX, ['turn_left', 'wait 16', 'turn_down']), {'wait': 10},               # laughing, tired, a hand over her eyes
    P('NYX', 'neutral', 'Paid in full.', '', ARENA_NYX),
    S('Prismfall.award_badge(%s)' % GYM16),
    "\\PN received the VEIL BADGE.",
    S('pbReceiveItem(:TM79)'),
    S('pfm_fade_out(12)'),                                                            # she is at the Ledger door when you look up
    IF('($game_variables[@@%s] < 4)' % STEP, [{'var': [STEP, 4]}]),
    {'wait': 12}, S('pfm_fade_in(12)')]
ARENA_PAGES = [
    page([
        S('pfm_face("%s", :player)' % ARENA_NYX),
        P('NYX', 'smug', 'Everything has a price, sweetheart. Yours just went up.', '', ARENA_NYX),
        P('NYX', 'neutral', 'Nothing on my field is what it looks like.', '', ARENA_NYX),
        N('Nyx', 'Neither am I. Neither are you, I suspect.'),
        N('Nyx', "Let's find out which of us is better at it."),
        IF('(Prismfall.gym_battle(%s, double: true) ? true : false)' % GYM16, NYX_WIN)],   # LOSE: whiteout to the Pokemon Center
        'NYX', 'down'),
    page([], cond=V(4))]                                                              # off the dais: at the Ledger door
BARGAIN = [
    S('pfm_face("%s", :player)' % DOOR_NYX),
    P('NYX', 'neutral', 'Business. I have something you want.', '', DOOR_NYX),
    N('Nyx', "Meridian's install plans for the new Festival arena."),
    N('Nyx', 'Every cable, every lock, every room under the stands.'),
    N('Nyx', 'Somebody at Strade sold them to me last month, which tells you what Strade thinks of its future.'),
    P('NYX', 'smug', 'The price is a secret. Yours. The real one.', '', DOOR_NYX),
    N('Nyx', "The one you don't know yet, sweetheart, but you will by tonight. I want to know it first."),
    CH(['Trade your secret.', 'Refuse.'], [
        [S('pf_choose(:ch17_nyx, :trade)'),
         P('NYX', 'happy', "Lovely. I'll collect when you have it. You'll know when.", '', DOOR_NYX),
         MV(DOOR_NYX, [{'jump': [0, 0]}]), se('GUI storage put down', 70, 110),       # a roll of oilcloth
         ITEM('ARENASCHEMATICS', 1, 'the Arena Schematics'),
         P('NYX', 'neutral', "Don't look so worried.", '', DOOR_NYX),
         N('Nyx', 'I only sell secrets to people who deserve them.'),
         N('Nyx', "I've never once sold one to someone who didn't."),
         {'wait': 40},
         N('Nyx', "I've never once NOT sold one.")],
        [S('pf_choose(:ch17_nyx, :refuse)'),
         MV(DOOR_NYX, ['turn_left', 'wait 12']), S('pfm_face("%s", :player)' % DOOR_NYX),   # a shrug
         P('NYX', 'deadpan', "Then I'll help anyway, badly, at the worst possible moment, and it'll cost me something.", '', DOOR_NYX),
         N('Nyx', "That's how it goes with people I like."),
         N('Nyx', 'Off you go.')]], cancel=0),
    # as you turn to go, she says it, not to you: to the Ledger door
    MV('player', ['turn_down', 'wait 10']), MV(DOOR_NYX, ['turn_up']), {'wait': 30},
    P('NYX', 'sad', 'Two years ago I sold Voss the way into the Sun Court.', '', DOOR_NYX),
    N('Nyx', "It's my family's door."),
    N('Nyx', 'The Calloways have kept that door shut for three hundred years.'),
    N('Nyx', 'Not a lock. Just us, not telling.'),
    N('Nyx', 'I told myself it was just a door.'),
    N('Nyx', "Everything's just a door, if you're selling it."),
    {'wait': 50},
    N('Nyx', "I'm the one who opened it."),
    {'var': [STEP, 5]}]
DOOR_PAGES = [
    page([]),
    page(BARGAIN, 'NYX', 'left', cond=V(4)),
    page([N('Nyx', "Everything's just a door, if you're selling it.")], 'NYX', 'up', cond=V(5)),
    page([], cond=V(7))]                                                              # gone once you dive


def events_433():
    return [at(ev(DOOR_NYX, *DOOR_PAGES), 17, 5)]


def main():
    def spec_events(mid):
        return next(d for d in yaml.safe_load_all(open(os.path.join(SL.HERE, 'specs', FILES[mid]), encoding='utf-8')) if d and d.get('id') == mid)['events']
    def sets(mid, table):
        for name, pages in table.items():
            n = SL.set_pages(FILES[mid], mid, name, pages, TAG)
            if not n and not any(e.get('name') == name for e in spec_events(mid)):
                raise SystemExit('story_ch17: no event %r on map %d' % (name, mid))
            print('map %d: %-36s %d changed' % (mid, name, n))
    for mid, evs in ((420, events_420()), (423, events_423()), (433, events_433())):
        print('map %d: %d events' % (mid, SL.patch(FILES[mid], mid, evs, None, TAG)))
    sets(830, {ROOK: ROOK_PAGES})
    sets(420, {GUTTER: GUTTER_PAGES})
    sets(423, dict({NYX: NYX_PAGES}, **{'Independence Steps Trigger %d' % x: STEPS_PAGES for x in (22, 23, 24, 25)}))
    sets(433, {ARENA_NYX: ARENA_PAGES})


if __name__ == '__main__':
    main()
