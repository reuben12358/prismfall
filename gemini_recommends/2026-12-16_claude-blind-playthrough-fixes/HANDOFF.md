# Claude Blind-Playthrough Feedback — Complete Gemini Fixes & Drop-In Handoff (2026-12-16)

Every single item from Claude's `2026-12-16` blind playthrough of Act I (`REVIEW.md`, `598ff2b`) is addressed below — Gemini-owned fixes are already applied, rebuilt, and verified (`0` errors, `0` REACH problems), and Claude-owned plugin/layer drop-ins are provided verbatim ready to paste.

---

## 1. Gemini-Owned Fixes Already Applied & Rebuilt (8 Maps: `100, 103, 185, 186, 193, 520, 529, 952`)

| Claude Item | What Gemini Fixed Directly |
|---|---|
| **#3 — Ledger crate `(23, 10)` was 3 tiles from Vex `(20, 9)`** | Updated `mapgen/layouts/reboot_new_maps.py` (`build_529`), rebuilt `mapgen/data/raw/529.npy` & `Map529.rxdata`, and moved the visual crate stamp (`hb_crates4`) into the tree-shielded **East Supply Alcove** at **`(30, 15)`** with walkable pickup tile **`(30, 17)`** — 13 tiles from Vex behind the east forest thicket (`walk[16:20, 22:26] = False`), reachable only by sneaking past Patrol Scout E! Preserved all existing `story: reboot_ch2` events in `529_tessa_woodland_shrine.yaml`. *(Claude: just move `RB Ledger crate` in `story_reboot_ch2.py` from `(23, 10)` → **`(30, 17)`**!)* |
| **#5 — Map `103` display name + `100`/`520` Tidewatch lines + `185/186/952` Spire banners** | Changed `103` `metadata.Name` to **`Larch Research Station`**; updated all `100` & `520` signs/no-partner lines (`100_ferrows_landing.yaml`, `520_ferrymens_mile.yaml`, `act1_playtest_overhaul.py`, `story_early.py`) from `Tidewatch Station` → **`Larch Research Station`**; renamed `185`/`186`/`952` specs (`Lumen Spire - Lobby`, `Lumen Spire - Exhibition Hall`, `Lumen Spire - Plate Vault`) and synced `lumen_interiors.py`. |
| **#6 — Brand-New Reboot Act I Chapter Cards (`Graphics/Pictures/ChapterCards/`)** | Delivered **4 new `512×384` `exact2x` scenic pixel-art cards** (double-synced, zero text, bottom-third shadow framed for the 96px title ribbon):<br>• `rb_ch01_low_tide_open_road.png` (Ch 1)<br>• `rb_ch02_threads_under_tension.png` (Ch 2)<br>• `rb_ch03_whiteout_saltwater.png` (Ch 3 — Frostwick dawn ridge → Gullcry Cliffs → Ebbmouth harbour!)<br>• `rb_ch04_lights_out_in_lumen.png` (Ch 4) |
| **#10 — Circuit Gym `193` PA label** | Fixed `'PA (Rook''s voice; not his stream voice): ...'` → **`'PA (Rook): Rotom. Cut the feed. ...That bit''s not for chat, buddy. Cut it.'`** in BOTH `mapgen/layouts/circuit_gym.py` AND `193_circuit_gym_193.yaml`, and rebuilt `Map193.rxdata`. |
| **#1, #3, #4, #8, #9, #11 in `story/50–53`** | Updated all 4 Act I master scripts (`story/50`–`53`) so scripts and game stay 100% in sync! |

---

## 2. Drop-In Fixes for Claude's `story_reboot_ch1..4.py` (Items #1, #2, #3, #4, #8, #9, #11)

- **#1 (`story_reboot_ch3.py` L79–80 · Mila's name on `569`):**
  ```python
  P('MILA', 'neutral', "Sorry—didn't mean to shout your boots dry. What's your name, traveller?"),
  P('MILA', 'happy', "...\\PN? Good name! Sounds like someone who doesn't freeze up in a blow."),
  ```
- **#2 (`story_reboot_ch3.py` L51 · Live Hail/Snow weather on `570` Frostwick):**
  - Add `S('$game_screen.weather(:Snow, 7, 12) rescue nil')` right beside `SE('Weather/Hail')` during `RB_CH3_STEP == 0` on `570`, and clear cleanly with `S('$game_screen.weather(:None, 0, 20) rescue nil')` once the dawn ridge clears (`RB_CH3_STEP >= 2`)!
- **#3 (`story_reboot_ch2.py` `shrine()` · Ledger crate tile on `529`):**
  - Move `RB Ledger crate` from `(23, 10)` → **`(30, 17)`** (verified walkable directly in front of the relocated `hb_crates4` prop at `(30, 15)` in the tree-shielded East Supply Alcove, 13 tiles away from Vex!).
- **#4 (`story_reboot_ch4.py` L114 · Arcade manager `"by Act Three"`):**
  ```python
  N('Arcade Floor Manager', "Leave your number; if it still won't settle before the autumn Festival, I'll call with a Rotom Catalog!"),
  ```
- **#8 (`story_reboot_ch1.py` · `"Strand Road"` → real map names `Ferrymen's Mile` / `Lacecliff Walk & Marram Down`):**
  - L105 (`Edda`): `N('Edda', "Town's half-asleep till noon, and the Ferrymen's Mile is no place to walk empty-handed."),`
  - L133 & L178 (`Lookout`): `N('Lookout', "Wild Pokémon on the Ferrymen's Mile don't wait for introductions."),`
  - L155 (`Reid`): `N('Reid', "Here, let me patch your partner up quick so you're fresh for the coast road."),`
  - L157 (`Reid`): `P('REID', 'happy', "I'm heading north up the Ferrymen's Mile toward Saltmere—gonna catch a couple more partners on the way!"),`
  - L215 (`Harbor Master`): `N('Harbor Master', "First one's snagged down by Ferryman's Rest on the coastal road if you've got sharp eyes."),`
  - L300 & L304 (`Larch`): `P('LARCH', 'neutral', "Saltmere's Playhouse is your first stop—north up the Ferrymen's Mile, then west over Lacecliff Walk and Marram Down."),`
- **#9 (`story_reboot_ch1.py` L449–482 · Orlo's title):**
  - Standardize **`Scientist Orlo`** → **`Surveyor Orlo`** across `149` (matches `146` breakwater `Surveyor Orlo` and Ecological Directorate field survey team!).
- **#11 (`story_reboot_ch4.py` L211 · Tessa's last Act I line):**
  ```python
  P('TESSA', 'serious', 'Next road west leads to Duneholt—straight where those Directorate shipping seals point.'),
  ```

---

## 3. Voiced Rewrites for Claude's 6 New Filler Lines (All `<= 100` Chars)

| Speaker / Spot | Voiced Replacement |
|---|---|
| **Dorian** (after win) | `"Marvelous curtain call, darling! The north gate's open—don't keep the Weavers' Road waiting."` |
| **Dorian** (after badge) | `"Briarwick waits up the Weavers' Road, darling. Take a bow on your way offstage!"` |
| **Tamsin** (after badge) | `"Briarwick's north gate is open to you now. Spinners' Rise climbs straight onto the Hoar Road."` |
| **Marisol** (after badge) | `"Towpath gate's unlocked for you, \\PN. Follow the Lock Road east—Lumen's spires won't miss you."` |
| **Pageant Hall `145` Stage Manager** | `"Dark stage tonight, friend—the troupe's deep in Festival rehearsals. Catch our autumn opening!"` |
| **Juno (Gossamer Wood first meeting, if Windfall Row skipped)** | `"Oh—hullo there! I'm Juno Hale, botanical courier. Funny place to meet under half a tonne of silk!"` |

---

## 4. Complete Rewritten `142_MainQuest_Reboot.rb` Tables (Same Keys + Official Ch 5–20 Titles + New Card Slugs!)

```ruby
REBOOT_TITLES = {
  1  => "Low Tide, Open Road",
  2  => "Threads Under Tension",
  3  => "Whiteout & Saltwater",
  4  => "Lights Out in Lumen",
  5  => "Old Ink Under Sand",
  6  => "The Bitter Runoff",
  7  => "Embers on the Ashmarch",
  8  => "Reid's Bridge",
  9  => "The Siege of Verdance",
  10 => "The Thaw & The Split Road",
  11 => "Stormwatch Spire",
  12 => "The Palace of Glass",
  13 => "Deep Seam, Living Stone",
  14 => "The Quiet Vigil",
  15 => "The Iron Crucible",
  16 => "Drowned Sanctuary",
  17 => "Roots Under Moonlight",
  18 => "Fire Meets Flood",
  19 => "The Eighteen Gates",
  20 => "The Bound Jewel"
}.freeze

REBOOT_OBJECTIVES = {
  1 => {
    0 => ["The Spring Packet", "The Dovetail is docking at Ferrow's Landing. Climb up to the bow rail and meet Captain Edda."],
    1 => ["Ferrow's Landing", "The gangway is down. Step off the Dovetail onto Ferrow's pier."],
    2 => ["A First Partner", "Climb the headland stairs to Larch Research Station and choose your first partner."],
    3 => ["Meet on the Pier", "Reid is waiting down on Ferrow's pier for a rookie first spar."],
    4 => ["The Ferrymen's Mile", "Head north out of Ferrow's Landing onto the Ferrymen's Mile."],
    5 => ["Road to Saltmere", "Follow the coast west across Lacecliff Walk and Marram Down into Saltmere."],
    6 => ["Standoff on the Breakwater", "Dockworkers and Directorate surveyors are squaring off on Saltmere's breakwater. Check it out."],
    7 => ["The Tidal Sea-Cave", "Low tide has exposed the sea-cave mouth on the breakwater. Descend to inspect the Tide Stone."],
    8 => ["Gym 1: Pell Playhouse", "Dorian Pell's curtain is up in Saltmere's Old Town. Challenge him for the Footlight Badge."],
    9 => ["The Weavers' Road", "Saltmere's north gate is open. Take the Weavers' Road over the Grey Saltings toward Briarwick."]
  },
  2 => {
    0 => ["Gossamer Wood", "Cross the Grey Saltings, Dyers' Ford, and Thistledown Lea into Gossamer Wood to find Warden Tamsin."],
    1 => ["Briarwick Bound", "Tamsin's silk broods are safe. Follow the woodland trail north into Briarwick."],
    2 => ["The Loomhouse", "Tamsin has reopened Briarwick's Loomhouse. Step inside the lobby."],
    4 => ["Gym 2: The Loomhouse", "Climb the Loomhouse canopy and challenge Warden Tamsin for the Weft Badge."],
    5 => ["Climb to the Hoar Road", "Briarwick's north gate is open. Ascend Spinners' Rise toward Frostwick Pass."]
  },
  3 => {
    0 => ["Whiteout Ahead", "Cross Frostwick Pass and descend into Frostwick before the mountain squall hits."],
    1 => ["The Dawn Ridge", "Mila is scouting the snow-blocked ridge above town on Rimewood Path, north of Frostwick."],
    2 => ["North to Ebbmouth", "The ridge is clear. Push north through the Rimewood and Gullcry Cliffs to Ebbmouth."],
    3 => ["Gym 3: Tidelock Pool", "Marisol has settled the quay dispute. Challenge her inside Tidelock Gym for the Tideturn Badge."],
    4 => ["The Lock Road", "Ebbmouth's towpath gate is open. Follow the Lock Road east toward Lumen City."]
  },
  4 => {
    0 => ["Lumen City", "Follow the Lock Road into Lumen City and check the Circuit Gym on the Concourse."],
    1 => ["Gym 4: Circuit Gym", "Rook is back from the Exhibition preview. Challenge him at the Circuit Gym for the Arclight Badge."],
    2 => ["Lights Out", "The Concourse just went dark! Step outside to see what hit Lumen's grid."],
    3 => ["Plate Vault 952", "Meet Rook at the Lumen Spire service lift (85, 13) and descend into Plate Vault 952."],
    4 => ["West to Act II", "Act I is complete. Take the Brass Road west out of Lumen City toward Duneholt."]
  },
  5 => {
    0 => ["The Brass Road", "Take the Brass Road west out of Lumen City toward Duneholt (Gym 5)."]
  }
}.freeze

REBOOT_SPIRE   = ["The Lumen Spire", "Rook's Circuit Gym is locked during the Exhibition preview. Take the lift inside Lumen Spire to find him."].freeze
REBOOT_MORNING = ["The Morning After", "Step outside the Lumen Pokémon Center—familiar faces are waiting on the Concourse."].freeze
REBOOT_INTERLUDES = {
  6 => ["Tessa", "The Hum in the Wood", "Playing as Tessa: slip past the Directorate scouts to the hidden east supply crate (30, 17)—or confront Vex at the shrine."]
}.freeze
```

### Dedicated New Reboot Chapter Cards (`Graphics/Pictures/ChapterCards/`)
- `:CH00 / :CH01` → slug `rb_ch01_low_tide_open_road` (`"Low Tide, Open Road"` / `"Ferrow's Landing · Saltmere"`)
- `:CH02` → slug `rb_ch02_threads_under_tension` (`"Threads Under Tension"` / `"The Weavers' Road · Briarwick"`)
- `:CH03` → slug `rb_ch03_whiteout_saltwater` (`"Whiteout & Saltwater"` / `"Frostwick · Ebbmouth"`)
- `:CH04` → slug `rb_ch04_lights_out_in_lumen` (`"Lights Out in Lumen"` / `"Lumen City · Lumen Spire"`)
