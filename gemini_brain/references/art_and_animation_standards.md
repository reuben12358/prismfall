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
6. **Zero Random VFX Pop:** Never spawn cartoon 4-point sparkles, vanishing wings, or smoke clouds that pop out of thin air.

---

## 4. Cameo Art Permanent Locks (NEVER Violate)
- **10 Forefathers Cameos:** `Venam`, `Melia`, `Alexandra` (Rejuvenation); `Shelly`, `Amaria`, `Titania`, `Lin` (Reborn); `Shiv`, `Nova`, `Garret` (Desolation).
- **Portraits:** Option 1 = untouched 1:1 VS cut-in crops for the 7 non-Desolation cameos; untouched Desolation originals for `SHIV`/`NOVA`/`GARRET`. **Never regenerate cameo portraits.**
- **VS Busts:** `EBDX/VS/<NAME>.png` — **never overwrite** (Alexandra uses official Rejuv V14 `vsPlayer198`).
- **Overworlds:** All 60 cameo OW sprites — **locked, never touch**.
- **2D Battle Anims:**
  - **Approved / Untouchable (7):** `FESTIVAL_VENAM`, `FESTIVAL_SHELLY`, `FESTIVAL_AMARIA`, `FESTIVAL_LIN`, `FESTIVAL_SHIV`, `FESTIVAL_NOVA`, `FESTIVAL_GARRET`.
  - **Pending Reuben's Verdict:** `FESTIVAL_ALEXANDRA` (reworked to V4.3 Regal Open-Palm Command pose in `ac88bd65`).
  - **Verify Status:** `FESTIVAL_MELIA` & `FESTIVAL_TITANIA` (reworked in V4.2 `236b_melia_alexandra_titania_v42_fix.gif` — confirm Reuben's sign-off alongside Alexandra V4.3).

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
