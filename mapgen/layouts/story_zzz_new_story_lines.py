"""The old story's lines, off the maps the new one shares with it (Claude, 2026-12-24).

Reuben, 2026-12-19: "we should make it so that none of the old fights and plot points are relevant for the story now".
Core 057 took the old fights, scenes and cast off. Their signs, screens, passers-by and murals were still up:
Sovereign Valen dying in the palace, a trial at Lucent, Voss on the screens, "you're the missing piece" under Aurelia, and a
fishwife on the first pier asking about your tint. Found by tools/harness/run_new_story_text.rb, which plays a new save's
state through all twenty chapters and reads what each event says; it fails if any of this comes back.

What it writes stays inside PROPOSAL.md 1 and 2: Arceus wove a Jewel out of seventeen Plates and lent it, the rulers wouldn't
give it back, broke it and hid the pieces; Normal has no Plate; nobody is born special; the Festival is where you earn the
right to be heard. The Glassfall, ten years ago, stays a thing that happened and nobody has explained.
Every line is a stand-in for Gemini to better (REVIEW 45). The scenes that go are in tools/audit/reboot_retire.py (SCENES).

  SUB   {map: {event name or its start: [(old words, new words or None)]}}   old words are found inside any string of the
        event, scripts included; None takes the whole message away. Each must be there, or its new words must be already.
  PAGES {(map, event): commands}   the event says only this now
  MORE  {(map, event or start*): [pages]}   pages on top of the event's own, for something that waited for a step of the old story and so
        never came: Waterfall's licence, the Super Rod, Garret's fight, the dive to Aurelia, the Stormwatch lift, the
        Undersands ('copy': that page's commands; 'like': that whole page, under the new condition)
  LOCK, FULL, NEW   a door's lock; every page of an event; events the map never had

Run last, after any layer or layout that rebuilds one of these specs:
    python3 -I layouts/story_zzz_new_story_lines.py && python3 -I build.py --no-preview $(python3 -I layouts/story_zzz_new_story_lines.py --maps)
"""
import copy
import glob
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yaml  # noqa: E402
import storylayer as SL  # noqa: E402

SPECS = os.path.join(SL.HERE, 'specs')
CH = lambda n: '$game_variables[102].to_i >= %d' % n
IF = lambda cond, then, other=(): {'if': cond, 'then': list(then), 'else': list(other)}

NO_RING = '\n(During Festival week, the plinth stands empty while its Plate rests in the Concordance Ring.)'
SCREEN = [('◆ TRIBUNAL DOCKET ◆ — The People of Velmora & The Accord v. Rowan Ashby, Warden of the Meadow Plate.',
           '◆ TODAY IN THE GLASS COURT ◆ The matter of a boundary wall and its reflection. Third day.')]
TINT_GATE = [('Papers and tint. Hand on the plate.', 'Papers out. One at a time.')]

THAW = ('$game_switches[128]', '$game_switches[128] || $game_variables[107].to_i >= 1')
THAW_NAME = ('$game_switches[@@CH11_THAW]', '$game_switches[@@CH11_THAW] || $game_variables[107].to_i >= 1')

CRADLE = ('An empty marble-and-gold cradle waiting for the Opening Ceremony.', 'An empty marble-and-gold cradle.')   # it said so after the credits too

SUB = {
    # Glide Cycles only gave the Bicycle for the old Gala's invitation, which a new save never gets: no Bicycle at all.
    # A new save gets it once it has been up the Spire to the Exhibition preview (Chapter 4, step 1). The two lines are
    # stand-ins that fit both stories (Gemini).
    187: {'Shopkeeper': [('pfm_has?(:GALAINVITATION) && !$bag.has?(:BICYCLE)',
                          '(pfm_has?(:GALAINVITATION) || ($game_switches[195] && $game_variables[153] >= 1)) && !$bag.has?(:BICYCLE)'),
                         # Gemini's lines (2026-12-25, PROPOSAL "battlebacks-voice-and-act1-polish" 3.2); the first pair of each takes my stand-in of the day before
                         ("An Exhibition guest! You ride free. Here you go!", "Been up to the Spire preview, have you? Say no more—Exhibition guests ride off my floor free. Roll it out and ring the bell!"),
                         ("An Exhibition pass! Director Orin's guests ride free. Here you go!", "Been up to the Spire preview, have you? Say no more—Exhibition guests ride off my floor free. Roll it out and ring the bell!"),
                         ("It's for Exhibition guests. Come back once you've been up the Spire and we'll talk.", "These brass frames are reserved for Exhibition guests this week. Ride the lift up the Spire, see the preview, then come back and we'll fit you to a frame."),
                         ("Come back with an invitation and we'll talk.", "These brass frames are reserved for Exhibition guests this week. Ride the lift up the Spire, see the preview, then come back and we'll fit you to a frame.")]},
    # ---- Act I and II -------------------------------------------------------------------------------------------------
    100: {'Fishwife': [("The ferry child! Is it true you've no tint at all?", 'You came in on the ferry! Are you here for a Pokémon? Everybody who looks like that is here for a Pokémon.'),
                       ('Let me see your eyes. ...Huh. Like rain.', 'Go and see Larch before she talks herself hoarse. She starts at breakfast.')],
          'Twin ': [("We're the same tint!", "We're the same age!")]},
    107: {"Dockmaster's ledger": [('AF 290, night crossing, unscheduled. Capt. Morrow. Two passengers, one a child. Fare: paid in kind.',
                                   'AF 299, night crossing, unscheduled. Capt. Morrow. Six crates, no names on them. Fare: paid in full, in advance.')]},
    108: {'Customs officer': [("Meridian Concord customs. Hold still for the Imprint scan... that's odd.", 'Festival traffic only this week. Anything to declare? No. Nobody ever has.')],
          'Meridian tech': [("The scanner's calibrated. If it says NULL, you are NULL.", "I read tides for the Directorate. You'd be surprised how little a tide wants to be read.")]},
    140: {'Fishwife': [("You've no tint at all? In Saltmere that's barely worth gossip.", 'Off the ferry, are you? In Saltmere that\'s barely worth gossip.'),
                       ("We're all Blank here. You're just Blanker.", "There's no Plate under this town and there never was. We manage.")]},
    199: {'East Conduit Console': [('AUTHORIZATION: VOSS / STRADE', 'AUTHORIZATION: VEY / STRADE')]},
    207: {'Mural I ': [('one hand raised as if weighing the sky itself', 'one hand held out, palm up, as if somebody had promised him something')],
          'Mural II ': [('Two colossi tearing at the land — one red from the earth, one blue from the sea — along a western coastline that is now Ossaria\'s Dry Tide. Tiny armies hold golden chains between them.',
                         "A wheel of light coming down over a bare coast that is now Ossaria's Dry Tide. The king is on his knees. Something bright is being put into his hands.")],
          'Mural III ': [('A towering beast ringed in eighteen coloured lights, bound by a chain of eighteen golden locks held by the golden king. Along the stone frame runs a line of Unown script — one single glyph chiseled blank.',
                          'The bright thing by itself, as big as the wall: seventeen colours in a ring around one blank stone. Along the frame runs a line of Unown script, with one glyph chiseled off.')],
          'Mural IV ': [("Eighteen sandstone slabs raised around Duneholt's well after the golden city tipped into the sea.",
                         'Seventeen riders leaving a golden city by seventeen roads, each with a hand inside their coat. Behind them the city is tipping into the sea.')]},
    214: {'Dry Sinkwell East (Ch14)': [('since Chapter 6', 'since the spring')]},
    220: {'Zara': [("Whoa — alright, null-kid, you've got serious bite!", "Whoa, alright, topsider, you've got serious bite!")]},
    260: {'Six-Fingers Ottoline': [('come back when your badge case sings loud enough.', "come back when you've got enough badges to rattle.")]},
    261: {'Mandate scanner arch': [("Meridian is glad you're safe.", "The Directorate is glad you're safe.")]},
    281: {'Mandate scanner arch': [("Meridian is glad you're safe.", "The Directorate is glad you're safe.")]},
    263: {'Garret': [('Walked out of a puddle in the lower shafts when that Conclave glass burst. Looking for my sister — Eden.', 'Walked out of a puddle in the lower shafts a week back. Looking for my sister. Eden.'),
                     ('pbReceiveItem(:LUCARIONITE)', 'pbReceiveItem(:FOCUSSASH)')],        # the stone is the Memory Kata's prize, and there's no Ring before Chapter 16 (a Focus Sash since the item curve, 12-25: an Expert Belt is a 13-badge item)
          'Pit Announcer': [('EIGHTEEN BANNERS ON THE NORTH DAIS FOR THE CONCLAVE, AND', 'EIGHTEEN BANNERS ON THE NORTH DAIS FOR EIGHTEEN WARDENS, AND')],
          'Pit Historian': [("one for every Warden's Plate in Velmora", 'one for every Gym on the circuit'),
                            ("Ironreach hasn't hosted a full Conclave in a hundred and four years.", "Ironreach hasn't had all eighteen Wardens in it for a hundred and four years.")],
          'Conclave Dais Plaque West': [("THE CONCLAVE OF AF 300 — 'Eighteen Plates, eighteen Wardens, one hole in the ground.'", "ALL EIGHTEEN IN ONE ROOM, AF 196. 'Eighteen Wardens, one hole in the ground.'")]},
    294: {'Thornguard Sentinel': [("...You're the one from Ironreach, aren't you? Her Majesty left instructions to let you pass.", '...Her Majesty left instructions to let challengers pass.')]},
    295: {'Evergreen prior': [('Eighteen windows for eighteen Plates. The nineteenth pane is clear, and we do not say why.', 'Eighteen windows. Seventeen have a colour in them. The last one is clear, and we do not say why.')]},
    296: {'Rootward Laundress': [('...After what came out at Ironreach, even the root-pickers down here say old Rowan understood that much: everything that grows has to be allowed to die.',
                                  'Even the root-pickers down here know that much. Everything that grows has to be allowed to die.')]},
    528: {'The Saltmere Beacon': [("The Blank Plate's under there somewhere. Nothing strange ever happens in Saltmere. No Bleed, no glowing rivers, nothing.",
                                   "There isn't a Plate under it. There never was. Nothing strange ever happens in Saltmere. No Bleed, no glowing rivers, nothing.")]},
    # the Matriarch: you don't drain her, you find the thread the rest hangs from
    593: {'Hoarding: Festival': [('EIGHTEEN PLATES. ONE CHAMPION.', 'EIGHTEEN BADGES. ONE CHAMPION.')]},
    # Cocoonfall Hollow on a new save: you go in alone. The old escort (Juno and Tamsin at the Veil) and their goodbye on
    # the way out are the old Chapter 3's (Kestrel, the Pageant, forty eggs for Uncle Rowan).
    525: {'Crystal silk': [('pf_choice(:ch2_tamsin)', 'pf_choice(:ch2_tamsin) || pfm_has?(:MOTHERLOOMSSHUTTLE)'),
                           ("$game_self_switches[[548, 0, 'ESCORT']] = true", "$game_self_switches[[548, 0, 'ESCORT']] = true if !$game_switches[195]")],
          'Glassed Masquerain': [('WildBattle.start(:MASQUERAIN, 19)', 'WildBattle.start(:MASQUERAIN, 31)')]},
    578: {'Stantler stag': [('WildBattle.start(:STANTLER, 19)', 'WildBattle.start(:STANTLER, 31)')]},
    # levels from when these were the first chapter's side rooms: the grass beside them is 23 to 26 now
    541: {'Ring Boss': [('WildBattle.start(:CRABRAWLER, 15)', 'WildBattle.start(:CRABRAWLER, 23)'), ('WildBattle.start(:CRABRAWLER, 16)', 'WildBattle.start(:CRABRAWLER, 24)')]},
    546: {'Scene 1': [('WildBattle.start(:GASTLY, 13)', 'WildBattle.start(:GASTLY, 23)')], 'Scene 2': [('WildBattle.start(:MISDREAVUS, 13)', 'WildBattle.start(:MISDREAVUS, 23)')],
          'Scene 3': [('WildBattle.start(:DUSKULL, 13)', 'WildBattle.start(:DUSKULL, 23)')]},
    547: {'Greavard': [('WildBattle.start(:GREAVARD, 16)', 'WildBattle.start(:GREAVARD, 24)')]},
    548: {'Veil': [("$game_self_switches[[548, 0, 'OUTRO']]", "$game_self_switches[[548, 0, 'OUTRO']] || $game_switches[195]"),
                   # the line that throws OUTRO holds the same words: put it back as it was (keep this pair second)
                   ("$game_self_switches[[548, 0, 'OUTRO']] || $game_switches[195] = true", "$game_self_switches[[548, 0, 'OUTRO']] = true")],
          # her old line back as it was: she isn't there on a new save
          'Tamsin': [("It never opened for me. It's her shuttle, and it opened for you. Gran would have had words for that.", "I can't cross it. Nobody can. ...Except you, apparently. Gran would have had words for that.")],
          'Glass Matriarch': [('Put your hand on it. Make it stop.', 'Cut the thread it hangs from. Make it stop.'),
                              ('You press your palm to its crystal side.', "Under the nest there's one thread of glass that all the others hang from. You cut it."),
                              ('Something goes out of it, like water down a drain. Through you. To nowhere.', None)]},
    831: {'Wayfarer Notice Board': [('WAYSTATION BOARD — Act IV Notices:', 'WAYSTATION BOARD. THIS WEEK:')]},
    612: {'Directorate Checkpoint Officer': TINT_GATE, 'Checkpoint Brass Barrier': TINT_GATE,
          'Mandate Guardhouse Door': [('tint-scanner logs', 'passenger logs')],
          'Mainline Rail Gate': [('Present your tint-clearance', 'Present your papers')],
          'Queued Drover': [("they still haven't stamped my tint-slip", "they still haven't stamped my slip")],
          'Queued Pedlar': [('brass barriers and tint-plates at every gantry', 'brass barriers at every gantry')]},
    624: {'Mural I ': [('one hand raised as if weighing the sky itself', 'one hand held out, palm up, as if somebody had promised him something')],
          'Mural II ': [('Two titans tearing at the land: one red, rising out of the earth with fire in its back; one blue, rising out of the sea with the tide in its arms. Between them, the king\'s armies, very small, holding chains.',
                         'Bare rock, and a wheel of light coming down over it. The king is on his knees, very small. Something bright is being put into his hands. Behind him people are already planting things.'),
                        ('Two titans tearing at the land — one red rising out of the earth with fire in its back, one blue rising out of the sea with the tide in its arms. Between them, tiny armies hold golden chains along what is now Ossaria\'s western Dry Tide.',
                         'Bare rock, and a wheel of light coming down over it. The king is on his knees, very small. Something bright is being put into his hands. Behind him people are already planting things.')],
          'Mural III ': [('A great beast with a ring of eighteen lights round its body, radiant, enormous, and round it a chain: eighteen golden locks, one on each light. The king\'s tiny figure holds the end of the chain.',
                          'Green hills, orchards, boats. The wheel of light has come back, and it is waiting. The king is on his throne with the bright thing in his lap, and he is looking the other way.'),
                         ('A great beast ringed by eighteen coloured lights, bound in a chain of eighteen golden locks held by the tiny figure of the golden king.',
                          'Green hills, orchards, boats. The wheel of light has come back, and it is waiting. The king is on his throne with the bright thing in his lap, and he is looking the other way.')],
          'Mural IV ': [('The beast breaking apart. The eighteen lights falling out of it like rain, each one a different colour. Under them, the golden city tipping into the sea, towers first.',
                         'The bright thing breaking under a hammer. Seventeen pieces, each one a different colour, and seventeen riders waiting for them. Under it all, the golden city tipping into the sea, towers first.'),
                        ('The great beast breaking apart — eighteen lights falling out of it like coloured rain while the golden city tips towers-first into the sea.',
                         'The bright thing breaking under a hammer. Seventeen pieces, each one a different colour, and seventeen riders waiting for them, while the golden city tips towers-first into the sea.')]},
    # ---- Act III ------------------------------------------------------------------------------------------------------
    303: {'Gate Skald': [('if $game_switches[128]\n', 'if $game_switches[128] || $game_variables[107].to_i >= 1\n')],
          'Icewall Captain': [('$game_variables[132] >= 7 || $game_switches[128]', '$game_variables[107].to_i >= 1')]},
    308: {'South to Ice Vault Depths ': [THAW_NAME]},
    323: {'Sky-River Guide Master': [('$game_variables[@@CH12_STEP].to_i < 8', '!$game_switches[195] && $game_variables[@@CH12_STEP].to_i < 8')]},
    324: {'Stormwatch Spire Lift': [('$game_variables[@@CH12_STEP] < 5', '($game_switches[195] ? $game_variables[102].to_i < 12 : $game_variables[@@CH12_STEP] < 5)')]},
    340: {'Warden Kaito (Marrowgate Reveal)': [('Kaito: Ten years ago at Marrowgate,', 'Kaito: Fifteen years ago at Marrowgate,')],   # AF 285, on the plaque in the Iron Pit
          'Fellows Tower Plaque': [('Closed during the Accord Tribunal.', 'Closed to visitors.')],
          'Observatory Apprentice': [("Wardens' carriages have been rolling in all morning!", "it's the only building in Lucent that looks the same either way up!")]},
    341: {'Accord Broadcast Screen': [('Lucent Athenaeum Tribunal convenes in the Glass Court (Tribunal Ward, east).', 'The Glass Court (Tribunal Ward, east) sits at ten.')],
          'Accord Coachman': [("Drove the Wardens' delegation straight up from the Crown Road. The Tribunal Ward east of here is packed wall-to-wall with lawyers and press.",
                               'Drove a party straight up from the Crown Road. Not one of them said a word the whole way. You notice, when it\'s that sort of quiet.'),
                              (" before tomorrow's session,", ',')]},
    343: {'Accord Broadcast Screen': SCREEN,
          'Glass Court Rotunda Doors': [('Presiding: Sovereign Valen. Hosting: Provost Ilsa Marr.', 'Presiding: Provost Ilsa Marr.')],
          'Glass Court Docket Board': [("1. Swearing of Witnesses · 2. Wardens' Record · 3. Unimprinted Testimony · 4. Evening Sentencing.", '1. A boundary wall. 2. The same wall, reflected. 3. Lunch.')],
          'Meridian Lawyer': [('Meridian Lawyer: Director Voss values transparency above all things — provided it stays within Meridian\'s charter.',
                               'Directorate Counsel: The Director values transparency above all things. He asks only that it come through me first.')]},
    344: {'Brass Orrery Pedestal': [('BRASS ORRERY OF THE EIGHTEEN PLATES — Slowly counter-rotating; its central clear-glass ring has a hairline crack.', 'BRASS ORRERY OF THE SEVENTEEN PLATES. It turns slowly. There is a gap where an eighteenth ring would sit.')]},
    345: {'Concordance Original Vitrine': [('Eighteen Plates bound under one clear stone, inked', 'Seventeen Plates, and who was to keep each of them, inked')]},
    347: {'Veiled Synod Sentry West': [('Archseer Imre Dask and the ring of Synod seats await at the far end inside the Veiled Throne.',
                                        "The six Synod seats are at the far end, inside the Veiled Throne. The Archseer isn't sitting today. His reflection's out here, if you want a word with that.")]},
    348: {'Synod Glass-Keeper': [("Archseer Dask says the Glass hasn't been this thin since AF 290.", "Archseer Dask says the Glass hasn't been this thin in his lifetime.")],
          'Synod Novice Orin': [('Novice Orin: Archseer Imre Dask and the Veiled Synod hold court', 'Novice Ivo: The Veiled Synod holds court'), ('Novice Orin: ...Tell me', 'Novice Ivo: ...Tell me')]},
    349: {'Court Herald': [('Speak plainly before Archseer Imre Dask and the six Elders of the Synod.', "The Archseer isn't sitting today. Speak plainly to the six Elders anyway.")]},
    # ---- Act IV -------------------------------------------------------------------------------------------------------
    363: {'Medic Wenlow': [("Wenlow: Doctor Corvin's... away. I'm in charge! Of everything. I've read the book twice. The second time I understood about half.",
                            "Wenlow: Doctor Corvin sent me up with the blankets. I'm in charge! Of the blankets. There's two hundred. I've counted them twice, and the second time there were more.")]},
    380: {'Lantern-Priest Maren': [("Since the Fault they've started", "Since the tremors they've started")], 'Synod Lantern-Priest': [('every dusk since the Fault,', 'every dusk since the tremors,')]},
    383: {'Nursery Model Ferry': [('(pfm_get(:vane_step).to_i >= 3', '($game_switches[195] || pfm_get(:vane_step).to_i >= 3')]},   # a Sliver nobody could pick up
    381: {'Dispatch Monitor': [('have grown louder since the Fault.', 'have grown louder since the tremors.')]},
    394: {'Return Bell Shortcut': [('Rush to Living Nave (391 — Kestrel!)', 'Go down to the Living Nave')]},
    400: {'Shift Foreman': [('Aurelian Voss? Man pays on time.', 'The Director? Man pays on time.')]},
    403: {'Hull Riveter': [("what Voss is building, long as the cheque clears", "what they're building, long as the cheque clears")]},
    421: {'Lantern Runner': [('When the Fault drained the Sump last night,', 'When the tremors drained the Sump,')]},
    420: {'Gate to The Throat': [("swallowing the Sump toward Act V's Blind Road", 'swallowing the Sump on its way to the Blind Road')]},
    423: {'Zara': [('Yo, null-kid! Heard you', 'Yo, topsider! Heard you')],
          'Mother Gutter (Ledger)': [('Battle Sump Baron Mother Gutter (Lv. 71-73, Corrosive Mire) to close her ledger?', 'Battle Mother Gutter on the Corrosive Mire to close her ledger?')],
          'Rumour Vendor': [('after the Fault shook the Sump', 'after the tremors shook the Sump')]},
    424: {'Skiff Pilot': [('Half the Sump drained through the Fault last night.', 'Half the Sump drained away in the tremors.')],
          'Sahar Ostrand (Dive Barge)': [('step = $game_variables[138].to_i\n', 'step = $game_variables[138].to_i\nstep = 5 if $game_switches[195] && step < 5 && (pfm_gym_won?(:LEADER_NYX) rescue false)\n'),
                                         ("Princess Maren didn't steal the Crown to rule — she pulled the splinter free so no king could bind the sky again.",
                                          "Princess Maren didn't take the seventeen to keep them. She took them so that nobody else could.")]},
    429: {'Mosaic I:': [('Grey fields under a silent sky, and a king forging a golden chain to drag the two weathers down.', 'Bare rock under a silent sky, and a king with both hands held up, asking.')],
          'Mosaic II:': [('Eighteen white-robed Choir singers raising one chord until the golden chain shatters — and the city sinks beneath green water.',
                          'Seventeen riders leaving a golden city by seventeen gates, and the city going down behind them into green water.')],
          'Mosaic III:': [('A young princess in a torn crown lifting a colorless splinter from the wreck of a golden hand.', 'A young princess in a torn crown, kneeling in the wreck with both hands open. There is nothing in them.')],
          'Mosaic IV:': [("'No crown may bind what broke itself to set the land free.'", "'It was lent.'")]},
    432: {'Trainer(2)': [("Left the Hollow for Nyx's New Moon court", "Left the Directorate for Nyx's New Moon court")]},
    440: {'Lantern-Moth Vendor': [('Something rare for the colorless walker?', 'Something rare for a long walker?'), ("the true answer to your mother's final question?", "the true answer to the last thing you wondered before you fell asleep?")]},
    # you can keep Gerald: he used to stay behind as a pouch of Silver Powder
    682: {'Gerald (Queen': [("Return Gerald to Queen Maelis? (No = Keep Gerald's favour)", 'Return Gerald to Queen Maelis? (No: he stays with you.)'),
                            ('pbReceiveItem(:SILVERPOWDER)', 'pf_event_gift(:EL_GERALD)')]},
    634: {'Ironway Ford Sign': [('to 661 The Ironway', 'to The Ironway')]},
    748: {'First Zygarde Core': [("It chimes softly against the splinter in your chest, recording the Fault's tremor across every Plate in Velmora, and joins your pack.",
                                  'It chimes once, softly, as if it had been counting, and joins your pack.')],
          'Synod Sky-Surveyor': [('When the Fault cracked the Speculum,', 'When the tremors cracked the Speculum,')]},
    751: {'Verdigris Circular Board': [("JUNO: LUCENT BY THE MERE. TRIBUNAL IN FIVE DAYS. I'VE WRITTEN THE SPEECH ELEVEN TIMES.", "JUNO: DID EVERYBODY FEEL THAT. PLEASE ANSWER EVEN IF YOU DIDN'T FEEL IT."), ('KAITO: Stop at ten.', 'KAITO: Felt it.')]},
    756: {'Glassfall Scar Memorial Stele': [('\n(Your scar aches softly as you gaze up at the crystal seam.)', '\nNobody has ever said why.')]},
    780: {'Darkglass Headframe Notice': [('(A warm Lantern Hollow lantern hangs defiantly on the nail.)', '(Somebody has hung a lit lantern on the nail, right over the word CLOSED.)')]},
    784: {'Directorate Officer Grane': [('Halt! Darkglass Mine is under Meridian Directorate cordon! Director Marchetti went down to the lower shaft after Professor Larch — nobody follows!',
                                         'Halt! Darkglass Mine is under Directorate cordon! The bores are running in the lower shaft, and nobody goes down till they stop!')]},
    785: {'Darkglass Vault Fuse Box B': [(' — Professor Larch and Director Marchetti are just ahead!', '. The bores are very loud from here.')],
          'Directorate Officer Tull': [('Nobody reaches the Darkglass Gallery while Director Marchetti takes Professor Larch into custody!', "Nobody reaches the Darkglass Gallery till that Plate's out of the rock!")],
          'Hollow Scout (Aid Camp)': [('Hollow Scout: Thistle held the main lift-shaft above — Larch is pinned in the North Gallery! Let me patch your team up before you face Marchetti!',
                                       "Bastian's Runner: Bastian's got the lifts, and he won't let go of them. He sent me down with this. Let me patch your team up before you go any further."),
                                      ('at the Hollow Aid Crate?', 'at the aid crate?'), ('Hollow Scout: Cut the West Relay', "Bastian's Runner: Cut the West Relay")]},
    810: {'Bone-Carter Waystation Runner (Rest Camp)': [('$game_variables[140].to_i >= 5', '$game_variables[122].to_i >= 4')]},
    820: {'Lift-Hand Baz': [('rattling loose from the Fault', 'rattling loose from the tremors')],
          'Hollow Medic Ivy': [("Good — you're with the ferry kid, aren't you? Hurry down through the Drownings. Mother Gutter's holding the stair.", "Good, you're not. Hurry down through the Drownings. Nyx's people are holding the stair.")]},
    # the Accord's opinion of you isn't kept in this story: sixteen badges is a standing
    821: {'Coastwatch Archive Door': [('if acc >= 4\n', 'if acc >= 4 || ($game_switches[195] && $player.badge_count >= 16)\n')]},
    825: {'Floodgate Sluice 1': [('into 824 Drowned Spires', 'into the Drowned Spires')], 'Floodgate Sluice 3': [('into 824 Drowned Spires', 'into the Drowned Spires')],
          'The Calloway Iron Door': [(': the Calloway family secret Nyx sold to Voss.', '. The Calloways never told anybody about it.')]},
    826: {'Mural I ': [('The fields of Velmora grey under an empty sky, the people starving. Sahar traces the inscription quietly.', 'Bare rock under an empty sky, and thin people looking up at it.')],
          'Mural II ': [('A red giant and a blue giant under a king holding a gold chain, the land torn between flood and drought. \\\\pf[SAHAR,shocked]Sahar: \\"The red one and the blue one. Duneholt\'s glyphs. Isenmar\'s sea. It was *him*.\\"',
                         'A wheel of light, very low. A king on his knees under it, with something bright being put into his hands. He is crying.')],
          'Mural III ': [('A god of every colour, kneeling, bound in gold links beneath the same crowned king.', 'The same fields, green, and full of people. The same king, older, on a gold throne. The bright thing is in his lap and he has both arms round it.')],
          'Mural IV ': [('Eighteen figures in Choir white singing in unison, the bound god raising its head to listen.', 'The wheel of light has come back. It is waiting. Everybody in the picture is looking at something else.')],
          'Mural V ': [('The colours flying out of the god in eighteen blazing arcs as the golden capital of Aurelia collapses into the sea.', 'The bright thing in seventeen pieces, and seventeen riders going seventeen ways, as the golden capital of Aurelia slides into the sea.')],
          'Mural VI ': [('A girl in a torn crown kneeling in the wreck of a golden hand, pulling out a splinter of no colour at all. \\\\pf[SAHAR,neutral]Sahar: \\"Princess Maren.\\"', 'A girl in a torn crown kneeling in the wreck of a golden hand. Both of hers are open, and there is nothing in them. The painter has written PRINCESS MAREN underneath, and then, smaller: she asked.')],
          'The Gilded Throne': [("Don't touch anything gold. *Anything*. Please.", None), ("I mean it more than I've ever meant anything.", None)]},
    832: {'Cordon Engineer': [('Only an Unimprinted trainer can walk straight through.', "You'd want a strong team and a good reason. I've got a suit and a clipboard.")]},
    838: {'Secret Articles Original': [('bearing eighteen painted seals and one blank circle in the center: "Article XIX — One in Keeping."', 'bearing seventeen painted seals, and one place left blank: "Article XVIII. To be given back."')],
          'NW Founding Ledger Stele': [("Eighteen Kingdoms, eighteen Wardens, one Sovereign to bear the Choir's chord.", 'Eighteen towns, eighteen Wardens, one Sovereign to answer for it.')],
          'NE Coastwatch Vault Log': [('following the Lucent Fault.', 'since the tremors.')],
          'West Oilskin Ledger Table': [('"Crystallization complete."', '"Asked. Not returned."')]},
    # ---- Act V --------------------------------------------------------------------------------------------------------
    480: {'Isenmar Pilgrim': [('at least until someone wins the Boon.', 'at least until the bracket goes up.')]},
    481: {'Accord Chronicler': [('Each banner honours one of the eighteen Plates and its Warden.', 'Each banner honours one of the eighteen Gyms and its Warden.')]},
    482: {'East Gatehouse Watch': [(' White for release, grey for refusal.', '')]},
    483: {'Basilica Chapterhouse': [('Record books of every Tuning since AF 0', 'Record books of every Festival since AF 0')]},
    484: {'Cantor Anselm': [('and one clear pane in the centre for the Unimprinted.', "and one clear pane in the centre. Nobody's ever told me who that's for.")]},
    485: {'Tomb of Princess Maren': [("She broke her father's Gilded Chain, raised the Concordance Ring, and authored the Hymn of Return so one day a bearer might give the sky back freely.",
                                      "She opened her father's vault, signed the Concordance, and wrote the Hymn of Return, so that one day somebody might give it back.")],
          'Maren Epitaph': [('The Boon was my bribe to the kings — a reward grand enough that the strongest soul in Velmora would volunteer to carry a weight that shortens every life it touches.',
                             'The Festival was my bribe to the kings. Once in ten years, whoever wins it may stand in front of all of you and be listened to. I could not get them to agree to more.')],
          'Second Sovereign Tomb': [('Bore the Crown six times. His right hand turned to clear prism glass before his fiftieth year.', 'Opened six Festivals. Was asked at every one of them when it would be given back, and said soon.')],
          'Fifth Sovereign Tomb': [('and forbade the Choir from singing the third verse until an Unimprinted walked.', 'and forbade the Choir to sing the third verse.')],
          'Old Wardens Cenotaph': [('Eighteen hands carried eighteen shards away from drowned Aurelia so no single throne could forge the Chain again.',
                                    'Seventeen of them carried a Plate away from drowned Aurelia, so that no single throne could hold them all again. The eighteenth went home with empty hands and was made a Warden anyway.')],
          'Unmarked Vigil Stone': [('has kept a taper lit here long after the Choir sealed the AF 290 records', 'has kept a taper lit here for a long time')],
          'Crypt Keeper': [('Look closely at the dates on their stones — the Blessing never gave anyone a long life.', "Valen was the last, and he isn't down here. The Council never could agree on the stone. They've not agreed on another Sovereign, either.")]},
    486: {'Accord Palace Entrance Hall': [('the royal banquet', 'the Festival banquet')], 'Accord Pavilion Plaque': [('before each Tuning', 'before each Festival')]},
    487: {'Sovereign Seat': [('ten generations of crystal-marked hands', 'ten generations of hands')]},
    488: dict({'Plate %d (' % n: [(NO_RING, '')] for n in range(2, 19) if n not in (4, 10)}, **{
        'Plate 1 (': [('THE BLANK PLATE (Normal)', 'NORMAL'), ('Kept beneath the Pell Playhouse stage. Its uncoloured resonance amplifies every voice that dares stand in the spotlight.' + NO_RING, 'The card has never had anything else written on it.')],
        'Plate 4 (': [('Cracked in AF 290 and cradled in steel ever since; its', 'Kept in a steel cradle under the Spire; its'), (NO_RING, '')],
        'Plate 10 (': [('Anchored the northern glacier above Rimeholt until the Lattice overdraw brought the Thaw.', 'Kept under Lake Rime, where the ice never melted and nobody liked to ask why.'), (NO_RING, '')],
        'Legend Plate Vitrine': [('Eighteen Plates stand around the wheel. The nineteenth splinter belongs to the Crown — and to the bearer who hears it answer.', 'Seventeen Plates stand around the wheel. This is what they were taken out of.'),
                                 ('Eighteen Plates returned to the sky; the nineteenth space holds only memory.', 'This case is kept empty on purpose.'),
                                 ("Empty crystal velvet where the Sovereign's Crown once rested between decades.", 'A golden cradle with new velvet in it, and nothing on the velvet.')],
        'Accord Historian': [("Eighteen Plates make a ring, yet the wheel in Princess Maren's oldest frescoes always had a nineteenth hollow right at the heart.", 'Every plinth in the room is turned to face it. Whatever the seventeen were taken out of, it went there.')]}),
    434: {"Nyx's Ledger": [('Your Own File (unlocks East Lore Strongbox)', 'The Crucible File (unlocks East Lore Strongbox)')]},
    489: {'Glassfall Memorial Cenotaph': [('the forty who stood beneath the broken Crown', 'the forty who were standing on the wall that night')], 'Vesper': [('We all lost everything the year the Crown broke.', 'We all lost everything the night of the Glassfall.')]},
    490: {'Tunnel Herald': [('lies the Altar Stage and the Concordance Ring.', 'lies the Altar Stage.')]},
    491: dict({'Pylon %d' % n: [('Plate Plate — ', 'Plate — '), CRADLE] for n in range(2, 19)}, **{'Pylon 1': [('(Blank Plate Plate — Dorian)', '(Normal — Dorian)'), CRADLE]}),
    492: {'Accord Treaty Plaque': [('Eighth signatory added, Fallmorn AF 301: the Free Commonwealth of Nadir.', 'All seven signatories confirmed, AF 301. No seat above another.')]},
    493: {'Archive Scholar': [('stored every Tuning ledger', 'stored every Festival ledger')]},
    495: {'Meridian Security E': [("Eighteen-sided glass, Lattice-reinforced foundation — Director Voss spared no expense for this decade's Tuning.", "Eighteen-sided glass, reinforced foundation. The Director spared no expense for this decade's Festival.")]},
    497: {'Pilgrim Grandmother': [('The Accord tells us the Tuning keeps the rest safe, so we fold paper stars and wait.', "The Council says it can't happen twice. So we fold paper stars, and we wait.")],
          'Retired Mason': [('we remember what ten years of the Tuning actually cost ordinary folk.', "we remember who was standing on that wall ten years ago. It wasn't anybody with a trumpet.")]},
    498: {'Spire Archive Annex': [('three centuries of Tuning ledgers', 'three centuries of Festival ledgers')]},
    499: {'Warden Kaito (Festival Veteran)': [('Wait till the Quarterfinal on Day Four — no rookie bench, no swaps, just an honest dojo fight.', "No rookie bench out there, no swaps. Just honest fights.")]},
    888: {'Glassfall Scar Plaque': [('Here all eighteen Imprints bleed together in quiet glass.', 'Nobody has ever said why.')],
          'Child-Sized Empty Space': [('You stand once more in the clean, child-sized patch of stone between the glass figures. All eighteen Imprints hum softly around you, and none of them claim you.', 'The little space is still here. Nobody is standing in it.'),
                                      ("The stone here is clean — the exact place where a five-year-old stood in AF 290, glowed with all eighteen colours at once, and didn't fall down.", 'The stone is clean here. Whoever it was got out.'),
                                      ("You step into it. You fit. You don't anymore; you're much bigger. You stand in it anyway.", 'All the glass people on either side are looking down at it.')]},
}

DESK = "The last Sovereign's writing desk. The inkwell's dry. There's a ring on the wood where somebody has been putting down a cup."
PAGES = {
    (343, 'Press Reporter'): [IF(CH(13), [
        'Press Reporter: Something happened up at the Palace of Glass, and nobody will say what.',
        "Press Reporter: I've asked six people. I've had seven answers. One of them was true. That's the trouble with this job.",
    ], [
        'Press Reporter: Champion Harlan went up to the Palace of Glass this morning, and he didn\'t stop to talk.',
        'Press Reporter: He always stops to talk. He once stopped to talk in the middle of a final.',
    ])],
    (485, 'AF 290 Sealed Archive'): ["SEALED ARCHIVE, AF 290. The clasp's been cut. The drawer's empty, and there isn't any dust in it."],
    (486, 'Corvin Colonnade'): ['Palace Physician: Seven delegations, four hundred people, and all of it is feet.', 'Palace Physician: Nobody writes a song about feet. Mind the marble, it\'s been polished.'],
    (487, 'Sanctum Writing Desk'): [DESK],
    (826, 'Keystone Cradle (Golden Hand)'): [
        'A golden hand, open, palm up, the size of a door. The fingertips are broken, as if somebody had to take something out of it in a hurry.',
        'The palm is worn smooth in the middle, where something round sat for a very long time.'],
    (838, 'Brann Reading Desk'): ["A reading desk. Somebody has been using a hammer for a paperweight. There's soot on the pages, in thumbprints."],
}

FISHER = {'sprite': 'NPC 20', 'dir': 'down'}
FISH = "Ice-Fisher: Water's open everywhere. Might as well fish it."
MORE = {
    (300, 'Harbour Ice-Fisher'): [
        {'cond': {'var': ['STORY_CHAPTER', 11]}, 'graphic': FISHER, 'trigger': 'action', 'move': 'fixed',
         'commands': [FISH, {'script': 'pbReceiveItem(:SUPERROD)'}, {'selfswitch': ['A', True]}]},
        {'cond': {'self': 'A'}, 'graphic': FISHER, 'trigger': 'action', 'move': 'fixed', 'commands': [FISH]}],
    (263, 'Garret'): [{'cond': {'var': ['STORY_CHAPTER', 8]}, 'graphic': {'sprite': 'GARRET', 'dir': 'left'}, 'trigger': 'action', 'move': 'fixed', 'copy': 1}],
    (730, 'Gale Post Loader (Airship to 732)'): [
        {'cond': {'var': ['STORY_CHAPTER', 12]}, 'graphic': {'sprite': 'NPC 18', 'dir': 'down'}, 'trigger': 'action', 'move': 'fixed',
         'commands': ["Gale Post Loader: Mail run's leaving for the Tetherline. There's room for one, if you don't mind sitting on it.",
                      {'script': 'if pbConfirmMessage(_INTL("Ride the mail run across to the Tetherline?"))\n  pbSEPlay("Door exit", 85, 100) rescue nil\n  pbFadeOutIn do\n'
                                 '    $game_temp.player_new_map_id = 732\n    $game_temp.player_new_x = 8\n    $game_temp.player_new_y = 34\n    $game_temp.player_new_direction = 6\n'
                                 '    $scene.transfer_player\n  end\nend'}]}],
}
# doors an old step or switch kept shut: the page that opens them, once more, for the new story's own chapter
OPENS = lambda ch, page=1: [{'cond': {'var': ['STORY_CHAPTER', ch]}, 'like': page}]
MORE.update({
    (204, 'Down the Dry Well (Ch14)'): OPENS(14),                        # the Undersands, and five side caves under them
    # Ysolde introduces you to Aldous, who died in AF 211 and would like his door back. It hangs on nobody's plot but his own.
    (380, 'Ysolde by Aldous (Ch15 Comedy)'): [{'cond': {'var': ['STORY_CHAPTER', 15]}, 'like': 1, 'robbed':
        '\\pf[YSOLDE,sad]Ysolde: He waved at you. He waves at everybody. Please don\'t read anything into it.'}],
    (780, 'South-East Trail to Stonesleep *'): OPENS(14), (783, 'East Collapse Tunnel to Stonesleep *'): OPENS(14),
})
# ... and a door that only had one lock (the lighthouse waited for the Glassed Orchard, of the old Chapter 1)
LOCK = {(100, 'Lighthouse door'): {'until': 'CH1_STARTER_GOT', 'text': 'Locked. A note: "LAMP DAY. COME BACK WHEN YOU\'VE SOMETHING TO DO. H.V."'}}
GO = lambda mid, x, y, d: {'transfer': {'map': mid, 'x': x, 'y': y, 'dir': d}}
# whole pages, for somebody who has more than one thing to say
FULL = {
    (106, 'Hesper Vane'): [
        {'commands': [
            {'script': 'pbSEPlay("Anim/Wind1", 20, 150)'}, {'wait': 10},
            '\\pf[HESPER,deadpan,,Hesper Vane]Hesper: Thirty winters polishing this Fresnel glass, and salt-fog still smears the leeward pane.',
            {'move': {'who': 'Hesper Vane', 'route': ['turn_down'], 'wait': True}}, {'anim': ['Hesper Vane', 3]}, {'wait': 16},
            '\\pf[HESPER,annoyed,,Hesper Vane]Hesper: Who let boots up my stair? Tower\'s shut. Tide\'s shut. Can\'t you read plain chalk on a door?',
            {'choices': ['The note just said lamp day.', "I'm sorry.", '...'], 'cancel': 3, 'branches': [
                ['\\pf[HESPER,deadpan,,Hesper Vane]Hesper: ...Hmph. So it does. Next week I\'m writing KEEP OUT in tar.'],
                ["\\pf[HESPER,deadpan,,Hesper Vane]Hesper: Keep your apologies. Sorry never kept a beacon dry in a gale."],
                ['\\pf[HESPER,deadpan,,Hesper Vane]Hesper: Quiet, at least. Good. Last rookie who climbed these steps tried to whistle.']]},
            "\\pf[HESPER,neutral,,Hesper Vane]Hesper: Fresh off the morning packet, then—one of Imelda's strays. Eighteen Gyms and a squashed sandwich.",
            "Hesper: Go on, take your look at the strait—that's all anybody climbs up here for. Just keep your fingers off my brass.",
            {'move': {'who': 'Hesper Vane', 'route': ['turn_up'], 'wait': True}}, {'selfswitch': ['A', True]}],
         'trigger': 'autorun', 'move': 'fixed', 'graphic': {'sprite': 'NPC 11', 'dir': 'up'}},
        {'commands': [{'if': 'pfm?(:saw_mirror) && !pfm?(:hesper_mirror)',
                       'then': ['\\pf[HESPER,deadpan]Hesper: Step clear of that glass. Mirrors bend the truth sideways, same as politicians.', {'script': 'pfm_set(:hesper_mirror)'}],
                       'else': ['\\pf[HESPER,deadpan]Hesper: Still breathing my lamp-oil? The stairs work in both directions, you know.']}],
         'cond': {'self': 'A'}, 'trigger': 'action', 'move': 'fixed', 'graphic': {'sprite': 'NPC 11', 'dir': 'up'}}],
}
# events the maps never had
NEW = {
    680: [
        {'type': 'event', 'name': 'Blown bulkhead (Black Site)', 'at': [41, 21], 'pages': [     # Glass Horizon 3 and PG_TYPENULL are behind it
            {'graphic': {'tile': 25935}, 'trigger': 'action', 'move': 'fixed',
             'commands': ['A heavy riveted steel bulkhead bolted flush into the tunnel mouth. Welded shut from the far side.']},
            {'cond': {'switch': 160}, 'graphic': {'tile': 25936}, 'trigger': 'touch', 'move': 'fixed', 'through': True, 'commands': [
                {'choices': ['Climb through the blown bulkhead.', 'Leave it.'], 'cancel': 2, 'branches': [
                    [{'se': 'Door enter'}, GO(699, 29, 49, 'up')],
                    [{'move': {'who': 'player', 'route': ['dir_fix_on', 'backward', 'dir_fix_off'], 'wait': True}}]]}]}]},
        {'type': 'event', 'name': 'Bulkhead blast crack (Black Site)', 'at': [41, 22], 'pages': [
            {'commands': [], 'trigger': 'action', 'move': 'fixed', 'through': True},
            {'cond': {'switch': 160}, 'graphic': {'tile': 23232}, 'trigger': 'action', 'move': 'fixed', 'through': True, 'commands': []}]},
        {'type': 'event', 'name': 'Bulkhead blast rubble W (Black Site)', 'at': [40, 22], 'pages': [
            {'commands': [], 'trigger': 'action', 'move': 'fixed', 'through': True},
            {'cond': {'switch': 160}, 'graphic': {'tile': 23775}, 'trigger': 'action', 'move': 'fixed', 'through': True, 'commands': []}]},
        {'type': 'event', 'name': 'Bulkhead blast rubble E (Black Site)', 'at': [42, 22], 'pages': [
            {'commands': [], 'trigger': 'action', 'move': 'fixed', 'through': True},
            {'cond': {'switch': 160}, 'graphic': {'tile': 23776}, 'trigger': 'action', 'move': 'fixed', 'through': True, 'commands': []}]},
        {'type': 'event', 'name': 'Bulkhead blast slag (Black Site)', 'at': [43, 21], 'pages': [
            {'commands': [], 'trigger': 'action', 'move': 'fixed', 'through': True},
            {'cond': {'switch': 160}, 'graphic': {'tile': 25813}, 'trigger': 'action', 'move': 'fixed', 'commands': []}]},
    ],
    405: [
        {'type': 'event', 'name': 'Engine Core bulkhead (after the credits)', 'at': [12, 2], 'pages': [   # Registeel (PG_REGIS)
            {'graphic': {'tile': 26003}, 'commands': [], 'trigger': 'action', 'move': 'fixed', 'through': True},
            {'cond': {'switch': 160}, 'graphic': {'tile': 25936}, 'trigger': 'touch', 'move': 'fixed', 'through': True,
             'commands': [{'se': 'Door enter'}, GO(406, 10, 18, 'up')]}]},
        {'type': 'event', 'name': 'Engine Core vault fracture', 'at': [12, 1], 'pages': [
            {'commands': [], 'trigger': 'action', 'move': 'fixed', 'through': True},
            {'cond': {'switch': 160}, 'graphic': {'tile': 23232}, 'trigger': 'action', 'move': 'fixed', 'through': True, 'commands': []}]},
        {'type': 'event', 'name': 'Engine Core blast rubble W', 'at': [11, 3], 'pages': [
            {'commands': [], 'trigger': 'action', 'move': 'fixed', 'through': True},
            {'cond': {'switch': 160}, 'graphic': {'tile': 23775}, 'trigger': 'action', 'move': 'fixed', 'through': True, 'commands': []}]},
        {'type': 'event', 'name': 'Engine Core blast rubble E', 'at': [13, 3], 'pages': [
            {'commands': [], 'trigger': 'action', 'move': 'fixed', 'through': True},
            {'cond': {'switch': 160}, 'graphic': {'tile': 23776}, 'trigger': 'action', 'move': 'fixed', 'through': True, 'commands': []}]},
    ],
}
TAG = 'new_story_lines'
TAKEN = {102: [('The Seeds are new. Meridian grows them', 'The Seeds are new. The Directorate grows them')]}   # the Mart clerk (REVIEW 52's word)


def deep(o, fn):
    """`fn` over every string inside `o`; a message for which it answers None is dropped from its list."""
    if isinstance(o, str): return fn(o)
    if isinstance(o, list):
        out = []
        for x in o:
            y = deep(x, fn)
            if y is None and isinstance(x, str): continue
            out.append(y)
        return out
    if isinstance(o, dict): return {k: deep(v, fn) for k, v in o.items()}
    return o


def docs():
    for path in sorted(glob.glob(os.path.join(SPECS, '*.yaml'))):
        for chunk in open(path, encoding='utf-8').read().split('\n---\n'):
            head = [l for l in chunk.split('\n') if l.startswith('id:')]
            if head: yield path, int(head[0][3:].split('#')[0]), chunk


def ruby(s): return s.replace('"', '\\"')


# Words changed wherever they stand on a map, in the reboot's own events too.
# Reid wears an orange jacket and no scarf (graphics/Trainers/RIVAL_REID.png); the red scarf is Tessa's. Five lines
# called him "red scarf" or "scarf-boy", one of them Tessa's own. Stand-ins for Gemini (REVIEW 46); the same words are
# changed in story_reboot_ch5/7/8/20.py, so building those again gives the same lines.
WORDS = {
    613: [("Your red-scarf friend beat you to this ridge", "Your orange-jacket friend beat you to this ridge")],
    240: [("a kid in a red scarf marched straight into", "a kid in an orange jacket marched straight into")],
    660: [("Didn't you fold in Lumen, red-scarf?", "Didn't you fold in Lumen, orange jacket?")],
    635: [("red scarf from the treeline.", "orange jacket from the treeline."),
          # the bridge's look-at spot told the scene before it happens (a builder's note left in the words; it can be read from Chapter 5)
          ("groan beneath the wind — the exact spot where Reid meets Ilana at night.", "groan beneath the wind.")],       # (no apostrophe: the layer's own "is it there" test trips on one)
    100: [("Get in line, scarf-boy", "Get in line, orange jacket")],
    # Ironreach is south-west of the Ore-Bridge (the Long Drop north, then Wallshadow Row and Candle Down east): the road
    # back never touches the Ironway, which is the bridge's far side. The objective already says it that way.
    274: [("Run west down the Ironway to the Ore-Bridge!", "Run back up the Long Drop and east to the Ore-Bridge!")],
    # The Windcutter fight has a deck to stand on now (EBDX Bridge 022, field_airship_deck): no stock sky room over it
    733: [('setBattleRule("field", :MOUNTAIN); EliteBattle.set(:nextBattleBack, :SKY) if defined?(EliteBattle); TrainerBattle',
           'setBattleRule("field", :MOUNTAIN); TrainerBattle')],
    # A map's number in Rook's mouth and in the choice (found by Gemini, 2026-12-25). Not "the Meridian Plate Vault" as proposed: Meridian
    # is on Reuben's list of 2026-12-20 (gemini_brain/references/decisions_log.md). The second pair of each takes that wording back out.
    180: [("straight into Plate Vault 952!", "straight into the Plate Vault under the Spire!"), ("straight into the Meridian Plate Vault!", "straight into the Plate Vault under the Spire!"), ("straight into the Spire's Plate Vault!", "straight into the Plate Vault under the Spire!"),
          ("down in Plate Vault 952 with me", "down in the Plate Vault with me"), ("down in the Meridian Plate Vault with me", "down in the Plate Vault with me"),
          ("Rush Plate Vault 952 with Rook.", "Rush the Plate Vault with Rook."), ("Rush the Meridian Plate Vault with Rook.", "Rush the Plate Vault with Rook.")],
}
# "Meridian" is gone from everything a player reads (Reuben, 2026-12-25; REVIEW 52: Gemini changed the six signs and the
# quest text). The same word in what people say on 51 maps the new story walks: the company is "the Directorate", its
# people and things "Directorate ...", its tower "Lumen Spire". Stand-ins for Gemini to voice (REVIEW 54); the pairs
# were made by /home/claude/scripts-style tooling from the specs and read through by hand, and are kept as data.
# The observatory's "West Meridian Lens" is the sky's meridian and stays.
import json as _json
for _m, _pairs in _json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'story_zzz_directorate_words.json'), encoding='utf-8')).items():
    WORDS.setdefault(int(_m), []).extend((o, t) for o, t in _pairs)
for _m, _pairs in WORDS.items(): SUB.setdefault(_m, {}).setdefault('*', []).extend(_pairs)

# Scripted wild fights left on the old level curve (found 2026-12-24 by setting every WildBattle.start beside its own
# map's grass; Act I's are in SUB above). Each goes to the top of the grass around it, less one; the two that belong to
# a quest sit at that quest's board level. The Ogre under the Bride Tree is a post-game fight now (PG_OGERPON, board
# level 92) and was still at 50. Latias, Latios, Manaphy and Pecharunt are left: their numbers are only what runs if
# the event-Pokemon and boss plugins are missing.
LEVELS = {
    625: {'Unown Glyph-Swarm Altar': [('WildBattle.start(:UNOWN, 33)', 'WildBattle.start(:UNOWN, 45)')]},                    # grass 43-46
    645: {'Toxtricity (Spore-Crystal Guardian': [('WildBattle.start(:TOXTRICITY, 42)', 'WildBattle.start(:TOXTRICITY, 51)')]},            # cave 47-50, cap 52
    658: {'Friendly Cove Lapras': [('WildBattle.start(:LAPRAS, 36)', 'WildBattle.start(:LAPRAS, 48)'), ('Lapras (Lv 36)', 'Lapras (Lv 48)')]},   # 43-51
    663: {'Petrified Sudowoodo': [('WildBattle.start(:SUDOWOODO, 40)', 'WildBattle.start(:SUDOWOODO, 53)')]},                # 50-54
    664: {'Boss Druddigon': [('WildBattle.start(:DRUDDIGON, 40)', 'WildBattle.start(:DRUDDIGON, 52)')]},                     # 49-53; AS_DRUDDIGON 52
    685: {'Sableye': [('WildBattle.start(:SABLEYE, 44)', 'WildBattle.start(:SABLEYE, 57)'), ('SABLEYE (Lv 44)', 'SABLEYE (Lv 57)')]},            # 55-58
    688: {'Bleed-Touched Timburr': [('WildBattle.start(:TIMBURR, 42)', 'WildBattle.start(:TIMBURR, 58)'), ('TIMBURR (Lv 42)', 'TIMBURR (Lv 58)')]},  # 56-59
    701: {'The White Stag': [('WildBattle.start(:SAWSBUCK, 48)', 'WildBattle.start(:SAWSBUCK, 61)')]},                        # 58-62; IS_WHITE_STAG 60
    708: {'Juno (Bride Tree)': [('WildBattle.start(:OGERPON, 50)', 'WildBattle.start(:OGERPON, 88)')]},
    824: {'Relicanth Old Gilder': [('WildBattle.start(:RELICANTH, 72)', 'WildBattle.start(:RELICANTH, 81)')]},                # 80-82
    825: {'Klefki Doorkeeper': [('WildBattle.start(:KLEFKI, 72)', 'WildBattle.start(:KLEFKI, 81)'), ('(Klefki Lv 72)', '(Klefki Lv 81)')]},                         # 81-82
    806: {'Reverse Depths Reflection': [('Inverse Field (Lv. 66)?', 'Inverse Field (Lv. 77)?')]},              # the three Ditto are 77 (the old curve's 66 was left in the question)
    872: {'Hot-Spring Turtonator Ember': [('WildBattle.start(:TURTONATOR, 80)', 'WildBattle.start(:TURTONATOR, 87)'), ('(Lv. 80)', '(Lv. 87)')]},   # the roads either side are 85-88
}
# The Cinderhorn's summit had two Heatran after the credits: this altar's own (Lv 70, catchable, from the map's first
# build) and Glass Horizon 6.3's (Lv 86, 'RB Glass Heatran', the Registry's). On a new save the altar only sleeps.
SUB.setdefault(666, {}).setdefault('Heatran (Summit Caldera Static', []).append(
    ('if $game_switches[160]', 'if $game_switches[160] && !$game_switches[195]'))   # the new words hold the old: the layer knows it is done
# A trainer written on a map (`trainer: [TYPE, Name]`) who belongs to the old plot. Gym 14's Dead Nave had a member of the
# pre-reboot Hollow ("Hollow Acolyte Acolyte", the Mourner's own sprite, the faction's battle theme, a lose line about
# the Mourner) standing between the crypts on a new save: found walking Chapter 14, 2026-12-26. The faction is on the
# removed list (decisions_log 12-20). She is one of Ysolde's Lantern Acolytes now; the name and the lines are stand-ins
# for Gemini (REVIEW 56). {(map, old trainer): {field: new value, 'words': [(old, new)]}}
TRAINERS = {
    (392, ('HOLLOW_GRUNT_F', 'Acolyte')): {'trainer': ['LANTERN_ACOLYTE', 'Edric'], 'sprite': 'trainer_LANTERN_ACOLYTE',
                                           'words': [('Mourner-Acolyte:', 'Acolyte Edric:')]},
    # The two officers on Underveil's Barons' Stair (Chapter 16, cap 85) fought with the Darkglass Mine's blocks (Chapter 13:
    # Lv 73-75). They have their own version there now, seven levels up (a third element sets the version).
    (425, ('MERIDIAN_DIRECTORATE', 'Tull')): {'trainer': ['MERIDIAN_DIRECTORATE', 'Tull', 83]},
    (425, ('MERIDIAN_DIRECTORATE', 'Grane')): {'trainer': ['MERIDIAN_DIRECTORATE', 'Grane', 83]},
    # Chapter 17 (cap 88): the surveyor on the Gloamwood Verge had Gym 15's Mallory (81-82), and the Reflection in the Inverted
    # Ward had Hindmoor's (three Ditto at 77)
    (841, ('MERIDIAN_DIRECTORATE', 'Mallory')): {'trainer': ['MERIDIAN_DIRECTORATE', 'Mallory', 83]},
    (848, ('REFLECTION', '???')): {'trainer': ['REFLECTION', '???', 83]},
    # Chapter 19 (cap 95): the road to Crownhaven used Chapter 18's road blocks (and the old war camps') at 88-90, beside
    # trainers at 92-95. They have a Chapter 19 version (v84), three or four levels up
    (892, ('ASHKAAR_SOLDIER', 'Garrok')): {'trainer': ['ASHKAAR_SOLDIER', 'Garrok', 84]},
    (892, ('ASHKAAR_SOLDIER', 'Senna')): {'trainer': ['ASHKAAR_SOLDIER', 'Senna', 84]},
    (892, ('ASHKAAR_EMBER_RIDER', 'Vharn')): {'trainer': ['ASHKAAR_EMBER_RIDER', 'Vharn', 84]},
    (892, ('ASHKAAR_EMBER_RIDER', 'Ashild')): {'trainer': ['ASHKAAR_EMBER_RIDER', 'Ashild', 84]},
    (880, ('ASHKAAR_EMBER_RIDER', 'Kessa')): {'trainer': ['ASHKAAR_EMBER_RIDER', 'Kessa', 84]},
    (884, ('COOLTRAINER_F', 'Isolde')): {'trainer': ['COOLTRAINER_F', 'Isolde', 84]},
}
# The Deliverer's calf (Aurelia's Drowned Spires, after 16 badges) was handed over by a bare pbAddPokemon at Lv 65, the old
# curve's number: the one gift in the game that did not take the event floor (the last Warden's cap - 3). Found walking
# Chapter 16, 2026-12-26. Its two keepers' teams are seven levels up in pbs/trainers.txt for the same reason.
for _n in ('Amaria (Deliverer Cameo)', 'Titania (Deliverer Cameo)', 'Deliverer Lapras'):
    SUB.setdefault(824, {}).setdefault(_n, []).append(
        ('pbAddPokemon(:LAPRAS, 65)', 'pbAddPokemon(:LAPRAS, [65, Prismfall::EventMons.level_floor].max)'))
# Gym 17's eight Princesses fought with the post-game Gauntlet's teams (v60: one Eeveelution each at Lv 92, the cap being
# 88). They have a Gym version (v61, at the cap). Found walking Chapter 17, 2026-12-26.
for _n in ('Lyra (Leafeon)', 'Aria (Vaporeon)', 'Cadence (Jolteon)', 'Sona (Espeon)', 'Forte (Flareon)', 'Noct (Umbreon)', 'Lento (Glaceon)', 'Carol (Sylveon)'):
    SUB.setdefault(453, {}).setdefault('Princess ' + _n, []).append((', 60)', ', 61)'))
# Gym 18's six house trainers fought with the road's blocks: the same people with the same teams stand on the Gloamwood, the
# Wyrmspine and in the Wyrmscar Rift. In the Weighing Hall five of them have Dragon teams of their own (v83; Valdr, who
# fought as "Ashkaar Soldier Soldier", has a block in his own name). Hjal & Ama keep theirs: it is all Dragon already.
# Found walking Chapter 18, 2026-12-26.
for _m, _n, _was, _to in ((471, 'Dragon-Tamer Isolde', ':COOLTRAINER_F, "Isolde")', ':COOLTRAINER_F, "Isolde", 83)'),
                          (471, 'Ember-Rider Vharn', ':ASHKAAR_EMBER_RIDER, "Vharn")', ':ASHKAAR_EMBER_RIDER, "Vharn", 83)'),
                          (472, 'Wyrm-Rider Ashild', ':ASHKAAR_EMBER_RIDER, "Ashild")', ':ASHKAAR_EMBER_RIDER, "Ashild", 83)'),
                          (472, 'Wyrm-Rider Kessa', ':ASHKAAR_EMBER_RIDER, "Kessa")', ':ASHKAAR_EMBER_RIDER, "Kessa", 83)'),
                          (473, 'Wyrm-Rider Valdr', ':ASHKAAR_SOLDIER_M, "Soldier", 2)', ':ASHKAAR_EMBER_RIDER, "Valdr")')):
    SUB.setdefault(_m, {}).setdefault(_n, []).append((_was, _to))
# The Observers' Mesa (929: a puzzle box, a Rare Candy) is up a goat-path off the Glass Dunes that opened on
# pfm?(:war_battle_done), which only the old war's legend scene sets: no new save could ever climb it. There it opens when
# the Battle of the Glass Dunes is over (RB_CH18_STEP 4). Found walking Chapter 18, 2026-12-26.
SUB.setdefault(926, {}).setdefault('Goat-path', []).append(
    ('pfm?(:war_battle_done)', 'pfm?(:war_battle_done) || ($game_switches[195] && $game_variables[167] >= 4)'))
# Thornwatch's Bell-Ringer Peal fought as "Ashkaar Soldier Soldier" (a Magcargo and a Druddigon) and then praised his
# Bronzong. He has a block in his own name, with the Bronzong. Found walking Chapter 18, 2026-12-26.
SUB.setdefault(870, {}).setdefault('Bell-Ringer Peal', []).append((':ASHKAAR_SOLDIER_M, "Soldier")', ':GENTLEMAN, "Peal")'))
# Five stewards still offered to open their puzzle for anybody who asked ("Casual / Skip", "Puzzle Skip"), with no password
# and at any difficulty: Gym 17's Gallery Herald and Gym 18's four. Reuben, 2026-12-20: "we want people to experience our
# puzzles, no matter how bullshit they are". The Herald's offer now waits on pfp_skip? like every other Gym's (the password
# is gone, so it never comes); Gym 18's menus lose the entry and its branch. Hints and resets stay. Found walking
# Chapters 17 and 18, 2026-12-26.
SUB.setdefault(453, {}).setdefault('Gallery Herald', []).append(
    ('if !$game_switches[387] && pbConfirmMessage(', 'if !$game_switches[387] && (pfp_skip? rescue false) && pbConfirmMessage('))
for _m, _n, _was, _to, _branch in (
        (470, 'Gate Steward', '_INTL("Lower bridge (Casual / Skip)"), _INTL("Leave")], 3)', '_INTL("Leave")], 2)', 'elsif c == 1'),
        (471, 'Spine Apprentice', '_INTL("Hold Tide at Low (Casual / Skip)"), _INTL("Leave")], 3)', '_INTL("Leave")], 2)', 'elsif c == 1'),
        (472, 'Tamer Ingrid', '], 6)', '], 5)', 'elsif c == 4'),
        (473, 'Treasury Steward', '], 5)', '], 4)', 'elsif c == 3')):
    SUB.setdefault(_m, {}).setdefault(_n, []).extend([(_was, _to), (_branch, 'elsif false')])
# (these two menus are written one entry to a line: the entry goes, its line stays empty)
SUB[472]['Tamer Ingrid'].append(('_INTL("Open Gate (Casual / Skip)"),', ''))
SUB[473]['Treasury Steward'].append(('_INTL("Lower Bridge (Casual / Skip)"),', ''))
# The six toll-takers at the Pilgrim Pass shrines (Chapter 19, cap 95) fought with the Thornwar Marches' patrols (Lv 88).
for _n in ('02', '05', '08', '11', '14', '17'):
    SUB.setdefault(880, {}).setdefault('Wayside Shrine ' + _n, []).append((', "Soldier", 1)', ', "Soldier", 84)'))
# The Distortion Core (910, post-game): the Reflection beside a Lv 100 Lin and a Lv 98 Giratina fought with Hindmoor's
# three Ditto (Lv 77). Version 84: 98 (Hard 99, Casual 97).
SUB.setdefault(910, {}).setdefault('Distortion Reflection', []).append(
    ('TrainerBattle.start(:REFLECTION, "???")', 'TrainerBattle.start(:REFLECTION, "???", 84)'))
# The four Tapu monoliths on the Shardfall Isles (905, post-game) started a plain wild battle and kept their own switches,
# so a Tapu could be fought (and caught) there with no bars, and then again as the Registry's boss in section 4.5 or on
# its card: two of each. Now the monolith is the same event Pokemon (Trials 006: its bars, one catch, one record).
for _n, _sp, _sw in (('Koko', 'TAPUKOKO', 671), ('Lele', 'TAPULELE', 672), ('Bulu', 'TAPUBULU', 673), ('Fini', 'TAPUFINI', 674)):
    SUB.setdefault(905, {}).setdefault('Tapu %s Monolith' % _n, []).extend([
        ('WildBattle.start(:%s, 92)' % _sp, 'pf_tapu = Prismfall::EventMons.battle(:PG_%s)' % _sp),
        ('if [1, 4].include?($game_variables[1])', 'if [:caught, :joined, :won].include?(pf_tapu)'),
        # (in brackets: Koko's own "all four" line starts with the same words, and || binds looser than &&)
        ('if $game_switches[%d]' % _sw, 'if ($game_switches[%d] || [:caught, :joined].include?((Prismfall::EventMons.status(:PG_%s) rescue nil)))' % (_sw, _sp)),
    ])
# The Spire's old three-bout streak (493's two desks, 494's Judge) paid 15 BP a set and up to 40 with a streak, for three
# road trainers with two Pokemon each at Lv 85-94 against a Champion's six at 100: an Ability Patch (40 BP) every three
# fights. The Spire's own sets pay 5 to 15 for seven restricted Lv 50 battles and a Warden; the Champion Defence 15 for five
# full teams. It pays 2 now, and up to 5 on a long streak (Reuben, 2026-12-25: "too many freebies").
for _m, _n in ((493, 'Spire Receptionist'), (493, 'Challenge Reception Desk'), (494, 'Spire Judge')):
    SUB.setdefault(_m, {}).setdefault(_n, []).append(
        ('bp_gain = 15 + [($game_variables[621].to_i / 3) * 5, 25].min', 'bp_gain = 2 + [$game_variables[621].to_i / 9, 3].min'))
for _m, _evs in LEVELS.items():
    for _name, _pairs in _evs.items(): SUB.setdefault(_m, {}).setdefault(_name, []).extend(_pairs)


def main():
    wanted = set(SUB) | set(NEW) | {m for d in (PAGES, MORE, LOCK, FULL, TRAINERS) for m, _n in d}
    if '--maps' in sys.argv: print(' '.join(str(m) for m in sorted(wanted))); return
    bad, changed, seen = [], [], set()
    for path, mid, chunk in list(docs()):
        if mid not in wanted: continue
        doc = yaml.safe_load(chunk)
        seen.add(mid)
        evs = doc.get('events') or []
        new = copy.deepcopy(evs)
        for start, pairs in SUB.get(mid, {}).items():
            hits = [k for k, e in enumerate(new) if str(e.get('name', '')).startswith(start) and not str(e.get('name', '')).startswith('RB ')]
            if start == '*': hits = list(range(len(new)))           # every event on the map, the reboot's own too (WORDS)
            if start.startswith('Pylon ') or start.startswith('Glassfall Fixed'): hits = [k for k in hits if str(new[k]['name']) == start]
            if not hits: bad.append('%d: no event %r' % (mid, start)); continue
            for old, to in pairs:
                n = 0
                for k in hits:
                    def fn(s, old=old, to=to):
                        nonlocal n
                        # inside a script the words stand in a Ruby string: its quotes carry a backslash
                        for a, b in ((old, to), (ruby(old), None if to is None else ruby(to))):
                            if b and a in b and b in s: n += 1; return s        # done before, and the new words hold the old
                            if a in s:
                                n += 1
                                return None if b is None else s.replace(a, b)
                        return s
                    name = new[k].get('name')
                    new[k] = deep(new[k], fn)
                    if start == '*' and name is not None: new[k]['name'] = name       # a name is what other layers find an event by: words change, names do not
                if start == '*' and to:
                    # ...and neither does a name where a command points at its event (a move route's `who`, pfm_face("...")):
                    # 12-25, "Meridian Envoy" -> "Directorate Envoy" renamed four events and what pointed at them, and story_ch11 lost its Envoy
                    was = {str(e.get('name')).replace(old, to): str(e.get('name')) for e in new if old in str(e.get('name', ''))}
                    if was:
                        def keep(s, was=was):
                            if s in was: return was[s]
                            for b2, a2 in was.items(): s = s.replace('"%s"' % b2, '"%s"' % a2).replace('\\"%s\\"' % b2, '\\"%s\\"' % a2)
                            return s
                        for k in hits:
                            name = new[k].get('name')
                            new[k] = deep(new[k], keep)
                            new[k]['name'] = name
                if not n:
                    gone = lambda k: old.strip()[:40] not in yaml.safe_dump(new[k], width=10 ** 6, allow_unicode=True).replace("''", "'")
                    there = all(gone(k) for k in hits) if not (to or '').strip() else any(to in str(new[k]) or ruby(to) in str(new[k]) or to.strip() in yaml.safe_dump(new[k], width=10 ** 6, allow_unicode=True) for k in hits)
                    if not there: bad.append('%d %s: neither the old words nor the new: %r' % (mid, start, old[:70]))
        for (m, was), to in TRAINERS.items():
            if m != mid: continue
            hit = [e for e in new if list(e.get('trainer') or [])[:2] in (list(was), to['trainer'][:2])]
            if not hit: bad.append('%d: no trainer %r' % (mid, was)); continue
            for e in hit:
                e['trainer'] = list(to['trainer']) if len(to['trainer']) > 2 else list(to['trainer']) + list(e['trainer'])[2:]
                for k, v in to.items():
                    if k not in ('trainer', 'words'): e[k] = v
                for k in ('intro', 'after'):
                    for old, new_words in to.get('words', ()):
                        if isinstance(e.get(k), str): e[k] = e[k].replace(old, new_words)
        for (m, name), cmds in PAGES.items():
            if m != mid: continue
            e = next((e for e in new if e.get('name') == name), None)
            if e is None: bad.append('%d: no event %r' % (mid, name)); continue
            first = next((p for p in e['pages'] if p.get('commands')), e['pages'][0])
            e['pages'] = [dict({k: v for k, v in first.items() if k not in ('cond', 'commands')}, commands=copy.deepcopy(cmds))]
        for (m, name), pages in MORE.items():
            if m != mid: continue
            hits = [e for e in new if e.get('name') == name or (name.endswith('*') and str(e.get('name', '')).startswith(name[:-1]))]
            if not hits: bad.append('%d: no event %r' % (mid, name)); continue
            for e in hits:
                own = [p for p in e['pages'] if p.get('story') != TAG]
                top = [dict({k: v for k, v in p.items() if k not in ('copy', 'like', 'robbed')}, story=TAG) for p in copy.deepcopy(pages)]
                for p, q in zip(pages, top):
                    if 'copy' in p: q['commands'] = copy.deepcopy(own[p['copy']]['commands'])
                    if 'like' in p:                                          # the whole of that page, under this one's condition
                        for k, v in own[p['like']].items():
                            if k not in ('cond', 'if', 'story'): q[k] = copy.deepcopy(v)
                    if 'robbed' in p:                                        # what they say instead to somebody who took their Plate
                        q['commands'] = [{'if': 'Prismfall::Tallies.ruin?', 'then': [p['robbed']], 'else': q['commands']}]
                e['pages'] = own + top
        for (m, name), lock in LOCK.items():
            if m != mid: continue
            e = next((e for e in new if e.get('name') == name), None)
            if e is None: bad.append('%d: no event %r' % (mid, name)); continue
            e['locked'] = dict(lock)
        for (m, name), pages in FULL.items():
            if m != mid: continue
            e = next((e for e in new if e.get('name') == name), None)
            if e is None: bad.append('%d: no event %r' % (mid, name)); continue
            e['pages'] = [dict(p, story=TAG) for p in copy.deepcopy(pages)]
        for e in NEW.get(mid, []):
            new = [x for x in new if x.get('name') != e['name']] + [dict(copy.deepcopy(e), story=TAG)]
        if new == evs: continue
        chunks = open(path, encoding='utf-8').read().split('\n---\n')
        i = chunks.index(chunk)
        lines = chunk.split('\n')
        at = max(n for n, l in enumerate(lines) if l.startswith('events:'))
        chunks[i] = SL._events_chunk(lines, at, new, i == len(chunks) - 1)
        open(path, 'w', encoding='utf-8').write('\n---\n'.join(chunks))
        changed.append(mid)
    # People a map takes from a template (take_events) have their words outside `events:`; those are changed in the text.
    import re as _re
    for mid, pairs in TAKEN.items():
        for path, m, chunk in list(docs()):
            if m != mid: continue
            text = chunk
            for old, to in pairs:
                rx = _re.compile(r'(?: |\n[ \t]+)'.join(_re.escape(w) for w in old.split(' ')))
                if rx.search(text): text = rx.sub(lambda _m: to, text)
                elif not _re.compile(r'(?: |\n[ \t]+)'.join(_re.escape(w) for w in to.split(' '))).search(text):
                    bad.append('%d (taken): neither the old words nor the new: %r' % (mid, old[:70]))
            if text != chunk:
                whole = open(path, encoding='utf-8').read()
                assert whole.count(chunk) == 1
                open(path, 'w', encoding='utf-8').write(whole.replace(chunk, text))
                if mid not in changed: changed.append(mid)
    for m in sorted(wanted - seen): bad.append('no spec for map %d' % m)
    print('new story lines: %d map(s) changed%s' % (len(changed), ': ' + ' '.join(map(str, changed)) if changed else ''))
    if bad: raise SystemExit('story_zzz_new_story_lines:\n  ' + '\n  '.join(bad))


if __name__ == '__main__':
    main()
