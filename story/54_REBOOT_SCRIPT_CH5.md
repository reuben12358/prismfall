# Reboot Script — Chapter 5: "Old Ink Under Sand" (The Brass Road → Duneholt → Ossuary of Dunes)

> **Canonical Lock:** Story Reboot Rev 2.1 (`PROPOSAL.md` §5, §12.7–12.8).
> **Chapter State:** `V101 STORY_ACT = 2`, `V102 STORY_CHAPTER = 5`, `V154 RB_CH5_STEP`, `Cap = 44` (Sahar · Gym 5 · Ground).
> **Exact Built Route:** `180` Lumen Concourse → `612` Brass Road Mainline → `602` Candle Down → `603` Highwold → `600` Brass Dunes → `601` Rib Road → `613` Sunbleach Flats → `200` Duneholt → `207` Elector's Palace Mural Gallery → `213` Duneholt Gym → `620` Marrow Road → `624/625` Ossuary of Dunes.
> **World Soul Law:** Lumen's Zap Plate stays GONE. Act II tracks Reid's slide and Tessa's growing proof of Orin's six-month-old plan. Every spoken line `<= 125` chars.

---

## Map 613 — Sunbleach Flats (Approach to Duneholt Sandgate `[53, 0]` · BGM: Desert Wind)

### EV "RB Roman's Wall" (Touch line `[51..55, 5]` · `RB_CH5_STEP == 0` → `1` · Scene 5.1)
```
(Roman stands squarely across the sandstone approach, arms folded, his Weavile cutting across the grit ahead of you.)
SE: Cries/WEAVILE
[portrait: ROMAN, smug]
[name: Roman] Took you long enough. Even the sand-crabs crossed the Brass Road faster than you.
[name: Roman] Your orange-jacket friend beat you to this ridge by twelve hours, by the way.
[portrait: ROMAN, deadpan]
[name: Roman] Marched into my six-on-six swinging like Lumen never happened. Didn't even take two of mine.
[name: Roman] Didn't heal, didn't speak—just bolted south toward the canyon road with smoke in his eyes.

> Where did Reid go?
  [portrait: ROMAN, neutral]
  [name: Roman] South toward Mirefen, probably. Chasing something he can punch until his pride stops aching.
  [name: Roman] Relax—I didn't hurt his team. I just refused to pretend enthusiasm beats math.
> Then stop talking and send them out.
  [portrait: ROMAN, smug]
  [name: Roman] Ha. Now THAT'S an attitude I can actually respect. Saves us both five minutes of sermon.

[portrait: ROMAN, smug]
[name: Roman] Let's see if you're made of sturdier brick than he is, \PN. Full six. No excuses.

BATTLE: [:RIVAL_ROMAN, "Roman", 1] — Field: :DESERT · Cap 44 (Intentional Wall: 6 mons at Lv 45–47: Weavile 45, Electivire 45, Gliscor 46, Drapion 46, Magmortar 46, Bisharp 47; canLose = true)

--- IF WIN ---
[portrait: ROMAN, serious]
[name: Roman] ...Hmph. You actually read the switch-ins instead of panicking.
[name: Roman] Even baited Weavile without burning your anchor. Not bad for a coast rookie.
[portrait: ROMAN, neutral]
[name: Roman] Good. At least one person off Ferrow's ferry actually belongs on this circuit.
[name: Roman] Duneholt's just past the sandgate. Tell Sahar the canyons are humming—her caravans are rattled.
[portrait: ROMAN, smug]
[name: Roman] Oh—and don't let the Elector's pretty tiles lull you to sleep. Someone in a clean coat beat us both here.
--- IF LOSS ---
[portrait: ROMAN, smug]
[name: Roman] Told you. Lumen wasn't a fluke—you're still half a step slow for the inner circuit.
[name: Roman] Here. Patch your roster up—I want a real match next time, not a charity sweep.
(SE: Heal — Roman heals your party cleanly and steps aside.)
[portrait: ROMAN, neutral]
[name: Roman] Go earn Badge Five off Sahar and figure out what your sixth slot is actually for.
[name: Roman] Next time we cross paths, I'm not pulling punches early.
--- END ---
(MOVE: Roman walks east off the road. SET `RB_CH5_STEP = 1`.)
```

---

## Map 207 — Elector's Palace - Mural Gallery (`[39, 8..9]` entry · Murals at `[7,4]`, `[16,4]`, `[25,4]`)

### EV "RB Solis at Mural III" (Touch `[24..26, 6]` · `RB_CH5_STEP == 1` → `2` · Scene 5.2)
```
(Dr. Solis stands calmly before Mural III — The Eighteen-Lit Beast at [25, 4], taking crisp charcoal rubbings on waxed linen with brass calipers. Tessa steps in right beside you.)
[portrait: TESSA, shocked]
[name: Tessa] Hold it right there! Those brass calipers—that's the Directorate's crest!
[portrait: SOLIS, neutral]
[name: Dr. Solis] Sharp eyes. Dr. Solis, Ecological Directorate—Field Archivist.
[name: Dr. Solis] And you two must be the persistent pair from Lumen's concourse.
[portrait: SOLIS, happy]
[name: Dr. Solis] Breathe, Miss Tessa. I am taking charcoal rubbings of sandstone, not prying it off the wall.
[name: Dr. Solis] Since you ran all the way up the stairs, do at least look at Mural Three.
[portrait: SOLIS, neutral]
[name: Dr. Solis] Eighteen facets—seventeen elemental Plates ringed around one blank keystone. The Jewel of Life.
[portrait: TESSA, angry]
[name: Tessa] Save the museum tour! Your people stole Lumen's Zap Plate and left half a million citizens in the dark!
[portrait: SOLIS, neutral]
[name: Dr. Solis] We stabilized a dangerously overloaded municipal drain, child. There is a meaningful difference.
[name: Dr. Solis] A leaking dam rarely writes a thank-you letter to the engineer who pulls the sluice.
[portrait: TESSA, deadpan]
[name: Tessa] Funny—engineers usually tell the town before they pocket the dam and sell them lamps the next morning.
[portrait: SOLIS, happy]
[name: Dr. Solis] Touché. You really should consider archival law after the Festival, Miss Tessa.
[portrait: SOLIS, neutral]
[name: Dr. Solis] When Warden Sahar finishes testing your footing, tell her the canyon strata are already slipping.
(Solis rolls her parchment neatly and exits east through [39, 8..9].)
[portrait: TESSA, angry]
[name: Tessa] Unbelievable! She talks about robbing a city like she's shelving dusty notebooks!
[portrait: TESSA, shocked]
[name: Tessa] ...Wait a second. \PN—look by the base of the plinth. She dropped a red-wax archive tag!
(Tessa picks up a red-wax archive tag.)
[name: Tessa] "DIRECTORATE FIELD SURVEY — OSSUARY OF DUNES."
[portrait: TESSA, serious]
[name: Tessa] Look at the date stamp, \PN. SIX MONTHS BEFORE LUMEN'S BLACKOUT.
[name: Tessa] Orin didn't improvise that relief airship—they've been charting every Plate since last autumn!
[portrait: TESSA, angry]
[name: Tessa] Beat Warden Sahar first so we earn her dig seal—then we're marching straight into that Ossuary!
(SET `RB_CH5_STEP = 2`. Duneholt Gym 5 opens.)
```

---

## Map 213 — Duneholt Gym (Gym 5 · Ground · Cap 44 · Warden Sahar)

### EV "RB Sahar Post-Gym" (Hooks directly after Sahar's live Gym 5 victory · `RB_CH5_STEP == 2` → `3`)
```
(Live Gym 5 battle stands: Hippowdon 42, Runerigus 42, Sandaconda 45, Krookodile 43, Excadrill 44, Claydol 45; TM83 + Badge 5.)
[portrait: SAHAR, happy]
[name: Sahar] Steady footing on shifting sand. You earned Badge Five—and my respect, \PN.
[name: Sahar] Most challengers try to bully the dunes instead of reading the wind. Come back anytime for mint tea.
[portrait: SAHAR, serious]
[name: Sahar] Now let's drop the pleasantries. Tessa brought me that Directorate wax tag from the Mural Gallery.
[name: Sahar] Crownhaven archivists only get that polite when they're already packing someone else's silverware.
[name: Sahar] My canyon runners heard bone-sand humming beneath the Ossuary off Marrow Road since before dawn.
[portrait: SAHAR, neutral]
[name: Sahar] Take my seal to the Ossuary of Dunes (Map 624). Find out what Dr. Solis dug up down there.
(SET `RB_CH5_STEP = 3`. Ossuary of Dunes gate on Map 620/624 unlocks.)
```

---

## Map 625 — Ossuary of Dunes - Script Vault (`[16..17, 28]` entry · Sand-Pulley `[14, 24]` · East Scroll `[24, 18]`)

### EV "RB Unown Mural & Solis's Proof" (Touch `[15..18, 12]` · `RB_CH5_STEP == 3` → `4` · Scene 5.3)
```
(Half a dozen wild Unown drift in a quiet ring before the subterranean sandstone frieze, lighting etched lines of the Shattered Jewel of Life.)
(Dr. Solis stands near the central plinth packing a brass transit cylinder.)
[portrait: TESSA, angry]
[name: Tessa] Nowhere left to smooth-talk, Dr. Solis! Six-month-old Directorate seals—right under Sahar's dunes!
[name: Tessa] You've been mapping every buried Plate in Velmora since before the Festival even opened!
[portrait: SOLIS, neutral]
[name: Dr. Solis] Correct. And if you quiet your pulse for five seconds, listen to the Unown around this frieze.
[name: Dr. Solis] They are not greeting us, Miss Tessa. They are mourning a cracked foundation.
[portrait: SOLIS, serious]
[name: Dr. Solis] Velmora's seventeen buried Plates are fracturing faster than any proud Warden cares to admit.
[name: Dr. Solis] Leave them scattered under seven quarrelling towns, and the sea-caves, dunes, and glaciers fail in a decade.
[portrait: SOLIS, neutral]
[name: Dr. Solis] Rebind the Jewel at Crownhaven's Crucible, and Velmora endures—even if every Warden curses our name.
[portrait: TESSA, shocked]
[name: Tessa] You can't rip the climate anchors out of seven living kingdoms and call it rescue!
[portrait: TESSA, angry]
[name: Tessa] If a glacier cracks or a marsh poisons tomorrow, do you just write the town off as a rounding error?!
[portrait: SOLIS, serious]
[name: Dr. Solis] If we do nothing, all seven fall together—and nobody remains to grade our manners.
[portrait: SOLIS, neutral]
[name: Dr. Solis] Walk the Leach Road south toward Mirefen, children. The blackout runoff is already poisoning the fen.
[name: Dr. Solis] Measure the water yourself. Then tell me the old ward-lines are still holding.
(SE: Anim/Teleport — Solis's Beheeyem warps her cleanly out of the vault.)
[portrait: TESSA, shocked]
[name: Tessa] ...She left her survey folio right on the stone! No—she didn't drop it.
[portrait: TESSA, serious]
[name: Tessa] She WANTED us to read the coordinates. That's what scares me, \PN—she actually believes her own math.
[name: Tessa] If anyone in Velmora can catch a half-truth buried in soil readings, it's Juno.
[portrait: TESSA, neutral]
[name: Tessa] She's sampling runoff on Wormwood Lea south of here. Let's bring this straight to Mirefen!
(SET `RB_CH5_STEP = 4`, `V102 STORY_CHAPTER = 6`. Marrow Road → Leach Canyons → Wormwood Lea open.)
```

---

## Chapter 5 Sidequests & Octave #2
- **Travelling Octave #2 (Espeon Specialist · Map `606` Temple of the Noon Sun, `[8, 10]`):** Challenges player to a 1-on-1 Psychic-field check (`Espeon 43`), banks the **Sun Stone** for Act IV's Gift Eevee!
- **Duneholt Fossil Revival (`Map 200` Sahar's Dig Lab `[11, 11]`):** Revives `Plume Fossil` (`Archen`) or `Cover Fossil` (`Tirtouga`) found in Sunbleach Flats (`613`), and opens Act II Velmoran Trapinch side-catch!
- **Storm-Logs #3 (`Map 600` Brass Dunes Oasis):** Recovers the Ferryman's third watertight cylinder (`TM26 Earthquake` preview / `Soft Sand`).
