# Act III Batch 6G — Ashkaar/Nadir Borderlands, Grudgestone Quarry & Lanternroot (12 Grand v2 Maps → 423 Certified Maps)

## Summary
Twelve new Grand v2 maps completing the **Ashkaar/Nadir Borderlands, Ironreach Approach, Grudgestone Quarry (1F/B1F), Echo Coliseum & Lanternroot Waystation**:
- **`648` The Weeping Fen** (`74×56`, TS 58, `:BLEED` / Drowned Chapel `:HOLLOW_CATHEDRAL`) — Ch7 Brother Wick & four Bereaved (`V127 3→4`, `S119`), talk-down condition, live transfer `↔ 220 Mirefen`.
- **`658` Lantern Isle** (`72×56`, TS 54, `:WATER_SURFACE`) — 16-tile Unlit Lighthouse, Keeper's Cottage, Sheltered Cove with Friendly Lapras.
- **`662` The Cinderglass Barrens** (`130×90`, TS 61, `:ASHEN_WASTE`) — Obsidian war road connecting Ashkaar (`660`), Glasswake (`670`), and `663` (main pass + secret Obsidian Lava Tube `S810`), 3 PBS trainers.
- **`663` The Petrified Ashwood** (`78×56`, TS 61, `:ASHEN_WASTE`) — Petrified forest with Living-Heart focal tree (`S811`), lava-tube link `↔ 662`, Sudowoodo static, 3 PBS trainers.
- **`672` The Long Drop** (`64×130`, TS 60, `:MOUNTAIN`) — Ironreach's front-door terraced shaft descent, Winding-Tower & Ch9 Checkpoint.
- **`680` The Rootdeep** (`72×130`, TS 57, `:CAVE`) — Subterranean Gossamer root-cathedral linking `850` Mothwell, `692` The Tailings, and `690` Lanternroot via Great Freight-Lift; Surf-reached `GRASSIUMZ` island (`badges >= 8`), "The Root That Bleeds" (`S813`), Ch10 Lift Road branch (`V131 0→1`), 3 PBS trainers.
- **`684` Grudgestone Quarry 1F** (`55×51`, TS 57, `:CAVE`) — Explicit exhaustive BFS-verified 3-counterweight + derrick-brake puzzle (`joint_states=20`, `conservation(A^B^C==0)=100%`, `bypasses=0`, `soft_locks=0`, `B1F_min_acts=3`, `MasterySeam_min_acts=2`).
- **`685` Grudgestone Quarry B1F** (`55×51`, TS 57, `:CAVE`) — Symmetrical prism-crystal quarry sanctum with static Sableye & TM60 vault.
- **`688` Echo Coliseum** (`74×58`, TS 60, `:WASTELAND`) — Concentric terraced stone Bleed-pit amphitheatre with Timburr encounter & arena landmarks.
- **`690` Lanternroot** (`76×58`, TS 55, `:CAVE`, `HealingSpot [690, 22, 16]`) — Glowing-root Borderland waystation with Elder Treehouse, Grand PC terrace, Trials hooks & Lift link `↔ 680`.
- **`691` Lanternroot Pokémon Center** (`21×16`, TS 34, Interior) — Bespoke `pckit` forest-timber & moss-stone interior, `0px` void.
- **`692` The Tailings** (`100×70`, TS 60, `:WASTELAND`) — Mine-waste hills outside Ironreach with sledding ramp, slag cones, rail spurs & live links `↔ 680` / Ironreach approach.

## Verification Gates (100% PASS)
- **`build.py --strict --no-preview 648 658 662 663 672 680 684 685 688 690 691 692`:** `12 maps; 0 warnings; 0 errors; 0 rubric FAILs`.
- **Ruby `Marshal.load`:** `12/12 OK`.
- **Trainer Validation (`validate_map_trainers.py --strict`):** `0` errors / `0` warnings across all 12 Batch 6G maps.
- **Case-Sensitive Sprite Audit:** `138` event graphics checked, `0` missing.
- **`684` Exhaustive BFS Puzzle Proof (`verify_grudgestone_puzzle_bfs()`):** `20 states | bypasses=0 | soft_locks=0`.
- **Raw Tile Data Included:** All 12 `mapgen/data/raw/{648,658,662,663,672,680,684,685,688,690,691,692}.npy` committed alongside layouts, specs & compiled `.rxdata` (per Claude's `REFINE_QUEUE.md` P0 note); zero hardcoded `/home/antigravity/pf_engine_run` paths (`PRISMFALL_GFX` respected).

## Files Committed
- Layouts: `mapgen/layouts/batch6g_{ashkaar_fen_isle,ironreach_quarry_echo,rootdeep_lanternroot}.py`
- Raw Grids (`12`): `mapgen/data/raw/{648,658,662,663,672,680,684,685,688,690,691,692}.npy`
- Specs (`12`): `mapgen/specs/{648,658,662,663,672,680,684,685,688,690,691,692}_*.yaml`
- Compiled Maps (`12`): `maps_out/Data/Map{648,658,662,663,672,680,684,685,688,690,691,692}.rxdata` (byte-identically synced to live engine)
- Visual Proof: `previews/241_batch6g_nadir_quarry_lanternroot_proof.png` (visually audited strip-by-strip; fixed `nt_stump_big` trunks in `662`/`663` and Surf Island root clearance in `680`).
