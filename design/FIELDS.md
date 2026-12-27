# Prismfall Fields (v1.1, Revision 10 redesign; Revision 24 logic audit)

Player-facing reference for all 44 battle fields. The per-field sections are generated from the field files
(`plugins/Prismfall Field Effects/1xx_Field_*.rb`: `:description`, `:notes`, transitions, seed), so they match what
the in-game **Field Notes** show. DSL: `FIELD_API.md`. Research behind the redesign: `FIELD_RESEARCH.md`.
Map defaults: `FIELD_DEFAULTS.yaml`. Backdrop keys: `FIELD_BACKDROPS_NEEDED.md`. Why each rule and transition is there
(and what the Revision 24 audit changed): `FIELD_LOGIC_AUDIT.md`. Regenerate the per-field sections with
`ruby tools/gen_fields_md.rb` (`--check` reports if they're stale).

## What changed in the redesign

- **Voice.** Pokémon use the place. Messages have the Pokémon as the actor ("rode the updraft", "drank from the
  geyser"). No field describes Pokémon as helpless against the scenery; hazards are things matching types exploit.
- **Depth, in the Reborn style.** Each field has 15–30 interactions: type and move boosts, abilities that are always
  active, status immunities, longer screens and weather, changed secondary effects, a seed with a trade-off, a
  natural type (Camouflage, Mimicry, Terrain Pulse, Nature Power) and a family (elemental, telluric, synthetic, magical).
- **Transform strike.** The move that changes the field hits 1.3× harder.
- **No dead ends.** Every transition leads to a full field. Ashen Waste is now **Cinderglass** (same ID
  `:ASHEN_WASTE`): quenched lava turned to volcanic glass, with geysers every 3 rounds, steam, and obsidian shards.
- **Two new fields:** **Wildfire** (what Silkwood, Meadow and an overgrown Flower Garden burn into; it burns down
  to Embers and regrows into Meadow) and **Meadow** (the open-country default).
- **The war field (SPINE Revision 18):** **Glass Dunes** (steam-glass: what white fire makes of drowned sand, or of
  any desert). Kyogre's flood-sea over the Bone Sands is **Water Surface** itself: the deluge drowns the dunes
  outright (the separate Flooded Dunes field was scrapped, 2026-12-06). Water Surface that came in over a Desert or
  the Glass Dunes still has the sand under it: white fire fuses it to glass and a hard sun burns it off. Map 926
  walks Desert -> Water Surface -> Glass Dunes; the Steamline (925) is the Bleed, echoing only the war's fields.
- **Stages** on Grand Stage (applause), Neon Grid (Blackout), Desert (Superbloom), Colosseum (Frenzy), Mindscape
  (Nightmare), Hollow Cathedral (Consecrated), New Moon (Abyss, Lamplight), Dragon's Den (Awakened), Cave (cracked
  ceiling), Wildfire (Embers), Glass Dunes (Hot Glass, Mirror Glass) and Flower Garden (5 growth stages).
- **The Prism Arena answers the trainers (2026-12-09).** It used to be a clock: every 3 turns the next gym field, in a
  fixed order, whoever was winning. Now the eighteen Plates react to what is played. **Flare:** the first damaging
  move of each type a side lands is x1.3 and lights that Plate for the side. **Ascend:** a knockout raises the Plate
  of the blow, and after that turn the arena takes on that type's gym field until the next knockout (each Plate
  once). **Chord:** the side that lights six Plates heals 1/4 HP and sheds its lowered stats, once. So coverage is
  paid for, the finishing move picks the next field, and a team of one type gets one flare. Wild Pokémon have no
  ring. The timed order is kept for the bosses that are written around it: Arceus (three fields a bar, announced a
  turn ahead) and Voss's Silvally (`:follow_prism`, the timed tour of all eighteen). `FieldEffects.prism_ring(battle)`
  gives a HUD the ring; `tools/harness/run_prism_arena.rb` tests the rules.
- **The Starlight Arena (2026-12-09), after Reborn's, with the moves Rejuvenation added.** The summits on a clear
  night: Psychic and Dark x1.5, Fairy x1.3, the moves that pull on stars and space x2, light and moonlight x1.5,
  wishes that heal 3/4, Geomancy in one turn. It needs a clear sky: any weather hides the stars and the damage boosts
  stop. Black Hole Eclipse or Dark Void swallows the light and leaves the New Moon. It is the first **night field**:
  a map can name a field it takes after dark (`night:` in FIELD_DEFAULTS.yaml -> `MAP_NIGHT_FIELDS`), so the Cloudstair
  and the Sovereign's Ascent summits, Stormwatch Spire's roof and the Observers' Mesa fight under it at night and on
  their own fields by day. `tools/harness/run_starlight.rb` tests it.
- **The Chess Board (2026-12-09), after Reborn's and Desolation's, with Rejuvenation's castling and gambits.** The
  floor of the Accord Palace (the Court of Wardens, the Sovereign's Throne Room). Every Pokemon takes a piece when
  the battle starts, by its place in the party and its best stat: the last is the Queen (+1 Def, +1 Sp. Def, attacks
  x1.5), the first out a Pawn (survives one hit from full HP), the frailest or the King's Rock holder the King (+1
  priority on attacks), the rest Rooks, Bishops and Knights (x3 into a Queen). The player is told their pieces when
  the board is set. Stomping Tantrum twice upends it into the Grand Stage. `tools/harness/run_chess_board.rb`.
- **Deep Earth (2026-12-09), after Rejuvenation's.** The floor of the Lightless Deep and the Wyrmscar Rift. Gravity
  for the whole battle, every weight doubled, quick moves x0.7 and slow ones x1.3, crashing, throwing and earth moves
  x1.5 to x2. The move Gravity is its set piece: the deep answers and every foe loses half the HP it has left (boss
  Pokemon hold against it). `tools/harness/run_deep_earth.rb`.
- **Back Alley and City (2026-12-09), after Rejuvenation's pair.** Each turns into the other. The **Back Alley**
  (the Long Drop, the Lowlight): healing cut by a third, physical Dark x1.5, knives and stingers x1.5, Bug, Poison and
  Steel x1.3, Fairy halved, Thief x2 when it has something to take; noise brings the watch -> City. The **City** (the
  Smokestack Parade, Lower Crownhaven): physical Normal x1.5, the same three types x1.3, Smog that never misses and
  poisons badly; a thief on the run -> Back Alley. `tools/harness/run_streets.rb`.
- **Glitch (2026-12-09), after Reborn's.** The Meridian Black Site. The Lattice reads the battle by the oldest
  rules: category by type, one Special stat (the higher of Sp. Atk and Sp. Def, attacking and defending), the old
  type chart, critical hits by Speed, no recharge after a knockout. `tools/harness/run_glitch.rb`.
- **Mirror Arena (2026-12-09), after Reborn's.** The Mirror Mere, the Hall of Mirrors, the Speculum. Stages of
  accuracy and evasion become stages of critical-hit chance, beams find a hidden target (x2), light never misses, a
  missed charge breaks a mirror on its user, and a quake shatters them all (1/4 max HP to whoever is not behind
  cover) -> Inverse; Topsy-Turvy there puts the mirrors back. `tools/harness/run_mirror_arena.rb`.
- **The trainers on the new fields (2026-12-09).** Seventeen trainers fight on the seven fields added today, and each
  team was rebuilt for its field: `tools/trainer_field_sets.py` (who, where, and why each move is there),
  `mapgen/layouts/story_new_fields.py` (the events that set a field of their own), TRAINER_FIELD_PLAYBOOK.md section
  11, `tools/harness/run_field_trainers.rb`.
- **Every battle has a field**: see the end of this file.
- **Revision 24: every rule has a reason a player could guess** (`FIELD_LOGIC_AUDIT.md`). The **Glass Dunes** got
  two stages: **Hot Glass** cools into **Mirror Glass** (Reborn's Mirror Arena) after 4 rounds without Fire, and Fire
  reheats it; sound cracks glass, broken glass stays on the ground as an entry hazard, and glass doesn't conduct.
  Elsewhere: the Frozen Lake thaws over 3 rounds of sun instead of at once; caverns have no sky (no sun, rain or
  hail in the Crystal and Dark Crystal Caverns); the Factory shuts out the sun too; wind no longer blows a Wildfire
  out; Sky Drop no longer surfaces an underwater battle; the Wasteland greens into a Meadow; the Neon Grid lost its
  Pulse-move boost.

## Transition map

`A → B (trigger)`. "×n" = that many uses. Stage changes inside one field are listed in its section.
A move changes the field the moment it lands (right after its damage); the rest of that move, its secondary
effects and the old field's after-move effects, still play out as on the old field (FIELD_API §5).

| From | To |
|---|---|
| Silkwood | Wildfire (Fire moves ×3, ×2 in sun) |
| Meadow | Wildfire (Fire ×2, ×1 in sun); Flower Garden (Grassy Terrain, growth moves ×2) |
| Flower Garden (stage 5) | Wildfire (Fire ×2) |
| Wildfire | Embers stage (burns out after 4 rounds unless fed; water, sand, rain; wind only fans it); Embers → Meadow (rain, Grassy Terrain, growth moves ×2) or back to Wildfire (big Fire moves ×2, sun) |
| Volcanic | Cinderglass (big Water or Ice moves ×2, rain, sandstorm) |
| Cinderglass | Volcanic (eruption moves ×3); Water Surface (big Water moves ×3, heavy rain) |
| Desert | Superbloom stage (rain, Water moves ×3); Water Surface (heavy rain, Origin Pulse; from the Superbloom also Water moves ×3); Glass Dunes (hottest Fire moves ×2) |
| Glass Dunes | Mirror Glass stage (4 rounds without Fire; a Fire move reheats it); Water Surface (heavy rain, Origin Pulse ×2, floods ×3); Desert (3 cracks: quakes, heavy blows, damaging sound moves, big Ice moves on Hot Glass; Fire anneals a crack) or Flooded Dunes if it's raining; the Bleed (2 beam clashes) |
| Cave | Crystal Cavern (Power Gem, Diamond Storm ×2); Volcanic (eruption moves ×2); Dragon's Den (Draco Meteor, dragon moves ×2) |
| Mountain | Snowy Mountain (hail, blizzard moves ×2); Volcanic (eruption moves ×2) |
| Snowy Mountain | Mountain (sun, big Fire moves ×2); Volcanic (Eruption, Magma Storm ×2) |
| Beach | Water Surface (tide: big Water moves ×3, heavy rain) |
| Water Surface | Underwater (Dive, Gravity); Frozen Lake (big Ice moves ×3); Corrosive Mire (Sludge Wave, Acid Spray ×2). Over sand only: Glass Dunes (Blue Flare / Fusion Flare, or searing moves ×2, even snuffed); Desert Superbloom (2 rounds of sun) |
| Underwater | Water Surface (Dive, Fly, Bounce) |
| Frozen Lake | Water Surface (Fire, quake or heavy hits ×3; 3 rounds of sun; harsh sun at once; Ice moves refreeze) |
| Corrosive Mire | Water Surface (Misty Terrain, Purify ×2); Wasteland (Fire ×2) |
| Wasteland | Meadow (Grassy Terrain, Purify ×2) |
| Stormfront | Rainbow (Sunny Day ×2) |
| Rainbow | the field it came from, else Meadow (sandstorm, hail, Defog) |
| Crystal Cavern | Dark Crystal (Dark Pulse-style moves, sandstorm); Cave (explosions, quakes ×3) |
| Dark Crystal | Crystal Cavern (light moves ×2); Cave (explosions, quakes ×3) |
| Factory | Scrapyard (explosions, quakes ×3) |
| Scrapyard | Factory (Electric charging moves ×3); Wasteland (acid moves ×2) |
| Colosseum | Frenzy stage (knockouts); Cave (quakes ×3: the arena floor gives way) |
| Fairy Tale | Dragon's Den (Dragon moves ×3) |
| Dragon's Den | Awakened stage (Dragon ×4); Cave (Water/Ice ×3); Fairy Tale (Fairy ×3) |
| Mindscape | Nightmare stage; Inverse (Topsy-Turvy, damaging sound moves ×3 crack the dream) |
| Hollow Cathedral | Consecrated stage (holy moves ×3); Inverse (Topsy-Turvy, Boomburst/Shadow Force ×2) |
| Inverse | the field it came from, else Mindscape (Topsy-Turvy) |
| Back Alley | City (Uproar, Hyper Voice, Echoed Voice, Boomburst: the noise brings the watch) |
| City | Back Alley (Thief, Covet, Pursuit: the fight follows the thief) |
| Glitch | none (the Lattice does not stop reading) |
| Mirror Arena | Inverse (Boomburst, Hyper Voice, Bulldoze, Earthquake, Magnitude, Fissure, Explosion, Self-Destruct, Tectonic Rage: every mirror shatters); Topsy-Turvy on the Inverse field brings it back |
| Chess Board | Grand Stage (Stomping Tantrum or Tectonic Rage ×2: the board is upended) |
| Deep Earth | none (there is nowhere further down) |
| Starlight Arena | New Moon (Black Hole Eclipse, or Dark Void even if it fails: the light is swallowed) |
| The Bleed, Prism Arena | none (they borrow other fields' effects: the Bleed in rotation, and on the Steamline and the Glass Dunes only from the war's fields; the Prism Arena at each knockout, the field of the blow's type) |
| Grand Stage, Neon Grid, New Moon | stage changes only |

### Combos (2026-12-11)

Two moves that change a field together: the second lands within the same round as the first or the round after, by
anyone on either side. Each works only on the fields listed, some only by day or at night
(`015_FieldEffects_Combos.rb`; the in-game Field Notes list them). Reuben: "fields by combos is a good idea, lets look
into those such that it is logically possible on that field, not applicable for all times".

| Combo | Moves | Where | When | Becomes | Why |
|---|---|---|---|---|---|
| Sunshower | Rain Dance + Sunny Day (either order) | Meadow, Beach, Water Surface, Mountain | by day | Rainbow | a rainbow is sunlight through rain, under an open sky |
| Gathering storm | Rain Dance + a wind move (Hurricane, Tailwind, Gust, Twister, Air Cutter, Whirlwind) | Meadow, Beach, Water Surface, Mountain | any | Stormfront | rain and a gale make a storm |
| The clouds part | Moonlight + a star move (Swift, Meteor Mash, Meteor Beam, Cosmic Power, Draco Meteor, Doom Desire) | Mountain, Snowy Mountain, Meadow, Beach, Water Surface | at night | Starlight Arena | moonlight and a falling star on a clear night |
| Into the dream | a sleep move, **then** Dream Eater or Nightmare | New Moon, Starlight Arena, Fairy Tale | any | Mindscape | sleep, then something that feeds on dreams, on the fields of night and stories |
| Lamps lit | Charge or Electric Terrain, then Flash, Discharge, Parabolic Charge or Rising Voltage | City | at night | Neon Grid | the street's lamps and signs, charged and lit after dark |
| Sinkhole | Gravity + Earthquake, Fissure or Magnitude | Cave | any | Deep Earth | gravity and a quake open the floor over the deep |
| Pledges | Fire + Water Pledge | no field, Meadow, Beach, Water Surface, Mountain | any | Rainbow | mainline's own pledge rainbow |
| | Fire + Grass Pledge | Meadow, Silkwood | any | Wildfire | mainline's sea of fire, on ground that burns |
| | Water + Grass Pledge | no field, Meadow, Beach, Wasteland | any | Swamp | (149_Field_Swamp.rb) |

Rain Dance, Sunny Day, Tailwind, Moonlight, Cosmic Power, Electric Terrain and Gravity count even when they "fail"
(Rain Dance in the rain: it is raining). Gyms and bosses on those fields can be changed by combos like by any other
transition.

## Silkwood (`:SILKWOOD`)

*Telluric field. Backdrop `field_silkwood`. Nature Power: BUGBUZZ. Natural type: BUG.*

> Giant webs glisten between the ancient trees...

Bugs ride the silk, the threads carry current, blades cut paths and fire races along the webs.

- Bug x1.5, Grass x1.2, Fire x1.2. Swarm and Overgrow are always active.
- Electroweb x1.5 and never misses: the current runs along the threads (30% paralysis). In rain every Electric move rides the wet silk (x1.2).
- Attack Order, Struggle Bug, Silver Wind x1.5; Lunge, Leech Life, Pounce, Fell Stinger, First Impression x1.3.
- Blades (Cut, X-Scissor, Leaf Blade...) x1.2. Bug-type fliers glide on the silk (Flying x1.2); other fliers weave through it (x0.8).
- Bug contact moves may wrap the target in silk (Speed -1). Bug moves' own added effects are twice as likely.
- String Shot, Electroweb, Sticky Web never miss; String Shot and Silk Trap bind tighter; Defend Order +1 Def more.
- Grounded non-Bug Pokemon step into fresh silk the first time they enter (Speed -1; Heavy-Duty Boots avoid it).
- Bug types sip nectar each turn (1/16 HP). Grassy Terrain +3 turns, Electric Terrain +2 (the webs hold the charge).
- Fire races along the silk: 3 damaging Fire moves (2 in sunlight) set it ablaze -> Wildfire.
- Telluric Seed: +1 Defense, +1 Sp. Def, but the cocoon slows it (-1 Speed).

**Changes:**
- FIRE-type moves x3 → **Wildfire**
- FIRE-type moves, in Sun/HarshSun x2 → **Wildfire**

**Seed (TELLURICSEED):** DEFENSE +1, SPECIAL_DEFENSE +1, SPEED -1.

## Grand Stage (`:GRAND_STAGE`)

*Synthetic field. Backdrop `field_grand_stage`. Nature Power: HYPERVOICE. Natural type: NORMAL.*

> The curtain rises! The spotlight blazes over the stage!

An opera house that plays to the crowd: songs, dances and showpieces build applause in three stages; stalling bores it.

- Applause has 3 stages: Opening Night, Encore, Standing Ovation. Starts at 1.
- Up a stage: 2 dances, 2 damaging sound moves, 2 showpieces (Fake Out, Acrobatics, Pay Day, Celebrate, Encore...), or any critical hit.
- Down a stage: stalling - Protect, Detect, Substitute, Recover, Rest, Yawn, Roost, Splash...
- Normal x1.3 / x1.5 / x1.5. Damaging sound and dance moves x1.3 / x1.4 / x1.5 (Punk Rock, Liquid Voice x1.2 more).
- Pay Day x2; Acrobatics, Drum Beating, Fake Out x1.5; Last Resort x1.3. Sound moves may dazzle (10% confusion).
- Status dances also give +1 Speed; Celebrate raises every stat; Charm-style moves also lower Sp. Atk. Encore lasts 2 turns longer.
- Standing Ovation: every attack +1 critical-hit stage, Sing never misses, Normal types and Dancers bask in applause (1/16 HP).
- Dancer +1 Speed, Punk Rock / Liquid Voice +1 Sp. Atk on entry. Indoors: no weather.
- Synthetic Seed: +1 Speed and Laser Focus, but the spotlight Taunts the holder.
- Saltmere's house: the more townsfolk you've met, the higher Dorian's show starts, and your fans cheer your side from Encore up.
- At Standing Ovation the house cheers you: with a good house his troupe basks at half; with a full house only your side basks, only your attacks get the extra crit stage, and his Sing can miss.

**Changes:**
- Dance moves x2 → stage +1
- Sound moves x2 → stage +1
- CELEBRATE, ENCORE, FAKEOUT, ACROBATICS, LASTRESORT +6 more x2 → stage +1
- PROTECT, DETECT, SUBSTITUTE, REST, RECOVER +9 more → stage -1
- *Stage 2* (`field_grand_stage_2`): 
  - Dance moves x2 → stage +1
  - Sound moves x2 → stage +1
  - CELEBRATE, ENCORE, FAKEOUT, ACROBATICS, LASTRESORT +6 more x2 → stage +1
  - PROTECT, DETECT, SUBSTITUTE, REST, RECOVER +9 more → stage -1
- *Stage 3* (`field_grand_stage_3`): 
  - PROTECT, DETECT, SUBSTITUTE, REST, RECOVER +9 more → stage -1

**Seed (SYNTHETICSEED):** SPEED +1; effects: laser_focus, taunt.

## Water Surface (`:WATER_SURFACE`)

*Elemental field. Backdrop `field_water_surface`. Nature Power: WHIRLPOOL. Natural type: WATER.*

> The battle is taking place on the open water!

Swimmers ride the currents, electricity races across the surface and flames hiss into steam. Nothing touches the ground.

- Water x1.5. Electric x1.5 against grounded targets. Fire x0.5 against grounded targets (it hisses into steam).
- Torrent, Swift Swim, Hydration, Rain Dish and Dry Skin act as if it were raining.
- Whirlpool x2 (and more accurate); Water Pledge x1.5; Dive, Wave Crash, Brine, Aqua Step, Flip Turn, Anchor Shot x1.3; Muddy Water, Surging Strikes x1.2.
- Ground moves and hazards sink: Earthquake, Magnitude, Bulldoze, Dig, Fissure, Stomping Tantrum, Spikes, Toxic Spikes, Stealth Rock fail.
- Grounded non-Water Pokemon wade at x0.75 Speed. Water attacks may sweep grounded non-Water targets along (Speed -1).
- The cool water soothes grounded Pokemon's burns. Water Absorb sips 1/16 HP a turn. Water Compaction +1 Def, Propeller Tail +1 Speed on entry.
- Rain lasts 3 turns longer, Misty Terrain 2 turns longer. Grassy Terrain can't take root.
- Dive (on the turn it strikes) or Gravity -> Underwater. 3 big ice moves -> Frozen Lake. 2 Sludge Waves (or Acid Spray) poison the water -> Corrosive Mire.
- The sea over sand (when it came in over a Desert or the Glass Dunes this battle): Blue Flare or Fusion Flare (or 2 other searing moves: Eruption, Blast Burn, Overheat, V-create...) fuse the drowned sand into the Glass Dunes, even when the water snuffs the flame. 2 rounds of sun (1 of extremely harsh sunlight) burn the sea off and leave the Desert's Superbloom.
- Elemental Seed: +1 Speed and Aqua Ring.

**Changes:**
- DIVE → **Underwater**
- GRAVITY → **Underwater**
- BLIZZARD, SHEERCOLD, GLACIATE, ICEBEAM, FREEZEDRY x3 → **Frozen Lake**
- SLUDGEWAVE, ACIDSPRAY x2 (even if they fail) → **Corrosive Mire**
- over sand only (the sea came in over a Desert or the Glass Dunes this battle): Blue Flare or Fusion Flare, even if the move fails → **Glass Dunes**
- over sand only: 2 other searing moves (Eruption, Blast Burn, Magma Storm, Burn Up, Overheat, Armor Cannon, V-create), even if they fail → **Glass Dunes**
- over sand only: 2 rounds of sun (1 of extremely harsh sunlight) → **Desert** stage 2 (Superbloom)

**Combos:**
- RAINDANCE + SUNNYDAY by day, within a round of each other → **Rainbow**
- RAINDANCE + HURRICANE/TAILWIND/GUST/TWISTER/AIRCUTTER/WHIRLWIND, within a round of each other → **Stormfront**
- MOONLIGHT + SWIFT/METEORMASH/METEORBEAM/COSMICPOWER/DRACOMETEOR/DOOMDESIRE at night, within a round of each other → **Starlight Arena**

**Seed (ELEMENTALSEED):** SPEED +1; effects: aqua_ring.

## Underwater (`:UNDERWATER`)

*Elemental field. Backdrop `field_underwater`. Nature Power: WATERPULSE. Natural type: WATER.*

> Blue silence presses in from every side... The battle is underwater!

The deep belongs to swimmers: Water and Electric surge, sound carries, silt joins ground attacks. Fire can't burn and heavy blows drag.

- Water x1.5. Electric x1.5 and never misses. Flying x0.5 (no air to catch). Sound moves x1.3.
- Ground attacks churn up the seabed and also hit as Water.
- Physical non-Water attacks from non-Water Pokemon x0.5 (Swift Swim and Steelworker swimmers are exempt).
- Anchor Shot x2; Dive, Water Pulse, Whirlpool, Jet Punch x1.5; Octazooka x1.3 (its ink always clouds); Crabhammer, Liquidation x1.2. Whirlpool may spin the target into confusion.
- Fire moves fizzle. Sky Drop and every entry hazard fail. Nothing can be burned; burns wash away on entry.
- Non-Water Pokemon move at half Speed. Torrent, Swift Swim (x2 Speed) and Hydration act as if it were raining.
- No weather or terrain reaches the depths. Water Absorb and Dry Skin drink in the sea (1/16 HP).
- Dive, Fly or Bounce burst up to the surface -> back to the Water Surface (surfacing is not a transform strike).
- Elemental Seed: +1 Speed and Aqua Ring, and the holder adapts to the deep (becomes pure Water type).

**Changes:**
- DIVE → **Water Surface**
- BOUNCE, FLY → **Water Surface**

**Seed (ELEMENTALSEED):** SPEED +1; effects: aqua_ring; special effect.

## Neon Grid (`:NEON_GRID`)

*Synthetic field. Backdrop `field_neon_grid`. Nature Power: DISCHARGE. Natural type: ELECTRIC.*

> Neon circuitry hums beneath your feet!

Electric Pokemon draw power from live circuitry; water and steel conduct; nobody can doze off. Quakes, mud or floods black it out.

- Electric x1.5, Steel x1.2. Neon light moves (Dazzling Gleam, Flash Cannon, Luster Purge...) x1.3.
- Conductors: Gear Grind, Magnet Bomb, Gyro Ball, Flash Cannon, Steel Beam, Surf and Muddy Water also hit as Electric.
- Rising Voltage, Magnet Bomb x1.5; Discharge, Parabolic Charge, Zing Zap, Plasma Fists, Electro Drift, Overdrive x1.3.
- Damaging Water moves carry the grid's current (30% paralysis). Zap Cannon has 80% accuracy; Thunder x1.2.
- Grounded Pokemon can't fall asleep. Surge Surfer is always active. Magnet Rise lasts 3 turns longer.
- Charge also +1 Sp. Atk; Magnet Rise +1 Speed; Eerie Impulse lowers Sp. Atk one stage more.
- Plus / Minus +1 Sp. Atk on entry; Motor Drive, Lightning Rod, Volt Absorb, Electromorphosis start charged. Each turn Motor Drive gains Speed and Volt Absorb heals.
- Electric Terrain lasts 3 turns longer.
- Blackout: 2 quakes, 2 floods (Surf, Muddy Water, Hydro Pump...) or Mud Sport short the grid -> stage 2.
- Blackout: Electric damage surges in a fixed cycle (x0.5, x1.5, x0.8, x2, x1.2, repeat). Dark x1.3, Ghost x1.2; light moves x1.5 and Flash blinds more. 2 charging moves (or Electric Terrain) reboot the grid.
- Synthetic Seed: +1 Sp. Atk and Magnet Rise (it floats above the live grid).

**Changes:**
- EARTHQUAKE, MAGNITUDE, BULLDOZE, FISSURE, PRECIPICEBLADES +2 more x2 → stage 2
- SURF, MUDDYWATER, HYDROPUMP, WATERSPOUT, WAVECRASH x2 → stage 2
- MUDSPORT → stage 2
- *Stage 2* (`field_neon_grid_blackout`): Blackout: Electric damage surges in a fixed cycle, shadows grow strong and light dazzles. Charge it back up to reboot.
  - CHARGE, DISCHARGE, PARABOLICCHARGE, WILDCHARGE, CHARGEBEAM +7 more x2 → stage 1
  - terrain Electric → stage 1

**Seed (SYNTHETICSEED):** SPECIAL_ATTACK +1; effects: magnet_rise.

## Desert (`:DESERT`)

*Telluric field. Backdrop `field_desert`. Nature Power: SANDTOMB. Natural type: GROUND.*

> Heat shimmers over the endless dunes...

Sand-dwellers own the dunes: sand abilities always work, Ground types hide in the sand, and the bones of Ossaria make weapons. Rain wakes a superbloom, a sea-storm floods the dunes, and searing heat makes glass.

- Ground x1.2, Fire x1.2. Ice x0.75 and Water x0.8 (the dunes drink them).
- Sand Rush, Sand Force, Sand Veil and Solar Power work without weather (Solar Power costs no HP here).
- Ground-type Pokemon burrow into the sand: special attacks against them deal x0.67.
- Sand Tomb x2; Scorching Sands, Solar Beam, Solar Blade, Needle Arm, Dig x1.5; Sandsear Storm, Thousand Waves, Heat Wave, Pin Missile and bone moves x1.3.
- Physical Ground moves may kick sand in the eyes (20%, accuracy -1). Sand Attack never misses and drops accuracy one stage more; Shore Up also gives +1 Def.
- Earth Eater draws on the dunes (1/16 HP a turn). Dry Skin dries out in the heat (1/8).
- Hail can't form; Sandstorm +3 turns, Sun +2. Grassy Terrain can't take root.
- Rain, or 3 floods (Surf, Muddy Water, Hydro Pump...) -> Superbloom (stage 2). Heavy rain or Origin Pulse drags the sea in over the dunes -> Water Surface. 2 searing moves (Eruption, Blast Burn, Fusion Flare, Blue Flare...) -> Glass Dunes.
- Superbloom: Grass x1.5, Bug x1.2, petal and seed moves x1.5, Chlorophyll and Leaf Guard active, Grass types drink 1/16 HP a turn. Sun, sandstorm or 2 fire attacks bake it back to dunes; heavy rain, Origin Pulse or 3 more floods drown it -> Water Surface.
- Telluric Seed: +1 Defense, +1 Sp. Def, but it's half-buried (-1 Speed).

**Changes:**
- weather HeavyRain → **Water Surface**
- ORIGINPULSE → **Water Surface**
- weather Rain → stage 2
- SURF, MUDDYWATER, WATERSPOUT, HYDROPUMP, WATERPLEDGE +1 more x3 → stage 2
- ERUPTION, BLASTBURN, FUSIONFLARE, BLUEFLARE, MAGMASTORM +3 more x2 → **Glass Dunes**
- *Stage 2* (`field_desert_bloom`): Superbloom: water woke the seeds in the sand. Grass, Bug and petal moves surge while it lasts.
  - weather HeavyRain → **Water Surface**
  - ORIGINPULSE → **Water Surface**
  - SURF, MUDDYWATER, WATERSPOUT, HYDROPUMP, WATERPLEDGE +1 more x3 → **Water Surface**
  - weather Sun/HarshSun/Sandstorm → stage 1
  - FIRE-type moves x2 → stage 1

**Seed (TELLURICSEED):** DEFENSE +1, SPECIAL_DEFENSE +1, SPEED -1.

## Corrosive Mire (`:CORROSIVE_MIRE`)

*Synthetic field. Backdrop `field_corrosive_mire`. Nature Power: ACIDSPRAY. Natural type: POISON.*

> Toxic sludge bubbles underfoot... the air reeks of corrosion.

Poison Pokemon weaponise the mire: venom laces mud and water, toxins eat through steel, and fire turns the marsh gas into a weapon.

- Poison x1.5; Poison moves' own added effects x1.5 as likely. Poison moves hit Steel types (neutral).
- Grass drinks the toxins: Grass moves also hit as Poison. Mud moves and Muddy Water also hit as Poison.
- Acid, Acid Spray, Smog x2; Clear Smog, Sludge, mud moves, Barb Barrage x1.5; Sludge Wave, Mortal Spin x1.3; Gunk Shot x1.2.
- Venoshock and Barb Barrage hit grounded targets as if they were already poisoned (x2).
- Gunk Shot x1.25 accuracy; Smog and Poison Gas x1.4; Poison Powder, Stun Spore, Sleep Powder x1.25. Damaging Water moves may poison (20%).
- Each turn, every Poison type may fling toxic mud at a grounded foe (30%: poisons). Poison types are nourished (1/16 HP).
- Toxic Boost is always active. Merciless, Corrosion, Poison Touch +1 Attack on entry; Toxic Debris +1 Defense.
- Fire ignites the marsh gas: Fire x1.3 and every damaging Fire move scorches the user's grounded, non-Fire foes for 1/8 HP.
- Misty Terrain, or 2 Purify, cleanse it -> Water Surface. 2 damaging Fire moves burn the gas off -> Wasteland.
- Synthetic Seed: +1 Attack, +1 Sp. Atk, but the holder is poisoned (Guts, Poison Heal and Toxic Boost love it).

**Changes:**
- terrain Misty → **Water Surface**
- PURIFY x2 (even if they fail) → **Water Surface**
- FIRE-type moves x2 → **Wasteland**

**Seed (SYNTHETICSEED):** ATTACK +1, SPECIAL_ATTACK +1; status: POISON.

## Volcanic Field (`:VOLCANIC`)

*Elemental field. Backdrop `field_volcanic`. Nature Power: LAVAPLUME. Natural type: FIRE.*

> Magma churns across the battlefield!

Fire Pokemon draw on the magma; winds carry embers; quakes prime eruptions. Water, ice, rain or sand quench it into black glass.

- Fire x1.5, Ice x0.5. Blaze and Flare Boost are always active; Flash Fire starts lit.
- Rock moves come out superheated (also Fire). Wind moves carry embers (also Fire, x1.2).
- Lava Plume, Flame Burst, Fire Spin, Smog, Clear Smog x1.5; Magma Storm, Earth Power, Heat Crash, Torch Song, Scald, Steam Eruption x1.3; Eruption x1.2.
- Smack Down and Thousand Arrows slam the foe onto the glowing crust (x1.5, also Fire). Grass moves wither against grounded targets (x0.5).
- Eruptions: Eruption, Lava Plume, Magma Storm, Earth Power and quakes prime the volcano; at the end of that round it erupts.
- An eruption: Fire types and Flash Fire / Flare Boost users ride it (+1 Atk or Sp. Atk), Magma Armor +1 Def/Sp. Def; lava rains on other grounded Pokemon (1/8, Fire-scaled; Heatproof, Water Veil, Flame Body, Aqua Ring... protect); sleepers wake; all hazards are blown away.
- Will-O-Wisp never misses; damaging Ground moves may burn grounded targets (20%); Smokescreen drops accuracy one stage more.
- Nothing can be frozen. Magma Armor +1 Def on entry and basks in the magma (1/16 HP a turn).
- Hail can't form; Sun +3 turns. Grassy and Misty Terrain burn away.
- Quenching: 2 floods or big ice moves (Surf, Hydro Pump, Water Spout, Muddy Water, Blizzard...), rain or a sandstorm -> Cinderglass.
- Elemental Seed: +1 Attack, +1 Sp. Atk, +1 Speed, but the holder is burned.

**Changes:**
- SURF, MUDDYWATER, WATERSPOUT, HYDROPUMP, WATERPLEDGE +7 more x2 (even if they fail) → **Cinderglass**
- weather Rain/HeavyRain → **Cinderglass**
- weather Sandstorm → **Cinderglass**

**Seed (ELEMENTALSEED):** ATTACK +1, SPECIAL_ATTACK +1, SPEED +1; status: BURN.

## Cinderglass (`:ASHEN_WASTE`)

*Elemental field. Backdrop `field_ashen_waste`. Nature Power: SCORCHINGSANDS. Natural type: ROCK.*

> The magma has set into black glass... and steam roars from every crack!

A quenched volcano of obsidian, steam and geysers. Swimmers and fire Pokemon ride the steam; water flashes into blinding clouds; obsidian sharpens every rock.

- Rock x1.3, Ground x1.2, Fire x1.2 (heat still glows under the glass). Ice x0.7.
- Geysers blow every 3 rounds (a quake or Dig sets them off that round): Water and Fire types and Steam Engine ride the steam (+1 Speed); other grounded Pokemon take a 1/8 blast (Water-scaled; Water Veil, Heatproof, Magma Armor, Water Absorb... are safe).
- Water floods (Surf, Hydro Pump, Muddy Water...) flash into steam: every Pokemon that isn't Water or Fire type loses 1 accuracy.
- Scald, Steam Eruption, Hydro Steam x1.5 and burn more often (x1.5).
- Obsidian shards: Stone Edge, Stone Axe, Rock Slide, Rock Throw, Power Gem, Diamond Storm, Rock Wrecker x1.3. Stealth Rock cuts twice as deep (Heavy-Duty Boots protect).
- Wind moves whip up glass grit: they also hit as Rock and may lower accuracy (30%). Sandstorms become glass storms (+3 turns).
- Sand Rush and Sand Veil work in the glass-grit. Rock Polish also +1 Speed (it polishes on the obsidian); Smokescreen drops accuracy one stage more.
- Steam Engine +1 Speed on entry and every turn. Magma Armor +1 Def on entry. Hail melts in the steam.
- 3 big fire moves (Eruption, Lava Plume, Magma Storm, Blast Burn...) re-melt it -> Volcanic Field. 3 floods (even ones that miss) or heavy rain fill the caldera -> Water Surface.
- Elemental Seed: +1 Speed, +1 evasion (a cloak of steam), but -1 accuracy (it can't see out either).

**Changes:**
- ERUPTION, LAVAPLUME, MAGMASTORM, FIREPLEDGE, INFERNO +4 more x3 → **Volcanic Field**
- SURF, MUDDYWATER, HYDROPUMP, WATERSPOUT, SPARKLINGARIA +3 more x3 (even if they fail) → **Water Surface**
- weather HeavyRain → **Water Surface**

**Seed (ELEMENTALSEED):** SPEED +1, EVASION +1, ACCURACY -1.

## Inverse Field (`:INVERSE`)

*Magical field. Backdrop `field_inverse`. Nature Power: TRIATTACK. Natural type: GHOST.*

> The world turns inside out... Type matchups are reversed!

The Reverse World: the type chart is inverted, reflections strike back harder, and creatures of mind and shadow move freely.

- Inverse type chart: immunities and resistances become weaknesses (x2); weaknesses become resistances (x0.5). Airborne Pokemon still dodge Ground moves.
- Ghost, Psychic and Dark x1.2. Shadow Force, Mirror Shot x1.5; Phantom Force, Foul Play x1.3; Psyshock x1.2.
- Reflections strike back harder: Counter, Mirror Coat, Metal Burst and Comeuppance deal x1.25. Mirror Shot always lowers accuracy.
- Psychic attacks may turn the target's thoughts inside out (10% confusion). Confuse Ray, Hypnosis, Dark Void x1.2 accuracy.
- Contrary Pokemon feel at home (+1 Speed on entry). Magic Bounce and Mirror Armor +1 Sp. Def / Def on entry.
- Trick Room, Magic Room and Wonder Room last 3 turns longer; Psychic Terrain 3 turns longer. Topsy-Turvy also gives +1 Speed.
- Topsy-Turvy rights the world -> the field it came from (or the Mindscape).
- Magical Seed: +1 Attack, +1 Sp. Atk, but -2 Speed (perfect under Trick Room).

**Changes:**
- TOPSYTURVY → returns to the previous field (else Mindscape)

**Seed (MAGICALSEED):** SPEED -2, ATTACK +1, SPECIAL_ATTACK +1.

## The Bleed (`:BLEED`)

*Magical field. Backdrop `field_bleed`. Nature Power: TRIATTACK. Natural type: PSYCHIC.*

> Reality frays at the edges... The Bleed is spreading!

Every 3 rounds it borrows another field's effects. Raw Imprint energy rewards coverage, shapeshifters and type-shifting moves.

- Every 3 rounds (and at once) it borrows the full effects of another field at random. Borrowed fields never transform the Bleed and their seeds don't react.
- Where the Fire and Ice Imprints meet (the Steamline, the Glass Dunes) it only echoes the war's own fields: Volcanic, Cinderglass, Frozen Lake, Snowy Mountain, Desert, Water Surface, Glass Dunes.
- Attacks that don't match the user's type x1.2 (raw Imprint energy rewards coverage).
- Type-shifting moves drink the raw Imprints: Judgment, Multi-Attack, Techno Blast, Revelation Dance, Weather Ball, Terrain Pulse, Hidden Power x1.3.
- Protean, Libero and Color Change Pokemon adapt fast (+1 Speed on entry). Mimicry takes the Bleed's natural type (Psychic).
- End of turn: each Pokemon has a 20% chance to have its power warped - one stat +1, another -1.
- Magical Seed: a random stat +2. Synthetic Seed: +1 Defense and +1 Sp. Def (insulated against the warp).

**Seed (MAGICALSEED):** special effect.

**Seed (SYNTHETICSEED):** DEFENSE +1, SPECIAL_DEFENSE +1.

## Colosseum (`:COLOSSEUM`)

*Synthetic field. Backdrop `field_colosseum`. Nature Power: BRICKBREAK. Natural type: FIGHTING.*

> The crowd roars as the fighters enter the pit!

The crowd decides: punches, kicks and throws land harder, knockouts are rewarded, underdogs are cheered and mind games booed. No hiding, no running.

- Fighting x1.2 (x1.5 in a Frenzy). Punching moves and kicks x1.2 (x1.3 in a Frenzy); throws into the cage (Circle Throw, Storm Throw, Vital Throw, Dragon Tail, Submission, Seismic Toss) x1.5.
- Focus Punch x1.5; Revenge, Payback, Retaliate, Avalanche, Lash Out, Reversal x1.3; Beat Up, Fell Stinger, Pay Day x2 (the crowd throws coins).
- The crowd: knocking out a foe gives +1 Attack (physical finisher) or Sp. Atk (special). An underdog at 1/3 HP or less deals x1.2 (x1.3 in a Frenzy). Special Psychic mind games are booed (x0.8).
- Inner Focus and Steadfast: +1 critical-hit stage. Focus Blast x1.2 accuracy. Focus Energy also +1 Attack; No Retreat also +1 Speed; Sand Attack drops accuracy one stage more.
- No Guard and Justified +1 Attack, Battle Armor and Shell Armor +1 Defense on entry.
- Double Team and Minimize fail (nowhere to hide); Roar and Whirlwind fail (no one leaves the pit).
- Frenzy (stage 2): after 2 knockouts. Every attack +1 critical-hit stage. 2 stalling moves (Protect, Recover, Rest, Substitute...) calm the crowd again.
- 3 quakes bring the old mine shaft down -> Cave.
- Synthetic Seed: +1 Attack and Focus Energy, but the crowd's roar Taunts the holder.

**Changes:**
- a field condition (see notes) → stage 2
- EARTHQUAKE, MAGNITUDE, BULLDOZE, FISSURE, HEADLONGRUSH x3 → **Cave**
- *Stage 2* (`field_colosseum`): Frenzy: the crowd is wild - every attack is likelier to crit and the fighters hit harder.
  - PROTECT, DETECT, REST, RECOVER, SLACKOFF +3 more x2 → stage 1
  - EARTHQUAKE, MAGNITUDE, BULLDOZE, FISSURE, HEADLONGRUSH x3 → **Cave**

**Seed (SYNTHETICSEED):** ATTACK +1; effects: focus_energy, taunt.

## Flower Garden (`:FLOWER_GARDEN`)

*Telluric field. Backdrop `field_flower_garden`. Nature Power: MAGICALLEAF. Natural type: GRASS.*

> Tiny buds dot the garden beds.

Grows in 5 stages from tending, sun, rain and Grass attacks; Grass, Bug and (later) Fire grow stronger. Fire, blades, frost and acid cut it back.

- 5 growth stages; the gym's starting stage depends on the puzzle.
- Grows +1: Growth, Rototiller, Flower Shield, Ingrain, Water Sport, Aromatherapy, Floral Healing, Life Dew, Leech Seed, the Pledges (they count even if they fail); sun or rain starting; Grassy Terrain starting; every 2 Grass attacks; a Flower Veil or Flower Gift Pokemon entering.
- Cut back -1: Fire attacks (stages 1-4), non-Grass blades (Slash, X-Scissor, Air Slash...), hail. Acid (Acid Spray, Sludge Wave, Corrosive Gas) burns it back to stage 1.
- Grass x1.1 / 1.2 / 1.3 / 1.5 / 2.0. Bug - / 1.1 / 1.2 / 1.3 / 1.5. Fire - / - / 1.1 / 1.3 / 1.5. Petal moves - / 1.2 / 1.3 / 1.5 / 1.5. Cut x1.5 at every stage.
- Stage 3+: Overgrow, Swarm and Grass Pelt always active; Sweet Scent also lowers Def and Sp. Def; Growth and Rototiller give +1 Atk and Sp. Atk more; powder moves x1.2 accuracy; grounded Grass types drink 1/16 HP a turn.
- Stage 4+: Chlorophyll and Flower Gift active; Bug types feast on nectar (1/16 HP).
- Stage 5: the overgrowth shields Grass types (their weaknesses become neutral) - but 2 Fire attacks set it ablaze -> Wildfire.
- Grassy Terrain lasts 3 turns longer at every stage.
- Telluric Seed: +1 Sp. Def and Ingrain, and the garden grows one stage.

**Changes:**
- GROWTH, ROTOTILLER, FLOWERSHIELD, INGRAIN, WATERSPORT +6 more → stage +1
- weather Sun/HarshSun/Rain/HeavyRain → stage +1
- terrain Grassy → stage +1
- GRASS-type moves x2 → stage +1
- FIRE-type moves → stage -1
- CUT, FURYCUTTER, SLASH, NIGHTSLASH, XSCISSOR +13 more → stage -1
- weather Hail → stage -1
- ACIDSPRAY, SLUDGEWAVE, CORROSIVEGAS, ACID → stage 1
- *Stage 2* (`field_flower_garden_2`): 
  - GROWTH, ROTOTILLER, FLOWERSHIELD, INGRAIN, WATERSPORT +6 more → stage +1
  - weather Sun/HarshSun/Rain/HeavyRain → stage +1
  - terrain Grassy → stage +1
  - GRASS-type moves x2 → stage +1
  - FIRE-type moves → stage -1
  - CUT, FURYCUTTER, SLASH, NIGHTSLASH, XSCISSOR +13 more → stage -1
  - weather Hail → stage -1
  - ACIDSPRAY, SLUDGEWAVE, CORROSIVEGAS, ACID → stage 1
- *Stage 3* (`field_flower_garden_3`): 
  - GROWTH, ROTOTILLER, FLOWERSHIELD, INGRAIN, WATERSPORT +6 more → stage +1
  - weather Sun/HarshSun/Rain/HeavyRain → stage +1
  - terrain Grassy → stage +1
  - GRASS-type moves x2 → stage +1
  - FIRE-type moves → stage -1
  - CUT, FURYCUTTER, SLASH, NIGHTSLASH, XSCISSOR +13 more → stage -1
  - weather Hail → stage -1
  - ACIDSPRAY, SLUDGEWAVE, CORROSIVEGAS, ACID → stage 1
- *Stage 4* (`field_flower_garden_4`): 
  - GROWTH, ROTOTILLER, FLOWERSHIELD, INGRAIN, WATERSPORT +6 more → stage +1
  - weather Sun/HarshSun/Rain/HeavyRain → stage +1
  - terrain Grassy → stage +1
  - GRASS-type moves x2 → stage +1
  - FIRE-type moves → stage -1
  - CUT, FURYCUTTER, SLASH, NIGHTSLASH, XSCISSOR +13 more → stage -1
  - weather Hail → stage -1
  - ACIDSPRAY, SLUDGEWAVE, CORROSIVEGAS, ACID → stage 1
- *Stage 5* (`field_flower_garden_5`): 
  - FIRE-type moves x2 → **Wildfire**
  - CUT, FURYCUTTER, SLASH, NIGHTSLASH, XSCISSOR +13 more → stage -1
  - weather Hail → stage -1
  - ACIDSPRAY, SLUDGEWAVE, CORROSIVEGAS, ACID → stage 1

**Seed (TELLURICSEED):** SPECIAL_DEFENSE +1; effects: ingrain; special effect.

## Frozen Lake (`:FROZEN_LAKE`)

*Elemental field. Backdrop `field_frozen_lake`. Nature Power: ICEBEAM. Natural type: ICE.*

> The battle is taking place on a frozen lake!

Skaters glide and build speed, boulders freeze, quakes splinter the ice into spikes. Fire, quakes and heavy blows crack it; ice attacks refreeze it; a few rounds of sunlight thaw it.

- Ice x1.5. Rock moves freeze into ice boulders (also Ice).
- Skating: Rapid Spin, Rollout, Ice Ball x1.5; Triple Axel, Ice Spinner, Spin Out, Aqua Step, Chilling Water x1.3.
- Sliding: grounded users of priority strikes, Ice Shard, Rollout, Ice Ball, Steamroller, Spin Out, Ice Spinner, Lunge or Defense Curl gain +1 Speed.
- Icy Wind and Glaciate drop Speed one stage more. Slush Rush, Snow Cloak and Ice Body work without hail; Ice Scales and Thick Fat +1 Def on entry.
- Quakes splinter the ice: Earthquake, Magnitude, Bulldoze, Fissure and Stomping Tantrum lay a layer of Spikes on both sides.
- Dig fails (the ice is far too thick). Hail lasts 3 turns longer; Aurora Veil works without hail. Grassy Terrain can't take root.
- Cracking: 3 hits from any mix of damaging Fire moves, quakes and heavy blows (High Horsepower, Heavy Slam, Body Press, Headlong Rush, Heat Crash) -> Water Surface. Each damaging Ice move refreezes one crack.
- Thaw: 3 rounds of sunlight melt the lake (each damaging Ice move refreezes one round's thaw); the harsh sun of Desolate Land melts it at once.
- Elemental Seed: +2 Speed - but the holder skates straight across the jagged ice (1/8 HP).

**Changes:**
- a field-specific move condition (see notes) x3 → **Water Surface**
- ICE-type moves → rewinds progress
- 3 rounds of sunlight (each damaging Ice move refreezes one) → **Water Surface**
- weather HarshSun → **Water Surface**

**Seed (ELEMENTALSEED):** SPEED +2.

## Stormfront (`:STORMFRONT`)

*Elemental field. Backdrop `field_stormfront`. Nature Power: HURRICANE. Natural type: FLYING.*

> Gale-force winds howl across the airship deck!

Fliers ride the gale, wind and Electric moves surge, Tailwind lingers and hazards blow off the deck. In rain, lightning strikes the highest flier - or an Electric Pokemon channels it.

- Electric x1.3, Flying x1.2. Wind moves (Gust, Twister, Hurricane, Air Cutter, Icy Wind, Heat Wave, Silver Wind, the four Storm moves...) x1.2.
- Smack Down x2 and Thousand Arrows x1.5 (slammed onto the deck); Fly, Bounce, Sky Drop, Sky Attack, Dragon Ascent x1.3.
- Hurricane, Thunder and the Storm moves never miss.
- Spikes, Toxic Spikes and Sticky Web blow off the deck (they fail). Tailwind lasts 2 turns longer.
- On entry: Wind Rider +1 Attack, Wind Power charged, Big Pecks +1 Defense, Levitate +1 Speed.
- Lightning (rain only): each turn every airborne Pokemon may be struck (15%, 1/8 HP, Electric-scaled). Airborne Electric types channel it instead (+1 Sp. Atk); Lightning Rod (+1 Sp. Atk), Motor Drive (+1 Speed) and Volt Absorb (heals 1/8) draw the bolts.
- The storm swallows the sun: Sun can't start. Electric Terrain lasts 3 turns longer.
- 2 Sunny Days (they count even though the sun can't break through) tear the storm open -> Rainbow.
- Elemental Seed: +1 Speed and Charge.

**Changes:**
- SUNNYDAY x2 (even if they fail) → **Rainbow**

**Seed (ELEMENTALSEED):** SPEED +1; effects: charge.

## Mindscape (`:MINDSCAPE`)

*Magical field. Backdrop `field_mindscape`. Nature Power: PSYCHIC. Natural type: PSYCHIC.*

> The world dissolves into a sea of drifting thoughts...

Thought is made real: Psychic surges, nightmares take shape, rooms fold longer, dreams are shallow. Dark moves curdle it into a Nightmare; noise or Topsy-Turvy shatter it.

- Dream (stage 1): Psychic x1.5; Dark and Ghost x1.2 (nightmares lurk). Damaging sound moves x1.2.
- Dream Eater, Mirror Shot, Psybeam x1.5; Expanding Force, Mystical Fire, Extrasensory, Future Sight, Esper Wing, Lumina Crash x1.3; Psyshock, Stored Power x1.2.
- A disciplined mind resists: Psychic moves deal x0.75 to Inner Focus, Own Tempo and Oblivious Pokemon.
- Dream-sleep is shallow: sleepers wake twice as fast. Meditate and Kinesis work one stage better.
- Forewarn and Anticipation +1 Sp. Def on entry; Telepathy +1 Speed. Trick Room, Magic Room, Wonder Room +2 turns; Psychic Terrain +3.
- Dark Void, Nightmare or Spite (or 3 Dark attacks) curdle the dream -> Nightmare (stage 2).
- Nightmare: Dark and Ghost x1.5, Psychic x1.2, Fairy x0.8. Hex x1.5, Dream Eater x2; Hypnosis and Dark Void more accurate; Dark and Ghost types feed on the dread (1/16 HP a turn); sleep is no longer shallow. 2 soothing moves (Calm Mind, Heal Bell, Aromatherapy, Sweet Kiss, Wish...) calm it back to a dream.
- Topsy-Turvy, or 3 damaging sound moves, crack the dream -> Inverse Field.
- Magical Seed: +2 Sp. Atk, but the flood of thoughts confuses the holder.

**Changes:**
- DARKVOID, NIGHTMARE, SPITE → stage 2
- DARK-type moves x3 → stage 2
- TOPSYTURVY → **Inverse Field**
- Sound moves x3 → **Inverse Field**
- *Stage 2* (`field_mindscape_nightmare`): Nightmare: shadows feed on dread and grow strong; light falters. Soothing moves calm it back into a dream.
  - CALMMIND, AROMATHERAPY, HEALBELL, SWEETKISS, LUNARBLESSING +2 more x2 → stage 1
  - TOPSYTURVY → **Inverse Field**
  - Sound moves x3 → **Inverse Field**

**Seed (MAGICALSEED):** SPECIAL_ATTACK +2.

## Crystal Cavern (`:CRYSTAL_CAVERN`)

*Magical field. Backdrop `field_crystal_cavern`. Nature Power: POWERGEM. Natural type: ROCK.*

> Prismatic crystals glitter all around!

The crystals' glow cycles Fire > Water > Grass > Psychic each round: Rock moves (and Stealth Rock) take that type, and that type shines. Light refracts, barriers mirror. Darkness or sand blots out the light.

- Rock x1.3, Dragon x1.2 (old wyrms hoarded these crystals). Damaging sound moves x1.2 (the crystals ring).
- The glow cycles each round: red (Fire) > blue (Water) > green (Grass) > amethyst (Psychic), starting at random. Rock moves also hit as the glow's type; moves OF the glow's type are x1.2.
- Stealth Rock flares with the glow: an extra 1/16 hit of that type on entry.
- Light moves refract into dazzling beams (x1.5): Power Gem, Diamond Storm, Flash Cannon, Dazzling Gleam, Aurora Beam, Luster Purge, Mist Ball, Moongeist Beam, Prismatic Laser, Meteor Beam, Lumina Crash, Ancient Power...
- Ancient Power's stat boost is twice as likely. Flash drops accuracy one stage more; Rock Polish also +1 Sp. Atk.
- Reflect, Light Screen and Aurora Veil last 2 turns longer; Aurora Veil works without hail. Prism Armor Pokemon take x0.75 from every hit.
- Underground: Sun, Rain and Hail can't start (cave dust still can: a sandstorm smothers the light).
- Dark Pulse, Night Daze, Dark Void, Fiery Wrath or a sandstorm -> Dark Crystal Cavern. An explosion, or 3 quakes -> Cave (the crystals shatter).
- Magical Seed: +1 Sp. Atk and a Light Screen for its side.

**Changes:**
- DARKPULSE, NIGHTDAZE, DARKVOID, FIERYWRATH (even if they fail) → **Dark Crystal Cavern**
- weather Sandstorm → **Dark Crystal Cavern**
- EXPLOSION, SELFDESTRUCT, MISTYEXPLOSION → **Cave**
- EARTHQUAKE, MAGNITUDE, BULLDOZE, FISSURE x3 → **Cave**

**Seed (MAGICALSEED):** SPECIAL_ATTACK +1; effects: light_screen.

## Dark Crystal Cavern (`:DARK_CRYSTAL`)

*Magical field. Backdrop `field_dark_crystal`. Nature Power: DARKPULSE. Natural type: DARK.*

> Darkness fills the cavern. The crystals have gone black...

Creatures of the dark hunt by feel and hide in it; obsidian edges cut. Most Pokemon struggle to aim. Light pierces the dark and can rekindle the crystals.

- Dark x1.5, Ghost x1.3, Rock x1.2 (obsidian). Dark and Ghost Pokemon melt into the dark: x0.83 damage taken.
- Shadow Sneak, Sucker Punch, Shadow Claw, Night Slash x1.5 (struck from the dark); Stone Edge, Stone Axe x1.2.
- Light moves (Power Gem, Flash Cannon, Dazzling Gleam, Luster Purge, Meteor Beam...) x1.2 - they pierce the dark.
- Damaging moves from Pokemon that aren't Dark, Ghost or Rock are x0.9 accurate (Keen Eye, Illuminate, Mind's Eye, No Guard see fine). Illuminate +1 accuracy on entry.
- Dark and Ghost contact moves: +1 critical-hit stage. Flash drops accuracy one stage more. Solar Beam and Solar Blade fail (no light to gather).
- Prism Armor Pokemon take x0.75 from every hit.
- Underground: Sun, Rain and Hail can't start.
- 2 light moves (Flash, Tail Glow and Light of Ruin count too) -> Crystal Cavern. An explosion or 3 quakes -> Cave.
- Magical Seed: +1 Attack, +1 Sp. Atk.

**Changes:**
- AURORABEAM, SIGNALBEAM, FLASHCANNON, LUSTERPURGE, MISTBALL +15 more x2 (even if they fail) → **Crystal Cavern**
- EXPLOSION, SELFDESTRUCT, MISTYEXPLOSION → **Cave**
- EARTHQUAKE, MAGNITUDE, BULLDOZE, FISSURE x3 → **Cave**

**Seed (MAGICALSEED):** ATTACK +1, SPECIAL_ATTACK +1.

## Hollow Cathedral (`:HOLLOW_CATHEDRAL`)

*Magical field. Backdrop `field_hollow_cathedral`. Nature Power: SHADOWBALL. Natural type: GHOST.*

> Candles gutter in the ruined nave... Restless spirits stir in the gloom.

Ghosts gather in the gloom and the veil is thin (Ghost and Normal hit each other). Hymns echo, candles burn with ghostfire. Holy light consecrates it.

- Haunted (stage 1): Ghost x1.5; Ghost moves' own added effects x1.5 as likely. Damaging sound moves x1.3 (the nave echoes).
- The veil is thin: Ghost moves hit Normal types and Normal moves hit Ghost types (neutral).
- Ghostfire: Fire moves also hit as Ghost. Will-O-Wisp never misses.
- Astonish x2; Ominous Wind x1.5 (its boost twice as likely); Poltergeist, Spirit Shackle, Mystical Fire, Infernal Parade and the ossuary's bone moves x1.3. Night Shade x1.5. Lick always paralyzes.
- The spirits crowd around sleepers: Ghost attacks against a sleeping target x1.3. Scary Face also lowers Attack.
- Cursed Body, Perish Body, Wandering Spirit, Mummy +1 Sp. Def on entry; Rattled Pokemon jump at shadows (+1 Speed).
- 3 holy acts (Sacred Fire, Sacred Sword, Judgment, Dazzling Gleam, Light of Ruin, Purify, Heal Bell; they count even if they fail) -> Consecrated (stage 2).
- Consecrated: Ghost and Dark x0.8, Fairy x1.2, holy moves x1.5, hymns (sound) x1.3. Normal moves strike Ghost types super effectively. Curses are lifted each turn; Justified +1 Attack on entry. 2 Ghost rites (Curse, Spite, Grudge, Nightmare, Last Respects, Destiny Bond) by a Ghost type bring the spirits back.
- Topsy-Turvy, or 2 dimension-rending moves (Boomburst, Shadow Force, Hyperspace Fury/Hole), shatter the glass -> Inverse Field.
- Magical Seed: +1 Sp. Def, and a wandering spirit makes the holder part Ghost type.

**Changes:**
- SACREDFIRE, SACREDSWORD, JUDGMENT, DAZZLINGGLEAM, LIGHTOFRUIN +2 more x3 → stage 2
- TOPSYTURVY → **Inverse Field**
- BOOMBURST, SHADOWFORCE, HYPERSPACEFURY, HYPERSPACEHOLE x2 → **Inverse Field**
- *Stage 2* (`field_hollow_cathedral_consecrated`): Consecrated: Ghost and Dark weakened, Fairy, hymns and holy moves strengthened, Normal moves smite Ghosts. Ghost rites can undo it.
  - CURSE, SPITE, GRUDGE, NIGHTMARE, LASTRESPECTS +1 more x2 → stage 1
  - TOPSYTURVY → **Inverse Field**
  - BOOMBURST, SHADOWFORCE, HYPERSPACEFURY, HYPERSPACEHOLE x2 → **Inverse Field**

**Seed (MAGICALSEED):** SPECIAL_DEFENSE +1; becomes part GHOST type.

## Factory (`:FACTORY`)

*Synthetic field. Backdrop `field_factory`. Nature Power: GEARGRIND. Natural type: STEEL.*

> Gears grind and molten steel pours... The foundry roars to life!

Steel Pokemon mesh with the machinery: gears, hammers and rollers ring out, metal-tuning moves work better, the crucibles' heat softens rival plating. Explosions or quakes wreck it.

- Steel x1.5, Electric x1.2, Fire x1.2 (the crucibles). Steelworker and Steely Spirit users' Steel moves x1.2 more.
- Gear Grind x2; Magnet Bomb, Steel Roller, Steamroller, Gyro Ball, Techno Blast x1.5; Double Iron Bash, Flash Cannon, Steam Eruption, Spin Out, Explosion, Self-Destruct, Misty Explosion x1.3; hammers (Hammer Arm, Ice/Wood/Crab/Dragon/Gigaton Hammer) x1.3.
- Damaging Fire moves may soften a Steel target's plating (30%, Defense -1). Metal Sound and Screech never miss.
- Shift Gear also +1 Defense; Autotomize, Iron Defense and Metal Sound work one stage better; Magnet Rise +1 Speed and lasts 3 turns longer.
- On entry: Light Metal +1 Speed, Heavy Metal +1 Defense, Download +1 Speed (it syncs with the line).
- Nothing can be frozen near the crucibles. Indoors: no weather can start (the crucibles' heat is what powers Fire here). Electric Terrain +2.
- An explosion (Explosion, Self-Destruct, Misty Explosion, Mind Blown) wrecks it at once; 3 quakes bring the catwalks down. Either leaves a Scrapyard.
- Synthetic Seed: +1 Attack and +1 Speed.

**Changes:**
- EXPLOSION, SELFDESTRUCT, MISTYEXPLOSION, MINDBLOWN → **Scrapyard**
- EARTHQUAKE, MAGNITUDE, BULLDOZE, FISSURE, HEADLONGRUSH +2 more x3 → **Scrapyard**

**Seed (SYNTHETICSEED):** ATTACK +1, SPEED +1.

## Scrapyard (`:SCRAPYARD`)

*Synthetic field. Backdrop `field_scrapyard`. Nature Power: GUNKSHOT. Natural type: STEEL.*

> Jagged scrap and leaking chemicals litter the ground...

Scavengers thrive: junk is ammunition, oil burns, cables spark and rust leaves Steel weak to Water. Recharge the machines to restart the line.

- Steel x1.2, Poison x1.2 (leaking chemicals). Fling x2; Smog x1.5; Gunk Shot, Clear Smog, Magnet Bomb, Metal Claw, Explosion, Self-Destruct x1.3.
- Rust: Water moves are super effective against Steel types.
- Oil slicks: damaging Fire moves may splash burning oil (20% burn). Live cables: Electric attacks may paralyze Steel targets (20%).
- Stealth Rock is mixed with scrap: an extra 1/16 Steel-scaled hit on entry (Heavy-Duty Boots protect). Smokescreen drops accuracy one stage more.
- Scavengers: Pickup +1 Speed, Scrappy +1 Attack, Magnet Pull +1 Defense (it pulls scrap armor onto itself) on entry.
- Shift Gear and Gear Up fail (the gears have rusted). Gunk Shot x1.25 accuracy.
- 3 charging moves (Charge, Discharge, Wild Charge, Magnet Rise, Electric Terrain...; they count even if they fail) restart the machines -> Factory. 2 acid moves (Acid Spray, Sludge Wave, Corrosive Gas, Acid Armor...) leach the chemicals out -> Wasteland.
- Synthetic Seed: +1 Defense, +1 Sp. Def, but the bolted-on scrap is heavy (-1 Speed).

**Changes:**
- CHARGE, DISCHARGE, PARABOLICCHARGE, WILDCHARGE, CHARGEBEAM +6 more x3 (even if they fail) → **Factory**
- ACIDSPRAY, SLUDGEWAVE, CORROSIVEGAS, ACIDARMOR, ACID x2 (even if they fail) → **Wasteland**

**Seed (SYNTHETICSEED):** DEFENSE +1, SPECIAL_DEFENSE +1, SPEED -1.

## New Moon (`:NEW_MOON`)

*Magical field. Backdrop `field_new_moon`. Nature Power: DARKPULSE. Natural type: DARK.*

> The moon has gone dark over Underveil... Something moves in the shadows.

A darkness ladder. Creatures of the dark hide and strike from it; stars and true light pierce it. Dark moves deepen it into an Abyss; enough light relights Nadir's lamps.

- New Moon (stage 1): Dark x1.5; shadow moves (Dark Pulse, Night Slash, Shadow Ball, Shadow Claw, Sucker Punch, Phantom Force...) x1.2.
- Moves from Pokemon that aren't Dark or Ghost are x0.9 accurate (Keen Eye, Illuminate, Mind's Eye, Compound Eyes, No Guard see fine). Night Daze never misses. Illuminate +1 accuracy on entry.
- Stars and light pierce the dark: Swift x1.5; Meteor Mash, Meteor Beam x1.3; light moves (Dazzling Gleam, Flash Cannon, Photon Geyser...) x1.3. Flash blinds one stage more; Cosmic Power also +1 Sp. Atk.
- Feint Attack and Thief x1.5. Moonlight fails and Moonblast loses its glow (x0.75). The sun can't rise here.
- Dark Void, or 3 deepening moves (Dark Pulse, Night Daze, Moongeist Beam, Ominous Wind, Night Shade...) -> Abyss (stage 2).
- Abyss: Dark x1.5, Ghost x1.3, shadow moves x1.4; light moves x0.75; accuracy x0.8 for those who can't see; Solar Beam and Solar Blade fail. 2 light moves push it back to stage 1.
- 3 light moves on the New Moon relight Nadir's gaslamps -> Lamplight (stage 3): Dark x1.2, Fire and Electric x1.2 (the lamps), light moves x1.3, thieves x1.5, normal accuracy; Pickpocket and Frisk +1 Speed on entry. 3 Dark attacks snuff the lamps (stage 1).
- Magical Seed: +1 accuracy and Focus Energy - and it draws the shadows in (New Moon -> Abyss; Lamplight -> New Moon).

**Changes:**
- DARKVOID → stage 2
- DARKPULSE, NIGHTDAZE, MOONGEISTBEAM, OMINOUSWIND, ASTRALBARRAGE +1 more x3 → stage 2
- FLASH, TAILGLOW, DAZZLINGGLEAM, LIGHTOFRUIN, PHOTONGEYSER +7 more x3 → stage 3
- *Stage 2* (`field_new_moon_abyss`): Abyss: the darkness is total. Shadows strike hard, light barely carries, the blind can hardly aim.
  - FLASH, TAILGLOW, DAZZLINGGLEAM, LIGHTOFRUIN, PHOTONGEYSER +7 more x2 → stage 1
- *Stage 3* (`field_new_moon_lamplight`): Lamplight: the undercity's lamps are lit. Lamplighters' fire and current flare, thieves work the shadows between the lamps.
  - DARK-type moves x3 → stage 1

**Combos:**
- HYPNOSIS/SLEEPPOWDER/SPORE/SING/GRASSWHISTLE/LOVELYKISS/DARKVOID/YAWN then DREAMEATER/NIGHTMARE, within a round of each other → **Mindscape**

**Seed (MAGICALSEED):** ACCURACY +1; effects: focus_energy; special effect.

## Fairy Tale (`:FAIRY_TALE`)

*Magical field. Backdrop `field_fairy_tale`. Nature Power: SECRETSWORD. Natural type: FAIRY.*

> Once upon a time, in a castle deep in the forest... the story begins!

Fairies cast spells, knights draw gleaming blades and dragons breathe dragonfire. Armour and magic shine; true love's kiss wakes any sleeper. Rouse the dragon to change the story.

- Fairy x1.5, Dragon x1.5, Steel x1.3. Marvel Scale is always active.
- Knights: blade moves x1.3, and x1.2 more against Dragons; Steel moves strike Dragons like a dragonslayer (x1.5). Cut and Slash become gleaming Steel blades.
- Dragonfire: Fire moves also hit as Dragon.
- Spells: Draining Kiss x2; Magical Leaf, Fairy Wind, Mystical Fire, Ancient Power, Relic Song, Sparkling Aria, Fleur Cannon x1.5; Moongeist Beam, Behemoth Bash x1.3.
- True love's kiss: Draining Kiss and Sweet Kiss wake a sleeping target. Sweet Kiss never misses.
- King's Shield +1 Def, Crafty Shield +1 Sp. Def, Flower Shield +1 Def and Sp. Def; Noble Roar lowers Atk and Sp. Atk one stage more.
- On entry: Battle Armor, Shell Armor +1 Def; Magic Guard, Magic Bounce, Mirror Armor, Pastel Veil +1 Sp. Def; Magician +1 Sp. Atk.
- Sleepers dream of happily ever after (1/16 HP a turn). Misty Terrain lasts 3 turns longer.
- 3 Dragon attacks rouse the dragon beneath the castle -> Dragon's Den.
- Magical Seed: +1 Sp. Atk and +1 Sp. Def (a fairy godmother's blessing).

**Changes:**
- DRAGON-type moves x3 → **Dragon's Den**

**Combos:**
- HYPNOSIS/SLEEPPOWDER/SPORE/SING/GRASSWHISTLE/LOVELYKISS/DARKVOID/YAWN then DREAMEATER/NIGHTMARE, within a round of each other → **Mindscape**

**Seed (MAGICALSEED):** SPECIAL_ATTACK +1, SPECIAL_DEFENSE +1.

## Dragon's Den (`:DRAGONS_DEN`)

*Elemental field. Backdrop `field_dragons_den`. Nature Power: DRAGONPULSE. Natural type: DRAGON.*

> Magma glows beneath a dragon's hoard... Ancient wyrms watch from the stone.

Dragons are armoured by their lair, fire runs in the floor and the hoard pays out. Dragon attacks awaken the den; Water and Ice cool it; Fairy magic tames it.

- Dragon x1.5, Fire x1.3. Water and Ice x0.7 (the lair's heat). Dragon types are armoured by their lair (x0.83 damage taken).
- Pay Day x2; Make It Rain, Dragon Breath x1.5 (Dragon Breath also hits as Fire); Smack Down and Thousand Arrows x2 (onto the magma, also Fire); bone moves, Lava Plume, Magma Storm, Earth Power, Power Gem, Diamond Storm x1.3.
- Dragon Rage deals 140 HP (200 in Wyrmfire). Dragon Rush x1.25 accuracy.
- Magma Armor: immune to Fire, +1 Def and Sp. Def on entry. Multiscale: Dragon weaknesses become neutral. Flash Fire starts lit; Dragon's Maw +1 Attack.
- Dragon Dance also +1 Speed; Noble Roar lowers Atk and Sp. Atk one stage more.
- The hoard protects its own: a Pokemon holding an Amulet Coin can't be given a status condition. Nothing can be frozen.
- Stealth Rock picks up embers: an extra 1/16 Fire-scaled hit on entry.
- Hail can't form; Sun +2 turns. Grassy Terrain burns away.
- 4 Dragon attacks awaken the den -> Wyrmfire (stage 2): Dragon x2, Fire x1.5, Water and Ice x0.5; Dragon attacks may burn (20%); Dragons bask in the wyrmfire (1/16 HP a turn).
- 3 Water or Ice attacks -> Cave. 3 Fairy attacks tame the dragon -> Fairy Tale.
- Elemental Seed: +1 Attack, +1 Speed and Flash Fire.

**Changes:**
- WATER/ICE-type moves x3 → **Cave**
- FAIRY-type moves x3 → **Fairy Tale**
- DRAGON-type moves x4 → stage 2
- *Stage 2* (`field_dragons_den_wyrmfire`): Awakened: Dragon x2, Fire x1.5, Ice halved. Dragon attacks spit wyrmfire; dragons bask in it.
  - WATER/ICE-type moves x3 → **Cave**
  - FAIRY-type moves x3 → **Fairy Tale**

**Seed (ELEMENTALSEED):** ATTACK +1, SPEED +1; effects: flash_fire.

## Cave (`:CAVE`)

*Telluric field. Backdrop `field_cave`. Nature Power: ROCKTOMB. Natural type: ROCK.*

> The cave walls loom close... every sound echoes.

Rock Pokemon own the walls and every sound echoes; the low ceiling grounds fliers. Quakes crack the ceiling - twice, and it caves in. Gems, magma or dragons can open it into somewhere else.

- Rock x1.5. Damaging sound moves x1.5 (they echo). Rock Climb, Rock Tomb, Drill Run, Hyper Drill, Drum Beating, Dig x1.5.
- The ceiling is low: Flying moves that don't make contact x0.5; Ground moves hit Flying types; Sky Drop fails.
- Sound-based status moves (Sing, Supersonic, Screech, Metal Sound...) x1.3 accuracy. Flash drops accuracy one stage more; Howl also +1 Attack.
- Stealth Rock hits twice as hard (Heavy-Duty Boots protect).
- Underground: Sun, Rain and Hail can't start. Sandstorm lasts 3 turns longer.
- Cave-in: a quake (Earthquake, Magnitude, Bulldoze, Fissure, Land's Wrath, Precipice Blades, Thousand Waves, Headlong Rush) cracks the ceiling. The next quake brings it down: everyone takes 1/8 HP of Rock-type damage (Rock Head, Bulletproof, Overcoat are safe), and the dust settles.
- 2 Power Gems / Diamond Storms -> Crystal Cavern. 2 of Eruption, Lava Plume, Magma Storm, Fire Pledge, Blast Burn -> Volcanic Field. Draco Meteor, or 2 Dragon Pulses -> Dragon's Den.
- Telluric Seed: +1 Defense and scatters Stealth Rock on the opposing side.

**Changes:**
- EARTHQUAKE, MAGNITUDE, BULLDOZE, FISSURE, LANDSWRATH +3 more → stage 2
- POWERGEM, DIAMONDSTORM x2 → **Crystal Cavern**
- ERUPTION, LAVAPLUME, MAGMASTORM, FIREPLEDGE, BLASTBURN x2 → **Volcanic Field**
- DRACOMETEOR → **Dragon's Den**
- DRAGONPULSE, DRAGONENERGY, CLANGINGSCALES x2 → **Dragon's Den**
- *Stage 2* (`field_cave`): The ceiling is cracked: the next quake move brings it down on every Pokemon.
  - EARTHQUAKE, MAGNITUDE, BULLDOZE, FISSURE, LANDSWRATH +3 more → stage 1
  - POWERGEM, DIAMONDSTORM x2 → **Crystal Cavern**
  - ERUPTION, LAVAPLUME, MAGMASTORM, FIREPLEDGE, BLASTBURN x2 → **Volcanic Field**
  - DRACOMETEOR → **Dragon's Den**
  - DRAGONPULSE, DRAGONENERGY, CLANGINGSCALES x2 → **Dragon's Den**

**Combos:**
- GRAVITY + EARTHQUAKE/FISSURE/MAGNITUDE, within a round of each other → **Deep Earth**

**Seed (TELLURICSEED):** DEFENSE +1; effects: stealth_rock.

## Mountain (`:MOUNTAIN`)

*Telluric field. Backdrop `field_mountain`. Nature Power: ROCKSLIDE. Natural type: ROCK.*

> The wind howls across the mountain ridge!

High, rocky and windswept: boulders tumble, fliers ride the ridge winds, throws send foes down the slope and Tailwind lingers. Ice buries it in snow; magma can break through the peak.

- Rock x1.5, Flying x1.2. Wind moves x1.3. Avalanche x1.5; throws (Vital Throw, Circle Throw, Storm Throw) x1.5; Sky Attack, Hyper Voice x1.2. Seismic Toss x1.25.
- Hurricane and the Storm moves x1.2 accuracy; Thunder never misses on the peaks.
- Tailwind lasts 2 turns longer. Wind Rider +1 Attack and Wind Power charged on entry (and when the field appears).
- Sunlight lasts 3 turns longer in the thin air.
- Hail, or 2 big ice moves (Blizzard, Mountain Gale, Sheer Cold, Glaciate) -> Snowy Mountain. 2 of Eruption, Lava Plume, Magma Storm, Fire Pledge -> Volcanic Field.
- Telluric Seed: +1 Speed and a Tailwind for the holder's side.

**Changes:**
- weather Hail → **Snowy Mountain**
- BLIZZARD, MOUNTAINGALE, SHEERCOLD, GLACIATE x2 → **Snowy Mountain**
- ERUPTION, LAVAPLUME, MAGMASTORM, FIREPLEDGE x2 → **Volcanic Field**

**Combos:**
- RAINDANCE + SUNNYDAY by day, within a round of each other → **Rainbow**
- RAINDANCE + HURRICANE/TAILWIND/GUST/TWISTER/AIRCUTTER/WHIRLWIND, within a round of each other → **Stormfront**
- MOONLIGHT + SWIFT/METEORMASH/METEORBEAM/COSMICPOWER/DRACOMETEOR/DOOMDESIRE at night, within a round of each other → **Starlight Arena**

**Seed (TELLURICSEED):** SPEED +1; effects: tailwind.

## Snowy Mountain (`:SNOWY_MOUNTAIN`)

*Telluric field. Backdrop `field_snowy_mountain`. Nature Power: AVALANCHE. Natural type: ICE.*

> A blizzard rages over the snowbound peak!

Ice Pokemon ride the blizzard: snow abilities always work, boulders freeze, snowballs grow as they roll, Ice types shrug off blows. Big fire or sunlight melts it back to bare rock.

- Ice x1.5, Rock and Flying x1.2, wind moves x1.3. Fire x0.75 (the cold dulls it).
- Rock moves come down frozen (also Ice).
- Powder Snow x2; Icy Wind, Avalanche, Ice Ball, Rollout and throws (Vital/Circle/Storm Throw) x1.5; Glaciate, Mountain Gale, Bitter Malice x1.3.
- Ice types take less from physical attacks (x0.67). Blizzard and Thunder never miss.
- Slush Rush, Snow Cloak and Ice Body work without hail. Hail lasts 3 turns longer; Aurora Veil works without hail. Tailwind lasts 2 turns longer.
- On entry: Wind Rider +1 Attack, Wind Power charged. The deep snow soothes grounded Pokemon's burns each turn.
- Sun, or 2 big fire moves (Heat Wave, Lava Plume, Blast Burn, Inferno, Overheat, Blue Flare, Fusion Flare...) -> Mountain. 2 of Eruption or Magma Storm -> Volcanic Field.
- Telluric Seed: +1 Defense and Defense Curl (pair it with Ice Ball or Rollout).

**Changes:**
- ERUPTION, MAGMASTORM x2 → **Volcanic Field**
- weather Sun/HarshSun → **Mountain**
- HEATWAVE, LAVAPLUME, FIREPLEDGE, BLASTBURN, INFERNO +7 more x2 → **Mountain**

**Combos:**
- MOONLIGHT + SWIFT/METEORMASH/METEORBEAM/COSMICPOWER/DRACOMETEOR/DOOMDESIRE at night, within a round of each other → **Starlight Arena**

**Seed (TELLURICSEED):** DEFENSE +1; effects: defense_curl.

## Beach (`:BEACH`)

*Telluric field. Backdrop `field_beach`. Nature Power: MUDDYWATER. Natural type: GROUND.*

> Waves lap at the sandy shore...

Sand and surf: shore-dwellers dig and splash, the calm sea air rewards focus, and the breeze kicks sand into everyone's eyes. A rising tide floods the beach.

- Water x1.2, Ground x1.2. Mud-Slap, Mud Shot, Mud Bomb x2; Muddy Water, Sand Tomb x1.5; Scorching Sands x1.3 (50% burn).
- Tide pools: Crabhammer, Razor Shell, Shell Side Arm, Shell Trap, Brine x1.3. Focus: Aura Sphere, Focus Blast, Zen Headbutt, Stored Power x1.3; Focus Blast x1.1 accuracy.
- Focused minds (Inner Focus, Own Tempo, Pure Power, Steadfast, Sand Veil) ignore every accuracy and evasion stage.
- The sound of the waves: Calm Mind also +1 Sp. Atk, Meditate +1 Attack; Kinesis and Sand Attack drop accuracy one stage more (Sand Attack never misses).
- Sand Rush, Sand Force and Sand Veil work in the beach sand. Water Compaction +1 Def and Sp. Def on entry.
- Sea breeze: wind moves (and Fire Spin, Whirlpool, Leaf Tornado) kick up sand - every other Pokemon loses 1 accuracy.
- Shore Up heals 1/6 HP more. Water Absorb and Dry Skin soak up the spray (1/16); Hydration cures status each turn.
- Hail can't form. Sun and Sandstorm last 2 turns longer.
- Heavy rain, or 3 big surf moves (Surf, Muddy Water, Water Spout, Origin Pulse, Water Pledge, Wave Crash) -> Water Surface (the tide comes in).
- Telluric Seed: +1 Defense and Aqua Ring.

**Changes:**
- weather HeavyRain → **Water Surface**
- SURF, MUDDYWATER, WATERSPOUT, ORIGINPULSE, WATERPLEDGE +1 more x3 → **Water Surface**

**Combos:**
- RAINDANCE + SUNNYDAY by day, within a round of each other → **Rainbow**
- RAINDANCE + HURRICANE/TAILWIND/GUST/TWISTER/AIRCUTTER/WHIRLWIND, within a round of each other → **Stormfront**
- MOONLIGHT + SWIFT/METEORMASH/METEORBEAM/COSMICPOWER/DRACOMETEOR/DOOMDESIRE at night, within a round of each other → **Starlight Arena**

**Seed (TELLURICSEED):** DEFENSE +1; effects: aqua_ring.

## Rainbow (`:RAINBOW`)

*Magical field. Backdrop `field_rainbow`. Nature Power: AURORABEAM. Natural type: FAIRY.*

> A brilliant rainbow arcs over the battlefield!

Prismatic light everywhere: added effects are twice as likely, colourful moves blaze, Normal moves surge and darkness falters.

- Every move's own added effect is twice as likely (stacks with Serene Grace).
- Normal x1.5. Dark x0.75 (the light washes it out). Marvel Scale is always active.
- Colours x1.5: Aurora Beam, Signal Beam, Dazzling Gleam, Mist Ball, Luster Purge, Sparkling Aria, Silver Wind, Heart Stamp, Sacred Fire, Tri Attack, Mystical Fire, Judgment, Multi-Attack, Weather Ball, Hidden Power, Relic Song and the Pledges. Prismatic Laser, Photon Geyser, Fleur Cannon x1.3.
- Sonic Boom deals 140 HP. Cosmic Power also +1 Sp. Def. Nightmare fails.
- Sleeping Pokemon have sweet dreams (1/16 HP a turn). Cloud Nine Pokemon float on the clouds (a random stat +1 each turn).
- Misty Terrain lasts 3 turns longer; Aurora Veil works without hail.
- Sandstorm, hail or Defog blot out the rainbow -> the field it replaced (or a Meadow).
- Magical Seed: +1 Sp. Atk, and a wish is made for the holder.

**Changes:**
- weather Sandstorm/Hail → returns to the previous field (else Meadow)
- DEFOG → returns to the previous field (else Meadow)

**Seed (MAGICALSEED):** SPECIAL_ATTACK +1; effects: wish.

## Wasteland (`:WASTELAND`)

*Telluric field. Backdrop `field_wasteland`. Nature Power: GUNKSHOT. Natural type: POISON.*

> Poisoned slag and dead trees stretch to a jaundiced horizon...

Bleed-scarred badlands where grime-dwellers thrive: sludge carries strange afflictions, hazards splinter into Imprint shards, acid rain stings, and tough weeds whip through the slag.

- Poison x1.2 (x1.5 in acid rain). Sludge, Octazooka, Mud Bomb x1.5; Gunk Shot, Belch x1.3; Sludge Bomb, Sludge Wave x1.2; Spit Up x2.
- The slag carries something nasty: Sludge, Sludge Bomb, Sludge Wave, Gunk Shot and Octazooka may inflict a random status (20%).
- Weeds of the waste: Vine Whip and Power Whip x1.5. Explosion-type moves x1.3 (trapped fumes). Quakes x0.5 (the slag soaks them up).
- Toxic Boost is always active. Poison Heal draws 1/16 HP more from the waste each turn while poisoned.
- Synthesis, Morning Sun and Moonlight fail under the jaundiced sky.
- Hazards splinter: Stealth Rock adds an Imprint shard of a random type (1/16, scaled by that type); Toxic Spikes also eat into grounded Pokemon (1/16 Poison-scaled). Heavy-Duty Boots protect.
- Sandstorm lasts 3 turns longer.
- Life returns: Grassy Terrain, or 2 Purify (they count even if they fail) -> Meadow.
- Telluric Seed: +1 Attack and +1 Sp. Atk, but the holder is badly poisoned (great on Poison types and Poison Heal).

**Changes:**
- terrain Grassy → **Meadow**
- PURIFY x2 (even if they fail) → **Meadow**

**Seed (TELLURICSEED):** ATTACK +1, SPECIAL_ATTACK +1; status: TOXIC.

## Prism Arena (`:PRISM_ARENA`)

*Magical field. Backdrop `field_prism_arena`. Nature Power: JUDGMENT. Natural type: NORMAL.*

> The Plates blaze in a ring above Crownhaven's arena!

The Festival finale. The Plates answer the trainers: each flares once for each side, and a knockout makes the Plate of the blow ascend.

- Flare: the first damaging move of each type your side lands is x1.3 and lights that Plate for your side. Each Plate flares once for each side.
- Ascend: a knockout makes the Plate of the blow ascend. After that turn the arena takes on that type's gym field, until the next knockout. Each Plate ascends once.
- Chord: the side that lights six Plates rings them, once. Its active Pokémon recover 1/4 HP and lose their lowered stats.
- Against Arceus the Plates turn by its own order, three to a bar, announced a turn ahead. It has no ring of its own.
- Multitype Pokémon take the ascendant Plate's type; Judgment and Nature Power strike with it.
- Super-effective hits on Pokémon of the ascendant type x1.2. Holding the ascendant Plate heals 1/16 HP a turn.
- Tri Attack x1.3, Prismatic Laser x1.2. Borrowed fields never transform the arena.

**Seed (MAGICALSEED):** SPECIAL_ATTACK +1, SPECIAL_DEFENSE +1.

## Wildfire (`:WILDFIRE`)

*Elemental field. Backdrop `field_wildfire`. Nature Power: FLAMETHROWER. Natural type: FIRE.*

> The battlefield is ablaze! Flames leap from tree to tree!

Fire Pokemon draw the blaze into their attacks, winds fan it and every fire attack can spread it around the foes. It burns down to embers unless it's fed.

- Wildfire (stage 1): Fire x1.5; Blaze and Flare Boost always active; Flash Fire starts lit. Ice x0.5; Grass moves x0.5 against grounded targets.
- Damaging wind moves fan the flames (also Fire, x1.2). Smog, Clear Smog x1.5 (also Fire); Smack Down, Thousand Arrows x2 (into the burning undergrowth, also Fire); Flame Charge, Fire Spin x1.5.
- Spreading: a damaging Fire attack may spread the fire around the user's foes (30%: a 3-turn sea of fire on their side).
- Will-O-Wisp never misses; Smokescreen drops accuracy one stage more. Nothing can be frozen.
- Fuel: it burns down to Embers after 4 rounds; each damaging Fire attack feeds it a round (max 5).
- Put out sooner: 2 douses (Surf, Muddy Water, Hydro Pump, Water Spout, Sand Tomb, Water/Mud Sport...), rain or a sandstorm -> Embers. Wind fans it, it never blows it out.
- Embers (stage 2): Fire, Ground, Grass and Ghost x1.2 (coals, ash, pioneer shoots, smoke wraiths); Flare Boost active; wind moves whirl ash (30% accuracy -1); Grass types take root in the fertile ash (1/16 HP a turn); Growth also +1 Sp. Atk.
- Embers: 2 big fire moves or sunlight -> Wildfire again. Rain, Grassy Terrain, or 2 growing moves (Growth, Ingrain, Grass Pledge, Rototiller...) -> Meadow (life returns).
- Elemental Seed: +1 Attack, +1 Sp. Atk and Flash Fire, but the holder is burned.

**Changes:**
- a field condition (see notes) → stage 2
- SURF, MUDDYWATER, HYDROPUMP, WATERSPOUT, WATERPLEDGE +5 more x2 → stage 2
- weather Rain/HeavyRain/Sandstorm → stage 2
- *Stage 2* (`field_wildfire_embers`): Embers: smouldering coals and fertile ash. Fire still flares, ghosts thicken in the smoke and pioneer plants take root. Fire can re-ignite it; rain and growth bring the land back.
  - ERUPTION, LAVAPLUME, HEATWAVE, FIREBLAST, INFERNO +8 more x2 → stage 1
  - weather Sun/HarshSun → stage 1
  - weather Rain/HeavyRain → **Meadow**
  - terrain Grassy → **Meadow**
  - GROWTH, INGRAIN, GRASSPLEDGE, FLORALHEALING, ROTOTILLER +1 more x2 (even if they fail) → **Meadow**

**Seed (ELEMENTALSEED):** ATTACK +1, SPECIAL_ATTACK +1; effects: flash_fire; status: BURN.

## Meadow (`:MEADOW`)

*Telluric field. Backdrop `field_meadow`. Nature Power: ENERGYBALL. Natural type: GRASS.*

> Tall grass ripples in the breeze across the meadow.

Elowen's open countryside: grazers stampede, bugs and birds work the wildflowers, the breeze carries seed and petal, and the tall grass hides whoever lives in it. Fire races through it; tending makes it bloom.

- Grass x1.2 and Bug x1.2. Grass Pelt and Leaf Guard are always active (the tall grass).
- Grounded Grass and Bug Pokemon melt into the tall grass (x1.1 evasion).
- The breeze carries them: Fairy Wind, Silver Wind, Magical Leaf, Razor Leaf, Leafage, Pollen Puff x1.5; wind moves x1.2. Cut x2 (and blades send grass clippings flying: Cut, Slash, Air Slash, Air Cutter, Fury Cutter, Psycho Cut, X-Scissor also hit as Grass).
- Stampede: Stomp, Take Down, Double-Edge, Body Slam, Headbutt, Horn Attack, Wild Charge, Head Charge, Raging Bull, High Horsepower, Stomping Tantrum x1.2. Foragers: Bug Bite, Pounce, Lunge, Struggle Bug, Pluck x1.3.
- Powder moves x1.25 accuracy; Grass Whistle x1.3. Sweet Scent lowers evasion one stage more.
- On entry: Run Away +1 Speed (it darts into the grass), Sap Sipper +1 Attack. Sap Sipper grazes each turn (1/16 HP).
- Sun lasts 2 turns longer; Grassy Terrain 3 turns longer.
- 2 damaging Fire moves (1 in sunlight) set the dry grass alight -> Wildfire. Grassy Terrain, or 2 tending moves (Growth, Rototiller, Flower Shield, Floral Healing, Aromatherapy, Grass Pledge, Ingrain) -> Flower Garden.
- Telluric Seed: +1 evasion (it vanishes into the tall grass) and Ingrain.

**Changes:**
- FIRE-type moves x2 → **Wildfire**
- FIRE-type moves, in Sun/HarshSun → **Wildfire**
- terrain Grassy → **Flower Garden**
- GROWTH, ROTOTILLER, FLOWERSHIELD, FLORALHEALING, AROMATHERAPY +2 more x2 (even if they fail) → **Flower Garden**

**Combos:**
- RAINDANCE + SUNNYDAY by day, within a round of each other → **Rainbow**
- RAINDANCE + HURRICANE/TAILWIND/GUST/TWISTER/AIRCUTTER/WHIRLWIND, within a round of each other → **Stormfront**
- MOONLIGHT + SWIFT/METEORMASH/METEORBEAM/COSMICPOWER/DRACOMETEOR/DOOMDESIRE at night, within a round of each other → **Starlight Arena**

**Seed (TELLURICSEED):** EVASION +1; effects: ingrain.

## Glass Dunes (`:GLASS_DUNES`)

*Telluric field. Backdrop `field_glass_dunes`. Nature Power: POWERGEM. Natural type: ROCK.*

> The dunes have fused into glass! Steam rises from every hollow!

The glass the white fire made of the Bone Sands. Hot Glass holds the fire's heat for a long time: it feeds fire, flashes water to steam and bends light. Left alone it cools into Mirror Glass, where beams ricochet and reflections strike back. Both are brittle: quakes, heavy blows and loud sound crack them.

- Hot Glass (stage 1): Fire x1.2 (the white fire's heat stays in the glass). Ice x0.8. Nothing can be frozen. Fire types draw warmth from the glass (1/16 HP a turn); Turboblaze users' Fire moves x1.2 more; Steam Engine +1 Speed on entry.
- Hot Glass: water flashes to steam on it - damaging Water moves may burn a grounded target (20%); Scald and Steam Eruption x1.3 and burn more often.
- Hot Glass: light bends through the heat - Aurora Beam, Charge Beam, Dazzling Gleam, Flash Cannon, Luster Purge, Photon Geyser, Power Gem, Prismatic Laser, Signal Beam, Solar Beam x1.3. No hail can form; Sun lasts 2 turns longer.
- Cooling: after 4 rounds without a damaging Fire move the glass cools into Mirror Glass (sunlight keeps it hot; rain cools it twice as fast). A damaging Fire move reheats Mirror Glass.
- Mirror Glass (stage 2): the steam clears and every dune is a mirror. Beams and light (the moves above plus Psybeam, Ice Beam, Hyper Beam, Moongeist Beam, Meteor Beam and Lumina Crash) ricochet: x1.5, and they never miss.
- Mirror Glass: Double Team and Minimize raise evasion one stage more (the mirror images multiply); Flash, Kinesis, Sand Attack and Smokescreen drop accuracy one stage more (the glare). Counter, Mirror Coat, Metal Burst and Comeuppance strike back x1.5.
- Mirror Glass: Reflect, Light Screen and Aurora Veil last 3 turns longer, and Aurora Veil works without hail. Mirror Armor +1 Def, Prism Armor +1 Sp. Def on entry. Hail can fall on the cool glass.
- Both: Mirror Shot x1.5 and always lowers accuracy. Glass doesn't conduct: Electric moves x0.8 against grounded targets, and Electric Terrain can't form. No sand left: Dig fails, Sand Tomb whips up glass grit (Rock type, x1.2), no sandstorm, nothing takes root.
- Cracking: quakes and heavy blows (Earthquake, Bulldoze, Heavy Slam, High Horsepower, Rock Smash x2, Explosion...), damaging sound moves (the Choir tunes glass by singing to it; a loud enough voice breaks it) and, on Hot Glass, big Ice moves (thermal shock). Shards hit the user's grounded foes (1/16, Rock-scaled) and stay on the ground on their side.
- Broken glass: a grounded Pokemon switching in on that side takes 1/16 (Rock-scaled; Heavy-Duty Boots protect). Rapid Spin, Mortal Spin, Defog and Tidy Up sweep it away. It's gone when the glass breaks or floods.
- 3 cracks break the glass apart: back to the Desert. Each damaging Fire move anneals one crack; cooling doesn't mend them.
- The sea returns: heavy rain, 2 Origin Pulses or 3 floods (Surf, Hydro Pump, Water Spout, Muddy Water...) -> Water Surface (the sea over the dunes).
- Beam clash: in 2 rounds where opposing sides both land a great Water beam (Origin Pulse, Water Spout, Hydro Cannon, Hydro Pump, Steam Eruption) and a great Fire beam (Blue Flare, Fusion Flare, Blast Burn, Eruption, V-create, Overheat), the Imprints tear open -> the Bleed.
- Telluric Seed: +2 Defense (a glass carapace), but -1 Sp. Def (light passes straight through).

**Changes:**
- weather HeavyRain → **Water Surface**
- ORIGINPULSE x2 → **Water Surface**
- SURF, MUDDYWATER, HYDROPUMP, WATERSPOUT, WAVECRASH +2 more x3 (even if they fail) → **Water Surface**
- cracks: quakes, heavy blows, damaging sound moves (and big Ice moves on Hot Glass) x3 → **Desert** (under a sea-storm: **Water Surface**)
- beam clash x2 → **The Bleed**
- 4 rounds without a damaging Fire move (sun holds the heat, rain cools it twice as fast) → stage 2 (Mirror Glass)
- damaging FIRE-type moves anneal one crack
- *Stage 2* (`field_glass_dunes_mirror`): Mirror Glass: the glass has cooled and the steam is gone. Beams ricochet, mirror images multiply, glare blinds and reflections strike back harder. Fire reheats it.
  - weather HeavyRain → **Water Surface**
  - ORIGINPULSE x2 → **Water Surface**
  - SURF, MUDDYWATER, HYDROPUMP, WATERSPOUT, WAVECRASH +2 more x3 (even if they fail) → **Water Surface**
  - cracks: quakes, heavy blows, damaging sound moves (and big Ice moves on Hot Glass) x3 → **Desert** (under a sea-storm: **Water Surface**)
  - beam clash x2 → **The Bleed**
  - a damaging FIRE-type move → stage 1 (Hot Glass), and anneals one crack

**Seed (TELLURICSEED):** DEFENSE +2, SPECIAL_DEFENSE -1.

## Starlight Arena (`:STARLIGHT`)

*Magical field. Backdrop `field_starlight`. Nature Power: MOONBLAST. Natural type: DARK.*

> Starlight fills the battlefield.

A summit above the weather on a clear night. Stargazers and creatures of the night draw on the sky, light and moonlight carry further, and the moves that pull on the stars themselves hit hardest. Any weather clouds it over.

- It needs a clear sky: while any weather is up the stars are hidden and none of the damage boosts below apply.
- Psychic x1.5, Dark x1.5, Fairy x1.3. A move named below takes its own boost instead of its type's.
- Stars and space x2: Swift, Comet Punch, Meteor Mash, Meteor Beam, Meteor Assault, Draco Meteor, Spacial Rend, Hyperspace Hole, Hyperspace Fury, Moongeist Beam, Sunsteel Strike, Tachyon Cutter, Tera Starstorm, Black Hole Eclipse. Doom Desire x2 (a star falls).
- Light x1.5: Aurora Beam, Dazzling Gleam, Flash Cannon, Luster Purge, Lumina Crash, Mirror Shot, Photon Geyser, Prismatic Laser, Signal Beam, Techno Blast, Solar Beam. Moonlight x1.5: Moonblast, Night Daze, Night Slash, Blood Moon.
- Solar Beam and Solar Blade gather starlight in place of sunlight: they are also Fairy type.
- Wish heals 3/4 HP. Moonlight heals 3/4 HP under a clear sky. Lunar Blessing heals 1/2 HP. Healing Wish and Lunar Dance also give the Pokemon that comes in +1 Attack and +1 Sp. Atk.
- Cosmic Power raises both defenses two stages. Flash drops accuracy one stage more. Under a clear sky Geomancy needs no charge turn.
- Trick Room, Magic Room and Wonder Room last 3 turns longer. Aurora Veil works without hail.
- Marvel Scale is always active. Illuminate +1 Sp. Atk on entry. Victory Star: all its attacks x1.5 under a clear sky. Shadow Shield takes 25% less from super-effective hits.
- Black Hole Eclipse or Dark Void swallows the light -> New Moon.
- Magical Seed: +1 Sp. Atk and a Wish.

**Changes:**
- BLACKHOLEECLIPSE → **New Moon**
- DARKVOID (even if they fail) → **New Moon**

**Combos:**
- HYPNOSIS/SLEEPPOWDER/SPORE/SING/GRASSWHISTLE/LOVELYKISS/DARKVOID/YAWN then DREAMEATER/NIGHTMARE, within a round of each other → **Mindscape**

**Seed (MAGICALSEED):** SPECIAL_ATTACK +1; effects: wish.

## Chess Board (`:CHESS_BOARD`)

*Synthetic field. Backdrop `field_chess_board`. Nature Power: ANCIENTPOWER. Natural type: PSYCHIC.*

> The court floor is a board, and every piece is on its square.

The floor of the Accord Palace. Every Pokemon takes a piece by its place in the party and what it is best at, and plays as that piece for the whole battle.

- Pieces are set when the battle starts and kept: the last Pokemon in a party is its Queen, the first sent out its Pawn; of the rest, a Supreme Overlord, else the holder of a King's Rock, else the one with the least HP is the King; the others are Rooks (best stat Defense or Sp. Def), Bishops (Attack or Sp. Atk) or Knights (Speed).
- Queen: +1 Defense and +1 Sp. Def on entry, and its attacks x1.5. Pawn: at full HP it survives any one hit with 1 HP, once a battle. King: its attacks have +1 priority.
- Rook: +1 Defense and +1 Sp. Def on entry. Bishop: +1 Attack and +1 Sp. Atk on entry. Knight: x3 against a Queen, and x1.25 with a move that strikes both foes at once.
- Chess moves (Ancient Power, Psychic, Secret Power, Strength, Barrage) x1.5 and also Rock type. They are x2 again into Oblivious, Klutz, Unaware, Simple or a confused target, and halved into Adaptability, Anticipation, Synchronize or Telepathy.
- Gambits x1.5: Fake Out, Feint, Feint Attack, First Impression, Shadow Sneak, Smart Strike, Sucker Punch, Kowtow Cleave, Thunderclap, Upper Hand.
- Queenly Majesty: attacks x1.5 (not on top of the Queen's). Calm Mind and Nasty Plot raise Sp. Atk one stage more (Calm Mind Sp. Def too). Trick Room lasts 3 turns longer.
- King's Shield and Obstruct also block status moves, and a contact move into King's Shield loses a stage of Sp. Atk as well.
- Castling: the first Ally Switch on each side gives the user +1 Defense and +1 Sp. Def and its partner +1 Attack and +1 Sp. Atk.
- Stomping Tantrum or Tectonic Rage, twice: the board is upended -> Grand Stage.
- Synthetic Seed: +1 Sp. Atk and a Magic Coat for the turn.

**Changes:**
- STOMPINGTANTRUM, TECTONICRAGE x2 → **Grand Stage**

**Seed (SYNTHETICSEED):** SPECIAL_ATTACK +1; special effect.

## Deep Earth (`:DEEP_EARTH`)

*Telluric field. Backdrop `field_deep_earth`. Nature Power: GRAVITY. Natural type: GROUND.*

> The deep pulls at everything. Even the air is heavy down here.

The bottom of the world. Gravity never lets up, every Pokemon weighs twice what it does above, and slow heavy blows fall with all of that behind them. Quick moves carry no weight.

- Gravity is always on: nothing flies or floats, Ground moves reach everything, moves are easier to land, and the moves Gravity forbids (Fly, Bounce, High Jump Kick, Magnet Rise...) can't be used.
- Every Pokemon's weight is doubled (Low Kick, Grass Knot, Heavy Slam, Heat Crash, Sky Drop).
- Moves with raised priority x0.7. Moves with lowered priority x1.3.
- Ground x1.5 unless the target is a Ground type. Rock x1.3, Psychic x1.3. A move named below takes its own boost instead.
- Crashing down x1.5: Heavy Slam, Heat Crash, Body Slam, Stomp, Dragon Rush, Steamroller, Grav Apple, Fling, Body Press, Icicle Crash, Ancient Power. Trips x1.5: Grass Knot, Low Kick. Throws x1.5: Storm Throw, Circle Throw, Vital Throw, Submission; Seismic Toss deals 1.5x the user's level. Hammers x1.5: Ice Hammer, Hammer Arm, Crabhammer. Thousand Arrows, Thousand Waves x1.5.
- x2: Smack Down, Magnet Bomb, Crush Grip, Land's Wrath, Precipice Blades, Tectonic Rage, Core Enforcer.
- The move Gravity: the deep answers at once and every foe loses half the HP it has left (boss Pokemon hold against it).
- Autotomize raises Speed one stage more. Eerie Impulse lowers Sp. Atk one stage more.
- On entry: Heavy Metal +1 Defense and -1 Speed; Light Metal +1 Speed; a held Magnet +1 Sp. Atk and -1 Speed. A Float Stone's holder is x1.2 as fast.
- Magnet Pull, Contrary, Unaware and Oblivious stay off the floor all the same (pushed off, falling up, or paying it no mind).
- No sun, rain or hail reaches this far down; a sandstorm lasts 3 turns longer.
- Telluric Seed: +1 Defense, and the holder's weight doubles again.

**Seed (TELLURICSEED):** DEFENSE +1; special effect.

## Back Alley (`:BACK_ALLEY`)

*Synthetic field. Backdrop `field_back_alley`. Nature Power: BEATUP. Natural type: DARK.*

> Eyes follow you from every doorway...

The lanes nobody lights. Dirty fighting, knives and stingers and pickpockets rule; nothing mends properly here, and it is no place for fairytales. Enough noise brings the watch, and the fight spills into the open street.

- Healing is cut by a third: every move, item, berry or ability that restores HP restores 2/3 of it (a full restore is not cut).
- Physical Dark moves x1.5. Bug, Poison and Steel x1.3. Fairy x0.5. A move named below takes its own boost instead.
- A knife in the dark x1.5: X-Scissor, Fury Cutter, Night Slash, Sacred Sword, Air Slash, Aerial Ace, Air Cutter, Leaf Blade, Razor Leaf, Slash, Cut, Cross Poison, Psycho Cut, Razor Shell, Solar Blade, Behemoth Blade, Ceaseless Edge, Stone Axe, Aqua Cutter, Dragon Claw, Dire Claw, Shadow Claw, Metal Claw, Crush Claw.
- Watch your back x1.5: Horn Attack, Fury Attack, Poison Sting, Twineedle, Pin Missile, Peck, Drill Peck, Megahorn, Poison Jab, Needle Arm, Pluck, Drill Run, Horn Leech, Fell Stinger, Smart Strike, Branch Poke, False Surrender, Glacial Lance.
- Street moves x1.5: Steamroller, Smog, Beat Up, Pay Day, Infestation, Spectral Thief, Shadow Sneak, Techno Blast, First Impression (also Dark type).
- Thief and Covet x2 when there is something to take (the user holds nothing and the target's item can be taken).
- Smog and Poison Gas never miss, and whoever they leave poisoned is badly poisoned.
- On entry: Pickpocket and Merciless +1 Attack; Magician +1 Sp. Atk; Forewarn and Anticipation +1 Defense and +1 Sp. Def; Rattled +1 Speed. Frisk keeps the first item it finds if it holds none. Hustle is x1.75 strong and x0.67 accurate.
- One stage more: Nasty Plot, Snarl, Smokescreen, Fake Tears, Parting Shot. Trick also gives the user +1 Attack, Switcheroo +1 Sp. Atk. A knockout with Pursuit gives +1 Speed.
- Uproar, Hyper Voice, Echoed Voice or Boomburst brings the watch -> City.
- Synthetic Seed: +1 Attack and +1 accuracy.

**Changes:**
- UPROAR, HYPERVOICE, ECHOEDVOICE, BOOMBURST → **City**

**Seed (SYNTHETICSEED):** ATTACK +1, ACCURACY +1.

## City (`:CITY`)

*Synthetic field. Backdrop `field_city`. Nature Power: SMOG. Natural type: NORMAL.*

> The street is loud with carts, bells and a thousand feet.

The open street. Plain hard knocks, smoke and soot, the things that live in the cracks and the things made of metal. A thief on the run takes the fight down a side passage with it.

- Physical Normal moves x1.5. Bug, Poison and Steel x1.3. A move named below takes its own boost instead.
- Street moves x1.5: Steamroller, Smog, Beat Up, Pay Day, Techno Blast, First Impression (also Normal type).
- Smog and Poison Gas never miss, and whoever they leave poisoned is badly poisoned.
- On entry: Early Bird +1 Attack; Big Pecks +1 Defense; Rattled and Pickup +1 Speed; Frisk lowers every foe's Sp. Def one stage. Hustle is x1.75 strong and x0.67 accurate.
- One stage more: Work Up, Autotomize, Shift Gear (Attack), Smokescreen. Recycle also raises one of the user's stats at random.
- Thief, Covet or Pursuit: the fight follows the thief down a side passage -> Back Alley.
- Synthetic Seed: +1 Attack and +1 accuracy.

**Changes:**
- THIEF, COVET, PURSUIT → **Back Alley**

**Combos:**
- CHARGE/ELECTRICTERRAIN + FLASH/DISCHARGE/PARABOLICCHARGE/RISINGVOLTAGE at night, within a round of each other → **Neon Grid**

**Seed (SYNTHETICSEED):** ATTACK +1, ACCURACY +1.

## Glitch (`:GLITCH`)

*Synthetic field. Backdrop `field_glitch`. Nature Power: METRONOME. Natural type: NORMAL.*

> LATTICE//: reading the room... r3ading... re4d1ng.

A Directorate laboratory where the Lattice is left running on the room itself. It models every battle by the oldest rules there are, so those are the rules: category by type, one Special stat, and a type chart with its old errors in it.

- A damaging move's category follows its type. Physical: Normal, Fighting, Poison, Ground, Flying, Bug, Rock, Ghost, Steel. Special: Fire, Water, Grass, Electric, Ice, Psychic, Dragon, Dark.
- One Special stat: a special attack uses the higher of the attacker's Sp. Atk and Sp. Def, against the higher of the target's Sp. Def and Sp. Atk.
- Fairy moves become ??? type: always neutral, never boosted by the user's own type, and they keep their own category.
- The old chart: Dragon moves are always neutral. Bug is super effective on Poison and Poison on Bug. Ice is neutral on Fire. Ghost moves do nothing to Psychic types.
- Critical hits land one stage more easily when the attacker's base Speed is higher than the target's.
- A recharge move (Hyper Beam, Giga Impact...) needs no recharge when it knocks its target out.
- Psychic x1.2. Blizzard is 90% accurate.
- Explosion, Self-Destruct and Misty Explosion halve the target's Defense.
- Roar and Whirlwind are not found.
- Synthetic Seed: +1 Defense, +1 Sp. Def, and the holder becomes ??? type.

**Seed (SYNTHETICSEED):** DEFENSE +1, SPECIAL_DEFENSE +1; special effect.

## Mirror Arena (`:MIRROR_ARENA`)

*Synthetic field. Backdrop `field_mirror_arena`. Nature Power: MIRRORSHOT. Natural type: STEEL.*

> Every surface shows the battle back, a little wrong.

A hall of reflections where nobody is quite where they seem. Hiding among the images, or seeing through them, opens the other's guard; beams glance off the glass and find the hidden anyway; a charge at a reflection ends in broken glass.

- Critical hits land one stage more easily for each stage of accuracy or evasion the attacker has raised, and for each stage of either the target has lost (up to three).
- Special moves that make no contact and strike one target always hit a target whose evasion is raised: the glass carries them round.
- Reflected beams x2 into a target whose evasion is raised: Bubble Beam, Charge Beam, Fleur Cannon, Hyper Beam, Ice Beam, Origin Pulse, Moongeist Beam, Psybeam, Solar Beam, Tri Attack.
- Light x1.5, and it never misses: Aurora Beam, Dazzling Gleam, Doom Desire, Flash Cannon, Luster Purge, Photon Geyser, Prismatic Laser, Signal Beam, Techno Blast. Mirror Shot x2, never misses, and always lowers accuracy.
- A physical contact move that misses breaks a mirror: the user loses 1/4 of its max HP, and the target it missed loses a stage of raised evasion.
- On entry: Color Change, Illusion, Magic Bounce, Sand Veil, Snow Cloak, Tangled Feet, or a held Bright Powder or Lax Incense: +1 evasion. Keen Eye, Compound Eyes, or a held Wide Lens or Zoom Lens: +1 accuracy and Laser Focus. Illuminate lowers every foe's accuracy one stage.
- Reflect, Light Screen and Aurora Veil last 3 turns longer and give the user +1 evasion. Aurora Veil works without hail.
- Mirror Coat that lands: +1 evasion, +1 Defense, +1 Sp. Def. Mirror Move: +1 accuracy, +1 Attack, +1 Sp. Atk. Double Team raises evasion one stage more; Flash lowers accuracy one stage more.
- Boomburst, Hyper Voice, Bulldoze, Earthquake, Magnitude, Fissure, Explosion, Self-Destruct or Tectonic Rage shatters every mirror: each active Pokemon loses 1/4 of its max HP unless it is protecting itself or has Shell Armor or Battle Armor -> Inverse.
- Synthetic Seed: +1 evasion and a Magic Coat for the turn.

**Changes:**
- BOOMBURST, BULLDOZE, EARTHQUAKE, EXPLOSION, FISSURE +4 more → **Inverse Field**

**Seed (SYNTHETICSEED):** EVASION +1; special effect.

## Eclipse Finalis (`:ECLIPSE_FINALIS`)

*Magical field. Backdrop `field_eclipse_finalis`. Nature Power: SACREDSWORD. Natural type: STEEL.*

> The eclipse seals the sanctum — Eclipse Finalis closes around the battlefield!

A fractured obsidian crucible under a black sun. The eclipse never ends: the sun's heat is real, its light never reaches the ground. Fire and every creature of the dark thrive; light blinds whatever it touches; the moves and abilities that need daylight find none; the air turns cold, the wind dies, the spiders pull down their webs. And every turn the eclipse bears down a little harder on every Pokémon that stands under it, unless it belongs to the dark. Only Mega Evolution, a corona, eyes that can look into it, the old remedy of making a racket, or a turn in which nobody strikes hold it off.

- The black sun: harsh sunlight from the moment the field appears, for good. No other weather can form (Rain Dance, Sandstorm, Hail, Drizzle, Sand Stream, Snow Warning, Primordial Sea, Delta Stream all fail), and Desolate Land's harsher sun gives way back to it. Fire-type moves x1.5, Water-type moves x0.5, Solar Beam and Solar Blade need no charge, Thunder and Hurricane are 50% accurate, as in any sun. Utility Umbrella shields its holder from it.
- The eclipse's toll: at the end of every turn, every Pokémon that is not a Mega loses one stage of its highest stat among Attack, Defense, Sp. Atk and Sp. Def — and again the next turn, for as long as it stays out (switching out resets it, as with any stat change). Mega Evolving gives back everything it took. Clear Body, White Smoke, Full Metal Body, Hyper Cutter, Big Pecks, Mist and a Substitute stop it; Contrary turns it into a raise; Defiant and Competitive answer it every turn.
- Spared the toll: Megas; Dark and Ghost types (creatures of the dark); Pokémon in a corona; Pokémon with Illuminate (a light of their own); Pokémon holding Black Glasses (eclipse glasses).
- The truce: a turn in which neither side uses a damaging move is a truce. The eclipse takes nothing that turn, and every Pokémon on the field heals 1/8 of its HP.
- The old remedy: people banged pots and drums to scare off whatever was eating the sun. A Pokémon that uses a sound move (Hyper Voice, Bug Buzz, Snarl, Boomburst, Roar, Growl, Sing...) gets back one stage the toll took from it.
- Creatures of the dark: Dark-type moves x1.3, Ghost-type moves x1.3. Fire-type moves burn twice as often (Flamethrower 20%, Fire Blast 20%, Lava Plume 60%...). The beast that eats the sun: biting moves (Crunch, Bite, the Fangs, Psychic Fangs, Jaw Lock...) x1.2.
- Light in the dark: light moves never miss (the sun bends light around itself), and a light move that lands lowers the target's accuracy by one stage — Flash, Dazzling Gleam, Flash Cannon, Luster Purge, Mirror Shot, Signal Beam, Aurora Beam, Power Gem, Photon Geyser, Prismatic Laser, Light of Ruin, Lumina Crash, Techno Blast, Doom Desire (Flash by two in all). Tail Glow flashes like a firefly at totality and blinds every foe. Keen Eye, Mind's Eye, Black Glasses and a corona keep the eyes clear.
- Moves of the eclipse: Black Hole Eclipse, Moongeist Beam and Sunsteel Strike x1.5. Phantom Force and Shadow Force strike in a single turn. Will-O-Wisp never misses. Roost restores two thirds of the user's HP (the birds go to roost).
- Moves that need daylight find none: Solar Beam and Solar Blade x0.5 (no charge, little light). Morning Sun, Synthesis and Moonlight restore only a quarter of the user's HP. Growth raises Attack and Sp. Atk by one stage, not two. Sunny Day fails: the sun is already up.
- The eclipse cools the air and stills the wind: a Pokémon can be frozen even in this sun, and Tailwind blows for only two turns. The spiders take their webs down: Sticky Web fails, and webs already laid fall when the field appears.
- Abilities: Flash Fire is lit by the corona when its bearer enters. Rattled raises Speed on entry. Dark Aura powers Dark moves x1.5. Chlorophyll, Leaf Guard and Flower Gift do nothing (the flowers close); Cloud Nine and Air Lock do nothing (nothing hides the eclipse). Fairy Aura powers Fairy moves only x1.1. Solar Power, Protosynthesis, Orichalcum Pulse and Harvest work as in any sun.
- Heat Rock: the holder's Fire-type moves x1.2 (it stores the corona's heat).
- Magical Seed: +1 Sp. Def, and a corona: the holder gets back what the eclipse took, loses no more while it stays in, and cannot be blinded.

**Seed (MAGICALSEED):** SPECIAL_DEFENSE +1; special effect.

## Swamp (`:SWAMP`)

*Telluric field. Backdrop `field_swamp`. Nature Power: MUDDYWATER. Natural type: WATER.*

> The field is swamped!

Mud, reeds and black water. Everything that stands in it sinks a little more every turn; whatever swims, flies or puts down roots does not. The murk feeds mud and water attacks, poison spreads through it, quakes drown in it, and nothing dry enough to explode will.

- The mud: at the end of every turn every grounded Pokémon loses one stage of Speed. Spared: Flying types and anything else airborne, Swift Swim, Quick Feet, Heavy-Duty Boots, and rooted Pokémon (Ingrain, the Telluric Seed). Clear Body, White Smoke, Full Metal Body, Mist and a Substitute stop it; Contrary turns it into a raise.
- The murk: Mud Bomb, Mud Shot, Mud-Slap, Muddy Water, Surf, Sludge Wave, Gunk Shot, Brine, Smack Down, Thousand Arrows x1.5; Smack Down and Thousand Arrows also hit as Water. Poison-type moves x1.5 against grounded targets.
- The ground is soup: Earthquake, Magnitude, Bulldoze x0.25. The damp: Self-Destruct, Explosion, Misty Explosion and Mind Blown fail.
- Sleep Powder never misses. A sleeping Pokémon loses 1/16 of its HP every turn.
- Aqua Ring heals twice as much. Dry Skin heals 1/16 a turn. Water Compaction raises Defense by two every turn on the ground. Gooey and Tangling Hair lower Speed by two. Strength Sap heals 30% more.
- Water Pledge and Grass Pledge together flood a Meadow, a Beach or a Wasteland into a Swamp. 2 Sludge Waves or Acid Sprays poison it -> Corrosive Mire.
- Telluric Seed: +1 Defense, +1 Sp. Def, and Ingrain: the roots hold it up out of the mud.

**Changes:**
- SLUDGEWAVE, ACIDSPRAY x2 (even if they fail) → **Corrosive Mire**

**Seed (TELLURICSEED):** DEFENSE +1, SPECIAL_DEFENSE +1; effects: ingrain.

## The Altar Floor (`:ALTAR_FLOOR`)

*Magical field. Backdrop `field_prism_arena`. Nature Power: TRIATTACK. Natural type: NORMAL.*

> The floor runs cold and blue. The Tide holds the Plates of sea, storm and soil.

Under the Eighteen. When an Arceus falls its Plate lies on the floor, and the first of yours to land a move of that type takes it up: x1.5, and the floor gives that Pokemon something too. Arceus keeps its own type here.

- When an Arceus falls, its Plate lies on the floor.
- The first of your Pokemon to land a move of that Plate's type takes it up: that move does x1.5. Each Plate is taken up once.
- The Tide: taking up a Plate washes the Pokemon clean (its status and its lowered stats) and leaves it an Aqua Ring.
- The Eclipse: the dark closes round it, and the next blow it takes does half.
- The Dawn: it gets a quarter of its HP back.
- Arceus keeps the type of its own Plate, and never takes one up.
- Magical Seed: +1 Sp. Def.

**Changes:**
- *Stage 2* (`field_prism_arena`): The Eclipse: a Plate taken up closes the dark round the Pokemon, and the next blow does half.
- *Stage 3* (`field_prism_arena`): The Dawn: a Plate taken up gives the Pokemon a quarter of its HP.

**Seed (MAGICALSEED):** SPECIAL_DEFENSE +1.

## Every battle has a field

Data: `FIELD_DEFAULTS.yaml`. The engine picks, in order: the event's `setBattleRule("field", …)` → diving
(Underwater) → trainer exceptions → wild encounter type (surfing and fishing → Water Surface unless the map is
already watery; contests → Meadow) → the map's wild field → cave encounters on field-less maps (Cave) → surfing →
the map's field → the battle environment (grass → Meadow, forest → Silkwood, cave → Cave, sand → Beach, snow →
Snowy Mountain, …).

- All 424 maps in `maps.json` have an entry (the 79 built story maps are hand-reviewed; map 990 is the test arena).
  333 have a field; 91 are `NONE`: Poké Centers, Marts, houses, offices and other rooms with no battles.
- **The war theatre:** the Glass Dunes (926) default to DESERT for the climax sequence above; the Steamline (925) is
  the Bleed, and on both maps the Bleed borrows only from the war's fields (`borrow:` in FIELD_DEFAULTS.yaml ->
  `MAP_BORROW_POOLS`).
- Kingdom flavour for maps the world spec left open: Elowen Meadow/Silkwood, Isenmar Beach/Snowy Mountain/Cave,
  Zenith Neon Grid/Mountain/Factory, Nadir New Moon (Lamplight)/Corrosive Mire/Scrapyard, Ashkaar
  Cinderglass/Mountain/Volcanic, Ossaria Desert/Cave, Antumbra Mindscape/Inverse, Crownhaven Grand Stage.
  Borderlands blend their two kingdoms.
- **Night fields:** a map entry may carry `night: <FIELD>`; after dark (`PBDayNight.isNight?`) that field replaces the
  map's own, for trainer and wild battles alike (`MAP_NIGHT_FIELDS`). Four maps use it, all for the Starlight Arena:
  Cloudstair - Summit (726), Stormwatch Spire Roof (746), Sovereign's Ascent Summit (886), the Observers' Mesa (929).
  A storm in the overworld starts the battle with its weather, and that hides the stars by the field's own rule.
- **Exceptions:** the tutorial battle (Kestrel K1 at Ferrow's Landing) has no field; gyms, bosses and set pieces set
  their own field in the event; Safari-style battles (Royal Chase) have no moves and so no field; Festival bracket
  rounds are fought on the Prism Arena (2026-12-09: the Plates answer the trainers, see its section), as the story has them (set per opponent in `FIELD_DEFAULTS.yaml` →
  `exceptions.trainers`; the Temple-Arena's Grand Stage is only the fallback for an opponent not listed there).
