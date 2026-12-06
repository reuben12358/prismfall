#!/usr/bin/env python3
"""story_interlude3: Interlude III "Dead Letters" (story/31_SCRIPT_CH12.md, "INTERLUDE III"), played as Kestrel in
Voss's office at the top of Meridian Spire (983, layouts/story_places.py). A STORY LAYER: it upserts its events by name
into 983's spec (run it after story_places.py) and gives story_ch12.py the page 321's rest benches play at V133 8.

  321 rest benches (story_ch12.rest_pages, V133 8)  rest -> Prismfall.checkpoint -> pf_interlude_start(3) (V119 3,
                     Kestrel's K5 team, his charset) -> the card -> 983 at the door
  983 "Dead Letters" the office (rain on the glass, Voss making tea, Calla by the door), "Kestrel. Come in.", the
                     bundle on the desk, the chipped mug; then the office is walkable: the photograph, the arena model
                     under glass, the sunburst pin, the left-hand drawer
  983 Voss           the AF 290 folder, the Festival, the contract and the gold nib, "Five minutes"; he goes out and
                     Calla glances at the drawer
  983 Contract / Left-hand drawer   Sign the contract (Voss back with fresh tea, "Welcome to the family", Calla's pen
                     through the paper) / Open the drawer (UNIMPRINTED-01: KEYSTONE, the photograph, "Ah.",
                     Prismfall.game_over(:GO_FINE_PRINT): the reload is the bench's checkpoint, V133 8)
                     After signing: the glass wall, "I'm going to make him say it", the courier's letter on :send, the
                     lift down forty floors; pf_interlude_end (V119 0, party back), V133 9, back on the bench, a night's
                     sleep.
Ruby: mapgen/ruby/029_StoryPlaces.rb (PF_IL3_CARD, pfm_il3_mark / pfm_il3_return, pfm_il3_photo).

    python3 -I layouts/story_interlude3.py && python3 -I layouts/story_ch12.py && python3 -I build.py 983 321 --no-preview"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from story_early import P, N, S, IF, CH, MV, page, ev
import story_early as SE
import storylayer as SL

TAG = 'interlude3'
STEP, IL = 'CH12_STEP', 'INTERLUDE_ACTIVE'
ON = {'var': [IL, 3]}                    # V119 >= 3 (only Interlude III ever stands in this room)
OFFICE = 983
SPEC = '983_meridian_voss_office.yaml'
SE.NAMES.update({'VOSS': 'Voss', 'KESTREL': 'Kestrel', 'CALLA': 'Calla'})
DOOR = (10, 12)                          # the office door (the lift lobby beyond)
DESK = (10, 8)                           # where Kestrel stands at the desk, facing it


def K(expr, text, emote=''): return P('KESTREL', expr, text, emote, 'PLAYER')       # the player IS Kestrel here
def VS(expr, text, emote=''): return P('VOSS', expr, text, emote, 'Voss')
def at(e, x, y): e['at'] = [x, y]; return e
def pan(d, n, speed=3): return {'raw': [203, [d, n, speed]]}          # 2 down, 4 left, 6 right, 8 up
def flag(k): return 'pfm?(:%s) == true' % k
def setf(k): return S('pfm_set(:%s)' % k)
def pages_turn(n): return S('%d.times { pbSEPlay("GUI summary change page", 45, 90 + rand(20)); pbWait(0.35) }' % n)


# ============================================================================================ 321: the bench at V133 8
BENCH = [   # story_ch12.rest_pages puts this on both of 321's rest benches at V133 8 ("autorun on sleeping at 321")
    IF('pbConfirmMessage(_INTL("A quiet cushioned alcove beside the lounge. Take a short breather here?")) == true', [
        S('Prismfall.checkpoint'),                       # GO_FINE_PRINT reloads here, before the swap
        S('pfm_fade_out(24)'), S('$player.heal_party if $player'),
        S('pfm_il3_mark'),                               # the bench Kestrel's night ends on
        {'wait': 30},
        IF('pf_interlude_start(3) == true', [
            S('pfm_card(:PF_IL3_CARD, "The same night. Lumen.")'),
            {'transfer': {'map': OFFICE, 'x': DOOR[0], 'y': DOOR[1], 'dir': 'up'}}], [
            # the swap could not start (a plugin missing): don't strand the save at V133 8
            {'var': [STEP, 9]}, S('pfm_fade_in(30)')])])]


# ============================================================================================ 983: the opening
OPEN = [
    MV('Voss', [{'graphic': ['VOSS', 0, 6, 0]}, {'opacity': 255}]),
    MV('Calla', [{'graphic': ['CALLA', 0, 2, 0]}, {'opacity': 255}]),
    # (A tall office at the top of a tower. One wall is glass, and the whole of Lumen is under it, lit up: eleven million
    #  lights. Rain on the glass.)
    S('pfm_fade_in(30)'), pan(8, 6, 3), {'wait': 50},
    S('pbSEPlay("Anim/Water1", 25, 50)'), {'wait': 30}, S('pfm_pan_home(20)'),
    # (Behind a long desk, a silver-haired man in shirtsleeves is making tea. He has a kettle on a hot-plate, a tin of tea
    #  and two mugs. One of them is chipped.) (Calla Wren is by the door with a clipboard. She doesn't look up.)
    S('pbSEPlay("Anim/Water1", 50, 130)'), {'wait': 24},
    MV('player', ['up', 'up', 'up', 'up']),
    MV('Voss', ['turn_down']),
    VS('happy', "Kestrel. Come in. Sit, sit."),
    N('Voss', "You look like you've been rained on. Have you been rained on?"),
    S('pbSEPlay("GUI storage put down", 70, 70)'),
    K('neutral', "(putting the bundle on the desk) I brought them."),
    VS('neutral', "(not touching the bundle) In a minute. Tea first. Milk?"),
    N('Voss', "You take milk. You took milk when you were five and you came to the Lumen Gala with your mother and stole every sugar cube in the hall. I remember."),
    # (He gives Kestrel the chipped mug. He keeps the good one.)
    MV('Voss', ['turn_right']), S('pbSEPlay("Anim/Water1", 50, 150)'), {'wait': 20},
    MV('Voss', ['turn_down']), S('pbSEPlay("GUI storage pick up", 60, 110)'), {'wait': 24},
    {'selfswitch': ['A', True]}]

# ============================================================================================ 983: Voss, the folder
FOLDER = [
    MV('player', ['turn_up']),
    S('pbSEPlay("GUI storage put down", 70, 60)'),
    VS('neutral', "(handing Kestrel a thick folder, string-tied, stamped AF 290 · CROWNHAVEN · SOVEREIGN'S EYES ONLY) As promised. All of it."),
    S('pbSEPlay("GUI storage pick up", 60, 80)'), pages_turn(3),
    "Inside: transcripts. A Sovereign's order in Valen's hand: \"Warden Vane to be held responsible. Her name to be struck.\" A press release written before the event it describes.",
    K('shocked', "He wrote it. Before.", 'dots'),
    N('Kestrel', "He wrote it before it happened."),
    VS('sad', "Your mother was destroyed by a man who thinks he's holding up the sky."),
    N('Voss', "I'd like to help you take the sky off him."),
    VS('neutral', "The Festival's in the spring. Valen will be in the arena, in front of the whole realm."),
    N('Voss', "Meridian would be honoured to sponsor an entrant who has something to say to him."),
    # (A contract on the desk. A pen beside it. Gold nib.)
    S('pbSEPlay("GUI summary change page", 70, 70)'), {'wait': 10}, S('pbSEPlay("GUI storage put down", 50, 140)'),
    setf('il3_contract'),
    N('Voss', "I have to take a call. Five minutes. Read it properly. Read all of it."),
    N('Voss', "I'd hate you to think I'd hidden anything."),
    # (He goes out. Calla stays by the door. As Voss passes her, she glances, once, at the left side of the desk. Then at
    #  Kestrel. Then back at her clipboard.)
    MV('Voss', ['through_on', 'right', 'right', 'right', 'down', 'down', 'down', 'down', 'down', 'down', 'left', 'left'], wait=False),
    {'wait': 44},
    MV('Calla', ['turn_left', 'wait 24', 'turn_up', 'wait 20', 'turn_down'], wait=False),
    MV('Voss', ['left', 'down', 'turn_down']),
    S('pbSEPlay("Door exit", 60, 100)'), MV('Voss', [{'opacity': 0}, {'script': 'moveto(1, 1)'}]),
    {'wait': 30},
    setf('il3_out')]
VOSS_TALK = [IF(flag('il3_out'), [], FOLDER)]

# ============================================================================================ 983: the drawer
FINE_PRINT = [
    # (The drawer slides out without a sound. One file. Very thin.)
    MV('player', [{'script': 'moveto(8, 8)'}, 'turn_up']), {'wait': 30},
    "FILE: UNIMPRINTED-01: KEYSTONE.",
    # (A photograph clipped to the front. A fifteen-year-old on the deck of a ferry in the rain, looking at the camera
    #  without smiling. You, on the Dovetail, the day you landed.)
    S('pfm_il3_photo(true)'), {'wait': 90},
    # (The door opens.)
    S('pbSEPlay("Door enter", 70, 90)'),
    MV('Voss', [{'script': 'moveto(10, 12)'}, 'turn_up', {'opacity': 255}, 'up']),
    S('pfm_il3_photo(false)'),
    MV('player', ['turn_down']),
    VS('neutral', "Ah."),
    # (He doesn't sound angry. He sounds disappointed, the way a teacher is disappointed. He closes the door behind him,
    #  very gently.)
    {'wait': 30}, MV('Voss', ['turn_down', 'wait 16']), S('pbSEPlay("Door exit", 35, 70)'), MV('Voss', ['wait 16', 'turn_up']),
    {'wait': 50},
    S('Prismfall.game_over(:GO_FINE_PRINT)')]
# the second step is a WARNING box (Core 035), the one narration box the game shows (the six-pillar review, 2026-12-06)
WARN_DRAWER = S('pf_warn("Calla looked at that drawer. Mr. Voss said five minutes.")')
DRAWER_ASK = [CH(['Open it.', 'No.'], [FINE_PRINT, []], cancel=2)]

# ============================================================================================ 983: signing, and after
SIGN = [
    # (Kestrel reads it. All of it. It's eleven pages and it's fair, and it's kind, and there's nothing in it.)
    pages_turn(11), {'wait': 20},
    "It's eleven pages and it's fair, and it's kind, and there's nothing in it.",
    # (He signs. The gold nib scratches.)
    {'wait': 20}, S('3.times { pbSEPlay("Anim/Slash1", 25, 150); pbWait(0.18) }'), {'wait': 30},
    # (Voss comes back in with a fresh pot of tea and sees the signature and smiles like a father at a school prize-giving.)
    S('pbSEPlay("Door enter", 60, 100)'),
    MV('Voss', [{'script': 'moveto(10, 12)'}, 'turn_up', {'opacity': 255}, 'through_on', 'up', 'right', 'right', 'right',
                'up', 'up', 'up', 'turn_left']),
    S('pbSEPlay("GUI storage put down", 60, 90)'), {'wait': 16},
    MV('player', ['turn_right']), MV('Voss', ['turn_left']), S('pf_emote("Voss", :heart)'),
    VS('happy', "Welcome to the family."),
    # (Out of Voss's sight, Calla writes something on her clipboard, and then crosses it out so hard the pen goes
    #  through the paper.)
    MV('Calla', ['turn_down']), S('2.times { pbSEPlay("Anim/Slash1", 30, 140); pbWait(0.3) }'),
    {'wait': 20}, S('pbSEPlay("Anim/Slash10", 50, 120)'), {'wait': 40},
    setf('il3_signed')]
LETTER = [   # [if :ch12_letter == :send]
    # (A Gale Post courier at the office door, out of breath, with one letter and a Postmark in the corner. Calla takes it
    #  and, without a word, puts it in Kestrel's hand on his way out.)
    S('pbSEPlay("Door enter", 70, 110)'),
    MV('Courier', [{'graphic': ['NPC 13', 0, 8, 0]}, {'script': 'moveto(10, 12)'}, {'opacity': 255}]),
    S('3.times { pbSEPlay("Player jump", 30, 70); pbWait(0.4) }'),
    MV('Calla', ['turn_left', 'left', 'turn_down']), S('pbSEPlay("GUI storage pick up", 60, 110)'),
    MV('Courier', ['turn_down', {'opacity': 0}, {'script': 'moveto(1, 2)'}]),
    MV('Calla', ['turn_left']),
    MV('player', ['down', 'down', 'down', 'turn_right']),
    S('pbSEPlay("GUI storage put down", 50, 120)'), {'wait': 24},
    MV('player', ['turn_down']), MV('Calla', ['right', 'turn_down'], wait=False)]
WALK_OUT = [MV('player', ['down', 'down', 'down', 'turn_down'])]
AFTER = [
    # (After the signing. Kestrel at the glass wall with the chipped mug, looking down at the city. Lumen's eleven
    #  million lights.)
    S('pfm_fade_out(24)'),
    MV('player', [{'script': 'moveto(12, 3)'}, 'turn_up']), MV('Voss', [{'script': 'moveto(13, 6)'}, 'turn_left']),
    S('pfm_tone(-60, -56, -10, 40, 0)'), S('pfm_fade_in(30)'), pan(8, 2, 3), {'wait': 60},
    K('neutral', "(to his reflection) I'm going to make him say it."),
    N('Kestrel', "In front of everyone. Her name."),
    # (Behind him, on the desk, the bundle of letters. Voss hasn't untied it. He never does, in front of Kestrel.)
    S('pfm_pan_home(20)'), pan(2, 3, 3), {'wait': 60}, S('pfm_pan_home(20)'),
    MV('player', [{'script': 'moveto(10, 8)'}, 'turn_down']),
    IF("pf_choice(:ch12_letter) == :send", LETTER, WALK_OUT),
    # (He reads it in the lift. The lift goes down forty floors. He doesn't move the whole way.)
    MV('player', ['through_on', 'down', 'through_off']), S('pbSEPlay("Door exit", 70, 90)'),
    S('pfm_fade_out(30)'), MV('player', [{'opacity': 0}]),
    S('pbSEPlay("Elevator moving", 70, 80)'), {'wait': 140}, S('pbSEPlay("Elevator end", 70, 80)'), {'wait': 40},
    S('pf_interlude_end'),                                # V119 0, the PC's party and charset back
    {'var': [STEP, 9]},
    MV('player', [{'opacity': 255}]),
    S('pfm_tone(0, 0, 0, 0, 0)'),
    S('pfm_il3_return'),                                  # back on the Skyreach bench; a night's sleep
    {'heal': 0},
    S('pfm_fade_in(40)')]
CHOICE = [IF(flag('il3_signed'), [], [
    IF('$game_player.x != 10 || $game_player.y != 8', [MV('player', [{'script': 'moveto(10, 8)'}, 'turn_up'])]),
    {'label': 'choose'},
    CH(['Sign the contract.', 'Open the left-hand drawer.'], [
        SIGN + AFTER,
        [WARN_DRAWER] + DRAWER_ASK + [{'jump_label': 'choose'}]], cancel=0)])]
DRAWER = [IF(flag('il3_out') + ' && !pfm?(:il3_signed)', [
    WARN_DRAWER] + DRAWER_ASK, [
    "The desk's left-hand drawer. It isn't locked."])]


def events():
    return [
        at(ev('Dead Letters', page([]), page(OPEN, cond=ON, trigger='autorun'), page([], cond=dict(ON, self='A'))), 0, 0),
        at(ev('Voss', page([], through=True), page(VOSS_TALK, 'VOSS', 'down', cond=ON)), 10, 5),
        at(ev('Calla', page([], through=True), page([], 'CALLA', 'down', cond=ON)), 12, 11),
        at(ev('Courier', page([], through=True)), 1, 2),
        at(ev('Contract', page([IF(flag('il3_contract'), [IF(flag('il3_out'), CHOICE, [
            "A contract on the desk. A pen beside it. Gold nib."])], VOSS_TALK)], cond=ON)), 10, 7),   # across the desk
        at(ev('Left-hand drawer', page(DRAWER, cond=ON)), 8, 7),
        at(ev('Sunburst pin', page([
            "The gold sunburst pin, set apart on a velvet square. Looked at closely, the rays are uneven, like teeth.",
            K('neutral', "Like a key.")], cond=ON)), 9, 7),
        at(ev('Kettle', page(["A kettle on a hot-plate, a tin of tea and two mugs. One of them is chipped."], cond=ON)), 11, 7),
        at(ev('Arena model', page([
            S('pfm_arena_model'),
            "A circular arena with a crown-shaped roof and eighteen pillars. The plaque: \"THE PRISM ARENA. Crownhaven. Festival of Champions.\"",
            K('neutral', "...It looks like a lock.")], cond=ON)), 16, 8),
        at(ev('Office door', page([], through=True),
              page([IF(flag('il3_signed'), [], [S('pbSEPlay("Player bump", 60, 80)'), MV('player', ['up'])])],
                   cond=ON, trigger='touch', through=True)), DOOR[0], DOOR[1] + 1)]


def main():
    print('map %d: %d events' % (OFFICE, SL.patch(SPEC, OFFICE, events(), None, TAG)))


if __name__ == '__main__':
    main()
