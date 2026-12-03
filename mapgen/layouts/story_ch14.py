#!/usr/bin/env python3
"""story_ch14: the Chapter 14 story beats ("The Deep Seams", story/33_SCRIPT_CH14.md) on the maps that are built:
Gemini's Cragholm (mapgen/layouts/cragholm_town.py 360-363, cragholm_gym.py 370-374; commit 49164303, "Act IV Batch
4A"), Duneholt (duneholt_exterior.py / duneholt_interiors.py 200-214; the Ch6 layer story_ch6.py writes there too) and
the bone-carters' camp (930). A STORY LAYER (storylayer.py): events are upserted by name, Gemini's own events get new
pages with set_pages (they keep their place), nothing else in those specs changes. On Duneholt this layer only ADDS
events (names ending "(Ch14)" or naming the Ch14 role) or appends pages to events the Ch6 layer never touches, so
story_ch6.py and this layer can run in either order.

Gemini staged most beats on 360 / 363 / 373 as one script blob each, with the stage directions printed in boxes and the
lines merged or reworded. Those events are restaged here: the script's words, one box per line, the bracketed
narration played (move routes, fades, tones, SEs, pfm_* staging; mapgen/ruby/026_Cragholm.rb). One scene per beat:
016_Movies.rb registers no Ch14 scene, so RD-1 "The Ring Sings" is played on the tilemap here.

CH14_STEP (V135, design/FLAGS.md), map by map:
  770 the Grave Glass    0 -> 1  (Gemini's Batch 6D) as you step up to the Glass at the north gate: the embalmer, "thin"
  360 "Sit Down"         1 -> 2  as you come up to the top lift-cage: the officer, Bastian, Pip drops in on a rope;
                                 "the long way" (a fade down into 363's top gallery)
  363 "The long way"     2       Pip runs ahead through the galleries, waits and taps her foot; the timber door on its
                                 counterweight; the refuge
  363 Larch's bench      2 -> 3  "Never, ever let them examine you." (GO_WILLING's foreshadowing)
  363 the refuge         2-8     the Lantern Hollow (Rowan / Teo / Wick by ROWAN_ALIVE, TEO_SAVED), Thistle (HOLLOW
                                 standing >= 3), the field hospital (CORVIN_FREED), the screens, the bread line
  363 the cot            3 -> 4  Day two: Anja's column (Zainab Darzi; ANJA_EXPOSED); Anja and Zainab stay the day
  363 the long table     4       the meal (Juno by !JUNO_ESTRANGED, Rowan by ROWAN_ALIVE); talking to Bastian first
                                 plays it too
  363 Bastian's lamp-room 4 -> 5 Bastian's Account; the night; the next morning on 360
  360 "Selectively"      5 -> 6  (15_COMEDY Ch14) at the top lift-cage; the gym opens
  360 -> 370-373 Gym 13  6 -> 7  the door is shut before step 6; Bastian in 373: Prismfall.gym_battle(pfm_gym(
                                 :LEADER_BASTIAN), double: false), the GEODE BADGE, TM76; Amber's Mega line is
                                 PrismfallSpeech (plugins/Prismfall Z-Power 005)
  363 the Ring-Day       7 -> 8  OS_RING_DAY's own scene (plugins/Prismfall Trials 114 :ringday) played in parts
                                 (pfm_scene_part), its narration staged; RD-1 on "He drops the ring"; Larch's sums
  363 the badge case     8 -> 9  :ch14_telemetry (destroy / sabotage / leave), S138
  363 the raid           9       the lamps go out, Pip, Bastian; checkpoint; "Willing" (GO_WILLING) at the bench
  363 the shaft-head     9       Thistle holds: pbRegisterPartner(:HOLLOW_THISTLE, "Thistle", 14), Pruitt + Vance,
                                 :CAVE (lose: whiteout, the raid replays from the bench, the telemetry choice kept)
  9 -> 10  784 the Darkglass Mine, Marchetti, :ch14_marchetti, S139: NOT BUILT (set by hand)
  363 the aftermath      S139    the back seam; Bastian sends you south; the quest log
  200 the Terrace Bazaar 10      Duneholt at the war's edge: the water queue, the caravans leaving east; V109 = 1
  206 Hall of Audience   10 -> 11 Kassan and the Elector's Lease
  201 the Gale Post      11      Marisol's letter (mail-call)
  209 the Dig Lab        11      Sahar: "Bastian sent you." (OS_AMBER_AGAIN is the Ch6 Sahar's trial talk)
  204 Aquifer Quarter    10-11   the well-keeper; the dry well is the way down (783 NOT BUILT: a spoken line)
  11 -> 12 783 the Undersands, Groudon (:GROUDON_UNDERSANDS), S140, V109 = 2: NOT BUILT (set by hand)
  204 the well-head      12      an hour later: the pebble, plink; Sahar looks west; Stonesleep
  930 the carters' camp  10+     Zainab at the fire (hangout; OS_CARTERS_DEAD is not written yet)
  12 -> 13 781 Hindmoor, the sponsor ship, STORY_CHAPTER 15: NOT BUILT (set by hand)
Gym 13's trainers: Gemini's five reused Act III route trainers (Anselm 724, Njal / Hallvard 721, Ferro / Coyle 740,
Lv 49-55); they become the script's Gym 13 roster from routes.py (Dolph, Jacinth, Clem, Ness, Petra, Lv 57-61), and
360's gemcutter Arabella (756 Kingsmead) becomes Opaline. Positions, sight and Gemini's hint lines stay.

Run after cragholm_town.py / cragholm_gym.py / the Duneholt layouts (they rewrite these specs from scratch):
    python3 -I layouts/story_ch14.py && python3 -I build.py 200 201 204 206 209 360 363 370 371 372 373 770 930 --no-preview"""
import copy, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from story_early import P, N, S, IF, CH, MV, page, ev
import story_early as SE
import storylayer as SL
import yaml

TAG = 'ch14'
STEP = 'CH14_STEP'
SE.NAMES.update({'BASTIAN': 'Bastian', 'PIP': 'Pip', 'LARCH': 'Larch', 'ANJA': 'Anja', 'THISTLE': 'Thistle',
                 'ROWAN': 'Rowan', 'TEO': 'Teo', 'WICK': 'Wick', 'CORVIN': 'Corvin', 'WENLOW': 'Wenlow', 'JUNO': 'Juno',
                 'QUENT': 'Quent', 'KASSAN': 'Kassan', 'SAHAR': 'Sahar'})
FILES = {770: '770_vigil.yaml', 200: '200_duneholt_terrace_bazaar.yaml', 201: '201_duneholt_pc.yaml', 204: '204_duneholt_aquifer_quarter.yaml',
         206: '206_electors_palace_hall.yaml', 209: '209_sahars_dig_lab.yaml', 360: '360_cragholm.yaml',
         363: '363_cragholm_lift_galleries.yaml', 370: '370_cragholm_gym_lamp_room.yaml',
         371: '371_cragholm_gym_prism_gallery.yaml', 372: '372_cragholm_gym_quarry.yaml',
         373: '373_cragholm_gym_warden_arena.yaml', 930: '930_bone_carters_camp.yaml'}
GYM13 = 'pfm_gym(:LEADER_BASTIAN)'
OFFICER = 'trainer_MERIDIAN_DIRECTORATE'


def V(n, **kw): return dict({'var': [STEP, n]}, **kw)
def at(e, x, y): e['at'] = [x, y]; return e
def show(sheet, d=2): return [{'graphic': [sheet, 0, d, 0]}, {'opacity': 255}]
def hide(): return [{'opacity': 0}]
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
def say(who, text, ev_name=None, expr='neutral', emote=''):
    return P(who, expr, text, emote, ev_name or '')
def flag(name): return '(pf_flag(:%s) == true)' % name                 # strictly true / false (Essentials v21 IF)
def quest(text):
    """Eighteen Roads, the act's one quest line, rewritten (Ch13 made it; pfm_quest only logs a new id)"""
    t = text.replace('"', '\\"')
    return S('if !pfm_quest(:eighteen_roads, "Eighteen Roads", "%s")\n'
             '  $PokemonGlobal.pf_quests[:eighteen_roads][:text] = "%s"\n'
             '  pbMessage("\\\\se[GUI save choice]" + _INTL("QUEST LOG: \\"Eighteen Roads\\" — %s"))\n'
             'end' % (t, t, t))
BACK = MV('player', ['dir_fix_on', 'backward', 'dir_fix_off'])
def tap(who, n=2):
    """Pip waits at a landing and taps her foot"""
    return MV(who, ['step_anime_on', 'wait %d' % (12 * n), 'step_anime_off'])


# ============================================================================================ 770 Vigil, the Grave Glass
EMBALMER = 'Grave Glass Embalmer'
GRAVE_GLASS = [
    # the north gate; the Grave Glass stands across the road like a door with no handle; in it, the road goes on, under
    # a darker sky
    MV('player', ['turn_up']), S('pbSEPlay("Ring Glass Harmonic", 40, 60)'), pan(8, 2), {'wait': 30},
    S('pfm_tone(-30, -30, -10, 20, 20)'), {'wait': 20}, S('pfm_fade_in(20)'), S('pfm_pan_home(20)'),
    S('pfm_face("%s", :player)' % EMBALMER), S('pfm_face(:player, "%s")' % EMBALMER),
    N('Embalmer', "North? Through there? Living folk go through now and then."),
    N('Embalmer', "Mind you come out the far side the same shape."),
    MV(EMBALMER, ['turn_up', 'wait 24']), S('pfm_face("%s", :player)' % EMBALMER),      # squinting at you
    '\\pfe[question]Embalmer: ...Huh. You don\'t show up right in it.',
    N('Embalmer', "Not wrong. Just thin. Like you've been through before."),
    # under your collar, the scar is cool; for once, it's the glass that's warm
    MV('player', ['turn_up']), S('pfm_glow(50, 30, 6, 30, 30)'),
    {'var': [STEP, 1]}]
EMBALMER_IDLE = [N('Embalmer', "Mind you come out the far side the same shape.")]


def events_770():
    strip = [at(ev('The Grave Glass (Ch14) %d' % (i + 1), page(GRAVE_GLASS, trigger='touch', through=True),
                   page([], cond=V(1), through=True)), 36 + i, 12) for i in range(4)]
    return strip


def setpages_770():
    return {EMBALMER: [page(GRAVE_GLASS, 'NPC 19', 'down'), page(EMBALMER_IDLE, 'NPC 19', 'down', cond=V(1))]}


# ============================================================================================ 360 Cragholm
BAS, PIP360, OFF360 = 'Bastian Ore (Top Lift)', 'Pip (Lift-Cages)', 'Directorate Officer'
TOP_IN = ('$game_player.y <= 15 && $game_player.x >= 16 && $game_player.x <= 36')
ARRIVAL_CHECK = [S('if %s\n  $game_self_switches[[@map_id, @event_id, "B"]] = true\n  $game_map.need_refresh = true\nend' % TOP_IN),
                 {'wait': 6}]
SIT_DOWN = [
    # Cragholm: a canyon wall of lamplit galleries linked by iron lift-cages that clank and sway on chains; hundreds of
    # little lamps, like a city built inside a lantern
    S('pfm_fade_out(10)'), moveto('player', 24, 14, 'up'), moveto(OFF360, 25, 11, 'left'),
    S('pfm_fade_in(16)'),
    S('pbSEPlay("Elevator moving", 45, 70)'), pan(8, 4), {'wait': 24},
    S('pbSEPlay("Elevator end", 50, 60)'), {'wait': 16},
    # at the main lifts: Directorate guards in grey, Linesmen with clipboards; MIND YOUR HEADS under the printed sign
    MV('Directorate Sentry', ['turn_down', 'wait 16', 'turn_right']), S('pfm_pan_home(24)'),
    # at the top cage, the old man in a miner's hat with a lamp on it, a clay pipe in enormous hands; an officer at him
    N('Directorate Officer', "—registered with the Deep Works office by sundown, Warden."),
    N('Directorate Officer', "Every miner. Every name."),
    say('BASTIAN', "Eh?", BAS),
    MV(OFF360, [{'jump': [0, 0]}]),                                                 # (louder)
    N('Directorate Officer', "EVERY NAME."),
    say('BASTIAN', "Lovely weather for it.", BAS, 'happy'),
    # the officer gives up and stalks off; Bastian watches him go, then turns the lamp on his hat towards you
    MV(OFF360, ['up', 'right', 'right', 'right', 'right', 'turn_left'], wait=False),
    MV(BAS, ['turn_right', 'wait 30']), S('pfm_face("%s", :player)' % BAS),
    S('pfm_glow(46, 36, 8, 10, 16)'),
    say('BASTIAN', "Ilsa sent you? Course she did.", BAS),
    N('Bastian', "She sent word on a mirror, and the mirror sent it to me crooked, but I got the gist."),
    N('Bastian', "Sit down. No, there. That crate. I'm telling you about the crown."),
    # he opens his mouth; shuts it; looks at the guards on the lift
    {'wait': 20}, MV(BAS, ['turn_left', 'wait 24', 'turn_up', 'wait 16']), S('pfm_face("%s", :player)' % BAS),
    say('BASTIAN', "...Not here. The rock's got ears and so's that lot. Pip!", BAS, 'deadpan'),
    # a girl drops out of the lift-cage above on a rope, lands on the crate you were about to sit on, doesn't fall off
    MV(PIP360, show('PIP', 2) + [{'script': 'moveto(25, 9)'}, 'through_on']),
    S('pbSEPlay("Player jump", 80, 90)'), MV(PIP360, [{'jump': [0, 4]}, 'turn_left']),
    S('pbSEPlay("Player bump", 70, 70)'),
    say('PIP', "Here! Is this them? The ferry one?", PIP360, 'happy'),
    N('Pip', "You're shorter than on the screens. Everyone is."),
    N('Pip', "I'm Pip. I'm fourteen. I'm the fastest lamp-runner in Ossaria, and that's not bragging, there's a board."),
    say('BASTIAN', "Take them down. The long way. Not the lifts.", BAS),
    say('PIP', "The long way's my favourite way. Keep up!", PIP360, 'smug'),
    {'var': [STEP, 2]},
    MV(PIP360, [{'speed': 5}, 'left', 'left', 'left', 'up', 'up', {'opacity': 0}], wait=False),
    MV('player', ['left', 'left']),
    S('pfm_fade_out(14)'), {'se': 'Door enter'}, to(363, 11, 9, 'right')]

SELECTIVELY = [
    # the next morning, at the top lift-cage (the account ends on 360, under black)
    S('pfm_fade_out(1)'), moveto('player', 24, 14, 'up'), moveto(OFF360, 29, 10, 'left'), moveto(BAS, 24, 11, 'down'),
    S('pfm_fade_in(30)'),
    MV(OFF360, ['left', 'left', 'left', 'left', 'down', 'turn_left']),
    N('Directorate Officer', "Warden Ore! Are you sheltering fugitives?"),
    S('pfm_face("%s", "%s")' % (BAS, OFF360)),
    say('BASTIAN', "Eh? Ferrets? No ferrets here, son.", BAS, 'happy'),
    N('Directorate Officer', "FUGITIVES."),
    say('BASTIAN', "Oh, I've had it for years. Doctor says it's the dust.", BAS, 'happy'),
    {'wait': 20},
    # forty meters away, behind rock, Pip opens a biscuit tin
    S('pbSEPlay("Mining iron", 30, 170)'), {'wait': 6}, S('pbSEPlay("Mining iron", 25, 150)'), {'wait': 10},
    MV(BAS, ['turn_left']),
    say('BASTIAN', "Pip! Those are the ginger ones! Put two back!", BAS, 'shocked', 'shock'),
    S('pfm_face("%s", "%s")' % (BAS, OFF360)),
    N('Directorate Officer', "..."),
    say('BASTIAN', "Eh?", BAS, 'happy'),
    # once the officer's gone, not deaf at all
    MV(OFF360, ['up', 'right', 'right', 'right', 'right', 'turn_left']),
    S('pfm_face("%s", :player)' % BAS),
    say('BASTIAN', "Gym's open.", BAS),
    N('Bastian', "Go and break your head on my lamps. I'll be along in ten minutes."),
    N('Bastian', "Rock's patient. I'm only seventy-four."),
    {'var': [STEP, 6]},
    MV(BAS, ['through_on', 'down', 'down', 'right', 'right', 'right', 'right', {'opacity': 0}])]

GYM_DOOR = [IF('$game_variables[135] >= 6',
               [{'se': 'Door enter'}, S('pfm_fade_out(8)'), to(370, 12, 19, 'up'), S('pfm_fade_in(8)')],
               [S('pbSEPlay("Player bump", 80, 80)'),
                N('Lamp-House Usher', "Warden Ore hasn't opened the Lamp Galleries yet."), BACK])]

OFFICER_LINES = ['Directorate Officer: Meridian Deep Works holds a century lease on everything under this mountain, signed by Prince-Elector Kassan himself.']
OFFICER_AFTER = 'Directorate Officer: Warden Ore insists he cannot hear our registration orders. Remarkably, he heard a biscuit tin open forty yards away.'


def setpages_360():
    return {
        'Cragholm Ch14 Story Controller': [
            page([]), page(ARRIVAL_CHECK, cond=V(1), trigger='parallel'), page(SIT_DOWN, cond=V(1, self='B'), trigger='autorun'),
            page([], cond=V(2)), page(SELECTIVELY, cond=V(5), trigger='autorun'), page([], cond=V(6))],
        BAS: [page([say('BASTIAN', "Eh?", BAS)], 'BASTIAN', 'down'),
              page([], cond=V(2)),
              page([say('BASTIAN', "Rock's patient. I'm only seventy-four.", BAS)], 'BASTIAN', 'down', cond=V(5)),
              page([], cond=V(6))],
        PIP360: [page([], through=True)],                                          # an actor: she drops in once
        OFF360: [page(list(OFFICER_LINES), OFFICER, 'left'), page(OFFICER_LINES + [OFFICER_AFTER], OFFICER, 'left', cond=V(6))],
        'Cragholm Gym Door': [page(GYM_DOOR, trigger='touch')]}


# ============================================================================================ 363 the Lift Galleries
PIP, LARCH, QUENT = 'Pip (Deep Seams)', 'Professor Larch', 'Doctor Percival Quent'
LONG_WAY = [
    # the long way down: ladders, a disused lift-shaft, a seam so low you crouch. Pip waits at each landing
    moveto(PIP, 13, 9, 'left'), S('pfm_fade_in(16)'),
    {'wait': 10}, tap(PIP),
    MV(PIP, [{'speed': 5}, 'right', 'right', 'down', 'down', 'turn_up'], wait=False),
    MV('player', ['right', 'right', 'right', 'right', 'down']), tap(PIP),
    MV(PIP, [{'speed': 5}, 'down', 'down', 'down', 'down', 'down', 'turn_up'], wait=False),
    MV('player', ['down', 'down', 'down', 'down', 'down']), tap(PIP, 3),
    MV(PIP, [{'speed': 5}] + ['right'] * 9 + ['down', 'turn_up'], wait=False),
    MV('player', ['down'] + ['right'] * 9), tap(PIP),
    # below the Deep Works' lowest gallery, a wall of old timbers swings open on a counterweight
    MV(PIP, ['turn_down']), S('pbSEPlay("Door slide", 80, 45)\npfm_shake(1, 14, 10)'), {'wait': 16},
    S('pbSEPlay("Elevator end", 50, 50)'), {'wait': 10},
    MV(PIP, ['through_on', 'down', 'down', 'down', 'down', 'down', 'down', 'down', 'down', 'turn_up', 'through_off'], wait=False),
    MV('player', ['down', 'down', 'down', 'down', 'down', 'down', 'down']),
    # beyond it: a long cavern lit by a hundred miners' lamps; cots, washing on lines between pit-props, children, a
    # squeezebox played badly; stew and wet stone
    S('pfm_glow(40, 26, 0, 30, 30)'), pan(2, 5), {'wait': 30}, S('pfm_pan_home(24)'),
    say('PIP', "Everyone the Accord and the sun-badge lot would rather didn't exist.", PIP),
    N('Pip', "Grandad collects them. Like stamps."),
    {'selfswitch': ['A', True]}]

LARCH_MEET = [
    say('LARCH', "There you are. Odessa said you'd be \"along when you're along\".", LARCH, 'happy'),
    N('Larch', "She was right, which she'll be insufferable about."),
    say('LARCH', "You'll want to know what I've been doing. Hiding, mostly, and reading my own papers back to myself on the screens down here. They've cut it to pieces. I sound like a lunatic. I sound like a lunatic with excellent posture.", LARCH),
    say('LARCH', "One thing. Before anybody else gets to you, and they will try.", LARCH, 'sad'),
    N('Larch', "If anyone from Meridian ever offers to \"check you over\", a Fellowship medical, a scan, a nice doctor with warm hands..."),
    N('Larch', "no. Never, ever let them examine you."),
    N('Larch', "Not for any reason. Not even if I'm the reason."),
    say('LARCH', "Promise me you heard that.", LARCH),
    N('Larch', "You don't have to say it. You just have to have heard it."),
    {'var': [STEP, 3]}]
LARCH_IDLE = [say('LARCH', "Never, ever let them examine you. Not for any reason.", LARCH, 'sad')]

BADGE_CASE = [
    # Larch has your badge case open on the miner's bench under the hooded lamp; thirteen badges; the lining out
    S('pfm_fade_out(8)'), moveto('player', 7, 28, 'left'), moveto(LARCH, 6, 28, 'right'), S('pfm_fade_in(12)'),
    S('pfm_glow(30, 24, 6, 16, 20)'),
    MV(LARCH, ['turn_down', 'wait 16']), S('2.times { pbSEPlay("Mining pick", 30, 170); pbWait(0.3) }'),
    MV(LARCH, ['turn_right']),
    say('LARCH', "I've wanted to do this since Ferrow's Landing.", LARCH),
    N('Larch', "The way it chords when you win."),
    N('Larch', "That's not a badge case. Badge cases don't have opinions."),
    # inside the lining: a sliver of glass, rainbow-dark, no longer than a fingernail; wired to it, a flat brass
    # button with a sunburst stamped on the back
    MV(LARCH, ['turn_down', 'wait 20']), S('pbSEPlay("Ring Glass Harmonic", 35, 170)\npfm_flash(170, 150, 230, 4, 70)'),
    {'wait': 20}, MV(LARCH, ['turn_right']),
    say('LARCH', "Lattice-glass. And a transmitter.", LARCH, 'angry'),
    say('LARCH', "Every badge you've won, it's recorded your... whatever it is in you.", LARCH),
    N('Larch', "Resonating with that Warden's Plate. Thirteen Plates."),
    N('Larch', "And it's sent every one of them home."),
    say('LARCH', "Voss isn't watching you. He's tuning you.", LARCH, 'angry'),
    {'wait': 30},                                                                   # she looks up; never old before
    say('LARCH', "They issued that case to every Fellowship child.", LARCH, 'sad'),
    N('Larch', "I wrote the Fellowship's charter. I signed the form it came with."),
    {'wait': 20},                                                                   # your first words since the Mindscape
    PC('neutral', "What do we do with it?"),
    say('LARCH', "\"We.\" Good. Three ways. Choose. It's your case.", LARCH),
    {'switch': ['CH14_TELEMETRY_SCENE', True]},
    CH(["Smash it.", "Feed it lies.", "Leave it."], [
        [S('pf_choose(:ch14_telemetry, :destroy)'),
         # a stone on it; then the stone through it; the brass button cracks, the glass goes to sand
         S('pbSEPlay("Rock Smash", 90, 100)\npfm_shake(2, 18, 6)'), {'wait': 8},
         S('pbSEPlay("Glass Shatter Burst", 45, 140)'), {'wait': 16},
         say('LARCH', "He'll know by morning. He'll stop guessing and start hurrying.", LARCH),
         N('Larch', "That's not nothing. That's not everything, either.")],
        [S('pf_choose(:ch14_telemetry, :sabotage)'),
         # the lining back in, two new wires, a crumb of crystal from Bastian's seam where the glass was
         MV(LARCH, ['turn_down', 'step_anime_on']), S('3.times { pbSEPlay("Mining pick", 30, 180); pbWait(0.35) }'),
         MV(LARCH, ['step_anime_off', 'turn_right']),
         say('LARCH', "It'll keep singing. Flat.", LARCH, 'smug'),
         N('Larch', "A quarter-tone under every Plate, every badge, all the way to the Festival."),
         N('Larch', "He'll build his whole machine to a wrong note."),
         say('LARCH', "And every badge from here on, you'll wonder if he's heard it.", LARCH, 'sad'),
         N('Larch', "So will I. Win them anyway.")],
        [S('pf_choose(:ch14_telemetry, :leave)'),
         S('pbSEPlay("GUI menu close", 60, 70)'), {'wait': 20},                     # you fold the lining back in
         say('LARCH', "...All right. Your case. Your call.", LARCH, 'sad'),
         {'wait': 50},                                                              # a long pause
         N('Larch', "I'd have liked to break something today. I'll find something else.")]], cancel=0),
    {'var': [STEP, 9]}]

M5_OFFER = [say('LARCH', "A ring nobody's ever heard sing, on a child nobody can scan. I'd like to see it work before somebody else does. Humour an old engineer.", LARCH)]

RAID_EV, PIP_RAID = 'The Raid (Ch14)', 'Pip (raid)'
RAID = [
    # somewhere above, a lift-cage comes down too fast; then another; then the upper gallery lamps go out, one after
    # another, all the way down, like someone running a hand along them
    S('pfm_fade_out(1)'), moveto('player', 7, 28, 'left'), S('pfm_fade_in(4)'), {'wait': 20},
    S('pbSEPlay("Elevator moving", 80, 150)'), {'wait': 14}, S('pbSEPlay("Elevator end", 90, 60)\npfm_shake(2, 20, 8)'),
    {'wait': 10}, S('pbSEPlay("Elevator moving", 80, 160)'), {'wait': 10}, S('pbSEPlay("Elevator end", 90, 55)\npfm_shake(3, 20, 8)'),
    MV('player', ['turn_up']), S('pfm_lamps_out(10, 0.22)'),
    # Pip, sliding down a rope
    MV(PIP_RAID, show('PIP', 2) + ['through_on', {'jump': [0, 3]}]), S('pbSEPlay("Player bump", 70, 70)'),
    say('PIP', "Grandad says they're on the lifts!", PIP_RAID, 'panic', 'exclaim'),
    N('Pip', "Grey coats! All of them! He says get the doctor and the old lady and the... and the Hollow ones out the back seam, NOW."),
    # from the gallery above, not deaf at all
    say('BASTIAN', "NOBODY RUNS DOWN THE MAIN SHAFT.", None, 'angry'),
    N('Bastian', "Pip, the back seam. You, child, with me."),
    MV(PIP_RAID, ['through_on', {'speed': 5}, 'down', 'right', 'right', 'right', 'right', {'opacity': 0}], wait=False),
    MV(LARCH, ['through_on', {'speed': 4}, 'down', 'right', 'right', 'right', 'right', 'right', {'opacity': 0}]),
    S('pfm_selfsw("%s", "A", true)' % LARCH), {'selfswitch': ['A', True]},
    S('Prismfall.checkpoint'),
    # "Willing": as you pass Larch's bench on the way to the shaft
    MV('player', ['down', 'right', 'right', 'right']), {'wait': 10},
    MV(QUENT, show('QUENT', 2) + [{'opacity': 0}]), S('pfm_appear("%s", 30)' % QUENT),
    MV('player', ['turn_up']), {'wait': 30},
    # a tall man in a pristine white coat, a black case at his feet, alone, unhurried, as if here for some time
    say('QUENT', "Ah. You must be the young person with the unusual badge case.", QUENT),
    N('Quent', "Doctor Percival Quent. Fellowship medical."),
    say('QUENT', "Someone's interfered with your device. It may be dangerous, all that loose glass.", QUENT, 'happy'),
    N('Quent', "I can remove it painlessly. Two minutes."),
    N('Quent', "And while you're here, a full Fellowship medical, since nobody seems to have given you one."),
    N('Quent', "You'd like to know what you are, surely?"),
    CH(["Let him look.", "No."], [
        [say('QUENT', "Sensible. Sit. This won't hurt at all.", QUENT, 'happy'),
         S('Prismfall.game_over(:GO_WILLING)')],
        [MV(QUENT, ['turn_down', 'wait 10']),                                        # picking up the case
         say('QUENT', "Of course. The offer stands.", QUENT),
         N('Quent', "It always stands."),
         # he walks away up the gallery, unhurried
         MV(QUENT, ['through_on', 'right', 'right', 'up', 'up', 'up', {'opacity': 0}])]], cancel=2)]

SHAFT_EV, OFF1, OFF2 = 'Thistle (Lift-Shaft Raid)', 'Raid Directorate Officer 1', 'Raid Directorate Officer 2'
SHAFT_WIN = [
    # Thistle cuts the cage's guide-rope with one stroke; it doesn't fall; it just won't come any lower
    MV(SHAFT_EV, ['turn_up']), S('pbSEPlay("Cut", 90, 90)'), {'wait': 10},
    S('pbSEPlay("Elevator end", 80, 40)\npfm_shake(2, 16, 8)'),
    MV(OFF1, ['through_on', 'up', 'up', {'opacity': 0}], wait=False), MV(OFF2, ['through_on', 'up', 'up', {'opacity': 0}]),
    S('pfm_face("%s", :player)' % SHAFT_EV),
    say('THISTLE', "Go. Larch went down the Darkglass side with the director's dogs after her.", SHAFT_EV),
    N('Thistle', "I'll hold this. I've held worse."),
    S('pfm_set(:ch14_thistle_held)'), {'selfswitch': ['A', True]}]
SHAFT = [
    # the main shaft; the refugees going down the back seam, children first, Pip counting; above, cages of grey coats
    S('pbSEPlay("Elevator moving", 60, 90)'), pan(8, 2), {'wait': 24}, S('pfm_pan_home(16)'),
    # Thistle at the shaft-head, rope over her shoulder; she ties it off on a pit-prop, slowly
    MV(SHAFT_EV, ['turn_left', 'step_anime_on', 'wait 40', 'step_anime_off']), S('pfm_face("%s", :player)' % SHAFT_EV),
    say('THISTLE', "I know where a thread will fall. This one falls here.", SHAFT_EV),
    IF('(pf_standing(:HOLLOW).to_i >= 3) ? true : false',
       [say('THISTLE', "You've been kind to my people when it cost you.", SHAFT_EV, 'happy'),
        N('Thistle', "I noticed. I notice everything that isn't said. Stand by me.")],
       [say('THISTLE', "I don't owe you this. I'm doing it anyway.", SHAFT_EV, 'happy'),
        N('Thistle', "Stand there and don't get in my way.")]),
    # the first cage hits the landing; two Directorate officers step out
    S('pbSEPlay("Elevator end", 90, 70)\npfm_shake(3, 20, 8)'),
    MV(OFF1, show(OFFICER, 2) + [{'script': 'moveto(23, 6)'}, 'through_on', 'down', 'down', 'through_off'], wait=False),
    MV(OFF2, show(OFFICER, 2) + [{'script': 'moveto(25, 6)'}, 'through_on', 'down', 'down', 'through_off']),
    IF('pfm_ch14_shaft', SHAFT_WIN,
       # LOSE: whiteout to the Center; the raid replays from the bench, the telemetry choice kept
       [S('pfm_selfsw("%s", "A", false)\npfm_selfsw("%s", "A", false)' % (RAID_EV, LARCH)), {'exit': True}])]

AFTER_EV = 'Ch14 Raid Aftermath Controller'
CAST_AFTER = {'Pip (aftermath)': ('PIP', 23, 26, 2), 'Thistle (aftermath)': ('THISTLE', 26, 27, 4),
              'Bastian (aftermath)': ('BASTIAN', 24, 26, 2)}
AFTERMATH = [
    # the back seam; everyone counted out and counted back in; Pip has counted them three times
    S('pfm_fade_out(10)'), moveto('player', 24, 28, 'up'), cast(CAST_AFTER),
    IF(flag('ROWAN_ALIVE'), [cast({'Rowan (aftermath)': ('ROWAN', 27, 28, 4)})]),
    S('pfm_fade_in(20)'),
    MV('Pip (aftermath)', ['step_anime_on', 'wait 30', 'step_anime_off']),
    say('PIP', "All of them. Every one. And the grey coats got nobody.", 'Pip (aftermath)', 'sad'),
    # Thistle on a crate, a bandage round her hand, coiling the cut rope
    MV('Thistle (aftermath)', ['step_anime_on', 'wait 24', 'step_anime_off']),
    say('THISTLE', "I said I know where a thread will fall.", 'Thistle (aftermath)'),
    N('Thistle', "I didn't say it wouldn't hurt."),
    IF(flag('ROWAN_ALIVE'), [
        S('pfm_face("Rowan (aftermath)", "Thistle (aftermath)")'),
        say('ROWAN', "That was well done.", 'Rowan (aftermath)'),                    # to Thistle, quietly
        S('pfm_face("Rowan (aftermath)", :player)'),
        N('Rowan', "The Directorate will be back. The Lantern Hollow moves tonight."),
        N('Rowan', "West, to Gravenmoor. The dead don't inform on anyone.")]),
    say('BASTIAN', "They'll come back with more lamps. Good luck to them.", 'Bastian (aftermath)'),
    N('Bastian', "I've got forty years of lamps."),
    say('BASTIAN', "Go south, child. Duneholt. Sahar's well's gone dry, and the drill's found something hot under it, and she won't ask for help, so I'm asking for her. Then Gravenmoor.", 'Bastian (aftermath)', 'sad'),
    N('Bastian', "The dead have a lot to say this year."),
    quest("South to Duneholt. Sahar Ostrand's well is dry."),
    S('pfm_fade_out(12)'), uncast(list(CAST_AFTER) + ['Rowan (aftermath)']), S('pfm_fade_in(12)'),
    {'selfswitch': ['A', True]}]

# Day two: the column
# name: (sheet, home x, home y = where they stand all day two, start x, start y in the corridor, the walk in)
COLUMN = {'Zainab (refuge)': ('NPC 23', 23, 26, 24, 21, ['down'] * 5 + ['left']),
          'Rimeholt refugee 1': ('NPC 19', 25, 25, 25, 20, ['down'] * 5),
          'Rimeholt refugee 2': ('NPC 22', 23, 25, 23, 20, ['down'] * 5),
          'Anja (refuge)': ('ANJA', 25, 27, 24, 19, ['down'] * 8 + ['right']),
          'Rimeholt child 1': ('NPC 05', 26, 26, 24, 17, ['down'] * 9 + ['right', 'right']),
          'Rimeholt child 2': ('NPC 09', 22, 26, 24, 18, ['down'] * 8 + ['left', 'left'])}
def walk_in(name, wait=0, speed=3):
    sheet, _, _, _, _, route = COLUMN[name]
    return MV(name, ['wait %d' % wait] * (1 if wait else 0) + show(sheet, 2) + ['through_on', {'speed': speed}] + route +
              ['turn_down', 'through_off'], wait=False)
ZAINAB, ANJA = 'Zainab (refuge)', 'Anja (refuge)'
DAY_TWO = [
    S('if pbConfirmMessage(_INTL("A spare miners\' cot strung beneath warm lanterns. Rest for the night?"))\n'
      '  pfm_set(:ch14_slept)\nend'),
    IF('pfm?(:ch14_slept) ? true : false', [
        S('pfm_fade_out(20)'), S('$player.heal_party'), {'wait': 40},
        moveto('player', 24, 28, 'up')] +
       [moveto(n, sx, sy, 'down') for n, (_, _, _, sx, sy, _) in COLUMN.items()] + [
        # morning, if it's morning; the lamps get turned up, so it must be
        S('pfm_fade_in(30)'), S('pfm_glow(36, 26, 4, 20, 16)'),
        # a commotion at the timber door
        S('pbSEPlay("Door slide", 80, 45)'), {'wait': 10}, S('pbSEPlay("Crowd gasp", 45, 90)'), pan(8, 3), {'wait': 16},
        # a column in Rimeholt furs out of the dark, frostbitten, carrying children; a broad woman with a white
        # bone-flag on a pole at its head, the one flag both armies let pass
        walk_in(ZAINAB), walk_in('Rimeholt refugee 1', 10), walk_in('Rimeholt refugee 2', 16),
        S('pfm_pan_home(40)'), {'wait': 20},
        N('Zainab', "Forty-one living. Six who weren't, by the Rimed Sands, and I carried those too, to the carters' ground."),
        N('Zainab', "Zainab Darzi, Bone Chronicler. Somebody write that down, because I already did."),
        # behind her, last, limping, pulling a sledge with two children asleep on it: Anja
        walk_in(ANJA, 0, 2), walk_in('Rimeholt child 2', 6, 2), walk_in('Rimeholt child 1', 12, 2), {'wait': 150},
        {'wait': 20},
        IF(flag('ANJA_EXPOSED'), [
            # she sees you; she looks at the floor, and keeps looking at it
            S('pfm_face("%s", :player)' % ANJA), {'wait': 20}, MV(ANJA, ['turn_down', 'wait 20']),
            say('ANJA', "Rimeholt. Forty-one. I counted them twice.", ANJA, 'sad'),
            N('Anja', "It's the only thing I'm still allowed to count.")], [
            # she walks straight up to you, pulls off a mitten, and holds out her hand
            MV(ANJA, ['down', 'turn_left']),
            say('ANJA', "You let me say it myself.", ANJA),
            N('Anja', "I've been saying it all the way here. To every one of them."),
            MV('player', ['turn_right']), S('pbSEPlay("GUI sel cursor", 50, 70)'), {'wait': 24},   # her hand is ice
            S('pfm_glow(-30, -10, 30, 14, 10)')]),
        say('ANJA', "I sat on the readings.", ANJA, 'angry'),                       # at herself, not you
        N('Anja', "I sat on them and the sea came in."),
        N('Anja', "These are the ones the sea didn't take. That's my count now."),
        {'var': [STEP, 4]}], [])]

MEAL_CAST = {'Bastian (long table)': ('BASTIAN', 20, 30, 6), 'Pip (long table)': ('PIP', 26, 31, 8),
             'Larch (long table)': ('LARCH', 22, 29, 2), 'Miner (long table)': ('NPC 10', 25, 29, 2),
             'Refugee (long table)': ('NPC 19', 23, 31, 8)}
MEAL_EXTRA = ['Juno (long table)', 'Rowan (long table)', 'Thistle (long table)']
MEAL_LINES = [
    # date-bread and miners' stew at one long table; it's too small; nobody minds
    MV('Bastian (long table)', ['step_anime_on', 'wait 30', 'step_anime_off']),     # carving with a knife bigger than Pip
    IF('(%s && !%s) ? true : false' % (flag('ROWAN_ALIVE'), flag('JUNO_ESTRANGED')), [
        # Juno came down on the night lift with Odessa's courier, to see him: the far end; Rowan at the near end
        cast({'Juno (long table)': ('JUNO', 27, 29, 2), 'Rowan (long table)': ('ROWAN', 21, 31, 8)}), {'wait': 40},
        # halfway through, she passes the salt down the table without being asked; it gets to him; he uses it
        MV('Juno (long table)', ['turn_left', 'wait 10']), S('3.times { |i| pbSEPlay("GUI sel cursor", 40, 120 - i * 10); pbWait(0.35) }'),
        MV('Rowan (long table)', ['turn_right', 'wait 20', 'turn_up']), MV('Juno (long table)', ['turn_down'])]),
    IF('(!%s && !%s) ? true : false' % (flag('ROWAN_ALIVE'), flag('JUNO_ESTRANGED')), [
        # Juno next to Thistle, who was in the undercroft when they brought him up; Thistle cuts her bread for her
        cast({'Juno (long table)': ('JUNO', 26, 29, 2), 'Thistle (long table)': ('THISTLE', 27, 29, 4)}), {'wait': 30},
        MV('Thistle (long table)', ['step_anime_on', 'wait 30', 'step_anime_off'])]),
    say('BASTIAN', "Eat. All of you. The Deep Works can register my stew.", 'Bastian (long table)', 'happy'),
    N('Bastian', "Eh? What? Can't hear a thing."),
    S('pfm_set(:ch14_meal)')]
MEAL_OPEN = [S('pfm_fade_out(12)'), moveto('player', 24, 31, 'up'), cast(MEAL_CAST), S('pfm_fade_in(16)')]
MEAL_CLOSE = [S('pfm_fade_out(16)'), uncast(list(MEAL_CAST) + MEAL_EXTRA)]
MEAL_AT_TABLE = MEAL_OPEN + MEAL_LINES + MEAL_CLOSE + [S('pfm_fade_in(16)')]

LAMPROOM = 'Bastian Ore (Lamp-Room)'
ACCOUNT = [
    # the lowest of the Lift Galleries, the evening: a cot, a kettle and forty years of lamps; he closes the door, and
    # then a second door you didn't know was there
    S('pfm_fade_out(10)'), moveto('player', 11, 47, 'up'), moveto(LAMPROOM, 11, 46, 'down'),
    S('pfm_tone(-20, -30, -46, 16, 24)'),
    S('pbSEPlay("Door exit", 70, 80)'), {'wait': 24}, S('pbSEPlay("Door exit", 60, 60)'), {'wait': 24},
    say('BASTIAN', "Ilsa says you went into your own head and came out with a church in it.", LAMPROOM),
    N('Bastian', "Good. Then you'll know I'm not making this up."),
    N('Bastian', "I've seen three Festivals, two Sovereigns and one crown break."),
    N('Bastian', "AF 290. I was carrying the Stone Plate in the procession. Wardens carry their Plates up the nave, you see, and then the Choir sings, and the Crown takes them."),
    N('Bastian', "I was nearest the Choir loft."),
    say('BASTIAN', "There was brass behind the loft that had no business in a church.", LAMPROOM, 'sad'),
    N('Bastian', "Big brass, with dials."),
    N('Bastian', "And men in white coats with little gold suns on their pockets, watching the dials."),
    # under your collar, the scar stings: once, the way a cut stings when someone else says the word "cut"
    S('pfm_scar(1)'),
    say('BASTIAN', "When the Crown cracked, the dials jumped. They weren't surprised.", LAMPROOM),
    say('BASTIAN', "They were *pleased*.", LAMPROOM, 'angry'),
    say('BASTIAN', "Then Valen said \"find the child\". And Morwen Vane threw herself over a little thing in a Choir ribbon. And the next week Morwen was ruined, and nobody ever asked me what I saw.", LAMPROOM, 'sad'),
    N('Bastian', "I never told. I was afraid. I'm still afraid."),
    N('Bastian', "Seventy-four, and I still sleep with a lamp lit."),
    say('BASTIAN', "I'm telling you anyway.", LAMPROOM),
    # he looks at your Bag, where the Secret Articles are, still sealed; he doesn't ask
    MV(LAMPROOM, ['turn_left', 'wait 30']), S('pfm_face("%s", :player)' % LAMPROOM),
    say('BASTIAN', "Ilsa's father's papers. Don't open them in here.", LAMPROOM, 'deadpan'),
    N('Bastian', "Accord business in my lamp-room, and the ceiling falls in."),
    N('Bastian', "That's a mining rule. I just made it up."),
    {'var': [STEP, 5]},
    # the night; the next morning at the top lift-cage ("Selectively" plays there)
    S('pfm_fade_out(30)'), {'wait': 30}, {'se': 'Door exit'}, to(360, 24, 14, 'up')]
LAMPROOM_V4 = [IF('pfm?(:ch14_meal) ? true : false', [], MEAL_OPEN + MEAL_LINES + MEAL_CLOSE)] + ACCOUNT

LONG_CUT = [  # Gemini's long cut (the colour words for 374's Mastery; GYM_PUZZLES: "Bastian's story *is* the code")
    S('if pbConfirmMessage(_INTL("\\\\pf[BASTIAN,happy]Bastian: Kettle\'s on. Want an old man to tell the long cut of the Crown story again?"))\n'
      '  pbMessage(_INTL("\\\\pf[BASTIAN,neutral]Bastian: Four stones set in the Choir arch above the loft. First was AMETHYST — um, where was I? Right, then a ruby RED beside the brass dial..."))\n'
      '  pbMessage(_INTL("\\\\pf[BASTIAN,neutral]Bastian: Then an emerald GREEN above the choirboys — um, where was I? Ah, and last a sapphire BLUE right over the Stone Plate."))\n'
      '  pbMessage(_INTL("\\\\pf[BASTIAN,happy]Bastian: AMETHYST, RED, GREEN, BLUE. Rock remembers the order even when old men wander off!"))\n'
      'else\n'
      '  pbMessage(_INTL("\\\\pf[BASTIAN,neutral]Bastian: Mind your head out there, child. Forty years of lamps haven\'t gone out yet."))\n'
      'end')]

RING_CAST = {'Pip (lamp-room)': ('PIP', 13, 46, 4), 'Larch (lamp-room)': ('LARCH', 15, 44, 4)}
RING_READY = '(pf_trial_ready?(:BASTIAN_LAMPROOM) rescue false) ? true : false'
RING_DAY = [
    # Bastian's lamp-room: Pip perched on a crate; Larch by the door with a book she isn't reading
    S('pfm_fade_out(10)'), moveto('player', 11, 47, 'up'), moveto(LAMPROOM, 11, 46, 'down'), cast(RING_CAST),
    S('pfm_fade_in(16)'),
    IF(RING_READY, [
        S('pfm_scene_part(:OS_RING_DAY, :ringday, 0)'),
        # he unwraps an oilcloth: a plain gold band, and set in it a chip of stone with no colour at all
        MV(LAMPROOM, ['turn_left', 'wait 16']), S('2.times { pbSEPlay("GUI menu open", 45, 55); pbWait(0.4) }'),
        MV(LAMPROOM, ['turn_down']), S('pfm_glow(40, 34, 10, 10, 10)'),
        S('pfm_scene_part(:OS_RING_DAY, :ringday, 1)'),
        # he drops the ring into your palm; the chip catches the lamplight... and sings (RD-1, shots 1-2)
        MV(LAMPROOM, [{'jump': [0, 0]}]), S('pfm_ring_sings(:player)'),
        S('pfm_scene_part(:OS_RING_DAY, :ringday, 2)'),
        # somewhere under your ribs, something answers it (RD-1 shot 3); shot 4: Pip jumps off her crate, Bastian,
        # who can't hear it, lays his palm flat on the table, Larch lowers her book
        S('pfm_ring_answers'),
        MV('Pip (lamp-room)', [{'jump': [-1, 0]}], wait=False), MV(LAMPROOM, ['turn_left', 'wait 20'], wait=False),
        MV('Larch (lamp-room)', ['turn_down', 'wait 10']), S('pfm_face("Larch (lamp-room)", :player)'),
        S('pfm_face("%s", :player)' % LAMPROOM),
        S('pfm_scene_part(:OS_RING_DAY, :ringday, 3)')]),
    # Larch has closed the book; she's looking at the ring the way she looked at the NULL scan, at the very beginning
    S('pfm_face("Larch (lamp-room)", :player)'), {'wait': 40},
    MV('Larch (lamp-room)', ['turn_up', 'wait 10']),                                 # carefully, to nobody
    say('LARCH', "Brann cut that ten years ago.", 'Larch (lamp-room)'),
    say('BASTIAN', "Eh?", LAMPROOM, 'deadpan'),
    S('pfm_face("Larch (lamp-room)", "%s")' % LAMPROOM),
    N('Larch', "Nothing. An old woman doing sums."),
    {'var': [STEP, 8]},
    S('pfm_fade_out(16)'), uncast(RING_CAST), S('pfm_fade_in(16)')]

HOLLOW_LEADER, THISTLE_ALC, CORVIN, WENLOW = 'Lantern Hollow Leader', 'Thistle (Hollow Alcove)', 'Doctor Corvin', 'Medic Wenlow'
LEADER_TALK = [IF(flag('ROWAN_ALIVE'), [
    # gaunt, in a blanket, a chain-gall on his wrist; he looks at you for a long time
    S('pfm_face("%s", :player)' % HOLLOW_LEADER), {'wait': 40},
    say('ROWAN', "You broke a chain for me. I'm told I'm supposed to say something about debt. I'm too tired for debt. Sit, if you like.", HOLLOW_LEADER)],
    [IF(flag('TEO_SAVED'), [
        say('TEO', "He'd have known what to say to you. I don't. I just know where the bread is.", HOLLOW_LEADER)],
        [say('WICK', "We lead by committee. The committee's two people who don't agree on anything. It's very Hollow.", HOLLOW_LEADER)])])]
THISTLE_TALK = [IF('(pf_standing(:HOLLOW).to_i >= 3) ? true : false',
                   [say('THISTLE', "You. Sit by me. Hold this end. Don't pull.", THISTLE_ALC)],
                   # mending a rope, not looking at anyone
                   [MV(THISTLE_ALC, ['step_anime_on', 'wait 30', 'step_anime_off']),
                    say('THISTLE', "...", THISTLE_ALC, 'neutral', 'dots')])]
CORVIN_TALK = [say('CORVIN', "You got me off a barge. I've been trying to work out how to pay that back. I've settled on \"keep people alive in a hole\". Will that do?", CORVIN),
               # Wenlow waves with a bandage roll and drops it
               MV(WENLOW, ['turn_left', {'jump': [0, 0]}, 'turn_up']), S('pbSEPlay("Player bump", 50, 140)')]
WENLOW_TALK = [IF(flag('CORVIN_FREED'),
                  [MV(WENLOW, [{'jump': [0, 0]}]), S('pbSEPlay("Player bump", 50, 140)')],
                  [say('WENLOW', "Doctor Corvin's... away. I'm in charge! Of everything. I've read the book twice. The second time I understood about half.", WENLOW, 'happy')]),
               S('pfm_fade_out(8)\n$player.heal_party\npbSEPlay("Anim/HealBell", 70, 100)'), S('pfm_fade_in(8)')]
LOOKS = [  # once per visit: who leads the Lantern Hollow (ROWAN_ALIVE / TEO_SAVED), whether Corvin is here (CORVIN_FREED)
    S('lead = pfm_event("%s")\n'
      'if lead && !$game_switches[139]\n'
      '  lead.character_name = (pf_flag(:ROWAN_ALIVE) == true) ? "ROWAN" : ((pf_flag(:TEO_SAVED) == true) ? "TEO" : "WICK")\n'
      'end\n'
      'pfm_erase("%s") if pf_flag(:CORVIN_FREED) != true' % (HOLLOW_LEADER, CORVIN)),
    {'raw': [116, []]}]                                                             # Erase Event: until the next visit

SCREENS = [S('pbSEPlay("GUI menu open", 50, 60)\npfm_flash(140, 170, 220, 4, 40)'),
           "THE STEAMLINE — steam-glass across Ossaria's western dunes.",
           "THE RIMED SANDS — Isenmar's trenches, facing Ashkaar's Siege Camp.",
           "Between them, a Meridian convoy. LATTICE DEFENCE SUPPLY on every wagon.",
           S('pbSEPlay("GUI sel decision", 60, 60)\npfm_flash(255, 255, 255, 2, 30)'),   # a miner freezes the frame
           "The frame holds. The same crates, going to both camps."]
WELLWOMAN, MOTHER = 'Ossarian Well-Woman', 'Isenmar Mother'
BREAD_LINE = [
    S('pfm_face("%s", "%s")' % (WELLWOMAN, MOTHER)),
    N('Well-woman', "Your children eat our bread while your army drinks our wells."),
    S('pfm_face("%s", "%s")' % (MOTHER, WELLWOMAN)),
    N('Isenmar Mother', "My children didn't send the army."),
    # Bastian, from nowhere
    cast({'Bastian (stew pot)': ('BASTIAN', 20, 28, 8)}), S('pbSEPlay("Player bump", 40, 60)'),
    S('pfm_face("Bastian (stew pot)", "%s")' % WELLWOMAN),
    say('BASTIAN', "Seam doesn't ask. Seam doesn't care. Pot's big. Next.", 'Bastian (stew pot)'),
    MV('Bastian (stew pot)', ['through_on', 'down', 'down', {'opacity': 0}])]
COT_REST = [S('if pbConfirmMessage(_INTL("A warm refuge cot smelling of clean linen and stone dust. Rest your Pokémon?"))\n'
              '  pbFadeOutIn { $player.heal_party }\n'
              '  pbMessage(_INTL("Your Pokémon are fully rested."))\n'
              'end')]
DARKGLASS = [IF('pbRgssExists?("Data/Map784.rxdata") ? true : false',
                [IF('($game_variables[135] == 9 && !pfm?(:ch14_thistle_held)) ? true : false',
                    [say('THISTLE', "I know where a thread will fall. This one falls here.", None), BACK],
                    [{'se': 'Door enter'}, S('pfm_fade_out(8)'), to(784, 15, 37, 'right'), S('pfm_fade_in(8)')])],
                [S('pbSEPlay("Player bump", 70, 70)'), N('Miner', "Not down the Darkglass side. Not today."), BACK])]


def events_363():
    out = [at(ev('The long way (Ch14)', page([]), page(LONG_WAY, cond=V(2), trigger='autorun'), page([], cond=V(2, self='A')),
                 page([], cond=V(3))), 2, 0),
           at(ev(RAID_EV, page([]), page(RAID, cond=V(9), trigger='autorun'), page([], cond=V(9, self='A'))), 3, 0),
           at(ev('Refuge looks (Ch14)', page(LOOKS, trigger='parallel')), 4, 0),
           walk_on(PIP_RAID, 8, 25)]
    for n, (sheet, x, y, sx, sy, _) in COLUMN.items():
        if n == ZAINAB:
            e = ev(n, page([], through=True), page([], through=True, cond=V(3)),
                   page([N('Zainab', "Zainab Darzi, Bone Chronicler. Somebody write that down, because I already did.")], sheet, 'down', cond=V(4)),
                   page([], cond=V(5)))
        elif n == ANJA:
            e = ev(n, page([], through=True), page([], through=True, cond=V(3)),
                   page([say('ANJA', "Sigrun will want the readings I didn't sit on. All of them. Even the ones that make her look bad. Especially those.", ANJA)],
                        sheet, 'down', cond=V(4)),
                   page([], cond=V(5)))
        else:
            e = ev(n, page([], through=True), page([], through=True, cond=V(3)), page([], sheet, 'down', cond=V(4)), page([], cond=V(5)))
        out.append(at(e, x, y))
    for n in list(MEAL_CAST) + MEAL_EXTRA + list(RING_CAST) + list(CAST_AFTER) + ['Rowan (aftermath)', 'Bastian (stew pot)']:
        out.append(walk_on(n, 5 + len(out), 1))                                     # actors: cast into place, unseen otherwise
    return out


PIP_RELAY = [  # Gemini's Tunnel Relay board (OS_TUNNEL_RELAY is not written yet: the board is a preview)
    say('PIP', "Welcome to the Tunnel Relay! Three heats through the ladders and lifts against my board times.", PIP, 'happy'),
    say('PIP', "Tally of times Grandad 'couldn't hear' the Directorate this week: eleven. Want to see the relay board?", PIP, 'smug'),
    S('if pbConfirmMessage(_INTL("Check Pip\'s Tunnel Relay board?"))\n'
      '  pbMessage(_INTL("TUNNEL RELAY BOARD — Heat 1: 42s (Hard Stone) · Heat 2: 36s (Light Clay) · Heat 3: 31s (Glimmet \'Lampwick\', Lv 34, Toxic Debris!)."))\n'
      '  pbMessage(_INTL("\\\\pf[PIP,happy]Pip: She glows when she\'s happy. She\'s always happy. It\'s exhausting. Come back once the Directorate clears off and we\'ll run the full clock!"))\n'
      'end')]
MOTHER_LINE = ["Isenmar Mother: We came south off the Thaw with what we could carry. Bastian handed my youngest a mug of warm broth and never asked our kingdom."]


def setpages_363():
    return {
        PIP: [page(PIP_RELAY, 'PIP', 'down'),
              page([say('PIP', "Everyone the Accord and the sun-badge lot would rather didn't exist.", PIP),
                    N('Pip', "Grandad collects them. Like stamps.")], 'PIP', 'down', cond=V(2)),
              page(PIP_RELAY, 'PIP', 'down', cond=V(3)),
              page([], cond=V(9)),                                                   # counting the children out
              page(PIP_RELAY, 'PIP', 'down', cond=V(10))],
        MOTHER: [page(MOTHER_LINE, 'NPC 14', 'left'), page([], cond=V(9)), page(MOTHER_LINE, 'NPC 14', 'left', cond=V(10))],
        LARCH: [page(LARCH_IDLE, 'LARCH', 'right'),
                page(LARCH_MEET, 'LARCH', 'right', cond=V(2)),
                page(LARCH_IDLE, 'LARCH', 'right', cond=V(3)),
                page(BADGE_CASE, 'LARCH', 'right', cond=V(8)),
                page(LARCH_IDLE, 'LARCH', 'right', cond=V(9)),
                page([], cond=V(9, self='A')),                                  # out the back seam with Pip
                page(M5_OFFER, 'LARCH', 'right', cond=V(10))],
        QUENT: [page([], through=True)],                                             # an actor: the raid shows him
        SHAFT_EV: [page([], through=True),
                   page(SHAFT, 'THISTLE', 'up', cond=V(9), trigger='touch'),
                   page([say('THISTLE', "Go. Larch went down the Darkglass side with the director's dogs after her.", SHAFT_EV)],
                        'THISTLE', 'up', cond=V(9, self='A')),
                   page([], cond={'switch': 'CH14_RAID_DONE'})],
        OFF1: [page([], through=True)], OFF2: [page([], through=True)],
        AFTER_EV: [page([]), page(AFTERMATH, cond={'switch': 'CH14_RAID_DONE'}, trigger='autorun'),
                   page([], cond={'switch': 'CH14_RAID_DONE', 'self': 'A'})],
        'Darkglass Seam Passage (784)': [page(DARKGLASS, trigger='touch')],
        'Day-Two Refuge Cot': [page(COT_REST), page(DAY_TWO, cond=V(3)), page(COT_REST, cond=V(4))],
        'The Long Table': [page(["A long plank table laid with date-bread, salt-bowls and battered tin mugs of miners' stew."]),
                           page([IF('pfm?(:ch14_meal) ? true : false',
                                    ["A long plank table laid with date-bread, salt-bowls and battered tin mugs of miners' stew."],
                                    MEAL_AT_TABLE)], cond=V(4)),
                           page(["A long plank table laid with date-bread, salt-bowls and battered tin mugs of miners' stew."], cond=V(5))],
        LAMPROOM: [page([say('BASTIAN', "Eh?", LAMPROOM, 'deadpan')], 'BASTIAN', 'down'),
                   page(LAMPROOM_V4, 'BASTIAN', 'down', cond=V(4)),
                   page(LONG_CUT, 'BASTIAN', 'down', cond=V(5)),
                   page(RING_DAY, 'BASTIAN', 'down', cond=V(7)),
                   page(LONG_CUT, 'BASTIAN', 'down', cond=V(8)),
                   page([], cond=V(9)),                                              # up on the gallery, the raid
                   page(LONG_CUT, 'BASTIAN', 'down', cond=V(10))],
        HOLLOW_LEADER: [page(LEADER_TALK, 'ROWAN', 'left'), page([], cond={'switch': 'CH14_RAID_DONE'})],
        THISTLE_ALC: [page(THISTLE_TALK, 'THISTLE', 'down'), page([], cond=V(9)),
                      page(THISTLE_TALK, 'THISTLE', 'down', cond={'switch': 'CH14_RAID_DONE'})],
        CORVIN: [page(CORVIN_TALK, 'CORVIN', 'right')],
        WENLOW: [page(WENLOW_TALK, 'WENLOW', 'up')],
        'Salvaged Meridian Screens': [page(SCREENS)],
        WELLWOMAN: [page(BREAD_LINE, 'NPC 12', 'right'), page([], cond=V(9)), page(BREAD_LINE, 'NPC 12', 'right', cond=V(10))]}


# ============================================================================================ 370 / 373 Gym 13
ARENA_INTRO = [
    S('pfm_glow(24, 10, 46, 20, 24)'),                                              # light through crystal
    say('BASTIAN', "There you are. Nine minutes. I lost a bet with myself.", 'Warden Bastian Ore', 'happy'),
    say('BASTIAN', "Light through crystal. Pretty.", 'Warden Bastian Ore'),
    N('Bastian', "Darken it and the whole field turns, and then it's not pretty, it's mine."),
    say('BASTIAN', "Rock's patient. Rock'll wait for you to make a mistake for a thousand years.", 'Warden Bastian Ore', 'deadpan'),
    N('Bastian', "I'm only seventy-four, so I'll wait about ten minutes.")]
ARENA_WIN = [
    say('BASTIAN', "Flawless cut. Don't tell the cavern I said so. It sulks.", 'Warden Bastian Ore', 'happy'),
    S('Prismfall.award_badge(%s)' % GYM13),
    # the case's thirteen notes, one after another and then together
    S('13.times { |i| pbSEPlay("Anim/HealBell", 65, 60 + i * 5); pbWait(0.18) }\npfm_flash(255, 236, 200, 10, 60)'),
    "You received the GEODE BADGE!",                                               # award_badge plays the jingle
    S('pbReceiveItem(:TM76)'),
    say('BASTIAN', "Come down to my lamp-room after. Not now. After.", 'Warden Bastian Ore'),
    N('Bastian', "I want to wash my hands first. Old man's thing."),
    {'var': [STEP, 7]},
    S('pfm_fade_out(16)'), MV('Warden Bastian Ore', [{'opacity': 0}]), S('pfm_fade_in(16)')]
ARENA = [IF('pfm?(:ch14_g13_tried) ? true : false',
            [say('BASTIAN', "Rock's patient.", 'Warden Bastian Ore', 'deadpan')], ARENA_INTRO),
         S('pfm_set(:ch14_g13_tried)'),
         IF('Prismfall.gym_battle(%s, double: false) ? true : false' % GYM13, ARENA_WIN)]


def setpages_373():
    return {'Warden Bastian Ore': [page([]), page(ARENA, 'BASTIAN', 'down', cond=V(6)), page([], cond=V(7))]}


# Gym 13's five from routes.py (the script's roster); Gemini's positions, sight and hint lines; 360's gemcutter
RETRAIN = {360: [((48, 59), 'LADY', 'Opaline', 'Gemcutter Arabella', 'Gemcutter Opaline')],
           371: [((4, 12), 'HIKER', 'Dolph', 'Hiker Anselm', 'Hiker Dolph'),
                 ((26, 12), 'LADY', 'Jacinth', 'Ruin Maniac Njal', 'Gemcutter Jacinth')],
           372: [((25, 22), 'HIKER', 'Clem', 'Hiker Hallvard', 'Hiker Clem'),
                 ((4, 13), 'ENGINEER', 'Ness', 'Worker Ferro', 'Worker Ness'),
                 ((26, 13), 'RUINMANIAC', 'Petra', 'Worker Coyle', 'Ruin Maniac Petra')]}


def retrain(mid):
    """swap the PBS key (and the speaker in the intro / after lines) of a trainer event found by its position"""
    path = os.path.join(SL.HERE, 'specs', FILES[mid])
    lines = open(path, encoding='utf-8').read().split('\n')
    doc = yaml.safe_load('\n'.join(lines))
    n = 0
    for (x, y), tt, name, old, new in RETRAIN[mid]:
        e = next((e for e in doc['events'] if e.get('type') == 'trainer' and list(e.get('at')) == [x, y]), None)
        if e is None: raise SystemExit('story_ch14: no trainer at %r on map %d' % ((x, y), mid))
        want = [tt, name]
        if list(e['trainer'][:2]) == want: continue
        e['trainer'] = want; e['sprite'] = 'trainer_' + tt; e['story_trainer'] = TAG
        for k in ('intro', 'after'):
            if e.get(k): e[k] = e[k].replace(old, new)
        n += 1
    if n:
        k = next(i for i, l in enumerate(lines) if l.startswith('events:'))
        open(path, 'w', encoding='utf-8').write(SL._events_chunk(lines, k, doc['events'], True))
    return n


# ============================================================================================ Duneholt (200-214)
QUEUE = ['Water queue %d' % i for i in (1, 2, 3, 4)]
CARAVAN = [('Caravan-mother (leaving)', 'NPC 04'), ('Caravan woman (leaving)', 'NPC 22'), ('Drover (leaving)', 'NPC 03'),
           ('Drover 2 (leaving)', 'NPC 17')]
WAR_EDGE = [
    # Duneholt: the Terrace Bazaar half-shuttered; a queue at the water-sellers' stall longer than the bazaar
    S('pfm_fade_out(1)'), moveto('player', 2, 22, 'right'),
    cast({q: (s, 31 + i, 26, 4) for i, (q, s) in enumerate(zip(QUEUE, ['NPC 10', 'NPC 22', 'NPC 05', 'NPC 19']))}),
    cast({n: (s, 27 + i, 22, 6) for i, (n, s) in enumerate(CARAVAN)}),
    S('pfm_fade_in(20)'), S('pbSEPlay("Anim/Wind1", 50, 70)'),
    pan(6, 14, 4), {'wait': 30},
    MV(QUEUE[0], ['turn_up', 'wait 20', 'turn_left'], wait=False), MV(QUEUE[2], ['step_anime_on', 'wait 30', 'step_anime_off']),
    # the caravans leave by the east gate, one house at a time, roped nose to tail; the women of the caravan houses
    # walk at the front and don't look back at the palace
    MV(CARAVAN[0][0], ['through_on', {'speed': 3}] + ['right'] * 20 + [{'opacity': 0}], wait=False),
    MV(CARAVAN[1][0], ['through_on', {'speed': 3}, 'wait 8'] + ['right'] * 20 + [{'opacity': 0}], wait=False),
    MV(CARAVAN[2][0], ['through_on', {'speed': 3}, 'wait 16'] + ['right'] * 20 + [{'opacity': 0}], wait=False),
    MV(CARAVAN[3][0], ['through_on', {'speed': 3}, 'wait 24'] + ['right'] * 20 + [{'opacity': 0}], wait=False),
    pan(6, 6, 3), {'wait': 70}, S('pfm_pan_home(40)'),
    {'var': ['DUNEHOLT_WELL', 1]}, {'selfswitch': ['A', True]}]


def events_200():
    out = [at(ev('Duneholt at the War\'s Edge (Ch14)', page([]), page(WAR_EDGE, cond=V(10), trigger='autorun'),
                 page([], cond=V(10, self='A'))), 5, 0)]
    out += [walk_on(q, 6 + i, 0) for i, q in enumerate(QUEUE)]
    out += [walk_on(n, 10 + i, 0) for i, (n, _) in enumerate(CARAVAN)]
    return out


KASSAN, PAYMASTER, QM_I, QM_A = 'Prince-Elector Kassan (Ch14)', 'Meridian Paymaster (Ch14)', 'Isenmar Quartermaster (Ch14)', 'Ashkaar Quartermaster (Ch14)'
LEASE = [
    # the palace guards wave you through
    N('Palace Guard', "The Elector's always pleased to see a celebrity."),
    S('pfm_fade_out(10)'), moveto('player', 14, 9, 'up'), S('pfm_fade_in(16)'),
    # a long hall of painted tiles; Kassan on a low divan, beautifully dressed, delighted; a Meridian paymaster with a
    # strongbox; two quartermasters, Isenmar furs and Ashkaar black, as far apart as the room allows, not speaking
    pan(2, 3), {'wait': 24}, S('pfm_pan_home(24)'),
    say('KASSAN', "The ferry child! Sit, sit. Have a date. Have two.", KASSAN, 'happy'),
    N('Kassan', "I've been following your career. Everyone has."),
    N('Kassan', "It's the only thing on the screens that isn't the war."),
    say('KASSAN', "You'll have heard I've declared Ossaria neutral. Wise, everybody says.", KASSAN, 'smug'),
    N('Kassan', "Then you'll have heard I've done something cleverer. Look."),
    # he unrolls a scroll with three seals on it: a whale, a forge-hammer and a sunburst
    MV(KASSAN, ['step_anime_on', 'wait 16', 'step_anime_off']), S('pbSEPlay("GUI menu open", 70, 50)'),
    S('pfm_glow(40, 30, 0, 14, 20)'),
    say('KASSAN', "The Elector's Lease.", KASSAN, 'happy'),
    N('Kassan', "The western dunes, let to the Isenmar crown, the Ashkaar crown and the Meridian Fellowship at once."),
    N('Kassan', "Fifty years. Paid in advance."),
    N('Kassan', "All three of them signed it without reading the other two."),
    say('KASSAN', "The Bone Sands have buried every army that ever marched into them.", KASSAN, 'smug'),
    N('Kassan', "I only charge for the plot."),
    # the Isenmar quartermaster looks at the Ashkaar quartermaster for the first time; neither says anything
    S('pfm_face("%s", "%s")' % (QM_I, QM_A)), {'wait': 30}, S('pfm_face("%s", "%s")' % (QM_A, QM_I)), {'wait': 50},
    S('pfm_face("%s", :player)' % KASSAN),
    say('KASSAN', "The well? Sahar's well? Regrettable.", KASSAN),                  # lightly, to you only
    N('Kassan', "Meridian assures me the drill has found nothing but warm rock."),
    N('Kassan', "Warm rock is very good for the economy."),
    {'var': [STEP, 11]}, {'selfswitch': ['A', True]}]
KASSAN_IDLE = [say('KASSAN', "Warm rock is very good for the economy.", KASSAN, 'smug')]


def events_206():
    return [at(ev('The Elector\'s Lease (Ch14)', page([]), page(LEASE, cond=V(10), trigger='autorun'),
                  page([], cond=V(10, self='A'))), 5, 0),
            at(ev(KASSAN, page([], through=True), page(KASSAN_IDLE, 'KASSAN', 'down', cond=V(10)), page(KASSAN_IDLE, 'KASSAN', 'down', cond=V(11))), 14, 7),
            at(ev(PAYMASTER, page([], through=True), page([], 'trainer_MERIDIAN_ADMIN', 'right', cond=V(10))), 12, 10),
            at(ev(QM_I, page([], through=True), page([], 'trainer_ISENMAR_OFFICER', 'left', cond=V(10))), 22, 13),
            at(ev(QM_A, page([], through=True), page([], 'trainer_ASHKAAR_OFFICER', 'right', cond=V(10))), 6, 13)]


LETTER = [
    {'wait': 20}, S('pfm_emote("Gale Post Clerk", 3)'), S('pfm_face("Gale Post Clerk", :player)'),
    N('Gale Post Clerk', "\\PN? Letter for you."),
    S('pbSEPlay("GUI menu open", 60, 80)'), {'wait': 16},
    "\\c[3]My sledges are in the bazaar, under the green awnings. Food or harpoon-guns, I haven't decided what goes on them, and I want you to walk them through the steam-glass into Skaldfast, because nobody shoots the Unimprinted.",
    "\\c[3]The caravan-mothers lead us out at first light. Come if you're coming. — M.",
    {'selfswitch': ['A', True]}]


def events_201():
    return [at(ev('Mail-call: Marisol (Ch14)', page([]), page(LETTER, cond=V(11), trigger='autorun'),
                  page([], cond=V(11, self='A'))), 5, 0)]


SAHAR_HELLO = [
    {'wait': 10}, S('pfm_face("Sahar", :player)'),                                  # sleeves rolled, sand in her hair
    say('SAHAR', "Bastian sent you. He thinks I won't ask for help. He's right.", 'Sahar'),
    N('Sahar', "I'm not asking. I'm *telling you* where the stairs are."),
    {'selfswitch': ['A', True]}]


def events_209():
    return [at(ev('Sahar, sleeves rolled (Ch14)', page([]), page(SAHAR_HELLO, cond=V(11), trigger='autorun'),
                  page([], cond=V(11, self='A'))), 5, 0)]


WELLHEAD_CAST = {'Sahar (well-head)': ('SAHAR', 17, 17, 2), 'Pebble child (well-head)': ('NPC 05', 22, 18, 2),
                 'Crowd 1 (well-head)': ('NPC 04', 19, 17, 2), 'Crowd 2 (well-head)': ('NPC 20', 23, 17, 2),
                 'Crowd 3 (well-head)': ('NPC 22', 16, 16, 2), 'Crowd 4 (well-head)': ('NPC 10', 25, 16, 2),
                 'Crowd 5 (well-head)': ('NPC 18', 20, 16, 2)}
SAHAR_W = 'Sahar (well-head)'
WELLHEAD = [
    # the well-head, an hour later; Duneholt has come out to look down it
    S('pfm_fade_out(1)'), moveto('player', 21, 17, 'down'), cast(WELLHEAD_CAST), S('pfm_fade_in(30)'),
    {'wait': 20},
    # a child drops a pebble; everyone listens; a long way down: plink
    MV('Pebble child (well-head)', ['step_anime_on', 'wait 8', 'step_anime_off']), {'wait': 70},
    S('pbSEPlay("Mining ping", 40, 170)'), {'wait': 30},
    # the crowd makes a sound you'll remember
    S('pbSEPlay("Crowd gasp", 60, 100)'), {'wait': 14}, S('pbSEPlay("Crowd cheer", 70, 100)'),
    MV('Crowd 1 (well-head)', [{'jump': [0, 0]}], wait=False), MV('Crowd 4 (well-head)', [{'jump': [0, 0]}], wait=False),
    MV('Pebble child (well-head)', [{'jump': [0, 0]}, {'jump': [0, 0]}]), {'wait': 30},
    # Sahar sits down in the dust by the well and looks west, toward the Steamline's haze on the horizon
    MV(SAHAR_W, ['up', 'turn_left', 'wait 30']),
    say('SAHAR', "The King woke the red one and the blue one.", SAHAR_W, 'sad'),
    N('Sahar', "Somebody's going to bring the blue one here again, you know."),
    N('Sahar', "The sand remembers the sea. It doesn't want it back."),
    # getting up, dusting off
    MV(SAHAR_W, ['step_anime_on', 'wait 12', 'step_anime_off', 'down', 'turn_right']),
    say('SAHAR', "Right. That's enough feelings for one aquifer.", SAHAR_W),
    N('Sahar', "The collapse has opened the old fossil beds east of town. Stonesleep."),
    N('Sahar', "Bring me anything with teeth."),
    {'selfswitch': ['A', True]},
    S('pfm_fade_out(16)'), uncast(WELLHEAD_CAST), S('pfm_fade_in(16)')]
DRY_WELL = [IF('pbRgssExists?("Data/Map783.rxdata") ? true : false',
               [{'se': 'Door enter'}, S('pfm_fade_out(10)'), to(783, 20, 4, 'down'), S('pfm_fade_in(10)')],
               [S('pbSEPlay("Anim/Wind1", 60, 40)\npfm_glow(50, 20, 0, 10, 10)'),            # hot air comes up out of it
                N("Sahar's Foreman", "Ropes aren't rigged yet. Nobody goes down till the crew's ready.")])]
KEEPER_DRY = [N('Well-keeper', "Six hundred years, there was water at the bottom of that. Then Meridian put Drill Nine through the floor of it. Now there's something at the bottom that breathes.")]


def events_204():
    out = [at(ev('The Well-head (Ch14)', page([]), page(WELLHEAD, cond=V(12), trigger='autorun'),
                 page([], cond=V(12, self='A'))), 5, 0),
           at(ev('Down the Dry Well (Ch14)', page([]), page(DRY_WELL, cond=V(11)), page([], cond=V(12))), 21, 18)]
    out += [walk_on(n, 6 + i, 0) for i, n in enumerate(WELLHEAD_CAST)]
    return out


def pages_204(spec_events):
    g = next(e for e in spec_events if e.get('name') == 'Aquifer Well-Keeper')
    base = copy.deepcopy(g['pages'][0])
    for k in ('cond', 'story'): base.pop(k, None)
    gr = base.get('graphic') or {}
    return {'Aquifer Well-Keeper': [page(KEEPER_DRY, gr.get('sprite', ''), gr.get('dir', 'down'), cond=V(10)),
                                    dict(base, cond=V(12))]}


ZAINAB_930 = [N('Zainab', "There are dead in the steam-glass west of Duneholt. The glass is too hot for wheels."),
              N('Zainab', "You walk in the Glass. We don't care whose they were.")]


def events_930():
    return [at(ev('Zainab (carters\' fire)', page([], through=True), page(ZAINAB_930, 'NPC 23', 'down', cond=V(10))), 22, 12)]


# ============================================================================================ run
def spec_events(mid):
    for d in yaml.safe_load_all(open(os.path.join(SL.HERE, 'specs', FILES[mid]), encoding='utf-8')):
        if d and d.get('id') == mid: return d.get('events') or []


def main():
    print('map 770: %d events' % SL.patch(FILES[770], 770, events_770(), None, TAG))
    print('map 363: %d events' % SL.patch(FILES[363], 363, events_363(), None, TAG))
    print('map 200: %d events' % SL.patch(FILES[200], 200, events_200(), None, TAG))
    print('map 201: %d events' % SL.patch(FILES[201], 201, events_201(), None, TAG))
    print('map 204: %d events' % SL.patch(FILES[204], 204, events_204(), pages_204(spec_events(204)), TAG))
    print('map 206: %d events' % SL.patch(FILES[206], 206, events_206(), None, TAG))
    print('map 209: %d events' % SL.patch(FILES[209], 209, events_209(), None, TAG))
    print('map 930: %d events' % SL.patch(FILES[930], 930, events_930(), None, TAG))
    sets = {360: setpages_360(), 363: setpages_363(), 373: setpages_373(), 770: setpages_770()}
    for mid, table in sorted(sets.items()):
        names = [e.get('name') for e in spec_events(mid)]
        for name, pages in table.items():
            if name not in names: raise SystemExit('story_ch14: no event %r on map %d' % (name, mid))
            n = SL.set_pages(FILES[mid], mid, name, pages, TAG)
            print('map %d: %-36s %s' % (mid, name, 'changed' if n else 'as before'))
    for mid in sorted(RETRAIN):
        print('map %d: %d trainer(s) given the Ch14 roster' % (mid, retrain(mid)))


if __name__ == '__main__':
    main()
