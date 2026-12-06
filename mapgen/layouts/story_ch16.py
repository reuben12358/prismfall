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
PART 1 ends here. Not built yet (the next passes of this layer): 403's night shift and the side gate, 404 the
Casting Floor, 405 the Drafting Vault, 406 the Engine Core Chamber (Zekrom, GO_OVERTIME), Magnus in the ruined
vault, Operation Clear Air, Interlude IV on 220 / 223, the supply-lift (3 -> 10).

Run after cogsworth_town.py / cogsworth_gym.py / story_places_ch16.py:
    python3 -I layouts/story_ch16.py          (or: bash ../tools/rerun_story_layers.sh)
    python3 -I build.py 400 407 413 801 811 --no-preview"""
import copy, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from story_early import P, N, S, IF, CH, MV, ITEM, SW, SELF, page, ev
import story_early as SE
import storylayer as SL
import yaml
from story_ch15 import at, walk_on, to, se, uncast, watcher, staged, quest, BACK

TAG = 'ch16'
STEP = 'CH16_STEP'
SE.NAMES.update({'ROOK': 'Rook', 'MAGNUS': 'Magnus', 'MARCHETTI': 'Marchetti', 'QUENT': 'Quent', 'SALLOW': 'Sallow',
                 'WENLOW': 'Wenlow'})
FILES = {400: '400_cogsworth.yaml', 407: '407_cogsworth_canteen.yaml', 413: '413_cogsworth_gym_413.yaml',
         801: '801_the_slag_mesa.yaml', 811: '811_the_smokestack_parade.yaml'}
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
    crowd = [at(ev(n, page([], sheet, 'up'), page([], cond=V(2), through=True)), x, y) for n, sheet, x, y in CROWD]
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
    return crowd + [rally, man, gate, walk_on(WORKER, 3, 0)]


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


# ============================================================================================ 801 Heatmor "Torch"
# the Slagglass: a Heatmor at a Durant mound, eating the colony one at a time, very politely; Durant cries from inside
# the mound (Gemini's event printed this as a bracketed box and started a plain wild battle)
TORCH = 'Heatmor "Torch" (Slagglass Static)'
TORCH_PAGES = [
    page([S('pbSEPlay("Cries/DURANT", 70, 120) rescue nil'), {'wait': 14}, S('pbSEPlay("Cries/DURANT", 50, 135) rescue nil'), {'wait': 20},
          MV(TORCH, [{'jump': [0, 0]}, 'wait 6']), S('pfm_face("%s", :player)' % TORCH), S('pbSEPlay("Cries/HEATMOR", 80, 100) rescue nil'), {'wait': 16},
          S('r = pf_event_battle(:CH16_TORCH)\n$game_switches[906] = true if r == :caught || r == :won\n$game_map.need_refresh = true')],
         'Followers/HEATMOR', 'right'),
    page([S('pbSEPlay("Cries/DURANT", 40, 130) rescue nil')], cond={'switch': 906}, through=True)]    # the mound, left in peace


# ============================================================================================ the script's rosters
# story/35 "Trainer roster" (routes.py, PBS in 3 versions) on Gemini's posts. Gemini's were stand-ins: other chapters'
# officers (Kade and Mallory are Ch17's, the Terrace Warden automaton is Aurelia's) and three names of its own.
RETRAIN = {
    801: [((16, 28), 'SCIENTIST', 'Hale', '', '', 'trainer_SCIENTIST'),          # Surveyor Hale (the Meridian survey: Gemini's lines fit)
          ((31, 42), 'ROCKER', 'Vex', '', '', None,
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


def main():
    def spec_events(mid):
        return next(d for d in yaml.safe_load_all(open(os.path.join(SL.HERE, 'specs', FILES[mid]), encoding='utf-8')) if d and d.get('id') == mid)['events']
    def sets(mid, table):
        for name, pages in table.items():
            n = SL.set_pages(FILES[mid], mid, name, pages, TAG)
            if not n and not any(e.get('name') == name for e in spec_events(mid)):
                raise SystemExit('story_ch16: no event %r on map %d' % (name, mid))
            print('map %d: %-36s %d changed' % (mid, name, n))
    for mid, evs in ((400, events_400()), (407, events_407())):
        print('map %d: %d events' % (mid, SL.patch(FILES[mid], mid, evs, None, TAG)))
    sets(400, dict({'Unity Rally Trigger %d' % x: OFF_STREET for x in (43, 44, 45)},
                   **{'Rook Calder (Canteen)': OFF_STREET, 'Nadir Mechanic (Varoom Gift)': OFF_STREET, 'Varoom Lugnut': OFF_STREET}))
    print('map 400: canteen door %d changed' % SL.set_pages_at(FILES[400], 400, [13, 34], CANTEEN_DOOR, TAG, name="Workers' Canteen Door"))
    sets(413, {MAG: MAG_PAGES})
    sets(801, {TORCH: TORCH_PAGES})
    for mid in sorted(RETRAIN):
        print('map %d: %d trainer(s) given the Ch16 roster' % (mid, retrain(mid)))


if __name__ == '__main__':
    main()
