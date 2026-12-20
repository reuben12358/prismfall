# Fernveil — "Village Hidden in the Forest" (Pokémon-Only PMD Mini-Quest)

> **Status:** Locked Creative Spec (Reuben, 2026-12-20) — supersedes human-trainer Fernveil (`design/FERNVEIL_NINJA_ARC.md`) for Maps 530 & 531 while preserving the separate Act IV Froakie (12 badges) & Greninjite (16 badges) milestone rewards.
> **Vibe:** *Pokémon Mystery Dungeon: Explorers of Sky* (Treasure Town) × *Naruto* (Village Hidden in the Leaves & D→S Rank Missions) × *Pokémon Rejuvenation*'s standalone *Kingdom of Goomidra* / *Xenpurgis Rental Squad* loop — **100% Pokémon-only inside Fernveil**, spanning **Act I (post-Gym 2) all the way to Act V Start (post-Gym 16)**.

---

## 1. Core Pillar Summary (All Locked by Reuben)

1. **Fernveil (`Map 530` & `Map 531`) IS the Pokémon-Only "Village Hidden in the Forest":**
   - Reached from **Gossamer Wood (`Map 524`)** via the hidden five leaf-marks after **Gym 2 (Tamsin)**.
   - At the **Veil-Gate** stone on the boundary, your human protagonist and regular Prismfall party wait safely outside the forest mist. Stepping through transforms you into your **Pokémon Hero** (walking in 4-direction Pokémon sprite form) with your **Baby Ninja Partner** following right behind you!
   - **Zero human trainers inside Fernveil.** Every villager, shopkeeper, mission master, and boss is a Pokémon (rendered using shipped Gen 1–9 `Graphics/Characters/Followers/` sprites — zero new human sprites required).
2. **Rental Squad → Permanent Keep at Act V Start:**
   - **Main Pokémon (Hero):** Assigned via a classic **8-question PMD Personality Quiz** (with an optional "Choose another if you prefer" safety pick like *PMD: Rescue Team DX*) from a 12-Pokémon hero pool — **STRICTLY NO FROAKIE**.
   - **Partner Pokémon:** Chosen directly by the player from **6 iconic (baby) ninja Pokémon — STRICTLY NO FROAKIE**:
     1. **Nincada** *(Bug/Ground → Ninjask speed shinobi)*
     2. **Shelmet** *(Bug → Accelgor scarf/shuriken shinobi)*
     3. **Zorua** *(Dark → Zoroark illusion/substitution shinobi)*
     4. **Sneasel** *(Dark/Ice → Weavile shadow-claw ambusher)*
     5. **Seedot** *(Grass → Nuzleaf → Shiftry Hidden Forest clan heir)*
     6. **Pawniard** *(Dark/Steel → Bisharp blade-clan shinobi)*
   - *(Froakie remains completely separate: the Act IV 12-badge gift + 16-badge Greninjite milestone!)*
   - Both Pokémon start as your **Fernveil Rental Squad (Lv 22)**, level up, evolve, learn/relearn moves, and gain EVs at Spinda's Fern Press throughout Acts I–V.
   - **Completion Payoff (Clear S-Rank at Act V Start):** Both your **Main Pokémon** and **Partner Pokémon** graduate out of Rental status and **permanently join your real Prismfall Party / PC** with all earned levels, evolutions, moves, EVs, 5×31 IVs, and the **"Hidden Forest Shinobi"** Ribbon/Mark!
3. **Act Upper Level Cap Gating:**
   - Your Rental Main + Partner's level cap is **strictly tied to the upper level cap of the Prismfall Act you are currently on** (`plugins/Prismfall Core/001_Config.rb`):
     - **Act I** (Gyms 1–4): **Lv 40**
     - **Act II** (Gyms 5–8): **Lv 55**
     - **Act III** (Gyms 9–12): **Lv 70**
     - **Act IV** (Gyms 13–16): **Lv 85**
     - **Act V Start** (Gyms 17–18): **Lv 90**
4. **Faithful Basic PMD Grid Combat (`Scene_PMDDungeon`):**
   - Inside Fernveil's dungeons, combat switches to a **snappy, faithful PMD tile-grid dungeon crawler** — NOT regular Prismfall battles, and **NO Rejuv boon drafting**.
   - 1 tile move / 1 action = 1 enemy turn; basic 0-PP `Z` attack + 4 real moves across 4 range types; compact 8-item PMD bag + 3 classic traps; corner minimap; 3–6 procedural floors + Boss Room.
5. **5 Meaty Naruto-Style Rank Main Quests (`D → C → B → A → S`) + Rank-Tiered Repeatable Bounties:**
   - Each Main Quest unlocks as you progress through the story (**Act I → Act II → Act III → Act IV → Act V Start**) and contains **multiple story beats, village prep, a mid-dungeon event/boss, and a Rank Boss showdown**.
   - Clearing each Rank unlocks a **new tier of Repeatable Bounties** on Chatot's Mission Board so players can train their Rental Squad up to the current Act's upper level cap, stock dungeon gear, press EVs at Spinda's, and earn **Heart Scales, Color Shards, Berries, and Competitive Items** that carry over to the main game!

---

## 2. Fernveil Village Facilities (100% Pokémon Cast on Maps 530 & 531)

| Facility | Pokémon NPC | Sprite (`Followers/`) | Function & Script Hook |
|---|---|---|---|
| **Elder Fern Shrine** | **Elder Shiftry** *(Village Chief)* | `SHIFTRY` | Main Quest narrative anchor (D→S Rank promotions & story beats) |
| **Cedar Mission Board** | **Chatot** *(Board Master)* | `CHATOT` | Launches **Rank Main Quests** & **Rank-Tiered Repeatable Bounties** (`pf_pmd_board`) |
| **Hollow-Oak Bank** | **Duskull** *(Bank Clerk)* | `DUSKULL` | Protects Poké / Dungeon Gold from dungeon blackouts (`pf_hub_bank`) |
| **Twin Canopy Stall** | **Kecleon Twins** *(Green & Purple)* | `KECLEON` (×2) | Sells PMD Bag supplies (Oran Berries, Reviver Seeds, Orbs, Apples, Gravelerocks) + Evolution items (`LINKINGCORD`, `RAZORCLAW`, `LEAFSTONE`, `DUSKSTONE`) + main-game supplies; stock scales with Ninja Rank (`D → S`) |
| **Spinda's Fern Press** | **Spinda** *(Juice Brewer)* | `SPINDA` | Presses 3 berries into an EV Drink: **`+5 EV`** standard to chosen stat, with a **random 20% Rare Drink proc for `+10 EV`** (+ bonus friendship!). Works on Rental Squad inside Fernveil AND unlocks for your main Prismfall team! (`pf_hub_cafe`) |
| **Healing Hollow & Storage** | **Audino** *(Map 531 Lodge)* | `AUDINO` | Full HP/PP heal for Rental Squad + **Kangaskhan-style Dungeon Storage Chest** (safeguards items from blackouts) + PC link |
| **Link & Move Tutor** | **Electivire** *(Map 531 Lodge)* | `ELECTIVIRE` | Relearns forgotten moves (1 Heart Scale) + teaches ninja-flavored tutor moves + triggers item/trade evolutions for Rental Squad (e.g., Shelmet → Accelgor, Sneasel → Weavile, Seedot → Shiftry) |
| **Academy Drill Ground** | **Ninjask** *(Drill Captain)* | `NINJASK` | Optional 1-room interactive PMD combat practice & grid tips (diagonal steps, line shots, partner tactics) |
| **Veil-Gate Stone** | **Shedinja** *(Gatekeeper, South Exit)* | `SHEDINJA` | Leaves Fernveil back to Gossamer Wood (`Map 524`) as human protagonist; also holds the **separate** Act IV 12-badge Froakie & 16-badge Greninjite Shrine gifts (kept strictly outside the PMD starter/partner pool!) |

---

## 3. Personality Quiz (Hero Pool — ZERO Froakie) & Baby Ninja Partner Picker

### 3.1 PMD Personality Quiz (8 Questions → 12 Hero Pokémon)
Each question awards points across 6 shinobi temperaments (`Brave`, `Calm`, `Clever`, `Swift`, `Kind`, `Bold`). Highest temperament + tie-breaker selects 1 of 12 iconic PMD hero Pokémon (all Lv 22, solid starter movepool, **NO Froakie**):

| Temperament | Primary Hero | Secondary Hero | Signature Early Feel |
|---|---|---|---|
| **Brave** | `RIOLU` | `AXEW` | Close-quarters striker (Force Palm / Dragon Claw) |
| **Calm** | `TREECKO` | `ROWLET` | Forest agility & line-shot leaf blades |
| **Clever** | `VULPIX` | `FENNEKIN` | Ranged special beams & room-clearing fire |
| **Swift** | `PIKACHU` | `SHINX` | Thunder Wave / Discharge room control |
| **Kind** | `EEVEE` | `SKITTY` | Flexible support & multi-hit combos |
| **Bold** | `PHANPY` | `CUBONE` | Sturdy frontliner with Bonemerang / Rollout |

> **Player-Friendly Safety Valve:** After the quiz announces *"Your spirit resonates with **[Pokémon]**!"*, Elder Shiftry asks *"Will you walk the forest path as [Pokémon], or choose another spirit?"* — letting players accept their quiz result or hand-pick from the 12-mon hero list without resetting.

### 3.2 Baby Ninja Partner Picker (6 Choices — ZERO Froakie)
Immediately after the Quiz, 6 academy initiates step forward at the Elder Shrine and you pick your lifelong Partner (Lv 22):
1. **`NINCADA`** (Bug/Ground — evolves into **Ninjask** at Lv 20+ via Electivire/level-up; fastest line-shot scout)
2. **`SHELMET`** (Bug — evolves into **Accelgor** at Lv 32+ via Electivire's *Shinobi Link*; Water Shuriken / Bug Buzz specialist)
3. **`ZORUA`** (Dark — evolves into **Zoroark** at Lv 30; Night Daze room-AoE & Trickster utility)
4. **`SNEASEL`** (Dark/Ice — evolves into **Weavile** via Razor Claw at Kecleon C-Rank+; Ice Shard line-shot & crit striker)
5. **`SEEDOT`** (Grass — evolves into **Nuzleaf** → **Shiftry** via Leaf Stone; Leaf Tornado & Hurricane room control)
6. **`PAWNIARD`** (Dark/Steel — evolves into **Bisharp** at Lv 52; Steel resist tank + Night Slash / Iron Head)

---

## 4. Act-Long Progression: 5 Rank Main Quests (Act I → Act V Start) + Repeatable Bounties

Each Main Quest has **multiple story beats** (not a single corridor) and permanently promotes your **Shinobi Rank**, raising Kecleon's shop stock, unlocking the next tier of **Repeatable Bounties**, and advancing the overarching mystery of Fernveil's **Heart-Root**.

| Rank | Story Unlock | Rental Level Cap | Main Quest Title & Multi-Beat Arc | Dungeon & Boss | Repeatable Bounties Unlocked |
|---|---|---|---|---|---|
| **D-Rank** | **Act I** (Badges ≥ 2, post-Tamsin) | **Lv 40** *(Act I Upper Cap)* | **"The Bell Test & Stolen Ledger"**<br>1. Veil-Gate Quiz + Baby Ninja Partner<br>2. Ninjask's 2F **Bamboo Bell Spar** (PMD mechanics intro)<br>3. Chatot's ledger vanishes → investigate village tracks<br>4. **Bramble Hollow (4F)** expedition & boss | **Bramble Hollow (4F)**<br>Boss: **Rogue Linoone + Zigzagoon Pair** (Lv 28–30) | **D-Rank Bounties** (3F, foes Lv 24–36):<br>• *Rescue:* Lost Caterpie / Pichu / Oddish<br>• *Outlaw:* Rowdy Mightyena / Furret<br>• *Gather:* Oran Berries / Bamboo Shoots<br>**Rewards:** Heart Scale ×1, Color Shards ×2, Exp. Candy S, Berries, Poké |
| **C-Rank** | **Act II** (Badges ≥ 4, Act II Start) | **Lv 55** *(Act II Upper Cap)* | **"Lanterns of the Mist-Marsh"**<br>1. Fernveil's protective mist-lanterns die out overnight<br>2. Rescue the missing Purple Kecleon in **Mist-Fen Trail (3F)** *(Mid-Boss: Toxicroak Ambush, Lv 44)*<br>3. Spinda brews Mist-Clear Dew from marsh berries<br>4. **Sunken Cedar Marsh (5F)** expedition & boss | **Sunken Cedar Marsh (5F)**<br>Boss: **Shrouded Honchkrow + 2 Murkrow** (Lv 48–50) | **C-Rank Bounties** (4F, foes Lv 42–52):<br>• *Rescue:* Lost Poliwag / Surskit / Roselia<br>• *Outlaw:* Marsh Croagunk / Seviper<br>• *Supply Run:* Marsh Berries for Spinda<br>**Rewards:** Heart Scale ×2, Color Shards ×4, Orbs, Evolution Items at Kecleon |
| **B-Rank** | **Act III** (Badges ≥ 8, Act III Start) | **Lv 70** *(Act III Upper Cap)* | **"The Scroll of Six Shadows"**<br>1. Rogue "Six-Fang" Pokémon raid Elder Shiftry's shrine & steal the **Scroll of Dew**<br>2. Track footprints into **Frost-Root Tunnel (4F)** *(Mid-Boss: Zoroark Clone Puzzle + Duel, Lv 60)*<br>3. Scale **Moonlit Bamboo Peak (5F)** through snow-wind rooms<br>4. Cliffside Torii Boss Showdown | **Moonlit Bamboo Peak (5F)**<br>Boss: **Leaf-Breaker Weavile + Accelgor Duo** (Lv 64–66) | **B-Rank Bounties** (4–5F, foes Lv 56–67):<br>• *Rescue:* Trapped Snom / Zorua / Riolu<br>• *Outlaw:* Rogue Bisharp / Scyther<br>• *Escort-Lite:* Guide Kecleon Courier to Stairs<br>**Rewards:** Heart Scale ×3, Color Shards ×6, PP Up, Rare Berries, Exp. Candy M |
| **A-Rank** | **Act IV** (Badges ≥ 12, Act IV Start) | **Lv 85** *(Act IV Upper Cap)* | **"Siege of the Whispering Canopy"**<br>1. A fallen corrupted Prism-Shard poisons Fernveil's ancient **Heart-Root**; wild Pokémon go berserk<br>2. **Canopy Defense (3F)** fighting alongside Ninjask & Elder Shiftry to hold the Lantern Ring<br>3. Descend into **Crystal Root Abyss (6F)** (Poison + Warp Traps + Mid-Boss: Corrupted Golisopod, Lv 76)<br>4. Purify the Heart-Root Chamber | **Crystal Root Abyss (6F)**<br>Boss: **Corrupted Scolipede + Drapion** (Lv 80–82, 2-phase rage!) | **A-Rank Bounties** (5F, foes Lv 72–82):<br>• *Deep Rescue:* Stranded Gabite / Lucario<br>• *Apex Outlaw:* Berserk Tyranitar / Hydreigon<br>• *Root Salvage:* Recover Prism Dust<br>**Rewards:** Heart Scale ×4, Color Shards ×8, Max Elixir, Ability Capsule, Exp. Candy L |
| **S-Rank** | **Act V Start** (Badges ≥ 16, post-Nyx) | **Lv 90** *(Act V Upper Cap)* | **"Trial of the Leaf Crown"**<br>1. With the Heart-Root restored, Elder Shiftry opens the once-a-generation **Sanctum of a Thousand Leaves**<br>2. Village send-off (Spinda, Kecleon Twins, Chatot, Duskull, Audino gift a care package)<br>3. **Sanctum of a Thousand Leaves (6F)** — elite shinobi trials (Ninjask, Accelgor, Zoroark, Bisharp, Lucario, Shiftry guardians)<br>4. **S-Rank Crown Boss** & Graduation Ceremony! | **Sanctum of a Thousand Leaves (6F)**<br>Boss: **Elder Shiftry + Forest Guardian Zarude** *(configurable!)* (Lv 88–90) | **S-Rank Bounties** (6F, foes Lv 84–90):<br>• *Master Outlaws:* Legendary-tier apex hunts<br>• *Master Rescues:* Deep Sanctum rescues<br>**Rewards:** Heart Scale ×5, Color Shards ×10, Bottle Caps, Mints, Ability Patch shards!<br>**+ PERMANENT KEEP:** Main + Partner join your real Prismfall team! |

> **Training Loop Between Acts:** Players always have 4 active Repeatable Bounties on Chatot's board (refreshes every dungeon run or daily). Running bounties gives full PMD Dungeon XP (clamped cleanly at the current Act's upper level cap: `40 / 55 / 70 / 85 / 90`), berries for **Spinda's Fern Press (`+5 EV` / random `+10 EV` Rare Drink)**, **Heart Scales** for Electivire's Move Relearner, and **Color Shards** usable across Prismfall!

---

## 5. Faithful Basic PMD Combat Rules (`Scene_PMDDungeon`)

Designed to feel **100% unmistakably PMD** while staying lean, responsive, and clean to build in RGSS/Essentials:

### 5.1 Controls & Turn Rhythm
- **Arrow keys:** Move 1 tile (8-way or 4-way; hold `L`/`Shift` to turn in place without spending a turn, hold `R`/`Ctrl` + arrows for diagonal step).
- **`Z` / Confirm:** Free 0-PP **Basic Attack** against the enemy directly in front of you (deals light typeless physical damage, never wastes PP on weak foes).
- **`X` / Menu (or `1`–`4` hotkeys):** Cast one of your Pokémon's **4 real moves**, open **PMD Bag**, switch **Partner Tactic** (*Attack / Follow / Wait*), or **Swap Leader** (instant toggle between your Quiz Main and Baby Ninja Partner!).
- **Turn Order:** Player acts → Partner AI acts → Visible/active enemies act (1 tile step toward target or attack if in range). Smooth ~6-frame slide/lunge animations so turns fly at classic *Explorers of Sky* speed!

### 5.2 Four Simple Move Ranges (Auto-Derived from Essentials Move Data)
No per-move manual scripting for 800 moves — every move maps automatically into 1 of 4 clear PMD range types:
1. **Melee (1-Tile Front):** Contact moves (`target == :NearOther` & `contactMove?`) — hits tile directly ahead (or cuts corners? No, clean cardinal/diagonal front tile).
2. **Line Shot (4-Tile Straight Ray):** Non-contact single-target moves (`Water Pulse`, `Flamethrower`, `Shadow Ball`, `Quick Attack`, `Ice Shard`, `Razor Leaf`, `Dark Pulse`) — travels up to 4 tiles in facing direction, stopping at walls or first enemy!
3. **Room-Wide AoE:** Multi-foe moves (`Earthquake`, `Surf`, `Heat Wave`, `Discharge`, `Night Daze`, `Blizzard`, `Razor Wind`, `Petal Blizzard`) — hits every enemy currently in the same room (or within 2 tiles in a hallway).
4. **Self / Ally Support:** Status & boost moves (`Swords Dance`, `Agility`, `Recover`, `Double Team`, `Protect`, `Helping Hand`) — applies immediately to user (or leader + partner).

### 5.3 Compact 8-Item PMD Bag (16-Slot Dungeon Toolbox)
1. **Oran Berry** — Restores 100 HP (fixed PMD staple!).
2. **Apple** *(or Sitrus Berry if Belly is toggled off)* — Restores 50 Belly (or full HP if Belly off).
3. **Max Elixir** — Restores all PP across all 4 moves.
4. **Reviver Seed** — Automatically revives Leader or Partner at full HP/PP when knocked out!
5. **Escape Orb** — Warps safely back to Fernveil keeping all gained XP, Poké, and items.
6. **Slumber Orb** — Puts all enemies in the current room to Sleep for 4 turns.
7. **Warp Orb** — Teleports all enemies in the current room to random other rooms.
8. **Gravelerock** — Thrown in a straight line (up to 6 tiles) for fixed `25 + 5*Rank` damage!

### 5.4 Three Classic Floor Traps (Revealed on Step or Basic Attack Air-Swing)
1. **Poison Trap** — Inflicts Poison (chip damage every 4 steps; cured by Pecha Berry / Audino / Stairs).
2. **Sticky Trap** — Gums up 1 random item in the Dungeon Toolbox (unusable until leaving the dungeon).
3. **Warp Trap** — Teleports the stepper to a random room on the same floor.

### 5.5 Procedural Floor Layout & Minimap
- **Grid:** `36 × 28` tiles per floor, 4–6 rectangular rooms connected by 1–2 tile corridors, rendered using existing Prismfall woodland/marsh/snow/crystal/shrine tilesets!
- **Minimap:** Crisp semi-transparent pixel minimap pinned to top-right (`White = Player`, `Cyan = Partner`, `Red = Enemy`, `Yellow = Item`, `Green Square = Stairs`).
- **Stairs:** Reaching the green staircase advances `1F → 2F → ... → Boss Chamber`.
- **Blackout Rule:** If both Leader and Partner faint with no Reviver Seed, you wake up at Audino's Healing Hollow losing **50% of unbanked Poké** and **items in your Dungeon Toolbox** (banked money at Duskull & stored items at Audino are 100% safe!).

---

## 6. Two Tiny Tuning Knobs (Confirm Before Engine Build)
Everything above is locked and ready for implementation; only two small flavor choices remain for Reuben:
1. **Belly Meter:** Classic light **100-Belly bar** (drains slowly per step, Apples refill +50) OR **HP/PP-only** (no hunger meter, Apple slot becomes Sitrus Berry)? *(Recommendation: **Light Belly bar** — super easy to manage with Apples on every floor, and makes it feel 100% authentic PMD!)*
2. **S-Rank Finale Boss (B6F of Sanctum of a Thousand Leaves):** **Elder Shiftry + Forest Guardian Zarude** (pure forest-clan mythics) OR **Elder Shiftry + Shadow-Spirit Mega Greninja** (ties the ninja crown aesthetic together while keeping Froakie/Greninjite strictly separate from the Rental starter/partner pool)?
