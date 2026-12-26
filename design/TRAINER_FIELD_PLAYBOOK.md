# Trainer Field Playbook

> **PARTLY STALE (2026-12-26).** Teams have changed since this was written, and trainers' field plays are now scored by `Prismfall Field Effects/012_FieldEffects_TrainerPlays.rb`. Check a team in `pbs/trainers.txt` before relying on a line here. See `CANON.md` at the repository root.


How every important opponent uses their field (SPINE Revision 10, item 4). For each one: the field, the game plan, the
transition play, how they answer the obvious flip, and what the player is meant to do about it.

- Data: `pbs/trainers.txt`. **Since 2026-12-09 that file is the source: edit it directly**, then run
  `python3 -I tools/validate_trainers.py`. The generator `tools/trainer_gen/gen.py` is retired (it still holds the
  pre-reboot teams and refuses to run without `--pre-reboot`). The sets described below predate the 2026-12-07 reboot
  where the PBS has moved on.
- Field rules: `design/FIELDS.md`. Level curve and difficulty tiers: `design/BALANCE.md`.
- Sets below are **Standard**. Hard adds a Pokémon and sharper sets; Casual drops one Pokémon and the nastiest tool
  (usually the seed, the weather or the transition move).
- Check any time: `ruby tools/trainer_gen/dump_fields.rb && python3 -I tools/trainer_gen/field_fit.py --all`
  (lists each team's field hooks and fails on a move or ability the field switches off).

"Transform strike" = the move that completes a field change hits 1.3× harder. A "stage play" changes a stage inside
the same field (no strike unless the field says so).

## 1. Which field each battle is on

Gym battles get their field from `Prismfall.gym_battle(n)`. Everything else in this table is set by
`FieldEffects::TRAINER_FIELDS` (source: `design/FIELD_DEFAULTS.yaml` → `exceptions.trainers`, all difficulty variants
listed), so the team meets the field it was built for wherever the event stands. A `setBattleRule("field", X)` in an
event still wins.

| Battle | Trainer (Standard version) | Field | Set by |
|---|---|---|---|
| K1 tutorial | `RIVAL_KESTREL` 10–12 | none | TRAINER_FIELDS (now also covers the Hard/Casual variants) |
| Thistle, Briarwick pylon (before Gym 2) | `HOLLOW_THISTLE` 0 | Silkwood | TRAINER_FIELDS (round 2) |
| Gyms 1–18 | `LEADER_*` 0, Juno 30–32 | signature field | `gym_battle` (also sets double for Gyms 2, 6, 11, 16, 17 and single for Gym 1) |
| J1, Saltmere promenade (before Gym 1) | `RIVAL_JUNO` 10–12 | Meadow | TRAINER_FIELDS (the map default is Beach) |
| Round 2 story fights: Wick, Quent 0–2, Sable, the Mourner, Marchetti 0–2, Kroll 0–1, the Eevee Octave | see §6 | see §6 | TRAINER_FIELDS |
| War soldiers, captains and partners (Ch19, the Battle of the Glass Dunes) | `ASHKAAR_*`, `ISENMAR_*` 0–2, `LEADER_SIGRUN`/`LEADER_MARISOL` 19 | map default (920 Desert, 924 Cinderglass, 925 Bleed, 926 Desert → flood / glass) | map |
| Ch16–21 story fights (2026-11-25): Grane, Tull, Mallory + Kade (Corrosive Mire), Mother Gutter (Corrosive Mire / the Moon Market), the Terrace Warden (Underwater), Captain Rowe (Fairy Tale), the lines (920 Frozen Lake, 924 Desert, 925 Bleed), the Grounds Ladder (each pavilion's field, `GroundsLadder::ROSTER`) | see the notes in gen.py and BALANCE.md §9e | as listed | the event's `setBattleRule("field", ...)` / the map default (no TRAINER_FIELDS entry yet) |
| Teo, Ebbmouth mill-race | `HOLLOW_TEO` 0 | Water Surface | TRAINER_FIELDS (the Reyes cellar map is Cave) |
| K2, Gullcry Cliffs | `RIVAL_KESTREL` 20–22 | Mountain | TRAINER_FIELDS |
| K3, Ossuary exit | 30–32 | Desert | TRAINER_FIELDS |
| J2, Mirefen stilt-walk | `RIVAL_JUNO` 20–22 | Corrosive Mire | TRAINER_FIELDS |
| K4, Ironreach Open final | 40–42 | Colosseum | TRAINER_FIELDS |
| K5, Skyreach | 50–52 | Stormfront | TRAINER_FIELDS |
| K6, Hollow Cathedral | 60–62 | Hollow Cathedral | TRAINER_FIELDS (the event may flicker it to the Bleed) |
| K7, Gloaming | 70–72 | Fairy Tale | TRAINER_FIELDS |
| Festival bracket: J4, K8, K9, Marisol/Anja/Rowan 90, Celestine/Sigrun/Kaito/Ysolde/Odessa 92, Brann 96, Valen 0 and 1 | | Prism Arena | TRAINER_FIELDS (see the note below) |
| Hijack: Voss, Quent 99, Aurelius | | Prism Arena | Core Festival stage |
| Ch21 tag foes (version 21) | | Prism Arena | TRAINER_FIELDS |
| Dask (Ruin QF) | `ARCHSEER_DASK` 92 | Inverse | TRAINER_FIELDS |
| Morwen's Echo | `ECHO_MORWEN` 90 | Hollow Cathedral | TRAINER_FIELDS |
| Pageant Bout (Dorian + Rook) | `LEADER_DORIAN` 90 | Grand Stage | TRAINER_FIELDS |
| Ruin Gyms 15–18 | `LEADER_MAGNUS/NYX/CELESTINE/SIGRUN` 1 | Factory / New Moon / Fairy Tale / Dragon's Den | TRAINER_FIELDS |

**Festival bracket field: a decision that needs confirming.** `FIELDS.md` and `FIELD_DEFAULTS.yaml` said bracket rounds
fall back to the Temple-Arena's Grand Stage; `story/08_ACT_V.md` (J4, Kestrel, Valen) says the bracket is fought on
the cycling Prism Arena. The teams here follow the story, and the yaml entries make it so. To go back to Grand Stage,
delete the `PRISM_ARENA` bracket lines from `exceptions.trainers` and run `ruby tools/field_defaults_to_rb.rb`.

## 2. Early game (Chapters 0–2, Gyms 1–3)

**SPINE Revision 14 swapped Saltmere and Briarwick.** Gym 1 is Dorian (Saltmere, Normal, Grand Stage, cap 15, single);
Gym 2 is Tamsin (Briarwick, Bug, Silkwood, cap 19, double). Route order: Ferrow's Landing → coast → Saltmere → inland
→ Gossamer Wood / Briarwick → north → Rimewood / Frostwick → Ebbmouth. Trainer IDs did not change
(`[LEADER_DORIAN,Dorian,0]`, `[LEADER_TAMSIN,Tamsin,0]`); `Prismfall::GYMS` (Core) now has Dorian at index 1. Which
route map sits on which stretch is provisional until `design/SWAP_GYM1_GYM2.md` lands (one table, `routes.py` `PLAN`).

Design rule for this stretch: one new field idea per fight, the Gym Guide's advice must work, the Warden's counter to it
is one Pokémon the player can remove, and Standard is tuned against a realistic early team in the harness (§6).

### K1: Kestrel — no field (Tidewatch Station, Lv 5, can be lost)
The starter with the type edge, Lv 5, **no type move** on Standard (Scratch / Growl, Tackle / Tail Whip, Tackle /
Growl), as Reborn's Victoria and Rejuvenation's Ren open. With the type move it won 60 of 60 against realistic Lv 5
starters; without it the player wins about one in six, the upset the script has a line for. Hard keeps the type move
and adds Starly; Casual is Lv 3. (A non-Gen 1 pick gets its level-up moves from Core, so the type move may be back.)

### J1: Juno — Meadow (Saltmere promenade green, before Gym 1, cap 15)
Cottonee 13 *(−C)*, Petilil 13 *(−C)*, Bounsweet "Sweetpea" 13, starter 15 (unevolved). Hard adds Fidough.
- **Plan.** Fairy Wind and Razor Leaf are ×1.5 in the Meadow breeze; Leaf Guard is always on; Petilil's Growth and
  Aromatherapy keep the Grass side going.
- **Transition play.** A Prankster **Grassy Terrain** turns the Meadow into a Flower Garden at once, the field she
  will defend at Gym 9; the terrain lasts 8 turns there.
- **Counterplay.** Two Fire attacks burn a Meadow (one in sun); the friendliest place to learn that.

### Gym 1: Dorian — Grand Stage, single battle (cap 15)
Reuben's locked troupe (2026-11-23): Smeargle 9, Chatot 11, Hisuian Zorua 11, Ditto 11 *(−C)*, Kecleon 12 *(−C)*,
**Meloetta 14** (ace); skill 100 (the ace waits for last). Hard: Sash Smeargle (Parting Shot), Sing Chatot 13, Hisuian
Zorua 12 (Synthetic Seed, Shadow Sneak), Imposter Ditto, Protean Kecleon 13, Meloetta IV 12. Casual: Smeargle 7,
Chatot 10, Zorua 10, Meloetta 13.
Reference: Reborn's Julia and Rejuvenation's Venam bring six at cap −3 .. cap with berries, a Gem and field plays.
- **The show builds.** Smeargle's Fake Out and Pay Day are showpieces (×1.5); Relic Song is a damaging sound move.
  Two of a kind raise the applause; any crit does too. At Standing Ovation Meloetta's **Sing never misses**, every
  attack gets +1 crit stage and Normal types bask (1/16).
- **No Chatter, no Echoed Voice, no Round on Standard.** In the harness a sound-move Chatot on the Grand Stage
  (Normal ×1.3 and sound ×1.3–1.5 on STAB) swept realistic teams: Echoed Voice 8%, Round 13%. Standard Chatot is Peck /
  Confide / Encore / Growl, a nuisance, not a sweeper; Hard has Sing (its Lv 13 move) and no damaging sound move.
- **Ace: the Act One Matinee.** Meloetta (Serene Grace, Hardy, IV 0 / EV 0, no held item) is the 1-bar
  `:DORIAN_MELOETTA_MATINEE` (Bosses 111): every stat ×0.80 (Hard ×0.85, Casual ×0.78), no pips, no status immunity.
  Relic Song swaps Aria ↔ Pirouette and takes the Normal ×1.3 only: Grand Stage's sound boost skips it
  (`102_Field_GrandStage.rb` `:not_moves => [:RELICSONG]`). Hisuian Zorua's Illusion wears Meloetta's face.
  Full power is the post-game Crownhaven Encore (`PG_MELOETTA`) and the Festival Pageant Bout (v90: Lv 90, Throat Spray).
- **Counterplay.** Rock and Ghost (Nacli, Dwebble, Sandygast), stalling moves to calm the crowd, KO the singers first.
  No Fighting type exists before Gym 1 (Rev 16 distribution).
- **The Saltmere audience (SPINE Rev 19).** The townsfolk met set the opening stage (0–6: 1, 7–13: 2, 14+: 3), and
  from a good house up your fans heal your side 1/16 a round. At Standing Ovation a good house lets his troupe bask
  at half; a full house makes it yours: only your side basks, only your attacks get the crit stage, and Jigglypuff's
  Sing can miss (done 2026-11-20). Standard (realistic six, 180 runs each): sparse 45%, good 63%, full 73%; Lv 14 team
  22 / 32 / 45%; Hard prepared 33 / 50 / 62%. Before the rules: 43 / 52 / 45%.

### Pallbearer Thistle — Silkwood (Briarwick, before Gym 2, cap 19)
Dustox 16, Foongus 17 (not on Casual), Phantump "Lowmarsh" 18. Hard adds Whirlipede.
- **Theme.** A weaver's Bug/Poison team (02_FACTIONS) plus the glassed Phantump named for her Quiet Town.
- **Plan.** Dustox glides on the silk (Bug-type fliers: Flying ×1.2) and Shield Dust ignores the player's add-ons;
  powders are ×1.2 accurate; Leech Seed and Mega Drain outlast a team slowed by fresh silk.
- **Transition.** She doesn't burn her own trade's wood, but if the player does, Embers favour Grass and Ghost and
  heal her Grass types; two growing moves turn the ash into a Meadow.
- **Version.** The Ch0–2 script now says version 0, matching the PBS (named admins count rematches from 0).

### Gym 2: Tamsin — Silkwood, double battle (cap 19)
Joltik 14 + Surskit 15 lead, Dwebble 16 *(−C)*, Swadloon "Bobbin" 19; skill 100. Hard adds Vivillon (Rage Powder) and
sharper items (Focus Sash, Eviolite, Silver Powder, Damp Rock).
- **Theme: "a thread holds because it's twisted with others."** Every Pokémon makes its partner better.
- **Lead pair.** Surskit's **Rain Dance** wets the silk (every Electric move ×1.2) for Joltik's **Electroweb**, which
  in a double hits both foes (×1.5, never misses, Speed −1, 30% paralysis); rain also doubles Surskit's Speed.
- **The bird answer (Rev 16 study, point 2).** Birds are common before Gym 2 and Flying is the obvious answer to Bug,
  so **Dwebble** replaced Spidops: Smack Down grounds a bird into the silk (non-Bug fliers are ×0.8 there anyway) and
  Rock Tomb slows both answers; Electroweb hits them for 2×. Spidops held 51 of 52 harness losses.
- **Back line.** Bobbin holds the **Telluric Seed** (+1 Def, +1 Sp. Def, −1 Speed) and Protect; its Razor Leaf hits both.
- **Answer to the flip.** Three Fire attacks set the wood ablaze; the rain halves Fire and douses a Wildfire to Embers.
- **Counterplay.** Fire and Rock (before her: no Fire / Rock / Flying gift; wild Fire and Rock ≤ 4%), spread moves,
  knock Surskit out before it rains.

### Teo — Water Surface (Ebbmouth, before Gym 3)
Carvanha 19 (not on Casual), Arrokuda 20, Chewtle "Snapper" 21. Hard adds Basculin.
- **Plan.** A Swift Swim rush (Arrokuda; Snapper has Swift Swim too) with Water ×1.5. No transition play on purpose:
  this fight introduces the field one battle before the gym teaches its changes.

### K2: Kestrel — Mountain (Gullcry Cliffs, cap 23)
Staravia 21 *(−C)*, Sandile 21 *(−C)*, Honedge "Morwen" 21, starter 23. Hard adds Deino; Hard Morwen dropped Swords Dance
for Fury Cutter (Swords Dance + Shadow Sneak swept prepared teams).
- Flying ×1.2; Staravia's **Telluric Seed** gives +1 Speed and a Tailwind for his side (6 turns here). Rock is ×1.5
  on the cliffs (Sandile's Rock Tomb) and Moxie snowballs. Stall the Tailwind out with Protect.

### Gym 3: Marisol — Water Surface (cap 23)
Pelipper 19, Chinchou 20 *(−C)*, Buizel 20, Gyarados "Lucky" 23. Hard: Lanturn for Chinchou, + Dewpider, Floatzel for
Buizel, Tailwind Pelipper, Ice Fang Lucky.
- **Plan.** Water ×1.5, Swift Swim without rain, and the player's grounded non-Water Pokémon wade at ×0.75 Speed.
  Lucky's **Whirlpool** is ×2 here and traps.
- **No Dive (round 3).** The Water Surface ↔ Underwater loop strikes ×1.3 both ways (Dive in, Dive out): it was 103
  knockouts in 60 harness runs, so neither Standard nor Hard Lucky has Dive. **Loop fixed (field owner, 2026-11-20):**
  Dive now moves the battle on the turn it strikes, diving down is the only transform strike and surfacing is not
  (`:strike_turn` / `:boost => false`), so one Dive is one change. Lucky can have Dive back if wanted.
- **Answer to the flip.** Chinchou's Volt Absorb takes the Electric answer and its Spark is ×1.5 against grounded
  targets; Pelipper's Flying moves cover Grass.
- **Counterplay.** Electric from a Pokémon that isn't grounded, or Grass; hazards and Ground moves fail on the water.
- **The Fire starter's way in (2026-11-20):** Emolga, 5% at night in the secret Rimewood Glade (563): airborne, so
  the surface doesn't slow it, and faster than everything but Swift Swim Buizel. A Fire-starter six with it wins 42% on
  Standard (without it 0–3%); BALANCE.md §9.
- Standard tuning: Buizel for Floatzel (Ice Fang Floatzel was a top killer), Modest Lucky, Oran Berries.

### Route trainers, Chapters 0–3
One or two field-aware choices each, level-up moves, no bag items (`routes.py`; levels by map id, `PLAN`):

| Map | Field | Stretch, levels | Touches |
|---|---|---|---|
| 520 | Meadow | Gym 1, 4–6 | Run Away (+1 Speed on entry) on Lillipup |
| 541 coast | Beach | Gym 1, 8–10 | Mud-Slap and Mud Shot are ×2 (Bunnelby, Nacli) |
| 544/545 Brinecut Mine | Cave | Gym 1, 9–12 | Rock Head Geodude and Aron (safe from a cave-in), Rock Tomb ×1.5 |
| 151–153 Pell Playhouse | Grand Stage | Gym 1, 10–13 | Echoed Voice and Round (sound), Fake Out (showpiece), Teeter Dance: the applause climbs before Dorian; Herdier became Lillipup at the new level |
| 145 Pageant Hall | Grand Stage | after Gym 1, 15–16 | the Hollow tag battle |
| 540 | Meadow | Gym 2, 15–17 | Run Away (Sentret, Doduo), Fairy Wind ×1.5, Sunkern's Growth |
| 546 Thistledown Manor | Hollow Cathedral | Gym 2, 16–17 | Gastly's Lick (always paralyzes), Cursed Body, Night Shade ×1.5 |
| 521 | Meadow | Gym 2, 15–16 | Run Away, Leaf Guard; Shinx became Luxio; Dell's Caterpie and Metapod still refuse to evolve (the joke) |
| 524 Gossamer Wood | Silkwood | Gym 2, 16–18 | Swarm, String Shot, Struggle Bug; Blipbug and Seedot became Dottler and Nuzleaf; Bram's Sizzlipede shows "Embers are catching in the silk..." |
| 131/132 Loomhouse | Silkwood | Gym 2, 15–17 | Swarm bugs; Spewpa and Tarountula became Vivillon and Spidops; Ranger Ash's Beautifly holds a Telluric Seed |
| 525 Deepwood | Silkwood | after Gym 2, 19–20 | Compound Eyes, Swarm; Ledyba became Ledian |
| 560–564, Rimewood, Tidelock | as before | Gym 3, unchanged | as before (Chinchou with an Elemental Seed in the Tidelock) |

## 3. Gyms 4–18

### Gym 4: Rook — Neon Grid (27)
Luxio, Electabuzz, Toxtricity, Rotom-Wash "Camera".
- **Plan.** Electric ×1.5. Toxtricity's Eerie Impulse drops Sp. Atk three stages here; Camera's Hydro Pump carries
  the grid's 30% paralysis, which feeds its Hex.
- **Seed.** Electabuzz: **Synthetic Seed** (+1 Sp. Atk and Magnet Rise).
- **Stage play / answer to the flip.** The player blacks the grid out with two quakes or two floods. Charge (Luxio,
  Electabuzz, Toxtricity) reboots it in two uses and gives +1 Sp. Atk here; Luxio's Bite is his hedge while it is
  dark (Dark ×1.3). Electabuzz floats over the quakes and Camera levitates.
- **Counterplay.** Ground types, then keep the grid dark: Electric damage swings between ×0.5 and ×2 in a fixed
  cycle that can be read. Camera's own Hydro Pump counts toward a Blackout.

### Gym 5: Sahar — Desert (31)
Hippopotas, Sandaconda, Krokorok, Claydol "Effigy".
- **Plan.** Sand Tomb ×2, Dig ×1.5, Ground types take ×0.67 from special attacks, sandstorm lasts 8 + 3 turns.
- **Seed.** Sandaconda: **Telluric Seed**.
- **Stage play / answer to the flip.** Rain or three floods wake a Superbloom (Grass ×1.5). Sand Stream, Sand Spit
  (it triggers when the Water move lands) and two of Krokorok's Fire Fangs each bake it back to dunes.
- **Counterplay.** Grass, with rain timed after Hippopotas and Sandaconda are down. Water is ×0.8 here.
- She makes no cross-field change herself. A player's two searing moves (Overheat, Eruption...) fuse her dunes into the
  **Glass Dunes** (Fire ×1.2, no sand, no Dig), and her quakes crack the glass back into her Desert in three (her
  `[:DESERT, 1] => 22` want rewards that; each crack also leaves broken glass on the player's side, and the player's
  Fire anneals a crack; Effigy's Rapid Spin sweeps the broken glass off her side); the sea-storm (heavy rain) is the
  only way to the flood. Left four rounds without Fire the glass cools into Mirror Glass (Rev 24).

### Gym 6: Corvin — Corrosive Mire, double battle (35)
- **Doubles (Round 2).** Lead Weezing + Amoonguss. Weezing's Heat Wave hits both foes (and each use scorches grounded
  non-Fire foes 1/8 on the mire); Protect on the frail pair; Crobat's Tailwind; Ward's Baneful Bunker. Hard: Rage Powder
  Amoonguss redirects, Fake Out Salazzle, Wide Guard Ward (Amoonguss only learns Rage Powder at 40).
Galarian Weezing, Crobat, Amoonguss, Drapion, Toxapex "Ward".
- **Plan.** Poison ×1.5 and it hits Steel; Venoshock is always doubled against grounded targets; Poison types
  fling poison each turn and heal 1/16. Ward's Merciless gets +1 Attack on entry and crits whatever is poisoned.
- **Seed.** Crobat: **Synthetic Seed** (+1 Atk, +1 Sp. Atk, holder poisoned; a Poison type cannot be poisoned).
- **Transition play.** Weezing's **Heat Wave** ignites the marsh gas (1/8 to the player's grounded non-Fire Pokémon
  per use) and the second one burns it off to a Wasteland with a transform strike. Quakes are halved there, which
  blunts the Ground answer; his team keeps Poison ×1.2 and Toxic Boost.
- **Answer to the flip.** The player's Fire does the same thing to him; Ward's Scald answers Fire types. Weezing
  never has Misty Surge (Misty Terrain purifies the mire).
- **Counterplay.** Ground and Psychic before the Wasteland; Misty Terrain or two Purifies to wash the field away.

### Gym 7: Brann — Volcanic (39)
Torkoal, Camerupt, Magmortar, Arcanine, Coalossal "Anvil".
- **Plan.** Lava Plume and Earth Power prime an eruption at the end of the round: his Fire types get +1, lava
  rains on the player's grounded Pokémon, hazards are blown away. Drought halves Water.
- **Seed.** Camerupt: **Elemental Seed** (+1 Atk, Sp. Atk and Speed; the burn cannot touch a Fire type). It also
  has Magma Armor now (+1 Def on entry, 1/16 a turn, +1 Def/Sp. Def per eruption).
- **Transition play.** After a quench, three Lava Plumes (Torkoal, Camerupt) re-melt Cinderglass to Volcanic.
- **Answer to the flip.** The quench is the intended answer, so Anvil is built for Cinderglass: Steam Engine gains
  Speed every turn there and Rock Slide is ×1.3 on obsidian.
- **Counterplay.** Rain Dance is the best single move in this fight: it replaces the sun and quenches the field at
  once. Otherwise two Surfs, with Torkoal removed first.
- Removed: Stealth Rock on Torkoal and Coalossal (his own eruptions blew it away) and Yawn (eruptions wake sleepers).

### Gym 8: Kaito — Colosseum (43)
Hawlucha, Machamp, Hitmontop, Conkeldurr, Lucario "Memory".
- **Plan.** Punches and kicks ×1.2 on top of Fighting ×1.2; every knockout gives +1 Attack; two knockouts start a
  Frenzy (+1 crit stage for everything).
- **Seed.** Hawlucha: **Synthetic Seed** (+1 Attack, Focus Energy, Taunted). Eating it powers Acrobatics up; the set is
  four attacks. On Hard it also triggers Unburden; Standard Hawlucha is Limber since round 4 (§8b).
- **Abilities.** Machamp's No Guard is +1 Attack on entry; Memory's Inner Focus is +1 crit stage, with a Scope Lens.
- **Stage play.** The Frenzy comes from knockouts. Nobody on the team uses a quake (three would drop the pit into a Cave).
- **Counterplay.** Two stalling moves calm a Frenzy. Psychic (special Psychic is booed, ×0.8), Flying, Fairy,
  Intimidate; burns except on Conkeldurr.

### Gym 9: Juno (J3) — Flower Garden (47)
Whimsicott, Shiinotic, Lilligant, starter, Tsareena "Sweetpea".
- **Plan.** Grow the garden: Whimsicott's **Telluric Seed** (+1 stage on entry, Ingrain, +1 Sp. Def), Prankster
  Growth and Leech Seed, Lilligant's Aromatherapy, and every second Grass attack. Petal Dance is a petal move and
  Own Tempo never tires of it.
- **Answer to the flip.** Fire prunes the garden a stage per hit; her answer is regrowth speed. At stage 5 the
  overgrowth makes Grass weaknesses neutral, but two Fire attacks then set it ablaze. If that happens, Growth and
  Leech Seed turn the Embers back into a Meadow.
- **Counterplay.** Hold Fire until stage 5 and burn it down, or cut it back early with Fire and blades. Acid moves
  reset it to stage 1. The harness challenger won this way in 8 turns: the garden is strong and flammable by design.

### Gym 10: Anja — Frozen Lake (51)
Alolan Ninetales, Cloyster, Beartic, Walrein, Avalugg, Mamoswine "Matriarch".
- **Plan.** Ice ×1.5, Slush Rush without hail, Aurora Veil without hail, priority and Ice Shard slide for +1 Speed.
- **Seed.** Matriarch: **Elemental Seed** (+2 Speed for 1/8 HP).
- **Transition play.** Avalugg's **Body Press** and Matriarch's **High Horsepower** are heavy blows; three crack the
  lake to open water with a transform strike. That halves the challenger's Fire moves and feeds Walrein's Surf and
  Cloyster's Razor Shell.
- **Answer to the flip.** Melting the lake is what a Fire team does anyway, so the destination is covered above.
  Each of her Ice attacks refreezes one crack, and Blizzard / Freeze-Dry refreeze open water in three.
- **Counterplay.** Fighting and Steel rather than Fire; Electric and Grass once it is water.
- Matriarch uses High Horsepower instead of Earthquake: quakes lay Spikes on both sides here and fail on open water.
- **Rev 24 field audit:** sunlight no longer melts the lake at once. Three rounds of sun thaw it (each of her Ice
  attacks sets the thaw back a round, and Ninetales's Snow Warning ends the sun), so a Drought or Sunny Day player
  has to hold the sky for three rounds; only Desolate Land melts it at once. Win rates: `BALANCE.md` §9c.

### Gym 11: Odessa — Stormfront, double battle (55)
- **Doubles (Round 2).** Lead Pelipper + Noivern: Pelipper's Tailwind (6 turns here) and **Wide Guard** against the
  Rock Slides and Discharges a flock fears; Noivern's Hyper Voice and Swanna's Icy Wind (wind, ×1.2) hit both foes;
  Oricorio's Helping Hand; Kilowattrel and Pelipper carry Protect.
Pelipper, Swanna, Pom-Pom Oricorio, Noivern, Kilowattrel, Corviknight "Taxi".
- **Plan.** Hurricane and Thunder never miss; Tailwind lasts two turns longer. Kilowattrel's Wind Power arrives
  charged; Swanna's Big Pecks is +1 Defense on entry.
- **Seed.** Oricorio: **Elemental Seed** (+1 Speed and Charge, so the first Electric Revelation Dance is doubled).
- **Transition play.** Noivern's **Sunny Day** twice tears the storm open into a Rainbow: added effects are doubled
  (Air Slash flinches 60%, Hurricane confuses 60%) and Normal is ×1.5 for Hyper Voice. No strike: it is a status move.
- **Answer to the flip.** Electric and Rock are the answers. Kilowattrel replaces Talonflame as the Electric check;
  Taxi's Iron Head handles Rock and Ice.
- **Counterplay.** Electric is ×1.3 here for the player too; Smack Down is ×2. Defog brings the storm back.
- No Drizzle any more: in rain the Stormfront's lightning strikes every airborne non-Electric Pokémon, which was her
  own team.

### Gym 12: Ilsa — Mindscape (59)
Bronzong, Musharna, Espeon, Gothitelle, Reuniclus, Hatterene "Hush".
- **Plan.** Trick Room (it lasts 7 turns here), Psychic ×1.5.
- **Transition play.** Hush's **Psychic Noise** is a damaging sound move: the third one cracks the dream into the
  Inverse Field with a transform strike. There the Dark, Ghost and Bug answers are resisted, Psychic hits Dark
  types for double, and Trick Room lasts 8 turns. Lucent sits in the Reverse Kingdom; this is home.
- **Answer to the flip.** Three Dark attacks curdle the dream into a Nightmare (Dark ×1.5). Two Calm Minds
  (Musharna, Espeon, Gothitelle) soothe it back; Reuniclus's Focus Blast is for the Dark types.
- **Counterplay.** Dark and Ghost early, Taunt on the Trick Room setters, and Topsy-Turvy rights an inverted field.
- Psychic Noise is not in the base learnset data (it is a Scarlet/Violet TM); it is on the validator allowlist.

### Gym 13: Bastian — Crystal Cavern (63)
Carbink, Alolan Golem, Aurorus, Dusk Lycanroc, Rhyperior, Gigalith "Geode".
- **Plan.** Light moves ×1.5 (Power Gem, Dazzling Gleam, Flash Cannon, Ancient Power), Rock ×1.3, screens last two
  turns longer.
- **Seed.** Geode: **Magical Seed** (+1 Sp. Atk and a Light Screen, 7 turns here) against Water and Grass specials.
- **Transition play.** A miner's blast: Golem's Galvanized **Explosion** shatters the crystals into a Cave with a
  transform strike. Rock is ×1.5 there, Stealth Rock cuts twice as deep and Aurorus's Hyper Voice echoes (×1.5).
  Three Earthquakes do the same more slowly.
- **Answer to the flip.** One Dark Pulse darkens the cavern. Two light moves relight it (Carbink, Aurorus, Geode).
- **Counterplay.** Water, Grass, Fighting, Steel; darken the cave to strip the light boosts.
- Geode lost Sand Stream: a sandstorm blots out his own crystals.
- **Rev 24 field audit:** the caverns are underground, so Sun, Rain and Hail can't start here (as in the Cave):
  Water and Grass answers don't get their weather, and Dark Crystal can no longer be relit by sunlight (two light
  moves still do). Win rates: `BALANCE.md` §9c.

### Gym 14: Ysolde — Hollow Cathedral (67)
Sableye, Spiritomb, Dusknoir, Cofagrigus, Gengar, Chandelure "Vigil".
- **Plan.** Ghost ×1.5, Will-O-Wisp never misses, Fire moves burn as ghostfire (also Ghost), Mystical Fire ×1.3.
- **Seed.** Cofagrigus: **Magical Seed** (+1 Sp. Def on top of Mummy's +1).
- **Stage play / answer to the flip.** Three holy moves (Dazzling Gleam is one) consecrate the nave and weaken
  Ghost. Two Ghost rites by a Ghost type bring the spirits back: Spiritomb's Curse, Gengar's Destiny Bond.
- **Counterplay.** Dark types (Cofagrigus's Body Press and Dusknoir's Brick Break are waiting), Normal moves (the
  veil is thin: Normal hits Ghost here), or consecrate and keep her rite users down.
- She has no route to the Inverse Field (nobody on the team learns Shadow Force or Boomburst).

### Gym 15: Magnus — Factory (71)
Ferrothorn, Excadrill, Kingambit, Klinklang "Mark One", Scizor, Metagross "Engine".
- **Plan.** Steel ×1.5, Gear Grind ×2, Gyro Ball ×1.5, hammers ×1.3 (Engine's Hammer Arm).
- **Seed.** None since round 4 (§8b): Mark One holds a Sitrus and starts the line with Shift Gear (+1 Defense as well
  here); the seeded +1 Attack / +1 Speed entry made its x2 Gear Grind a one-Pokémon sweep.
- **Transition play / answer to the flip.** Three quakes or one explosion wreck the Factory into a Scrapyard, and
  Earthquake is the natural anti-Steel move. Mark One's Magnet Rise dodges the quakes (+1 Speed here) and, with
  Wild Charge, restarts the line: three charging moves, transform strike on the third if it is Wild Charge.
- **Counterplay.** Fire, Fighting, and wrecking the place: in the Scrapyard Shift Gear fails and Water is super
  effective on Steel.
- Nobody on his team quakes or explodes any more (Excadrill and Engine did), and Excadrill is Mold Breaker: Sand
  Rush could never work indoors.
- **Rev 24 field audit:** indoors means no weather at all now: a player's Drought or Sunny Day fails here (the
  crucibles' Fire ×1.2 is still there for Fire answers). Win rates: `BALANCE.md` §9c.

### Gym 16: Nyx — New Moon, double battle (75)
- **Doubles (Round 2).** The illusion double: Grimmsnarl's Prankster screens beside Weavile's Fake Out; Umbreon's
  Snarl (Dark spread, ×1.5) and Helping Hand; Malamar keeps Protect.
Grimmsnarl, Weavile, Malamar, Umbreon, Zoroark "Nobody" (disguised as the last slot), Honchkrow.
- **Plan.** Dark ×1.5; everything that is not Dark or Ghost aims at ×0.9.
- **Stage play.** Weavile's **Magical Seed** gives +1 accuracy and Focus Energy and pulls the field into the Abyss
  as it enters (shadow moves ×1.4, the player's accuracy ×0.8); Night Slash then always crits. Three Night Dazes do
  the same and never miss.
- **Answer to the flip.** Three light moves light the lamps (Dark ×1.2). Any three of her Dark attacks snuff them;
  until then Nobody's Flamethrower is ×1.2 by lamplight and Sludge Bomb is for the Fairy that lit them.
- **Counterplay.** Fairy, Fighting, Bug; Keen Eye, Compound Eyes and No Guard see in the dark.
- Umbreon uses Wish: Moonlight fails under a new moon.

### Gym 17: Celestine — Fairy Tale, double battle (80)
- **Doubles (Round 2).** "The knight and the dragon": Tinkaton's Fake Out buys Alcremie a Decorate (+2 Atk, +2 Sp. Atk
  on the partner); Togekiss "Vigilant" uses **Follow Me** to draw the Steel and Poison hits meant for Vow; Vow's
  Pixilate Hyper Voice and Togekiss's Dazzling Gleam hit both foes.
Alcremie, Mimikyu, Azumarill, Tinkaton, Togekiss "Vigilant", **Sylveon "Vow"** (ace, per the story bible).
- **Plan.** Fairy ×1.5; Vow's Draining Kiss is ×2 here; Tinkaton is the knight (Steel ×1.3).
- **Seed.** Alcremie: **Magical Seed** (+1 Sp. Atk, +1 Sp. Def), plus Decorate for the double.
- **Transition play / answer to the flip.** Three Dragon attacks rouse the Dragon's Den. Any three of her Fairy
  attacks tame it back with a transform strike.
- **Steel is the real threat**, and Fire does not answer it here (dragonfire: Fire also hits as Dragon, which Steel
  resists). The answers are Azumarill's Superpower and Togekiss's Aura Sphere.
- **Counterplay.** Steel and Poison; lead Poison, since Tinkaton walls it but cannot hurt it much.
- Hard's two-bar boss rule (last Pokémon of the team) now lands on Sylveon.

### Gym 18: Sigrun — Dragon's Den (85)
Flygon, Kommo-o, Dragonite, Haxorus, Dragapult, Salamence "Dreamwing".
- **Plan.** Dragon ×1.5 and her Dragons take ×0.83. Four Dragon attacks awaken the den (Dragon ×2). Dragon Dance
  gives +2 Speed here.
- **Field picks.** Dragonite's Multiscale makes Dragon's weaknesses neutral in the Den (it replaces Goodra).
  Dreamwing holds an **Amulet Coin**: the hoard protects its own, so it cannot be statused.
- **Transition play / answer to the flip.** Three Water or Ice attacks cool the Den to a Cave; Dragapult's
  **Draco Meteor** reopens it in one move with a transform strike, Kommo-o's Clanging Scales in two. Three Fairy
  attacks make it a Fairy Tale; three of her Dragon attacks take it back (seen in the harness run).
- **Counterplay.** Fairy with Steel backup; Ice is ×0.7 here. Kommo-o's Flash Cannon and Haxorus's Poison Jab are
  her Fairy answers.

## 4. Rivals, mid and late game

| Battle | Field | Field-aware changes | Transition play |
|---|---|---|---|
| K3 | Desert | Krokorok: Sand Tomb ×2, Dig ×1.5, Soft Sand | none |
| J2 | Corrosive Mire | her Grass moves also hit as Poison here | Whimsicott's Prankster **Misty Terrain** cleanses the mire to Water Surface (her Grass types resist it) |
| K4 | Colosseum | Staraptor: Close Combat, Retaliate ×1.3; Krookodile's Moxie stacks with the crowd's +1; Scizor's Bullet Punch is a punch | the Frenzy, by knockouts |
| K5 | Stormfront | Krookodile: Smack Down ×2 grounds fliers for Earthquake; Scizor: Dual Wingbeat | none |
| K6 | Hollow Cathedral | Aegislash holds a Spell Tag (Ghost ×1.5); Staraptor's Double-Edge hits Ghosts through the thin veil | his Sacred Sword is a holy move: three consecrate the nave, which hurts his own Ghost STAB. Left in on purpose (it is his mother's blade's move); the AI weighs it |
| K7 | Fairy Tale | Aegislash: Sacred Sword is a blade (×1.3), King's Shield +1 Def | Hydreigon's **Dragon Pulse** ×3 rouses the Dragon's Den with a strike; Flash Cannon for the Fairies |
| J4 | Prism Arena | Lilligant: Magical Seed (+1 Sp. Atk, +1 Sp. Def) and Quiver Dance in the quiet opening; Comfey holds the Meadow Plate | the arena never transforms |
| K8 / K9 | Prism Arena | Aegislash: Magical Seed; Hydreigon: Earth Power. K9's Genesect "Gauntlet" runs Techno Blast with the Burn Drive for the arena's opening Fire turn | the arena never transforms |

## 5. Bosses and Festival

**The Prism Arena** rests for three rounds, then borrows a gym field every three rounds in a fixed order: Fire,
Water, Grass, Electric, Ice, Fighting, Ground, Poison, Flying, Psychic, Bug, Rock, Ghost, Dark, Fairy, Steel,
Dragon, Normal. Borrowed fields never transform it, so transition moves are dead weight there.

### Valen — Prism Arena (final, ace 96)
"Order" is his theme, so the team is ordered to meet each Plate as it rises: Bronzong sets Stealth Rock and Trick
Room in the quiet rounds; Volcarona (**Magical Seed**) dances through the Flame Plate's turn; Kingdra's Swift Swim
is live on the Splash Plate's turn and its own Rain Dance keeps it live; Gallade's Leaf Blade for the Meadow Plate
and Close Combat for the Fist Plate; Lapras "Ferry" has Thunderbolt and Freeze-Dry for the Zap and Icicle turns;
Zygarde closes on the Earth Plate's turn.
- **Counterplay.** The order is announced a turn ahead and never changes: plan switches around it. Rock on turn four.
- Version 1 (the Last Tuning) uses the same order with promoted sets.

### Voss — Prism Arena (hijack, ace 100)
Klinklang spins up in the quiet rounds; Archaludon (Steel/Dragon, neutral to Fire) takes the Flame Plate's turn that
a Steel team dreads; Magnezone (**Magical Seed**) gets the Splash Plate's turn, where Electric is ×1.5 against
grounded targets, and the Zap Plate's later; Porygon-Z's Tri Attack is ×1.3 on the arena; Silvally "NULL" follows
the ascendant Plate (the Memory swap is Core's job, BALANCE.md §6).
- **Counterplay.** Fire and Ground during rounds 4–6 and 22–24; Fighting on NULL when the arena is Normal.

### Other Festival and story teams
- **Marisol 90.** Drizzle halves the Flame Plate's opening turn, then the Splash Plate's turn is hers. No Dive.
- **Anja 90, Brann 96, Kaito / Ysolde / Celestine / Sigrun 92.** Their gym teams with Hard sets as Standard. Their
  signature turns are Ice (rounds 16–18), Fire (4–6), Fighting (19–21), Ghost (40–42), Fairy (46–48), Dragon (52–54).
- **Odessa 92.** As above, with Noivern's Sunny Day swapped for Flamethrower (no Rainbow on the arena).
- **Rowan 90.** Unchanged sun team; it does not depend on the field.
- **Dask 92 — Inverse.** Trick Room lasts 8 turns; Foul Play ×1.3; Gothitelle holds the **Magical Seed** (+1 Atk,
  +1 Sp. Atk, −2 Speed, made for Trick Room). **Transition play:** Malamar "Behind" gets +1 Speed on entry
  (Contrary) and its Topsy-Turvy rights the world into the Mindscape whenever the inverted chart favours the player,
  then can turn it back. He speaks in mirrored sentences; the field does too.
- **Morwen's Echo 90 — Hollow Cathedral.** Houndstone is Fluffy now (Sand Rush did nothing) and its Last Respects
  is a Ghost rite that re-haunts a consecrated nave.
- **Pageant Bout (Dorian + Rook 90) — Grand Stage.** Kecleon "Encore" holds the Synthetic Seed. Toxtricity's Punk
  Rock gets +1 Sp. Atk on entry here.
- **Ruin Magnus (version 1).** His lead Ferrothorn has Explosion: ×1.3 on the Factory, transform strike, and the
  Scrapyard the Ruin Route asks for. Klinklang can restart the line.
- **Ruin Nyx, Celestine, Sigrun (version 1).** Promoted gym teams; leads Weavile, Tinkaton, Haxorus.
- **Quent 99, Aurelius, Ch21 tag foes, the Reflection.** Not re-tuned beyond what they inherit (see §7).

## 6. Story teams added in Round 2

All Standard / Hard / Casual; fields from `FIELD_DEFAULTS.yaml` `exceptions.trainers` unless the map default fits.

| Battle (version) | Field | Team (ace last) | Field plan and transition play | Counterplay |
|---|---|---|---|---|
| Ch7 Brother Wick (`HOLLOW_WICK` 0), drowned chapel | Hollow Cathedral | Chimecho, Bronzong *(−C)*, Musharna, **+Hard** Gardevoir, Dusclops "Sexton" | He **consecrates** the nave: Heal Bell and Dazzling Gleam are holy acts (3 → Consecrated: hymns ×1.3, holy ×1.5, Ghosts weakened). Sexton's Night Shade is ×1.5 while it is still haunted | Ghost rites (Curse, Spite...) undo it; Dark types |
| Ch8 Dr. Quent (`MERIDIAN_QUENT` 0), caldera taps | Volcanic | Bronzong (Heatproof, Damp Rock), Magneton, Castform *(−C)*, **+Hard** Rotom-Wash, Porygon2 "Probe" | His "dampers": **Rain Dance** quenches the Volcanic field to Cinderglass at once; rain-form Castform rides the geysers and Thunder never misses in rain | Sun or three eruption moves re-melt it; Ground for the Steel/Electric core |
| Ch9 Sable + Hammer Captain Brisk (`HOLLOW_SABLE` 0 + `HOLLOW_ADMIN,Brisk` 0), **tag double** | Colosseum | Sable: Skuntank, Toxicroak (Fake Out), Drapion (Battle Armor +1 Def). Brisk: Mightyena, Banette *(−C)*, Scolipede | "Until they listen": Bulldoze and Earthquake — three quakes drop the pit into a **Cave** (strike), where Ground reaches Kestrel's Staraptor. Fell Stinger ×2 in the pit | Psychic and Ground; Kestrel's partner is airborne until the Cave |
| Ch9 the Mourner (`HOLLOW_MOURNER` 0), reliquary | Colosseum | Shiftry, Cacturne *(−C)*, **+Hard** Gourgeist, Trevenant "Glasswood" (boss ace; Bosses config still to write) | Fights **defensively** ("get BACK"): Protect and Spiky Shield also calm a Frenzy; Payback ×1.3 in the pit | Fire and Flying; burn the Grass core |
| Ch12 Marchetti (`MERIDIAN_MARCHETTI` 0), sorting halls | Stormfront | Mabosstiff, Manectric *(−C)* (Lightning Rod), Arcanine, **+Hard** Magnezone, Corviknight | Electric ×1.3 and Thunder never misses; Lightning Rod takes the Electric answer; Tailwind 6 turns. No transition: she holds a position | Ground (Manectric, Arcanine), Fire for Corviknight |
| Ch13 Kroll unmasked (`MERIDIAN_KROLL` 0), Lucent tribunal | Mindscape | Skuntank *(−C)*, Toxicroak, **+Hard** Crawdaunt, Honchkrow, Drapion | Stage play: three Dark attacks curdle the dream into a **Nightmare** (Dark ×1.5, her Dark types heal) | Two soothing moves (Calm Mind...) calm it; Fighting, Ground |
| Ch14 Marchetti (1), Darkglass gallery | Dark Crystal | Houndoom *(−C)* (Magical Seed), Arcanine, **+Hard** Kingambit, Corviknight, Mabosstiff | Dark ×1.5, Dark contact +1 crit, the player aims ×0.9; one Dark Pulse re-darkens a relit cavern (strike) | Two light moves relight it; Fighting, Water |
| Ch16 Marchetti (2) + Quent (1), **tag double** | Factory | Marchetti: Arcanine, Corviknight, Mabosstiff. Quent: Bronzong, Magnezone, Porygon-Z | Quent plays both ways "for the data": Bronzong's **Explosion** wrecks the floor (→ Scrapyard, strike); three Discharges restart it | Fire on the Steel core; Water once it is a Scrapyard (rust) |
| Ch17 Kroll (1) / Quent (2), Sun Court | Cave | Kroll: Skuntank, Toxicroak *(−C)*, Honchkrow, Obstagoon, **+Hard** Kingambit, Drapion. Quent: Bronzong, Magnezone *(−C)*, Metagross, **+Hard** Rotom, Porygon-Z | Rock Slide ×1.5; Kroll's Earthquakes crack the ceiling, the next brings it down on everyone | Rock Head / Bulletproof / Overcoat are safe from the cave-in |
| **Ch19 the lines, as placed on the maps (2026-11-26, `mapgen/layouts/war_craft.py`; story/38_SCRIPT_CH19.md):** `:back_ashkaar` 920 Trenchers Ulfa, Bersi → PC + Sigrun (v19) vs Hirdmen Hjalmar + Torunn · `:back_isenmar` 924 Soldiers Garrok, Senna → PC + Marisol (v19) vs Ember-Riders Vharn + Ashild · `:stand_between` 925 Ulfa, Garrok → PC + Sigrun vs Hirdman Styr + Ember-Rider Kessa. 926 is the beam clash only | 920 Frozen Lake, 924 Desert (event rule); 925 Bleed (map) | teams and plays: gen.py "the lines", BALANCE.md §9e. The Rev 18 rows below are no longer on any map (their PBS blocks stay: `tools/harness/run_trainers.rb` still fights the Captains) |
| Ch19 war, Isenmar trench-line (`ISENMAR_SOLDIER_M/F` 0, `ISENMAR_OFFICER` 0), the Rimed Sands 920 | Desert | Mamoswine, Seismitoad *(−C)*; Pelipper, Ludicolo *(−C)*; Captain: Politoed, Ludicolo, Mamoswine *(−C)*, Lapras | **The sea comes to the sand.** On the dunes Ice is ×0.75 and Water ×0.8, so they open with Drizzle or Rain Dance: rain soaks the dunes into the Superbloom (the nerfs lift, Ludicolo's Grass ×1.5) and Swift Swim runs. Mamoswine and Seismitoad are Ground types that hide in the sand (special ×0.67) | Take the sky back (sun, sand, or two Fire attacks bake the bloom away); KO the setter; Water Absorb / Storm Drain |
| Ch19 war, Siege Camp earthworks (`ASHKAAR_SOLDIER_M/F` 0, `ASHKAAR_OFFICER` 0), 924 | Cinderglass | Magcargo, Druddigon *(−C)*; Ninetales, Flygon *(−C)*; Captain: Torkoal, Coalossal, Arcanine *(−C)*, Garchomp | Magma Armor, Steam Engine every turn; Stone Edge ×1.3 ×1.3 on obsidian; Lava Plume ×3 re-melts it to Volcanic | Water and Ground; three floods fill the glass into a lake |
| Ch19 war, the Steamline 925 (stand between: `ASHKAAR_SOLDIER_M` 1, `ISENMAR_SOLDIER_M` 1) | Bleed (borrows only the war's fields) | Camerupt, Tyrantrum *(−C)*; Walrein, Gastrodon *(−C)* | Every 3 rounds the Steamline borrows Volcanic, Cinderglass, Frozen Lake, Desert, the flood or the glass; off-type attacks are ×1.2 (Rock Slide, Earthquake, Earth Power, Clear Smog), so both soldiers carry coverage | Read the borrowed field each third round and switch to it |
| Ch19 war, the Glass Dunes 926 crest (`ASHKAAR_SOLDIER_F` 1, `ISENMAR_SOLDIER_F` 1) | Desert → glass / bloom | Talonflame, Turtonator *(−C)*; Politoed, Kingdra *(−C)* | Ashkaar makes **glass**: Turtonator's two Overheats are the two searing moves, then it draws 1/16 a turn from the glass and Flash Cannon refracts ×1.3. Isenmar makes **rain**: Drizzle soaks the dunes into the Superbloom for Swift Swim Kingdra; on hot glass its Ice Beam cracks the crust and Hydro Pump is a flood, and rain cools the glass into Mirror Glass in two rounds, where Ice Beam ricochets ×1.5 (Rev 24) | The weather decides the dunes: bring your own; Protect through the Overheats; Electric is ×0.8 on glass (it insulates) |
| Ch19 war, Glass Dunes **partner double** (backing Isenmar): Marisol (`LEADER_MARISOL` 19) beside you vs `ASHKAAR_OFFICER` 1 + `ASHKAAR_SOLDIER_M` 2 | Desert → Glass Dunes | Captain: Torkoal, Coalossal *(−C)*, Arcanine (Intimidate), Garchomp; Soldier: Charizard, Haxorus *(−C)*, **+Hard** Ninetales (a second Drought) | **The glass plan.** Drought (7 turns on the dunes) + Eruption (spread, searing, Fire ×1.2 ×1.5 sun); Charizard's Overheat is the second searing move and the dunes fuse to glass: Fire types heal 1/16 a turn there, Coalossal enters at +1 Speed and Tar Shot sets up the next Eruption; Solar Power is free on the sand and Solar Beam is ×1.5 there, ×1.3 off the glass. No quakes in the line (they would crack its own glass) | Marisol's Drizzle takes the sky (rain halves the Fire); Wide Guard, Protect; KO Torkoal before the second searing move; on glass, quakes, damaging sound moves and (while it's hot) big Ice moves crack it (three in the rain → the flood; each crack leaves broken glass on their side), and in rain it cools into Mirror Glass unless their Fire keeps it hot (Rev 24) |
| Ch19 war, Glass Dunes **partner double** (backing Ashkaar): Sigrun (`LEADER_SIGRUN` 19) beside you vs `ISENMAR_OFFICER` 1 + `ISENMAR_SOLDIER_M` 2 | Desert → Superbloom (→ the flood once Kyogre is in) | Captain: Pelipper, Kingdra *(−C)*, Lapras, Arctovish; Soldier: Mamoswine, Seismitoad *(−C)*, **+Hard** Cloyster | **The sea plan.** Pelipper's Drizzle and Tailwind: rain soaks the dunes (Superbloom: the Water and Ice nerfs lift, Ground still ×1.2) and holds Kyogre's flood in. Kingdra's Swift Swim on top of Tailwind; Arctovish's Fishious Rend doubles when it moves first, which in rain + Tailwind is always. Mamoswine leads beside the bird so its Earthquake spares it; Lapras's Freeze-Dry ×3 freezes the flood into a Frozen Lake, Isenmar's second ground | Sigrun's dragons resist Water; Heat Wave and two Fire attacks bake the bloom back to sand; KO Pelipper first |
| Stand between: Sigrun beside you vs `ISENMAR_OFFICER` 1 + `ASHKAAR_OFFICER` 1 | Desert, both ways at once | the two Captains above | A weather war on the other side of the field: Drizzle against Drought, bloom against glass. Whoever sets weather last owns the dunes | Pick the side of the weather war that suits your team and help it win |

War teams have no bag items and use `version` = encounter number, like the grunts (cap 85, Ch19, between Gyms 17
and 18). The two partners are one version only, the same ally in every difficulty. Fields: Desert
(`106_Field_Desert.rb`), the flood (`139_Field_FloodedDunes.rb`: only Kyogre's heavy rain or Origin Pulse brings it)
and the glass (`140_Field_GlassDunes.rb`), from the fields team; `tools/harness/run_glass_dunes.rb` G runs the captains on 926.
Field "wants" (`012_FieldEffects_TrainerPlays.rb`, the fields team's numbers): Isenmar types want the flood (+20) and a
Frozen Lake (+16), a Superbloom a little (+8), never the glass (−20); Ashkaar types want the glass (+20) and Volcanic
(+16), never the flood (−20) or the bloom (−10); partners Sigrun (glass +14, flood −14) and Marisol (flood +18, glass −14).

| The legendary (Prismfall Bosses `106_Boss_WarLegends.rb`) | Field | Bars | Plan | Counterplay |
|---|---|---|---|---|
| **Reshiram** `:RESHIRAM_GLASS_DUNES` (default; Lv 85, Calm, HP/Sp. Def EVs, HP ×1.35 on Standard) | Desert → (break 1) the flood-sea in a storm → Blue Flare glasses it | 2 / 3 / 3 | Bar 1 has no searing move (the sand stays sand until the sea comes); break 1 brings the flood and the rain and teaches **Blue Flare** (white fire glasses the flood in one, even rain-halved); break 2 teaches Fusion Flare | Water / Rock / Dragon; hit hard during the storm's rain (Fire halved); on the glass, quakes and sound moves crack it back to sand; the storm's rain cools it into Mirror Glass until Reshiram's next Fire move (Rev 24: 3 of 8 harness runs) |
| **Kyogre** `:KYOGRE_GLASS_DUNES` (backing Ashkaar; Lv 85, Calm, HP/Sp. Def EVs) | Desert → Drizzle's Superbloom → (break 1) the flood-sea, the rain passes | 2 / 3 / 3 | Surf in rain on the bloom; break 1: the sea comes in, **the rain blows over** (no rain × flood stacking), Origin Pulse and Calm Mind arrive; break 2: the sea armours it (+1 Def / Sp. Def; Hard also +1 Sp. Atk). **No Primal form in the fight**: Primordial Sea over the flood is ×1.95 before STAB and one-shot everything neutral | Grass (×1.5 in the bloom), Electric (×1.3 against it in the flood), Storm Drain / Water Absorb; the tide drains the flood if nobody feeds it Water attacks |

Harness (`/home/claude/work/trainers2/run_late.rb`, a well-built Lv 85 six with Full Restores, AI-piloted, 8 runs each):
Reshiram Standard 7/8 (9 turns; before the HP ×1.35 a Life Orb Garchomp broke a bar per Dragon Claw), Hard 5/8;
Kyogre Standard 5/8 (12 turns), Hard 0/8 for this general team (a counter-team is the Hard plan), Casual 8/8. Neutral
hits run 60–90% of a bulky Lv 85's HP; the one-shots left are 4× weaknesses (Ice Beam into Garchomp, Thunder into
Gyarados). Field sequences seen: Reshiram DESERT > WATER_SURFACE > GLASS_DUNES every run (the flood was the since-scrapped FLOODED_DUNES when these ran); Kyogre DESERT > bloom > flood,
then the tide drains and Origin Pulse re-floods, or Ice Beam ×3 freezes the flood into a Frozen Lake.
Partner doubles, same team + partner (8 runs): vs Isenmar Standard 6/8, Hard 3/8 (bloom → flood → Frozen Lake);
vs Ashkaar 8/8 both (bloom from Marisol's rain → sun bakes it back → glass); stand between 8/8. Singles: the gauntlet
soldiers and captains fall to this team (they are a gauntlet's links, two to four Pokémon each).

### The Eevee Octave (showpiece; SPINE Revision 19, `design/EEVEE_OCTAVE.md`)

Eight Glassfall orphans of the Prism Choir; in-world an Eevee becomes what it lives beside, so every singer's partner is
at home on exactly one field. Types `OCTAVE_VESPER` / `OCTAVE_SINGER`. All in `gen.py` now (moved out of
`pbs/trainers_trials.txt`); retired: Carol 0, the singers' 1–8 and Vesper 2 (their `TRAINER_FIELDS` / `ENTRY_FIELDS`
rows are dead, see mapgen/REQUESTS.md).

| Fight (version) | Field | Team and how it shines |
|---|---|---|
| Ch2 Saltmere backstage, **double**: Vesper (0) + Lyra (0), after Gym 1 | Grand Stage | Two undecided Eevees: Vesper's "Amen" 18 (Adaptability, Helping Hand) and Lyra's "Moss" 17. Swift hits both foes; Covet and Baby-Doll Eyes; two damaging sound/showpiece moves raise the applause |
| Ch13 Lucent cloister, **double**: Vesper (1) | Mindscape | Espeon, Umbreon *(−C)*, Sylveon (Pixilate Hyper Voice, spread sound), Amen 58: the third spread sound move cracks the dream to Inverse |
| Kingdom duels (50), each the climax of the singer's own quest, at the next Warden's cap − 1, one local partner first *(−C)* | the map's | Lyra: Skiddo, Leafeon "Moss" 18 (Gossamer Wood, Silkwood) · Aria: Spheal, Vaporeon "Brine" 22 (Ebbmouth) · Cadence: Klink, Jolteon "Snare" 26 (the Lowlight) · Sona: Baltoy, Espeon "Noon" 30 (Temple of the Noon Sun) · Noct: Murkrow, Umbreon "Wick" 34 (Mirefen at night) · Forte: Carkol, Flareon "Bellows" 38 (the Crucible) · Lento: Froslass, Glaceon "Hush" 58 (the Mirror Mere) · Carol: Florges, Sylveon "Ribbon" 88 (the Memorial Garden) |
| **Crownhaven gauntlet** (60), back to back, no healing, in the order the player helped them; the quest sets each field | each Eeveelution's home field | One Eeveelution each, Lv 87 (Hard 88, Casual 83), its type's **Z-crystal** and a strong attack of that type: Leafeon Grassium Z (Flower Garden 3: Bloom Doom from Leaf Blade, Swords Dance), Vaporeon Waterium Z (Water Surface: Hydro Vortex from Scald, Wish), Jolteon Electrium Z (Neon Grid: Gigavolt Havoc, Volt Absorb charged), Espeon Psychium Z (Mindscape: Shattered Psyche; Hyper Voice ×3 cracks it to Inverse), Umbreon Darkinium Z (New Moon: Black Hole Eclipse, Wish wall), Flareon Firium Z (Volcanic: Inferno Overdrive from Flare Blitz; **Guts, not Flash Fire**: the field lights Flash Fire and that one-shot a Lv 95 Vaporeon through the resist), Glaceon Icium Z (Frozen Lake: Subzero Slammer, Ice Body), Sylveon Fairium Z (Fairy Tale: Twinkle Tackle from Moonblast, Draining Kiss ×2) |
| Gauntlet finale: Vesper (60) | Grand Stage | Eevee "Amen" Lv 89 (Hard 90, Casual 85), Adaptability, **Eevium Z**: Last Resort → **Extreme Evoboost** (+2 every stat; a Z-move raises the applause), then Stored Power or Last Resort (Normal ×1.3/×1.5 here, ×1.3 grand finale); Shadow Ball for Ghosts, Quick Attack to finish |

Harness (a well-built Lv 90 six, Full Restores carried, no healing between bouts, 10 help orders): a player who leads
each bout with the Pokémon that takes its type best clears it 9 times in 10 on Standard and 8 in 10 on Hard; an
unplanned AI team clears it once in 10 on Standard (6.6 of 9 bouts) and never on Hard (4.4). The Z-moves are 36 of
55 knockouts: one per bout, into whatever leads. Casual 9 in 10 unplanned.

Counterplay for the gauntlet: the order is the player's, so they can line up their answers; each Z-move fires once, so a
Protect or a sacrificial switch on the bout's first big turn takes most of the danger out. Against Amen: Haze,
Clear Smog, Roar, Whirlwind or a Ghost type (Last Resort can't touch it) before Stored Power comes online.

## 7. Re-tunes in Round 2

- **Cameos** (`cameos.py`): Garret (Colosseum) Steadfast Sirfetch'd (+1 crit here, +2 Leek: every hit
  crits); Amaria (Water Surface) Competitive Milotic (the water soothes burns, so Flame Orb + Marvel Scale didn't
  hold);
  Shelly's sidequest is after Gym 2 now (ace 21). Lin, Shiv, Titania, Nova reviewed, unchanged.
- **Quent 99 (hijack)**: Heatproof Bronzong for the Flame Plate's turn; Magical Seed Magnezone.
- **Aurelius**: reviewed for the inverted chart (Fighting and Ghost hit what they couldn't before); Gholdengo moved
  from Choice Specs to Magical Seed + Nasty Plot (the chart flips under him, so he must change moves). Hard keeps Specs.
- **Ch21 tag foes**: Protect on the frail hitters, Tailwind Corviknight, Heatproof Bronzong with Trick Room.
- **Juno, Ever-Bloom** (SPINE Rev 12): the white Flabébé line is the bridal blossom — Floette "Everbloom" (J2 Hard),
  Florges "Everbloom" (J3, J4; Flower Veil grows the garden on entry, Grassy Terrain) in place of Shiinotic.

## 8. AI support for the plays

`plugins/Prismfall Field Effects/012_FieldEffects_TrainerPlays.rb` (new; alias-chained, no core file edited):
- `WANTS`: per trainer type, which field changes its team is built for (and which to avoid). It adds a score to a move
  that advances or completes that change, counts weather / terrain moves whose weather triggers a transition (Rain
  Dance on a Volcanic field, Misty Terrain on a mire), and stops the AI from treating an `:even_if_failed` transition
  move as a failed move (Noivern's Sunny Day on the Stormfront).
- `ENTRY_FIELDS`: the field follows a trainer's Pokémon as it enters (the Eevee Octave finale).
- `SUPPORT`: in doubles, a bonus for support moves the v21 AI underrates against raw damage (Tailwind, Wide Guard,
  Helping Hand, Follow Me, Fake Out and Decorate on the first turns, Rain Dance when it isn't raining).
- Found and fixed in round 2: `Battle::AI::AITrainer` has no public reader for its trainer, so the first version of
  these hooks never fired (round-1 "plays used" numbers are base-AI behaviour). They look the trainer up through
  `battle.pbGetOwnerFromBattlerIndex` now; a debug-log run confirms the bonus is applied.
- `plugins/Prismfall Bosses/105_Boss_Mourner.rb` (new): Trevenant "Glasswood" is a 2-bar boss (3 on Hard) through a
  trainer-boss rule; each break cures it, resets drops, +1 Def and roots it (Ingrain).

## 8b. Round 4 (Gyms 4–18, rivals, villains, the Festival bosses): what changed

Measured against typical and prepared player teams (BALANCE.md §9, round 4). Each change takes away one
**one-Pokémon sweep** the knockout counts pointed at (harness logs, 24–30 runs a fight), never the field engine or
the transition play. Standard unless marked; Hard keeps the old tool unless marked; the Festival and Ruin copies
(`promote()`, Hard sets as Standard) keep theirs. Brann (Gym 7) is untouched in every mode, per the user.

| Fight | Change | Why (knockouts in the logs) |
|---|---|---|
| Gym 6 Corvin | Amoonguss: Clear Smog for Venoshock (Ward keeps the signature Venoshock) | the lead's always-doubled Venoshock was 51 of 137 knockouts on typical teams |
| Gym 8 Kaito | Hawlucha: Limber (the seed's +1 Attack and Focus Energy stay), no Thunder Punch; Memory: Sitrus for the Scope Lens. **Hard:** Unburden kept, but Aerial Ace and Throat Chop for Acrobatics and Thunder Punch | Hawlucha took 90 of 133 (typical), 42 of 101 (prepared) and 75 of 128 (Hard prepared): Unburden plus coverage for its Flying answers |
| Gym 10 Anja | Ninetales: Ice Beam and a Sitrus (5-turn veil); Walrein: Ice Beam and Brine; Avalugg: Careful with a Sitrus (Hard Impish, Rocky Helmet). **Hard:** Walrein Ice Beam, Bold, HP/Def EVs; Cloyster White Herb (was Focus Sash) | snow-sure Blizzards were 36 of 143 (typical) and 39 of 132 (Hard prepared) |
| Gym 11 Odessa | Pelipper, Oricorio and Kilowattrel use Air Slash; Noivern and Post keep Hurricane (Casual: Air Slash on all but Kilowattrel's Thunderbolt) | five Hurricanes (x1.44 and sure-hit on the Stormfront) were 117 of 144 |
| Gym 12 Ilsa | Bronzong: Payback for Extrasensory; Reuniclus: Leftovers (Hard Life Orb) | a Trick Room Life Orb Psychic one-shot full-HP neutral targets; Bronzong + Reuniclus 56 of 131 |
| Gym 14 Ysolde | Dusknoir: Shadow Punch for Poltergeist; Gengar: Sitrus (Hard Life Orb) | Gengar's Life Orb STABs 48 of 144 |
| Gym 15 Magnus | Mark One: Sitrus for the Synthetic Seed in **every** mode; it starts the line with Shift Gear (Hard: Autotomize instead, no Attack boost) | its x2 Gear Grind from a +1 / +1 entry was 53 of 102 (prepared) and 40 of 130 (Hard prepared) |
| Gym 16 Nyx | Weavile: Knock Off for Icicle Crash; Honchkrow: Sitrus (Hard Life Orb). Casual: Umbreon without Foul Play, Weavile without Swords Dance | Weavile 47 of 144; Casual Umbreon's Foul Play 28 of 100 |
| Gym 17 Celestine | Alcremie: Protect for Mystical Fire; Azumarill: Thick Fat (Hard and the Festival: Huge Power) | Alcremie 52, Azumarill 33 of 142 |
| Gym 18 Sigrun | Flygon: Soft Sand and Dragon Claw (no Scarf Outrage); Dragonite: Inner Focus (Hard Multiscale) and Roost for Dragon Dance; Haxorus: Protect and Dragon Claw (no Dragon Dance: Dreamwing keeps the team's one dance); Kommo-o: Sitrus and Flamethrower for Clangorous Soul (Hard keeps both); Dragapult: Dragon Fang (Hard Life Orb). **Hard:** Dragonite Lum Berry and Dragon Claw (was Elemental Seed and Outrage). Casual: no Dragon Dance, no Dragon Darts, no Clanging Scales | Scarf Outrage 59 of 144 (typical); Dragapult, Dragonite and Kommo-o on prepared teams; Hard Dragonite's Outrage 50 of 141 |
| K3 Kestrel | five on Standard (Scyther joins), Lv 33–35 (was four at 31–33) | a typical six won 98% |
| J2 Juno | five on Standard (Floette "Everbloom" joins), Lv 33–35 (was four at 31–33); Moonblast, Petal Blizzard, Energy Ball and the starter's best level-up attacks | a typical six won 100% (still 98%: §9b, soft spot) |
| K4 Kestrel | Staraptor: Quick Attack for Double-Edge; Krookodile: Intimidate (Hard Moxie) | the two took 70 of 130 |
| K5–K8 Kestrel | Staraptor: Intimidate and a Sharp Beak (Hard and K9: Reckless + Choice Band) | its Brave Bird was the top killer of every late rival fight (27–36 of ~140) |
| J4 Juno | Florges: Wish for Calm Mind | Calm Mind Moonblast 57 of 133 |
| Ch7 Wick, Ch8 Quent, Ch9 the Mourner | Gardevoir, Rotom-Wash, Gourgeist join on Standard (were Hard-only); the Mourner's three a level up | typical sixes won 98 / 80 / 68% |
| Ch12 Marchetti | Mega Manectric: Thunderbolt (Hard Thunder) | a sure-hit Thunder on the Stormfront was 41 of 137 |
| Valen | Volcarona: Sitrus for the Magical Seed, Lv 94; Zygarde: Dragon Tail for Outrage (Hard and the Last Tuning keep Outrage / Coil). Casual: Gallade without Close Combat / Swords Dance | the seeded Quiver Dance Bug Buzz was the prepared teams' top killer (33 of 109) |
| Casual (rule) | from cap 40 the story's important fights drop one more level (two from cap 80, three at the Festival, 90+) and hold no Life Orb or Choice item (not Brann) | a typical six won only 60–75% of Casual Gyms 11–16, 28% of Casual Gym 18 and 62–67% of the Final and the hijack |

**Field plays checked** (round 4, Standard, 12 typical + 12 prepared logged runs a gym, the `FIELD CHANGE` /
`FIELD STAGE` lines and the move before each): the Mire burns to Wasteland under Corvin's Heat Wave (and the
player's Fire), 16 of 24; Brann's Volcanic is quenched by Surf and re-melted by Lava Plume; Kaito's Frenzy comes every
run; Juno's garden grows to stage 5 on Leech Seed, Growth, Grassy Terrain and Petal Dance and burns to Wildfire;
Anja's heavy blows crack the lake (18 of 24) and her Ice moves refreeze it; Ilsa's Psychic Noise cracks the dream to
Inverse (7) and her Calm Minds soothe a Nightmare back (6); Bastian's Explosion and quakes drop the Cave (15) and
light moves relight it; Weavile's seed opens the Abyss on entry every run; Sigrun's Den wakes (17) and Draco Meteor /
Clanging Scales reopen a cooled Cave. **Not seen once in 24 runs: Odessa's two Sunny Days (Stormfront → Rainbow).**
Noivern carries the move, but the AI never picks it; a request for the field AI owner is in `mapgen/REQUESTS.md`.
No field change was expected (and none came) at Sahar's, Ysolde's, Magnus's or Celestine's in these runs: their
plays answer the player's flips (a Superbloom, a consecration, a Scrapyard, a roused Den), which these teams rarely
started.

## 9. Verification

Realistic and prepared win rates for K1–Gym 3 per difficulty: `design/BALANCE.md` §9 (round 3, 60 fights a cell).
Gyms 4–18, the rivals, the villains and the Festival bosses: BALANCE.md §9, round 4 (typical and prepared teams).
Late fights (the Octave gauntlet, the war doubles and legendaries): §6 above. Every team: `validate_trainers.py`
0 errors, `validate_map_trainers.py` 0 errors, `field_fit.py --all` 0 problems, `run_all.rb` 0 errors.

## 10. Open items

- **`design/SWAP_GYM1_GYM2.md`, `design/PLACE_NAMES.md`, `design/TRIALS.md`, `design/EVENT_POKEMON.md` had not landed**
  when this pass ended. Route levels use my provisional stretch-per-map reading (`routes.py` `PLAN`, keyed by map id);
  Trial opponents and event/boss Pokémon will be built to the same standards once those files exist.
- ~~**Map events must swap gym numbers**~~ **Resolved:** the Loomhouse and Playhouse events call
  `Prismfall.gym_battle(pfm_gym(:LEADER_TAMSIN))` / `pfm_gym(:LEADER_DORIAN)` (`mapgen/ruby/008_GymOrder.rb`).
- **Bosses owned by others:** the Glass Matriarch (Galvantula) was written as Lv 16 after Gym 1; it is after Gym 2 now
  (about Lv 20). The Hard Warden boss rule names Ilsa and Celestine (Celestine's ace is Sylveon now).
- `MERIDIAN_ASHE` has a trainer type but no story battle anywhere in `story/`; no team was built.
- ~~Cut is badge 1 in Core's `FIELD_MOVE_BADGES`~~ **Resolved:** Core has `:CUT => 2` (after Tamsin's badge, SPINE Rev 14).
- Flower Garden starting stage for Gym 9 comes from the puzzle; Juno's team is written for stage 1.
- Nothing here has been played by a person.

## 11. The trainers on the seven fields of 2026-12-09

Seven fields were added on 2026-12-09 (Starlight Arena, Chess Board, Deep Earth, Back Alley, City, Glitch, Mirror
Arena; FIELDS.md). Seventeen trainers are fought on them, and each team was rebuilt for its field. The teams are
written in `tools/trainer_field_sets.py` (a table: trainer, Pokémon, the four moves, and a comment on what each is
for); it edits `pbs/trainers.txt` in place and can be run again. Species and levels did not change, except for the
two new trainers.

| Field | Where | Trainer | What the team does with it |
|---|---|---|---|
| Chess Board | Grounds Ladder rung 11 (the rung's field was Grand Stage) | Wardguard Aldous | gambits (×1.5): Falinks leads as the Pawn with First Impression (not on Casual); Gallade, his last, is the Queen (×1.5 on everything) with Shadow Sneak; on Hard, Escavalier is the King (King's Rock) with Smart Strike |
| Starlight Arena | Cloudstair Summit at night | Bird Keeper Aquila | Mandibuzz and Aerodactyl bring Dark moves (the type is ×1.5 under the stars): Foul Play, Knock Off, Crunch |
| | | Ace Trainer Vela | Vullaby, Honchkrow: Dark Pulse, Night Slash, Sucker Punch; Noivern heals 3/4 with Moonlight and fires Draco Meteor (×2) |
| | Sovereign's Ascent Summit at night (by day it is still Mountain) | Riders Hjal & Ama, **second team (version 1)** | special: Altaria Moonblast (Fairy ×1.3) and Dragon Pulse; Salamence, the ace, has the one Draco Meteor (×2) |
| Deep Earth | Wyrmscar Rift (the events asked for Cave) | Riders Hjal & Ama, version 0 | Standard shows the rules one at a time: Altaria Body Slam and Dragapult Dragon Rush (crashing moves, ×1.5, and under Gravity they cannot miss), Baxcalibur Avalanche (a slow blow, ×1.3) and Ice Shard (a quick one, ×0.7), Salamence, the ace, Earthquake (×1.5) and Rock Slide (×1.3). The Rift grounds every flier, theirs and yours. Hard stacks them: Icicle Crash, Earthquake on three, Body Press, a Dragon Dance on the ace. Casual is Standard without the Dragon Rush |
| | | Ashkaar Soldier (version 2) | Charizard Ancient Power (a crashing move, ×1.5) and a Focus Blast that cannot miss here; Haxorus keeps the set he had (its Rock Slide is ×1.3). Hard: Earthquake and Low Kick (×1.5, and every target weighs double). Charizard and Ninetales keep Blaze and Flash Fire (the field blocks sun) |
| City | The Smokestack Parade | Engineer Maeve | Torkoal's Smog (never misses, badly poisons); physical Normal ×1.5: Body Slam, Rapid Spin; Steel ×1.3: Flash Cannon |
| | | Scientist Ilkley | Electivire Facade (physical Normal ×1.5), Magnezone Flash Cannon (Steel ×1.3); Porygon2 Recycles its Sitrus Berry and gains a random stat. Tri Attack is special, so unboosted: see the note |
| | | Director Penrose | Corviknight Iron Head, Houndoom Sludge Bomb, Mightyena Thief (turns it into the Back Alley, where her Dark moves are ×1.5) |
| Back Alley | The Long Drop | Burglar Latch | Drapion Night Slash / Cross Poison / X-Scissor (all ×1.5), Tinkatuff Pickpocket + Thief, Varoom Smog |
| | | Cue Ball Dregs | Poison Jab and X-Scissor (stingers and blades ×1.5), Crunch (physical Dark ×1.5), Bullet Punch (Steel ×1.3); Scraggy Beat Up |
| | | Gambler Marlow | Absol Night Slash and Psycho Cut; Loudred's Hyper Voice is his gamble: it turns the alley into the City, where Body Slam and Stomp are ×1.5 |
| Mirror Arena | Mirror Mere | Fisherman Lowell, **second team (version 1)** | beams (Bubble Beam, Ice Beam, Psybeam: ×2 into a target that raised its evasion, and they cannot miss it); Gallade Double Team (evasion is crit chance here) |
| | | Swimmer Ondine, **second team (version 1)** | Dazzling Gleam (light, ×1.5, never misses), beams, Light Screen (lasts 8 turns and raises evasion) |
| | | Painter Odilon | Espathra and Florges set Reflect and Light Screen (8 turns, +1 evasion) and fire Dazzling Gleam; Golduck Flash (comes back off every mirror), Ice Beam and Psybeam; Gardevoir Signal Beam |
| Glitch | Meridian Black Site (**new trainers**; the map had no battle) | Researcher Halloway (Scientist) | Blissey, Porygon2, Alakazam: on this field a special attack uses the higher of Sp. Atk and Sp. Def, so Blissey's Flamethrower hits off 135; Alakazam's Fire Punch and Ice Punch are special moves |
| | | Technician Fuse (Super Nerd) | Umbreon (Sp. Def 130 as its attack: Dark Pulse, Crunch and Psychic are all special), Rotom, Snorlax (Body Slam stays physical; Self-Destruct halves Defense) |

Notes.
- **Why second teams.** Lowell is also fought at the Sump Docks (Water Surface), Ondine in the Drownings, and the
  Riders in both the Rift and on the Summit. One team cannot be built for two fields, so those three have a
  version 1 (101 Hard, 201 Casual), and `mapgen/layouts/story_new_fields.py` points the right event at it.
- **Explicit fields win over a map's default.** Four of Gemini's trainer events set a field of their own
  (`rules: [setBattleRule("field", :CAVE)]` in the Rift, `:MOUNTAIN` on the Summit). The same layer rewrites those:
  Deep Earth in the Rift; on the Summit the rule asks the clock (Starlight at night, Mountain by day).
- **Ilkley is the weakest fit.** The City boosts *physical* Normal moves and his team is special. Facade and Flash
  Cannon are his field moves; Tri Attack is not boosted. Left so on purpose: an Electric specialist in a factory
  street, with one trick (Recycle) the field gives him.
- **Zara's Moon Market rematch** stays on New Moon (her lines name it), though the Lowlight around it is Back Alley.
- **Checked by** `tools/harness/run_field_trainers.rb` (183 checks: every team on Standard, Hard and Casual carries
  moves its field uses, nothing on it is switched off by the field, a battle on the field runs without an engine
  error, the AI picks field moves, and the built maps ask for the right field and version). The battles there are
  against a sparring team six levels under the ace: they show what the AI chooses, not how hard the fight is.
- **How hard they are** is measured separately: `tools/harness/measure_field_trainers.rb` and
  `docs/field_trainers_test/RATES.md` (six level-matched Pokémon with IV 15 and no items, two different teams,
  30 battles a cell, old team on the old field against new team on the new field). What it found, 2026-12-10:
  - The first sets made the Rift pair a wall on Standard: with Icicle Crash on the team the challenger won 3 of
    60, against 48 of 60 before.
    Most of it was one move. Icicle Crash is a crashing move on Deep Earth (×1.5), Gravity takes its miss chance
    away, and Baxcalibur has 145 Attack; the pair's *old* team, which already knew it, dropped the challenger to
    17 of 60 on Deep Earth without any change. So Standard and Casual do not carry it, and Hard does.
  - Deep Earth is the strongest of the seven fields for a team built on it. The list is Rejuvenation's own, so
    the field was left alone; a trainer placed on it later should be measured before it ships.
  - Everything else moved the way it was meant to: harder than before on Standard and Hard, not a wall, and
    Casual within two or three wins of where it was. The numbers are in RATES.md.
  - The Wardguard's rung is the exception on Casual (against one of the two challenger teams). The Chess Board
    does that, not his moves: his two Pokémon are the Pawn, which survives a hit, and the Queen, at ×1.5.
- Nothing here has been played by a person.

## 11b. The trainers on the Swamp (2026-12-11)

The Swamp (FIELDS.md) went onto three marsh maps. Their twelve trainers keep their species and levels; their moves
were set for the field in `tools/trainer_field_sets.py` (same table as §11), and `run_field_trainers.rb` checks every
one on Standard, Hard and Casual: at least half the team carries a move the Swamp boosts or reacts to, nothing is
switched off by it, a seeded battle runs, and the AI reaches for those moves.

| Where | Trainer | What the team does with it |
|---|---|---|
| The Grey Saltings (541, Ch2, Lv 17-19) | Sailor Morrow | Finneon swims (Swift Swim: never sinks) and fires Brine (x1.5); Remoraid Mud Shot (x1.5, and Speed -1 on top of the mud's); Crabrawler Mud-Slap |
| | Tuber Pip | Surskit swims and Mud Shots; Minccino sings the player to sleep, where the swamp saps 1/16 a turn |
| | Camper Ned | Bunnelby Mud Shot and Mud-Slap; Nacli Smack Down (x1.5, and Water as well as Rock) and Mud Shot. Casual's Bunnelby (Lv 17) has Tackle for Double Kick |
| The Reedholms (580, Ch5, Lv 28-38) | Youngster Jorun | Paldean Wooper Mud Shot, Yawn and Sludge Wave (two of them poison the swamp into the Corrosive Mire, where it is stronger still); Whismur's Roar; Azurill Mud-Slap; Furret Surf |
| | Breeder Solveig | water starters: Mudkip Muddy Water and Mud Shot, Oshawott and Piplup Brine, Piplup and Squirtle Aqua Ring (heals double here) |
| | Fisherman Tarjei | Wiglett with **Gooey** (two Speed stages a contact) and Muddy Water; Luvdisc and Lombre swim (Swift Swim); Luvdisc Aqua Ring, Lombre Muddy Water |
| | Sailor Aksel | Lotad Muddy Water, Dewpider Aqua Ring, Shellder Brine |
| | Bird Keeper Sunniva | fliers never sink: Zubat Poison Fang (x1.5 into anything grounded), Butterfree Sleep Powder (never misses here); Mothim Roost |
| Leechman's Walk (640, Act II, Lv 45-50) | Fisherman Gil | Clauncher Smack Down and Muddy Water, Clamperl Brine and Aqua Ring, Hisuian Qwilfish Barb Barrage (Poison x1.5 into grounded) and Brine, Lanturn Brine and Aqua Ring |
| | Ranger Fenella | Victreebel holds the **Telluric Seed** (+1 Def/Sp. Def and rooted: it never sinks), Sleep Powder and Strength Sap (+30%); Carnivine floats (Levitate) with Sleep Powder and Ingrain; Quilladin Mud Shot |
| | Cue Ball Brakk | Croagunk with **Dry Skin** (drinks the murk) and Poison Jab; Primeape Smack Down; Skuntank Gunk Shot (x1.5 murk, x1.5 Poison into grounded: x2.25) in place of the Explosion that would fail here |
| | Bug Catcher Midge | Seviper Poison Jab, Swalot Sludge Bomb and Yawn; Lokix as it was |

**Open:** the Reedholms' five trainer events still name Water Surface in their own event script
(`mapgen/layouts/act1_frontier_routes.py`, `field='WATER_SURFACE'`), so until that is dropped those five fight on
Water Surface (their new moves work there too: Brine x1.3, Muddy Water x1.2). Wild battles on the map are already
the Swamp. Asked of Gemini (gemini_recommends 2026-12-11 swamp brief).

## 12. Kestrel on Eclipse Finalis (fourth version, 2026-12-10 night: the black sun; the toll drains since 2026-12-11)

Eclipse Finalis is now Reuben's black sun (FIELDS.md): permanent harsh sunlight that gives no light; at the end of
every turn every non-Mega loses a stage of its highest of Attack / Defense / Sp. Atk / Sp. Def, Swamp-style (Mega
Evolving gives back all of it; a sound move one stage); Dark and Ghost x1.3; Fire x1.5 from the sun and burning
twice as often; light moves never miss and blind what they hit; biting moves x1.2; Roost two thirds; Tailwind two
turns; Sticky Web fails; freezing still possible; a set of moves, abilities and items bent around it. Since
2026-12-11 Dark and Ghost types pay no toll, and a round in which nobody uses a damaging move is a truce (no toll,
everyone heals 1/8). Only Kestrel's hidden Act V gauntlet (`117_Boss_KestrelK5Memory.rb`) is
fought on it. His teams are unchanged: they already carry Dark, Ghost and Fire.

| Who | What it does with the field |
|---|---|
| Absol (Dark) | Night Slash and Sucker Punch x1.3. A creature of the dark: it never pays the toll (since 2026-12-11), Mega or not. Darkinium Z: **Black Hole Eclipse x1.5 on top of the Dark x1.3** |
| Scizor | the field's victim: Fire is x1.5 in the sun and x4 on it. The Occa Berry takes one hit |
| Salamence | Fire Blast x1.5 (the sun), burns 20% of the time. Earthquake and Dragon Claw untouched |
| Alakazam | Shadow Ball x1.3; Dazzling Gleam blinds what it hits (accuracy -1) |
| Mawile | Fire Fang x1.5 (the sun) x1.2 (a bite), burns 20% of the time |
| Gallade | Night Slash x1.3; the rest untouched |
| Morwen (Phase 3, Steel/Ghost) | Shadow Claw and Shadow Sneak x1.3. A Ghost, so the eclipse takes nothing from her (since 2026-12-11). Fire is x1.5 against her Steel half |
| The Gauntlet's corona (`ward_from_flare!`: the opening Resonance Guard, every Overdrive entry, Morwen's Mega) | gives back everything the eclipse took, takes none while the Pokémon stays in, and keeps its eyes clear. The challenger's side gets the same only from a Magical Seed |
| The AI (`:ai_score`) | never sets weather (-80: the black sun holds); daylight heals -20; Growth -10; Tailwind -15; Sticky Web -100; a light move that will blind its target +10; Tail Glow +10; Roost +10 below half HP; Phantom Force and Shadow Force +15 (one turn here); a sound move +5 per stage the toll has taken (up to +15) |

What the player can do about it:
- **Not pay the toll.** Bring Dark and Ghost types (they never pay), the Mega, Clear Body / White Smoke / Full Metal Body (or Hyper Cutter / Big Pecks
  for the right stat), Illuminate, Black Glasses, or a Magical Seed (which also keeps the eyes clear). Contrary
  turns the toll into a raise every turn; Defiant and Competitive answer it with +2 every turn. The toll grows the
  longer a Pokémon stays in: hit fast, or switch to reset it. A sound move (Hyper Voice, Bug Buzz, Snarl,
  Boomburst...) wins one stage back each time.
- **Use the sun.** Fire is x1.5 and burns twice as often, and Scizor is x4 to it; Water is halved. Heat Rock adds
  x1.2 to its holder's Fire moves. Protosynthesis, Orichalcum Pulse and Solar Power work.
- **Use the dark.** Dark and Ghost x1.3; Phantom Force and Shadow Force in one turn; Will-O-Wisp never misses.
- **Blind him.** Dazzling Gleam, Flash Cannon, Power Gem, Flash (-2) never miss and lower his accuracy when they
  land; Tail Glow lowers both foes'.
- **Bite and roost.** Crunch and the Fangs x1.2; Roost heals two thirds.
- **Not:** weather teams, Chlorophyll, Morning Sun / Synthesis / Moonlight (a quarter), Solar Beam (halved),
  Sticky Web (fails), Tailwind (two turns).

How hard it is, measured on the playable base (option A) with Gemini's gauntlet v8: AI on both sides, three Lv 95
challenger teams of six (no legendaries: Garchomp / Metagross / Gyarados / Gengar / Tyranitar / Togekiss; a
setup-and-guard six; a six of his own types), 30 battles a cell. Phase 2 is his six Overdrive Megas against a
fresh team; no team won one in any version. Phase 3 is Morwen against a FRESH team (in the game she meets
whatever survived Phase 2).

| | balanced | setup + guards | mirror types |
|---|---|---|---|
| Phase 2, his Megas knocked out of 6: no field | 1.33 | 1.77 | 1.83 |
| Phase 2: the first Eclipse Finalis (flat boosts) | 1.13 | 0.47 | 1.00 |
| Phase 2: the third version (the Eclipsed status, the fade) | 1.40 | 0.73 | 0.80 |
| Phase 2: the black sun, toll on entry (2026-12-10) | 0.93 | 0.97 | 0.30 |
| Phase 2: the black sun, toll every turn (2026-12-11) | 1.40 | 1.53 | 0.47 |
| Phase 2: **+ Dark/Ghost spared, + the truce (2026-12-11 later)** | 1.43 | 1.53 | 0.67 |
| Phase 3, battles the challenger won of 30 (Pokémon left): no field | 30 (5.1) | 30 (5.2) | 30 (2.1) |
| Phase 3: the first Eclipse Finalis | 15 (1.9) | 0 (0.0) | 28 (2.5) |
| Phase 3: the third version | 28 (4.0) | 30 (4.3) | 26 (2.2) |
| Phase 3: the black sun, toll on entry | 30 (4.9) | 29 (4.0) | 28 (1.7) |
| Phase 3: the black sun, toll every turn | 30 (5.1) | 30 (4.8) | 30 (3.8) |
| Phase 3: **+ Dark/Ghost spared, + the truce** | 29 (4.2) | 30 (4.0) | 29 (2.5) |

Read (2026-12-11): with the toll taken at the end of every turn instead of on entry, Phase 2 is back near no
field for two of the three teams (1.40 and 1.53 Megas knocked out, against 1.33 and 1.77) and still hard for the
mirror-type team (0.47: his Dark moves are x1.3 against it, and his Megas, under his corona, never pay). A
challenger that comes in and hits pays nothing until the turn ends, and a Pokémon knocked out in its first turn
never pays at all; one that stays in pays more and more. Phase 3 is easier than on entry (Morwen's challengers keep
3.8-5.1 Pokémon). The AI challenger uses none of the answers above. Reuben judged the third version balanced; the
black sun is his design, so it is reported, not tuned. The lever if Phase 2's mirror case matters: the Gauntlet's
corona only on Morwen.

2026-12-11, later: Dark and Ghost types pay nothing, and a round with no damaging move is a truce. Phase 2 moves
a little toward the challenger (the mirror team 0.47 -> 0.67 of his Megas knocked out); Phase 3 is a little harder,
because Morwen is a Ghost and no longer pays (challengers keep 4.2 / 4.0 / 2.5 Pokémon, not 5.1 / 4.8 / 3.8). The AI
challenger never stalls for a truce on purpose. A player can: Protect into his set-up turn is a truce.

These numbers are from option A.
