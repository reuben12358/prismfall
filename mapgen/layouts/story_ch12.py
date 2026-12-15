#!/usr/bin/env python3
"""story_ch12: the Chapter 12 story beats ("Dead Letters", story/31_SCRIPT_CH12.md) on Gemini's Skyreach maps
(mapgen/layouts/skyreach_town.py 320-326, skyreach_gym.py 330-333; commit 93247888, "Act 3 Batch 3J"). A STORY LAYER
(storylayer.py): it upserts its events by name into those specs and replaces the pages of a few of Gemini's events;
the tiles, headers and every other event stay as Gemini built them.

V133 CH12_STEP (design/FLAGS.md) on the built maps:
  732 "The mail-ship"        0 -> 1: on the mail-ship's arrival from 730 (Ch11's close boards it): Chapter 12's card, the
                             deck plate (pfm_deck, ruby/028_Skyreach.rb), the Captain's Mate, the Wyrm along the
                             lightning, the mooring horn; the loader hands your bag down
  -        724-726 the Cloudstair (Gemini's): the porter's line, 726's searchlight sweeps; the gate lands on 320 (19, 46)
  740 "Half a Second"        9 -> 10, V102 13: at the plaza's rain-pool on the way north (a zone: y <= 33, or near the
                             pool); the reflection turns its head 15 frames late
  320 "Arrival (Skyreach)"   1 -> 2: Chapter 12's card (once a save), the pan up the needle, dusk, the searchlights,
                             nine strokes, the curfew screens, two officers with Lattice-glass wrist-bands; quest line
  320 "Gym door slate"       V133 < 4: the Gale Post's hangar door is shut (Guest of the Post and the drill first)
  325 "Guest of the Post"    2 -> 3: Larch sorting badly, Odessa down the rope onto the table, the bands, the Wyrm's
                             shape ("the Spire's core"), the broadcast plan; Gemini's Larch / Odessa get the pages
  326 "Flight Safety"        3 -> 4 (comedy, the afternoon): the drill, "(Let go of the rope)", six feet; then the
                             first mirror gag at the puddle on the way back in (Kit: "Do it again!")
  330-332 Gym 11 walked (proofs: mapgen/puzzles/galepost.py); 333 "Warden Odessa Gale": the script's words, the
                             double battle Prismfall.gym_battle(pfm_gym(:LEADER_ODESSA), double: true) ([LEADER_ODESSA,
                             Odessa]; her team untouched), POSTMARK BADGE, eleven notes, TM51 Roost, 4 -> 5
  321 the rest benches       V133 5: "Midnight" (night, the knock at the window, Odessa upside down from the gutter,
                             Prismfall.checkpoint, the roofs) -> 744 when it is built; otherwise back at the bench, still 5
  324 the Spire lift         shut before V133 5 (Gemini's Relay Engineer line), then up to 744 (Gemini's batch 6C)
  746 "The Broadcast"        5 -> 6: the Larch Papers at the relay crown (S131), Voss on every screen (the
                             reboot's live hijack), the bomb, SIGNAL LOST -> 745
  745 "The Descent"          V133 6: the stair in the smoke, the SPLITTER CASING (pfm_item; S743), Larch's and Odessa's
                             lines; 745's core housing moves once (staged, no boxes); then down and out to 325
  325 "The Raid"             6 -> 7: in from the balcony, the Directorate in the hall, Marchetti and her Manectric,
                             TrainerBattle.start(:MERIDIAN_MARCHETTI, "Helene") on :STORMFRONT, the skiff into the storm,
                             "Get me an airship", S132
  325 "Archive door"         V133 7: a sound from the archive -> 332's Dead-Letter Archive wing (Gemini folded GYM_PUZZLES'
                             334 into 332: x 21-26, y 4-19)
  332 "K5"                   7 -> 8: Kestrel at the ABROAD hole, Prismfall.rival_battle(:RIVAL_KESTREL, "Kestrel", 5,
                             field: :STORMFRONT) (Rival.version_for(5) = 50 + starter slot; Hard +100, Casual +200), the
                             ladder, the falling letter, :ch12_letter keep / send / burn (MORWEN'S LETTER on :keep), S133,
                             V114 KESTREL_STAGE 2, Odessa back from the storm; out to 325
  322 Mart Clerk             V133 >= 7, once: "Status" (the terminal turned round, SUSPENDED, "Cash.")
  321 "Dawn news"            V133 >= 7, once: the Center's screens in Meridian blue (WANTED FOR QUESTIONING)
  321 rest benches       8 -> 9: INTERLUDE III as Kestrel in Voss's office (983, Claude's story_places.py; the scene is
                             layouts/story_interlude3.py); 9 -> 10 "Half a Second" on Gemini's 740
"No side content between V133 5 and 8": the sky-river guides' HM05 (323) and the archive's carousel / coffer (332)
wait for V133 >= 8. Gemini's beats that spoiled later ones are re-staged: 332's Quarantine pigeonhole read Morwen's
letter aloud before K5 (now: the bundle, Kit's warning, empty after K5); 326's placard and Kit told the drill before it
happened; 324's Cloud-Gazer told the half-second reflection (Ch12's last beat). Gym 11 fix (mapgen/puzzles/galepost.py
found it): 332's two return chutes now land on a free tile and are not Through (they could put the player inside a mail
sack, and a sack pushed onto the ledge's chute sealed the ledge). Night tint: V133 2 (the curfew) and 5-7
(after the gym: midnight, the raid); 3-4 is the next afternoon (15_COMEDY: "Flight Safety" in the afternoon).

Mid-battle lines (Odessa's Mega Pidgeot and "Taxi", K5's Aegislash "Morwen") are PrismfallSpeech LINES / BARKS
(plugins/Prismfall Z-Power 005 / 006).

Run after skyreach_town.py / skyreach_gym.py (they rewrite these specs from scratch):
    python3 -I layouts/story_ch12.py && python3 -I build.py 320 321 322 323 324 325 326 330 331 332 333 --no-preview"""
import copy, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from story_early import P, N, S, IF, CH, MV, page, ev
import story_early as SE
import storylayer as SL
import yaml

TAG = 'ch12'
STEP = 'CH12_STEP'
SE.NAMES.update({'ODESSA': 'Odessa', 'LARCH': 'Larch', 'MARCHETTI': 'Marchetti', 'KESTREL': 'Kestrel'})
FILES = {730: '730_anchorhold.yaml', 732: '732_the_tetherline.yaml', 724: '724_cloudstair_lower.yaml',
         726: '726_cloudstair_summit.yaml', 740: '740_conductors_causeway.yaml',
         320: '320_skyreach_mast_ward.yaml', 321: '321_skyreach_pc.yaml', 322: '322_skyreach_mart.yaml',
         323: '323_skyreach_lower_gantries.yaml', 324: '324_skyreach_skybridge_ward.yaml', 325: '325_gale_post_hall.yaml',
         326: '326_skyreach_smugglers_gantry.yaml', 330: '330_skyreach_gym_330.yaml', 331: '331_skyreach_gym_331.yaml',
         332: '332_skyreach_gym_332.yaml', 333: '333_skyreach_gym_333.yaml',
         744: '744_stormwatch_spire_1f.yaml', 745: '745_stormwatch_spire_2f.yaml', 746: '746_stormwatch_spire_roof.yaml'}
NIGHT = 'pfm_tone(-58, -62, -6, 50, %d)'            # the curfew: searchlit night under the storm
OFFICER = 'trainer_MERIDIAN_DIRECTORATE'
DAWN = [   # the dawn news (Center screens; story/31 "The dawn news")
    'SCREEN: "—Hollow sympathiser Imelda Larch, who last night bombed Skyreach\'s Stormwatch relay in an attempt to—"',
    'SCREEN (Meridian Spokesman): "We are cooperating fully with the Directorate. Professor Larch\'s state of mind has been a concern to her former colleagues for some time."',
    'SCREEN: ◆ LARCH: WANTED FOR QUESTIONING ◆']


def V(n, **kw): return dict({'var': [STEP, n]}, **kw)
def at(e, x, y): e['at'] = [x, y]; return e
def show(sheet, d=8): return [{'graphic': [sheet, 0, d, 0]}, {'opacity': 255}]
def hide(): return [{'opacity': 0}]
def walk_on(name, x, y):
    """an actor with no look of its own: a scene's move route gives it one (and takes it away)"""
    return at(ev(name, page([], through=True)), x, y)
def moveto(who, x, y, face):
    return MV(who, [{'script': 'moveto(%d, %d)' % (x, y)}, 'turn_' + face])
def notes(n, pitch=70):
    """the badge case sings: one note a badge (Ch7 six, Ch8 seven)"""
    return S('%d.times { |i| pbSEPlay("Anim/HealBell", 70, %d + i * 5); pbWait(0.2) }\npfm_flash(255, 250, 230, 10, 80)' % (n, pitch))
def quest(text):
    """the Eighteen Roads entry: made, or its text moved on (Ch7's pattern)"""
    t = text.replace('"', '\\"')
    return S('if !pfm_quest(:eighteen_roads, "Eighteen Roads", "%s")\n'
             '  $PokemonGlobal.pf_quests[:eighteen_roads][:text] = "%s"\n'
             '  pbMessage("\\\\se[GUI save choice]" + _INTL("QUEST LOG: \\"Eighteen Roads\\" — %s"))\n'
             'end' % (t, t, t))
def step_is(*vals): return '[%s].include?($game_variables[@@CH12_STEP])' % ', '.join(str(v) for v in vals)
BACK = MV('player', ['dir_fix_on', 'backward', 'dir_fix_off'])
def curfew_night():
    """outdoor maps: the night tint while it is night in the script (V133 2 and 5-7); erased for the visit"""
    return at(ev('Curfew night', page([]),
                 page([IF(step_is(2, 5, 6, 7), [S(NIGHT % 0)]), {'erase': True}], cond=V(2), trigger='parallel'),
                 page([], cond=V(8))), 0, 1)


# ============================================================================================ 320 the Mast Ward: arrival
ARRIVAL = [   # autorun at the Cloudstair's top gate, V133 1 -> 2
    S('pf_chapter_card(12)'),                                                       # once a save (the mail-ship's, if any)
    S('pfm_fade_out(8)'), moveto('player', 19, 42, 'up'), S('pfm_fade_in(16)'),
    # (Skyreach. A city built up the outside of a needle: platforms bolted to the masts, skybridges strung between them,
    #  airships nosed into docking cradles like bees into a comb. Everything creaks. Everything is lit.)
    {'raw': [203, [8, 14, 3]]},                                                     # up the needle
    S('3.times { |i| pbSEPlay("Anim/Wind1", 50, 60 + i * 6); pbWait(0.6) }'),
    S('pbSEPlay("Door slide", 35, 45)'), {'wait': 24},                             # everything creaks
    # (At dusk, from the highest mast, a searchlight comes on. Then another. Then a dozen, sweeping the bridges.)
    S('pfm_tone(-40, -50, -6, 40, 30)'),
    S('pbSEPlay("PC open", 70, 50)\npfm_flash(220, 235, 255, 6, 70)'), {'wait': 24},
    S('pbSEPlay("PC open", 70, 56)\npfm_flash(220, 235, 255, 6, 70)'), {'wait': 16},
    S('10.times { |i| pbSEPlay("PC open", 35, 60 + i * 4); pfm_flash(210, 230, 255, 3, 36); pbWait(0.12) }'),
    S('9.times { pbSEPlay("Anim/HealBell", 80, 45); pbWait(0.75) }'),              # a bell, nine strokes
    S('pfm_screens(2)'),
    'SCREEN: ◆ MANDATE CURFEW IN EFFECT 21:00–06:00 ◆ Remain indoors. The Directorate thanks you for your patience.',
    S('pfm_pan_home(24)'),
    S(NIGHT % 20),
    # (On the nearest bridge, two Directorate officers walk past. Each has a steel band on the wrist, with a bead of
    #  cloudy glass set in it.)
    MV('Officer (bridge) 1', show(OFFICER, 4) + ['through_on'] + ['left'] * 9, wait=False),
    MV('Officer (bridge) 2', ['wait 8'] + show(OFFICER, 4) + ['through_on'] + ['left'] * 9),
    {'waitmove': True},
    MV('Officer (bridge) 1', ['turn_down'], wait=False), MV('Officer (bridge) 2', ['turn_down']),
    S('pbSEPlay("Ring Glass Harmonic", 45, 140)\npfm_glow(14, 18, 34, 8, 12)'),   # the cloudy beads catch the searchlight
    MV('Officer (bridge) 1', ['left'] * 9 + hide(), wait=False),
    MV('Officer (bridge) 2', ['wait 8'] + ['left'] * 9 + hide()),
    {'var': [STEP, 2]},
    quest('Find the Gale Post Hall. Odessa Gale\'s gym is the Post itself.')]

GYM_SLATE = [   # the Gale Post's hangar door before the drill (V133 < 4): Odessa is out flying
    IF('$game_variables[@@CH12_STEP] < 4', [
        S('pbSEPlay("Player bump", 80, 80)'),
        'A slate hangs on the hangar door, chalked in big round letters: "GONE FLYING. SMUGGLERS\' GANTRY. — O.G."',
        BACK])]


def events_320():
    return [
        at(ev('Arrival (Skyreach)', page([]), page(ARRIVAL, cond=V(1), trigger='autorun'), page([], cond=V(2))), 0, 0),
        walk_on('Officer (bridge) 1', 29, 37), walk_on('Officer (bridge) 2', 30, 37),
        curfew_night(),
        at(ev('Gym door slate', page(GYM_SLATE, trigger='touch', through=True), page([], cond=V(4), through=True)), 20, 11)]


# ============================================================================================ 321 the Center
MIDNIGHT = [   # the rest bench at V133 5: "Midnight" (night; story/31 "Map 321 -> 744")
    IF('pbConfirmMessage(_INTL("A quiet cushioned alcove beside the lounge. Take a short breather here?"))', [
        S('pfm_fade_out(20)'), S('$player.heal_party if $player'),
        moveto('player', 1, 12, 'left'), {'wait': 40},
        S(NIGHT % 30),                                                              # from black to the night
        # (Night. A knock at the Center's window, not the door. Odessa, hanging upside down from the gutter.)
        S('pbSEPlay("Anim/Knock", 70, 110)\npbWait(0.3)\npbSEPlay("Anim/Knock", 70, 110)'), {'wait': 20},
        MV('Odessa (window)', show('ODESSA', 6) + ['through_on', {'jump': [0, 0]}]),
        S('pf_emote(:player, :exclaim)'),
        P('ODESSA', 'neutral', "Curfew's on, so we're going over the roofs. Keep low.", '', 'Odessa (window)'),
        N('Odessa', "Don't look at the searchlights; they're slower than they look and faster than you think."),
        S('Prismfall.checkpoint'),
        # (Fade. Rooftops, skybridges, a ladder up the outside of a mast with the city falling away underneath.)
        S('pfm_fade_out(24)'), MV('Odessa (window)', hide()),
        S('pbSEPlay("Anim/Wind5", 60, 70)\npbWait(0.8)\n4.times { pbSEPlay("Player jump", 50, 80); pbWait(0.35) }\n'
          'pbSEPlay("Anim/Wind1", 60, 60)\npbWait(0.8)\n6.times { |i| pbSEPlay("Mining iron", 30, 90 + i * 4); pbWait(0.3) }'),
        IF('pbRgssExists?("Data/Map744.rxdata")',
           [S('$game_temp.player_new_map_id = 744\n$game_temp.player_new_x = 10\n$game_temp.player_new_y = 22\n'
              '$game_temp.player_new_direction = 8\n$scene.transfer_player')],
           [S('pbSEPlay("Player bump", 70, 70)'), {'wait': 20}, S('pfm_fade_in(20)')])])]   # 744-746 are not built


def rest_pages(spec):
    """Gemini's two rest benches: its rest, "Midnight" at V133 5, and Interlude III at V133 8"""
    out = {}
    for name in ('Guest Rest Bench', 'Guest Rest Bench East'):
        e = next(e for e in spec['events'] if e.get('name') == name)
        rest = copy.deepcopy(e['pages'][0]['commands'])
        import story_interlude3                      # Interlude III: the bench at V133 8 -> Voss's office (983)
        out[name] = [page(rest), page(MIDNIGHT, cond=V(5)), page(rest, cond=V(6)),
                     page(story_interlude3.BENCH, cond=V(8)), page(rest, cond=V(9))]
    return out


DAWN_NEWS = [   # the first time the PC passes a Center screen after V133 7
    {'wait': 10},
    S('pfm_screens(3)'), S('pfm_tone(-30, -10, 40, 30, 12)'),
    DAWN[0], DAWN[1],
    S('pbSEPlay("Glitch Tear Static", 50, 80)'), DAWN[2],
    S('pfm_fade_in(16)'),
    {'selfswitch': ['A', True]}]


def events_321():
    return [at(ev('Dawn news', page([]), page(DAWN_NEWS, cond=V(7), trigger='autorun'), page([], cond={'self': 'A'})), 0, 0),
            walk_on('Odessa (window)', 0, 12)]


# ============================================================================================ 322 the Mart: "Status"
MART_STOCK = 'pbPokemonMart([:POKEBALL, :GREATBALL, :ULTRABALL, :WINGBALL, :QUICKBALL, :DUSKBALL, :HYPERPOTION, :MAXPOTION, :FULLRESTORE, :FULLHEAL, :REVIVE, :MAXREPEL, :ESCAPEROPE])'
MART_CLERK = [
    IF('$game_variables[@@CH12_STEP] >= 7 && !$game_self_switches[[322, @event_id, "A"]]', [
        MV('Mart Clerk', ['turn_down', 'wait 10', 'turn_right']),                   # turning the terminal round
        S('pbSEPlay("PC access", 70, 80)'),
        N('Mart Clerk', "I'm so sorry."),
        N('Mart Clerk', "It just came through. I didn't do it."),
        'TERMINAL: Fellowship status: SUSPENDED. Priority services withdrawn. Please present yourself to a Directorate officer at your earliest convenience.',
        N('Mart Clerk', "I can still sell you things. Cash."),
        N('Mart Clerk', "I'm not supposed to. I'm going to."),
        S('$game_self_switches[[322, @event_id, "A"]] = true')],
       [N('Mart Clerk', "Welcome to Skyreach Mart! Wing Balls, Full Restores, and Max Potions — stocked for high-altitude flight!")]),
    S(MART_STOCK)]


# ============================================================================================ 325 the Gale Post Hall
GUEST = [   # autorun on entering, V133 2 -> 3
    S('pfm_fade_out(1)'), moveto('player', 12, 15, 'up'), S('pfm_fade_in(12)'),
    MV('player', ['up', 'up', 'up']),
    # (A hangar-sized sorting hall inside the spire. Pigeonholes up to the roof, rope ladders, letter sacks sliding on
    #  overhead rails, Pelipper and Corvisquire coming and going through round doors in the walls like a dovecote.)
    S('pbSEPlay("Fly", 50, 110)'), MV('Hall Pelipper', [{'jump': [0, 0]}], wait=False),
    S('pbSEPlay("Cries/PELIPPER", 40, 120)'), MV('Hall Corvisquire', [{'jump': [0, 0]}, 'turn_up', 'wait 6', 'turn_left']),
    # (At a sorting table at the far end ... a grey-haired woman is sorting letters very fast and very badly.)
    MV('player', ['left'] * 6 + ['up', 'up', 'turn_left']),
    MV('Professor Larch', ['turn_left', 'wait 4', 'turn_right', 'wait 4', 'turn_left', 'wait 4', 'turn_right'], wait=False),
    S('3.times { pbSEPlay("GUI storage put down", 60, 130); pbWait(0.2) }'), {'waitmove': True},
    S('pfm_face("Professor Larch", :player)'),
    P('LARCH', 'happy', "\\PN! You found it. Of course you found it.", '', 'Professor Larch'),
    N('Larch', "Did you come up the Cloudstair? Don't tell me. I know you did."),
    N('Larch', "You've got that look. The rock-dust look."),
    # (A young woman drops down a rope from a pigeonhole twenty feet up and lands on the table.)
    S('pbSEPlay("Fly", 60, 140)'),
    MV('Warden Odessa', [{'opacity': 0}, 'through_on', {'script': 'moveto(6, 5)'}, {'graphic': ['ODESSA', 0, 2, 0]}, {'opacity': 255},
                         {'jump': [-1, 4]}, 'turn_right']),
    S('pbSEPlay("Anim/Crash", 40, 130)'),
    S('pfm_face(:player, "Warden Odessa")'),
    P('ODESSA', 'happy', "So this is the famous one. No colour on the scanners.", '', 'Warden Odessa'),
    N('Odessa', "You'd make a great smuggler."),
    P('ODESSA', 'smug', "Odessa Gale. I run the Post and the Post runs me.", '', 'Warden Odessa'),
    N('Odessa', "Skyreach's got one law: the wind doesn't care."),
    N('Odessa', "Everything else is negotiable."),
    P('LARCH', 'neutral', "Odessa's been kind enough to hide me. In plain sight.", '', 'Professor Larch'),
    N('Larch', "Nobody looks at a woman sorting mail."),
    P('ODESSA', 'neutral', "She's terrible at it.", '', 'Warden Odessa'),
    N('Odessa', "Three letters to Lumen in the Isenmar hole this morning."),
    S('pfm_face(:player, "Professor Larch")'), {'wait': 16},                         # (lower)
    P('LARCH', 'neutral', "Did you see the officers on the bridges? The bands on their wrists?", '', 'Professor Larch'),
    N('Larch', "Lattice-glass. Meridian can't buy a Warden's ring off the Hearthguild, so it grows its own keystones."),
    N('Larch', "A Warden's ring asks a heartstone to open. Theirs pry it open."),
    P('LARCH', 'sad', "If they come for me tonight and Marchetti's dog changes shape on you, don't stand there gawping.", '', 'Professor Larch'),
    P('LARCH', 'neutral', "And the dragon. The crews' dragon in the storm.", '', 'Professor Larch'),
    N('Larch', "I've seen the drawings they make of it."),
    S('pbSEPlay("Anim/Thunder1", 30, 60)'), {'wait': 20},                           # far off, the storm
    P('LARCH', 'shocked', "That's impossible. That's the shape of the Spire's core.", 'dots', 'Professor Larch'),
    N('Larch', "I signed off on that core. It was a battery."),
    {'wait': 20},
    P('LARCH', 'neutral', "I'm going to say something tonight, \\PN. On every screen.", '', 'Professor Larch'),
    N('Larch', "Odessa's relays reach every Center in Velmora, and every Center has a screen now, thanks to the Mandate."),
    N('Larch', "Meridian built me an audience."),
    P('LARCH', 'sad', "Everything I wrote in AF 292. The report they buried.", '', 'Professor Larch'),
    N('Larch', "Rimeholt's in it. Cindervault's in it. The Ebb's in it. Lumen's Plate."),
    N('Larch', "I predicted all of it, and then I took their money and I let them bury it."),
    P('LARCH', 'neutral', "And a Lattice technician in Rimeholt sent me something on the ship you came in on.", '', 'Professor Larch'),
    N('Larch', "The last hour of Tower Three. Signed \"Tage\"."),
    N('Larch', "I don't know who Tage is. I'd like to buy him a drink."),
    P('ODESSA', 'neutral', "Midnight. Stormwatch Spire. The relay crown's at the top of the storm.", '', 'Warden Odessa'),
    N('Odessa', "Get your badge first."),
    N('Odessa', "If tonight goes how I think it'll go, there won't be a gym tomorrow."),
    MV('Warden Odessa', [{'jump': [3, 0]}, 'through_off', 'turn_down']),            # off the table
    S('pfm_fade_out(30)'), {'var': [STEP, 3]}, {'wait': 20}, S('pfm_fade_in(30)')]   # morning

LARCH_TALK = [IF('$game_variables[@@CH12_STEP] >= 5', [
    P('LARCH', 'neutral', "I'm going to say something tonight, \\PN. On every screen.", '', 'Professor Larch'),
    N('Larch', "Meridian built me an audience.")], [
    P('LARCH', 'neutral', "Odessa's been kind enough to hide me. In plain sight.", '', 'Professor Larch'),
    N('Larch', "Nobody looks at a woman sorting mail.")])]
ODESSA_TALK = [IF('$game_variables[@@CH12_STEP] >= 5', [
    P('ODESSA', 'neutral', "Get some sleep. Not too much. Midnight.", '', 'Warden Odessa')], [
    IF('$game_variables[@@CH12_STEP] >= 4', [
        P('ODESSA', 'happy', "You heard her. Lecture fourteen. Don't let me forget.", '', 'Warden Odessa')], [
        P('ODESSA', 'neutral', "Midnight. Stormwatch Spire. The relay crown's at the top of the storm.", '', 'Warden Odessa'),
        N('Odessa', "Get your badge first.")])])]
ODESSA_AFTER = [
    P('ODESSA', 'neutral', "They'll shut the Post, you know. Not today. Some day soon. \"Pending review.\"", '', 'Warden Odessa'),
    P('ODESSA', 'smug', "Let them. The wind doesn't care.", '', 'Warden Odessa')]
HALL_PAGES = {
    'Professor Larch': [page(LARCH_TALK, 'LARCH', 'down'), page([], cond=V(6))],
    'Warden Odessa': [page([]), page(ODESSA_TALK, 'ODESSA', 'down', cond=V(3)), page([], cond=V(6)),
                      page(ODESSA_AFTER, 'ODESSA', 'down', cond=V(8))]}

RAID = [   # autorun, the stair down 746 -> 745 -> 325; V133 6 -> 7
    S('pfm_fade_out(1)'),
    moveto('player', 20, 10, 'left'),
    MV('Larch (raid)', show('LARCH', 4) + [{'script': 'moveto(21, 9)'}], wait=False),
    MV('Odessa (raid)', show('ODESSA', 4) + [{'script': 'moveto(21, 11)'}], wait=False),
    MV('Officer (raid) 1', show(OFFICER, 6) + [{'script': 'moveto(15, 9)'}], wait=False),
    MV('Officer (raid) 2', show(OFFICER, 6) + [{'script': 'moveto(15, 11)'}], wait=False),
    MV('Officer (raid) 3', show(OFFICER, 8) + [{'script': 'moveto(12, 13)'}], wait=False),
    MV('Officer (raid) 4', show(OFFICER, 6) + [{'script': 'moveto(8, 11)'}], wait=False),
    MV('Marchetti (raid)', show('MARCHETTI', 2) + [{'script': 'moveto(17, 6)'}], wait=False),
    MV('Manectric (raid)', show('Followers/MANECTRIC', 2) + [{'script': 'moveto(16, 6)'}, 'step_anime_on'], wait=False),
    MV('Postmaster Halloran', ['turn_down'], wait=False), MV('Senior Mail Sorter', ['turn_down'], wait=False),
    {'wait': 4},
    S('pfm_tone(-40, -46, -20, 40, 20)'),                                           # from black to the hall's lamps, low
    # (Sacks spilled across the floor, Pelipper screaming in the rafters, couriers with their hands up. Directorate
    #  officers everywhere.)
    S('pbSEPlay("Cries/PELIPPER", 80, 130)'), MV('Hall Pelipper', [{'jump': [0, 0]}, {'jump': [0, 0]}], wait=False),
    S('pbSEPlay("Fly", 70, 120)'), S('pf_act("Postmaster Halloran", :shudder)'), S('pf_act("Senior Mail Sorter", :shudder)'),
    {'wait': 20},
    S('pfm_face(:player, "Marchetti (raid)")'),
    P('MARCHETTI', 'neutral', "Professor Larch. Warden Gale. And our Fellowship guest.", '', 'Marchetti (raid)'),
    N('Marchetti', "Good. Everyone I wanted, in one room."),
    N('Marchetti', "Nobody is under arrest. You're all under protection."),
    N('Marchetti', "A Hollow Plate Splitter has just destroyed public infrastructure, and the Directorate's first duty is your safety."),
    P('LARCH', 'angry', "A Hollow— You did that. Your people did that.", '', 'Larch (raid)'),
    P('MARCHETTI', 'neutral', "Professor. You'll want to be careful what you say in front of witnesses.", '', 'Marchetti (raid)'),
    N('Marchetti', "It's all being written down."),
    MV('Odessa (raid)', ['turn_left']),                                              # to the PC, not moving her lips
    P('ODESSA', 'neutral', "Skiff. Gantry. Two minutes.", '', 'Odessa (raid)'),
    N('Odessa', "Keep her busy."),
    # (coming down the catwalk stair) - and behind the PC, Odessa and Larch slip out by the balcony
    MV('Marchetti (raid)', ['down', 'down', 'down', 'right', 'down', 'turn_right'], wait=False),
    MV('Manectric (raid)', ['wait 8', 'down', 'down', 'down', 'right', 'down', 'turn_right'], wait=False),
    MV('Odessa (raid)', ['through_on', 'right', 'right', 'up'] + hide(), wait=False),
    MV('Larch (raid)', ['through_on', 'wait 6', 'right', 'right'] + hide(), wait=False),
    P('MARCHETTI', 'neutral', "You're not under arrest.", '', 'Marchetti (raid)'),
    {'waitmove': True},
    N('Marchetti', "You're under protection."),
    N('Marchetti', "Learn the difference before it's taught to you."),
    S('Prismfall.set_field_rule(:STORMFRONT)'),
    IF('TrainerBattle.start(:MERIDIAN_MARCHETTI, "Helene")', [                       # LOSE: whiteout, the raid replays
        MV('Manectric (raid)', [{'opacity': 0}]), S('pbSEPlay("Battle recall", 70, 100)'),   # recalling it, not hurried
        P('MARCHETTI', 'neutral', "Fine.", '', 'Marchetti (raid)'),
        N('Marchetti', "I'll note that you resisted protection."),
        # (Behind her, through the hall's round doors, a skiff drops off the Smugglers' Gantry into the dark: a wing,
        #  a basket, a rope, two figures.)
        S('pfm_face(:player, "East Balcony to Skybridge Ward")'),
        MV('Skiff (seen)', show('ODESSA', 2) + ['through_on', {'speed': 2}, 'down', {'opacity': 160}, 'down', {'opacity': 80}, 'down'] + hide(), wait=False),
        S('pbSEPlay("Anim/Wind5", 70, 80)'), {'wait': 40},
        S('pbSEPlay("Anim/Wind1", 30, 120)'),
        N('Larch (off)', "—LECTURE FOURTEEN—"),
        # (The skiff goes up into the storm wall, into the lightning, and doesn't come out.)
        S('pbSEPlay("Anim/Thunder1", 80, 70)\npfm_flash(230, 220, 255, 6, 120)'), {'wait': 30},
        S('pfm_face("Marchetti (raid)", :player)'),
        P('MARCHETTI', 'angry', "Get me an airship. Any airship.", '', 'Marchetti (raid)'),
        MV('Officer (raid) 2', ['turn_right']),
        N('Directorate Officer', "Director, nothing flies into the Stormfront. Only the Post."),
        {'switch': ['CH12_GALE_RAID', True]}, {'var': [STEP, 7]},
        S('pfm_fade_out(16)'),
        MV('Marchetti (raid)', hide(), wait=False), MV('Officer (raid) 1', hide(), wait=False),
        MV('Officer (raid) 2', hide(), wait=False), MV('Officer (raid) 3', hide(), wait=False),
        MV('Officer (raid) 4', hide()),
        S('pfm_fade_in(10)')])]

ARCHIVE_DOOR = [   # autorun on entering 325 after V133 7: a sound from the archive door (K5 restarts here after a loss)
    {'wait': 20},
    S('pbSEPlay("GUI storage put down", 80, 60)\npbWait(0.2)\npbSEPlay("Anim/Crash", 50, 70)'),
    S('pf_emote(:player, :exclaim)'),
    MV('player', ['turn_up']), {'wait': 16},
    S('pfm_fade_out(16)'),
    {'transfer': {'map': 332, 'x': 24, 'y': 19, 'dir': 'up'}}]


def events_325():
    return [
        at(ev('Guest of the Post', page([]), page(GUEST, cond=V(2), trigger='autorun'), page([], cond=V(3))), 0, 0),
        at(ev('The Raid', page([]), page(RAID, cond=V(6), trigger='autorun'), page([], cond=V(7))), 1, 0),
        at(ev('Archive door', page([]), page(ARCHIVE_DOOR, cond=V(7), trigger='autorun'), page([], cond=V(8))), 2, 0),
        walk_on('Larch (raid)', 21, 9), walk_on('Odessa (raid)', 21, 11), walk_on('Skiff (seen)', 24, 9),
        walk_on('Marchetti (raid)', 17, 6), walk_on('Manectric (raid)', 16, 6),
        walk_on('Officer (raid) 1', 15, 9), walk_on('Officer (raid) 2', 15, 11), walk_on('Officer (raid) 3', 12, 13),
        walk_on('Officer (raid) 4', 8, 11)]


# ============================================================================================ 326 "Flight Safety"
FLIGHT = [   # autorun on the Smugglers' Gantry, V133 3 -> 4 (comedy; the afternoon)
    S('pfm_fade_out(8)'),
    moveto('player', 7, 12, 'left'),
    # (A narrow gantry sticking out of the spire into empty air. Moored to it, a Gale Post skiff: a wing, a basket and a
    #  rope. Odessa is in the basket. Larch is on the gantry, holding the rope with both hands.)
    MV('Odessa (skiff)', show('ODESSA', 6) + ['through_on', {'script': 'moveto(3, 12)'}, 'step_anime_on'], wait=False),
    MV('Larch (rope)', show('LARCH', 4) + [{'script': 'moveto(5, 12)'}]),
    S('pfm_fade_in(16)'),
    S('pbSEPlay("Anim/Wind1", 60, 80)'), {'wait': 20},
    P('ODESSA', 'happy', "Drill! If it goes wrong tonight, this is your door.", '', 'Odessa (skiff)'),
    N('Odessa', "Safety briefing! There's one rope. Hold it."),
    P('LARCH', 'panic', "Where is the rest of the briefing?", 'question', 'Larch (rope)'),
    P('ODESSA', 'smug', "That was the long version.", '', 'Odessa (skiff)'),
    P('LARCH', 'angry', "I have a DOCTORATE in things that should not be airborne and this is all of them!", '', 'Larch (rope)'),
    P('ODESSA', 'happy', "Professor, you invented the thing that's eating the country.", '', 'Odessa (skiff)'),
    N('Odessa', "You don't get to be scared of a kite."),
    P('LARCH', 'deadpan', "...That's fair. I hate that that's fair.", '', 'Larch (rope)'),
    CH(['(Let go of the rope)'], [[]], cancel=1),                                    # always offered, always taken
    P('LARCH', 'panic', "LECTURE FOURTEEN STARTS NOW—", 'exclaim', 'Larch (rope)'),
    # (The skiff drops six feet on its tether, bobs, and comes back up. Larch is still holding on.)
    S('pbSEPlay("Anim/Wind5", 80, 110)'),
    MV('Odessa (skiff)', ['dir_fix_on', {'speed': 6}, 'down'], wait=False),
    MV('Larch (rope)', [{'jump': [0, 0]}]), {'waitmove': True}, {'wait': 10},
    MV('Odessa (skiff)', [{'jump': [0, 0]}, {'speed': 2}, 'up', 'dir_fix_off']),
    # (Odessa is laughing so hard she has to sit down in the basket.)
    S('pf_emote("Odessa (skiff)", :music)'),
    MV('Odessa (skiff)', ['turn_down', 'wait 5', 'turn_right', 'wait 5', 'turn_down', 'wait 5', 'turn_right']),
    P('ODESSA', 'happy', "Six feet! She did six feet!", '', 'Odessa (skiff)'),
    S('pfm_face(:player, "Odessa (skiff)")'),
    N('Odessa', "You heard her. Lecture fourteen. Don't let me forget."),
    {'var': [STEP, 4]},
    # the first mirror gag (15_COMEDY): on the way back in, a puddle on the gantry
    MV('player', ['right'] * 3 + ['down'] * 3 + ['right', 'down'] + ['right'] * 3 + ['down', 'turn_down']),
    S('e = pfm_event("Reflection (puddle)")\nif e\n  e.character_name = $game_player.character_name\n  e.direction = 2\n  e.opacity = 0\nend'),
    MV('Reflection (puddle)', [{'opacity': 130}, 'step_anime_on', 'wait 24']),       # caught mid-yawn
    S('pbSEPlay("Player bump", 50, 140)'),
    MV('Reflection (puddle)', ['step_anime_off', 'turn_up']),                         # snaps to attention
    S('pf_emote(:player, :question)'),
    S('pfm_face("Kit the Courier", :player)'), S('pf_emote("Kit the Courier", :exclaim)'),
    N('Kit', "Do it again!"),
    {'wait': 50},                                                                     # (It won't.)
    MV('Reflection (puddle)', [{'opacity': 70}, 'wait 6', {'opacity': 0}])]

KIT_LINES = ["Kit: That's Captain Odessa's emergency skiff right off the rail! Just a wing, a wicker basket, and one good rope.",
             "Kit: Professor Larch yelled 'LECTURE FOURTEEN' when it dropped six feet on the tether. Captain laughed so hard she had to sit down!"]
PLACARD = "ODESSA'S GALE POST SKIFF — FLIGHT SAFETY BRIEFING: 'There is one rope. Hold it.'"


def events_326():
    out = [at(ev('Flight Safety', page([]), page(FLIGHT, cond=V(3), trigger='autorun'), page([], cond=V(4))), 0, 0),
           walk_on('Odessa (skiff)', 3, 12), walk_on('Larch (rope)', 5, 12),
           at(ev('Reflection (puddle)', page([], through=True)), 14, 18),
           curfew_night()]
    out[-1]['at'] = [1, 0]
    return out


def pages_326(spec):
    g = {e['name']: e for e in spec['events']}
    kit = (g['Kit the Courier']['pages'][0].get('graphic') or {})
    placard = g['Flight Safety Placard']
    return {
        # Gemini's puddle told the gag in a box; it plays in "Flight Safety" now
        'Gantry Rain Puddle': [page([], trigger='touch', through=True)],
        # before the drill Kit only knows the skiff; after it, Gemini's two lines
        'Kit the Courier': [page(KIT_LINES[:1], kit.get('sprite', 'NPC 05'), kit.get('dir', 'left')),
                            page(KIT_LINES, kit.get('sprite', 'NPC 05'), kit.get('dir', 'left'), cond=V(4))],
        'Flight Safety Placard': [page([PLACARD]), page([placard['text']], cond=V(4))] if placard.get('type') == 'sign' else None,
    }


# ============================================================================================ 333 Odessa (Gym 11)
ODESSA_ARENA = 'Warden Odessa Gale'
G11 = 'pfm_gym(:LEADER_ODESSA)'
G11_WIN = [
    P('ODESSA', 'happy', "You kept your feet! Nobody keeps their feet.", '', ODESSA_ARENA),
    S('Prismfall.award_badge(%s)' % G11),                                             # the Postmark Badge
    notes(11, 64),                                                                    # eleven notes
    P('ODESSA', 'neutral', "The POSTMARK BADGE. Every letter that goes through Skyreach gets one.", '', ODESSA_ARENA),
    N('Odessa', "Means it got here. Means somebody carried it."),
    S('pbReceiveItem(:TM51)'),                                                       # Roost
    IF('$game_switches[457]', [
        N('Odessa', "...And Kit told me you sorted the Dead-Letter Archive upstairs, and left that black-ribbon bundle where it was."),
        N('Odessa', "Good call, flyer. Some letters you keep.")]),
    MV(ODESSA_ARENA, ['turn_up']), S('pbSEPlay("Anim/Thunder4", 40, 60)'), {'wait': 30},   # looking up at the storm
    N('Odessa', "Get some sleep. Not too much. Midnight."),
    S('$game_variables[@@CH12_STEP] = 5 if $game_variables[@@CH12_STEP] < 5'),
    {'selfswitch': ['A', True]}]
G11_FIGHT = [
    IF('pfm_get(:ch12_g11_tried) == true', [P('ODESSA', 'happy', "Hold onto something. No, really.", '', ODESSA_ARENA)], [
        # (An open deck on the outside of the spire, in the wind, with the storm wall close enough overhead to hear it
        #  hum. Odessa on the far rail with her goggles down.)
        S('pbSEPlay("Anim/Wind1", 70, 70)\npbSEPlay("Anim/Thunder9", 30, 50)'),
        MV("Odessa's Pidgeot (Post)", ['step_anime_on'], wait=False), MV("Odessa's Corviknight (Taxi)", ['step_anime_on'], wait=False),
        {'wait': 20},
        P('ODESSA', 'happy', "Hold onto something. No, really.", '', ODESSA_ARENA),
        P('ODESSA', 'neutral', "I've flown letters through three storms and a Bleed.", '', ODESSA_ARENA),
        N('Odessa', "People write things in letters they'd never say."),
        N('Odessa', "Love. Sorry. Goodbye."),
        N('Odessa', "I carry them. I don't read them. I don't hand them to a clerk because he said please."),
        P('ODESSA', 'smug', "Let's see if you can keep your feet.", '', ODESSA_ARENA)]),
    S('pfm_set(:ch12_g11_tried)'),
    IF('Prismfall.gym_battle(%s, double: true)' % G11, G11_WIN)]                     # LOSE: whiteout to the Center
G11_AFTER = [IF('$game_variables[@@CH12_STEP] >= 8', [
    P('ODESSA', 'smug', "Let them. The wind doesn't care.", '', ODESSA_ARENA)], [
    P('ODESSA', 'neutral', "Get some sleep. Not too much. Midnight.", '', ODESSA_ARENA)])]


# ============================================================================================ 332 the Dead-Letter Archive: K5
KESTREL = 'Kestrel (archive)'
K5_WIN = [
    S('pbSEPlay("Glitch Tear Static", 40, 140)'),                                    # the gauntlet sparking
    P('KESTREL', 'panic', "No— no, that's— it's supposed to—", '', KESTREL),
    # (He turns and goes up the archive's ladder to the roof door, two rungs at a time, with the bundle inside his
    #  jacket.)
    MV(KESTREL, ['through_on', {'speed': 5}] + ['up'] * 10, wait=False), {'wait': 30},
    S('5.times { |i| pbSEPlay("Player jump", 40, 90 + i * 6); pbWait(0.16) }'),
    {'waitmove': True}, S('pbSEPlay("Door exit", 70, 80)'), MV(KESTREL, hide()),
    # (At the top a letter slips out of the ribbon, flutters, and comes down, slowly, through the dust, at your feet.)
    {'wait': 20},
    S('6.times { |i| pbSEPlay("GUI storage put down", 25 + i * 4, 150 - i * 6); pbWait(0.4) }'),
    MV('player', ['turn_down']), {'wait': 30}, MV('player', ['turn_up']),
    {'wait': 30},                                                                     # (He doesn't come back for it.)
    {'switch': ['CH12_K5_DONE', True]}, {'var': ['KESTREL_STAGE', 2]},
    # the envelope and the letter: the documents' own words (the script's LETTER lines)
    'ENVELOPE: Postmarked Crownhaven, AF 290, and stamped over it: UNDELIVERABLE — QUARANTINE. Addressed to "I.", and under that a street the rain got to long ago, in a country across the sea.',
    S('pbSEPlay("GUI storage pick up", 50, 90)'),
    'LETTER: "I. — You must not let the child come back. Not for my sake, not for anything. If Valen learns what lodged in that little chest, he will put a crown on it."',
    'LETTER: "Keep wilting, love. Keep them small and safe and far. I\'ll carry the name. — M."',
    'LETTER: Under the M, a tiny drawing: a sprig of something, three leaves.',
    {'label': 'letter'},
    CH(['Keep the letter.', 'Send it to Kestrel by Gale Post.', 'Burn it.'], [
        [S('pf_choose(:ch12_letter, :keep)'),
         # (You fold it along its old folds and put it in your bag, next to the badge case. The case hums, once, as if
         #  it noticed.)
         S('pbSEPlay("GUI storage put down", 60, 80)'), {'wait': 16},
         S('pbSEPlay("Anim/HealBell", 45, 45)\npfm_glow(16, 14, 6, 8, 8)'),
         S('pfm_item(:MORWENS_LETTER, 1, "Morwen\'s Letter")')],
        [S('pf_choose(:ch12_letter, :send)'),
         # (Kit, at the archive door with his eyes very wide, takes it from you in both hands.)
         MV('Kit (archive)', show('NPC 05', 8) + [{'script': 'moveto(24, 19)'}, 'up', 'up']),
         S('pf_emote("Kit (archive)", :exclaim)'),
         N('Kit', "Kestrel Vane, Meridian Spire, Lumen."),
         N('Kit', "That's easy. That's a real address."),
         {'wait': 30},                                                                # (He looks at it.)
         N('Kit', "It's been undeliverable for ten years. Not any more."),
         # (He puts a Postmark on it himself, carefully, in the corner, and runs.)
         S('pbSEPlay("Mining hammer", 40, 130)'), {'wait': 12},
         MV('Kit (archive)', ['through_on', {'speed': 5}, 'down', 'down', 'down', 'down'] + hide())],
        [CH(['Burn it.', 'No.'], [
            [S('pf_choose(:ch12_letter, :burn)'),
             # (There's a lamp on the archive desk. The paper takes quickly, the way old paper does. The little drawing
             #  of three leaves goes last.)
             S('pbSEPlay("Anim/Fire1", 60, 110)\npfm_glow(60, 30, -10, 12, 30)'), {'wait': 20},
             S('pbSEPlay("Anim/Fire2", 35, 140)'), {'wait': 30},
             # (Behind you, at the door, Odessa, back from the storm, wet through, with her goggles round her neck.
             #  She looks at the ashes.)
             MV('Odessa (archive)', show('ODESSA', 8) + [{'script': 'moveto(24, 19)'}, 'up']),
             S('pfm_face(:player, "Odessa (archive)")'), {'wait': 20},
             P('ODESSA', 'sad', "Dead letters are the last thing some people ever said.", '', 'Odessa (archive)'),
             {'wait': 40}],                                                           # (She doesn't say anything else.)
            [{'jump_label': 'letter'}]], cancel=2)]], cancel=0),
    {'var': [STEP, 8]},
    IF("pf_choice(:ch12_letter) != :burn", [
        # (Odessa comes in from the roof door, back from the storm, wet through, with her goggles round her neck.)
        S('pbSEPlay("Door exit", 60, 90)'),
        MV('Odessa (archive)', show('ODESSA', 2) + [{'script': 'moveto(25, 5)'}, 'through_on', {'speed': 4}] + ['down'] * 9 + ['left', 'turn_down', 'through_off']),
        S('pfm_face(:player, "Odessa (archive)")'),
        P('ODESSA', 'neutral', "She's out. Cragholm by now, under a mountain with a lot of miners who owe me favours.", '', 'Odessa (archive)'),
        N('Odessa', "She was sick twice over the Mast Glacier and lectured me the whole way."),
        N('Odessa', "Lecture fourteen. It's about wind shear. It's actually very good.")]),
    P('ODESSA', 'neutral', "They'll shut the Post, you know. Not today. Some day soon. \"Pending review.\"", '', 'Odessa (archive)'),
    P('ODESSA', 'smug', "Let them. The wind doesn't care.", '', 'Odessa (archive)'),
    S('pfm_fade_out(30)'),
    MV('Odessa (archive)', hide()),
    {'transfer': {'map': 325, 'x': 12, 'y': 12, 'dir': 'down'}},
    S('pfm_fade_in(20)')]
K5 = [   # autorun in the archive wing, V133 7 -> 8
    S('pfm_tone(-36, -40, -20, 40, 20)'),                                           # from the door's black to the archive's dusk
    # (The archive. Pigeonholes floor to ceiling, by kingdom, ten years of letters nobody could deliver. Somebody has
    #  been through the shelves in a hurry: sacks slit open, letters ankle-deep.)
    S('4.times { |i| pbSEPlay("GUI storage put down", 50, 70 + i * 15); pbWait(0.25) }'),
    MV('player', ['up', 'up', 'up']),
    # (At the far end, by the hole marked ABROAD — CLOSED BY QUARANTINE, a boy in a beautiful new jacket, cream and gold,
    #  with the Meridian sunburst on the shoulder. On his left hand, a gauntlet of steel and cloudy glass that hums.)
    S('pbSEPlay("Ring Glass Harmonic", 50, 60)'), {'wait': 20},
    MV(KESTREL, ['turn_left']), S('pfm_face(:player, "%s")' % KESTREL),
    P('KESTREL', 'neutral', "You. Of course you.", '', KESTREL),
    N('Kestrel', "Don't. I know what you're going to say. \"That's not yours.\""),
    N('Kestrel', "It is. It's hers. It's the only thing of hers left in the world that isn't a lie somebody else told."),
    P('KESTREL', 'angry', "He's going to give me the file. All of it. AF 290.", '', KESTREL),
    N('Kestrel', "What really happened to her."),
    N('Kestrel', "All I had to do was walk in here while the Directorate made a noise."),
    S('pbSEPlay("Ring Glass Harmonic", 70, 50)\npfm_glow(10, 14, 30, 8, 8)'),        # (lifting the gauntlet)
    N('Kestrel', "And he gave me this, so nobody stops me."),
    N('Kestrel', "Want to see what it does?"),
    IF('Prismfall.rival_battle(:RIVAL_KESTREL, "Kestrel", 5, field: :STORMFRONT)', K5_WIN)]   # LOSE: whiteout; the door replays

QUARANTINE = [S(
    'if $game_variables[@@CH12_STEP] >= 8\n'
    '  pbMessage(_INTL("PIGEONHOLE: ABROAD — CLOSED BY QUARANTINE. It\'s empty."))\n'
    '  if !$game_switches[457] && ($game_variables[455].to_i & 15) == 15\n'
    '    $game_switches[457] = true\n'
    '    $game_map.need_refresh = true\n'
    '    pbSEPlay("Anim/HealBell", 95, 105)\n'
    '    pbMessage(_INTL("Odessa: Some letters you keep."))\n'
    '  end\n'
    'else\n'
    '  pbMessage(_INTL("PIGEONHOLE: ABROAD — CLOSED BY QUARANTINE. A bundle of old letters, tied in black ribbon, stuffed into the hole."))\n'
    '  pbMessage(_INTL("Kit: Don\'t touch that one. Captain says those are the saddest letters in the world. Nobody knows who \'I.\' is."))\n'
    '  if !$game_switches[457] && ($game_variables[455].to_i & 15) == 15 && !(5..7).include?($game_variables[@@CH12_STEP])\n'
    '    $game_switches[457] = true\n'
    '    $game_map.need_refresh = true\n'
    '    pbSEPlay("Anim/HealBell", 95, 105)\n'
    '    pbMessage(_INTL("You leave the bundle where it is. A brass latch clicks open on the Archive Mastery Coffer to the north."))\n'
    '  end\n'
    'end')]
ARCHIVE_SHUT = [S('pbSEPlay("Player bump", 70, 90)'),
                'A card is wedged in the brass: "ARCHIVE SHUT TONIGHT. — O.G."']


# The return chutes (Gemini's 'Ledge Return Chute' (12, 11) and 'North Deck Return Chute' (9, 5)) rode the player onto
# their landing tile even with a mail sack on it (the player inside the sack, unable to move), and a sack could be
# pushed onto the ledge's chute, sealing the ledge: two soft-locks mapgen/puzzles/galepost.py found on the built 332.
# They now land on the first tile of a short list with no sack on it, and they are not Through (a sack can't go on
# them; the player still steps on and rides). Keep these lists the same as LEDGE_LAND / NORTH_LAND in galepost.py.
CHUTE_LANDINGS = {'Ledge Return Chute': [(12, 14), (13, 14), (11, 14), (12, 15), (13, 15), (11, 15), (12, 16)],
                  'North Deck Return Chute': [(8, 17), (9, 17), (7, 17), (8, 18), (9, 18), (7, 18), (10, 17)]}


def chute_pages(spec):
    out = {}
    for name, spots in CHUTE_LANDINGS.items():
        e = next((e for e in spec['events'] if e.get('name') == name), None)
        if e is None: raise SystemExit('story_ch12: no %r on 332' % name)
        tile = (e['pages'][0].get('graphic') or {}).get('tile', 25926)
        ride = ('spot = [%s].find { |x, y| !PrismfallPuzzles.blocked_by_event?(x, y) } || [%d, %d]\n'
                'pbSEPlay("Anim/Wind1", 90, 108)\npfp_ride(*spot)' % (', '.join('[%d, %d]' % c for c in spots), spots[0][0], spots[0][1]))
        out[name] = [page([S(ride)], tile=tile, trigger='touch')]
    return out


def events_332():
    return [at(ev('K5', page([]), page(K5, cond=V(7), trigger='autorun'), page([], cond=V(8))), 21, 3),
            at(ev(KESTREL, page([]), page([], 'KESTREL', 'right', cond=V(7)), page([], cond=V(8))), 25, 14),
            walk_on('Kit (archive)', 24, 20), walk_on('Odessa (archive)', 26, 5)]


def gate_side_content(name):
    """the archive's carousel and coffer refuse at V133 5-7 (no side content until the morning after the raid)"""
    def fn(evs):
        e = next((e for e in evs if e.get('name') == name), None)
        if e is None or e.get('type') != 'event': raise SystemExit('story_ch12: no paged event %r on 332' % name)
        for p in e['pages']:
            if p.get('story') == TAG or not p.get('commands'): continue
            if len(p['commands']) == 1 and isinstance(p['commands'][0], dict) and p['commands'][0].get('if', '').startswith(step_is(5, 6, 7)):
                continue
            p['commands'] = [IF(step_is(5, 6, 7), copy.deepcopy(ARCHIVE_SHUT), p['commands'])]
            p['story'] = TAG
    return fn


# ============================================================================================ 744-746 Stormwatch Spire
# Gemini's batch 6C (layouts/batch6c_zenith_spire.py) built the Spire; its booth event told the broadcast in three boxes
# on a talk and its debris gave a Star Piece. The script's scenes play here now, with its Larch and Odessa as actors.
BOOTH, SWITCHBOARD = 'Professor Larch Broadcast Booth', 'Warden Odessa Switchboard'
BROADCAST = [   # 746 the Roof: autorun at the relay crown, V133 5 -> 6 (key event 1)
    S('pfm_fade_out(1)'), moveto('player', 16, 23, 'up'), S(NIGHT % 20),
    # (The top of the spire. A ring of relay dishes round a little glass booth, and above it, close enough to touch,
    #  the underside of the storm: slow, purple, full of light.)
    S('pbSEPlay("Anim/Thunder9", 40, 50)\npfm_glow(30, 10, 60, 16, 16)'), S(NIGHT % 10),
    MV('player', ['up']),
    P('ODESSA', 'neutral', "Every Center. Every mast. Every screen in Velmora.", '', SWITCHBOARD),
    N('Odessa', "You're live in three. Two."),
    MV(SWITCHBOARD, ['turn_left']), S('pbSEPlay("PC open", 80, 90)'), S('pfm_screens(3)'), S(NIGHT % 6),   # (She points.)
    P('LARCH', 'neutral', "Good evening. My name is Imelda Larch.", '', BOOTH),
    N('Larch', "Most of you have never heard of me, and every one of you has a light on because of me."),
    N('Larch', "Twenty-one years ago I designed the Prism Lattice. Eleven cities."),
    N('Larch', "I was very proud. In AF 292 I wrote a report for the Fellowship's board."),
    N('Larch', "This is it."),
    S('pbSEPlay("GUI storage pick up", 70, 80)'), {'wait': 30},                       # she holds it up: SUPPRESSED
    N('Larch', "Page four. Lattice extraction accelerates the Bleed."),
    N('Larch', "Every Plate we draw on thins the world around it."),
    N('Larch', "I gave them the rate. I gave them the cities that would go first."),
    P('LARCH', 'sad', "Ebbmouth's river. Lumen's Plate. Cindervault's caldera. Rimeholt's lake.", '', BOOTH),
    N('Larch', "In that order. It's in my handwriting."),
    N('Larch', "I was right about all of it, and nobody stopped, and I took the money and I let them put this in a drawer."),
    S('pbSEPlay("GUI storage put down", 60, 110)'),                                  # (a smaller sheet)
    P('LARCH', 'neutral', "This came to me on a mail-ship today, from a technician named Tage. It's the last hour of Rimeholt's Tower Three. The draw at a hundred and fifty-five percent.", '', BOOTH),
    N('Larch', "An override signed in Lumen, not in Rimeholt."),
    S('pbSEPlay("GUI storage put down", 60, 120)'),                                  # (another)
    N('Larch', "And these are the heat contracts. Isenmar's and Ashkaar's."),
    N('Larch', "Side by side. Same price per—"),
    MV(BOOTH, ['turn_down']), {'wait': 30},                                          # she stops herself, looks into the camera
    P('LARCH', 'sad', "No. You won't read that page.", '', BOOTH),
    N('Larch', "Nobody will. Here's the only line that matters."),
    P('LARCH', 'neutral', "I designed the Lattice. I was wrong.", '', BOOTH),
    N('Larch', "I'm telling you now because nobody else will."),
    {'switch': ['CH12_LARCH_PAPERS', True]}, {'var': [STEP, 6]},
    S('pfm_screens(3)'), S(NIGHT % 6), {'wait': 30},                                 # the realm hears it: the quick cuts
    # The 12-07 reboot's "Voss patches live into Larch's signal" (story/31; design/REBOOT_PORT.md): the switchboard goes
    # gold, and on every screen in Velmora, beside Larch, Voss in his shirtsleeves in Lumen Spire with his tin mug.
    S('pbSEPlay("Glitch Tear Static", 80, 70)\npfm_flash(255, 200, 60, 10, 160)'), {'wait': 10},
    S('pbSEPlay("PC open", 80, 60)'), S('pfm_screens(2)'), S(NIGHT % 6),
    MV(SWITCHBOARD, ['turn_right', {'jump': [0, 0]}]),
    P('ODESSA', 'shocked', "What the—? He rode our own carrier wave straight back up the Spire! I can't cut his feed!", 'exclaim', SWITCHBOARD),
    P('VOSS', 'happy', "Good evening, Velmora. Good evening, Imelda—still wearing that old salt-stiff oilskin in a gale, I see."),
    MV(BOOTH, ['turn_right']),
    P('LARCH', 'angry', "Stay off my signal, Aurelian! Tell every family watching why Tower Three read a hundred and fifty-five percent at midnight!", '', BOOTH),
    N('Larch', "Tell them why Lumen raised the tolerance line on paper instead of throttling the draw down!"),
    P('VOSS', 'neutral', "Because throttling Tower Three at midnight meant choosing which four hundred roofs in Rimeholt froze before dawn, Imelda."),
    N('Voss', "You wrote your safety margin in a warm coastal lighthouse with kelp tea at your elbow."),
    N('Voss', "I had to keep seven kingdoms breathing with the copper we actually had—not the miracle we wished existed."),
    P('LARCH', 'angry', "You didn't keep them breathing—you bolted a meter onto their lungs and called the invoice mercy!", '', BOOTH),
    N('Larch', "Look at Lake Rime! Look at Lowlight! Every \"acceptable margin\" you signed ended in glass and funerals!"),
    P('VOSS', 'sad', "And every year before the Lattice ended in frostbite and hunger, Imelda. Tell the mothers in Isenmar how many winters your clean conscience heated."),
    MV(BOOTH, ['turn_down']), {'wait': 30},                                          # to the lens; the last folio, held up
    S('pbSEPlay("GUI storage pick up", 70, 90)'),
    P('LARCH', 'neutral', "You want to talk about mercy, Aurelian?", '', BOOTH),
    N('Larch', "Fine. Then let's open Section Two live, for the whole continent."),
    P('LARCH', 'angry', "Tell every screen watching what young Meridian engineers were measuring behind the Choir curtain in Crownhaven Basilica in AF 290—the night Valen's Crown cracked and the Unimprinted—", '', BOOTH),
    # (on the screens, for a fraction of a second, Voss stops smiling; his fingers find a brass key beside his desk)
    S('pfm_screens(1)'), S(NIGHT % 4), S('pbSEPlay("Anim/Switch", 50, 60)'), {'wait': 12},
    # (A sound under the floor. Not loud. A cough of the building. Then the relay mast below the booth bends like a
    #  reed, and the dishes on the north side go up in white light.)
    S('pbSEPlay("Anim/Earth4", 60, 60)'), {'wait': 24},
    S('pbSEPlay("Anim/Explosion", 100, 80)\npfm_shake(7, 14, 40)\npfm_flash(255, 255, 255, 12, 255)'),
    S('pbSEPlay("Mining collapse", 90, 60)'), {'wait': 20},
    'MONITOR: ◆ SIGNAL LOST ◆',
    S('pfm_tone(-70, -70, -50, 80, 20)'),                                           # smoke
    MV(BOOTH, [{'jump': [0, 0]}], wait=False), MV(SWITCHBOARD, ['turn_left', {'jump': [0, 0]}]),
    P('ODESSA', 'angry', "Up. UP. That wasn't the storm.", 'exclaim', SWITCHBOARD),
    S('pfm_fade_out(16)'),
    {'transfer': {'map': 745, 'x': 16, 'y': 6, 'dir': 'down'}}]

DESCENT = [   # 745: the stair down in the smoke; the SPLITTER CASING (V133 6, once)
    MV('Larch (stair)', show('LARCH', 2) + [{'script': 'moveto(17, 6)'}], wait=False),
    MV('Odessa (stair)', show('ODESSA', 2) + [{'script': 'moveto(16, 7)'}]),
    S('pfm_tone(-70, -70, -50, 80, 20)'),
    # (Down the stair in the smoke. Below, on every landing, boots. Torches. Directorate grey, coming up.)
    S('5.times { |i| pbSEPlay("Player bump", 50 + i * 8, 60); pbWait(0.3) }'),
    # (in the wreckage of the relay mast's base, something glints in the debris by your foot)
    MV('player', ['turn_left']), S('pbSEPlay("Mining ping", 70, 110)\npfm_glow(20, 20, 30, 6, 8)'), S('pfm_tone(-70, -70, -50, 80, 6)'),
    MV('player', ['left']),
    S('pfm_item(:SPLITTER_CASING, 1, "Splitter Casing")'),
    'SPLITTER CASING: "A fragment of a Splitter\'s housing. The same make as the one at Lumen\'s Shatter."',
    {'switch': ['B6C_SPLITTER_CASING', True]},
    P('LARCH', 'shocked', "That's— that's what cracked Lumen's Plate.", '', 'Larch (stair)'),
    N('Larch', "That's the Hammer's. That's Sable's—"),
    N('Larch', "Aurelian let me talk about Rimeholt—and blew the whole spire the second I said AF 290!"),   # the reboot's line
    P('ODESSA', 'neutral', "Then it's the same hand that did Lumen. Pocket it. Run.", '', 'Odessa (stair)'),
    MV('Odessa (stair)', ['through_on', {'speed': 5}, 'down', 'down', 'down'] + hide(), wait=False),
    MV('Larch (stair)', ['through_on', {'speed': 5}, 'left', 'down', 'down', 'down'] + hide())]
CORE = [S(   # the core's housing: the shard goes warm, and something inside the cylinder moves, once (Zekrom; Ch16)
    'if !$game_switches[740]\n'
    '  $game_switches[740] = true\n'
    '  pbSEPlay("Anim/Saint7", 50, 40)\n'
    '  pfm_glow(20, 14, 0, 10, 10)\n'
    '  pbWait(0.4)\n'
    '  pbSEPlay("Mining collapse", 70, 50)\n'
    '  pfm_shake(3, 6, 30)\n'
    '  pf_emote(:player, :jolt)\n'
    'else\n'
    '  pbMessage(_INTL("STORMWATCH CORE HOUSING — Sealed steel containment drum. Even with the turbines quiet, it hums in a slow, living rhythm."))\n'
    'end')]
LIFT_324 = [IF('$game_variables[@@CH12_STEP] < 5', [
    N('Relay Engineer', "Stormwatch Spire's upper maintenance catwalk is sealed by Directorate curfew until midnight. Only relay crews and Wardens are cleared up there!"),
    BACK], [
    S('pbFadeOutIn do\n  $game_temp.player_new_map_id = 744\n  $game_temp.player_new_x = 10\n  $game_temp.player_new_y = 22\n'
      '  $game_temp.player_new_direction = 8\n  $scene.transfer_player\nend')])]


def events_746():
    return [at(ev('The Broadcast', page([]), page(BROADCAST, cond=V(5), trigger='autorun'), page([], cond=V(6))), 0, 0)]


def events_745():
    return [at(ev('The Descent', page([]), page(DESCENT, cond=V(6), trigger='autorun'), page([], cond=V(7)),
                  page([], cond={'switch': 'B6C_SPLITTER_CASING'})), 0, 0),
            walk_on('Larch (stair)', 17, 6), walk_on('Odessa (stair)', 16, 7)]


def spire_pages(spec746):
    """746: Larch and Odessa are on the roof for the broadcast only; the Tempest Altar's Zekrom shows in the post-game"""
    g = {e['name']: e for e in spec746['events']}
    altar = [c for c in g['Tempest Altar (Zekrom Beacon)']['pages'][0]['commands']]
    return {BOOTH: [page([]), page([], 'LARCH', 'down', cond=V(5)),
                    page(["The glass broadcast booth smells of ozone and scorched paper."], cond=V(6))],
            SWITCHBOARD: [page([]), page([], 'ODESSA', 'down', cond=V(5)), page([], cond=V(6))],
            'Tempest Altar (Zekrom Beacon)': [page(copy.deepcopy(altar)), dict(page(copy.deepcopy(altar), 'Followers/ZEKROM', 'down', cond={'switch': 'POSTGAME'}))]}


DEBRIS_PAGES = [page(["A cramped service alcove under the north relay conduit. Fresh boot-scuffs mark the grate — someone came up here before you with heavy tool-cases."], through=True),
                page(["Only scorched cable-sheathing remains where you recovered the Splitter Casing."], through=True, cond={'switch': 'B6C_SPLITTER_CASING'})]


# ============================================================================================ 732 the mail-ship, the Tetherline
LOADER_732 = 'Gale Post Loader (Tetherline)'
LOADER_LINES = [N('Loader', "Up the Cloudstair. It's the porters' way."),
                N('Loader', "Nobody official's climbed it in years. They'll be looking at the lifts.")]
MATE = "Captain's Mate"
MAILSHIP = [   # 732, on the mail-ship's arrival from 730 (the Ch11 close boards it): V133 0 -> 1 (story/31 "The mail-ship")
    S('pf_chapter_card(12)'),
    # (The mail-ship's deck in the late afternoon. Sacks lashed everywhere. A Pelipper asleep on every rail. Ahead, out of
    #  the plain south of the Crownwall, a thing like a needle: a spire of masts and gantries a mile high, going straight
    #  up into a wall of cloud that never moves. Lightning walks along the inside of the cloud like veins.)
    S('pfm_deck(:on)'), S('pbSEPlay("Anim/Wind1", 45, 60)'), {'wait': 30}, S('pfm_deck(:lightning)'), {'wait': 20},
    N(MATE, "Skyreach. And the Stormfront on top of it, the Sky Plate's own weather."),
    N(MATE, "Been there since before the Accord. Never rained a drop on the city."),
    N(MATE, "Just sits there and thinks."),
    S('pfm_deck(:lightning)'),
    N(MATE, "We'll not moor at the top. Directorate's searching every sack at the upper docks since the Thaw."),
    N(MATE, "Everything from Isenmar gets opened."),
    N(MATE, "Captain says we go in low, on the Tetherline, and you climb."),
    # (Something moves in the storm wall. Very big, very dark, along the lightning, and gone.)
    S('pfm_deck(:wyrm)'), {'wait': 24},
    N(MATE, "Don't. Crews have a word for that."),                                      # (not looking)
    N(MATE, "The Stormfront Wyrm."),
    N(MATE, "You see it, you don't say you saw it, and you buy the next round."),
    # SE: the mooring horn. The ship drops into the shadow of the spire.
    S('pbSEPlay("Ferry Foghorn", 90, 70)'), {'wait': 36},
    S('pfm_deck(:shadow)'),
    {'var': [STEP, 1]},
    S('pfm_deck(:off)'),
    # the Tetherline (story/31 "Map 732"): the loader at the gangway, (handing your bag down)
    S('pfm_face(:player, "%s")' % LOADER_732), S('pfm_face("%s", :player)' % LOADER_732),
    S('pfm_fade_in(30)'),
    MV(LOADER_732, ['wait 6', {'jump': [0, 0]}]), S('pbSEPlay("GUI menu open", 70, 80)'), {'wait': 8},
    ] + LOADER_LINES


def events_732():
    return [at(ev('The mail-ship', page([]), page(MAILSHIP, cond={'var': ['STORY_CHAPTER', 12]}, trigger='autorun'),
                  page([], cond=V(1))), 0, 0)]


def loader_732(evs):
    """Gemini's loader keeps its sprite and the return run to Anchorhold; its words become the script's"""
    e = next((e for e in evs if e.get('name') == LOADER_732), None)
    if e is None: raise SystemExit('story_ch12: no %r on 732' % LOADER_732)
    cmds = e['pages'][0]['commands']
    sc = next(c for c in cmds if isinstance(c, dict) and 'script' in c)
    sc['script'] = '\n'.join(l for l in sc['script'].split('\n') if not l.startswith('pbMessage(_INTL("Gale Post Loader'))
    e['pages'][0]['commands'] = copy.deepcopy(LOADER_LINES) + [sc]
    e['pages'][0]['story'] = TAG


MATE_730 = "Captain's Mate: Directorate's searching the upper docks"
def mate_730(evs):
    """730's boarding (the Ch11 close) also told the mail-ship's beat in a box: the mail-ship scene on 732 says it now"""
    for e in evs:
        for p in e.get('pages') or []:
            for c in p.get('commands') or []:
                if isinstance(c, dict) and MATE_730 in c.get('script', ''):
                    c['script'] = '\n'.join(l for l in c['script'].split('\n') if MATE_730 not in l)


def porter_724(evs):
    """724's porter (story/31 "Maps 724-726"): the script's line, without the stage direction printed in his box"""
    e = next((e for e in evs if e.get('name') == 'Gale Post Porter'), None)
    if e is None: raise SystemExit('story_ch12: no Gale Post Porter on 724')
    cmds = e['pages'][0]['commands']
    if cmds and isinstance(cmds[0], str) and cmds[0].startswith('Porter ('):
        cmds[0] = "Porter: Lifts are for people with nothing to hide. That's nobody, these days."
        e['pages'][0]['story'] = TAG


def porter_323(evs):
    """323's off-duty porter said 724's line too (one of them keeps it: the Cloudstair's, where the script puts it)"""
    e = next((e for e in evs if e.get('name') == 'Off-Duty Porter'), None)
    if e is None: raise SystemExit('story_ch12: no Off-Duty Porter on 323')
    e['pages'][0]['commands'] = ["Porter: Keep west along the lower catwalk if you want to see where Odessa moors her skiff."]
    e['pages'][0]['story'] = TAG


# 726 the searchlight (story/31): it sweeps the ledge every few seconds; walking into the beam sends you back to the last
# ledge. Gemini's four beam tiles stay where they are and go dark between sweeps; its relay box still shuts it off (S863).
BEAMS = ['Directorate Searchlight Beam %d' % x for x in (18, 19, 20, 21)]
CAUGHT = [S('pbSEPlay("Buzzer", 80, 100)\npfm_flash(255, 245, 180, 10, 150)'),
          "A searchlight finds you. You duck back down.",
          S('pbFadeOutIn do\n  $game_player.moveto(23, 38)\n  $game_player.turn_up\nend')]
def beams_726(evs):
    for e in evs:
        if e.get('name') not in BEAMS: continue
        p = e['pages']
        if p[0].get('story') == TAG: continue
        lit = dict(p[0], commands=copy.deepcopy(CAUGHT), story=TAG)
        dark = {'cond': {'self': 'B'}, 'trigger': 'action', 'through': True, 'commands': [], 'story': TAG}
        e['pages'] = [lit, dark] + p[1:]
def events_726():
    beams = ', '.join('"%s"' % b for b in BEAMS)
    flip = ('[%s].each do |n|\n  e = $game_map.events.values.find { |v| v.name == n }\n'
            '  $game_self_switches[[$game_map.map_id, e.id, "B"]] = %%s if e\nend\n$game_map.need_refresh = true' % beams)
    return [at(ev('Searchlight sweep',
                  page([S(flip % 'false'), S('pbSEPlay("PC open", 40, 46)'), {'wait': 50}, S(flip % 'true'), {'wait': 80}],
                       trigger='parallel'),
                  page([S(flip % 'true')], cond={'switch': 863}, trigger='parallel')), 0, 0)]


# ============================================================================================ 740 "Half a Second"
POOL = (35, 36)      # Gemini's rain-pool on the causeway's plaza (34-36, 35-37); its "Lagging-Reflection Rain-Puddle" sign at 36, 38
REFL = 'Reflection (causeway)'
NEAR_POOL = ('$game_variables[@@CH12_STEP] == 9 && !$PokemonGlobal.surfing && ($game_player.y <= 33 || '
             '($game_player.y <= 40 && $game_player.x >= 29 && $game_player.x <= 41))')
HALF = [   # V133 9 -> 10, V102 13 (story/31 "Map 740"): the first puddle on the way north
    # (Morning. The Glass Road north out of Zenith: a causeway of pylons and wire over a grey marsh, the Lattice lines
    #  humming overhead. It has rained in the night. The causeway is full of puddles.)
    S('pfm_tone(-26, -20, -6, 50, 30)'),
    {'raw': [203, [8, 7, 3]]},
    S('3.times { |i| pbSEPlay("PC open", 30, 40 + i * 3); pbWait(0.5) }'),
    S('5.times { |i| pbSEPlay("Anim/Water1", 25 + i * 4, 135 - i * 9); pbWait(0.3) }'),
    S('pfm_pan_home(24)'),
    # (You stop at the edge of one.)
    S('up = $game_player.y >= 36\npfm_walk_to(:player, %d, up ? %d : %d)\nup ? $game_player.turn_up : $game_player.turn_down'
      % (POOL[0], POOL[1] + 2, POOL[1] - 2)),
    # (Your reflection looks up at you: the same coat, the same bag, the badge case at your hip.)
    S('e = pfm_event("%s")\nif e\n  up = $game_player.y >= %d\n  e.moveto($game_player.x, up ? %d : %d)\n'
      '  e.character_name = $game_player.character_name\n  e.instance_variable_set(:@direction, up ? 2 : 8)\n'
      '  e.instance_variable_set(:@pattern, 0)\n  e.through = true\n  e.opacity = 0\nend' % (REFL, POOL[1], POOL[1] + 1, POOL[1] - 1)),
    MV(REFL, [{'opacity': 40}, 'wait 4', {'opacity': 80}, 'wait 4', {'opacity': 120}, 'wait 4', {'opacity': 150}]),
    {'wait': 40},
    # (You turn your head.) (Your reflection turns its head.) (Half a second later.)
    MV('player', ['turn_left'], wait=False),
    MV(REFL, ['wait 15', 'turn_left']),
    # (You stay very still. So does it. Then the wind moves the water, and it's just a puddle again.)
    {'wait': 70},
    S('pbSEPlay("Anim/Wind1", 40, 80)\npbSEPlay("Anim/Water1", 30, 70)'),
    MV(REFL, [{'opacity': 100}, 'wait 3', {'opacity': 140}, 'wait 3', {'opacity': 60}, 'wait 3', {'opacity': 90}, 'wait 3',
              {'opacity': 20}, 'wait 3', {'opacity': 0}]),
    {'wait': 30},
    {'var': [STEP, 10]}, {'var': ['STORY_CHAPTER', 13]},
    quest("North on the Glass Road to Lucent and the Athenaeum. Gym 12. Rowan's tribunal is there."),
    S('pfm_fade_in(40)')]


def events_740():
    return [at(ev('Half a Second', page([]),
                  page([IF(NEAR_POOL, [{'selfswitch': ['A', True]}]), {'wait': 3}], cond=V(9), trigger='parallel'),
                  page(HALF, cond=dict(V(9), self='A'), trigger='autorun'),
                  page([], cond=V(10))), 0, 0),
            at(ev(REFL, page([], through=True)), POOL[0], POOL[1])]
PUDDLE_740 = [page(["Rainwater has pooled between the brass rail plates."])]


# ============================================================================================ edits of Gemini's events
def first_page(name, commands):
    """Gemini's event keeps its graphic, conditions and later pages; its FIRST page gets these commands"""
    def fn(evs):
        e = next((e for e in evs if e.get('name') == name), None)
        if e is None or e.get('type') != 'event': raise SystemExit('story_ch12: no paged event %r' % name)
        e['pages'][0]['commands'] = copy.deepcopy(commands)
        e['pages'][0]['story'] = TAG
    return fn


GUIDE_GATE_OLD = 'elsif (pfm_gym_won?(:LEADER_ODESSA) rescue false)\n'
GUIDE_GATE_NEW = ('elsif (pfm_gym_won?(:LEADER_ODESSA) rescue false) && $game_variables[@@CH12_STEP].to_i < 8\n'
                  '  pbMessage(_INTL("Sky-River Guide: Not tonight, flyer. Curfew. Barges go up the sky-rivers at first light."))\n'
                  + GUIDE_GATE_OLD)


def sky_river_guide(evs):
    """323: Gemini's guide gives HM05 once the badge is won; the script holds Waterfall until V133 >= 8"""
    e = next((e for e in evs if e.get('name') == 'Sky-River Guide Master'), None)
    if e is None: raise SystemExit('story_ch12: no Sky-River Guide Master on 323')
    cmd = e['pages'][0]['commands'][0]
    if '@@CH12_STEP' in cmd['script']: return
    if GUIDE_GATE_OLD not in cmd['script']: raise SystemExit('story_ch12: the Sky-River Guide script changed; re-check its HM05 gate')
    cmd['script'] = cmd['script'].replace(GUIDE_GATE_OLD, GUIDE_GATE_NEW, 1)
    e['pages'][0]['story'] = TAG


CLOUD_GAZER = ["Cloud-Gazer: East of here the Glass Road drops off the plateau onto Conductors' Causeway."]   # the rest spoiled Ch12's last beat
STAGE = {
    320: {"(A narrow band of steel sits on his wrist, set with a bead of cloudy Lattice-glass.)":
          [MV('Directorate Officer', ['turn_down', 'wait 8', 'turn_left']),
           S('pbSEPlay("Ring Glass Harmonic", 40, 140)\npfm_glow(14, 18, 34, 8, 10)')]},
    324: {"Child (pointing up at the storm): My dad says there's a dragon in it.":
          [MV('Skybridge Child', ['turn_up']), S('pbSEPlay("Anim/Thunder1", 30, 60)'), {'wait': 12},
           N('Child', "My dad says there's a dragon in it.")]},
}


def edit(mid, fns):
    """apply fn(events) for each fn to one map's events block (only that block is re-dumped, as storylayer does)"""
    path = os.path.join(SL.HERE, 'specs', FILES[mid])
    chunks = open(path, encoding='utf-8').read().split('\n---\n')
    for i, chunk in enumerate(chunks):
        doc = yaml.safe_load(chunk)
        if not doc or doc.get('id') != mid: continue
        evs = doc.get('events') or []
        before = copy.deepcopy(evs)
        for fn in fns: fn(evs)
        if evs == before: return
        lines = chunk.split('\n')
        k = max(n for n, l in enumerate(lines) if l.startswith('events:'))
        chunks[i] = SL._events_chunk(lines, k, evs, i == len(chunks) - 1)   # keeps keys after `events:`
        open(path, 'w', encoding='utf-8').write('\n---\n'.join(chunks))
        return
    raise SystemExit('story_ch12: no map %d in %s' % (mid, path))


def spec_of(mid):
    return next(d for d in yaml.safe_load_all(open(os.path.join(SL.HERE, 'specs', FILES[mid]))) if d and d.get('id') == mid)


def main():
    take0 = spec_of(321).get('take_events')
    print('map 320: %d events' % SL.patch(FILES[320], 320, events_320(), None, TAG))
    print('map 321: %d events' % SL.patch(FILES[321], 321, events_321(), None, TAG))
    for name, pages in rest_pages(spec_of(321)).items():
        print('map 321: %s (%d)' % (name, SL.set_pages(FILES[321], 321, name, pages, TAG)))
    if spec_of(321).get('take_events') != take0: raise SystemExit('story_ch12: 321 lost its take_events')
    edit(322, [first_page('Mart Clerk', MART_CLERK)]); print('map 322: Mart Clerk ("Status")')
    edit(323, [sky_river_guide]); print('map 323: the sky-river guide waits for V133 8')
    print('map 323: %d events' % SL.patch(FILES[323], 323, [at(curfew_night(), 0, 0)], None, TAG))
    edit(324, [first_page('Cloud-Gazer', CLOUD_GAZER)]); print('map 324: Cloud-Gazer')
    print('map 324: %d events' % SL.patch(FILES[324], 324, [at(curfew_night(), 0, 0)], None, TAG))
    print('map 325: %d events' % SL.patch(FILES[325], 325, events_325(), None, TAG))
    for name, pages in HALL_PAGES.items():
        print('map 325: %s (%d)' % (name, SL.set_pages(FILES[325], 325, name, pages, TAG)))
    print('map 326: %d events' % SL.patch(FILES[326], 326, events_326(), None, TAG))
    for name, pages in pages_326(spec_of(326)).items():
        if pages is None: continue
        print('map 326: %s (%d)' % (name, SL.set_pages(FILES[326], 326, name, pages, TAG)))
    print('map 333: %s (%d)' % (ODESSA_ARENA, SL.set_pages(FILES[333], 333, ODESSA_ARENA, [
        page(G11_FIGHT, 'ODESSA', 'down'), page(G11_AFTER, 'ODESSA', 'down', cond={'self': 'A'})], TAG)))
    print('map 332: %d events' % SL.patch(FILES[332], 332, events_332(), None, TAG))
    print('map 332: Quarantine (%d)' % SL.set_pages(FILES[332], 332, 'Quarantine Pigeonhole (Morwen)', [page(QUARANTINE)], TAG))
    for name, pages in chute_pages(spec_of(332)).items():
        print('map 332: %s (%d)' % (name, SL.set_pages(FILES[332], 332, name, pages, TAG)))
    edit(332, [gate_side_content('Dead-Letter Carousel'), gate_side_content('Archive Mastery Coffer')])
    print('map 332: the carousel and the coffer shut at V133 5-7')
    if os.path.exists(os.path.join(SL.HERE, 'specs', FILES[746])):
        for name in ('Stormwatch Spire Lift 27', 'Stormwatch Spire Lift 28', 'Stormwatch Spire Lift 29'):
            print('map 324: %s (%d)' % (name, SL.set_pages(FILES[324], 324, name, [page(LIFT_324, trigger='touch')], TAG)))
        print('map 746: %d events' % SL.patch(FILES[746], 746, events_746(), None, TAG))
        for name, pages in spire_pages(spec_of(746)).items():
            print('map 746: %s (%d)' % (name, SL.set_pages(FILES[746], 746, name, pages, TAG)))
        print('map 745: %d events' % SL.patch(FILES[745], 745, events_745(), None, TAG))
        print('map 745: debris (%d)' % SL.set_pages(FILES[745], 745, 'Splitter Casing Debris', DEBRIS_PAGES, TAG))
        edit(745, [first_page('Zekrom Core Housing', CORE)]); print('map 745: the core housing')
    # the mail-ship (0 -> 1) on the Tetherline's arrival; the Cloudstair's porter and searchlight in the script's words
    edit(730, [mate_730]); print('map 730: the boarding no longer tells the mail-ship in a box')
    print('map 732: %d events' % SL.patch(FILES[732], 732, events_732(), None, TAG))
    edit(732, [loader_732]); print('map 732: the loader')
    edit(724, [porter_724]); print('map 724: the porter')
    edit(323, [porter_323]); print('map 323: the off-duty porter')
    print('map 726: %d events' % SL.patch(FILES[726], 726, events_726(), None, TAG))
    edit(726, [beams_726]); print('map 726: the searchlight sweeps')
    # "Half a Second" (9 -> 10) at the causeway's first puddle
    print('map 740: %d events' % SL.patch(FILES[740], 740, events_740(), None, TAG))
    print('map 740: the rain-pool (%d)' % SL.set_pages(FILES[740], 740, 'Lagging-Reflection Rain-Puddle', PUDDLE_740, TAG))
    for mid, mapping in STAGE.items():
        print('map %d: stage directions %s' % (mid, sorted(SL.replace_lines(FILES[mid], mid, mapping, TAG).values())))


if __name__ == '__main__':
    main()
