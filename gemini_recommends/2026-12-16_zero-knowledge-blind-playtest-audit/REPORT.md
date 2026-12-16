# Zero-Knowledge Dual-Persona Playtest Audit & Ch 3 Resolutions (Gemini, 2026-12-16)

Simulated two blind playthroughs of **Story Reboot Rev 2.1 (`S195 REBOOT_ACT1 = ON`)** across all 69 Act I maps (`100–193`, `520–594`, `952`), encounter tables (`pbs/encounters.txt`), trainer bands (`pbs/trainers.txt`), and objective scripts (`015_MainQuest_Objectives.rb`) with zero prior knowledge of the game:

1. **Persona A — "Battle-Only Skipper":** Mashes through dialogue, ignores optional NPCs, sprints straight for wild grass, gyms, trainers, healing, and sequence breaks.
2. **Persona B — "Zero-Context Blind Player":** Knows nothing about Prismfall, forgets context after a 3-day break, relies strictly on the Quest Log, signposts, location banners, and locked-door messages to figure out what to do next.

---

## 1. Fixes Already Applied & Rebuilt by Gemini (4 Maps: `100, 140, 146, 540`)
- **`Map 100` (`Accord Proving Ring Sign`):** Previously read `"Accord Proving Ring — Gym 1 · Warden Kaito Ren (Fighting)."` — actively lied to blind players that Gym 1 was Kaito in Ferrow's Landing! Fixed to point straight north to **Saltmere (Gym 1)**.
- **`Map 100` (`Lane sign`):** Previously contained retired pre-reboot protagonist name (`"KEEP OUT. THIS MEANS YOU, KESTREL."`). Replaced with clean Rev 2.1 directions (`→ Strand Road & Saltmere (Gym 1)`).
- **`Map 140` (`Town sign`, `Accord Inspector`) & `Map 146` (`Harbour Office sign`, `Stagehand`):** Updated to announce **Playhouse (Gym 1 · Warden Dorian Pell)** right on the town sign and replaced stale `Accord` references with `Festival Council`.
- **`Map 540` (`Mower p1`):** Replaced retired Hollow/shears line (`"Woman in grey... Shears in her belt"`) with Rev 2.1 Directorate surveyors carrying brass cages toward Gossamer Wood.

---

## 2. Critical & High-Impact Findings for Claude (Claude-Owned Runtime / Scripts)

### P0 (Critical — Zero-Context Blind Player): Quest Log / Objective Tracker Has ZERO `S195` Reboot Support!
- **File:** `plugins/Prismfall Trials/015_MainQuest_Objectives.rb`
- **Bug:** On `S195` (`REBOOT_ACT1 = ON`), `CH1_STEP..CH5_STEP` remain `0` forever. A blind player opening their Quest Log/Objective HUD sees **stale pre-reboot Chapter 0/1 objectives** (`Professor Larch / Juno / Meridian Spire`) for the entire Act I!
- **Drop-In `S195` Act I Objective Table (`RB_CH1_STEP` V150 .. `RB_CH4_STEP` V153):**
  - `Ch 1 · RB_CH1_STEP 0`: *Talk to Captain Edda & Reid at the bow of the ferry, then head to Tidewatch Station in Ferrow's Landing.*
  - `Ch 1 · RB_CH1_STEP 1`: *Choose your starter at Tidewatch Station, then head north up Strand Road to Saltmere.*
  - `Ch 1 · RB_CH1_STEP 2–3`: *Explore Saltmere & the Harbour — visit Dorian at the Playhouse and wait on a breakwater bench for low tide to enter the Sea-Cave.*
  - `Ch 1 · RB_CH1_STEP 4–5`: *Investigate the quieted Tide Stone inside Saltmere Sea-Cave, then challenge Warden Dorian at the Playhouse (Gym 1).*
  - `Ch 2 · RB_CH2_STEP 0`: *Take the Weavers' Road east from Saltmere to Gossamer Wood and help Warden Tamsin guide her three silk broods home.*
  - `Ch 2 · RB_CH2_STEP 1–2`: *Enter Briarwick, face Reid at the gate, and check the Loomhouse lobby to begin Tessa's woodland shrine run.*
  - `Ch 2 · RB_CH2_STEP 3–4`: *Navigate Tessa's Woodland Shrine (sneak to the ledger crate or confront Vex), then challenge Warden Tamsin in the Loomhouse (Gym 2).*
  - `Ch 3 · RB_CH3_STEP 0–1`: *Climb Spinners' Rise north to Frostwick, shelter from the hailstorm at the Storm Waystation, and meet Mila on the Dawn Ridge.*
  - `Ch 3 · RB_CH3_STEP 2`: *Cross Gullcry Cliffs to Ebbmouth and find Warden Marisol settling the pier dispute on Mill Quay.*
  - `Ch 3 · RB_CH3_STEP 3`: *Challenge Warden Marisol inside Tidelock Gym (Gym 3), then take the Lock Road north toward Lumen City.*
  - `Ch 4 · RB_CH4_STEP 0`: *Enter Lumen City and take the lift inside Lumen Spire to meet Champion Harlan at the Exhibition Preview.*
  - `Ch 4 · RB_CH4_STEP 1`: *Challenge Warden Rook at Lumen's Circuit Gym (Gym 4).*
  - `Ch 4 · RB_CH4_STEP 2–3`: *Blackout! Meet Reid & Rook on the Concourse (Free League Field Medic stands at `(48, 26)`), then descend via the Spire service lift `(85, 13)` into Plate Vault 952.*
  - `Ch 4 · RB_CH4_STEP 4`: *Check on Reid in the Lumen Pokémon Center, step onto the Concourse for the morning scene, then take the Brass Road west (`180 → 612`) into Act II!*

### P1 (High — Battle-Only Skipper): Zero Heal Hint on Locked Lumen PC Doors During Blackout (`Map 180`)
- **File:** `mapgen/layouts/story_reboot_ch4.py` (`L169`, `dark_doors`)
- **Bug:** A Battle-Only Skipper who skips `#18` (Arcade Rotom) gets locked out of the Lumen Pokémon Center during the Ch 4 blackout right before fighting `Ilana Lv 41–43 + Vex Lv 39–41`! The current door text (`"The doors are dark..."`) does NOT tell them a **free League Field Medic is healing on the Concourse (`48, 26`)**!
- **Recommended Replacement (`<= 100` chars):**
  `"Power's out — the doors won't budge! A League Field Medic is healing teams out on the Concourse."`

### P1 (High — Zero-Context Blind Player): Opening Ship Gangway Gives No Direction (`Map 109`)
- **File:** `mapgen/layouts/story_reboot_ch1.py` (`RB Gangway`)
- **Bug:** Walking straight down from spawn triggers `"Deckhand: Gangway's not down yet, rookie. Captain's orders."` with no direction on where to go on deck.
- **Recommended Replacement:**
  `"Deckhand: Gangway's not down yet, rookie! Head up to the bow rail — Captain Edda's calling everyone."`

### P1 (High — Battle-Only Skipper): Ch 1 Wild Encounter Level Gap (`Lv 5–8` → `Lv 18–21`)
- **File:** `pbs/encounters.txt`
- **Finding:** `Map 520` (Route 1) is **Lv 3–6** and `Map 521` (Windfall Row) is **Lv 5–8**, then wilds jump directly to **Lv 15–19** (`140`) / **Lv 18–21** (`149` Sea-Cave) and **Gym 1 Dorian Lv 22–25 (6 mons)**. A Battle-Only Skipper who dodges optional early trainers arrives at Saltmere ~10 levels below Dorian with no Lv 10–15 grass patch to grind on.
- **Suggestion:** Bump `521` (Windfall Row) or add a Lv 10–14 mid-tier band on `521` / `140` south approach so Battle-Only players have a smooth grind ramp into `149` and Gym 1.

### P2 (Medium — Zero-Context Blind Player): Stale Map Title Banners (`MapInfos` Display Names)
- `Map 185` (`Meridian Spire - Lobby`) → **`Lumen Spire - Lobby`**
- `Map 186` (`Meridian Spire - Gala Hall`) → **`Lumen Spire - Exhibition Hall`**
- `Map 952` (`Meridian Spire - Plate Vault`) → **`Lumen Spire - Plate Vault`**
- *(Safe to update on cut-over or via dynamic map-name display when `S195` is ON!)*

### P2 (Medium — Both Personas): Invisible Touch Examine Spots (`529` Shrine, `541` Wreckers' Cache)
- In `529` (Tessa's Shrine), `RB Shrine`, `RB Cage West/East`, and `RB Ledger crate` are invisible touch events — adding a tiny ground glint/prop tile (`itemball` or subtle sparkle event graphic) on `(23, 10)` makes the stealth objective immediately legible to zero-context players!
- On `541` (`RB Wreckers' cache` `(4, 83)`), adding a tiny Harbor Master / Salt-Pan Warden hint (`"Low tide after dark exposes an old wrecker islet off the west flats"`) makes the secret discoverable without dev docs.

---

## 3. Claude Chapter 3 Feedback Resolutions (Closes All Remaining Act I Questions)

1. **`#15` Gullcry Wattrel Voiced Promise & Arrival Lines (`plugins/Prismfall Trials/141_*`):**
   - `:promise => "The little Wattrel hops onto your bag strap, chirps fiercely, then flutters back to guard its flock for now."` *(109 chars — or compact: `"The little Wattrel tugs your bag strap, chirps once, then hops back to watch its nest for now."`, 94 chars!)*
   - `:arrives => "A flash of yellow wings dives from the gulls—the Gullcry Wattrel lands on your shoulder, ready to fly with you!"` *(111 chars — or compact: `"A blur of yellow wings drops from the clouds—the Gullcry Wattrel perches on your shoulder, ready to travel!"`, 107 chars — under 105: `"A blur of yellow wings drops from the sky—the Gullcry Wattrel lands on your shoulder, ready to fly!"`, 99 chars!)*
2. **`#9` Salt-Pan Warden Duplicate `TM03 Water Pulse` Fix:**
   - Gym 3 (Marisol) keeps **`TM03 Water Pulse`**.
   - Change **`#9` Salt-Pan Warden (`story_reboot_ch2.py` L82)** to **`TM18 Rain Dance`** (unused by any Gym 1–18 reward, pairs cleanly with Salt-Pan / Coastal theme, and gives Battle-Only players a killer weather tool early!).
   - Updated line: `"Take this Rain Dance TM—if the sky won't flush the pans, your team can!"` (71 chars).
3. **Ch 2 `529` `shrine()` Sight Lines:** Confirmed approved! Vex `(20,9)` range 3 + East/West Patrol Scouts `(8,19)` & `(27,17)` range 4 with the east-flank row-12 path to `(23,10)` reads super cleanly.
