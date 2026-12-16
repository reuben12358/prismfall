#!/usr/bin/env python3
"""story_ch4: Chapter 4 "Both Ways" (story/23_SCRIPT_CH4.md) on the built maps. A STORY LAYER (storylayer.py): events
are upserted by name, built events get their script pages with set_pages (they keep their place), and nothing else in
those specs changes. Most of these maps are Gemini's (wave10/11/13/15/16 crafts, act1_upper_interiors); 170 / 174 are
map builder 13's Tidelock Gym (layouts/tidelock.py).

CH4_STEP (V124, design/FLAGS.md), map by map:
  566 Spinners' Rise   the shepherd's second talk; the Ribbon-tier after the Fleece Cross is read (Ch4 only)
  577 Frostwick Pass   "Under the Arch" (a strip on the road under the Handfast Arch, once); the toll ledgers' second
                       page; Huscarl Hrodgar's lines (the trainer designer's event at (37, 16))
  570 Frostwick        arrival by the East Gate (pfm_cutscene(:CH4_FROSTWICK_GATE), once); the fishmonger's second
                       talk, the old woman's third
  571 / 573-575        the Gale Post desk (Juno's letter, Larch's note, KELP TEA BAG); the bard's Sleeping Whale
                       (pfm_cutscene(:CH4_SLEEPING_WHALE)); the weaver's line; the three clerks and the NULL plate
  578 / 562            the Lantern Birch's note; the Cold camp by the fallen giant
  561 Gullcry Cliffs   K2 in the gap at the road's north mouth (Kestrel stands in it; a strip across the only way
                       north), :ch4_kestrel_mourner, S111 CH4_K2_DONE                                0 -> 1
  160 Ebbmouth         arrival (pfm_cutscene(:CH4_EBBMOUTH_ARRIVAL); V108 = 1; the quest line)
                       "He Followed You Here" at the eel stall (strip, the eel-smoker, or Marisol)   1 -> 2
  167 the Mill Quay    "The Strike Vote" (pfm_cutscene(:CH4_STRIKE_VOTE))                             2 -> 3
  160 Ebbmouth         "The Night the Ebb Stopped" on entering at step 3 (the Bereaved double, Teo v0, the gate,
                       :ch4_teo, Kestrel; S112, V108 1 -> 2 -> 1); then the Reyes kitchen (164) or the Center 3 -> 4
  164 / 166            the kitchen scene by :ch4_teo (CELLAR KEY); the cellar's two pages (raid / rearguard)
  160 Ebbmouth         "The morning after" on the first entry at step 4 (three variants; BIG PEARL)    4 -> 5
  160 -> 170-174       the Tidelock opens at step 5; the gym guide; Marisol (three openers, Lucky, the badge,
                       the third note, TM03)                                                          5 -> 6
  160 Ebbmouth         "Pick One" on the quay when you come out of the gym
  161 the Center       "Larch's Tide Tables"                                                          6 -> 7
  161 / 160            the close: Hesper's letter, Kestrel's note or the nurse; the towpath gatekeeper; V102 = 5
Not here: Bersi's page after S112 (168 is the Trials' pf_trial_talk(:BERSI)), the Half-Tally board (Trials),
the Frostflat Causeway / Rehearsal (no story events). 167's towpath gate east is staged at 160's east edge, where
Gemini's 580 lands. 160's x = 59 is solid, so the layer opens the seam itself: the two gate tiles (58, 35..36) warp
to 580 (1, 44) from step 7, and 580's "To Ebbmouth" warps land at 160 (57, 36).

Run after the layouts that write these specs:
    python3 -I layouts/story_ch4.py && python3 -I build.py 160 161 164 166 167 170 174 561 562 566 570 571 577 578 --no-preview"""
import copy, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from story_early import P, N, S, IF, CH, MV, page, ev
import story_early as SE
import storylayer as SL
import yaml

TAG = 'ch4'
STEP = 'CH4_STEP'
OLD_STORY = '!(Prismfall::Reboot.act1? rescue false)'     # not the story reboot (S195, Core 053)
SE.NAMES.update({'MARISOL': 'Marisol', 'TEO': 'Teo', 'KESTREL': 'Kestrel', 'LARCH': 'Larch',
                 'WENLOW': 'Wenlow', 'TAMSIN': 'Tamsin', 'JUNO': 'Juno'})
FILES = {566: '566_spinners_rise.yaml', 577: '577_frostwick_pass.yaml', 570: '570_frostwick.yaml',
         571: '571_frostwick_interiors.yaml', 573: '571_frostwick_interiors.yaml', 574: '571_frostwick_interiors.yaml',
         575: '571_frostwick_interiors.yaml', 578: '578_rimewood_path.yaml', 562: '562_rimewood.yaml',
         561: '561_route6.yaml', 160: '160_ebbmouth.yaml', 161: '161_ebbmouth_interiors.yaml',
         164: '161_ebbmouth_interiors.yaml', 166: '166_reyes_cellar.yaml', 167: '167_ebbmouth_mill_quay.yaml',
         170: '170_tidelock_gym.yaml', 174: '174_tidelock_gym_174.yaml', 580: '580_the_reedholms.yaml'}
# 580's five "To Ebbmouth" warps (0, 42..46) pointed at 160 (58, 36), which is now a gate tile: land at (57, 36)
SEAM_580 = {'to': {'map': 160, 'x': 57, 'y': 36, 'dir': 'left'}}
SECURITY = 'trainer_SCIENTIST'          # Meridian Security, as story_ch5 dresses it (the Directorate comes in Ch6)
GRUNT_M, GRUNT_F = 'trainer_HOLLOW_GRUNT_M', 'trainer_HOLLOW_GRUNT_F'


def V(n, **kw): return dict({'var': [STEP, n]}, **kw)
def CHAP(n, **kw): return dict({'var': ['STORY_CHAPTER', n]}, **kw)
def at(e, x, y): e['at'] = [x, y]; return e
def show(sheet, d=2): return [{'graphic': [sheet, 0, d, 0]}, {'opacity': 255}]
def walk_on(name, x, y):
    """an actor with no look of its own: a scene's move route gives it one (the map's next load takes it away)"""
    return at(ev(name, page([], through=True)), x, y)
def gone(name, dur=16): return S('pfm_vanish("%s", %d)' % (name, dur))
def face(a, b): return S('pfm_face("%s", %s)' % (a, b if b.startswith(':') else '"%s"' % b))
def is_step(n): return '$game_variables[@@CH4_STEP] == %d' % n
def chose(key, val): return 'pf_chose?(:%s, :%s)' % (key, val)
def tone(r, g, b, gray=0, dur=20): return S('pfm_tone(%d, %d, %d, %d, %d)' % (r, g, b, gray, dur))
def quest(text):
    """the chapter's one quest line, rewritten (pfm_quest only logs a new id)"""
    return [S('$PokemonGlobal.pf_quests.delete(:ch4_eighteen_roads) rescue nil'),
            S('pfm_quest(:ch4_eighteen_roads, "Eighteen Roads", "%s")' % text.replace('"', '\\"'))]
def erase(*names):
    return S('[%s].each { |n| e = pfm_event(n); e.erase if e.is_a?(Game_Event) }' % ', '.join('"%s"' % n for n in names))
def touch_strip(base, cells, pages):
    """a trigger line across a path: one touch event per cell, each with these pages"""
    out = []
    for i, (x, y) in enumerate(cells):
        ps = []
        for p in pages:
            p = copy.deepcopy(p); p['trigger'] = 'touch'; p['through'] = True; ps.append(p)
        out.append(at(ev('%s %d' % (base, i + 1), *ps), x, y))
    return out
# NOTE: an IF's script must return true / false. Essentials stores the result and runs `else` only when it is exactly
# false, so a nil (pfm_get on an unset flag) skips BOTH branches. Use pfm?(:flag), never a bare pfm_get(:flag).
def step_back(line):
    return [line, MV('player', ['dir_fix_on', 'backward', 'dir_fix_off'])]


# ===================================================================================================== 566 Spinners' Rise
SHEPHERD_BUILT = ["Shepherd: The hamlet sleeps anyone the fell catches out. Third cottage, door's never locked. Mind the dog. The dog is a Lillipup and it is in charge."]
SHEPHERD_CH4 = [N('Shepherd', "A tall trainer in a red scarf came tearing up the drove road yesterday, muttering about badge counts."),
                N('Shepherd', "Didn't even pause for the Cross—just waved at the Wooloo and kept sprinting."),
                N('Shepherd', "Everybody stops at the Cross. Even the Wooloo stop at the Cross.")]
FLEECE_BUILT = ["THE FLEECE CROSS. A market cross from the old wool fairs, hung with yarn tied by every spinner who ever sold here.",
                "The newest ribbon is dyed with all three of the Ford's colours. It is still wet."]
RIBBON_BUILT = ["Ribbon-tier: Tie one for the road. The cross remembers who passed. The tax-man does too, but the cross is kinder."]
RIBBON_CH4 = [N('Ribbon-tier', "Two Directorate couriers rode through at dusk, lanterns hooded."),
              N('Ribbon-tier', "They didn't stop to tie a ribbon at the cross."),
              N('Ribbon-tier', "Only left boot-tracks stamped deep with steel-shod heels."),
              N('Ribbon-tier', "Folks in that much hurry are carrying something they don't want named.")]


def setpages_566():
    return {
        'Shepherd': [page(SHEPHERD_BUILT + [{'selfswitch': ['A', True]}], 'NPC 20', 'down'),
                     page(SHEPHERD_CH4, 'NPC 20', 'down', cond=CHAP(4, self='A')),
                     page(SHEPHERD_BUILT, 'NPC 20', 'down', cond=CHAP(5, self='A'))],
        'The Fleece Cross': [page(FLEECE_BUILT + [S('pfm_set(:ch4_fleece_cross)')])],
        'Ribbon-tier': [page(RIBBON_BUILT, 'NPC 27', 'down'),
                        page([IF('pfm?(:ch4_fleece_cross)', RIBBON_CH4, RIBBON_BUILT)], 'NPC 27', 'down', cond=CHAP(4)),
                        page(RIBBON_BUILT, 'NPC 27', 'down', cond=CHAP(5))]}


# ===================================================================================================== 577 Frostwick Pass
ARCH = [
    S('pfm_set(:ch4_under_arch)'),
    tone(-6, -4, 10, 10, 30), {'wait': 24},                                       # the wind drops
    {'raw': [203, [8, 2, 3]]}, {'wait': 20},                                      # up at the arch: whale-jaw / briar
    S('pbSEPlay("Ring Glass Harmonic", 45, 150)\npfm_glow(255, 220, 120, 12, 16)'),   # the brass sunburst, very shiny
    {'wait': 16}, S('pfm_pan_home(20)'),
    "You walk under it. For a step you are in neither kingdom.",
    # the PC's hand goes to their chest. It doesn't hurt. It's just there.
    MV('player', ['turn_down', 'wait 8']), S('pbSEPlay("Heartbeat Sub-Pulse", 55, 100)\npfm_flash(255, 255, 255, 6, 40)'),
    {'wait': 30}, tone(0, 0, 0, 0, 30)]
LEDGER_BUILT = ["Two ledgers on the empty toll hut's counter, one per kingdom. They disagree about everything, including the date."]
LEDGER_CH4 = ["The Elowen ledger has a new entry, two days old: \"Two Directorate couriers. Sealed crate. Priority transit.\"",
              "The Isenmar ledger, same day: \"Nobody.\""]


def events_577():
    return touch_strip('Under the Arch', [(8, 37), (8, 38), (8, 39)],
                       [page([], cond=None), page([IF('!pfm_get(:ch4_under_arch)', ARCH)], cond=CHAP(4))])


def setpages_577():
    return {'Toll hut ledgers': [page(LEDGER_BUILT + [{'selfswitch': ['A', True]}]),
                                 page(LEDGER_CH4, cond=CHAP(4, self='A'))]}


HRODGAR = {'intro': "I keep the arch. The Elowen forester keeps the other half. We've never agreed which half is which.",
           'after': "Pass. You've a thaw in you. Isenmar respects a thaw. It doesn't trust one."}


# ===================================================================================================== 570 Frostwick
GATE_TEXT = [
    {'raw': [203, [4, 8, 4]]}, {'wait': 30}, {'raw': [203, [6, 8, 4]]},          # the six ice-glazed trees, the square
    N('Huscarl at the gate', "Wipe your boots. Declare any honey."),
    N('Forester at the gate', "He means welcome. We both mean welcome."),
    N('Forester at the gate', "We just say it in two languages and neither of them is \"welcome\".")]
FISH_BUILT = ["Lagoon char, smoked eel, a Spheal-fat candle if your nights are long.",
              "The Elowen lot haggle in poetry. I haggle in fish. We both go home happy."]
FISH_CH4 = [N('Fishmonger', "A sharp-eyed girl with a field notebook bought two smoked eels and asked about frost-shrine tremors."),
            N('Fishmonger', "I told her, in Frostwick? The ice groans every Thawfeast, love."),
            N('Fishmonger', "She wrote three pages about it without blinking, then bought a third eel for the road.")]
OLD_1 = ["Lights in the Glade after dark. Flying squirrels, my gran said. Shocking little things."]
OLD_2 = ["The Glade? Up the Rimewood path, if you can get past the sapling. Nobody can. That's why it's still got squirrels."]
OLD_CH4 = [N('Old Woman', "A pair of snow-runners warmed their boots by my brazier two nights back."),
           N('Old Woman', "One carried an old brass compass that spun like crazy near the north ridge."),
           N('Old Woman', "Before they left, they stacked my whole firewood pile waist-high."),
           N('Old Woman', "Didn't ask a coin for it. Just said the winter's turning early."),
           N('Old Woman', "Mila's scouts, the harbour folk reckon."),
           N('Old Woman', "Whoever they are, they keep warmer fires than the tax-men.")]


def events_570():
    return touch_strip('Frostwick East Gate', [(58, y) for y in range(22, 27)],
                       [page([], cond=None),
                        page([IF('!pfm_get(:ch4_frostwick_gate)', [S('pfm_set(:ch4_frostwick_gate)'),
                                                                   IF('pfm_cutscene(:CH4_FROSTWICK_GATE)', [], GATE_TEXT)])],
                             cond=CHAP(4))])


def setpages_570():
    return {'Fishmonger': [page(FISH_BUILT + [{'selfswitch': ['A', True]}], 'NPC 20', 'down'),
                           page(FISH_CH4, 'NPC 20', 'down', cond=CHAP(4, self='A')),
                           page(FISH_BUILT, 'NPC 20', 'down', cond=CHAP(5, self='A'))],
            'Old woman by the brazier': [page(OLD_1 + [{'selfswitch': ['A', True]}], 'NPC 28', 'down'),
                                         page(OLD_2 + [{'selfswitch': ['B', True]}], 'NPC 28', 'down', cond={'self': 'A'}),
                                         page(OLD_2, 'NPC 28', 'down', cond={'self': 'B'}),
                                         page(OLD_CH4, 'NPC 28', 'down', cond=CHAP(4, self='B')),
                                         page(OLD_2, 'NPC 28', 'down', cond=CHAP(5, self='B'))]}


# ===================================================================================================== 571 / 573 / 574 / 575
JUNO_LETTER = [
    "GALE POST DESK: Two letters are waiting.",
    S('pbSEPlay("GUI trainer card open", 80, 110)'),                              # green ink, a pressed blossom inside
    "\"Dear \\PN,\nForty eggs, forty caterpillars. One is a Spewpa already and very rude.\"",
    "\"Uncle Rowan cried. He says he didn't. He did.\"",
    "\"I told him about the Pageant, and what the man in the mask said about Verdance. He went quiet and said, 'Did he, now.'\"",
    "\"Then he went out to water Aunt Elin and he was out there until dark. I've never seen him angry before. I think he's angry with the man.\"",
    "\"He's off on Warden business next week, so I'm minding the Heartgarden by myself, which means I'm minding a tree.\"",
    "\"Write back! The Gale Post knows where I am. Everyone knows where I am. I'm the one wearing a tree.\n— Juno\"",
    "\"P.S. Don't let Kestrel be rude to you.\nP.P.S. Is he being rude to you?\"",
    S('pbSEPlay("GUI trainer card open", 70, 90)'),                               # brown paper that smells of the sea
    "\"You're in Isenmar. Wear a hat. Lecture Three is postponed on account of weather. — I.L.\"",
    S('pfm_item(:KELPTEABAG, 1, "Kelp Tea Bag")'),
    "\"Three. You have a set.\""]
BARD = ["Bard: A song for the stranger?",
        "Bard: It's the only one I know all the way through. Everybody in Isenmar does.",
        S('pbBGMFade(0.8)\npbSEPlay("Ring Glass Harmonic", 50, 68)'), {'wait': 20},
        "Bard: ♪ Sleep, old whale, under the ice. We salted the sea, and we've paid the price. ♪",
        "Bard: ♪ Keep your eyes shut and your great heart slow, for the day you wake, all the ice will go. ♪",
        "Bard: My gran said the frozen sea's a blanket, and there's something asleep under it.",
        "Bard: When the whale wakes, the sea remembers it's a sea.",
        "Bard: The southerners think it's a lullaby.",
        "Bard: It's a warning. We just sing it gently."]
WEAVER_BUILT = ["Briarwick silk drifts west on the wind and freezes in the Rimewood. We spin it again here.",
                "Rime-silk never thaws. Never. We've tried. The kettle tried hardest."]
WEAVER_CH4 = [N('Weaver', "Briarwick silk drifts west on the wind and freezes in the Rimewood. We've been weaving Tamsin Loom's wood for a hundred years and she's never once sent a bill. Don't tell her.")]
CLERKS = [
    MV('Elowen clerk', ['turn_down'], wait=False), MV('Isenmar clerk', ['turn_down']),
    N('Elowen Clerk', "Name and town, please."),
    N('Isenmar Clerk', "Name and hall."),
    N('Directorate Clerk', "Name and trainer ID. Press your League pass to the stamp, please."),
    S('pbSEPlay("Ring Glass Harmonic", 70, 140)'), {'wait': 40},                  # chime. Then nothing. The plate stays dark.
    N('Directorate Clerk', "\\pfe[dots]..."),
    N('Directorate Clerk', "I'll mark it \"Festival transit\"."),
    MV('Elowen clerk', ['turn_right']),
    N('Elowen Clerk', "There's no box for \"Festival transit\"."),
    MV('Isenmar clerk', ['turn_left']),
    N('Isenmar Clerk', "There's no box for anything. Stamp it and let them through."),
    MV('Elowen clerk', ['turn_down'], wait=False), MV('Isenmar clerk', ['turn_down']),
    S('pbSEPlay("Anim/Blow1", 80, 90)'), MV('Elowen clerk', [{'jump': [0, 0]}]), {'wait': 8},     # stamp
    S('pbSEPlay("Anim/Blow1", 80, 80)'), MV('Isenmar clerk', [{'jump': [0, 0]}]), {'wait': 14},   # stamp
    S('pbSEPlay("Anim/Blow4", 90, 70)\npfm_shake(2, 14, 6)'), MV('self', [{'jump': [0, 0]}]), {'wait': 10},  # the sunburst
    "Your travel paper now has three seals on it. The Directorate's brass crest covers half of each of the others."]
CLERK_BUILT = ["*THUMP* Directorate crest. Over both of theirs. Standard Festival procedure now.", "Whose procedure? The procedure's. Next."]


def events_571():
    return [at(ev('Gale Post desk',
                  page(["Gale Post clerk: Nothing waiting for you today."], 'NPC 16', 'down'),
                  page(JUNO_LETTER + [{'selfswitch': ['A', True]}], 'NPC 16', 'down', cond=CHAP(4)),
                  page(["Gale Post clerk: Nothing waiting for you today."], 'NPC 16', 'down', cond=CHAP(4, self='A'))), 17, 9)]   # beside the writing desk in Gemini's Center (571 v2)


def events_573():
    return [at(ev('Bard', page([IF('pfm_cutscene(:CH4_SLEEPING_WHALE)', [], BARD), {'selfswitch': ['A', True]}], 'NPC 10', 'left'),
                  page(BARD[-2:], 'NPC 10', 'left', cond={'self': 'A'})), 18, 8)]


def setpages_574():
    return {'Weaver': [page(WEAVER_BUILT + [{'selfswitch': ['A', True]}], 'NPC 14', 'down'),
                       page(WEAVER_CH4, 'NPC 14', 'down', cond={'self': 'A'})]}


def setpages_575():
    return {'Meridian clerk': [page(CLERKS + [{'selfswitch': ['A', True]}], 'NPC 16', 'down'),
                               page(CLERK_BUILT, 'NPC 16', 'down', cond={'self': 'A'})]}


# ===================================================================================================== 578 / 562
BIRCH_BUILT = ["THE LANTERN BIRCH. Trappers hang a light here for whoever is late. Tonight it is out.",
               IF('PBDayNight.isNight? && !pfm?(:lantern_birch)',
                  ["You relight the lantern. Somewhere down the path, someone laughs with relief.",
                   S('pbReceiveItem(:NEVERMELTICE)'), S('pfm_set(:lantern_birch)')])]
BIRCH_NOTE = ["Trapper's note: \"For whoever's late. — the trappers.\"",
              "Somebody has added under it in a sharp hand: \"Not late. Ahead.\"",
              "Then, in a third hand, very neat: \"Mind the boy in the coat. He walks like he's angry at the snow.\""]
COLD_CAMP = ["A camp, two nights cold. Three sleeping hollows in the snow, close together. Strips of waxed Directorate survey tape curl in the dead fire.",
             "Beside the ash, half a carved bark mask with the same sad face as the masks in Briarwick. Someone stopped carving it halfway.",
             "Over the three sets of footprints going north, a fourth set, newer, bigger strides. Boots. In a hurry."]


def setpages_578():
    return {'The Lantern Birch': [page([IF('pfm?(:lantern_birch)', BIRCH_NOTE, BIRCH_BUILT)])]}


def events_562():
    # on the stacked firewood by the fallen giant (a solid tile, so USE from beside it works)
    return [at(ev('Cold camp', page(COLD_CAMP)), 26, 25)]


# ===================================================================================================== 561 Gullcry Cliffs: K2
K2_INTRO = [
    S('pfm_set(:ch4_k2_tried)'),
    MV('player', ['turn_up']),
    S('pbSEPlay("Cries/WINGULL", 60, 110)'), {'wait': 20}, S('pbSEPlay("Cries/WINGULL", 50, 95)'), {'wait': 30},  # gulls wheel below
    P('KESTREL', 'neutral', "Don't. Whatever you're about to say. Don't.", '', 'Kestrel K2'),
    N('Kestrel', "Three of them. Grey cloaks."),
    N('Kestrel', "Over the pass two days ago, into that town last night."),
    N('Kestrel', "I've been one day behind them since Saltmere."),
    P('KESTREL', 'angry', "And now there's you. Standing in my one gap. Breathing loudly.", '', 'Kestrel K2'),
    CH(["I'm going to Ebbmouth too.", "Who are they?", "..."], [
        [P('KESTREL', 'deadpan', "Of course you are. Everyone's going to Ebbmouth.", '', 'Kestrel K2'),
         N('Kestrel', "It's very popular, for a town that smells of eel.")],
        [P('KESTREL', 'deadpan', "Hollow. The ones who cut the ropes in Saltmere.", '', 'Kestrel K2'),
         N('Kestrel', "One of them talks to the Mourner."),
         N('Kestrel', "I'm going to find out what he says back.")],
        [P('KESTREL', 'deadpan', "Gran does that. I told you. The staring.", '', 'Kestrel K2')]], cancel=3),
    # he turns round and lowers the spyglass; at his hip one of his Poké Balls is humming, steel on steel
    MV('Kestrel K2', ['turn_down', 'wait 10']), S('pbSEPlay("Anim/Sword1", 45, 60)'), {'wait': 24},
    P('KESTREL', 'neutral', "Gran gave me something before I left. She came down the lighthouse stairs at four in the morning, put it in my hands and went back up. Didn't say a word.", '', 'Kestrel K2'),
    N('Kestrel', "Then she shouted down the stairs:"),
    N('Kestrel', "\"It was your mother's blade's child. Don't you dare lose it.\""),
    N('Kestrel', "Honedge. Most she's said to me in a year."),
    N('Kestrel', "I named it Morwen. Gran hasn't spoken to me since."),
    P('KESTREL', 'angry', "Move. Or don't, and I'll move you.", '', 'Kestrel K2')]
K2_RETRY = [MV('player', ['turn_up']), MV('Kestrel K2', ['turn_down']),
            P('KESTREL', 'angry', "Back again. Good. I needed the practice of beating you.", '', 'Kestrel K2')]
K2_WIN = [
    P('KESTREL', 'angry', "...", '', 'Kestrel K2'),
    N('Kestrel', "Morwen held. It HELD."),
    N('Kestrel', "It's the rest of them that — tch."),
    # he recalls Honedge and holds the Ball against his chest a moment too long; two fingers tap his sternum, twice
    S('pbSEPlay("Battle recall", 70, 100)'), {'wait': 50},
    S('2.times { pbSEPlay("Battle damage weak", 35, 150); pbWait(0.3) }'), {'wait': 16},
    P('KESTREL', 'neutral', "You were in the Lantern. You heard him.", '', 'Kestrel K2'),
    N('Kestrel', "Under the doubling."),
    CH(["Do you think the Mourner is your mother?", "He sounds just like her, doesn't he.", "..."], [
        [S('pf_choose(:ch4_kestrel_mourner, :kind)'),
         P('KESTREL', 'sad', "Don't.", '', 'Kestrel K2'),
         N('Kestrel', "...Don't ask it like that."),
         N('Kestrel', "Like it's a thing you can just ask."),
         N('Kestrel', "She died in Gravenmoor six years ago. They sent Gran a box."),
         N('Kestrel', "There was a veil in it and a form."),
         N('Kestrel', "The form said \"personal effects\"."),
         N('Kestrel', "So I don't think anything. I'm just going to look at his face."),
         N('Kestrel', "...Thanks for asking it quiet. I suppose.")],
        [S('pf_choose(:ch4_kestrel_mourner, :blunt)'),
         P('KESTREL', 'angry', "You never heard her.", '', 'Kestrel K2'),
         N('Kestrel', "You don't get to say what she sounds like."),
         # he shoves past, shoulder to shoulder, hard enough to rock you
         MV('Kestrel K2', ['through_on', {'speed': 5}, 'down'], wait=False),
         S('pbSEPlay("Player bump", 90, 90)\npfm_shake(3, 14, 6)'),
         MV('player', ['dir_fix_on', 'right', 'dir_fix_off']), MV('Kestrel K2', ['down', 'turn_up']),
         N('Kestrel', "Stay out of Ebbmouth, ferry kid.")],
        [S('pf_choose(:ch4_kestrel_mourner, :silent)'),
         P('KESTREL', 'sad', "...She'd never wear a mask. She hated masks.", '', 'Kestrel K2'),
         N('Kestrel', "Gravenmoor's all veils. Everybody in mourning all the time."),
         N('Kestrel', "She said a face is the only honest thing a Warden owns."),
         N('Kestrel', "So it isn't her. It can't be."),
         N('Kestrel', "I just need to see that it isn't.")]], cancel=3),
    # north toward Ebbmouth, fast, coat flapping
    MV('Kestrel K2', ['through_on', {'speed': 5}, 'up', 'up', 'up', {'opacity': 0}]),
    {'switch': ['CH4_K2_DONE', True]}, {'var': ['KESTREL_STAGE', 1]}, {'var': [STEP, 1]}]
K2 = [IF('pfm?(:ch4_k2_tried)', K2_RETRY, K2_INTRO),
      IF('Prismfall.rival_battle(:RIVAL_KESTREL, "Kestrel", 2)', K2_WIN)]


def events_561():
    # The built K2 stood at (11, 7), which the road passes on either side. The gap is the road's north mouth
    # (x 10-13, y 0: rock both sides); Kestrel stands in it and a strip across y 1 is the only way to reach it.
    return [at(ev('Kestrel K2', page([]), page([], 'KESTREL', 'up', cond=CHAP(4)),
                  page([], cond={'switch': 'CH4_K2_DONE'})), 12, 0)] + \
        touch_strip('Gullcry gap', [(x, 1) for x in range(10, 14)],
                    [page([]), page(K2, cond=CHAP(4)), page([], cond={'switch': 'CH4_K2_DONE'})])


# ===================================================================================================== 160 Ebbmouth: by day
ARRIVAL_TEXT = [   # pfm_cutscene's fallback: the same beat on the map itself
    tone(-12, -10, 2, 34, 0), {'raw': [203, [6, 10, 4]]}, {'raw': [203, [2, 8, 4]]}, {'wait': 20},   # down to the mills
    S('pbBGMFade(0.3)\npbBGSFade(0.3)\npbSEPlay("Ring Glass Harmonic", 60, 82)'), tone(-20, -14, 12, 40, 20),
    {'wait': 90},                                                               # every wheel frozen; nobody moves
    S('pbSEPlay("Anim/Water5", 85, 94)\npfm_shake(4, 16, 8)'), tone(-6, -4, 4, 8, 20), {'wait': 20},
    N('Dockworker', "Forty seconds. That's the longest this week."),
    N('Dockworker', "Welcome to Ebbmouth. The river runs both ways."),
    N('Dockworker', "Lately it can't decide."),
    S('pfm_pan_home(30)'), tone(0, 0, 0, 0, 20)]
ARRIVAL = [IF('pfm_cutscene(:CH4_EBBMOUTH_ARRIVAL)', [], ARRIVAL_TEXT), {'var': ['EBB_STATE', 1]}] + \
    quest("Earn the third badge at the Tidelock Gym. (The gym is on the river, east.)") + [{'selfswitch': ['A', True]}]

EEL = [
    MV('player', ['turn_up']),
    # the smoked-eel stall; behind it, wedged between two barrels with a spyglass, a black coat
    MV('Kestrel (eel stall)', ['turn_left', 'wait 12', 'turn_right', 'wait 12', 'turn_down']),
    N('Eel-smoker', "Smoked eel! Smoked char!"),
    N('Eel-smoker', "Smoked anything you hold still long enough!"),
    # a woman down the quay in rolled sleeves, oilskin over one shoulder, a union pin; she looks at the barrels and grins
    MV('Marisol (eel stall)', show('MARISOL', 4) + ['through_on', 'left', 'left', 'left', 'turn_up', 'wait 16', 'turn_left']),
    P('MARISOL', 'smug', "That your friend, kid?", '', 'Marisol (eel stall)'),
    N('Marisol', "The one who's been hiding behind my eel stall since noon?"),
    # Kestrel stands up too fast and hits his head on the awning
    MV('Kestrel (eel stall)', [{'jump': [0, 0]}], wait=False), S('pbSEPlay("Player bump", 90, 110)\npfm_shake(2, 18, 4)'),
    P('KESTREL', 'shocked', "I was conducting SURVEILLANCE!", 'exclaim', 'Kestrel (eel stall)'),
    N('Marisol', "You bought four eels."),
    P('KESTREL', 'blush', "...They're good eels.", '', 'Kestrel (eel stall)'),
    P('MARISOL', 'smug', "Tides take it, he's adorable. Does he bite?", '', 'Marisol (eel stall)'),
    CH(["Yes.", "Only Juno.", "..."], [
        [P('KESTREL', 'angry', "I do NOT—", '', 'Kestrel (eel stall)')],
        [P('KESTREL', 'panic', "That was ONE TIME and she was HUGGING me!", 'sweat', 'Kestrel (eel stall)')],
        [P('MARISOL', 'smug', "Silent type. And a biter.", '', 'Marisol (eel stall)'),
         N('Marisol', "I've hired worse. I've hired worse this week.")]], cancel=3),
    P('KESTREL', 'angry', "Stay out of my way. Both of you. I work alone.", '', 'Kestrel (eel stall)'),
    # he stalks off along the quay; comes back, buys a fifth eel without looking at anyone, stalks off again
    MV('Kestrel (eel stall)', ['through_on', {'speed': 4}, 'right', 'right', 'up', 'right', 'right', {'opacity': 0}]),
    {'wait': 30},
    MV('Kestrel (eel stall)', [{'opacity': 255}, 'left', 'left', 'down', 'left', 'turn_left']),
    S('pbSEPlay("Mart buy item", 80, 100)'), {'wait': 10},
    MV('Kestrel (eel stall)', ['right', 'up', 'right', 'right', 'right', {'opacity': 0}]),
    MV('Marisol (eel stall)', ['turn_left']),
    P('MARISOL', 'smug', "Marisol Reyes. I keep the Tidelock, and the Guild keeps me.", '', 'Marisol (eel stall)'),
    N('Marisol', "You'll want a badge."),
    P('MARISOL', 'neutral', "Not today. Today the Guild votes on whether we strike, and the Warden's got to be on the quay when it does.", '', 'Marisol (eel stall)'),
    N('Marisol', "That's the job here. They elected me. They can un-elect me."),
    N('Marisol', "Mill Quay, up the towpath, at the bell."),
    N('Marisol', "Come and see what a Warden's for in Ebbmouth."),
    N('Marisol', "Then come and lose to me tomorrow."),
    MV('Marisol (eel stall)', ['through_on', 'right', 'right', 'up', 'up', 'up', {'opacity': 0}]),   # north up the towpath
    {'var': [STEP, 2]}]
EEL_GUARDED = [IF(is_step(1), EEL)]
EEL_BUILT = ["Smoked eel! Smoked char! Smoked anything you hold still long enough!",
             "The Warden buys two every night after a gym fight. Win or lose. Mostly win."]
EEL_AFTER = [N('Eel-smoker', "I keep a ledger. \"THE BOY: four eels, daily.\" It's day one and I've had to start a second page.")]
PELLA_1 = [N('Harbour Kid', "I race my wooden boat down the mill-race!"),
           N('Harbour Kid', "When the tide slows down, my boat stops too. Then everybody ties!")]
PELLA_2 = [N('Harbour Kid', "My da says never wade out when the channel goes glass-flat."), N('Harbour Kid', "It goes glass-flat twice a week now!"),
           N('Harbour Kid', "What's the point of a rule if the water never moves?")]
PELLA_AFTER = [N('Pella', "I'm not allowed on the water any more."),
               N('Pella', "Not even when it's stopped. ESPECIALLY not when it's stopped.")]
LOCK_SHUT = [N('Lock-keeper', "Tidelock's latched while the quay settles its toll row."),
             N('Lock-keeper', "Warden Marisol's down on the Mill Quay, up the towpath north."),
             N('Lock-keeper', "She's the Guild's Warden, see. Elected."),
             N('Lock-keeper', "When the Guild calls, she goes, and the gym waits."),
             N('Lock-keeper', "You can go and watch. Everybody watches.")]
LOCK_OPEN = [N('Lock-keeper', "Tidelock's open. Vote went seven halls to six: no strike, for now."),
             N('Lock-keeper', "The Warden didn't vote. She says a Warden doesn't."),
             N('Lock-keeper', "She went to the gym at five and she hasn't come out.")]
ORGANISER_BUILT = ["Guild organiser: Pier-toll council's at the bell. Marisol swears she's neutral—Marisol has never been neutral in her life."]
ORGANISER_2 = [N('Guild Organiser', "And the Thane's raising a war-levy on the catch. \"Just in case.\""),
               N('Guild Organiser', "In case of what? He won't say. Everyone knows.")]


def setpages_160_day():
    return {
        'Eel-smoker': [page(EEL_BUILT, 'NPC 20', 'down'),
                       page(EEL_GUARDED, 'NPC 20', 'down', cond=V(1)),
                       page(EEL_AFTER, 'NPC 20', 'down', cond=V(2)),
                       page([], cond=V(3)),                                      # the night: the stall is shut
                       page(EEL_AFTER, 'NPC 20', 'down', cond=V(4))],
        'Child with a toy boat': [page(PELLA_1 + [{'selfswitch': ['A', True]}], 'NPC 07', 'down', move='random'),
                                  page(PELLA_2, 'NPC 07', 'down', cond={'self': 'A'}, move='random'),
                                  page([], cond=V(3)),                            # she's on the water tonight
                                  page(PELLA_AFTER, 'NPC 07', 'down', cond={'switch': 'CH4_TEO_MET'}, move='random')],
        'Lock-keeper': [page(LOCK_SHUT, 'NPC 25', 'down'), page([], cond=V(3)),
                        page(LOCK_SHUT, 'NPC 25', 'down', cond=V(4)), page(LOCK_OPEN, 'NPC 25', 'down', cond=V(5))],
        'Guild organiser': [page(ORGANISER_BUILT + [{'selfswitch': ['A', True]}], 'NPC 27', 'down'),
                            page(ORGANISER_2, 'NPC 27', 'down', cond={'self': 'A'}),
                            page([], cond=V(3)),
                            page(ORGANISER_2, 'NPC 27', 'down', cond=V(4, self='A'))]}


def events_160_day():
    return [
        at(ev('Ebbmouth arrival', page([]), page(ARRIVAL, cond=V(1), trigger='autorun'), page([], cond=V(1, self='A'))), 1, 1),
        # behind the stall, between the barrels, with a spyglass
        at(ev('Kestrel (eel stall)', page([], through=True), page([], 'KESTREL', 'down', cond=V(1), through=True),
              page([], cond=V(2), through=True)), 13, 28),
        # coming down the quay; talking to her starts the scene too
        at(ev('Marisol (eel stall)', page([], through=True), page(EEL_GUARDED, 'MARISOL', 'left', cond=V(1)),
              page([], cond=V(2), through=True)), 18, 30),
    ] + touch_strip('Eel stall', [(12, 30), (13, 30), (14, 30)], [page([]), page(EEL_GUARDED, cond=V(1)), page([], cond=V(2))]) + [
        at(ev('Teamster', page([N('Teamster', "Ashkaar rider burned a sled-caravan on the dune road west of Duneholt."),
                                N('Teamster', "Isenmar sleds, Isenmar furs, Isenmar men."),
                                N('Teamster', "Ossaria says it's none of their business. It happened on their sand.")], 'NPC 21', 'left'),
              page([], cond=V(3)), page([N('Teamster', "Ossaria says it's none of their business. It happened on their sand.")], 'NPC 21', 'left', cond=V(4))), 50, 38),
        at(ev('Meridian recruiter', page([N('Directorate Clerk', "Festival-grid heating vouchers! Sign up for Lumen's winter quota!"),
                                          N('Directorate Clerk', "Steady warmth all winter, straight from the Spire turbines!")], 'NPC 12', 'down'),
              page([], cond=V(3)), page([N('Directorate Clerk', "Festival-grid heating vouchers! Sign up for Lumen's winter quota!")], 'NPC 12', 'down', cond=V(4))), 25, 41),
        at(ev('Heat poster', page(["POSTER: \"WINTER WARMTH FOR ISENMAR — Ecological Directorate.\" The print shows gleaming Festival turbines lighting a frozen harbour.",
                                   "Somebody has written under it: \"THEIRS.\""])), 26, 38),
        at(ev('Fishwife', page([N('Fishwife', "Director Orin Vey? The man running the Festival Council up in Lumen?"),
                                N('Fishwife', "His clerks send wax-sealed permits down from Lumen Spire every week."),
                                N('Fishwife', "I've seen the postman's face.")], 'NPC 11', 'down'),
              page([], cond=V(3)), page([N('Fishwife', "His clerks send wax-sealed permits down from Lumen Spire every week.")], 'NPC 11', 'down', cond=V(4))), 14, 29),
        # the Lock Hall door opens at step 5 (its only approach is this tile)
        at(ev('Tidelock (shut)', page(step_back(N('Lock-keeper', "Tidelock's latched while the quay settles its toll row.")), trigger='touch', through=True),
              page([], cond=V(5), through=True)), 46, 14),
        # the built "Teo" (a one-page summary of the night) is retired: "The Night the Ebb Stopped" replaces it
        at(ev('Teo', page([])), 29, 31),
    ]


# ===================================================================================================== 160 the Night (key event 1)
# Staging on 160's river (Gemini's map): the Guild Mill (25-29, 33-36) with its wheel at (32.5, 34); the deck below it
# (27-29, 37-41) with the Lattice station's intake by the sign (27, 40); the race gate's chain platform at (29, 38) on
# the race (30, 38). You stand on the west bank at (25, 38). No jokes from the river stopping until the guard leaves.
NIGHT_HIDE = ["Aria", "Gorm", "Grant Kiosk P-3NNY/2", "River note (steps)", "Guild mill-wheel", "Guild organiser",
              "Meridian surveyor", "Gull", "Eel-smoker", "Ice-fisher", "Guild striker", "Dockworker", "Old whaler",
              "Lock-keeper", "Meridian recruiter", "Teamster", "Fishwife", "Child with a toy boat"]
DARK = (-100, -95, -45, 60)
NIGHT_OPEN = [
    S('pbBGMFade(1.0)'), S('pfm_fade_out(16)'),
    MV('player', [{'script': 'moveto(25, 38)'}, 'turn_right']), erase(*NIGHT_HIDE),
    S('$game_screen.weather(:Rain, 5, 0) rescue nil\npbBGSPlay("Rain", 70)'),
    tone(*DARK, dur=30), {'wait': 30},
    # night; rain on the canals; the lamps on the quay are lit; the town is asleep
    {'raw': [203, [8, 4, 3]]}, {'wait': 24}, {'raw': [203, [2, 4, 3]]}, {'wait': 16}]
NIGHT_STOP = [
    # the river stops; every wheel freezes; you can hear the rain land on the water, and the water doesn't move
    S('pbSEPlay("Void Eat Bass Implosion", 70, 70)'), tone(-110, -105, -40, 110, 30), {'var': ['EBB_STATE', 2]},
    {'wait': 120},
    N('Dockworker', "That's not a stutter."),
    N('Dockworker', "That's... it's not coming back."),
    # doors open up and down the quay; people in nightshirts on their steps with lamps
    S('pbSEPlay("Door exit", 60, 90)'), MV('Townsfolk (night) 1', show('NPC 03', 2)), {'wait': 8},
    S('pbSEPlay("Door exit", 50, 80)'), MV('Townsfolk (night) 2', show('NPC 19', 2)), {'wait': 12},
    # the brass intake by the Lattice station: a high, thin whine, like a finger round the rim of a glass, climbing
    S('4.times { |i| pbSEPlay("Ring Glass Harmonic", 40 + i * 10, 120 + i * 14); pbWait(0.45) }'),
    MV("Pella's Father (night)", show('NPC 20', 2)),
    N("Pella's Father", "PELLA! Pella, come back here!"),
    # in the middle of the dead-still river, a small girl in a nightdress paddling a punt toward a stopped toy boat
    MV('Pella (punt)', show('NPC 07', 8) + ['step_anime_on', 'wait 20']),
    N('Pella', "It's FINE, Da! It's not moving! It's like a big puddle!"),
    # on the bank at the intake, three grey cowls in bark masks; a woman cuts cable at the housing with shears
    MV('Cowl with shears', show('THISTLE', 4)), MV('Bereaved (night) 1', show(GRUNT_M, 4)), MV('Bereaved (night) 2', show(GRUNT_F, 4)),
    {'wait': 16}, S('pbSEPlay("Anim/Slash", 70, 120)'), MV('Cowl with shears', ['turn_up', 'wait 6', 'turn_left']), {'wait': 14},
    S('pbSEPlay("Anim/Slash", 70, 110)'), MV('Cowl with shears', ['turn_up', 'wait 6', 'turn_left']),
    # Marisol down the towpath at a dead run, nightshirt and oilskin, barefoot
    MV('Marisol (night)', show('MARISOL', 6) + ['through_on', {'speed': 5}, 'right', 'right', 'right', 'right', 'right', 'right',
                                                 'down', 'down', 'turn_right', 'through_off']),
    P('MARISOL', 'angry', "Who's on the water? Who's — oh, tides take it. Pella.", '', 'Marisol (night)'),
    face('Marisol (night)', ':player'),
    N('Marisol', "Kid. Whoever's at that intake is about to let the whole river go at once."),
    N('Marisol', "Stop them. I'm getting Pella off the water before they do."),
    # a Poké Ball into the river; a Floatzel hits the still water and she goes in after it, swimming for the punt
    MV('Marisol (night)', ['through_on', {'speed': 5}, 'up', 'right', 'right', 'right', 'right', 'turn_right']),
    S('pbSEPlay("Battle throw", 80, 100)'), {'wait': 10},
    MV('Floatzel', show('Followers/FLOATZEL', 8) + ['step_anime_on']), S('pbSEPlay("Anim/Water1", 80, 100)\npbSEPlay("Cries/FLOATZEL", 70, 100)'),
    MV('Marisol (night)', [{'jump': [2, 0]}]), S('pbSEPlay("Anim/Water2", 80, 90)'),
    MV('Floatzel', ['through_on', 'up', 'up', 'right', 'up'], wait=False),
    MV('Marisol (night)', ['through_on', 'up', 'up', 'right', 'up', 'up']),
    # two of the cowls run down the towpath toward you from the intake; they see you and stop
    MV('Bereaved (night) 1', ['through_on', {'speed': 5}, 'left', 'left', 'up', 'turn_left'], wait=False),
    MV('Bereaved (night) 2', ['through_on', {'speed': 5}, 'left', 'left', 'left', 'up', 'up', 'turn_up']),
    N('Bereaved', "Out of the way!")]
NIGHT_DOUBLE = [S('setBattleRule("field", :WATER_SURFACE)'),
                IF('TrainerBattle.start(:HOLLOW_GRUNT_M, "Bereaved", 1, :HOLLOW_GRUNT_F, "Bereaved", 1)', [
                    S('pfm_set(:ch4_night_double)'),
                    # the two scatter over the footbridge; the third is already on the far roofs; she looks back once
                    MV('Bereaved (night) 1', ['through_on', {'speed': 5}, 'down', 'down', 'right', 'right', 'right', {'opacity': 0}], wait=False),
                    MV('Bereaved (night) 2', ['through_on', {'speed': 5}, 'down', 'down', 'down', 'right', 'right', 'right', {'opacity': 0}], wait=False),
                    MV('Cowl with shears', ['through_on', {'speed': 5}, 'down', 'down', 'right', 'turn_up', 'wait 30']),
                    gone('Cowl with shears', 20)])]
NIGHT_RETRY = [  # after a whiteout: back on the towpath at the race gate, the river still dead
    S('pbBGMFade(1.0)'), S('pfm_fade_out(16)'),
    MV('player', [{'script': 'moveto(29, 39)'}, 'turn_up']), erase(*NIGHT_HIDE),
    S('$game_screen.weather(:Rain, 5, 0) rescue nil\npbBGSPlay("Rain", 70)'), tone(-110, -105, -40, 110, 30),
    MV('Pella (punt)', show('NPC 07', 8) + ['step_anime_on']), MV('Marisol (night)', show('MARISOL', 8) + [{'script': 'moveto(32, 33)'}]),
    MV('Floatzel', show('Followers/FLOATZEL', 8) + [{'script': 'moveto(32, 32)'}, 'step_anime_on']),
    MV('Masked Boy', show('trainer_HOLLOW_TEO', 6)), {'wait': 20}, MV('Masked Boy', ['turn_down'])]
NIGHT_TEO = [
    # mist off the dead river; at the race gate's platform a fourth figure hammers an iron wedge into the gate's pawl
    MV('Masked Boy', show('trainer_HOLLOW_TEO', 6)),
    S('3.times { pbSEPlay("Mining hammer", 80, 80); pfm_shake(1, 20, 4); pbWait(0.4) }'),
    MV('player', ['through_on', 'down', 'right', 'right', 'right', 'right', 'turn_up', 'through_off']),
    # he hears you coming in the dark, sees a running shape, and puts himself between you and the gate
    MV('Masked Boy', ['turn_down', {'jump': [0, 0]}]),
    N('Masked Boy', "Meridian? You're not dropping this gate on us. Not tonight."),
    N('Masked Boy', "Get back! GET BACK—")]
NIGHT_SURGE = [
    N('Masked Boy', "You're not — you're a kid. You're just a—"),
    # a flat, hard BANG from the intake; a shower of sparks; the whine stops dead
    S('pbSEPlay("Anim/Explosion", 100, 80)\npfm_flash(255, 190, 110, 8, 220)\npfm_shake(6, 22, 14)'), {'wait': 20},
    # the river comes back, all at once: a black wall of water down the channel; a punt spins round the bend into
    # the mill lamps, the child clinging to it, Marisol and the Floatzel thrashing behind it in the surge
    S('pbSEPlay("Anim/Water5", 100, 70)\npbSEPlay("Impact Hitstop Boom", 90, 80)\npfm_shake(5, 18, 20)'),
    tone(*DARK, dur=10), {'var': ['EBB_STATE', 1]},
    MV('Pella (punt)', ['through_on', {'speed': 5}, 'down', 'down', 'down', 'left', 'turn_left'], wait=False),
    MV('Floatzel', ['through_on', {'speed': 4}, 'down', 'down', 'down', 'turn_left'], wait=False),
    MV('Marisol (night)', ['through_on', {'speed': 4}, 'down', 'down', 'down', 'turn_left']),
    P('MARISOL', 'shocked', "The race! The RACE!", '', 'Marisol (night)'),
    N('Marisol', "She'll go under the wheel! The GATE!"),
    N('Masked Boy', "...No. No, no, no."),
    N('Masked Boy', "There wasn't anyone on the water — there wasn't anyone on the WATER—"),
    # he wrenches at his own wedge and hauls on the chain; it doesn't move
    MV('Masked Boy', ['turn_right']), S('2.times { pbSEPlay("Mining iron", 90, 70); pfm_shake(2, 20, 4); pbWait(0.35) }'),
    MV('Masked Boy', ['turn_down']),
    N('Masked Boy', "Help me. HELP me. It's jammed at the pawl, it takes two!"),
    CH(["(Haul the chain with him.)"], [[]], cancel=0),
    # the PC takes the chain beside him; iron grinding; the pawl gives; the gate drops into the race with a boom
    MV('player', ['turn_right']), MV('Masked Boy', ['turn_right']),
    S('pbSEPlay("Strength push", 90, 70)\npbSEPlay("Mining iron", 80, 60)'), {'wait': 24},
    S('pbSEPlay("Impact Hitstop Boom", 100, 70)\npbSEPlay("Rock Smash", 90, 70)\npfm_shake(7, 24, 12)'), {'wait': 10},
    # the punt hits the gate a breath later and holds; the Floatzel noses it against the stones; Marisol lifts Pella out
    MV('Pella (punt)', ['down']), S('pbSEPlay("Anim/Blow1", 80, 70)'),
    MV('Floatzel', ['down', 'turn_left']), MV('Marisol (night)', ['turn_up']), {'wait': 16},
    S('pbSEPlay("Anim/Water3", 90, 100)'), {'wait': 16},                       # the river, running, roaring, alive
    # the boy pushes his mask up to see the water: soaked, shaking, very young; in the mill's lamplight his face is plain
    MV('Masked Boy', [{'graphic': ['TEO', 0, 2, 0]}]), S('pfm_glow(255, 200, 120, 14, 24)'), tone(*DARK, dur=10), {'wait': 20},   # pfm_glow ends on the map's own tone
    # Marisol comes up the race steps with Pella in her arms; she sees him
    gone('Pella (punt)', 8), gone('Floatzel', 8),
    MV('Marisol (night)', [{'script': 'moveto(31, 40)'}, 'turn_left', 'through_on', 'left', 'turn_up']),
    MV('Pella (held)', show('NPC 07', 4)),
    P('MARISOL', 'shocked', "...Teo?", '', 'Marisol (night)'),
    P('TEO', 'sad', "Mari. I didn't know she was out there.", '', 'Masked Boy'),
    N('Teo', "I swear on Da. I swear on Da, I didn't know."),
    S('pbBGSFade(1.0)'),
    P('MARISOL', 'sad', "Same race. Same race, Teo.", '', 'Marisol (night)'),
    N('Teo', "They take it every night. Every night, Mari. Somebody had to—"),
    P('MARISOL', 'angry', "Go.", '', 'Marisol (night)'),
    N('Teo', "Mari—"),
    N('Marisol', "GO. Before the Lattice men come down. Go!"),
    # he pulls the mask down, vaults the rail and drops into the black water; a Carvanha surfaces beside him; gone
    MV('Masked Boy', [{'graphic': ['trainer_HOLLOW_TEO', 0, 6, 0]}, 'through_on', {'jump': [1, 0]}, 'right']),
    S('pbSEPlay("Anim/Water1", 90, 80)'),
    MV('Carvanha', show('Followers/CARVANHA', 2) + ['step_anime_on']), S('pbSEPlay("Cries/CARVANHA", 70, 100)'),
    MV('Masked Boy', ['right', 'down', {'opacity': 0}], wait=False), MV('Carvanha', ['through_on', 'right', 'right', 'down', {'opacity': 0}]),
    S('pbBGSPlay("Rain", 60)'),
    # Marisol stands there holding the girl; then she looks at you; she knows you saw
    face('Marisol (night)', ':player'), MV('player', ['turn_down']), {'wait': 60},
    # a Meridian Security guard runs down from the Lattice station with a lamp, out of breath
    MV('Meridian Guard (night)', show(SECURITY, 6) + ['through_on', {'speed': 5}, 'right', 'right', 'right', 'right', 'up', 'turn_right']),
    N('Meridian Guard', "The intake! They've blown the intake!"),
    N('Meridian Guard', "Warden, are you hurt? Is the child—"),
    face('Meridian Guard (night)', ':player'),
    N('Meridian Guard', "Who was it? You, challenger. You were on the platform."),
    N('Meridian Guard', "Did you see a face?"),
    # Marisol says nothing; Pella has her face in Marisol's shoulder; Marisol is looking at you
    {'wait': 50},
    CH(["\"It was Teo Reyes.\"", "\"I didn't see his face.\"", "Say nothing to him. Find Marisol after."], [
        [S('pf_choose(:ch4_teo, :report)'),
         N('Meridian Guard', "Reyes? The Warden's—"),
         P('MARISOL', 'neutral', "My brother. Write it down properly. R-E-Y-E-S.", '', 'Marisol (night)'),
         # she walks past you with the girl without looking at you, toward Pella's father
         MV('Marisol (night)', ['through_on', 'left', 'left', 'up', 'up', 'left', {'opacity': 0}], wait=False), gone('Pella (held)', 30),
         N('Meridian Guard', "...Thank you. Meridian appreciates it. Really."),
         N('Meridian Guard', "There'll be a reward.")],
        [S('pf_choose(:ch4_teo, :keep_secret)'),
         N('Meridian Guard', "Didn't see his — you were standing next to him!"),
         N('Meridian Guard', "Useless. Every one of you, useless."),
         # she passes you with the girl; she doesn't stop
         MV('Marisol (night)', ['through_on', 'left', 'turn_left'], wait=False), gone('Pella (held)', 20),
         P('MARISOL', 'neutral', "I owe you. I won't forget it.", '', 'Marisol (night)'),
         MV('Marisol (night)', ['left', 'up', 'up', 'left', {'opacity': 0}])],
        [S('pf_choose(:ch4_teo, :confront)'),
         N('Meridian Guard', "Well? Nothing? Tides, you people."),
         # she carries Pella to her father; over the girl's head she looks back, and nods once at the Reyes House
         MV('Marisol (night)', ['through_on', 'left', 'left', 'up', 'turn_right', 'wait 16', 'turn_up', 'wait 6', 'turn_right']),
         gone('Pella (held)', 20), {'wait': 20}, gone('Marisol (night)', 20)]], cancel=0),
    MV('Meridian Guard (night)', ['through_on', 'left', 'left', 'left', 'left', {'opacity': 0}], wait=False),
    # Kestrel down the towpath, coat flying, much too late; the dropped gate, the blown intake, the empty water
    MV('Kestrel (night)', show('KESTREL', 2) + ['through_on', {'speed': 5}, 'down', 'down', 'down', 'down', 'right', 'right', 'right',
                                                 'turn_right', 'wait 16', 'turn_down', 'wait 12', 'turn_right']),
    P('KESTREL', 'angry', "Where? WHERE did they go?", '', 'Kestrel (night)'),
    # he fishes a length of cable out of the race, washed down from the intake, and turns the end to the light
    MV('Kestrel (night)', ['right', 'turn_up', 'wait 10', {'jump': [0, 0]}, 'turn_down']), S('pbSEPlay("Anim/Water1", 60, 120)'),
    P('KESTREL', 'neutral', "One cut. Clean as a ribbon. Shears.", '', 'Kestrel (night)'),
    P('KESTREL', 'sad', "It's her. The one from Saltmere.", '', 'Kestrel (night)'),
    N('Kestrel', "One of them talks to the Mourner, and she was right HERE—"),
    MV('Kestrel (night)', ['through_on', {'speed': 5}, 'down', 'down', 'right', 'right', 'right', 'right', {'opacity': 0}]),
    {'switch': ['CH4_TEO_MET', True]}, {'var': ['EBB_STATE', 1]}, {'var': [STEP, 4]},
    S('pfm_fade_out(40)'), {'wait': 20},
    S('$game_screen.weather(:None, 0, 0) rescue nil\npbBGSFade(1.0)'),
    # the Reyes kitchen the same night (keep_secret / confront), or the Center's bed (report)
    IF(chose('ch4_teo', 'report'),
       [{'heal': True}, {'transfer': {'map': 161, 'x': 7, 'y': 8, 'dir': 'up'}}, {'wait': 10}, tone(0, 0, 0, 0, 40)],
       [{'transfer': {'map': 164, 'x': 6, 'y': 7, 'dir': 'up'}}, {'wait': 10}, tone(*DARK, dur=30)])]
NIGHT = [IF('pfm?(:ch4_night_double)', NIGHT_RETRY, NIGHT_OPEN + NIGHT_STOP + NIGHT_DOUBLE + [{'wait': 1}]),
         IF('pfm?(:ch4_night_double)', [
             IF('!pfm_get(:ch4_night_teo_seen)', NIGHT_TEO + [S('pfm_set(:ch4_night_teo_seen)')],
                [N('Masked Boy', "Get back! GET BACK—")]),
             S('setBattleRule("field", :WATER_SURFACE)'),
             IF('TrainerBattle.start(:HOLLOW_TEO, "Teo")', NIGHT_SURGE)])]


# ===================================================================================================== 160 the morning after
MORNING = [
    S('pfm_fade_out(0)'), {'heal': True}, S('$game_screen.weather(:None, 0, 0) rescue nil'),
    MV('player', [{'script': 'moveto(6, 10)'}, 'turn_up']),
    S('pfm_fade_in(30)'), {'wait': 20},
    # morning: the river running in from the sea on the morning tide; the intake wrapped in canvas; the Guild Mill turns
    S('pbSEPlay("Anim/Water3", 50, 110)\npbSEPlay("Cries/WINGULL", 50, 110)'), {'wait': 30},
    IF(chose('ch4_teo', 'report'), [
        # wanted posters on every post: a sketch of Teo, too handsome
        MV('Guild Striker (morning)', show('NPC 03', 6) + ['through_on', 'right', 'right', 'turn_up']),
        "\"TEO REYES — WANTED — SABOTAGE OF THE MERIDIAN TIDAL LATTICE — REWARD ₽5000.\"",
        S('pbSEPlay("Cut", 80, 90)'), MV('Guild Striker (morning)', ['turn_right']),
        N('Guild Striker', "He pulled Pella out of the race. Everybody knows."),
        N('Guild Striker', "And somebody gave Meridian his name."),
        face('Guild Striker (morning)', ':player'), {'wait': 20},
        N('Guild Striker', "...Everybody knows that too."),
        MV('Guild Striker (morning)', ['through_on', 'down', 'right', 'right', 'right', {'opacity': 0}], wait=False),
        MV('Mrs Reyes (step)', show('NPC 28', 2)), MV('player', ['turn_up']),
        N('Mrs Reyes', "The door's shut. It'll stay shut."),
        MV('Mrs Reyes (step)', ['turn_up', {'opacity': 0}])
    ], [
        MV('Mrs Reyes (step)', show('NPC 28', 2)), MV('player', ['turn_up']),
        N('Mrs Reyes', "You. Ferry child. Here."),
        S('pfm_item(:SMOKEDCHAR, 1, "Smoked Char")'),
        "Wrapped in yesterday's Gale Post. Still warm.",
        N('Mrs Reyes', "From Marisol. She won't say it, so I'm saying it."),
        N('Mrs Reyes', "Go and beat her. She needs to lose at something she can lose at."),
        MV('Mrs Reyes (step)', ['turn_up', {'opacity': 0}])]),
    MV("Pella's Father (morning)", show('NPC 20', 4) + ['through_on', 'left', 'left', 'left', 'left', 'left', 'left', 'turn_up'], wait=False),
    MV('Pella (morning)', show('NPC 07', 4) + ['through_on', 'left', 'left', 'left', 'left', 'left', 'left', 'turn_up']),
    MV('player', ['turn_down']),
    N("Pella's Father", "You dropped the gate. I saw."),
    N("Pella's Father", "I saw you and— whoever it was."),
    N("Pella's Father", "There's no reward from me, I've nothing. Take this."),
    N("Pella's Father", "It's the only thing on the boat that's worth anything."),
    S('pbReceiveItem(:BIGPEARL)'),
    N('Pella', "I'm not allowed on the water any more."),
    N('Pella', "Not even when it's stopped. ESPECIALLY not when it's stopped."),
    MV("Pella's Father (morning)", ['right', 'right', 'right', 'right', {'opacity': 0}], wait=False),
    MV('Pella (morning)', ['right', 'right', 'right', 'right', {'opacity': 0}], wait=False),
    MV('Lock-keeper (morning)', show('NPC 25', 4) + ['through_on', 'left', 'left', 'left', 'left', 'down', 'turn_left']),
    MV('player', ['turn_right']),
    N('Lock-keeper', "Tidelock's open. Vote went seven halls to six: no strike, for now."),
    N('Lock-keeper', "The Warden didn't vote. She says a Warden doesn't."),
    N('Lock-keeper', "She went to the gym at five and she hasn't come out."),
    MV('Lock-keeper (morning)', ['right', 'right', 'right', {'opacity': 0}]),
    {'var': [STEP, 5]}, {'selfswitch': ['A', True]}]


# ===================================================================================================== 160 "Pick One"
PICK_ONE = [
    S('pfm_fade_out(16)'),
    MV('player', [{'script': 'moveto(30, 41)'}, 'turn_right']),
    MV('Marisol (quay)', show('MARISOL', 6)),
    tone(-20, -32, -46, 10, 0), S('pfm_fade_in(24)'), {'wait': 30},             # evening; feet over the water; smoked eel in newspaper
    S('pbSEPlay("Anim/Water3", 40, 120)'), {'wait': 30},                       # the Ebb runs out to sea, steady. For now.
    P('MARISOL', 'neutral', "Half this quay draws a Meridian wage.", '', 'Marisol (quay)'),
    N('Marisol', "The other half fishes a river Meridian's drinking dry."),
    N('Marisol', "Same families. Same kitchens."),
    N('Marisol', "Meridian pays my people. Meridian's killing my river."),
    face('Marisol (quay)', ':player'),
    N('Marisol', "Pick one, kid. I dare you."),
    CH(["The river.", "Your people.", "I can't."], [
        [P('MARISOL', 'neutral', "Easy to say when it's not your people's wages.", '', 'Marisol (quay)')],
        [P('MARISOL', 'neutral', "Easy to say when it's not your river.", '', 'Marisol (quay)')],
        [P('MARISOL', 'sad', "No. Neither can I. That's the whole problem.", '', 'Marisol (quay)'),
         N('Marisol', "That's why I swear so much.")]], cancel=0),
    IF(chose('ch2_tamsin', 'expose'), [
        P('MARISOL', 'neutral', "Briarwick's Warden signed with them, I hear.", '', 'Marisol (quay)'),
        N('Marisol', "Then tore it up in front of her whole guild. Poor lamb."),
        N('Marisol', "I'm not signing anything."),
        N('Marisol', "I'm going to stand on this quay and swear till one of them blinks.")]),
    IF(chose('ch2_tamsin', 'help_confess'), [
        P('MARISOL', 'neutral', "Briarwick's Warden signed with them, I hear. Then walked into her guildhall, owned up to it, and made them rewrite the whole thing. Poor lamb.", '', 'Marisol (quay)'),
        N('Marisol', "I'm not signing anything. I'm going to stand on this quay and swear till one of them blinks.")]),
    IF(chose('ch4_teo', 'confront'), [
        P('MARISOL', 'sad', "And I'd tell my little brother where the guards walk again. Every night.", '', 'Marisol (quay)'),
        N('Marisol', "Don't look at me like that. You'd do it too.")]),
    P('MARISOL', 'happy', "Finish your eel.", '', 'Marisol (quay)'),
    N('Marisol', "There's a woman at the Center with a box of papers asking for you, and she looks like she bites."),
    S('pfm_fade_out(16)'), MV('Marisol (quay)', [{'opacity': 0}]),
    MV('player', [{'script': 'moveto(7, 21)'}, 'turn_up']),                    # outside the Center
    tone(0, 0, 0, 0, 0), S('pfm_fade_in(20)'), {'selfswitch': ['A', True]}]


def events_160_night():
    return [
        at(ev('The Night the Ebb Stopped', page([]), page(NIGHT, cond=V(3), trigger='autorun'), page([], cond=V(4))), 2, 1),
        at(ev('The morning after', page([]), page(MORNING, cond=V(4), trigger='autorun'), page([], cond=V(4, self='A'))), 3, 1),
        at(ev('Pick One', page([]), page(PICK_ONE, cond=V(6), trigger='autorun'), page([], cond=V(6, self='A'))), 4, 1),
        walk_on('Townsfolk (night) 1', 20, 36), walk_on('Townsfolk (night) 2', 23, 36),
        walk_on("Pella's Father (night)", 27, 32), walk_on('Pella (punt)', 33, 32),
        walk_on('Cowl with shears', 29, 40), walk_on('Bereaved (night) 1', 28, 40), walk_on('Bereaved (night) 2', 28, 41),
        walk_on('Marisol (night)', 18, 36), walk_on('Floatzel', 30, 36), walk_on('Masked Boy', 29, 38),
        walk_on('Carvanha', 30, 39), walk_on('Pella (held)', 31, 40), walk_on('Meridian Guard (night)', 23, 40),
        walk_on('Kestrel (night)', 24, 35),
        walk_on('Mrs Reyes (step)', 6, 9), walk_on('Guild Striker (morning)', 3, 10),
        walk_on("Pella's Father (morning)", 12, 11), walk_on('Pella (morning)', 13, 11), walk_on('Lock-keeper (morning)', 11, 9),
        walk_on('Marisol (quay)', 30, 40),
        # the towpath gate east (the script's 167 gate, where Gemini's 580 lands: 160 (58, 36)), shut until step 7
        at(ev('Towpath Gatekeeper',
              page([N('Towpath Gatekeeper', "Gate's shut.")], 'NPC 03', 'up'),
              page([N('Towpath Gatekeeper', "The towpath east. The Reedholms, the Icecutters' Haul, the Locks, and up onto the Crownland. Lumen's four days on foot."),
                    N('Towpath Gatekeeper', "Or one by airship, if you're rich. You're not rich.")], 'NPC 03', 'up', cond=V(7))), 58, 37),
    # The towpath gate IS the way into 580 (Gemini's 160 has no exit there: x = 59 is solid, P0 since 11-27): the last
    # walkable column's two tiles turn you back until step 7, then carry you to 580's west arrival. 580's own
    # "To Ebbmouth" warps are re-aimed one tile inland (SEAM_580 below), so coming back never lands on these.
    ] + touch_strip('Towpath gate', [(58, 35), (58, 36)],      # (58, 37) is the gatekeeper's own tile
                    [page(step_back(N('Towpath Gatekeeper', "Gate's shut."))),
                     page([{'transfer': {'map': 580, 'x': 1, 'y': 44, 'dir': 'right'}}], cond=V(7))]) + [
        at(ev('Towpath east sign', page(["SIGN: THE TOWPATH EAST — The Lock Road. The Reedholms · the Icecutters' Haul · Brassfall · the Icefall Locks · LUMEN CITY."])), 57, 35),
    ]


# ===================================================================================================== 167 "The Strike Vote"
VOTE_TEXT = [   # pfm_cutscene's fallback: the same beat on the map, the script's words
    S('pbBGMFade(1.0)'), tone(-14, -10, 6, 14, 20),
    S('3.times { pbSEPlay("Anim/HealBell", 84, 60); pbWait(0.9) }'),
    P('MARISOL', 'neutral', "Right. Shut up. Thank you."), N('Marisol', "The Thane wants a levy on the catch."),
    N('Marisol', "Meridian wants a third of the mill crews gone by spring."),
    N('Marisol', "The river stopped forty seconds this morning, and the Lattice man says that's \"within tolerance\"."),
    N('Marisol', "I've a motion to strike. I've a motion not to."),
    N('Marisol', "I'll hear both and then we'll vote like people, not gulls."),
    N('Young Man on the Wheel', "Ask her who pays the Warden's lamp oil!"),
    S('pbSEPlay("Crowd cheer", 50, 80)'), {'wait': 20},                         # laughter; some of it isn't kind
    N('Marisol', "Meridian pays for every lamp on this quay, Teo, yours included, and you know it."),
    P('TEO', 'smug', "Then turn yours off, sis. I have."),
    N('Teo', "They take the river at night! Every night!"),
    N('Teo', "You sleep and the Ebb stops and in the morning it's \"within tolerance\"!"),
    N('Teo', "Strike! Strike or drown!"),
    S('pbSEPlay("Crowd cheer", 76, 100)'), {'wait': 20},                        # half the quay cheers
    N('Mrs Reyes', "TEODOR. Come down off that wheel."), N('Mrs Reyes', "You'll fall in like your father."),
    P('TEO', 'neutral', "\\pfe[sweat]...Hi, Ma."),
    S('pbBGMFade(0.2)\npbSEPlay("Ring Glass Harmonic", 70, 76)'), tone(-24, -18, 12, 42, 20), {'wait': 60},   # the wheel stops dead
    S('pbSEPlay("Anim/Water5", 86, 90)\npfm_shake(5, 16, 8)'), tone(-14, -10, 6, 14, 20),
    P('MARISOL', 'sad', "One minute. That's a minute now."), N('Marisol', "We don't vote in the dark."),
    N('Marisol', "Every hall votes at first light, the way we always have."),
    N('Marisol', "Go home. Kiss somebody. Count your nets."),
    P('TEO', 'happy', "You're the ferry kid. The null one."),
    N('Teo', "Yes, I know; the fishwives here write to the fishwives in Saltmere."),
    N('Teo', "Teo. Teo Reyes. The disaster in the family."), N('Teo', "Free lesson, since you came all this way."),
    N('Teo', "The Ebb runs in on the morning tide and out at night. Three hundred years."),
    N('Teo', "My da set his watch by it."),
    P('TEO', 'angry', "Now it stops when Meridian gets thirsty. Count it with me next time."),
    N('Teo', "One. Two. It's always on the hour. Rivers don't wear watches."),
    N('Teo', "Don't tell my sister I was charming."), N('Teo', "She thinks I'm a lost cause. It's the one thing we agree on."),
    P('MARISOL', 'sad', "He's nineteen. He thinks shouting is a plan."),
    N('Marisol', "Gym's open at first light, after the vote."), N('Marisol', "Get some sleep, kid. There's a bed at the Center."),
    tone(0, 0, 0, 0, 20)]
VOTE = [IF('pfm_cutscene(:CH4_STRIKE_VOTE)', [], VOTE_TEXT), {'var': [STEP, 3]}]


WAILMER_RESCUE = [
    MV('Wenlow (tide-flat)', ['face_player']),
    S('pbSEPlay("Anim/Crash", 70, 110)'), MV('Wenlow (tide-flat)', [{'jump': [0, 0]}]),
    P('WENLOW', 'happy', "Oh! Hey! Thanks for catching my kit—watch your thumb, the lid sticks because I dropped it off the herring pier twice! I'm Wenlow!", '', 'Wenlow (tide-flat)'),
    N('Wenlow', "Ignore Teo—he's got saltwater where his patience should be, and he skips breakfast when he's mad. We grew up diving off these pilings together!"),
    P('WENLOW', 'blush', "Next month I'm taking the ferry down to Nadir to apprentice under Dr. Corvin Mott! Everybody says Mirefen's Quiet Ward is gloomy, and Dr. Mott scares away every helper in a week.", '', 'Wenlow (tide-flat)'),
    N('Wenlow', "Somebody's gotta make him sit down and eat actual dinner, right?"),
    S('pbSEPlay("Ring Glass Harmonic", 75, 130)\npbSEPlay("Anim/Water5", 80, 75)\npfm_shake(3, 14, 12)'), {'wait': 16},
    S('Pokemon.play_cry(:WAILMER, 0, 85, 125) rescue nil'),
    MV('Stranded Wailmer Calf', [{'jump': [0, 0]}, 'turn_left', 'turn_right']),
    MV('Wenlow (tide-flat)', ['turn_down']),
    P('WENLOW', 'panic', "Oh no—a Wailmer calf got caught by the drop! Come on, come on—", 'exclaim', 'Wenlow (tide-flat)'),
    S('pbSEPlay("Player bump", 80, 100)\npbSEPlay("Anim/Crash", 75, 120)'),
    MV('Wenlow (tide-flat)', [{'jump': [0, 0]}, 'turn_down']),
    P('WENLOW', 'panic', "Ow! Stars—sorry, sorry! I swear I usually only have two left feet, today I brought three—", 'sweat', 'Wenlow (tide-flat)'),
    S('Pokemon.play_cry(:WAILMER, 0, 70, 135) rescue nil'), {'wait': 26},
    P('WENLOW', 'neutral', "...Okay. Stop shaking. It's hurt.", '', 'Wenlow (tide-flat)'),
    S('pbSEPlay("Battle throw", 80, 100)'), {'wait': 10},
    S('Pokemon.play_cry(:HAPPINY) rescue nil'),
    MV('Happiny (tide-flat)', [{'jump': [0, 0]}, 'turn_right']),
    P('WENLOW', 'neutral', "Happiny—stay by its nose and keep it calm. \\PN, help me clear those snapping Krabby before they spook it harder!", '', 'Wenlow (tide-flat)'),
    S('setBattleRule("field", :WATER_SURFACE)\nWildBattle.start(:KRABBY, 34, :KRABBY, 34)'),
    IF('($game_variables[1] == 1 || $game_variables[1] == 4)', [
        CH(["Brace your shoulder and pry the mooring timber!", "Hold the timber steady while Happiny eases its fin."], [
            [S('pbSEPlay("Strength push", 85, 80)\npfm_shake(3, 14, 10)'), {'wait': 14}],
            [S('pbSEPlay("Strength push", 80, 90)\npfm_shake(2, 12, 10)'), {'wait': 14}]], cancel=0),
        S('pbSEPlay("GUI storage pick up", 70, 110)'), {'wait': 10},
        S('pbSEPlay("Anim/HealBell", 80, 115)\npfm_flash(255, 240, 200, 10, 100)'),
        MV('Happiny (tide-flat)', [{'jump': [0, 0]}]), {'wait': 14},
        P('WENLOW', 'neutral', "Easy, little guy. Nice and smooth... breathe through your spout... there we go.", '', 'Wenlow (tide-flat)'),
        P('TAMSIN', 'shocked', "...Look at his hands. Not a single knot slipped in freezing tidewater."),
        S('pbSEPlay("Anim/Water5", 90, 95)\npfm_shake(3, 14, 10)'), {'wait': 16},
        S('Pokemon.play_cry(:WAILMER, 0, 90, 100) rescue nil'),
        MV('Stranded Wailmer Calf', [{'jump': [0, 0]}, 'turn_down', 'wait 8']),
        S('pfm_vanish("Stranded Wailmer Calf", 20)\npbSetSelfSwitch(%EV[Stranded Wailmer Calf]%, "A", true)'),
        S('pbSEPlay("Player bump", 65, 115)\npbSEPlay("Anim/Crash", 55, 130)'),
        MV('Wenlow (tide-flat)', ['face_player', {'jump': [0, 0]}]),
        P('WENLOW', 'happy', "Ha! Totally meant to rinse my boots! Here—Happiny, high-five!", 'sweat', 'Wenlow (tide-flat)'),
        S('Pokemon.play_cry(:HAPPINY) rescue nil'),
        MV('Happiny (tide-flat)', [{'jump': [0, 0]}]),
        P('JUNO', 'happy', "Wenlow, you were AMAZING down there! Dr. Mott is going to be SO lucky to have you!"),
        P('WENLOW', 'blush', "Aw, it was all you guys—and Happiny! She's practicing for when she evolves into a real nurse Chansey!", '', 'Wenlow (tide-flat)'),
        P('WENLOW', 'sad', "Just... Teo's right about one thing. If that river keeps stopping, next calf might not be so lucky.", '', 'Wenlow (tide-flat)'),
        N('Wenlow', "Hey, promise you'll come visit me and Happiny in Mirefen sometime, okay?"),
        S('pfm_item(:ORAN_SALVE, 2, "Oran Salve Pack")\n$bag.add(:ORANBERRY, 2)\npfm_set(:ch4_wailmer_rescued, true)\npf_bond_add(:JUNO, 1)'),
        {'selfswitch': ['A', True]}], [
        P('WENLOW', 'panic', "Whoa, those Krabby are still snapping! Catch your breath and talk to me again—Happiny's keeping the calf steady!", 'sweat', 'Wenlow (tide-flat)')])]
WAILMER_AFTER = [
    MV('Wenlow (tide-flat)', ['face_player']),
    P('WENLOW', 'happy', "Watch your thumb on the tin lid if you borrow any gauze! Promise you'll visit me and Happiny at Dr. Mott's clinic in Mirefen!", '', 'Wenlow (tide-flat)')]


def events_167():
    return [
        at(ev('The Strike Vote', page([]), page(VOTE, cond=V(2), trigger='autorun'), page([], cond=V(3))), 1, 1),
        at(ev('Wenlow (tide-flat)',
              page([], through=True),
              page(WAILMER_RESCUE, 'WENLOW', 'down', cond=CHAP(4)),
              page(WAILMER_AFTER, 'WENLOW', 'down', cond=CHAP(4, self='A')),
              page([], cond=CHAP(5), through=True)), 17, 23),
        at(ev('Happiny (tide-flat)',
              page([], through=True),
              page([S('Pokemon.play_cry(:HAPPINY) rescue nil'),
                    "Happiny cradles a smooth river pebble tightly in her pouch and beams up at you."],
                   'Followers/HAPPINY', 'down', cond=CHAP(4), step=True),
              page([], cond=CHAP(5), through=True)), 16, 23),
        at(ev('Stranded Wailmer Calf',
              page([], through=True),
              page([S('Pokemon.play_cry(:WAILMER, 0, 80, 125) rescue nil'),
                    P('WENLOW', 'panic', "Easy, little guy—hang on! \\PN, talk to me right beside the steps so we can clear those Krabby and lift this timber!", 'sweat', 'Wenlow (tide-flat)')],
                   'Followers/WAILMER', 'right', cond=CHAP(4), step=True),
              page([], cond={'self': 'A'}, through=True),
              page([], cond=CHAP(5), through=True)), 17, 24)]


# ===================================================================================================== 161 the Center
TIDE_TABLES = [
    # Larch at the corner table in her oilskin, salt in her grey braid, rolled charts, a Gale Post satchel, a pot of
    # something brown and terrible steaming beside her
    # (Gemini's Center v2: Larch sits at (7, 9) below the chart table; a short cut puts you at her side)
    S('pfm_fade_out(10)'), MV('player', [{'script': 'moveto(8, 9)'}, 'turn_left']), MV('Professor Larch', ['turn_right']),
    S('pfm_fade_in(16)'),
    P('LARCH', 'angry', "There you are. Sit.", '', 'Professor Larch'),
    N('Larch', "No. First. You dropped a mill-race gate. At night. In Isenmar."),
    N('Larch', "During a Hollow sabotage."),
    N('Larch', "Four days after I said, in writing, \"wear a hat\"."),
    P('LARCH', 'angry', "This is LECTURE THREE. It has a DIAGRAM.", 'anger', 'Professor Larch'),
    CH(["You came all this way to tell me off?", "I wore a hat.", "..."], [
        [P('LARCH', 'deadpan', "I came all this way because of the river.", '', 'Professor Larch'), N('Larch', "Telling you off is on the way.")],
        [P('LARCH', 'deadpan', "You did not wear a hat.", '', 'Professor Larch')],
        [P('LARCH', 'deadpan', "Silence. Lovely. Your mother did that.", '', 'Professor Larch'), N('Larch', "It never worked on me either.")]], cancel=3),
    P('LARCH', 'neutral', "Drink this. It's disgusting.", '', 'Professor Larch'),
    S('pbSEPlay("GUI storage pick up", 80, 90)'),
    "Received: a cup of kelp tea. You hold it. It holds you back.",
    # she unrolls the first chart across the table and weighs the corners with sugar bowls
    MV('Professor Larch', ['turn_down', 'wait 6', 'turn_right']), S('pbSEPlay("GUI trainer card open", 80, 80)'),
    S('2.times { pbSEPlay("GUI storage put down", 70, 110); pbWait(0.25) }'),
    N('Larch', "Tide tables. Ebbmouth, six months."),
    N('Larch', "Every stutter the Guild's logged since winter, by the minute."),
    N('Larch', "I've been collecting them by post."),
    N('Larch', "And this, on top: the tidal Lattice's draw, hour by hour."),
    N('Larch', "Don't ask how I got it. I trained half the linemen in Isenmar."),
    N('Larch', "Some of them still answer my letters."),
    # the second sheet over the first, thin enough to see through: every stutter sits exactly on a spike
    S('pbSEPlay("GUI trainer card open", 70, 120)'), {'wait': 20},
    S('pbSEPlay("Ring Glass Harmonic", 40, 120)\npfm_glow(200, 220, 255, 14, 24)'), {'wait': 24},
    P('LARCH', 'sad', "Every one. Every single stutter is a draw peak.", '', 'Professor Larch'),
    N('Larch', "On the hour, every hour they need the load."),
    N('Larch', "And last night. Midnight to five to one. That's the night export: Meridian runs the Lattice flat out while the Guild's asleep, fills the Prism Cells, and ships them south to the Concert of Regions on the night boats."),
    N('Larch', "The quarantine has an exemption for that. It always did."),
    N('Larch', "The Hollow blew the intake at eight minutes to one."),
    N('Larch', "The river came back at eight minutes to one."),
    N('Larch', "They didn't stop your river, child. They started it."),
    N('Larch', "All at once, in the dark, with a child on the water, because nobody looked."),
    N('Larch', "Both of those are true. That's the trouble with being right in a hurry."),
    {'wait': 40},
    N('Larch', "It's not the Hollow stopping the river. It's us."),
    N('Larch', "It's my design."),
    CH(["Your design?", "You built it?", "..."], [[], [], []], cancel=3),
    P('LARCH', 'sad', "I was Meridian's Chief Engineer. The Lattice is mine.", '', 'Professor Larch'),
    N('Larch', "Pylon, intake, the cells, the switching."),
    N('Larch', "I drew the first one on a napkin in a Lumen tea-shop."),
    N('Larch', "I lit up this whole region, you know. Eleven cities on my design."),
    N('Larch', "And I think I'm killing it."),
    N('Larch', "I left them eight years ago. Don't ask me why yet."),
    N('Larch', "I'll tell you when I can say it without throwing something."),
    P('LARCH', 'deadpan', "Drink your tea.", '', 'Professor Larch'),
    CH(["(Drink it.)", "(Save it for later.)"], [
        [P('LARCH', 'shocked', "...You actually—", 'exclaim', 'Professor Larch'),
         N('Larch', "Don't tell anyone. They'll expect it of themselves."),
         # the tea is warm, and vile, and you finish it; somehow that's the worst part
         S('pbSEPlay("Use item in party", 70, 70)'), MV('player', [{'jump': [0, 0]}, 'wait 8']), S('pfm_shake(1, 20, 6)')],
        [P('LARCH', 'shocked', "That's what Kestrel says. He's had one \"for later\" since spring.", '', 'Professor Larch')]], cancel=0),
    P('LARCH', 'neutral', "I'm going back to the Landing on the morning post-boat.", '', 'Professor Larch'),
    N('Larch', "Tidewatch doesn't run itself, and I need to put these somewhere Meridian doesn't read my letters."),
    N('Larch', "You go on up the Lock Road to Lumen."),
    N('Larch', "Rook Calder's the next Warden. Pretty boy, very loud, always being filmed."),
    N('Larch', "Try not to be filmed."),
    {'var': [STEP, 7]}]
HESPER = [
    "GALE POST DESK: A letter is waiting. No name on the envelope. The paper is cheap and heavy and smells of lamp-oil.",
    S('pbSEPlay("GUI trainer card open", 70, 80)'),
    "\"Whoever you are —\nstay away from my grandson.\"",
    "\"Everyone who gets close to that boy's mother's ghost gets hurt.\"",
    # Larch reads over your shoulder, because of course she does
    MV('Professor Larch', ['through_on', {'speed': 5}, 'down', 'down', 'down', 'left', 'turn_left', 'through_off']),
    P('LARCH', 'neutral', "That's Hesper Vane's paper. She buys it from the Landing chandler by the ream and writes to nobody.", '', 'Professor Larch'),
    N('Larch', "...Well. She wrote to you."),
    IF(chose('ch4_kestrel_mourner', 'kind'), [
        S('pbSEPlay("GUI storage pick up", 60, 130)'),                            # a second note, folded small, under the blotter
        "\"Ferry kid. Gone home. Gran wrote. Don't follow. — K.\nThe eel was good. Don't tell anyone.\""],
        [N('Nurse', "Your friend in the black coat took the salt-sledge south at dawn."),
         N('Nurse', "He left owing the eel stall for one eel."),
         N('Nurse', "The eel stall's started a third page.")])] + \
    quest("Earn the fourth badge in Lumen City, up the Lock Road.") + [{'var': ['STORY_CHAPTER', 5]}, {'selfswitch': ['A', True]}]


def events_161():
    return [at(ev("Larch's Tide Tables", page([]), page(TIDE_TABLES, cond=V(6), trigger='autorun'), page([], cond=V(7))), 0, 0),
            # the report path wakes here after the night: the screen comes back from black
            at(ev('Center (the night)', page([]), page([tone(0, 0, 0, 0, 30), {'selfswitch': ['A', True]}], cond=V(4), trigger='autorun'),
                  page([], cond=V(4, self='A'))), 1, 0),
            at(ev('Gale Post desk', page(["Gale Post clerk: Nothing waiting for you today."], 'NPC 16', 'down'),
                  page(HESPER, 'NPC 16', 'down', cond=V(7)),
                  page(["Gale Post clerk: Nothing waiting for you today."], 'NPC 16', 'down', cond=V(7, self='A'))), 4, 12)]   # beside the writing desk (161 v2)


def setpages_161():
    return {'Professor Larch': [page([]),                                       # at the Landing until the tide tables
                                page([], 'LARCH', 'right', cond=V(6)),
                                page([P('LARCH', 'neutral', "I'm going back to the Landing on the morning post-boat.", '', 'Professor Larch'),
                                      N('Larch', "Try not to be filmed.")], 'LARCH', 'right', cond=V(7))]}


# ===================================================================================================== 164 / 166 the Reyes House
KITCHEN_CONFRONT = [
    # the Reyes kitchen: a lamp, a kettle not yet boiling, a net half-mended over a chair; Marisol at the table in her
    # wet oilskin; on the dresser a photograph: a big man with a union pin and Marisol's grin, at the Guild Mill
    S('pbSEPlay("Anim/Water1", 30, 60)'), {'wait': 20},
    P('MARISOL', 'sad', "Sit. You're going to anyway.", '', 'Marisol (kitchen)'),
    MV('player', ['up', 'turn_right']),
    N('Marisol', "Our da worked the Guild Mill forty years."),
    N('Marisol', "AF 297, the first time the Ebb stuttered, he was in the race clearing weed off the wheel."),
    N('Marisol', "It stopped. He thought it was done. Then it started."),
    N('Marisol', "Teo was fifteen. He was on the platform."),
    N('Marisol', "He's been on that platform ever since, one way or another."),
    P('MARISOL', 'angry', "And yes. YES. I knew. I've known since winter.", '', 'Marisol (kitchen)'),
    N('Marisol', "I tell him where the Lattice patrols are going to be. Every week."),
    N('Marisol', "Tides take me, I'm the Warden and I tell a Hollow cell where the guards walk."),
    N('Marisol', "Because he's nineteen and furious and he's RIGHT about the river, and because if they catch him they'll put him in a Meridian cell, not an Accord one, and I don't know what happens in those."),
    P('MARISOL', 'crying', "And tonight he nearly put a little girl under my da's wheel.", '', 'Marisol (kitchen)'),
    N('Marisol', "So you tell me which of us is the monster."),
    CH(["Neither of you.", "Both of you.", "..."], [
        [P('MARISOL', 'crying', "That's kind. It's not true, but it's kind.", '', 'Marisol (kitchen)')],
        [P('MARISOL', 'neutral', "Ha. Yes. That's the Ebbmouth answer.", '', 'Marisol (kitchen)'), N('Marisol', "You'd make a good Guild steward.")],
        [P('MARISOL', 'neutral', "...Yeah. Me neither.", '', 'Marisol (kitchen)')]], cancel=3),
    P('MARISOL', 'neutral', "The cellar's his. The door's barred from below, but there's a key in the teapot.", '', 'Marisol (kitchen)'),
    N('Marisol', "Go and look, if you want to know who my brother is. I can't."),
    N('Marisol', "Gym's open at first light. Come and fight me."),
    N('Marisol', "I'll be better at it than this."),
    S('pfm_item(:CELLARKEY, 1, "Cellar Key")')]
KITCHEN_KEEP = [
    P('MARISOL', 'neutral', "Not tonight, kid. Tonight I'm sitting here till he comes home or doesn't. Cellar key's in the teapot if you're curious. I'm not.", '', 'Marisol (kitchen)'),
    S('pfm_item(:CELLARKEY, 1, "Cellar Key")')]
KITCHEN = [IF(chose('ch4_teo', 'confront'), KITCHEN_CONFRONT, KITCHEN_KEEP), {'selfswitch': ['A', True]}]
MRS_REYES_BUILT = ["Mrs Reyes: Marisol's down by the locks settling pier tolls again. Mind the floorboards—salt damp gets into everything."]
CELLAR_DOOR = [IF('pfm_has?(:CELLARKEY) || (%s && $game_variables[@@CH4_STEP] >= 5)' % chose('ch4_teo', 'report'),
                  [S('pbSEPlay("Door slide", 80, 80)'), {'transfer': {'map': 166, 'x': 13, 'y': 4, 'dir': 'down'}}],
                  ["The cellar door is barred from below."])]


def events_164():
    return [at(ev('Reyes kitchen (night)', page([]), page(KITCHEN, cond=V(4), trigger='autorun'), page([], cond=V(4, self='A')),
                  page([], cond=V(5))), 0, 0),
            at(ev('Marisol (kitchen)', page([]), page([P('MARISOL', 'neutral', "Gym's open at first light. Come and fight me.", '', 'Marisol (kitchen)')],
                                                     'MARISOL', 'left', cond=V(4)), page([], cond=V(5))), 7, 6)]   # off (4, 6): row 6 is the only way to the cellar door


def setpages_164():
    return {'Mrs Reyes': [page(MRS_REYES_BUILT, 'NPC 28', 'down'), page([], cond=V(4)),
                          page(["Mrs Reyes: He hasn't come home. He'll come home."], 'NPC 28', 'down', cond={'switch': 'CH4_TEO_MET', 'var': [STEP, 5]})],
            'Cellar door': [page(CELLAR_DOOR)]}


CELLAR_PHOTO = "two children on the Guild Mill's platform with a big man between them. On the back: \"Da, Mari, Teo. AF 291.\""
TEO_NOTE = "NOTE (pinned to the map): \"Sis — they'll come here first. Don't lie for me. Don't stop lying for me either. Love to Ma. — T.\""


def events_166():
    setup = [IF(chose('ch4_teo', 'report'),
                [S('pbSetSelfSwitch(%EV[Bereaved Lookout]%, "B", true)'), S('pbSetSelfSwitch(%EV[Bereaved Courier]%, "B", true)'),
                 S('pbSetSelfSwitch(%EV[Meridian Guard (cellar) 1]%, "B", true)'), S('pbSetSelfSwitch(%EV[Meridian Guard (cellar) 2]%, "B", true)')]),
             {'selfswitch': ['A', True]}]
    guard = lambda n, lines, d: at(ev('Meridian Guard (cellar) %d' % n, page([]), page(lines, SECURITY, d, cond={'self': 'B'})), *[(8, 4), (10, 4)][n - 1])
    return [at(ev('Cellar (by :ch4_teo)', page(setup, trigger='autorun'), page([], cond={'self': 'A'})), 0, 0),
            guard(1, [N('Meridian Guard', "Nothing here. Cleared out before we came. Somebody tipped them."),
                      N('Meridian Guard', "...Not you. You're the one who told us. Thanks again.")], 'down'),
            guard(2, [S('pbSEPlay("GUI storage put down", 70, 90)'), N('Meridian Guard', "Nothing here. Cleared out before we came. Somebody tipped them.")], 'left')]


def setpages_166():
    grunt = lambda lines, sheet, d, call: [
        page(lines + [IF(call, [{'selfswitch': ['A', True]}])], sheet, d),
        page([], cond={'self': 'A'}), page([], cond={'self': 'B'})]
    return {
        'Bereaved Lookout': grunt([N('Bereaved', "He said you'd come. He said you're all right."),
                                   N('Bereaved', "We're still not letting you through.")], GRUNT_M, 'right',
                                  'TrainerBattle.start(:HOLLOW_GRUNT_M, "Bereaved", 2)'),
        'Bereaved Courier': grunt([N('Bereaved', "Teo's gone south. Don't ask where.")], GRUNT_F, 'left',
                                  'TrainerBattle.start(:HOLLOW_GRUNT_F, "Bereaved", 2)'),
        'Framed photograph': [page([IF(chose('ch4_teo', 'report'), ["PHOTO (on the floor, boot-printed): " + CELLAR_PHOTO],
                                       ["PHOTO (on the forge's hood): " + CELLAR_PHOTO])])],
        'Hollow dispatch table': [page([IF(chose('ch4_teo', 'report'),
                                           ["Coils of copper wire and grey stencil paint, half boxed. Whatever was pinned here is gone."],
                                           [TEO_NOTE])])]}


# ===================================================================================================== 170 / 174 the Tidelock
GUIDE = [N('Gym Guide', "The Tidelock! Water-types, and the Water Surface field."),
         N('Gym Guide', "Electric and Grass do well here. Fire doesn't."),
         N('Gym Guide', "Fire never does, near a lock."),
         N('Gym Guide', "The puzzle's the lock itself."),
         N('Gym Guide', "Raise the water and anything loose drifts inland, till the end of the channel or a shut gate stops it."),
         N('Gym Guide', "Lower it and the chain winds the raft home. That's the whole job."),
         N('Gym Guide', "The Warden's been in since five. She's in a mood."),
         N('Gym Guide', "A GOOD mood, mind. For Marisol, a fight's a good mood.")]
MARISOL_GYM = [
    # the Warden's Pool: a lock basin full to the brim, timber galleries, a brass Meridian intake humming in the wall;
    # Marisol on the lock gate's walkway, sleeves rolled up, eyes red, grinning anyway
    S('pbSEPlay("Ring Glass Harmonic", 35, 60)'), MV('Marisol', ['turn_down']), {'wait': 16},
    IF(chose('ch4_teo', 'report'), [
        P('MARISOL', 'angry', "You told them his name. Right. I've thought about it all night.", '', 'Marisol'),
        N('Marisol', "I'd have done the same, maybe. If he weren't mine."),
        N('Marisol', "I'm not going to throw this to make you feel bad."),
        N('Marisol', "I'm going to win it to make ME feel better.")]),
    IF(chose('ch4_teo', 'keep_secret'), [
        P('MARISOL', 'smug', "You kept your mouth shut last night.", '', 'Marisol'),
        N('Marisol', "In Ebbmouth that's worth more than a badge."),
        N('Marisol', "You're still not getting one free.")]),
    IF(chose('ch4_teo', 'confront'), [
        P('MARISOL', 'smug', "You saw me at my worst last night.", '', 'Marisol'),
        N('Marisol', "Swearing at a kitchen table with a teapot full of keys."),
        N('Marisol', "Now come and see me at my best.")]),
    P('MARISOL', 'smug', "The Ebb runs both ways. Always has. Lately it can't decide.", '', 'Marisol'),
    N('Marisol', "My river, my rules."),
    N('Marisol', "Water lifts what floats and drowns what doesn't. So float, kid!"),
    IF('Prismfall.gym_battle(pfm_gym(:LEADER_MARISOL), double: false)', [
        P('MARISOL', 'happy', "...", '', 'Marisol'),
        N('Marisol', "HA! Tides take it, you rode it both ways!"),
        "You received the TIDETURN BADGE.",                         # before the award, which announces the new level cap
        S('Prismfall.award_badge(pfm_gym(:LEADER_MARISOL))'),
        # the Badge Case open, the badge beside the other two: the first note, the second, then a third, low, under both
        # (the story reboot, S195, has no badge case)
        IF(OLD_STORY, [
            S('pbSEPlay("Anim/HealBell", 70, 80); pbWait(0.5)\npbSEPlay("Anim/HealBell", 70, 95); pbWait(0.5)\n'
              'pbSEPlay("Anim/HealBell", 80, 55); pbWait(0.8)\npfm_flash(255, 240, 200, 10, 50)'), {'wait': 24},
            P('MARISOL', 'shocked', "...Your box is singing.", '', 'Marisol'),
            N('Marisol', "My da had a harmonium. Played three notes like that and called it a hymn."),
            N('Marisol', "Never went to chapel in his life.")]),
        S('pbReceiveItem(:TM03)'),
        P('MARISOL', 'happy', "Water Pulse. Hits like a wave, leaves 'em seasick.", '', 'Marisol'),
        N('Marisol', "And that badge is the Guild's word, and the Accord's, that Pokémon up to level forty will heed you."),
        IF(OLD_STORY, [N('Marisol', "Come up on the quay. I'm buying you an eel."),
                       N('Marisol', "I'm buying the whole quay an eel.")],
           [N('Marisol', "Towpath gate's open for you now. The Lock Road runs east, all the way to Lumen.")]),   # filler (Gemini): the reboot's pointer
        # the story reboot (S195) has no CH4_STEP: its Ebbmouth (story_reboot_ch3.py) moves on with the badge itself
        IF(OLD_STORY, [{'var': [STEP, 6]}]), {'selfswitch': ['A', True]},
        # up on the quay (Act I walk, 2026-12-04): the Race only runs north, so the Warden's Pool had no way back out
        {'se': 'Door exit'}, {'transfer': {'map': 160, 'x': 46, 'y': 14, 'dir': 'down'}}])]
MARISOL_RETRY = [P('MARISOL', 'happy', "Back in the water! That's the spirit. That's the ONLY spirit.", '', 'Marisol')]


def setpages_170():
    return {'Lock-keeper': [page(GUIDE, 'NPC 25', 'down')]}


def setpages_174():
    gym = [IF('pfm?(:ch4_gym3_tried)', MARISOL_RETRY + MARISOL_GYM[-1:], [S('pfm_set(:ch4_gym3_tried)')] + MARISOL_GYM)]
    # the pool's stair: down to the basins' north landing before the badge; after it, up the lock steps to the quay
    # (the Race only runs north: from the landing there is no way back across the basins)
    out = [page([{'se': 'Door exit'}, {'transfer': {'map': 173, 'x': 14, 'y': 4, 'dir': 'down'}}], trigger='touch'),
           page([{'comment': 'Condition: badges >= 3'}, {'se': 'Door exit'},          # Marisol's badge (CH4_STEP 6 came with it)
                 {'transfer': {'map': 160, 'x': 46, 'y': 14, 'dir': 'down'}}], trigger='touch')]
    return {'Marisol': [page(gym, 'MARISOL', 'down'),
                        page(["Marisol Reyes: Go on. The river's still running. For now."], 'MARISOL', 'down', cond={'self': 'A'})],
            'Back to the Basins': out}


# ===================================================================================================== writing the specs
def edit_at(spec_file, mid, xy, fields, tag=TAG):
    """set plain fields (a trainer event's intro / after) on the event at xy, keeping everything else"""
    path = os.path.join(SL.HERE, 'specs', spec_file)
    chunks = open(path, encoding='utf-8').read().split('\n---\n')
    for i, chunk in enumerate(chunks):
        doc = yaml.safe_load(chunk)
        if not doc or doc.get('id') != mid: continue
        evs = doc.get('events') or []
        e = next((e for e in evs if list(e.get('at') or []) == list(xy)), None)
        if e is None: raise SystemExit('story_ch4: no event at %r on map %d' % (xy, mid))
        # marked story_fields, not story: patch() drops events tagged `story` that the layer no longer makes
        if all(e.get(k) == v for k, v in fields.items()) and e.get('story_fields') == tag: return 0
        e.update(fields); e['story_fields'] = tag
        lines = chunk.split('\n')
        k = max(j for j, l in enumerate(lines) if l.startswith('events:'))
        chunks[i] = SL._events_chunk(lines, k, evs, i == len(chunks) - 1)   # keeps keys after `events:`
        open(path, 'w', encoding='utf-8').write('\n---\n'.join(chunks))
        return 1
    raise SystemExit('story_ch4: no map %d in %s' % (mid, spec_file))


def main():
    events = {577: events_577(), 570: events_570(), 571: events_571(), 573: events_573(), 562: events_562(),
              561: events_561(), 160: events_160_day() + events_160_night(), 167: events_167(), 161: events_161(),
              164: events_164(), 166: events_166()}
    for mid, evs in sorted(events.items()):
        print('map %d: %d events' % (mid, SL.patch(FILES[mid], mid, evs, None, TAG)))
    sets = {566: setpages_566(), 577: setpages_577(), 570: setpages_570(), 574: setpages_574(), 575: setpages_575(),
            578: setpages_578(), 160: setpages_160_day(), 161: setpages_161(), 164: setpages_164(), 166: setpages_166(),
            170: setpages_170(), 174: setpages_174()}
    for mid, table in sorted(sets.items()):
        for name, pages in table.items():
            n = SL.set_pages(FILES[mid], mid, name, pages, TAG)
            if not n and not any(e.get('name') == name for e in spec_events(mid)):
                raise SystemExit('story_ch4: no event %r on map %d' % (name, mid))
            print('map %d: %-28s %d changed' % (mid, name, n))
    print('map 577: Hrodgar %d changed' % edit_at(FILES[577], 577, (37, 16), HRODGAR))
    print('map 580: To Ebbmouth %d changed' % sum(edit_at(FILES[580], 580, (0, y), SEAM_580) for y in range(42, 47)))
    # the built K2 at (11, 7): retired (Kestrel stands in the road's real gap now)
    print('map 561: built K2 %d changed' % SL.set_pages_at(FILES[561], 561, (11, 7), [page([])], TAG, name='Kestrel (built K2, retired)'))


def spec_events(mid):
    for d in yaml.safe_load_all(open(os.path.join(SL.HERE, 'specs', FILES[mid]), encoding='utf-8')):
        if d and d.get('id') == mid: return d.get('events') or []
    return []


if __name__ == '__main__':
    main()
