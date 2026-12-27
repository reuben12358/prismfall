# What tools/harness/run_new_story_text.rb lets pass, and why (Claude, 2026-12-24). Read line by line that day.
# WORDS are taken out of a line before it is judged: names both stories have, for places, dates, things, and people who
# do nothing that belongs to the old plot. LINES are single lines that name somebody who otherwise mustn't come up.
ALLOWED_WORDS = /
  Glassfall\sScar | Glassfall\sSliver | Glassfall\sMemorial\sGarden | the\sGlassfall | AF\s290 |   # ten years ago, forty people, nobody knows why: kept as it stands
  the\sFixed | Fixed\ssleepers | Fallmorn | Lattice |                                              # the people in the glass; a month; Zenith's power lines
  Forest\sCompact | Prince\sCaedmon | Tribunal\s(?:Ward|Clerk|dome|spire-bell|magistrate|session|Chamber|Press) | Tribunal\sPRESS |   # Elowen's politics; Lucent's law court
  Archseer\s(?:Imre\s)?Dask | Dask's\s(?:Reflection|rule) |                                        # he rules Antumbra, and he isn't in
  Uncle\sRowan | Wenlow | (?:Warden\s)?Morwen(?:\sVane)?(?:'s)? | Mourner-Acolyte |                # Juno's uncle, Corvin's apprentice, Ysolde's teacher, a cathedral
  Hesper\sVane | (?:King\s)?Aurelius(?:'s)? | Lucent(?:'s)?\sTribunal | Tribunal(?:\s(?:Bailiff|Archivist|Lamplighter|floor|vault)|'s\spurse) | Dask\sand\sIlsa |   # who keeps the light; the king who wouldn't give it back; the law court again; he rules Antumbra
  Kestrel\sin\sVane\sHall |                                                                        # an event's name inside a script
  levels\stwin\slances\sat\syour\schest                                                            # an Escavalier
/x
ALLOWED = [
  # The last Sovereign is dead and nobody has replaced him: a tomb, a statue, a crypt keeper
  [485, "Ninth Sovereign Tomb", "Last Sovereign before Valen"], [485, "Crypt Keeper", "Valen was the last"],
  [487, "Sanctum Writing Desk", "The last Sovereign's writing desk"], [893, "Statue XII", "SOVEREIGN VALEN CORRIGAN"],
  [893, nil, "every Sovereign"], [893, nil, "every past Sovereign"], [886, nil, "every Sovereign in history"],
  [893, "The Empty Final Plinth", "the next Sovereign's statue"],
  [492, nil, "the Sovereign's"], [486, "Accord Palace Entrance Hall", "the Sovereign's Throne Room"], [481, nil, "The Sovereign's Throne Room"],
  [484, nil, "the Sovereigns of the first"],
  [824, "Defaced Gilded Statue", "King Aurelius Aurel"],                       # the king who wouldn't give it back
  [146, "Old angler", "the Shatter talk"], [263, "Conclave Dais Plaque West", "Conclave long table"],
  [929, "Observer Tobin", "Dr. Quent"], [699, nil, nil],                        # the black site and its scientists: shut, and nothing to do with the plot
  [880, "Overlook Scholar", "a nineteenth stone"], [890, "Eighteen Shrines Keeper", "nineteenth stone"],   # the new story uses it (PROPOSAL 9)
  [252, "Cracked-Mould Mastery Hoard", "vs. VALEN"],                            # Brann fought him, twenty years ago
  [0, "ER_C12_1", nil], [0, "PG_GIRATINA", nil], [0, "PG_LAKES", nil],           # the court's librarian; Dask in his own hall
  [905, nil, nil], [976, nil, nil], [977, nil, nil]                             # the Glass Horizon is Gemini's, and counts eighteen there
]
