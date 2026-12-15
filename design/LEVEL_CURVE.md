# LEVEL_CURVE — the level caps and what moved with them (2026-12-14)

Reuben, 2026-12-14 18:14: "redo the level caps"; 18:50: "can we make so that we are starting acts with a level cap that
is divisible by 5? just to make things consistent as a baseline". The caps live in `plugins/Prismfall Core/001_Config.rb`
(`GYMS`), copied in `tools/availability/stages.py`, `tools/validate_encounters.py`, `tools/validate_trainers.py`
(`WARDENS`) and the tests named below.

## The curve

| Act | Gyms (cap) |
|---|---|
| I | Dorian **25**, Tamsin 30, Marisol 35, Rook 40 |
| II | Sahar **45**, Corvin 49, Brann 53, Kaito 57 |
| III | Juno **60**, Anja 64, Odessa 68, Ilsa 72 |
| IV | Bastian **75**, Ysolde 78, Magnus 81, Nyx 83 |
| V | Celestine **85**, Sigrun 90, the Festival 95, after the Champion 100 |

Every act opens on a multiple of 5. Act I climbs 5 a gym, like Reborn (Julia raises the cap to 25, Florinia to 35, then 5
a badge) and Rejuvenation (5 a badge). Acts II and III climb about 4, Act IV 2–3, Act V 5 again into the Festival.

The afternoon's caps (Dorian moved to Gym 1 at 25, every other Warden kept the 12-07 reboot cap) were
25, 35, 40, 44, 48, 52, 56, 58, 60, 64, 68, 72, 76, 80, 83, 86, 88, 90: a 10-level jump after Dorian, 2-level steps
around Kaito.

## What fit already

- **Wild Pokémon.** The Land and Cave tables of Badges 1–8 have medians 23, 28, 34, 38, 42, 46, 50, 54: inside the new
  bands (`design/WORLD.md` §3: previous cap −3 to next cap −2). With the afternoon's caps they were 413 "under the segment
  floor" warnings; now none. Late tables topped out one or two under the old Act IV/V caps (79 under 80, 86–87 under 88):
  242 slots' tops came down to one under the new cap (their bottoms already sat on the new floors).
- **Route trainers.** Aces by badge: 25, 31, 36, 41, 46, 49, 53 for Badges 1–7, 3–5 under the new caps.
- **Most side-quest fights.** The Octave chain (Lyra 28 to Forte 51), the Pit Ringer and the Seven Bouts sit 1–2 under
  their new home caps.

## What moved

Rule: a trainer whose Standard ace sat within 4 under (to 6 over) the cap it is fought at was tuned to that cap, and the
whole family (Standard *v*, Hard *v*+100, Casual *v*+200, every Pokémon) moves by that cap's change. The cap it is fought
at is its map's segment (`design/maps.json`), its side quest's home (Cap Lock), or its gym. Anything further under already
fits and stays.

**−5:** Tamsin (35→30); Marisol (40→35); Pallbearer Thistle (34→29); Kestrel K2 v20–22 (38→33). The Saltmere group,
tuned to the reboot's 30 when Dorian was Gym 2: Juno J1 v10–12 (25→20), Lyra (25→20), Vesper (28→23), the Lantern
Theatre grunts (22→17).
**−4:** Rook (44→40); Thistle v1 (44→40).
**−3:** Sahar (49→46); Corvin (53→50); Brann (57→54; his fight's design is unchanged); Nyx (89→86); Celestine (91→88);
Juno J2 v20–22 (52→49); Kestrel K3 v30–32 (49→46) and K7 v70–72 (89→86); Zara (50→47) and v1 (87→84); Percival (58→55)
and v2 (88→85); Lieutenant v8 (53→50); the Hammers v8 (52→49); Halden v50 (54→51); Sabine v1 (88→85); Mallory, Kade,
Renn, Bray (84→81); Mother Gutter (84→81); the Terrace Warden (84→81); Captain Rowe (87→84); Brome (89→86); the Octave
at the Great Tree v60 (92→89).
**−2:** Ysolde (83→81); Magnus (86→84); Kestrel K6 v60–62 (79→77, the Gravenmoor altar step: written, not yet on a built map); Percival v1 and Helene v2 (85→83); Penrose (81→79); the Reflection (79→77); the
Hindmoor, Gravenmoor and Cogsworth route trainers within 4 of the old cap (Ratchet, Ansel, Beatrix, Edwina, Grizel, Ilse,
Morag, Wenna, Delphine, Rosalind, Brask, Doyle, Maeve, Briggs, Oyelaran, Ashby, Cardew, Faraday, Mortimer, Gunnar, the
Acolyte, Ermengarde, Seren, Cassidy, Vex, Hale, Ilkley, Pask).
**−1:** Kaito (59→58); Bastian (78→77); Kestrel K4 v40–42 (57→56); Bob (55→54); the Ironreach gym and Pit trainers at 55
(Goro, Hideo, Ragnar, Isaura, Dorn, Aiko, Mika, Jin & Rei, Tetsu, Magda, Wendel); Kemp and Sayle (76→75); Cragholm's
Ness, Clem, Dolph, Jacinth, Opaline, Petra.

Not moved: Shiv v1 (fought through AN_SHIV, home 90); the Festival regulars Sten, Tansy, Osric, Silas (the Festival's 95).

Warden aces keep their margin over the cap: at the cap through Rook, +1 Sahar to Kaito, +2 Juno to Bastian, +3 Ysolde to
Celestine, +4 Sigrun (`overcap_std` in `tools/validate_trainers.py`). The rival maxima in `RIVAL_BATTLES` moved with K2,
K3, K4, K7, J1 and J2.

Five moves went under their learn level and were changed so the sets stay legal: Rook's Kilowattrel Discharge →
Electroweb and Toxtricity Overdrive → Discharge (Hyper Voice stays its sound move for Throat Spray); Kestrel K3's
Doublade Sacred Sword → Brick Break; Sahar's Sandaconda and Corvin's Amoonguss went one level back up (45, 48) to keep
Coil and Spore. Ilkley's Porygon2 runs Return instead of Tri Attack: on the Smokestack Parade's City field the AI then
reaches for a field move again (`run_field_trainers`).

## Cap Lock

Chapter *c* opens on Gym *c* − 1's cap from Chapter 3 on (`chapter_cap` in `042_CapLock.rb`). Chapter 6 was Rook's
too, after the reboot script; on the built maps Rook is fought in the middle of Chapter 5, before the Gala, so Chapter 6
opens at Sahar's 45. Homes: Chapter 3 30, 4 35, 5 40, 6 45, 7 49, 8 53, 9 57 (Bob, Garret), 14 75, 15 78, 16 81, 17 83,
18 85.

## Dialogue

Each Warden from Dorian to Juno says, as the badge changes hands, that "Pokémon up to level N will heed you".
`mapgen/layouts/story_zzz_cap_lines.py` reads `GYMS` and rewrites N to the next Warden's cap in words (Rook's, Sahar's,
Corvin's, Kaito's, Marisol's lines); Dorian's and Tamsin's live in `mapgen/gen_playhouse.py` and `gen_loomhouse.py`,
which the build regenerates. They now say 30, 35, 40, 45, 49, 53, (Brann has none), 60, 64.

## Changing the curve again

Edit `GYMS`, the four copies above and the tests that pin it (`run_cap_lock.rb`, `run_kestrel_k5.rb`), then: shift
trainers by the rule above, check wild tops (`validate_encounters.py` errors name every slot over its cap), run
`story_zzz_cap_lines.py` and rebuild 174 193 213 233 274 293 (and fix the two generators' numbers), then
`tools/run_checks.sh`.
