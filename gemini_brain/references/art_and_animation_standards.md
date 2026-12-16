# Art, Sprite, Animation, Battleback, CG & UI Standards

Every technical spec and visual lesson learned from 356+ runs across character sprites, cameos, battlebacks, UI waves 1–11, and Story CGs.

---

## 1. Universal Pixel-Art Hygiene Gate
Every pixel-art PNG delivered to `graphics/` MUST pass:
- **Exact 2× native grid (`exact2x=True`):** Drawn at native `1×` pixel resolution, upscaled `2×` nearest-neighbour so every art pixel is an exact `2×2` block.
- **Hard binary alpha (`semi == 0`):** Every pixel alpha is strictly `0` or `255`. Zero anti-aliased halo fringes.
- **Zero orphan pixels (`orphans == 0`)** and **zero pure `#000000` outlines** where coloured dark line art fits better (especially on overworlds & portraits).
- **Real PNG format:** NEVER rename a `.webp` or `.jpg` to `.png` — `mkxp-z` crashes on map load (caught on 14 cameo charsets during Act I walk!).
- **Triple-sync (`nlink == 1`, SHA-256 identical):**
  1. `graphics/...`
  2. `art/out/Graphics/...`
  3. `/home/antigravity/pf_engine_run/game/Graphics/...`

---

## 2. Exact Asset Format Table

| Asset | File Size | Native Grid | Layout & Anchor Rules | Path |
| :--- | :---: | :---: | :--- | :--- |
| **Trainer Battle Front (Animated)** | `2560×160` (`16× 160×160`) | `80×80` / frame | One-shot intro (1.6s), holds last frame (`F15`). Feet `2–3` native px above bottom, centered. | `Graphics/Trainers/<TYPE>.png` |
| **Trainer / Player Back (5-Frame)** | `800×160` (`5× 160×160`) | `80×80` / frame | `F0` idle, `F1` wind-up, `F2` cocked, `F3` throw, `F4` follow-through. Built from official B/W back templates (`M/official_bw_back_kit/`). | `Graphics/Trainers/<TYPE>_back.png` |
| **Overworld Walk Sheet** | `128×192` (`4×4` of `32×48`) | `16×24` / frame | Rows: Down, Left, Right, Up. Cols: Stand, StepL, Stand, StepR. Foot baseline `y=45` (px). **`Left == mirror(Right)` (`0.0%` pixel diff!)**. | `Graphics/Characters/<NAME>.png` |
| **Player Movement Sheets** | `128×192` (walk/run/bike/surf); `384×320` (fish/surffish) | `16×24` | Run sheets MUST have **forward head-tilt parity** (`v4.0`). Anchor feet identically across walk/run/bike/surf/fish so zero jump on transition. | `Graphics/Characters/PLAYER_<X>_*.png` |
| **4-Pose Acting Sheets** | `128×48` (or `4×4` `128×192`) | `16×24` / cell | Same `32×48` cell & `y=45` baseline as canonical OW; `0` foreign palette colours. Engine auto-detects `4×4` if `h >= 4 * cell_w`. | `Graphics/Characters/pose_<NAME>.png` |
| **Dialogue Portraits** | `96×96` | `48×48` | See **`prismfall-portrait-standard`**: Main cast (`CAST`) gets expr pack; **Non-main cast gets ONE file `ID.png`**. Desolation extreme close-up 3/4 (`>= 79%` opaque). | `Graphics/Portraits/<ID>[_<expr>].png` |
| **VS Cut-in Bust** | `256×160` (or `256×136`) | `128×80` | Chest-up with prop/hand; bottom 136px shown (top 24px may crop). **Foes face LEFT** (top-right); **Players face RIGHT** (bottom-left). | `Graphics/EBDX/VS/<ID>.png` |
| **Battlebacks (HD)** | `864×693` (or EBDX HD pair) | Painted/HD | Natural fields = **100% padless** (`PASS_PADLESS`, zero painted rings). Arenas = Frozen-Lake-aligned floorplates. | `Graphics/EBDX/Battlebacks/...` |
| **Story CGs** | `512×384` | Full-screen | Locked-palette `_a` (opening) → `_b` (beat swap) with minimal background drift (`MAE < 1.5`). Keep key focal anatomy above `y=288` (above dialogue box!). | `Graphics/Pictures/cg_*.png` |
| **Dynamic Title Screens** | `512×384` + `512×28` | Full-screen | Act-reactive `title` + `bg` pairs (`Act 1–6` + `Ruin`). | `Graphics/Titles/...` |

---

## 3. Battle Front Animation Laws (Game Freak B2W2 Movement Economy)
Learned from forensic pixel analysis of official B2W2 APNGs (Lance, Steven, Cheren) and Reuben's cameo feedback:
1. **1–2 Posture Law (One Signature Beat):** Execute **at most ONE clean gesture** (`Pose A → smooth 2–3 frame transition → Pose B → 2–3 frame cloth/hair settle → hold F15`). NEVER jump through 4–5 unrelated poses!
2. **Rock-Solid Structural Anchor (Zero Body Boil):** Legs, feet (`0.0px` foot drift unless taking 1 deliberate step), head height (`0–2px` drift), shoulders, and face stay **pixel-locked** across frames. Never redraw the whole torso every frame.
3. **Hold → Move → Settle → Hold Rhythm:** Hold `F0` long enough for the silhouette to read cleanly, transition smoothly, then animate ONLY secondary motion (cape hem, scarf, hair, single eye/Poké Ball glint) while the body stays frozen.
4. **Slow & Poised, Never Frantic:** Especially for cameos — start from the character's **canonical default in-game pose**, keep the motion **basic, cool, and slow**, and preserve `100%` of their original silhouette/palette.
5. **Eye Iris Check:** Always inspect faces at 1× battle size AND 6× zoom — never leave white eye slits without irises on rest frames (caught on `FESTIVAL_VENAM` frames 0–4 / 10–15).
6. **Zero Random VFX Pop:** Never spawn cartoon 4-point sparkles, vanishing wings, or smoke clouds that pop out of thin air without motivation (subtle, palette-matched glint/aura accents tied to a Poké Ball, steel weapon, or psychic palm are great when restrained).
7. **V6 GOLDEN LAW — "PRESERVE THE ORIGINAL, THEN START MODIFICATIONS!" (Reuben, 2026-12-05):** **NEVER use `generate_image` (AI image generation) to generate Frames 1–15 of an existing pixel-art sprite!** AI redrawing after Frame 0 destroys the original artist's artstyle, pixel clusters, face likeness, body proportions (e.g. widening Melia, swapping Titania's cyber-arm, turning Amaria/Lin into different people), and line quality. Always build Frames 1–15 via **100% native `1×` (`80×80`) pixel-surgical animation** directly on top of the untouched original sprite, preserving face/torso/legs/outlines/palette 100% and moving ONLY the articulated parts using colors sampled strictly from `F0`.
8. **NO CHOPPY SINGLE-KEYFRAME ANIMATIONS — USE OFFICIAL B/W & B2/W2 MOTION CURVES (Reuben, 2026-12-06):** Wave 5's 2-pose / single-keyframe animations felt "weirdly choppy." All **159 official Pokémon B/W & B2/W2 animated trainer APNGs** (14 Unova Leaders, 33 PWT Gen 1–4 Leaders, 15 Champions/E4, 19 Rivals/Plasma/Story, 78 Trainer Classes) are cached in `M/bw_refs/` (`M/scratch/bw_b2w2_catalog.json`) and embedded in Channel 1's **`★ Official B/W & B2/W2 Anim Picker`** (`https://reuben12358.github.io/prismfall/channel1-characters.html#bw-picker`) so Reuben picks exact multi-frame official Gen 5 motion curves for the 32 flagged characters before rebuilding them.

---

## 4. Cameo Art Permanent Locks (NEVER Violate)
- **10 Forefathers Cameos:** `Venam`, `Melia`, `Alexandra` (Rejuvenation); `Shelly`, `Amaria`, `Titania`, `Lin` (Reborn); `Shiv`, `Nova`, `Garret` (Desolation).
- **Portraits:**
  - `ALEXANDRA`: Locked to **Option A Poster portrait** (`CharPosterAlexandra` crop, Reuben 2026-12-05).
  - `MELIA`: Karma Files V14 (`CharPosterMelia_4` crop).
  - Other 5 non-Desolation cameos: untouched 1:1 VS cut-in crops; `SHIV`/`NOVA`/`GARRET`: untouched Desolation originals.
- **VS Busts (`EBDX/VS/<NAME>.png`):**
  - `ALEXANDRA`: Locked to **restored old `vsPlayer198` cut-in** (Reuben 2026-12-05).
  - `MELIA`: Karma Files V14 (`CharPosterMelia_4` VS crop).
  - All other 8 cameos: 100% untouched originals — **never overwrite**.
- **Overworlds:** All 60 cameo OW sprites — **locked, never touch**.
- **2D Battle Anims:**
  - **Approved / Untouchable:** `FESTIVAL_NOVA` (100% untouched).
  - **V6.2 Pixel-Preserving Surgical B2W2 Rebuild (Awaiting Reuben's Review in Studio `v3.8`):** `FESTIVAL_VENAM`, `FESTIVAL_SHELLY`, `FESTIVAL_MELIA`, `FESTIVAL_ALEXANDRA`, `FESTIVAL_AMARIA`, `FESTIVAL_TITANIA`, `FESTIVAL_GARRET`, `FESTIVAL_SHIV`, `FESTIVAL_LIN` — all 9 built at native `80×80` with ZERO AI redraw, exact original pixels preserved on every frame!

---

## 5. Back-Sprite Pipeline (`M/official_bw_back_kit/`)
- Use official Game Freak Gen 5 5-frame back templates (`Hilbert`, `Hilda`, `Nate`, `Rosa`, `Cheren`, `Bianca`, `Hugh`, `Juniper`) on chroma-key plates:
  - **Magenta `#FF00FF`** default; switch to **Cyan `#00FFFF`** for characters wearing pink/magenta/purple/crimson (`JUNO`, `KESTREL`, `SIGRUN`, `VENAM`, `MARISOL`, `QUENT`, `WENLOW`) so chroma keying never eats clothing!
- Run `extract_official_bw_backs.py` and verify all 5 frames anchor identically on the bottom edge.

---

## 6. UI Reskin Rules (Waves 1–11 Lessons)
- **Strict size parity:** Every replaced PNG under `Graphics/UI/`, `Graphics/EBDX/Pictures/UI/`, and `Graphics/Windowskins/` MUST have the **exact pixel dimensions** of the stock file in `/home/antigravity/pf_engine_run/base/`.
- **Gen 9 Pack Status Rows (CRITICAL):** Gen 9 Pack adds **Drowsy (pos 5)** and **Frostbite (pos 6)**, shifting `FAINTED`, `PKRS`, and `TOX` down by 2 rows!
  - `Graphics/UI/statuses.png` = **`44×144`** (9 rows of 16px: `SLP, PSN, BRN, PAR, FRZ, DRW, FRB, FNT, PKRS`).
  - `Graphics/UI/Battle/icon_statuses.png` = **`44×128`** (8 rows of 16px: `SLP, PSN, BRN, PAR, FRZ, DRW, FRB, TOX`). Note pill outline sits at `x=0/21` native on `icon_statuses` vs `1/20` on `statuses` (letters `+1px`).
- **EBDX Move Buttons:** `Graphics/EBDX/Pictures/UI/moveSelButtons.png` = **`396×1406`** (19 types × `74px` row = `72px` button + `2px` gap; stock is `396×1478` / 20 rows). Being 2px short clips Fairy!
- **Speech Windowskin:** `Windowskins/speech hgss 1.png` (`96×48`) must have its white interior panel **centered** (16px border slice) so Essentials doesn't stretch a grey band down the right 60px.

---

## 7. Portrait Generation Quick Gotchas (Full Spec in `prismfall-portrait-standard`)
- Downsample with **per-cell median RGB (inner 40%)** → **k-means (`k≈30`) on the 48×48 image** (median-cut at full res destroys small gold/metallic details like brooches!).
- Never run a blanket "remove isolated light pixels" filter — it erases eye whites/catchlights!
- Avoid heavy wrinkle lines at 48×48 (turns into muddy noise, learned on Bryn v1); use smooth cel shading + clean anime eyes.

---

## 8. V7 True Single-Keyframe B2W2 Animation Pipeline & Crisp Integer Studio Law (2026-12-05)
- **PERMANENT BAN on Python Geometric Stick-Arms (`paint_pixel_limb`):** Never draw human arms, sleeves, or hands with Python circles/lines or blocky ASCII bitmaps over hand-drawn pixel sprites (V6.2/V6.3 failed because mathematical tubes look like MS-Paint stick-arms next to real pixel art).
- **V7 Master Single-Keyframe Pipeline (Proven 10/10 Quality):**
  1. Pass **ONE** crisp `8×` nearest-neighbor (`640×640`) image of the character's exact untouched `F0` on a strict unused chroma key (`#00FF00` green, `#00FFFF` cyan, or `#FF00FF` magenta) + **ONE** official BW/B2W2 target pose (`M/scratch/cameo_b2w2_redo/01_official_b2w2_catalog_p1/p2.png`, `pose_plates/`) to `generate_image(AspectRatio="1:1")` for **one single keyframe at a time** (`K1` mid, `K2` peak) — NEVER cramped 4-panel horizontal strips!
  2. Extract on the exact `80×80` native grid aligned strictly to `F0`'s **boot-bottom (`y0_bot`)** and **leg-center (`leg_cx0`)**, measuring body scale ONLY over the **central head-crown column** (so raised hands or floating props NEVER shrink the sprite!).
  3. Quantize strictly to **`F0`'s exact RGB palette** (+ clean minimal prop accents like Poké Ball / butterfly / psychic star), preserving `F0 == ORIG` on `F00–F02` and `F15`, with `exact2x=True, semi=0`.
  4. Visually inspect EVERY generated keyframe & 3× zoom QA sheet before packing; immediately re-roll any single keyframe with wrong arm-side, extra limbs, or scale drift.
- **Official Rejuvenation Sprite Cropping Rule:** Rejuv `180×180` (`90×90` native) battle sprites (`trainer179.png` Updated Venam, `trainer165.png` Classic Melia) MUST be **trimmed/cropped 1:1 into `80×80` native (`160×160` `exact2x`)** — NEVER downsampled `90×90 -> 80×80`!
- **Crisp 1:1 Integer Review Studio Rendering Law:** Never render pixel art in HTML review studios with fractional CSS dimensions (`148px` on `256×136` = `1.088×`, `124px` on `96×96` = `1.292×`). Always enforce exact integer CSS sizes (`256×136` VS, `96×96` Portrait, `160×160` live `<canvas>`, exact `2×`/`3×` lightbox zoom), `-webkit-optimize-contrast; crisp-edges; pixelated`, and integer HiDPI `<canvas>` backing stores (`DPR = Math.max(1, Math.round(devicePixelRatio))`, `imageSmoothingEnabled = false`).

---

## 9. Official B/W & B2/W2 Animation Craft Standard (249-Sprite Forensic Study, 2026-12-06)

*Distilled from full programmatic forensic analysis (`M/scratch/analyze_bw_b2w2_anims.py`, `bw_b2w2_forensics.csv`, `prismfall_forensics.csv`, `forensic_summary.json`) and visual keyframe/heatmap inspection (`M/previews/292a_bw_b2w2_archetypes_keyframes.png`, `M/previews/292b_bw_b2w2_vs_prismfall_forensics.png`) across all **249 official Gen 5 trainer PNGs** in `M/bw_refs/` (`150` animated human B/W & B2/W2 trainers + `9` animated Pokéstar props + `1` transparent-rest fog + `89` static BW base sprites) vs **12 target / 91 total** current Prismfall strips.*

### A. Quantitative Benchmarks: Official Gen 5 vs Current Prismfall Strips

| Forensic Metric | Official B2W2 Human (`n=150`) | Official All Anim (`n=159`) | Prismfall 12 Targets | Prismfall All 91 | Takeaway for Prismfall |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Canvas `80×80`** | `74.7%` (taller/wider for capes/leaps, e.g. Elesa `93×80`, Roxie `80×91`) | `70.4%` | `100.0%` | `100.0%` | Keep `80×80` native (`160×160` `exact2x`) and compose arcs cleanly inside `80×80`. |
| **Visible / Unique Frames (Median)** | **`27.5` vis / `17.0` uniq** *(IQR `12–20`, max `35`)* | `28.0` / `17.0` | **`16.0` / `4.0`** | `16.0` / `4.0` | **#1 Gap:** B2W2 draws **`4.25×` more unique cel frames** (`17` vs `4`)! |
| **Frame Timing & Rhythm** | **`50ms` (20 fps) motion bursts** + **`1000ms` rest hold** (`3.79s` loop) | `50ms` / `1000ms` (`3.80s`) | Flat `100ms` (10 fps), `1.60s` | Flat `100ms`, `1.60s` | Variable rhythm (hold → fast snap → slow settle → long hold) creates weight. |
| **Rest-Pose Hold % / Total Held Time %** | **`60.6%` rest** / **`78.5%` total held** | `60.5%` / `77.5%` | `31.2%` / `56.2%` | `31.2%` / `56.2%` | B2W2 spends **`>=60%`** of its loop poised on a crisp hero silhouette. |
| **Palette Colors (Opaque, Whole Anim)** | **Med `15` (Max `15`, `100.0% <= 16`)** *(DS 4bpp)* | Med `15` (`100% <= 16`) | **Med `27` (`0.0% <= 16`)** *(20–32)* | Med `28` (`0.0% <= 16`) | Strict `<=15`–`16` colors eliminates sub-tone shimmer & outline chatter. |
| **Foot Ground Anchor (`y_bot` range)** | **Med `0.0px`** (`58.7% == 0px`, `76.7% <= 1px`) | Med `0.0px` (`73.6% <= 1px`) | Med `0.0px` (`100% == 0px`) | Med `0.0px` (`98.9% == 0px`) | Only explicit athletic leaps (`Roxie 34px`, `Bianca 12px`) ever lift feet. |
| **Step Diff Median % (Active Steps)** | `30.6%` *(grounded icons: Colress `6.5%`, Grimsley `10.5%`, Drayden `11.9%`, Cynthia `16.3%`)* | `31.4%` | **`46.2%`** *(NYX `81.2%`, KESTREL `80.1%`, QUENT `74.1%`)* | `24.0%` | Grounded B2W2 moves in silky `6–25%` steps; buggy PF jumps `51–92%` per frame! |
| **Choppiness Index (`StepDiff / Uniq`)** | **Med `1.8`** *(Colress `0.4`, Cynthia `0.5`, Alder `0.5`, Drayden `0.6`)* | `1.8` | **Up to `37.0`** *(QUENT `37.0`, NYX `20.3`, KESTREL `20.0`, SIGRUN `17.6`)* | `6.0` | **Exact mathematical signature of choppiness:** `< 4.5` = fluid; `> 10` = jarring teleport! |
| **Eye-Blink Micro-Animation** | `34.0%` (`Colress` has 8 micro-blinks before moving!) | `33.3%` | `41.7%` | `35.2%` | Subtle `1–3%` localized blinks keep rest holds alive without body boil. |
| **Pixel Hygiene (`semi=0`, `orphans=0`)** | `100.0%` clean (`0.00` orphans/frame) | `100.0%` clean | `100.0%` clean (`exact2x=True`) | `100.0%` clean | Hygiene is already solved; motion craft is the real differentiator. |

> **Crucial Nuance Discovered Across All 150 Official Sprites:** Game Freak actually uses **two distinct animation disciplines**, and BOTH look buttery-smooth for exact mathematical reasons:
> 1. **Grounded Surgical / Isolated-Part Anchors (`~77%` of cast, `foot_y <= 1px`):** e.g. `Colress` (`33%` 100%-locked, `72%` lower-body lock, `6.5%` median step diff), `Scientist_M` (`98.9%` locked), `Liza` (`76%` never-change), `Cynthia` (`0px` foot drift, 25-frame hair deceleration), `Caitlin` (`0px` foot drift, `58%` lower lock), `N` (`0px` foot drift, `70%` lower lock).
> 2. **Full-Body Theatrical Choreography (`~23%`, `foot_y >= 2px`):** e.g. `Roxie` (`25` unique frames, `250ms` crouch → parabolic bass jump → `+2px` squash landing), `Elesa` (`17` unique frames, `900ms` crouch anticipation → explosive fur-coat throw → 8-frame settle), `Bianca` (`35` unique frames), `Skyla` (`26` unique frames). These NEVER feel jittery because they run **17–35 hand-drawn unique frames** with strict 15-color palette consistency, Disney timing curves, and `100%` rock-solid freeze on arrival!

### B. Game Freak's 7 Core Animation Archetypes (Mapped to Prismfall Roles)

| # | Archetype | Official `M/bw_refs/` Benchmarks | Motion Grammar | Best Prismfall Cast Fit |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **Stoic Micro-Flourish / Surgical Anchor** | `Colress`, `Scientist_M`, `Giovanni`, `Gentleman`, `Rich_Boy`, `Liza`, `Norman` | `60–99%` body pixel-locked, `0px` foot drift, micro eye-blinks + ONE sharp hand/visor/lapel beat + long `1–2s` lock. | Meridian scientists (`QUENT`), strategists (`AURELIUS`), Professors, stoic Wardens, Civilians. |
| **2** | **Signature Hero / Rival Turn or Lunge** | `N`, `Hugh`, `Cheren`, `Bianca`, `Blue`, `Benga` | Poised starting stance → 1 crisp turn, step-in point, or glasses-push (`10–19` unique frames) → confident battle hold. | Rivals (`KESTREL`, `JUNO`), Protagonists (`PLAYER_A–F`). |
| **3** | **Champion / Boss Regal Authority** | `Cynthia`, `Alder`, `Ghetsis`, `Iris`, `Lance`, `Steven`, `Drayden` | Slow deliberate anticipation → 1 sweeping signature command (staff raise, cape fling, hair toss, arm unfold) → long cloth/hair settle. | Act Bosses, Sovereigns (`THEODRIC`, `VEXA`, `AURELIUS`), late-game Wardens. |
| **4** | **Fashion / Cape / Hair Secondary Motion** | `Elesa`, `Caitlin`, `Grimsley`, `Skyla`, `Wallace`, `Fantina` | Body locks early while cape hem, fur coat, scarf, or long hair lags 1–3 frames behind and decelerates smoothly (`30% → 15% → 6% → 0%`). | Caped/cloaked/long-haired Wardens (`SIGRUN`, `NYX`, `MARISOL`, `CORVIN`, `JUNO`). |
| **5** | **Prop / Tool / Poké Ball Flourish** | `Ace_Trainer_F`, `Ace_Trainer_M`, `Fisherman`, `Baker`, `Artist`, `Doctor` | Torso & legs stay grounded (`0–1px` foot drift) while a clear prop arc (Poké Ball toss/spin, brush, rod, tray) carries 80% of the visual energy. | Protagonists, Ace/Elite classes, Field Specialists, tool-wielding Wardens. |
| **6** | **Athletic / Musical / Combat Beat** | `Roxie`, `Marshal`, `Black_Belt`, `Battle_Girl`, `Chuck`, `Brawly`, `Crasher_Wake` | Explicit crouch/wind-up anticipation hold → fast burst leap/punch/strum → landing squash (`+1–2px`) → grounded rebound hold. | High-energy physical Wardens (`ROOK`, `ANJA`), Fighter/Athletic classes. |
| **7** | **Arcane / Psychic / Floating-Aura Isolation** | `Caitlin`, `Psychic_F`, `Sabrina`, `Shauntal`, `Morty` | Lower body & feet frozen (`0px`), eyes open or palm lifts while floating hair/orbs/palette-matched aura pulses slowly. | Psychic/Ghost/Glassfall Wardens, Rift-touched bosses & cultists. |

### C. Root-Cause Diagnosis: Why Current Prismfall Strips Look Jittery / Buggy

Forensic inspection of the 12 Prismfall strips (`292b_bw_b2w2_vs_prismfall_forensics.png`) exposed **5 exact failure modes**:
1. **The 2–4 Frame "Ping-Pong Teleport" Anti-Pattern:** `LEADER_NYX`, `RIVAL_KESTREL`, `LEADER_SIGRUN`, `LEADER_CORVIN`, and `LEADER_ANJA` all share the identical broken sequence `seq=[0,0,0, 1,1, 2,2,2,2, 3,3, 2, 1,1, 0,0]` (`3–4` unique frames, with `uid 3` just a `0.2–0.4%` blink), while `MERIDIAN_QUENT` has only **`2` unique frames** (`[0,0,0,0, 1×8, 0,0,0,0]`). Playing a giant pose jump backward (`0 → 1 → 2 → 1 → 0`) looks robotic, choppy, and weightless (`Choppiness Index = 14.1–37.0` vs B2W2's `1.8`!).
2. **Whole-Body Per-Frame AI Redraw Drift ("Body Boil"):** On `RIVAL_KESTREL` (`90.9%` max step diff, **`0.0%` outline lock**, `61.3%` lower-body boil), `LEADER_NYX` (`92.2%` max diff, `58.9%` lower boil), and `LEADER_SIGRUN` (`89.3%` max diff, `47.5%` lower boil), every keyframe re-generates the face, torso, legs, boots, and silhouette outline from scratch — turning the entire heatmap solid crimson boil.
3. **Mid-Action Strobing & Flat Monotonous Timing:** `LEADER_JUNO` (`seq=[0,0,0,1,1,2,2, 3,4,3,4,3, 5,5,6,6]`) flashes `3 ↔ 4` (`29.3%` diff) back-and-forth 4 times in 500ms, creating a distracting jitter strobe; flat `100ms` spacing with zero anticipation hold or asymmetric follow-through removes all physical weight.
4. **Bloated Unindexed Palettes (`20–32` colors):** `0/91` Prismfall strips meet Game Freak's `<=16`-color discipline. Extra stray mid-tone shades cause pixel shimmer across consecutive frames even when shapes barely move.
5. **The Opposite Extreme — "Static Blink Statue":** `PLAYER_D` (`99.9%` pixel-locked, `0.5%` max diff) only blinks its eyes with zero arm, hair, or clothing gesture — lifeless next to `PLAYER_A` (`7` unique frames, `98.4%` lower lock, `9.7%` median step diff, `Choppiness = 1.4` — our cleanest current Prismfall reference!).

### D. Mandatory Prismfall Production & Numeric QA Pipeline for B2W2-Caliber Animations

1. **Production Architecture (Zero-Boil Layered or Cel-Anchored Pipeline):**
   - **Preferred Method (Grounded Archetypes 1, 2, 4, 5, 7):** Start from untouched native `80×80` `F0` as a **100% pixel-locked base layer** (legs, boots, core torso, face, and static outlines frozen!). Animate **isolated articulated sub-part layers** (single arm/hand/prop arc, eye-blink + subtle 1px brow/chin cue, cape/scarf/hair secondary wave lagging **1–2 frames behind** the primary gesture stop) using colors sampled strictly from `F0`'s quantized palette.
   - **Cel-Anchored Method (Full-Body Archetypes 2, 3, 6):** When a character executes a full turn, lunge, or leap, author **`>= 8–12` unique cel frames** aligned to `F0`'s exact boot baseline and head-crown scale, strictly quantized to `F0`'s `<=16`-color ramp, with explicit **anticipation → fast peak → asymmetric settle** (NEVER `0→1→2→1→0` ping-pong reversal!).
   - **Mandatory 16-Frame Strip Rhythm Template:**
     - `F00–F01` (**Hold `F0`** — silhouette reads cleanly)
     - `F02–F03` (**Anticipation** — coil, crouch, hand lift, or micro-blink)
     - `F04–F06` (**Crisp Transition Arc** — `2–3` incremental in-betweens, `10–30%` diff/step)
     - `F07–F08` (**Peak Flourish** — clear readable climax)
     - `F09–F11` (**Asymmetric Cloth/Hair Follow-Through & Settle** — body already locked, ONLY cape/hair/prop decelerates `20% → 10% → 4%`)
     - `F12–F15` (**Locked Rest Hold** — `100%` frozen on final battle stance, with optional single `1–2%` eye-blink or ball glint!)

2. **Hard Automated Pass/Fail QA Gates (Run Before Any Strip Enters Review Studio or `graphics/Trainers/`):**

| QA Gate | Hard Pass Threshold | Fails Immediately If... |
| :--- | :--- | :--- |
| **Pixel Hygiene** | `exact2x == True`, `semi_alpha == 0`, `orphans_mean == 0.0` | Any fractional pixel, anti-aliased fringe, or stray dot. |
| **Palette Discipline** | **`<= 16` opaque colors** *(hard ceiling `<= 20` for multi-prop heroes; `0` new stray colors on `F1–F15`)* | Bloated `26–32` color shimmer ramps. |
| **Foot Ground Anchor** | **`foot_y_range_px == 0`** (`<= 1px` for subtle weight-shift; `>1px` ONLY for Archetype 6 leaps/steps) | Unintentional vertical foot bobbing or floating boots. |
| **Unique Frame Floor** | **`n_unique_frames >= 7`** *(target `8–14` unique frames across 16 cells)* | `2–4` frame choppy slideshows (`QUENT`, `KESTREL`, `NYX`, `SIGRUN`). |
| **Choppiness Index** | **`step_diff_median / n_unique_frames <= 4.5`** AND **`step_diff_max <= 45%`** *(grounded)* | `> 10` choppiness or `> 70%` single-frame full-body teleports. |
| **Zero Body Boil (Grounded)** | **`lower_lock80_pct >= 65%`**, **`outline_lock80_pct >= 55%`**, **`head_cy_range_px <= 1.2px`**, **`lower_boil_pct <= 5%`** | Whole-body AI redraw boil or `A↔B↔A↔B` mid-strip strobing (`JUNO`). |
| **Minimum Life (Anti-Statue)** | **`peak_vs_rest_pct >= 8%`** | Blink-only static statues (`PLAYER_D` `0.5%`). |
| **Visual Heatmap Sign-Off** | Render **Pixel-Lock / Churn Heatmap** (`292b` format) & inspect via `view_file` | Red/crimson boil visible on static legs, face, or core torso! |

---

## 10. Mandatory Anti-Regression Art QA Protocol (Zero Repeat Mistakes — 2026-12-08)

Passing technical metrics (`exact2x=True`, `semi=0`, `0.00%` L/R mirror diff) is **NOT** a visual pass. Every single art asset or redo MUST pass these hard anatomy & side-by-side comparison gates **before** touching `graphics/`, studios, or `origin/main`:

### A. 5-Frame Back Throw Handedness & Continuity Gate (NEVER Repeat Hand-Swapping!)
- **Trace the EXACT throwing hand (`Left` vs `Right`) and Poké Ball position across all 5 frames (`F1 → F2 → F3 → F4 → F5`) before extracting:**
  - **NEVER** allow the Poké Ball to swap hands mid-throw (e.g., grab with right hand in F1, appear in left hand in F2–F3, then jump back to right hand in F4).
  - **NEVER** allow dead-square flat backs that ping-pong arm poses (`out-right → behind-ear → out-right again`).
  - Maintain a **continuous 3/4 back-profile trajectory** with ONE consistent throwing arm from grab → wind-up → cock → overhead release → follow-through (see approved `42_player_backs_FIXED` benchmark for clean right-hand throw readability).
  - **Mandatory check:** Render all 5 frames numbered `F1..F5` directly above `PLAYER_A_back` + official B/W back ref, explicitly annotate which arm holds the ball on each frame, and reject immediately if any frame breaks handedness or torso continuity.

### B. Overworld Walk & Run Full-Roster Side-by-Side Gate (NEVER Check in Isolation!)
- **NEVER inspect a protagonist walk/run sprite alone or against only 1 frame.**
- Before accepting ANY protagonist overworld edit, generate and inspect via `view_file` the **full 8-row side-by-side comparison sheets**:
  1. **Walk L/R (3×):** `Official May`, `Official Leaf`, `Official Red`, `PLAYER_A`, `PLAYER_B`, `PLAYER_C`, `PLAYER_D`, `PLAYER_E`, `PLAYER_F` (all 4 Left + all 4 Right frames).
  2. **Run L/R (3×):** `boy_run`, `girl_run`, `PLAYER_A_run`, `PLAYER_B_run`, `PLAYER_C_run`, `PLAYER_D_run`, `PLAYER_E_run`, `PLAYER_F_run` (all 4 Left + all 4 Right frames).
- **Hard instant-fail triggers for Overworld Left/Right Walk & Run:**
  1. **Missing forward head-tilt on Run:** Head bolted upright on a running body while `boy_run` / `girl_run` / `A/C/D/E/F` lean forward into the stride.
  2. **Skin-colored / kneeling leg blobs on Run:** Legs or shoes remapped into flat horizontal peach bars along the bottom so stride frames look like kneeling/crawling.
  3. **Back-spine fin / wing / collar protrusion:** Pointy triangles or flaps jutting out behind the back on Walk L/R frames.
  4. **Oversized detached hair/ponytail tumour:** Hair sticking far outside the compact `16×24` head envelope compared to `Official May` and `PLAYER_A/C/D/E/F`.
  5. **Mushy silhouette:** Arms/sleeves blending into the torso with no clean outline/color separation.

### C. Mandatory "Name the Flaws First" Self-Critique Rule
- When inspecting a proof image via `view_file`, **explicitly check for and list any silhouette, anatomy, handedness, head-tilt, leg-stride, or proportion flaw first** before claiming a pass. If ANY instant-fail trigger is present, fix it BEFORE syncing, packaging, or presenting to Reuben.

### D. Never Abandon Proven Winning Pipelines When Fixing Existing Characters (2026-12-08)
- **Why fixes kept failing where brand-new characters succeeded:** When building `PLAYER_A/C/D/E/F`, we used our **proven pipelines** (`M/official_bw_back_kit/pose_plates_4x_cyan/` for 5f back throws; direct pixel-locked official Game Freak / `PLAYER_E` light-hair pixel shading for overworlds). Whenever we tried to "fix" `PLAYER_B` or `PLAYER_D` by hand-typing custom ASCII heads or unanchored freehand back-throw prompts, it introduced black visor bangs, helmet glare, fleshy beaks, shrunk stick-figure backs, and hand swaps.
- **Hard Rule:**
  1. **5-frame back throws:** ALWAYS anchor directly on `M/official_bw_back_kit/pose_plates_4x_cyan/official_<template>_5f_cyan.png` (e.g. `Hugh`, `Hilbert`, `Hilda`, `Nate`, `Rosa`, `Cheren`, `Bianca`) so Gen 5 scale, waist-up alignment, and athletic throwing continuity match `PLAYER_A–F` 1:1.
  2. **Protagonist overworlds (`Walk`/`Run`/`Bike`/`Surf`/`Fish`):** ALWAYS transfer directly from our approved Game Freak pixel structure (e.g. `PLAYER_E` for light/bright hair so bangs use **soft hair shadow**, NEVER dark `#401814` visor bricks!) and graft minimal hair/headband accents cleanly inside `16×24`. NEVER hand-type whole ASCII heads from scratch.




---

## v13 Sister-Game Overworld Standard & Zero-Extra-Limb Anime Move Poses (2026-12-13)
- **Sister-Game Overworld Standard (`tools/art/redraw_hero_overworlds_sister_standard.py`):**
  - Benchmark directly beside Rejuvenation / Desolation / Reborn overworlds (`AMARIA`, `GARRET`, `LIN`, `NOVA`, `SHELLY`, `SHIV`) AND our own battle sprites/portraits at `4x` zoom.
  - **Mandatory Craft Rules:**
    1. **Hue-Shifted Colored Outlines (`0` pure `#000000`):** Use rich midnight navy, deep plum, warm mahogany/sepia, slate-indigo, or dark forest outlines so dark characters (`NYX`, `KESTREL`, `MOURNER`) stay crisp and vibrant rather than muddy black blobs.
    2. **Volumetric 4–5 Tone Sculpted Hair:** Match the character's battle sprite & neutral portrait 1:1 (bangs, buns, braids, hats, bandanas, hair ornaments).
    3. **Zero Side-Profile Beak Noses:** Keep clean smooth anime-chibi side cheeks on Left/Right profiles (`Left == mirror(Right)` at `0.00%` diff).
    4. **Bright Expressive Eyes & Rich 18–25 Color Layered Outfits:** Always keep `128×192`, `exact2x=True`, `semi=0`, `orphans=0`, `foot_y=45` across all 16 frames, with lively `+1px` walk bounce.
- **Zero 3-Hand / Extra-Limb Rule for Custom Anime Move Pose Sheets (`tools/art/build_sakuga_v4_anime_moves.py`):**
  - When repainting a Pokémon's arms for an anime move pose (`pf_pose_lucario_aurasphere.png`, `pf_pose_gardevoir_moonblast.png`, etc.), **ALWAYS surgically erase ALL original resting arms/paws cleanly down to the torso/dress outline BEFORE drawing the new pose arms**, and inspect at `4x` zoom to guarantee **strictly 2 arms** across every frame (`0` ghost limbs!).


---

## v15 Strict Gen-5 B2W2 `exact2x` Overworld & Universal HGSS Follower Standard (LOCKED 2026-12-13)
- **STRICT `exact2x` (`16×24` logical doubled to `32×48`) GEN-5 B2W2 CHIBI PARITY (LOCKED — supersedes v14 native `32×48`!):**
  - Reuben caught that extracting NB3 overworlds at native `32×48` (`exact2x=False`) gave them 2× finer pixel density and taller slender proportions, making Kaito look "from a completely different game" standing next to stock B2W2 `trainer_BLACKBELT` (`16×24` logical doubled `2×` to `32×48`).
  - **Hard Rule:** EVERY Prismfall human overworld (`128×192`, `32×48` cells) MUST be strictly **`exact2x == True`** (`16×24` logical pixels upscaled `2×` nearest-neighbor to `32×48`) matching `trainer_BLACKBELT`, `JUNO`, `GARRET`, `SHIV`, and `KESTREL` (~1.8-head chibi proportions, `1×2` logical px dark chibi eyes with clean 2px skin nose bridge, `foot_y == 45`, `semi == 0`, `orphans == 0`, `Left == mirror(Right)`, 3-frame walk cycles on all 4 rows, standing straight with ZERO awkward crouch!).
  - **Collab & Beloved Sprites Untouched:** NEVER overwrite Reborn/Desolation collab sprites (`GARRET`, `NOVA`, `AMARIA`, `SHIV`, `LIN`, `SHELLY`, `MELIA`, `VENAM`, `TITANIA`, `ALEXANDRA`) or revert Reuben's beloved `JUNO`. Only apply tiny surgical pixel fixes when needed (e.g., `KESTREL` symmetrical `1×2` dark-ink/cobalt eyes at `x=6, 9` on `47d6eb69` base).
  - Reference builder: `tools/art/build_v15_b2w2_overworlds.py` (all 7 rebuilt v15 sheets: `KESTREL`, `KAITO`, `SIGRUN` + distinct Gym `trainer_LEADER_SIGRUN`, `NYX`, `MERIDIAN_DIRECTORATE`, `SABLE`).
- **Universal Native HGSS Pokémon Follower Sprites Across ALL Advanced Animations (LOCKED):**
  - NEVER bolt painted arms onto static battle sprites (`pf_pose_*` deprecated) AND NEVER use static `Graphics/Pokemon/Front/*.png` cutouts when a native 4-directional `4×4` **HGSS Follower Sprite** (`Graphics/Characters/Followers/<SPECIES>.png`) exists!
  - Applied universally across ALL Sakuga fights (`025_SakugaCombatEngine.rb`), Kestrel Aegislash return (`022_RebootAnimations_And_StoryCG.rb` — `Followers/AEGISLASH`), and story setpieces (`017_AdvancedAnimations.rb` — `Followers/TREVENANT`, `Followers/KYOGRE`, `Followers/RESHIRAM`, `Followers/ARCEUS`; `31/31` species verified in clean base + repo).
- **Channel 1 Art Feedback & Comment Studio (`channel1-characters.html` v7.6+):** MUST always embed live 4-dir Overworld sprites (`ow_strip`, `105/107` matched) directly on character cards alongside VS Cut-In, 2D Battle Anim, and Portrait.

### Animated Boss & Milestone Stage Tableaus (`@haopanyo` North Star, Locked 2026-12-16)
- **Visual Reference:** `@haopanyo` (波比👾pixelart) looping Legendary Pokémon RPG boss tableaus (`https://x.com/haopanyo/status/2133178590082789654`) — endorsed by Reuben (*"eventually we need to think about art like this for stages of our game"*).
- **Composition & Lighting Rules:**
  - **Low-angle 3/4 over-the-shoulder RPG framing:** Protagonist + partner silhouette grounded on a foreground ledge, cliff, stair, or cavern outcrop in the lower third, gazing up at a towering Legendary or Plate landmark dominating the upper center/right.
  - **Committed Elemental Color Script:** Strong value contrast, deep cavern/night shadows, luminous rim lighting separating silhouettes, and diagonal volumetric god-rays.
  - **Strict `exact2x` Pixel Hygiene:** Authored/processed at `256×192` native pixel art, nearest-neighbor doubled `2×` to **`512×384` (`exact2x=True`, `semi=0`)**, `48–64` quantized colors, crisp `1px` dark outlines, zero text/UI boxes.
- **Native `mkxp-z` 3-Layer Animation Spec:**
  1. **Base Key Plate:** `Graphics/Pictures/pf_stage_<id>.png` (`512×384` RGBA).
  2. **Seamless 8-Frame Loop Strip:** `Graphics/Pictures/pf_stage_<id>_anim.png` (`4096×384` RGBA = `8 × 512×384`, ~`7.5 FPS` / `135ms` per frame):
     - **0% background boil:** Rock, pillars, ruins, and foreground ledge stay 100% pixel-locked.
     - **Restrained centerpiece idle:** `1–2px` native vertical breathing/hover wave + smoothly pulsing elemental markings/Plate glow.
     - **Exact periodic environmental loops:** Scrolling water/lava falls, pulsing god-rays, and periodic-wrap embers/snow/spores (frame 7 → frame 0 seamless with zero pop).
  3. **Optional Real-Time 60 FPS Ruby Overlay:** Soft additive volumetric shafts & parallax particle sprites layered in `022_RebootAnimations_And_StoryCG.rb`.
- **24/7 Preview Artifact:** Always export a matching `512×384` looping GIF (`art/previews/stage_<id>_loop.gif`, `loop=0`) alongside the PNGs so Reuben can preview motion directly on GitHub.
