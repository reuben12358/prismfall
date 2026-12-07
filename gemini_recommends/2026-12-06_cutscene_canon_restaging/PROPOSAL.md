# Proposal: C-2 Cutscene Canon-Map Restaging (7 Blocked Scenes)

**Date:** 2026-12-06  
**Backlog Item:** `TODO_QUOTA.md` L77 (`C-2` Cutscene Canon-Map Restaging)  
**Target Claude-Owned Files (NOT edited directly):**
- `plugins/Prismfall Cutscenes/016_Movies.rb` (`SCENES` table, lines 136–175)
- `plugins/Prismfall Cutscenes/017_AdvancedAnimations.rb` (7 scene methods + `hide_map_events_by_name` helper + `pbRejuvCutscene` split hooks)

**Deliverables in this folder:**
1. [`PROPOSAL.md`](./PROPOSAL.md) — Exact coordinate tables, camera bounds, named event-hide lists, Kneel-choice split design, and ready-to-apply diffs.
2. [`017_restaged_canon_methods.rb`](./017_restaged_canon_methods.rb) — Complete, drop-in, `RubyVM::InstructionSequence.compile`-verified Ruby definitions for all 7 scenes (+ `:RUIN_AURELIUS_ARRIVAL` / `:RUIN_AURELIUS_CHALLENGE` split wrappers).
3. [`verify_canon_coords.py`](./verify_canon_coords.py) — Reproducible verifier proving 0 errors against the actual built `maps_out/Data/Map<ID>.rxdata` files and `017_AdvancedAnimations.rb` verbatim dialogue.

---

## 1. Verification Proof (100% Pass, 0 Errors)

Reproduce from repo root:
```bash
python3 gemini_recommends/2026-12-06_cutscene_canon_restaging/verify_canon_coords.py
ruby -e 'RubyVM::InstructionSequence.compile(File.read("gemini_recommends/2026-12-06_cutscene_canon_restaging/017_restaged_canon_methods.rb")); puts "RUBY_COMPILE_PASS"'
```

| Metric | Result |
| :--- | :--- |
| Scenes restaged & verified | **7 / 7** |
| Built canon maps verified (`maps_out/Data/MapNNN.rxdata`) | **8 maps** (`223, 244, 255, 309, 363, 391, 491, 826`) |
| Actor spawns verified walkable / in-bounds | **74 / 74** (`:kyogre` explicitly verified in Map 309 harbour water) |
| `move_to` trajectories verified (sampled every `0.20` tiles) | **42 / 42** (0 wall, pylon, door-jamb, water, or chasm clips) |
| Camera targets verified (`16×12` unclamped bounds `[7.5..W-8.5] × [5.5..H-6.5]`) | **24 / 24** |
| Hidden map event names / prefixes matched on `.rxdata` | **90 / 90** (0 fragile numeric event ID hides) |
| Verbatim dialogue lines matched char-for-char vs `017_AdvancedAnimations.rb` | **74 / 74** |
| Minimum pairwise actor separation across all formations | **1.00 tiles** (`>= 0.90` required; 0 sprite overlaps) |
| Emote cap (`<= 3` per scene) | **7 / 7 PASS** (`3, 3, 2, 3, 3, 2, 3`) |
| `RubyVM::InstructionSequence.compile` | **PASS (0 errors)** |

---

## 2. Scene-by-Scene Restaging & Coordinate Tables

### Scene 1: `:CH8_CALDERA` (`play_ch8_caldera`)
- **Map swap:** `[255, 928]` → **`[255, 244]`**
- **Act I — Canon Map 255 (`27×21`, Cindervault Tap Chamber; camera bounds `x∈[7.5..18.5], y∈[5.5..14.5]`):**
  - Tightened 4 legacy edge-clipping coordinates discovered on built `Map255.rxdata`: `:dir1` `(17.8,10.0)→(18.0,10.0)` (off blocked `(17,10)`), `:litwick` `(10.2,15.6)→(9.5,16.0)` (off brazier `(10,15)`), `:larch` `(15.0,16.6)→(15.0,16.0)` (off rail `(15,17)`), `:pc` final rail step `(13.8,13.7)→(13.5,14.0)` (strictly on row-14 catwalk, off row-13 lava railing).
  - Replaced fragile numeric `[4..9]` event hide with exact names: `["Quent", "Wick", "Larch", "Directorate soldier", "Directorate soldier b", "Hammer Bomber", "Brann", "Hammer a", "Hammer b"]` (preserves `"Gauge ring"` & `"Emergency lever"`).
- **Act II–III — Canon Map 244 (`21×18`, Hearthguild Hall; camera bounds `x∈[7.5..12.5], y∈[5.5..11.5]`):**
  - Frames the central Basalt Council Table at `(10,10)`, upper Light Stone Grille at `(10,4)`, and south crimson runner (`x=9..11, y=13..16`).
  - Hidden events by name: `["Hearthguild Apprentice", "Elder Smith", "Envoy Haskar", "Oath-guard 1", "Oath-guard 2", "Brann", "Larch", "Sigrun", "Salamence", "Haskar (night)", "Oath-guard (night) 1", "Oath-guard (night) 2", "Brann (chestnuts)", "Larch (chestnuts)", "Brann (Hearthguild)"]`.

| Role / Element | Old Map 928 | New Canon Map 244 | Walkable Check |
| :--- | :--- | :--- | :--- |
| Camera / Zoom focus | `(11.5, 10.4)` / `[11.0, 10.6]` | `(10.0, 10.5)` / `[10.0, 11.2]` | In `[7.5..12.5]×[5.5..11.5]` |
| `:haskar`, `:guard1`, `:guard2` | `(11.5,7.4)`, `(9.8,7.6)`, `(13.2,7.6)` | `(10.0,9.0)`, `(9.0,8.0)`, `(11.0,8.0)` | All `.` north of table |
| `:light_stone` / `:door_embers` VFX | `(11.5,9.1)` / `(11.5,13.4)` | `(10.0,10.4)` / `(10.0,15.2)` | On Basalt Table / doorway |
| `:sigrun` spawn → stop | `(11.5,14.4)→(11.5,12.2)` | `(10.0,15.5)→(10.0,13.0)` | Cardinal carpet `.` |
| `:salamence` spawn → stop | `(13.4,14.6)→(13.4,12.6)` | `(11.0,15.5)→(11.0,13.6)` | Cardinal carpet `.` |
| `:pc` spawn → stop | `(10.2,14.4)→(10.2,12.6)` | `(9.0,15.5)→(9.0,13.6)` | Cardinal carpet `.` |
| `:brann` spawn → stop | `(7.4,11.4)→(8.8,10.8)` | `(5.0,12.0)→(7.0,12.0)` | West aisle `.` |

---

### Scene 2: `:CH11_RETHINK` (`play_ch11_kyogre_rethink`)
- **Map swap:** `[563]` → **`[309]`** (`40×32`, Rimeholt Sinking Quarter; camera bounds `x∈[7.5..31.5], y∈[5.5..25.5]`)
- **Staging rationale:** `act_ch11_anja_brace` & `act_ch11_juno_pier` face north (`:up`). Cast walks north onto the walkable south snow spit (`x=16..21, y=24..26`) overlooking the open central harbour basin (`x=15..26, y=19..23`, right where `story_ch11.py` places `"The eye"` at `(21,21)`), flanked by both wooden piers (`x=12..14`, `x=27..29`) and both Cold Heat Signal Towers (`(13,14)` & `(29,14)`).
- **Hidden events by name/prefix:** `["Alexandra", "Lower-Shelf Fisher", "Harbour Bell-Ringer", "Meridian Line-Tech", "Quarter Sounder", "Item (Net Ball)", "Item (Hyper Potion)", "Post-Thaw Rescue Boatman W", "Post-Thaw Rescue Boatman E", "Fixed fisher 1", "Fixed fisher 2", "Fixed fisher 3", "The eye"]` + prefixes `["Rescue Skiff", "Thaw Flood Water", "Sunken Roof Wreck"]` (keeps both Cold Heat Towers visible).

| Role / Element | Old Map 563 | New Canon Map 309 | Walkable Check |
| :--- | :--- | :--- | :--- |
| Camera start / pans | `(18.0, 14.8)` / `13.4..15.8` | `(20.0, 21.5)` / `20.2..22.4` | In `[7.5..31.5]×[5.5..25.5]` |
| `:anja` spawn → move → brace | `(15.8,19.2)→(15.8,17.8)→(16.2,17.6)` | `(16.0,26.0)→(16.0,24.4)→(16.4,24.2)` | Snow spit `.` |
| `:pc` spawn → move → step | `(18.0,19.6)→(18.0,18.1)→(18.0,17.6)` | `(18.0,26.0)→(18.0,24.8)→(18.0,24.2)` | Snow spit `.` |
| `:juno` spawn → move → stumble → brace | `(20.2,19.2)→(20.2,17.8)→(20.5,18.4)→(19.6,17.8)` | `(20.2,26.0)→(20.2,24.4)→(20.6,25.0)→(19.8,24.4)` | Snow spit `.` |
| `:kyogre` (water breach) | `(18.0, 15.1)` | `(20.5, 21.2)` | Intentional harbour water `~` |
| Fissures / Abyss / Geysers VFX | `x=14.4..21.6, y=13.0..14.6` | `x=16.8..24.2, y=20.0..21.0` | Harbour basin center |

---

### Scene 3: `:CH15_GLASSFALL` (`pf_play_ch15_glassfall_rethink`)
- **Map swap:** `[295]` → **`[391]`** (`29×25`, Gravenmoor Gym Living Nave; camera bounds `x∈[7.5..20.5], y∈[5.5..18.5]`)
- **Staging rationale:** Map 391 has two visual dark chasms across the nave at `y=11` (bridge `x=14..15`) and `y=17` (bridge `x=13..14`). All Acts I, II, and IV are staged strictly on the solid, chasm-free **Upper Sanctuary Chancel** (`x=10..19, y=6..10`) directly before the High Altar at `(14,5)`, with ZERO actors touching any chasm, pillar, or puzzle pew. Act II maintains strictly ZERO Protagonist.
- **Hidden events by name:** `["Kestrel at Altar Step (K6)", "Choir Loft Ines Echo (GO_ECHO)", "Ysolde (nave)", "Morwen (echo)", "Nave Sexton (Reset/Hint)", "Trainer(2)", "Nave Bell 1 (to Dead Nave)", "Nave Bell 2 (to Dead Nave)", "Nave Bell 3 (to Dead Nave)", "Pew1L", "Pew1R", "Pew2L", "Pew2R", "Pew3L", "Pew3R"]`.

| Role / Element | Old Map 295 | New Canon Map 391 | Walkable Check |
| :--- | :--- | :--- | :--- |
| Camera / Act IV pan | `(15.0, 14.0)` / `(15.0, 14.8)` | `(14.0, 8.8)` / `(14.0, 8.8)` | In `[7.5..20.5]×[5.5..18.5]` |
| Act I (`:kestrel`, `:ysolde`, `:juno`, `:pc`) | `(15.0,11.4)`, `(12.8,14.4)`, `(17.2,14.4)`, `(15.0,15.8)` | `(14.0,7.0)`, `(12.0,9.4)`, `(16.0,9.4)`, `(14.0,10.2)` | Solid chancel `.` |
| Act II Choir (`:valen`, `:ines`, `:ch1..3`, `:voss`, `:obs`) | `x=12.2..20.6, y=10.6..11.5` | `x=11.5..19.0, y=6.2..7.4` | Solid chancel `.` |
| Act II Foreground (`:child`, `:morwen` dash, `:witness`, `:mismagius`) | `(15.0,14.5)`, `(10.8,14.9)→(14.3,14.6)`, `(18.2,14.6)`, `(15.9,14.4)` | `(14.0,9.6)`, `(11.0,9.8)→(13.0,9.6)`, `(17.2,9.6)`, `(15.0,9.5)` | Solid chancel `.`, 0 chasm |
| Act IV (`:pc`, `:kestrel`, `:ysolde`, `:juno`, `:echo_morwen`) | `(15.0,16.4)`, `(12.6,13.0)`, `(17.4,13.0)`, `(17.2,15.8)`, `(15.0,13.8)` | `(14.0,10.2)`, `(11.8,7.6)`, `(16.2,7.6)`, `(16.2,9.8)`, `(14.0,8.0)` | Solid chancel `.` |

---

### Scene 4: `:CH16_WENLOW` (`play_ch16_wenlow`)
- **Map swap:** `[104, 544]` → **`[223, 363]`**
- **Act I–II — Canon Map 223 (`47×19`, Corvin's Infirmary; camera bounds `x∈[7.5..38.5], y∈[5.5..12.5]`):**
  - On canon Map 223, the white-tiled **Quiet Ward** occupies the north wing (`y=2..7`) opening south through the 3-tile doorway (`x=11..13, y=8..9`) onto the crimson carpet leading to the south entrance (`x=11..13, y=17`).
  - `pf_vfx_ch16_ward_fx` Row 0 (horizontal bead curtain) hangs naturally across the north doorway at `(12.0, 8.6)`; Row 1 (unmirrored diagonal lantern beam) shines up-right from Lieutenant `(11.4, 12.2)` onto Wenlow `(12.0, 9.6)`; `act_ch16_wenlow_stand` frames `[2, 3]` (front-facing, both open palms raised) face directly south toward the advancing Directorate squad!
  - Preserves mandatory hard `bgm_cut` dead silence from Act II through the 0-frame blackout, 1 dry gunshot SE, and full `4.00s` (120-frame) silence before solo violin enters in Act IV.
  - Hidden events by name/prefix: `["Wenlow", "Matron the Audino", "Corvin Mott", "Juno Hale", "Recovering Sump-Worker", "Wenlow (night)", "Juno (night)", "Ama", "Lieutenant"]` + prefixes `["Walking patient", "Sweetrot patient", "Grey coat"]`.
- **Act IV — Canon Map 363 (`48×54`, Cragholm Lift Galleries; camera bounds `x∈[7.5..39.5], y∈[5.5..47.5]`):**
  - Staged in the east **Cragholm Deep Seams Hospital Alcove** (`x=34..41, y=32..36`), directly matching `story_ch16.py` `HOSPITAL` (`Corvin` at `38..39, 33`)!
  - Hidden events by name: `["Doctor Corvin", "Medic Wenlow", "Lantern Hollow Leader", "Thistle (Hollow Alcove)", "Corvin (radio)", "Pip (doorway)", "Bastian (doorway)", "Squeezebox Miner", "Duneholt Depot Clerk"]`.

| Role / Element | Old Maps 104 / 544 | New Canon Maps 223 / 363 | Walkable Check |
| :--- | :--- | :--- | :--- |
| Map 223 Camera start / Act II pan | `(10.5, 10.4)` / `(10.8, 10.9)` | `(12.0, 10.5)` / `(12.0, 11.4)` | In `[7.5..38.5]×[5.5..12.5]` |
| Patients (`:pat_left`, `:pat_ward1..2`) | `(4.5,11.4)`, `(15.5,9.6)`, `(15.5,12.6)` | `(5.0,13.0)`, `(8.0,6.0)`, `(16.0,6.0)` | Infirmary & Quiet Ward `.` |
| `:wenlow` rounds → radio → threshold | `(6.4,11.4)→(12.6,12.0)→(12.8,9.6)→(13.5,11.4)` | `(6.0,13.0)→(6.0,13.8)→(11.0,13.8)→(11.0,12.0)→(7.5,12.0)→(12.0,12.0)→(12.0,9.6)` | All cardinal `.` |
| `:lt`, `:off1..3` entrance → hold | `x=8.4..10.8, y=14.0..14.7 → 11.0..12.3` | `x=10.8..13.2, y=16.2..17.2 → x=10.2..13.6, y=12.2..14.2` (`:lt` step `11.6,11.6`) | Crimson runner `.` |
| Map 363 Camera / Zoom focus | `(14.5, 30.2)` / `[14.4, 30.5]` | `(39.0, 34.0)` / `[38.2, 34.0]` | In `[7.5..39.5]×[5.5..47.5]` |
| `:corvin`, `:pc` (Map 363) | `(16.4,29.5)`, `(10.2,32.2)` | `(39.5,33.0)`, `(34.0,35.0)` | Hospital alcove `.` |
| `:pip`, `:bastian` step-in (Map 363) | `(11.6,32.5)→(12.8,31.2)`, `(10.8,32.8)→(11.9,31.4)` | `(35.5,35.8)→(36.8,34.8)`, `(34.5,36.2)→(35.8,35.0)` | Hospital alcove `.` |

---

### Scene 5: `:CH17_SUN_COURT` (`pf_play_ch17_sun_court_breach`)
- **Map swap:** `[186]` → **`[826]`** (`45×50`, Aurelia Gilded Throne Vault; camera bounds `x∈[7.5..36.5], y∈[5.5..43.5]`)
- **Staging rationale:** Centers directly on the canon Golden Hand Keystone Cradle (`(22,16)`), flanked by Murals II/III/V/VI (`x=15` and `x=29`), crimson carpet (`x=20..24`), and Gilded Throne (`(22,11)`). Voss breaches from the eastern golden wall (`x=27.6`), matching `act_ch17_voss_palm`'s left-facing walk & outstretched right palm!
- **Hidden events by name:** `["Aurelian Voss (Sun Court Climax)", "Nyx Return Line to Sump Docks"]`.

| Role / Element | Old Map 186 | New Canon Map 826 | Walkable Check |
| :--- | :--- | :--- | :--- |
| Camera / Zoom focuses | `(13.5, 13.2)` / `[13.5,13.4]`, `[14.5,13.8]` | `(22.0, 15.6)` / `[22.0,16.4]`, `[23.2,16.8]` | In `[7.5..36.5]×[5.5..43.5]` |
| `:golden_hand` / `:torch_arc` VFX | `(13.5,12.8)` / `(18.2,12.6)` | `(22.0,15.8)` / `(27.6,15.2)` | Plinth `(22,16)` / east breach |
| `:sahar` | `(11.3, 13.4)` | `(19.6, 16.4)` | West marble `.` |
| `:nyx` spawn → step → step back | `(15.6,10.8)→(15.5,12.6)→(15.2,11.4)` | `(24.2,13.8)→(24.2,15.6)→(24.0,14.0)` | East marble `.` |
| `:pc` approach | `(13.5,16.4)→(13.5,15.0)` | `(22.0,19.6)→(22.0,18.0)` | Crimson carpet `.` |
| `:voss` breach advance | `(17.2,14.4)→(15.6,14.7)` | `(26.8,17.0)→(24.6,17.4)` | Open marble `.` |
| `:crew_1`, `:crew_2` | `(18.2,12.6)`, `(18.2,15.0)` | `(27.6,15.0)`, `(27.6,17.6)` | East breach marble `.` |

---

### Scene 6: `:CH21_ARCEUS` (`pf_play_ch21_arceus_rethink`)
- **Map swap:** `[285]` → **`[491]`** (`25×19`, Prism Arena / Temple Arena Altar Stage; camera bounds `x∈[7.5..16.5], y∈[5.5..12.5]`)
- **Staging rationale:** Staged cleanly inside the built 18-Pylon Ring (`x=5..19, y=5..15`) around the circular Golden Sunburst Medallion at `(12,10)`. Every actor (including floating `:arceus`) sits on walkable interior tiles with zero pylon overlap.
- **Hidden events by name:** `["Valen", "Voss", "Quent", "Aurelius"]` (preserves all 18 Pylons, Altar, Cradle, Crown, and outer stand spectators).

| Role / Element | Old Map 285 | New Canon Map 491 | Walkable Check |
| :--- | :--- | :--- | :--- |
| Camera start / pans | `(48.5, 22.8)` / `22.4..22.9` | `(12.0, 9.6)` / `9.2..9.8` | In `[7.5..16.5]×[5.5..12.5]` |
| `:valen`, `:voss`, `:celestine`, `:kestrel` | `(48.5,24.4)`, `(51.8,23.8)`, `(44.6,25.4)`, `(52.4,25.4)` | `(12.0,11.4)`, `(15.2,10.8)`, `(8.2,12.4)`, `(15.8,12.4)` | Inside 18-pylon ring `.` |
| `:ilsa` spawn → kneel beside Crown | `(47.1,24.8)→(47.4,24.9)` | `(10.4,11.8)→(10.8,11.6)` | Inside ring `.` |
| `:pc` spawn → forward step | `(49.5,26.2)→(49.5,25.5)` | `(13.2,13.2)→(13.2,12.4)` | Inside ring `.` |
| `:arceus` bound → descent | `(48.5,21.0)→(48.5,21.8)` | `(12.0,8.2)→(12.0,9.0)` | Center ring `.` |
| Astral locks & dawn pillar VFX | `x=46.2..50.8, y=19.6..23.6` | `x=9.6..14.4, y=7.0..10.6` | Centered on `(12.0)` |

---

### Scene 7: `:RUIN_AURELIUS_DC` (`play_ruin_aurelius_dc`) — Split at Kneel Choice
- **Map swap:** `[186]` → **`[491]`** (`25×19`, Prism Arena; camera bounds `x∈[7.5..16.5], y∈[5.5..12.5]`)
- **Kneel Choice Split Design (`TODO_QUOTA.md` L77 / `017` L5012):**
  - `play_ruin_aurelius_dc(capture_dir: nil, capture_fps: 30, part: :all)` accepts `part:`:
    - `part: :arrival` (wrapper `play_ruin_aurelius_arrival`, registry `:RUIN_AURELIUS_ARRIVAL`): plays Acts I–III ending right after *"Kneel, mongrel. Set that little hoop at my feet, and I will be generous. I am always generous to things that know their station."* cleanly releasing the camera/letterbox so Map 491's event can present `GO_R_KNEEL` (`Kneel.` / `Refuse.`) and the `:ruin_voss` (`:spare` / `:abandon`) choice.
    - `part: :challenge` (wrapper `play_ruin_aurelius_challenge`, registry `:RUIN_AURELIUS_CHALLENGE`): resumes cleanly on Map 491 (omitting Voss if `pfm?(:ruin_voss, :abandon)` is set), plays the Protagonist's refusal step, Aurelius raising ONE single gilded Poké Ball (ZERO Fate portals/swords!), and the Act IV challenge speech straight into the boss battle.
    - `part: :all` (default): plays the full unbroken Director's Cut (Acts I–IV) for backward compatibility & capture harnesses.
- **Hidden events by name:** `["Valen", "Voss", "Quent", "Aurelius"]`.

| Role / Element | Old Map 186 | New Canon Map 491 | Walkable Check |
| :--- | :--- | :--- | :--- |
| Camera start / Altar tilt / Center / Act III | `(13.5,11.4)→(13.5,8.6)→(13.5,11.8)→(13.5,13.2)` | `(12.0,9.8)→(12.0,7.6)→(12.0,10.0)→(12.0,10.6)` | In `[7.5..16.5]×[5.5..12.5]` |
| `:valen` | `(9.8, 12.6)` | `(8.6, 10.4)` | West arena marble `.` |
| `:pc` spawn → refusal step | `(13.5,16.4)→(13.5,15.3)` | `(12.0,13.8)→(12.0,12.6)` | South carpet → sunburst rim `.` |
| `:voss` spawn → approach → flicked east | `(14.8,17.8)→(15.2,11.4)→(17.2,13.4)` | `(13.2,13.8)→(13.6,9.2)→(16.0,11.2)` | Clear of Pylon 12 `(14,15)` `.` |
| `:aurelius` manifest → descend → sunburst | `(13.5,6.2)→(13.5,10.6)→(13.5,13.0)` | `(12.0,6.2)→(12.0,8.6)→(12.0,10.2)` | Altar step → Sunburst `(12,10)` `.` |

---

## 3. Ready-to-Apply Diff for `plugins/Prismfall Cutscenes/016_Movies.rb`

Update `SCENES` (lines 141–165) so `:staged` matches `:canon` for all 7 restaged scenes and register the two split entry points for Ruin R7:

```diff
--- a/plugins/Prismfall Cutscenes/016_Movies.rb
+++ b/plugins/Prismfall Cutscenes/016_Movies.rb
@@ -138,31 +138,35 @@ module Prismfall
                              :aliases => [:CH2_PAGEANT_DC, :CH2_DC] },
       :CH5_DC           => { :play => :play_ch5_spire_shatter_dc,      :staged => [952, 608], :canon => [952, 608],
                              :aliases => [:SH1_DC, :CH5_SHATTER_DC, :CH5_SHATTER] },
-      :CH8_CALDERA      => { :play => :play_ch8_caldera,               :staged => [255, 928], :canon => [255, 244],
+      :CH8_CALDERA      => { :play => :play_ch8_caldera,               :staged => [255, 244], :canon => [255, 244],
                              :aliases => [:CH8_FIVE_BELLS, :CH8_DC] },
       :CH9_UNMASK       => { :play => :play_ch9_trevenant_unmasking,   :staged => [295],      :canon => [264],
                              :aliases => [:IR1] },
       :CH10_BRIDE_GROVE => { :play => :play_ch10_bride_grove,          :staged => [525],      :canon => [708],
                              :aliases => [:CH10_JUNO, :CH10_DC] },
-      :CH11_RETHINK     => { :play => :play_ch11_kyogre_rethink,       :staged => [563],      :canon => [309],
+      :CH11_RETHINK     => { :play => :play_ch11_kyogre_rethink,       :staged => [309],      :canon => [309],
                              :aliases => [:CH11_KYOGRE_RETHINK, :CH11_THAW_DC, :CH11_DC, :CH11_KYOGRE, :CH11_THAW, :KYOGRE] },
       :CH13_FAULT       => { :play => :pf_play_ch13_glass_court_fault, :staged => [287, 174], :canon => [343],
                              :aliases => [:CH13_GLASS_COURT, :CH13_DC] },
-      :CH15_GLASSFALL   => { :play => :pf_play_ch15_glassfall_rethink, :staged => [295],      :canon => [391],
+      :CH15_GLASSFALL   => { :play => :pf_play_ch15_glassfall_rethink, :staged => [391],      :canon => [391],
                              :aliases => [:CE1, :GLASSFALL] },
-      :CH16_WENLOW      => { :play => :play_ch16_wenlow,               :staged => [104, 544], :canon => [223, 363],
+      :CH16_WENLOW      => { :play => :play_ch16_wenlow,               :staged => [223, 363], :canon => [223, 363],
                              :aliases => [:CH16_PURGE, :CH16_DC] },
-      :CH17_SUN_COURT   => { :play => :pf_play_ch17_sun_court_breach,  :staged => [186],      :canon => [826],
+      :CH17_SUN_COURT   => { :play => :pf_play_ch17_sun_court_breach,  :staged => [826],      :canon => [826],
                              :aliases => [:CH17_BREACH, :CH17_DC] },
       # 926's own event still plays the branching Prismfall::Cutscene.play(:WAR_CLIMAX) (013_Scenes_War_OnMap.rb,
       # four outcomes by :war_climax). This is Gemini's single-outcome version; it is not wired to the map.
       :WAR_CLIMAX       => { :play => :pf_play_ch19_war1_rethink,      :staged => [926],      :canon => [926],
                              :aliases => [:WAR1, :CH19_WAR] },
-      :CH21_ARCEUS      => { :play => :pf_play_ch21_arceus_rethink,    :staged => [285],      :canon => [491],
+      :CH21_ARCEUS      => { :play => :pf_play_ch21_arceus_rethink,    :staged => [491],      :canon => [491],
                              :aliases => [:CH21_FINALE, :THE_LIGHT] },
-      :RUIN_AURELIUS_DC => { :play => :play_ruin_aurelius_dc,          :staged => [186],      :canon => [491],
+      :RUIN_AURELIUS_DC => { :play => :play_ruin_aurelius_dc,          :staged => [491],      :canon => [491],
                              :aliases => [:RUIN_R7_AURELIUS, :RUIN_AURELIUS] },
+      :RUIN_AURELIUS_ARRIVAL   => { :play => :play_ruin_aurelius_arrival,   :staged => [491], :canon => [491],
+                                    :aliases => [:RUIN_R7_ARRIVAL] },
+      :RUIN_AURELIUS_CHALLENGE => { :play => :play_ruin_aurelius_challenge, :staged => [491], :canon => [491],
+                                    :aliases => [:RUIN_R7_CHALLENGE] },
       # Ch4 (021_Scenes_Ch4.rb): Gemini's wave 4b / 5a staging split into the script's beats, story/23's words.
```

## 4. Application Steps for Claude (Plugin Owner)
1. Replace the 7 scene method bodies in `plugins/Prismfall Cutscenes/017_AdvancedAnimations.rb` with the verified definitions in `017_restaged_canon_methods.rb` (and add `hide_map_events_by_name`, `play_ruin_aurelius_arrival`, `play_ruin_aurelius_challenge`, plus the two `:RUIN_AURELIUS_ARRIVAL` / `:RUIN_AURELIUS_CHALLENGE` cases in `pbRejuvCutscene`).
2. Apply the `SCENES` diff above to `plugins/Prismfall Cutscenes/016_Movies.rb` (leaves `:CH9_UNMASK` `[295]→[264]`, `:CH10_BRIDE_GROVE` `[525]→[708]`, and unwired `:CH13_FAULT` untouched).
3. Run `ruby -e 'RubyVM::InstructionSequence.compile(File.read("plugins/Prismfall Cutscenes/016_Movies.rb")); RubyVM::InstructionSequence.compile(File.read("plugins/Prismfall Cutscenes/017_AdvancedAnimations.rb"))'` and the cutscene selftest suite to confirm 0 regressions.
