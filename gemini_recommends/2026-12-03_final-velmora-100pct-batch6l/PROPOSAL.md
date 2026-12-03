# Final Batch 6L Proposal — 100.0% Velmora World Completion (`469 → 477 / 477` Active Maps)

**Date:** 2026-12-03  
**Milestone:** **100.0% CERTIFIED VELMORA WORLD COMPLETION (`477 / 477` compiled active `Map*.rxdata` maps)**  
**Standard:** Pokémon Prismfall v2 Grand Map Architecture Standard (`prismfall-map-v2`)  
**Proof Sheet:** `previews/257_batch6l_final_velmora_100pct_proof.png` (`1280px` wide — 8 full-map overviews + 16 live 1:1 `512×384` camera viewports)

---

## 1. Executive Summary

Final Batch 6L completes the **final 8 active maps of Velmora**, uniting the Ossaria war side-road (`810`), Cogsworth's ceremonial foundry avenue (`811`), and the entire Chapter 18 Blind Road → Lightless Deep → Inverted Ward → Gloamwood Verge arc (`852`, `840`, `844`, `845`, `848`, `841`).

| Metric | Result |
| :--- | :--- |
| **Active Maps Built** | **8 / 8** (`469 → 477 / 477 = 100.0%` Velmora completion!) |
| **`build.py --strict --no-preview`** | **`8 maps; 0 warnings`**, **`GATE ok`** on all 3 gated maps (`841`, `844`, `845`) |
| **Ruby `Marshal.load`** | **`8 / 8 OK`** |
| **`tools/validate_map_trainers.py --strict`** | **`16 battle reference(s) in 8 map(s): 0 error(s), 0 warning(s)`** |
| **Raw `.npy` Persistence** | **`8 / 8`** saved in `mapgen/data/raw/{810,811,840,841,844,845,848,852}.npy` |
| **Sprite & Fog Verification (Repo + Engine)** | **`47` unique sprites + all fogs verified (`0` missing in live engine `Graphics/`, `46/47` in repo + stock `Followers/PECHARUNT`)** |
| **Exact Neighbor Arrival Tiles** | **`7 / 7`** exact inbound coordinates passable, clear & BFS-reachable |
| **Pure-Model BFS Puzzle Proofs** | **`3 / 3`** gated dungeons/checkpoints (`844`, `845`, `841`) exhaustively proved (`0` bypasses, `0` soft-locks) |
| **Switch Allocation** | Strictly **`S908..S922`** (`0` collisions against `design/FLAGS.md` and all existing specs ending at `S907`) |
| **Guardrails** | `0` hardcoded `pf_engine_run`, `0` `nt_stump_big`, `0` touched Claude-owned paths |

---

## 2. Layout Scripts & Map Roster

### Part A — `mapgen/layouts/batch6l_dry_tide_smokestack.py` (`810` & `811`)

| ID | Map Name | Size | TS | Field | Inbound Guarantees | Live Outbound Connections | Key Landmarks, Trials, Secrets & Trainers |
| :-: | :--- | :-: | :-: | :--- | :--- | :--- | :--- |
| **810** | **The Dry Tide** | `96×60` | `60` | `:DESERT` | `200` → **`(40, 15)`** `dir=4` | E `(95, 13..17)` → `200` `(2, 21, right)`; W `(0, 28..32)` → `930` `(42, 17, left)` | 5–6 row Ossaria sandstone mesas (`sdc5_l6`/`sdc6_l6`, matching `773`/`780`), rippled shell pavements, **Stranded Ancient Ship's Ribs** (`pf_whalebone` + `pf_anchor` + wrecked hulls), **Sand-Sunk Caravan** w/ hidden Mega Stone **`GARCHOMPITE`** (`badges >= 15`), **Night-Tide Listening Cove** secret (`pf_hush_ripple`, `S908`), war-state Bone-Carters (`V122`/`V140`), Free Heal; Trainers: `[WELL_KEEPER, Nasim]`, `[EMBALMER, Thessaly]`, `[ASHKAAR_SOLDIER_F, Soldier]` |
| **811** | **The Smokestack Parade** | `120×64` | `61` | `:FACTORY` | `801` → **`(4, 32)`** `dir=6`; `400` → **`(60, 62)`** `dir=8` | W `(0, 30..34)` → `801` `(81, 26, left)`; S `(58..62, 63)` → `400` `(11, 2, down)` | 5–6 row brick/slag cliffs (`cvA5_l6`/`cvA6_l6`/`qy5_l6`), molten & soot quench trenches bridged by iron catwalks, **9 Numbered Industrial Foundry Smokestacks** (`wh_a`/`wh_e` red-brick foundries + `lm_mast`/`gt_tower`/`lm_pylon`/`hb_crane`, Stacks 1–8 billowing `fw_smoke_a/w`; **Stack 9 cold & smokeless!**), **3 Shift-Clock Towers** (`lm_clock` + `pf_meridian_mandate_arch`), Secret **"Stack 9 has no furnace under it"** (`S909`), hidden Z-Crystal **`POISONIUMZ`** (`badges >= 14`), Free Heal; Trainers: `[FOREMAN, Dunmore]`, `[GILDER_AUTOMATON, Terrace Warden]`, `[MERIDIAN_DIRECTORATE, Kade]` |

### Part B — `mapgen/layouts/batch6l_throat_blindwater_deep.py` (`852`, `840`, `844`, `845`)

| ID | Map Name | Size | TS | Field | Inbound Guarantees | Live Outbound Connections | Key Landmarks, Story, Secrets & Trainers |
| :-: | :--- | :-: | :-: | :--- | :--- | :--- | :--- |
| **852** | **The Throat** | `64×92` | `57` | `:NEW_MOON` | `420` → **`(32, 2)`** `dir=2` | N `(30..34, 0)` → `420` `(11, 65, up)`; S `(30..34, 91)` → `840` `(4, 24, right)` | Reverse river mouth swallowing Underveil's black river (`prismfall_cave` fog), **Ch18 Opening Beat** (`S222` `CORVIN_FREED` Corvin at gate OR Wenlow's satchel & note, `S910`), **Echo-Ledge** + **Ch18 Glassfall Sliver #1** (`S911`), Secret **Air-Pocket Smugglers' Chapel** (`S912`), Lost Sump Miner Rest Camp; Trainers: `[MOON_BROKER, Silas]`, `[LANTERN_ACOLYTE, Osric]` |
| **840** | **The Blindwater** | `72×64` | `57` | `:CAVE` | `850` → **`(64, 24)`** `dir=4` | E `(71, 22..26)` → `850` `(2, 23, right)`; W `(0, 22..26)` → `852` `(32, 88, up)`; N `(34..37, 6)` → `844` `(22, 36, up)`; SW `(14..16, 56)` → `848` `(18, 26, up)` | Vast pitch-black Surfable subterranean lake spanned by gnarled **Gossamer Root-Arches**, anchored stone dock quays & Mothwell lantern-buoys, Surf **Dry Island** holding **Ch18 Glassfall Sliver #2** (`S913`), Secret **Side Channel under Lumen's Foundations** (`S914`, brass piers!), Singing Boatman Rest Camp; Trainers: `[HARPOONER, Sten]`, `[LAMP_RUNNER, Tansy]`, `[WARDGUARD, Aldous]` |
| **844** | **Lightless Deep 1F** | `44×40` | `57` | `:DARK_CRYSTAL` | `840` → `(22, 36)` `dir=8`; `845` → `(22, 9)` `dir=2` | S `(20..24, 38)` → `840` `(35, 9, down)`; N `(20..23, 6)` → `845` `(18, 30, up)` | Glowing pink/violet crystal gallery (`prismfall_spores`), **Mother Gutter** first-thrall Ch18 beat (`V139 == 0 → 1`), **12 bewitched Moon Market thralls** (swap to freed/weeping after `S150`), **Ancient Loyal Three & Gossamer Ogre Mural** (`S917`), **Ogerpon** (`S223`), **Corvin Hangout *Rounds*** (`S222` & `S150`, `S918`), BFS-proven 2-Seal Crystal-Tendril Puzzle (`S915`, `S916`, `GATE ok`!) |
| **845** | **Lightless Deep B1F** | `36×34` | `57` | `:NEW_MOON` | `844` → `(18, 30)` `dir=8` | S `(16..19, 32)` → `844` `(22, 9, down)` | Sunken peach-blossom crystal dais ringed by glowing moat & **10 bewitched thralls** (**22 thralls total** across `844+845`, all freeing on `S150`), BFS-proven Sanctum Peach-Chain Seal (`S919`, `GATE ok`!), **PECHARUNT BOSS** (`Followers/PECHARUNT`, `V139 == 1 → 2`, `Prismfall::Bosses.wild_battle(:PECHARUNT_DEEP)`, sets `S150 = true` & `V139 = 2`, dims cavern tone!), & Postgame Trial **`PG_MOCHI_SHELL`** (`TRIAL_EVENTS.yaml`) |

### Part C — `mapgen/layouts/batch6l_inverted_ward_gloamwood.py` (`848` & `841`)

| ID | Map Name | Size | TS | Field | Inbound Guarantees | Live Outbound Connections | Key Landmarks, Story, Trials & Trainers |
| :-: | :--- | :-: | :-: | :--- | :--- | :--- | :--- |
| **848** | **The Inverted Ward** | `36×30` | `60` | `:INVERSE` | `840` → `(18, 26)` `dir=8` | S `(16..19, 28)` → `840` `(15, 54, up)` | Upside-down Choir hospital (`prismfall_glass`), floor-planted brass chandeliers (`mn_chandelier`, `lm_chand`), downward-burning lamps (`pf_g14_candle`), mirrored white-sheeted cubicles, **Choir Nurse's Echo**, **Bed Nine** (Cantor Ines ledger + Canon **`TM92` Trick Room**, `S921`), **Ch18 Glassfall Sliver #3** (`S920`); Trainers: `[CANTOR, Anselm]`, `[REFLECTION, ???]` |
| **841** | **The Gloamwood Verge** | `72×84` | `55` | `:SILKWOOD` | `850` → **`(4, 24)`** `dir=6`; `440` → **`(70, 65)`** `dir=4` | W `(0, 22..26)` → `850` `(71, 23, left)`; E `(71, 63..67)` → `440` `(2, 39, right)` | Underground river rising back into twilight light beside first lantern-flowers, 1:2:3 overlapping twilight canopy, 5-row mossy cliffs (`sh5_l6`/`rw5_l6`), Meridian survey flags (`pf_neutrality_notice`, `pf_consent_banner`), **Ch18 Thornguard Checkpoint** (airtight 6-tile `pf_silk_wall` barrier `GATE ok`!, **`[THORNGUARD, Captain Rowe]`** battle + **Celestine** unweaving barrier, `S166 = true`, `V139 = 3`), Trial 1 **`GALLADITE`** at moss-grown Knight's Barrow (`badges >= 16`), Trial 2 **`PG_STONE_NORTH`** (Elowen North Border Stone), Secret **"One Hour Later"** sundial clearing (`S922`); Trainers: `[THORNWATCH, Brome]`, `[MERIDIAN_DIRECTORATE, Mallory]` |

---

## 3. Switch & Variable Registry (`S908..S922`, Zero Collisions)

### Canonical Story / Quest Flags Reused (`design/FLAGS.md`)
- `S150` (`CH18_PECHARUNT_DONE`), `S160` (`POSTGAME`), `S166` (`THORNGUARD_GLOAMING`), `S222` (`CORVIN_FREED`), `S223` (`OGERPON_TRUSTED`), `S270` (`PG_LEGENDS_BOARD_OPEN`), `S301` (`PUZZLE_SKIP`)
- `V122` (`WAR_STATE`), `V139` (`CH18_STEP`), `V140` (`CH19_STEP`)

### New Local Map Switches (`S908..S922` — Batch 6K ended at `S907`)
| Switch | Map | Purpose |
| :-: | :-: | :--- |
| `S908` | `810` | Canon Secret: Night-Tide Listening Cove (`PEARLSTRING` + `SOFTSAND`) |
| `S909` | `811` | Canon Secret: Smokeless Stack 9 Hollow Base (`METALCOAT` + `MAXELIXIR`) |
| `S910` | `852` | Ch18 Throat Gate Opening Beat (Corvin `S222` or Wenlow satchel inspected) |
| `S911` | `852` | Ch18 Glassfall Sliver #1 at the Echo-Ledge |
| `S912` | `852` | Canon Secret: Air-Pocket Smugglers' Chapel reliquary (`BLACKGLASSES` + `FULLRESTORE`) |
| `S913` | `840` | Ch18 Glassfall Sliver #2 on central Surf Dry Island |
| `S914` | `840` | Canon Secret: Side Channel looping under Lumen's brass foundations (`MAGNET` + `MAXPOTION`) |
| `S915` | `844` | Lightless Deep 1F West Crystal-Vine Valve A (lowers Barrier A) |
| `S916` | `844` | Lightless Deep 1F East Crystal-Vine Valve B (lowers North Seal B) |
| `S917` | `844` | Ancient Crystal Mural (Loyal Three & Gossamer Ogre truth) read |
| `S918` | `844` | Corvin Hangout *Rounds* at Deep Mouth (post-`S150`) |
| `S919` | `845` | Lightless Deep B1F Sweetrot Chain Anchor (unseals Central Sanctum Dais) |
| `S920` | `848` | Ch18 Glassfall Sliver #3 on the Inverted Ward's ceiling-as-floor |
| `S921` | `848` | Bed Nine (Cantor Ines Choir ledger + `TM92` Trick Room) |
| `S922` | `841` | Canon Secret: "One Hour Later" Twilight Sundial Clearing (`DUSKSTONE` + `SPELLTAG`) |

---

## 4. Verification Summary

- **`build.py --strict --no-preview 810 811 840 841 844 845 848 852`:** `8 maps; 0 warnings`
  - `GATE ok   841 Gloamwood Verge Thornguard Thorn Barrier: shut (2423 cells reachable from [[4, 24]], none on the sealed side)`
  - `GATE ok   844 Lightless Deep 1F Crystal-Tendril Seal: shut (228 cells reachable from [[22, 36]], none on the sealed side)`
  - `GATE ok   845 Lightless Deep B1F Peach-Chain Sanctum Seal: shut (444 cells reachable from [[18, 30]], none on the sealed side)`
- **Ruby `Marshal.load`:** `8/8 OK`
- **`tools/validate_map_trainers.py --strict`:** `16 battle reference(s) in 8 map(s): 0 error(s), 0 warning(s)`
- **Sprites & Fogs (`graphics/` & live engine `Graphics/`):** `47` unique character/prop sprites + all fogs verified (`0` missing in live engine `Graphics/`, `46/47` in repo + stock `Followers/PECHARUNT`).
- **Total Certified Active Maps (`maps_out/Data/Map*.rxdata`):** **`477 / 477 = 100.0%` VELMORA WORLD COMPLETION!**
