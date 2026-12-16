# Reboot Script — Chapter 5: "Old Ink Under Sand" (The Brass Road → Duneholt → Ossuary of Dunes)

> **Canonical Lock:** Story Reboot Rev 2.1 (`PROPOSAL.md` §5, §12.7–12.8).
> **Chapter State:** `V101 STORY_ACT = 2`, `V102 STORY_CHAPTER = 5`, `V154 RB_CH5_STEP`, `Cap = 44` (Sahar · Gym 5 · Ground).
> **Exact Built Route:** `180` Lumen Concourse → `612` Meridian Mainline → `602` Candle Down → `603` Highwold → `600` Brass Dunes → `601` Rib Road → `613` Sunbleach Flats → `200` Duneholt → `207` Elector's Palace Mural Gallery → `213` Duneholt Gym → `620` Marrow Road → `624/625` Ossuary of Dunes.
> **World Soul Law:** Lumen's Zap Plate stays GONE. Act II tracks Reid's slide and Tessa's growing proof of Orin's six-month-old plan. Every spoken line `<= 105` chars.

---

## Map 613 — Sunbleach Flats (Approach to Duneholt Sandgate `[53, 0]` · BGM: Desert Wind)

### EV "RB Roman's Wall" (Touch line `[51..55, 5]` · `RB_CH5_STEP == 0` → `1` · Scene 5.1)
```
(Roman stands squarely across the sandstone approach, arms folded, his Weavile pacing beside him.)
[portrait: ROMAN, smug]
[name: Roman] Took you long enough. Your red-scarf friend beat you here by twelve hours.
[portrait: ROMAN, deadpan]
[name: Roman] Walked into my six-on-six swinging like Lumen never happened. Didn't take down two of mine.
[name: Roman] He didn't even heal before bolting south toward the canyon road.
[portrait: ROMAN, smug]
[name: Roman] Let's see if you're made of sturdier brick than he is, \PN. Full six. No excuses.

BATTLE: [:RIVAL_ROMAN, "Roman", 1] — Field: :DESERT · Cap 44 (Intentional Wall: 6 mons at Lv 45–47: Weavile 45, Electivire 45, Gliscor 46, Drapion 46, Magmortar 46, Bisharp 47; canLose = true)

--- IF WIN ---
[portrait: ROMAN, serious]
[name: Roman] ...Hmph. You actually read the switch-ins instead of panicking.
[name: Roman] Good. At least one person from Ferrow's boat belongs on this circuit.
[name: Roman] Duneholt's ahead. Tell Sahar the canyons are humming—her caravans are already rattled.
--- IF LOSS ---
[portrait: ROMAN, smug]
[name: Roman] Told you. Lumen wasn't a fluke—you're still half a step slow for the inner circuit.
[name: Roman] Heal up in Duneholt, sharpen your team, and earn Badge Five. Next time I won't stop early.
(Roman heals your party cleanly and steps aside.)
--- END ---
(MOVE: Roman walks east off the road. SET `RB_CH5_STEP = 1`.)
```

---

## Map 207 — Elector's Palace - Mural Gallery (`[39, 8..9]` entry · Murals at `[7,4]`, `[16,4]`, `[25,4]`)

### EV "RB Solis at Mural III" (Touch `[24..26, 6]` · `RB_CH5_STEP == 1` → `2` · Scene 5.2)
```
(Dr. Solis stands calmly before Mural III — The Eighteen-Lit Beast at [25, 4], taking crisp charcoal rubbings on waxed linen. Tessa enters right behind you.)
[portrait: TESSA, shocked]
[name: Tessa] Hold on—those brass calipers! You're with Director Orin's Directorate!
[portrait: SOLIS, neutral]
[name: Dr. Solis] Dr. Solis. Ecological Directorate—Field Archivist. And you must be the two from Lumen.
[portrait: SOLIS, happy]
[name: Dr. Solis] Breathe, child. I'm copying sandstone, not stealing it. Look at the third panel.
[name: Dr. Solis] Eighteen facets—seventeen elemental Plates and one blank keystone. The Jewel of Life.
[portrait: TESSA, angry]
[name: Tessa] You stole Lumen's Zap Plate last week!
[portrait: SOLIS, neutral]
[name: Dr. Solis] Stabilized an unstable municipal drain, Miss Tessa. There is a difference.
[name: Dr. Solis] When Warden Sahar finishes testing you in the arena, tell her the dunes are already shifting.
(Solis rolls her parchment neatly and exits east through [39, 8..9].)
[portrait: TESSA, serious]
[name: Tessa] \PN—look at the wax stamp she dropped by the plinth.
(Tessa picks up a red-wax archive tag.)
[name: Tessa] "DIRECTORATE FIELD SURVEY — OSSUARY OF DUNES." Dated SIX MONTHS BEFORE LUMEN'S BLACKOUT.
[portrait: TESSA, angry]
[name: Tessa] Orin didn't improvise a single thing! Beat Sahar first—then we're going into that Ossuary!
(SET `RB_CH5_STEP = 2`. Duneholt Gym 5 opens.)
```

---

## Map 213 — Duneholt Gym (Gym 5 · Ground · Cap 44 · Warden Sahar)

### EV "RB Sahar Post-Gym" (Hooks directly after Sahar's live Gym 5 victory · `RB_CH5_STEP == 2` → `3`)
```
(Live Gym 5 battle stands: Hippowdon 42, Runerigus 42, Sandaconda 45, Krookodile 43, Excadrill 44, Claydol 45; TM83 + Badge 5.)
[portrait: SAHAR, happy]
[name: Sahar] Steady footing on shifting sand. You earned Badge Five—and my respect, \PN.
[portrait: SAHAR, serious]
[name: Sahar] Tessa told me about that Directorate archivist in the Mural Gallery.
[name: Sahar] My canyon runners heard bone-sand humming beneath the Ossuary off Marrow Road all morning.
[name: Sahar] Take my seal to the Ossuary of Dunes (Map 624). Find out what she dug up down there.
(SET `RB_CH5_STEP = 3`. Ossuary of Dunes gate on Map 620/624 unlocks.)
```

---

## Map 625 — Ossuary of Dunes - Script Vault (`[16..17, 28]` entry · Sand-Pulley `[14, 24]` · East Scroll `[24, 18]`)

### EV "RB Unown Mural & Solis's Proof" (Touch `[15..18, 12]` · `RB_CH5_STEP == 3` → `4` · Scene 5.3)
```
(Half a dozen wild Unown drift in a quiet ring before the subterranean sandstone frieze, lighting etched lines of the Shattered Jewel of Life.)
(Dr. Solis stands near the central plinth packing a brass transit cylinder.)
[portrait: TESSA, angry]
[name: Tessa] Got you! Six-month-old Directorate survey seals—you've been mapping every buried Plate in Velmora!
[portrait: SOLIS, neutral]
[name: Dr. Solis] Correct. Because Velmora's seventeen buried Plates are fracturing faster than any Warden admits.
[name: Dr. Solis] Leave them scattered, and the sea-caves, dunes, and glaciers fail one by one within a decade.
[portrait: SOLIS, serious]
[name: Dr. Solis] Rebind the Jewel at Crownhaven's Crucible, and Velmora endures. Even if the Wardens hate us.
[portrait: TESSA, shocked]
[name: Tessa] You can't rip the climate anchors out of seven kingdoms and call it rescue!
[portrait: SOLIS, neutral]
[name: Dr. Solis] Watch the Leach Road south toward Mirefen, children. The blackout runoff is already there.
(SE: Anim/Teleport — Solis's Beheeyem warps her cleanly out of the vault.)
[portrait: TESSA, serious]
[name: Tessa] She left her survey folio behind—wait, no, she WANTED us to read the coordinates.
[name: Tessa] \PN, Juno's sampling soil on Wormwood Lea south of here. Let's bring this straight to Mirefen!
(SET `RB_CH5_STEP = 4`, `V102 STORY_CHAPTER = 6`. Marrow Road → Leach Canyons → Wormwood Lea open.)
```

---

## Chapter 5 Sidequests & Octave #2
- **Travelling Octave #2 (Espeon Specialist · Map `606` Temple of the Noon Sun, `[14, 12]`):** Challenges player to a 1-on-1 Psychic-field check (`Espeon 43`), banks the **Sun Stone / Dawn Stone** for Act IV's Gift Eevee!
- **Duneholt Fossil Revival (`Map 200` Sahar's Dig Lab `[11, 11]`):** Revives `Plume Fossil` (`Archen`) or `Cover Fossil` (`Tirtouga`) found in Sunbleach Flats (`613`), and opens Act II Velmoran Trapinch side-catch!
- **Storm-Logs #3 (`Map 600` Brass Dunes Oasis):** Recovers the Ferryman's third watertight cylinder (`TM26 Earthquake` preview / `Soft Sand`).
