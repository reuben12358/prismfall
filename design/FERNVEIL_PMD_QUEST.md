# Fernveil — "Village Hidden in the Forest" (Pokémon-Only PMD Mini-Quest)

> **Status:** 100% LOCKED Creative & Technical Spec (Reuben, 2026-12-20) — zero open questions remaining! Supersedes human-trainer Fernveil (`design/FERNVEIL_NINJA_ARC.md`) for Maps 530 & 531 while preserving the separate Act IV Froakie (12 badges) & Greninjite (16 badges) milestone rewards.
> **Vibe:** *Pokémon Mystery Dungeon: Explorers of Sky* (Treasure Town + authentic Chunsoft `56×32` procedural floors + true story floor counts with Mid-Dungeon Waypoints) × *Naruto* (Village Hidden in the Leaves & D→S Rank Missions) × *Pokémon Rejuvenation*'s standalone *Kingdom of Goomidra* / *Xenpurgis Rental Squad* loop — **100% Pokémon-only inside Fernveil**, spanning **Act I (post-Gym 2) all the way to Act V Start (post-Gym 16)**.

---

## 1. Core Pillars (All 100% Locked by Reuben)

1. **Fernveil (`Map 530` & `Map 531`) IS the Pokémon-Only "Village Hidden in the Forest":**
   - Reached from **Gossamer Wood (`Map 524`)** via the hidden five leaf-marks after **Gym 2 (Tamsin)**.
   - At the **Veil-Gate** stone on the boundary, your human protagonist and regular Prismfall party wait safely outside. Stepping through transforms you into your **Pokémon Hero** (4-direction Pokémon sprite) with your **Baby Ninja Partner** following right behind you.
   - **Zero human trainers inside Fernveil.** Every villager, shopkeeper, mission master, and boss is a Pokémon (using shipped Gen 1–9 `Graphics/Characters/Followers/` sprites).
2. **Rental Squad → Permanent Keep at Act V Start (ZERO Froakie in Quiz or Partner Picker):**
   - **Main Pokémon (Hero):** Assigned via a classic **8-question PMD Personality Quiz** (12 iconic PMD hero species + optional redo pick — **STRICTLY NO FROAKIE**).
   - **Partner Pokémon:** Chosen directly by the player from **6 iconic (baby) ninja Pokémon — STRICTLY NO FROAKIE**:
     `Nincada`, `Shelmet`, `Zorua`, `Sneasel`, `Seedot`, `Pawniard`.
   - *(Froakie remains completely separate: Act IV 12-badge gift + 16-badge Greninjite at Shedinja's Veil-Gate Shrine!)*
   - Both start as your **Fernveil Rental Squad (Lv 22)**, level up, evolve, learn/relearn moves, and gain EVs at Spinda's Fern Press across Acts I–V.
   - **Completion Payoff (Clear S-Rank at Act V Start):** Both your **Main Pokémon** and **Partner Pokémon** graduate out of Rental status and **permanently join your real Prismfall Party / PC** with all earned levels, evolutions, moves, EVs, 5×31 IVs, and the **"Hidden Forest Shinobi"** Ribbon/Mark!
3. **Act Upper Level Cap Gating:**
   - Rental Main + Partner level cap is **strictly locked to the upper level cap of the Prismfall Act you are currently on** (`plugins/Prismfall Core/001_Config.rb`):
     - **Act I** (Gyms 1–4): **Lv 40**
     - **Act II** (Gyms 5–8): **Lv 55**
     - **Act III** (Gyms 9–12): **Lv 70**
     - **Act IV** (Gyms 13–16): **Lv 85**
     - **Act V Start** (Gyms 17–18): **Lv 90**
4. **Faithful Basic PMD Grid Combat (`Scene_PMDDungeon`) — HP/PP ONLY (No Belly Meter!):**
   - Separate from regular Prismfall battles; **NO Rejuv boon drafting**, **NO Belly/hunger meter** (HP/PP-only per Reuben!).
   - 1 tile = 1 turn; 0-PP `Z` basic attack + 4 real moves auto-mapped to 4 ranges (Melee / 4-Tile Line / Room AoE / Self-Support); compact 8-item PMD bag (with **Sitrus Berry** in place of Apple); 3 classic floor traps; corner minimap.
5. **Authentic *Explorers of Sky* Randomly Generated Floors & Floor Counts:**
   - Uses Chunsoft's real **`56×32` Grid-Cell procedural floor generator** (researched from `pmdsky-debug` / `dungeon-mystery`), alternating Small (`3×2`), Medium (`4×3`), Large (`6×4`), and special layouts (`Outer Ring`, `Crossroads`, `Two Rooms`, rare `Monster House`, rare `Kecleon Carpet`).
   - Authentic *Explorers of Sky* floor lengths scaling from **8F (D-Rank)** → **12F (C-Rank)** → **15F (B-Rank)** → **18F (A-Rank)** → **22F + Twin Climax (S-Rank)**, with **Mid-Dungeon Audino Relay Waypoints** (just like *Brine Cave* & *Temporal Tower* Kangaskhan Rocks!) so deep dungeons feel epic without feeling unfair!
6. **S-Rank Finale = BOTH Bosses (Elder Shiftry Mid-Boss + Forest Guardian Zarude & Shadow-Spirit Mega Greninja Twin Pinnacle Boss!):**
   - Honors both Hidden Forest mythic lore AND the Shinobi Crown finale while keeping Froakie strictly separate from the Rental pool.

---

## 2. Fernveil Village Facilities (100% Pokémon Cast on Maps 530 & 531)

| Facility | Pokémon NPC | Sprite (`Followers/`) | Function & Script Hook |
|---|---|---|---|
| **Elder Fern Shrine** | **Elder Shiftry** *(Village Chief)* | `SHIFTRY` | Main Quest narrative anchor (D→S Rank promotions & story beats) |
| **Cedar Mission Board** | **Chatot** *(Board Master)* | `CHATOT` | Launches **Rank Main Quests** & **Rank-Tiered Repeatable Bounties** (`pf_pmd_board`) |
| **Hollow-Oak Bank** | **Duskull** *(Bank Clerk)* | `DUSKULL` | Protects Poké / Dungeon Gold from dungeon blackouts (`pf_hub_bank`) |
| **Twin Canopy Stall** | **Kecleon Twins** *(Green & Purple)* | `KECLEON` (×2) | Sells PMD Bag supplies (Oran Berries, Sitrus Berries, Reviver Seeds, Max Elixirs, Orbs, Gravelerocks) + Evolution items + main-game items; stock scales with Ninja Rank (`D → S`) |
| **Spinda's Fern Press** | **Spinda** *(Juice Brewer)* | `SPINDA` | Presses 3 berries into an EV Drink: **`+5 EV`** standard to chosen stat, with a **random 20% Rare Drink proc for `+10 EV`** (+ bonus friendship!). Works on Rental Squad inside Fernveil AND unlocks for your main Prismfall team! (`pf_hub_cafe`) |
| **Healing Hollow & Storage** | **Audino** *(Map 531 Lodge)* | `AUDINO` | Full HP/PP heal for Rental Squad + **Kangaskhan-style Dungeon Storage Chest** (safeguards items from blackouts) + PC link |
| **Link & Move Tutor** | **Electivire** *(Map 531 Lodge)* | `ELECTIVIRE` | Relearns forgotten moves (1 Heart Scale) + ninja tutor moves + triggers item/trade evolutions for Rental Squad (Shelmet → Accelgor, Sneasel → Weavile, Seedot → Shiftry) |
| **Academy Drill Ground** | **Ninjask** *(Drill Captain)* | `NINJASK` | Optional 1-room interactive PMD combat practice & grid tips |
| **Veil-Gate Stone** | **Shedinja** *(Gatekeeper, South Exit)* | `SHEDINJA` | Leaves Fernveil back to Gossamer Wood (`Map 524`) as human protagonist; also holds the **separate** Act IV 12-badge Froakie & 16-badge Greninjite Shrine gifts |

---

## 3. Personality Quiz (12 Heroes — ZERO Froakie) & Baby Ninja Partner Picker (6 — ZERO Froakie)

### 3.1 PMD Personality Quiz (8 Questions → 12 Hero Pokémon)
8 shinobi/PMD questions score 6 temperaments (`Brave`, `Calm`, `Clever`, `Swift`, `Kind`, `Bold`) → 12 iconic PMD heroes (Lv 22, **NO Froakie**):
- **Brave:** `RIOLU` / `AXEW`
- **Calm:** `TREECKO` / `ROWLET`
- **Clever:** `VULPIX` / `FENNEKIN`
- **Swift:** `PIKACHU` / `SHINX`
- **Kind:** `EEVEE` / `SKITTY`
- **Bold:** `PHANPY` / `CUBONE`
*(Includes the PMD DX-style safety prompt: accept your quiz result or hand-pick from the 12 heroes without resetting.)*

### 3.2 Baby Ninja Partner Picker (6 Choices — ZERO Froakie)
1. **`NINCADA`** *(→ Ninjask)*
2. **`SHELMET`** *(→ Accelgor via Electivire's Shinobi Link at Lv 32+)*
3. **`ZORUA`** *(→ Zoroark)*
4. **`SNEASEL`** *(→ Weavile via Razor Claw at Kecleon C-Rank+)*
5. **`SEEDOT`** *(→ Nuzleaf → Shiftry via Leaf Stone)*
6. **`PAWNIARD`** *(→ Bisharp)*

---

## 4. Act-Long Progression: 5 Multi-Beat Rank Main Quests + Authentic *Explorers of Sky* Floor Counts + Repeatable Bounties

Floor lengths mirror *Pokémon Mystery Dungeon: Explorers of Sky* (*Waterfall Cave* 8F → *Apple Woods* 12F → *Brine Cave* 9F+5F → *Hidden Land* 18F → *Temporal Tower + Spire* 13F+10F = 24F!), complete with **Mid-Dungeon Audino Relay Waypoints** (full HP/PP heal + save/storage access halfway through B/A/S-Rank expeditions!):

| Rank | Story Unlock | Rental Cap | Main Quest Multi-Beat Arc | Authentic Floor Count & Bosses | Repeatable Bounties Unlocked |
|---|---|---|---|---|---|
| **D-Rank** | **Act I** (`badges >= 2`, post-Tamsin) | **Lv 40** *(Act I Upper)* | **"The Bell Test & Stolen Ledger"**<br>1. Veil-Gate Quiz + Baby Ninja Partner<br>2. Ninjask's **Bamboo Bell Grounds (3F)** tutorial spar<br>3. Investigate stolen ledger tracks around Fernveil<br>4. **Bramble Hollow** expedition & boss | **Bramble Hollow: `8F` + Boss**<br>*(Layout mix: Small `3×2` & Medium `4×3`)*<br>Boss: **Rogue Linoone + Zigzagoon Pair** (Lv 28–30) | **D-Rank Bounties (`5F–8F`, foes Lv 24–36):**<br>Rescue / Outlaw / Berry Gather<br>**Pays:** Heart Scale ×1, Color Shards ×2, Berries, Exp. Candy S, XP up to Lv 40 |
| **C-Rank** | **Act II** (`badges >= 4`, Act II Start) | **Lv 55** *(Act II Upper)* | **"Lanterns of the Mist-Marsh"**<br>1. Protective mist-lanterns die across Fernveil<br>2. **Mist-Fen Trail (`6F`)** rescue of Purple Kecleon *(Mid-Boss: Toxicroak Ambush, Lv 44)*<br>3. Spinda brews Mist-Clear Dew<br>4. **Sunken Cedar Marsh** deep run & boss | **Sunken Cedar Marsh: `12F` + Boss**<br>*(Small / Medium / Large `6×4` + marsh water puddles)*<br>Boss: **Shrouded Honchkrow + 2 Murkrow** (Lv 48–50) | **C-Rank Bounties (`8F–12F`, foes Lv 42–52):**<br>Deep Rescue / 2★ Outlaw / Marsh Berry Raid<br>**Pays:** Heart Scale ×2, Color Shards ×4, Orbs, Evo Items at Kecleon, XP up to Lv 55 |
| **B-Rank** | **Act III** (`badges >= 8`, Act III Start) | **Lv 70** *(Act III Upper)* | **"The Scroll of Six Shadows"**<br>1. Rogue "Six-Fang" Pokémon steal the **Scroll of Dew**<br>2. **Frost-Root Tunnel (`8F`)** *(Mid-Boss: Zoroark Illusion Trial & Duel, Lv 60)*<br>3. Climb **Moonlit Bamboo Peak** across an **Audino Relay Waypoint** at 9F<br>4. Cliffside Torii Showdown | **Moonlit Bamboo Peak: `9F` + Waypoint + `6F` + Boss (`15F` total)**<br>*(Medium / Large + Outer Ring & Crossroads floors + rare Monster House!)*<br>Boss: **Leaf-Breaker Weavile + Accelgor Duo** (Lv 64–66) | **B-Rank Bounties (`10F–14F`, foes Lv 56–67):**<br>3★ Outlaw / Frozen Rescue / Kecleon Escort-Lite<br>**Pays:** Heart Scale ×3, Color Shards ×6, PP Up, Rare Berries, Exp. Candy M, XP up to Lv 70 |
| **A-Rank** | **Act IV** (`badges >= 12`, Act IV Start) | **Lv 85** *(Act IV Upper)* | **"Siege of the Whispering Canopy"**<br>1. Corrupted Prism-Shard poisons Fernveil's **Heart-Root**<br>2. **Canopy Defense (`5F`)** beside Ninjask & Elder Shiftry<br>3. Descend **Crystal Root Abyss** (`10F` + **Audino Waypoint** + `8F` Deep Abyss, Mid-Boss: Corrupted Golisopod Lv 76)<br>4. Purify the Heart-Root Chamber | **Crystal Root Abyss: `10F` + Waypoint + `8F` + Boss (`18F` total)**<br>*(Medium / Large + Crossroads / Two-Rooms + Poison & Warp traps + Kecleon Carpet!)*<br>Boss: **Corrupted Scolipede + Drapion** (Lv 80–82, 2-Phase Rage!) | **A-Rank Bounties (`12F–16F`, foes Lv 72–82):**<br>4★ Apex Outlaw / Abyss Rescue / Prism Dust Salvage<br>**Pays:** Heart Scale ×4, Color Shards ×8, Max Elixir, Ability Capsule, Exp. Candy L, XP up to Lv 85 |
| **S-Rank** | **Act V Start** (`badges >= 16`, post-Nyx) | **Lv 90** *(Act V Upper)* | **"Trial of the Leaf Crown"**<br>1. Elder Shiftry opens the once-a-generation **Sanctum of a Thousand Leaves**<br>2. Village send-off care package from Spinda, Kecleon Twins, Chatot, Duskull & Audino<br>3. **Outer Sanctum (`12F`)** → **Mid-Boss: Elder Shiftry (Lv 86)** + **Audino Relay Waypoint**<br>4. **Inner Sanctum (`10F`)** → **Twin S-Rank Climax Boss!**<br>5. Graduation Ceremony → **Permanent Keep!** | **Sanctum of a Thousand Leaves: `12F` + Elder Shiftry Mid-Boss & Waypoint + `10F` + Twin Pinnacle Boss (`22F + 2 Bosses`)**<br>*(All EoS layout types incl. rare One-Room Monster House & Golden Item Room!)*<br>**Final Boss (BOTH!):** **Forest Guardian Zarude + Shadow-Spirit Mega Greninja** (Lv 88–90) | **S-Rank Bounties (`15F–20F`, foes Lv 84–90) + Optional `30F` Endless Leaf Spire:**<br>Master Outlaws / Deep Sanctum Rescues<br>**Pays:** Heart Scale ×5, Color Shards ×10, Bottle Caps, Mints, Ability Patch!<br>**+ PERMANENT KEEP:** Main + Partner join your real Prismfall team! |

---

## 5. Authentic *Explorers of Sky* Randomly Generated Floor Algorithm (`004_PMD_DungeonGen.rb`)

Researched directly from Chunsoft's *Pokémon Mystery Dungeon: Explorers of Sky* (`pmdsky-debug` / `EpicYoshiMaster/dungeon-mystery` `GenerateStandardFloor`):

### 5.1 Canvas & Grid Architecture
- **Floor Dimensions:** **`56 × 32` tiles** (1-tile indestructible outer border + 1-tile soft border so rooms never break the map edge).
- **Per-Floor Layout Variety:** Every floor rolls a layout template weighted by dungeon & floor index (so consecutive floors feel genuinely distinct — just like `Temporal Tower` alternates Small/Medium/Large!):
  1. **`LAYOUT_SMALL` (`3×2` grid cells, 2–6 rooms):** Compact, quick traversal.
  2. **`LAYOUT_MEDIUM` (`4×3` grid cells, 3–8 rooms):** Classic balanced PMD floor.
  3. **`LAYOUT_LARGE` (`6×4` grid cells, 4–14 rooms):** Sprawling deep-rank expedition floor.
  4. **`LAYOUT_OUTER_RING`:** Ring of perimeter rooms circling a solid or watered center.
  5. **`LAYOUT_CROSSROADS`:** Four corner rooms funneling into a central crossroads hub.
  6. **`LAYOUT_TWO_ROOMS`:** Two large opposing chambers linked by 2–3 parallel corridors.
  7. **`LAYOUT_ONE_ROOM_MONSTER_HOUSE` (Rare, B-Rank+):** Single grand hall filled with treasure & an ambush!

### 5.2 Exact 8-Step Chunsoft Floor Pipeline (Per Floor Seed)
1. **Wall Fill & Grid Partition:** Fill all `56×32` tiles with Wall; partition interior (`x=2..53, y=2..29`) into `G_x × G_y` rectangular grid cells.
2. **Assign Rooms vs. 1×1 Hallway Anchors:** Select `room_density` cells to become full rectangular **Rooms** (random size `4..cell_w-2` × `4..cell_h-2`, randomly positioned inside their cell). Remaining selected cells become **1×1 Hallway Anchor** junctions (giving hallways authentic PMD bends instead of robotic straight lines!).
3. **Optional Room Merging:** Adjacent rooms have a ~15% chance to merge horizontally or vertically into wide or L-shaped chambers.
4. **Random-Walk Spanning Tree (`AssignGridCellConnections`):** Starting from a random cell, perform a random walk connecting adjacent grid cells until every active room/anchor belongs to one connected graph — **100% mathematically guaranteed that Player can ALWAYS reach the Stairs**.
5. **Extra Loop Hallways & Dead-End Trimming:** Add `hallway_density` random extra edges between adjacent cells (creating tactical escape loops and flanking corridors), then prune unwanted 1×1 dead-end anchors (`dead_end_chance`).
6. **Carve Dog-Leg Corridors:** For every connected cell pair, pick a random exit point on each room wall and carve a 1-tile orthogonal dog-leg hallway turning at a random midpoint between the two cells.
7. **Secondary Terrain & Special Rooms:**
   - Carve optional cosmetic/tactical water puddles (`water_density`, e.g., Marsh & Abyss themes) without ever blocking room exits or corridors.
   - Roll rare **Monster House** (`5–10%` on B-Rank+ floors: triggers when stepping into the room with extra loot & enemies) and rare **Kecleon Dungeon Carpet** (`5–8%`: a traveling Kecleon selling rare Orbs/Reviver Seeds mid-run!).
8. **Entity Placement:**
   - Spawn **Player + Partner** inside a random starting room.
   - Place **Stairs** in a *different* room weighted toward maximum BFS distance from Player.
   - Spawn `3–6` wild enemies (scaled to floor & Rank, never inside Player's starting room on turn 0), `3–6` floor items, and `3–5` hidden traps (`Poison`, `Sticky`, `Warp`).
   - **Authentic *Explorers of Sky* 47-State Quarter-Tile Autotiler & Cohesive Tilesets (5.3):**
    - Every `32×32` wall and water tile renders as **4 `16×16` quarter-tiles (`TL, TR, BL, BR`)** selected from 8-neighbor bitmasks (`OUTER_CORNER`, `H_EDGE`, `V_EDGE`, `INNER_CORNER`, `INTERIOR_FILL`), producing **smoothly rounded outer corners**, **filleted concave hallway joins**, **tall 2.5D south-facing vertical cliff/bark/crystal/temple front faces**, and **soft ground ambient occlusion** onto floor tiles below.
    - **Zero Clashing Floor Cuts & Zero Repeating Canopy Blocks:** Rooms and corridors share **ONE cohesive floor palette** per dungeon theme (`Bramble Hollow` woodland moss, `Cedar Marsh` misty mire, `Bamboo Peak` alpine stone, `Crystal Abyss` gem cavern, `Leaf Sanctum` moss-draped temple flagstone) with 4 subtle organic tile variants, `>= 2`-tile solid wall thickness between rooms, and perpendicular dog-leg corridors + dead-end trimming.
    - Dedicated crisp pixel-art autotile sheets (`graphics/PMD/tileset_<theme>.png`) + real 8-direction `PMDCollab/SpriteCollab` sprites (`Walk-Anim.png`) & `40×40` portraits.

---

## 6. Faithful Basic PMD Combat Rules (`Scene_PMDDungeon` — HP/PP Only!)

- **No Belly / Hunger Meter:** Pure **HP + PP** management (keeps long 12F–22F dungeons exciting and snappy without tedious hunger-micromanagement!).
- **Turn Rhythm:** 1 tile move / 1 action = 1 enemy turn. Hold `Shift`/`L` to pivot in place without spending a turn; hold `Ctrl`/`R` + arrows for diagonal steps.
- **Attacks & 4 Move Ranges:**
  - `Z` = free 0-PP **Basic Attack** (light typeless hit on front tile).
  - `X` (or `1`–`4` hotkeys) = your Pokémon's **4 real moves**, auto-classified into 4 ranges:
    1. **Melee** (front tile, contact moves)
    2. **4-Tile Line Shot** (beams, shurikens, Shadow Sneak, Ice Shard, Water Pulse, Flamethrower)
    3. **Room-Wide AoE** (Earthquake, Surf, Heat Wave, Discharge, Night Daze, Blizzard)
    4. **Self / Ally Support** (Swords Dance, Agility, Recover, Protect, Helping Hand)
- **Compact 8-Item PMD Bag (16-Slot Dungeon Toolbox):**
  1. `Oran Berry` (+100 HP)
  2. **`Sitrus Berry`** (Full HP restore — replaces Apple since HP/PP-only!)
  3. `Max Elixir` (Restores all PP across all 4 moves)
  4. `Reviver Seed` (Auto-revives fallen Leader or Partner at full HP/PP!)
  5. `Escape Orb` (Warps safely back to Fernveil keeping all gained XP, Poké, & items)
  6. `Slumber Orb` (Puts all enemies in the room to Sleep for 4 turns)
  7. `Warp Orb` (Teleports all enemies in the room to random other rooms)
  8. `Gravelerock` (6-tile straight throw for fixed `25 + 5*Rank` damage)
- **3 Classic Floor Traps:** `Poison Trap`, `Sticky Trap` (gums 1 random bag item until leaving dungeon), `Warp Trap`.
- **Blackout Rule:** Fainting with no Reviver Seed wakes you at Audino's Hollow losing **50% of unbanked Poké** and **unbanked Dungeon Toolbox items** (money at Duskull Bank & items in Audino's Storage Chest are 100% safe!).

---

## 7. Story & Lore Bible — *"The Veil of Borrowed Names"* (1-Shot PMD Fangame Inspiration)

Crafted directly from the narrative DNA of the most acclaimed 1-shot PMD ROM hacks & SkyTemple Hack Jam favorites — ***Synodic*** (longing across two separated worlds), ***The Bright Future*** (an ancient vow whose hidden cost has quietly shaped village traditions), ***Waves of Nostalgia*** (a deeply endearing, lived-in hometown cast worth fighting for), ***Special Episode 0: In a Dark Past*** (origin tragedy & morally grey antagonists), and ***Concealed Turncoat*** (splintered brotherhood & hidden loyalties):

### 7.1 The Founding Pact (Why Fernveil Is Pokémon-Only)
Decades ago, as Velmora's highways and Prism-vein quarries crept closer to Gossamer Wood, two young shinobi Pokémon — a **Nuzleaf (now Elder Shiftry)** and his sworn brother, a **Shadow-Spirit Greninja** — struck a pact with **Forest Guardian Zarude** to weave the **Veil of Leaves** around Fernveil's ancient **Heart-Root**: a hidden forest sanctuary where Pokémon could live beyond human wars.

The Veil demanded one brutal price — **The Law of the Unseen**:
- No human may cross the Veil in flesh, and no Fernveil Pokémon may cross out into Velmora — or the Veil frays and both worlds forget the other ever existed.
- Years later, Elder Shiftry's sworn brother argued that sealing themselves away forever was slowly turning sanctuary into a cage. He wrote the **Scroll of Dew** to transform the Veil from a *wall* into a *doorway*, tried to open the Sanctum alone, and was bound into the Sanctum's shadow-echo when the Veil cracked — leaving Elder Shiftry carrying the secret alone.

### 7.2 Your Baby Ninja Partner's Personal Arc (*Synodic* + *Waves of Nostalgia* Heart)
Your chosen Baby Ninja Partner (`Nincada` / `Shelmet` / `Zorua` / `Sneasel` / `Seedot` / `Pawniard`) isn't a generic helper — they are Fernveil's earnest, slightly clumsy **lantern-runner** who secretly collects tiny human trinkets that wash down the stream from Velmora (a cracked brass compass, a smooth glass marble, a torn road-map corner) and quietly dreams of seeing the wide sky beyond the canopy. When YOU step out of the Veil-Gate as a mysterious Pokémon with no clan-mark (*Personality Quiz*), your Partner immediately recognizes that you carry the scent of the outside sky — and swears to earn the **Leaf Crown** beside you.

### 7.3 The Five Story Acts (Zero Filler — Every Rank Deepens the Mystery)
1. **D-Rank (Act I) — *"The Lantern-Runner's Vow"*:**
   - Warm, cozy, funny *Wigglytuff's Guild* / *Waves of Nostalgia* opening: Ninjask's chaotic Bell Test, Spinda spilling berry foam, Chatot flapping over the stolen Mission Ledger.
   - **Quiet Twist (`Bramble Hollow 8F`):** Rogue Linoone & Zigzagoon aren't common thieves — they stole the border ledger because their den outside the Veil was logged by Velmora crews, and Elder Shiftry had to turn them away to keep the Veil sealed. First crack in the paradise.
2. **C-Rank (Act II) — *"Where the Mist Stops"*:**
   - The village's perimeter mist-lanterns die out; Purple Kecleon vanishes in **Mist-Fen Trail (`6F`)**.
   - **Reveal (`Sunken Cedar Marsh 12F`):** Shrouded Honchkrow exposes that the Veil isn't breaking from outside — **something deep under Fernveil is draining the Heart-Root**, and lanterns die wherever memories of the outside world leak in. Your Partner hides their cracked compass, terrified *their* curiosity is hurting home.
3. **B-Rank (Act III) — *"The Exiled Seventh"*:**
   - *Concealed Turncoat* / *In a Dark Past* tension: the exiled **"Six-Fang"** (former students **Weavile**, **Accelgor**, and **Zoroark**) steal the **Scroll of Dew** from Elder Shiftry's shrine.
   - **Memory Illusion (`Frost-Root Tunnel 8F`):** Zoroark shows you the true memory of Shiftry's sworn brother — they aren't villains trying to destroy Fernveil; they're trying to read the second half of the Scroll before the failing Veil erases everyone!
   - **Summit (`Moonlit Bamboo Peak 15F`):** You best Weavile & Accelgor, and your Partner convinces Elder Shiftry to finally unseal the Scroll's second half.
4. **A-Rank (Act IV) — *"The Root That Remembers"*:**
   - *PMD* Chapter 18–19 dread tied cleanly to Prismfall Act IV: a **corrupted Prism-Shard** bleeds down through Velmora's bedrock straight into Fernveil's **Heart-Root**, driving wild Pokémon berserk!
   - **All Hands (`Canopy Defense 5F` → `Crystal Root Abyss 18F`):** Ninjask, redeemed Weavile & Accelgor, Twin Kecleon, Spinda, and Audino rally to hold the village while you purify **Corrupted Scolipede & Drapion**.
   - **The PMD Tearjerker Confession:** The Heart-Root survives, *but cannot stay sealed forever*. Elder Shiftry confesses why he locked the Sanctum: **opening the Veil will dissolve your Pokémon form inside Fernveil** — returning you to the human world, which leaves your Partner believing they're about to lose you forever.
5. **S-Rank Finale (Act V Start) — *"Beyond the Canopy"*:**
   - *Temporal Tower* + *The Bright Future* climax: the entire village holds a lantern-lit send-off before you climb **Sanctum of a Thousand Leaves (`22F + 2 Bosses`)**.
   - **Mid-Boss (`12F` Waypoint): Elder Shiftry** — one proud shinobi chief testing whether your bond can carry Fernveil into daylight.
   - **Twin Pinnacle Boss (`22F`): Forest Guardian Zarude & Shadow-Spirit Mega Greninja** — Zarude tests your love for the sanctuary; Shiftry's awakened sworn brother tests your courage to step beyond the mist.
   - **The Earned Triumph (No Forced Goodbye!):** With both Guardians satisfied, the Veil becomes a **living doorway** (hidden from harm, open to wearers of the Leaf Crown). At the Veil-Gate, your Partner braces for the tearful PMD farewell as your human form returns… **and then realizes they don't have to stay behind!** Both your **Quiz Hero Pokémon** (now embodied as a forest-born spirit bound to your soul) AND your **Baby Ninja Partner** tighten their ninja scarves, leap through the mist into Velmora beside you, and **permanently join your real Prismfall team** for Act V and the Festival of Champions!

