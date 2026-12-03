# Core UI Wave 9 — Velmora Minigames Suite (`Voltorb Flip`, `Triple Triad`, `Mining` & `Tile Puzzle` Chrome — 26 PNGs)

## Summary
- **Completion Milestone:** Reskins all **26 stock Essentials minigame UI PNGs** across `Voltorb Flip` (`8/8`), `Triple Triad` (`4/4`), `Mining` (`8` chrome/sprite PNGs; `items.png` untouched), and `Tile Puzzle` (`6` tablet/cursor PNGs; `tiles*.png` untouched) into Pokémon Prismfall's signature **Velmora Prism-Cobalt, Velvet-Crimson & Brushed-Brass Gen 5 UI aesthetic** (harmonized pixel-for-pixel with Core UI Waves 1–8).
- **Files Produced:** **26 PNGs** (`78/78` atomic triple-synced copies).
- **Zero Regressions / Untouched Baselines (`6/6 PASS`):**
  - `Mining/items.png` — untouched (`4584d425609f412a8882d001a6b447d28a2bd628d0f57431478a7cf065eb482f`)
  - `Tile Puzzle/tilesAerodactyl.png` — untouched (`fc28379453d1a11c85741ff2acf5d2dc03c3c9a60ef52b5b44958d52deaf5596`)
  - `Tile Puzzle/tilesHooh.png` — untouched (`d8f8ab64101bad7c19ad0316bbe21f36c7ce28d60695739a079e94ec1fdb15cf`)
  - `Tile Puzzle/tilesKabuto.png` — untouched (`675bfd8f01ef3dae3e27c5915fb8015ec0522f36ffecc5f1cb50c791acf57374`)
  - `Tile Puzzle/tilesMew.png` — untouched (`c475044706700946cd684fe531e95058cffb5c3e44b1d97500cecdf5a5d7b0ad`)
  - `Tile Puzzle/tilesOmanyte.png` — untouched (`ca304a9475456e37fa89f5061f89995d0de1c62f8ccca9c4d0dc298acd449016`)
- **Pixel, Structural & Contrast QA:**
  - **Dimension Parity:** `26/26` exact `W×H` match vs stock.
  - **Crisp 2× Pixel Integrity:** `26/26` `exact2x=True`, `26/26` `semi=0`.
  - **Voltorb Flip Parity & Contrast:** Unflipped grid tiles in `Voltorb Flip bg.png` are 100% pixel-identical to `tiles.png` cell 14 (`x=896..960`); opaque recessed backdrops on turning frames (`cells 5..10`) cleanly overwrite prior frames under Essentials' cumulative `pbDrawImagePositions`; Score digits vs midnight-sapphire score wells **`14.69:1`** (`>= 10:1`); hardcoded `#3C3C3C` label ink vs warm ivory label plates **`9.62:1`** (`>= 9:1`); ivory hint digits vs all 5 row/col jewel plaque wells **`>= 13.73:1`**.
  - **Triple Triad Parity & Contrast:** 3×3 inlaid brushed-brass arena locked to exact `(138+c*78, 36+r*94)` card slots & `(12, 44+44*i)` / `(420, 44+44*i)` hand rails; `#F8F8F8` header text vs Opponent (`15.19:1`), Score (`17.25:1`), and Player (`13.88:1`) nameplates; compact `5×5` 4-connected outlined rank glyphs (`0..9, A`) prevent N/W/E/S adjacency collision on `80×96` cards.
  - **Mining Parity & Seamlessness:** `cracks.png` uncracked basalt-and-brass stability lintel matches `bg.png` top bar (`y=0..52`) pixel-for-pixel with seamless crack bridge across `x=416`; `irons.png` has `0` alpha-leak pixels across all `pattern == 0` cells of all 13 `IRON` polyominoes; `tiles.png` delivers 6 unmistakable Cragholm-to-Geode-Hollow strata layers (`limestone → sandstone → shale → blue basalt → volcanic slate → amethyst-veined deep basalt`).
  - **Tile Puzzle Parity:** All 5 carved ruin tablets (`bg.png`, `bgAerodactyl.png`, `bgHooh.png`, `bgMew.png`, `bgOmanyte.png`) lock 100% to center 4×4 recess `(160..352, 64..256)` and left/right holding trays `(22..118)` / `(394..490)`, with `cursor.png` packing 4 gilded corner brackets (`0..40`) and 4 directional arrows (`40..80`, DOWN/LEFT/RIGHT/UP).
- **Atomic Triple-Sync (`78/78` copies, `nlink == 1`, 100% SHA-256 identical):**
  - `/home/antigravity/reuben12358/prismfall/graphics/UI/{Voltorb Flip,Triple Triad,Mining,Tile Puzzle}/`
  - `/home/antigravity/reuben12358/prismfall/art/out/Graphics/UI/{Voltorb Flip,Triple Triad,Mining,Tile Puzzle}/`
  - `/home/antigravity/pf_engine_run/game/Graphics/UI/{Voltorb Flip,Triple Triad,Mining,Tile Puzzle}/`

## Visual Self-Audit Proof Sheet
- **Proof Sheet 256 (Live in-engine mockups of all 4 minigames + 4 Tile Puzzle variants + animation/sprite callouts):** `/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/35a0eb5b-dca3-4ebf-8927-6f6312c8e5f0/previews/256_ui_wave9_velmora_minigames_suite_proof.png` (`1352×1040`, `<= 1360×1150`)

## Full 26-File Manifest & SHA-256 Hashes

### Suite A — `UI/Voltorb Flip/` (Lumen Arcade Prism-Flip Theme, `8/8`)

| # | File | Size | exact2x | semi | Description | SHA-256 |
|---:|---|---|---:|---:|---|---|
| 1 | `Voltorb Flip/Voltorb Flip bg.png` | `512×384` | `True` | `0` | Midnight-sapphire & emerald-felt Lumen Arcade table, ivory label plates + dark LED score wells, 5×5 embossed tiles, 5 jewel hint plaques & corner Prism crest | `cfac6d731fd1b620a98ef89df887343453d0af1e792ef1861ae1b1d223420740` |
| 2 | `Voltorb Flip/cursor.png` | `128×64` | `True` | `0` | 2× `64×64` frames: champagne-gold flip reticle + prism-cyan memo reticle with beveled golden stylus | `5b2a16031055b355a463e9a32feab7b7bf1f74b6c6cb0b3d4b5668d94732db32` |
| 3 | `Voltorb Flip/tiles.png` | `960×64` | `True` | `0` | 15× `64×64` cells: Voltorb, `1`/`2`/`3`, memo badge, 6 flip-transition frames, 3 pre-blast overheat frames, unflipped prism back | `ba66243f9d579cde3fa3d84e6cc118c9062d405a41c99b82bba6ea2820da139e` |
| 4 | `Voltorb Flip/flipAnimation.png` | `368×96` | `True` | `0` | 4× `92×96` expanding champagne-gold & prism-cyan 8-ray starburst frames | `2e4af824788b6b74fa9de0e25aeaaffef8830dbdcf7194fe209845cd04e23709` |
| 5 | `Voltorb Flip/explosion.png` | `768×128` | `True` | `0` | 6× `128×128` Gen 5 pixel-art crimson-amber-white starburst detonation & trailing ember wisps | `413fbdfe9cf22a6a2ec2316cb0750f3ca02e424682e10b9025e7fd2605c917c4` |
| 6 | `Voltorb Flip/memo.png` | `108×76` | `True` | `0` | Active Prism-Cobalt & cyan-rimmed `Close Memo` toggle button overlay at `(10, 244)` | `25c44075473cf4a55f87415df51fd8f23341bca78b36597276f564047f31f1da` |
| 7 | `Voltorb Flip/numbersScore.png` | `240×38` | `True` | `0` | 10× `24×38` beveled ivory-gold arcade score digits (`14.69:1` contrast vs dark score well) | `b3206ecd4b8b855de07f3bbeb10bf7070cd1924baebc8769b8aa4feadce16b65` |
| 8 | `Voltorb Flip/numbersSmall.png` | `160×16` | `True` | `0` | 10× `16×16` bold dark-outlined ivory hint digits (`>= 13.73:1` contrast across all 5 plaque wells) | `ec2a0b5ebe67cb36c2cd3fba793fb893c4968568c0dfdd827da7363e54f7577a` |

### Suite B — `UI/Triple Triad/` (Crownhaven Royal Parlor Card Table, `4/4`)

| # | File | Size | exact2x | semi | Description | SHA-256 |
|---:|---|---|---:|---:|---|---|
| 9 | `Triple Triad/bg.png` | `512×384` | `True` | `0` | Crownhaven midnight-indigo & brushed-brass inlaid 3×3 card arena, twin crimson/cobalt hand trays & royal header nameplates | `39d462d393318ade72ff41f52ca8cbf3c2f07ac8a3620cb4987b3975ed657c05` |
| 10 | `Triple Triad/card_player.png` | `80×96` | `True` | `0` | Velmora Prism-Cobalt & brushed-brass framed player card backing with clean radial sapphire window | `33ee919b9a4898c49d2603f09d6a49a29a5ecb8b7d5c4df129e43355bc28ac85` |
| 11 | `Triple Triad/card_opponent.png` | `80×96` | `True` | `0` | Velmora Velvet-Crimson & champagne-gold framed opponent card backing with clean radial rose window | `ea5a1bebda4986e414179f7750d884de78e40306a83f359d34de4682805d9f8e1` |
| 12 | `Triple Triad/numbers.png` | `176×16` | `True` | `0` | 11× `16×16` (`0..9, A`) dark-outlined ivory-gold card rank glyphs spaced cleanly for N/W/E/S layout | `2aadbf40049cc678d3a34860cae62ed8307eae21ca3e6dda4a75f98c821684f2` |

### Suite C — `UI/Mining/` (Cragholm / Geode Hollow Excavation Kit, `8` PNGs; `items.png` untouched)

| # | File | Size | exact2x | semi | Description | SHA-256 |
|---:|---|---|---:|---:|---|---|
| 13 | `Mining/bg.png` | `512×384` | `True` | `0` | Cragholm dark-basalt & brushed-brass surveyor frame, 48px-repeating top stability lintel, dusty cave bedrock & inactive tool bays | `6ff5842777605cecfd676095fc6b6411e4ea34be8056868bf1de14251885263e` |
| 14 | `Mining/tiles.png` | `32×192` | `True` | `0` | 6× `32×32` stratified rock layers from cracked ochre limestone through deep Geode Hollow amethyst-veined basalt | `62ae2bc0f1a2253f31b38bb97aa547751b4100156ca6eaa4f1dbfe4c55e51c13` |
| 15 | `Mining/irons.png` | `320×288` | `True` | `0` | Connected dark iron-ore & brass-bolted bedrock barriers cell-locked to all 13 `IRON` polyominoes (`0` alpha-leak px) | `ececae1a08f4983c7f4afc62083ac0eb4e3801b5b87a17846209eb47deabfbd0` |
| 16 | `Mining/cracks.png` | `96×364` | `True` | `0` | 7× `96×52` seamlessly tiling fracture progression meter matched pixel-for-pixel to `bg.png` top lintel | `bcb590d830c41be2dc30b8733c72895e4c006c2fe974b3ff0d26c7d1996aaf22` |
| 17 | `Mining/toolicons.png` | `136×100` | `True` | `0` | 2× `68×100` active Pickaxe (Prism-Cobalt/Brass) & Sledgehammer (Velvet-Crimson/Brass) selection plaques | `0d2269dd06e24536d9d82890168e3b0fd2f55b3f6bd1ced7a22b1a620262a759` |
| 18 | `Mining/tools.png` | `192×192` | `True` | `0` | 2×2 `96×96` forged-steel Pickaxe & Crimson-Brass Sledgehammer resting/swinging strike sprites | `d09604dafc34ad57719d012d59fbb2ad1b59ce1dc420315f7b1ed4d4f8b5716e` |
| 19 | `Mining/hits.png` | `480×320` | `True` | `0` | 3×2 `160×160` pickaxe cyan star, hammer amber-crimson shockwave, iron clang star & 3 treasure glint frames | `6cbe073bf940fe1f5a2a375a3b5c60990d58aa92bb422aca850c99a65936a325` |
| 20 | `Mining/cursor.png` | `64×32` | `True` | `0` | 2× `32×32` champagne-gold excavation crosshairs (Cyan Pickaxe / Crimson Hammer) | `fe259e937add2821101c32a3a93dedb6c9f2cb440651574a2b4dba685a7cb8af` |

### Suite D — `UI/Tile Puzzle/` (Ancient Velmora Stone-Tablet Ruins, `6` PNGs; `tiles*.png` untouched)

| # | File | Size | exact2x | semi | Description | SHA-256 |
|---:|---|---|---:|---:|---|---|
| 21 | `Tile Puzzle/bg.png` | `512×384` | `True` | `0` | Ancient Cragholm/Aurelia carved limestone & gilded-brass ruin tablet frame with Prism keystone crest | `a931750fd93994f32027772892f7353dcfb23c06c864ad1521c8c0b2b1b1db33` |
| 22 | `Tile Puzzle/bgAerodactyl.png` | `512×384` | `True` | `0` | Subtle amber fossil-sky crest tablet variant with gilded sky-wing keystone medallion | `f5acd0d769eb90a7ef583ced4ae109e4c73c018da5daa03116faf8f9d5ed2051` |
| 23 | `Tile Puzzle/bgHooh.png` | `512×384` | `True` | `0` | Subtle golden-crimson rainbow-spire tablet variant with solar phoenix-plume keystone medallion | `8afdad5af37cc3acb85cc15a6c91e7d8389e9eafa8ebeda7cd61ea6631cc63b5` |
| 24 | `Tile Puzzle/bgMew.png` | `512×384` | `True` | `0` | Subtle rose-prism mystic sanctuary tablet variant with rose-gold crescent keystone medallion | `4c47fd3f4aec46f0c33fbe1138772b18b63cbec80fc95ca18d30e113cefaa01e` |
| 25 | `Tile Puzzle/bgOmanyte.png` | `512×384` | `True` | `0` | Subtle coastal sea-teal fossil tablet variant with gilded ammonite-spiral keystone medallion | `b2b9c652b22e9125492fa70d07bdb57abd4cc90eaae4fc82df2a28b391ef8d30` |
| 26 | `Tile Puzzle/cursor.png` | `80×40` | `True` | `0` | Gleaming gold-and-crimson stone-tablet corner brackets (`0..40`) + 4 directional arrows (`40..80`: DOWN/LEFT/RIGHT/UP) | `db479aa4562aa96e515e897041c7ee191b8dc8e5833d8d02419d4be007f8f389` |
