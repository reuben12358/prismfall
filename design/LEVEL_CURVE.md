# LEVEL_CURVE — the level caps and what moved with them (2026-12-14)

Reuben, 2026-12-14 18:14: "redo the level caps"; 19:42: "make the acts end at the divide by 5 level cap instead, the
reason I say this is because I want a trainer inside each of the dojo's who will bring each pokemon up to the previous
level cap for you for free if you complete a sidequest post act 1". (At 18:50 he had asked for acts to *start* on a
multiple of 5; the 19:42 curve replaces that one.)

The caps live in `plugins/Prismfall Core/001_Config.rb` (`GYMS`), copied in `tools/availability/stages.py`,
`tools/validate_encounters.py`, `tools/validate_trainers.py` (`WARDENS`) and the tests named below.

## The curve

| Act | Gyms (cap) | Ends on |
|---|---|---|
| I | Dorian 25, Tamsin 30, Marisol 35, Rook 40 | **40** |
| II | Sahar 44, Corvin 48, Brann 52, Kaito 55 | **55** |
| III | Juno 59, Anja 63, Odessa 67, Ilsa 70 | **70** |
| IV | Bastian 74, Ysolde 78, Magnus 82, Nyx 85 | **85** |
| V | Celestine 88, Sigrun 90, the Festival 95, after the Champion 100 | **90** |

Every act climbs 15 and its last Warden sits on a multiple of 5: +5 a gym through Act I, as Reborn (Julia's badge
raises the cap to 25, Florinia's to 35, then 5 a badge) and Rejuvenation (5 a badge); then +4 +4 +4 +3 through Acts
II–IV; then 88, 90 and the Festival's 95.

**Why the act ends:** the dojo mentor (below) trains a team up to where its last act ended, so that number is a round
baseline: 40 through Act II, 55 through Act III, 70 through Act IV, 85 through Gloaming, 90 after Sigrun, 95 after the
Champion.

Before today: 25, 35, 40, 44, 48, 52, 56, 58, 60, ... (Dorian moved to Gym 1, every other Warden kept the 12-07 reboot
cap: a 10-level jump after Dorian, 2-level steps around Kaito). The 18:50 curve: 25, 30, 35, 40 | 45, 49, 53, 57 | 60,
64, 68, 72 | 75, 78, 81, 83 | 85, 90.

## What fit already

- **Wild Pokémon.** The Land and Cave tables of Badges 1–8 have medians 23, 28, 34, 38, 42, 46, 50, 54, inside the bands
  (`design/WORLD.md` §3: previous cap −3 to next cap −2). No table is under its floor. Tops over a lower cap came down to
  one under it (242 slots in the first pass, 44 in the second), and 74 "after Badge 4" overlay slots that topped out at 45
  moved down 1 to the new 44.
- **Route trainers** sit 3–5 under the caps; **most side-quest fights** 1–2 under their homes.

## What moved

Rule: a trainer whose Standard ace sat within 4 under (to 6 over) the cap it is fought at was tuned to that cap, and the
whole family (Standard *v*, Hard *v*+100, Casual *v*+200, every Pokémon) moves by that cap's change. The cap it is fought
at is its map's segment (`design/maps.json`), its side quest's home (Cap Lock) or its gym. Anything further under already
fits and stays. A trainer reused in two acts follows the first place it is fought.

**First pass (18:14, the 18:50 curve), 116 families:** Tamsin, Marisol −5; Rook −4; Sahar, Corvin, Brann, Nyx, Celestine
−3; Ysolde, Magnus −2; Kaito, Bastian −1; the rivals K2 −5, K3 −3, K4 −1, K6 −2 (the Gravenmoor altar step: written, not
yet on a built map), K7 −3, J2 −3; Thistle −5/−4; the Saltmere group (Juno J1, Lyra, Vesper, the theatre grunts), tuned to
the reboot's 30 when Dorian was Gym 2, −5; Meridian, the Hollow and the Octave bosses of Acts II and IV; late route
trainers −1/−2.

**Second pass (19:42, this curve), 323 families plus Juno's gym team:**
- −2: Kaito (58→56), Ilsa (74→72), Kestrel K4 (56→54), Bob (54→52), Vesper v1, Lento v50.
- −1: Sahar (46→45), Corvin (50→49), Brann (54→53), Juno (62→61), Anja (66→65), Odessa (70→69), Bastian (77→76); Kestrel K3
  and K5, Juno J2; Zara, Percival, the Lieutenant, the Directorate officers, Sergeant, Vell, Ostrander, Kemp, Sayle,
  Helene; Halden, Corran and the Octave chain v50; 179 route trainers.
- +1: Magnus (84→85), Percival v1 and Helene v2, Mallory, Penrose; 14 route trainers.
- +2: Nyx (86→88); Underveil's Barons, Kade, Mother Gutter, Zara v1; Aurelia's Terrace Warden, Sabine, Percival v2.
- +3: Celestine (88→91); Kestrel K7 (86→89); Captain Rowe, Brome; the Octave at the Great Tree v60 (89→92).
- Not moved: the Reflection (it mirrors you across four acts), Shiv v1 (home 90 through AN_SHIV), the Festival
  regulars (the Festival's 95).

Warden aces keep their margin over the cap: at it through Rook, +1 Sahar to Kaito, +2 Juno to Bastian, +3 Ysolde to
Celestine, +4 Sigrun (`overcap_std` in `tools/validate_trainers.py`). The rival maxima in `RIVAL_BATTLES` moved with them.

Kept legal at the lower levels: Rook's Kilowattrel runs Electroweb (was Discharge) and his Toxtricity Discharge (was
Overdrive; Hyper Voice stays its sound move for Throat Spray); Kestrel K3's Doublade Brick Break (was Sacred Sword);
Sahar's Sandaconda (Std and Hard) and Corvin's Amoonguss sit at 45 and 48 to keep Coil and Spore; Bob's Casual Jellicent
at 48 for Water Spout. Ilkley's Porygon2 runs Return: on the City field the AI then reaches for a field move.

## Cap Lock

Chapter *c* opens on Gym *c* − 1's cap from Chapter 3 on (`chapter_cap` in `042_CapLock.rb`; Rook is fought in the
middle of Chapter 5, before the Gala). Homes: Chapter 3 30, 4 35, 5 40, 6 44, 7 48, 8 52, 9 55 (Bob, Garret), 10 59,
11 63, 12 67, 13 70, 14 74, 15 78, 16 82, 17 85, 18 88, 19 90.

## The dojo mentor (Open Mats)

Mentor Tove stands on the Kaito Proving Dojo floor that every city's Pokémon Center Envoy opens
(`plugins/Prismfall Core/044b_DojoMentor.rb`, at (16, 13) of map 111). From four badges she offers **Open Mats**
(`SQ_OPEN_MATS`, Nadir's board, `plugins/Prismfall Trials/139_Quests_DojoMentor.rb`): win the Sparring Master's
Tactical Martial Spar or Full Six-Stance Bout in three different cities' dojos, then tell her. After that, in any dojo,
she raises every party Pokémon under the last finished act's cap to it, free: a real level-up (`pbChangeLevel`: the
level-up moves on the way, the evolution check; Everstones hold), never past the current cap, eggs and Shadow Pokémon
left alone. `tools/harness/run_dojo_mentor.rb` checks all of it.

## Dialogue

Each Warden from Dorian to Juno says, as the badge changes hands, that "Pokémon up to level N will heed you".
`mapgen/layouts/story_zzz_cap_lines.py` reads `GYMS` and sets N to the next Warden's cap in words (Marisol's, Rook's,
Sahar's, Corvin's, Kaito's, Juno's); Dorian's and Tamsin's live in `mapgen/gen_playhouse.py` and `gen_loomhouse.py`,
which the build regenerates. They now say 30, 35, 40, 44, 48, 52, (Brann has none), 59, 63.

## Two stragglers (2026-12-14, late night)

The shift rule only moves trainers that sat near the cap they are fought at, so two groups that were far under it stayed:
- **Pell Playhouse auditorium (Gym 1):** Florian, Rosalind and Ambrose were still at the first curve's Gym 1 (cap 15), Lv
  11–15, under Saltmere's own trainers (18–19). Now 19–22 on Standard and Hard, Casual −2; Flabébé is a Floette and
  Lillipup a Herdier at those levels.
- **Juno's partner team at the Gala** (`[RIVAL_JUNO,Juno,13]`, the Shatter tag battle): Lv 26–27 against the Hollow's
  38–40, with the player at Sahar's cap 44. Now 38–40 (Hard +1, Casual −2), between J1 (18–20) and J2 (45–48).

## Changing the curve again

Edit `GYMS`, the four copies above and the tests that pin it (`run_cap_lock.rb`, `run_kestrel_k5.rb`,
`run_dojo_mentor.rb`); shift trainers by the rule above; fix wild tops (`validate_encounters.py` and
`validate_badge_tiers.py` name every slot over its cap); run `story_zzz_cap_lines.py`, rebuild 174 193 213 233 274 293
(and set the two generators' numbers); then `tools/run_checks.sh`.

## 2026-12-15: the Weavers' Road trainers (Badge 1, cap 30)

Reuben: "everything related to the games balance is upto u to fix". The rule above keeps trainers that are already
under their cap. On the Weavers' Road, though, some sat under the road's own wild Pokémon (wild 23–28):
- the Grey Saltings' aces were 19;
- the Dyers' Ford's were 22;
- Gym 2's floor trainers were 22–25, in front of Tamsin's 28–30.

Each family moved by the same amount in Standard, Hard and Casual:

| Trainers | Change | Aces now |
|---|---|---|
| Sailor Morrow, Tuber Pip, Camper Ned (541) | +4 | 23 |
| Painters Morwenna and Ash (552) | +2 | 24 |
| Picnicker Bryony, Fisherman Hale (540) | +3 | 25 |
| Twins Bel & Bea (540) | +2 | 24 |
| Gentleman Bram (131) | +2 | 27 |
| Bug Catcher Nell, Lass Orla (131) | +4 | 26 |

The road now climbs from 23 at the Saltmere gate to 27 at Tamsin's door.

## 2026-12-15, later: trainer bands across the whole game

Reuben: "everything related to the games balance is upto u to fix". A scan of every route and gym-floor trainer in the
built maps against its map's cap (`segment` in `design/maps.json`) and its map's wild Pokémon found two problems.

**1. Act III families reused on Act IV–V maps,** 10–30 levels under. Examples:
- the Underveil and Gloaming gym floors had 50–69 in front of Wardens at 84–91;
- the Drowned Road had 66–69 at a cap of 85.

**2. Act V families reused on earlier maps,** over the cap:
- the Blind Road and the Gloamwood Verge had 89–95 at a cap of 88, above Celestine's ace;
- the Dry Tide had 93–94 at a cap of 78. Rev 2 sends you there in Ch13.

The bands:

| Who | Band (Standard ace) |
|---|---|
| Route and town trainers | cap −5 to cap −2 |
| Gym floors | cap −4 to cap −2 |
| Before Gym 1 (no earlier cap) | at least the map's wild median |
| Anything over the cap | brought down to cap −2 |

How each case was handled:
- **A family fought on one map only** moved in place, in Standard, Hard and Casual alike. That covers 19 families:
  - Lacecliff Walk +4/+5 and Marram Down +3 (before Dorian);
  - Brinecut Mine +3/+6, Frostflat Causeway +5, Brassfall +3;
  - Gullcry Cliffs, Frostwick Pass and Rimewood Path +2;
  - Underveil's Sump Docks and the Drownings' Ondine +11;
  - the Blindwater's Sten −7, the Dry Tide's Ashkaar scout −12.
- **A family fought on several maps** keeps its team where it fits. The off-band map gets its own version: 81, or 82
  for a family's second off-band map. Hard is +100 and Casual +200, as everywhere. There are 41 of these on 20 maps.
  `mapgen/layouts/story_zzz_trainer_bands.py` points those maps' battle calls at their versions.
- **Raised by 8 or more:** a Pokémon past its level-up evolution evolves. The exceptions are Pokémon with a set form or
  ability, which keep their species.

Left as they are:
- the Octave chain and the sister-game Festival cameos: optional, and they have Cap Lock;
- the war-front maps 920–927: labelled segment 10, but their teams (89–90) are built for the Ch18 war;
- the first two routes, where trainers match their Lv 4–8 wilds.

The scan is `python3 -I tools/audit/trainer_bands.py` (`--all` lists every trainer). It reads the built maps, so
re-run it after a rebuild or a cap change. After this pass it flags none of 469 trainers.

## 2026-12-15, night: gifts meet you in your band; early gifts are promised
- **The band floor** (`plugins/Prismfall Trials/006_Trials_EventMons.rb`, `EventMons.level_floor`): a gift, a catchable
  event fight, an event boss and a Pokémon that joins after one arrive at their listed level or the last Warden's cap
  − 3, whichever is higher (the same floor as the wild tables, `design/WORLD.md` s3). The 12-14 strength floors had moved
  many gift quests late without moving their levels (Joltik Lv 22 at 8 seals, Timburr Lv 24 at 12). Eggs and entries
  with `:fixed_level` keep theirs. Seals 1 / 8 / 12 / 18 give floors 22 / 52 / 67 / 87.
- **Promised gifts** (`:floor`, `:promise`, `:arrives`): a gift the story gives before its line's act plays its scene,
  is promised, and arrives with the seal that allows it, to the party or the PC
  (`:prismfall_badge_awarded`). These were the four Revision 27 left over:

| Gift | Scene | Line floor | Arrives |
|---|---|---|---|
| Tandemaus "Plus-One" (`EL_TANDEMAUS`) | the crate woman, Ferrow's quay | 8 (Maushold, B) | a parcel from Saltmere |
| Eevee "Understudy" (`EL_UNDERSTUDY`) | Dorian's badge, 154 | 12 (the Eeveelutions, A) | a hatbox from the Playhouse |
| Sinistea (`EL_SINISTEA`) | Dame Rosamund's trunk, 547 | 12 (Polteageist, A) | wrapped in a Thistledown programme |
| Frigibax "Sledge" (`CH15_SLEDGE`) | the Skaldfast convoy, 920 | 16 (Baxcalibur, S) | a sledge-crate |

- **Quest moved to its line's floor:** the Beauty Contest (Feebas, Milotic A) at 12 seals. (The Painted Slab's
  Galarian Yamask stays at 4: Runerigus is D, and its line has no floor of its own.)
