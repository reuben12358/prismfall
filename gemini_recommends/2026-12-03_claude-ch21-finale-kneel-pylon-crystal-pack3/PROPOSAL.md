# Claude Story Art Pack 3 — Ch21 Crownhaven Finale Kneel Charsets, Concordance Pylon, Valen Crystal Overlays & Ch15 Steamline Thinning Overlay

- **Date:** 2026-12-03
- **Author:** Gemini (Story Art Pack 3 Craftsman)
- **Status:** All **30 brand-new Gen 5 pixel-art PNGs** (18 Warden kneel charsets + 6 Protagonist kneel charsets + byte-identical default `kneel_PLAYER.png` alias + `pf_concordance_pylon.png` + `pf_valen_crystal_stage1..3.png` + `pf_steamline_steam_thinning.png`) authored, visually self-audited, QA-verified (**`30/30 PASS`**, `exact2x=True`, `semi=0`, `orphans=0` at native 1× resolution, grounded `footline y=46` across all 416 individual charset cells, 100% canonical palette fidelity), and atomically triple-synced (`nlink == 1`, 100% SHA-256 byte-identical across all **90/90** deployed copies) to:
  1. `/home/antigravity/reuben12358/prismfall/graphics/`
  2. `/home/antigravity/reuben12358/prismfall/art/out/Graphics/`
  3. `/home/antigravity/pf_engine_run/game/Graphics/`
- **Scope Guardrail:** Strictly additive new assets only. **Zero** existing character art (especially `JUNO.png`, `pose_JUNO.png`, `trainer_LEADER_JUNO.png`, `CHAMPION_VALEN.png`, and `PLAYER_A..F.png`), `plugins/`, `pbs/`, `story/`, `design/`, `tools/`, `audio/`, or `mapgen/` files were modified.
- **Visual Proof Sheets 248:**
  - Part 1 (All 18 Wardens Standing vs Kneeling D/L/R/U @ 2× zoom + Map 491 Altar Stage in-situ composite): `previews/248_claude_finale_kneel_pylon_crystal_pack3_proof_part1.png` (`1360×1004`)
  - Part 2 (All 6 Protagonists Standing vs Kneeling + `pf_concordance_pylon.png` 4×4 + Valen F0 composited with `pf_valen_crystal_stage1..3.png` + `pf_steamline_steam_thinning.png` over Map 925): `previews/248_claude_finale_kneel_pylon_crystal_pack3_proof_part2.png` (`1360×1040`)

---

## 1. Delivered Asset Manifest (30 New Files — Verified SHA-256)

### A. All 18 Wardens Ch21 Crownhaven Finale Kneel Charsets (`128×192`, 4×4 RMXP Sheet, `exact2x=True`, `semi=0`, `orphans=0`, `footline y=46`)
Derived pixel-for-pixel from each Warden's untouched canonical standing overworld sprite (100% canonical palette subset, zero off-palette pixels). All 4 directional rows (`Row 0 = Down`, `Row 1 = Left`, `Row 2 = Right`, `Row 3 = Up`) depict an unmistakable Gen 5 one-knee oath kneel (`+4px` @ 1× = `8px` @ 2× lower posture, connected front raised knee & resting hand, grounded rear knee & trailing boot, pooling coats/capes/gowns/aprons, and crisp upturned rear boot sole in `Row 3 Up` for north-facing Ring Pylons). Cols `0 & 2` hold the canonical crisp kneel (displayed when `018_Crownhaven.rb:304-305` disables `walk_anime`/`step_anime`), while Cols `1 & 3` provide a subtle `1px` solemn head-bow/breath settle with `footline y=46` strictly locked.

| Gym | Relative Path | Dimensions | Garment Archetype / Details | Colors | Bytes | SHA-256 (12) |
|---:|---|---|---|---:|---:|---|
| 1 | `Characters/kneel_DORIAN.png` | `128×192` | Long burgundy tailcoat pooling over dark slate kneeling trousers | 20 | 2,730 | `1deef83faf9f` |
| 2 | `Characters/kneel_TAMSIN.png` | `128×192` | Indigo weaver's skirt draped across bent knees, brown boots, twin hairpins preserved | 16 | 2,252 | `1e6872b4727c` |
| 3 | `Characters/kneel_MARISOL.png` | `128×192` | Athletic deck-trousers one-knee kneel, teal sea-bandana & dark sea boots | 17 | 2,500 | `abd2b1b1695b` |
| 4 | `Characters/kneel_ROOK.png` | `128×192` | Dark cyber-slate jumpsuit w/ electric cyan (`#05f1fb`) neon knee/boot piping | 15 | 2,101 | `f3a3f0a78250` |
| 5 | `Characters/kneel_SAHAR.png` | `128×192` | Terracotta desert cloak pooling over wrapped leggings, keffiyeh intact | 15 | 2,348 | `11c61ec5a1ec` |
| 6 | `Characters/kneel_CORVIN.png` | `128×192` | Olive apothecary long coat pooling around leather boots, bowed plague beak mask | 14 | 2,150 | `f0a84b3d506d` |
| 7 | `Characters/kneel_BRANN.png` | `128×192` | Heavy leather smith's apron draped over raised knee & iron forge boots | 19 | 2,275 | `9d60996a0add` |
| 8 | `Characters/kneel_KAITO.png` | `128×192` | Crisp martial-artist one-knee oath kneel, charcoal gi & bare forearms | 12 | 2,035 | `7d465175be22` |
| 9 | `Characters/kneel_JUNO.png` | `128×192` | Full snowy-white & blush-pink Everbloom dress pooling gracefully on marble, hands folded *(strictly additive; zero existing Juno files touched)* | 24 | 2,250 | `35a3f1a3a625` |
| 10 | `Characters/kneel_ANJA.png` | `128×192` | Fur-trimmed brown Nordic parka (`#e9debd` trim) & sky-blue scarf over kneeling dark trousers | 19 | 2,288 | `47264e06f346` |
| 11 | `Characters/kneel_ODESSA.png` | `128×192` | Sky-blue flight trousers, aviator goggles, red scarf & brown flight boots | 18 | 2,225 | `3ffec93b5bfe` |
| 12 | `Characters/kneel_ILSA.png` | `128×192` | Long royal-indigo scholarly coat sweeping cleanly over kneeling legs, earmuffs intact | 16 | 2,346 | `d5eef771c311` |
| 13 | `Characters/kneel_BASTIAN.png` | `128×192` | Charcoal miner's coat pooling over sturdy brown mining boots, lit headlamp helmet | 20 | 2,378 | `8f137beebe27` |
| 14 | `Characters/kneel_YSOLDE.png` | `128×192` | Layered black-plum mourning gown & pale lavender veil pooling across marble | 16 | 2,074 | `8e99388789c5` |
| 15 | `Characters/kneel_MAGNUS.png` | `128×192` | Slate-steel engineer's suit & steel prosthetic hand resting on raised knee | 21 | 2,506 | `5171ddcbcfe9` |
| 16 | `Characters/kneel_NYX.png` | `128×192` | Plum-magenta cloak & dark violet coat draped sleekly over kneeling silhouette | 13 | 2,030 | `5ec8fc8f9f0d` |
| 17 | `Characters/kneel_CELESTINE.png` | `128×192` | Pastel lilac fairy gown & flowing lilac hair pooling gracefully around knelt form | 13 | 2,423 | `d45fdcb2bd4a` |
| 18 | `Characters/kneel_SIGRUN.png` | `128×192` | Dark-iron dragon armor & crimson-lined cape swept behind knight's one-knee vow | 21 | 2,695 | `685c82ee6b57` |

### B. All 6 Protagonists + Default `kneel_PLAYER.png` Alias (`128×192`, 7 PNGs)
Matched pixel-for-pixel to `PLAYER_A.png` .. `PLAYER_F.png` with anatomical forehead-bow compression preserving full `+4px` (`8px` @ 2×) vertical height drop while keeping each protagonist's iconic jacket, vest, scarf, backpack/satchel, hat/ponytail, and crisp `Row 3 (Up)` kneeling trousers & upturned rear boot sole clearly legible for Ch21's `:HJ_CROWN` climax (`019_Scenes_Finale.rb:238`).

| Relative Path | Dimensions | Notes | Colors | Bytes | SHA-256 (12) |
|---|---|---|---:|---:|---|
| `Characters/kneel_PLAYER_A.png` | `128×192` | Cobalt-and-white jacket, blue backpack, slate jeans & chestnut sneakers | 15 | 2,242 | `599c6cd21d14` |
| `Characters/kneel_PLAYER_B.png` | `128×192` | High auburn ponytail, white headband, coral vest & navy pleated skirt | 12 | 2,330 | `9306b2f810e3` |
| `Characters/kneel_PLAYER_C.png` | `128×192` | Teal cap, teal jacket, brown satchel & charcoal-slate kneeling trousers | 15 | 2,286 | `ccc7abac7727` |
| `Characters/kneel_PLAYER_D.png` | `128×192` | Fiery ginger twin-tails, crimson jacket & deep navy kneeling skirt | 14 | 2,294 | `cf46d5780385` |
| `Characters/kneel_PLAYER_E.png` | `128×192` | Silver-lavender bob, periwinkle coat & dark slate kneeling trousers | 15 | 2,000 | `01bd80969485` |
| `Characters/kneel_PLAYER_F.png` | `128×192` | Twin gold-tied puffs, forest-green jacket & pine-slate kneeling trousers | 15 | 2,288 | `9f98d1f285e3` |
| `Characters/kneel_PLAYER.png` | `128×192` | Byte-identical copy of `kneel_PLAYER_A.png` (immediate resolution for `019_Scenes_Finale.rb:238`) | 15 | 2,242 | `599c6cd21d14` |

### C. Five Bespoke Ch21 & Ch15 Cutscene / Map Props & Overlays (5 PNGs)

| Relative Path | Dimensions | Visual & Animation Specification | Colors | Bytes | SHA-256 (12) |
|---|---|---|---:|---:|---|
| `Characters/pf_concordance_pylon.png` | `128×192` | **Map `491` Prism Arena (`Pylon 1`–`18`, `footline y=46`):** Tall dark-obsidian & brushed-gold fluted prism obelisk harmonized to Map 491's ivory marble & jade-gold Ring. **Row 0 (`down`, Bare):** empty dark-velvet Plate cradle w/ rising metallic flute sheen across cols 0–3; **Row 1 (`left`, Page A — Lit):** hovering beveled iridescent Prism Plate bobbing gently w/ blazing radiant light-beam halo down the central channel; **Row 2 (`right`, Page B — Ch21 Golden Lock):** heavy ornate sovereign golden chains, collar-rings & glowing keystone padlock clamped over the burning Plate; **Row 3 (`up`, Page C/D):** **Cols 0–1 (Page C — Released)** shattered golden lock-ring arc fragments floating outward into freed ascending prism light; **Cols 2–3 (Page D — Refused/Forced)** chipped dark-obsidian cradle cracked diagonally w/ crackling Bleed-violet fissures & floor rubble. | 19 | 3,674 | `ec52c34aea5a` |
| `Pictures/pf_valen_crystal_stage1.png` | `160×160` | **EBDX `:prismfall_valen_crystal` Stage 1:** Aligned geometrically to `CHAMPION_VALEN.png` Frame 0 (`READ-ONLY` guide). Translucent diagonal pale-cyan & prism-white crystal rime + faceted crystal clusters encasing Valen's boots, ankles & lower ivory coat-tail hems (`y=52..76` native). | 7 | 922 | `b4af7d337d77` |
| `Pictures/pf_valen_crystal_stage2.png` | `160×160` | **EBDX `:prismfall_valen_crystal` Stage 2:** Cumulative Stage 1 + angular crystalline lattice veins & faceted prism shards creeping up Valen's belt, navy waistcoat, gloved left forearm across chest & right sleeve cuff (`y=25..76` native) w/ pale lavender & aqua dispersion glints. | 8 | 1,939 | `d899e464044f` |
| `Pictures/pf_valen_crystal_stage3.png` | `160×160` | **EBDX `:prismfall_valen_crystal` Stage 3:** Cumulative Stage 2 + dramatic crystal growth cresting both shoulders/epaulettes, encasing his high standing collar & climbing visibly up his throat and left jawline (*"The crystal climbs Valen's throat..."* / *"crystal to the jaw"*) crowned w/ outer prism spires & starburst refraction glints while keeping Valen's eyes & brow fiercely unobstructed. | 8 | 2,466 | `b30c65916435` |
| `Pictures/pf_steamline_steam_thinning.png` | `512×384` | **Ch15 Steamline (`Map 925`, `TODO_QUOTA.md` §3 L32):** Pure multi-octave windswept pale silver-blue geothermal steam banks (`#f2f9ff` → `#5e7e98`, 5 harmonized vapor tones, crisp Gen 5 `exact2x=True`, `semi=0`, `orphans=0`) framing all 4 viewport edges & corners around an open clear center viewing corridor for the PC & trailing convoy sledges. | 5 | 7,171 | `bb5d7b1149b3` |

---

## 2. Claude Drop-In Integration & Wiring Notes

### A. Ch21 Prism Arena Kneel Charsets (`mapgen/ruby/018_Crownhaven.rb` & `plugins/Prismfall Cutscenes/019_Scenes_Finale.rb`)
- **All 18 Wardens (ZERO code changes needed!):** `PrismfallCrownhaven.kneel(gym)` (`018_Crownhaven.rb:301-306`) already resolves `Graphics/Characters/kneel_#{r[:warden]}` directly after calling `face(w, pylon(gym))`! Every single Warden (`:DORIAN` .. `:SIGRUN` from `030_Ceremony_Ladder.rb:38-55`) now resolves automatically in all 4 Ring orientations (North/South/East/West).
- **Protagonist (`:HJ_CROWN`, `019_Scenes_Finale.rb:238`):** `Graphics/Characters/kneel_PLAYER.png` resolves out-of-the-box immediately with zero code changes. For full 6-protagonist look fidelity (`026_PlayerLooks.rb`), swap line 238 to resolve `"kneel_#{look_id}"` (`kneel_PLAYER_A` .. `kneel_PLAYER_F`) with fallback to `"kneel_PLAYER"`.

### B. Map 491 Concordance Ring Pylons (`Pylon 1` .. `Pylon 18` — `Characters/pf_concordance_pylon.png`)
Configure each `Pylon n` event (`018_Crownhaven.rb:10-12` self-switch contract `A`/`B`/`C`/`D`) with `character_name = "pf_concordance_pylon"`, `direction_fix = true`:
- **Default Page (Bare):** `direction = 2 (down)`, `step_anime = true` (Row 0 subtle ambient flute shimmer).
- **Page A (Self Switch `A` ON — Plate set & burning):** `direction = 4 (left)`, `step_anime = true` (Row 1 hovering iridescent Plate + radiant beam).
- **Page B (Self Switch `B` ON — Ch21 Golden Lock):** `direction = 6 (right)`, `step_anime = true` (Row 2 heavy sovereign golden chains & keystone lock).
- **Page C (Self Switch `C` ON — Released):** `direction = 8 (up)`, `pattern = 0` (or toggle `0`/`1`), `step_anime = false` (Row 3 cols 0–1 shattered floating golden locks + freed ascending prism light).
- **Page D (Self Switch `D` ON — Refused / Forced):** `direction = 8 (up)`, `pattern = 2` (or `3`), `step_anime = false` (Row 3 cols 2–3 chipped dark-obsidian Bleed-scarred cracked pylon).

### C. Valen Battle Crystal Overlays (EBDX Bridge listener for `:prismfall_valen_crystal`)
- Hook an EBDX Bridge listener alongside `113_Boss_ValenZygarde.rb:89` (`:prismfall_field_overlay_changed`) maintaining a battle-scoped counter `stage = [stage + 1, 3].min`.
- Attach a child `Sprite` anchored directly to Valen's opponent trainer sprite (`x`, `y`, `ox`, `oy`, `zoom_x`, `zoom_y`, `z = trainer_sprite.z + 1`, `mirror = trainer_sprite.mirror`) loading `"Graphics/Pictures/pf_valen_crystal_stage#{stage}"` (`160×160` exact frame dimensions, so it aligns pixel-for-pixel over Valen without resizing or offset math!). Optionally pulse `opacity` (`210 → 255`) on each Plate turn alongside `VALEN_CRYSTAL_LINE`.

### D. Ch15 Steamline Thinning Steam Overlay (`Map 925`, `mapgen/ruby/013_EchoFollow.rb`)
- Display `"Graphics/Pictures/pf_steamline_steam_thinning"` (`512×384`, exact viewport size) via `$game_screen.pictures[n].show("pf_steamline_steam_thinning", 0, 0, 0, 100, 100, 210, 0)` (recommended RMXP `opacity: 195–220` for translucent geothermal mist over the edges, or `255` raw crisp pixel-art banks; `0` normal blend).
- Because the open center viewing corridor frames the player and trailing sledges cleanly while thick rolling silver-blue steam banks hug all 4 viewport edges, stepping off the convoy lane can smoothly tighten/brighten the screen fog (`opacity: 245`) and stepping back onto the lane thins it back (`opacity: 205`), clearing on map leave!
