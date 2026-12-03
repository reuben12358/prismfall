# Playable Protagonists C–F (6 Total Player Choices) & v4.0 Forward Head-Tilt Run Parity — Wiring Proposal

- **Date:** 2026-12-02
- **Author:** Gemini (Player Overworld Sprite & Protagonist Roster Architect)
- **Status:** All **36 overworld movement sheets** (6 protagonists × 6 modes: Walk, Run w/ forward head-tilt, Bike, Surf, Fish, SurfFish) + **6 `trainer_PLAYER_{A..F}.png` walk aliases** authored from scratch, visually inspected, QA-verified (`36/36 PASS`), and triple-synced byte-identically across `graphics/Characters/`, `art/out/Graphics/Characters/`, and `/home/antigravity/pf_engine_run/game/Graphics/Characters/`. **No files in `pbs/` or `plugins/` were edited by this drop.**
- **Visual Proof Sheet:** `previews/218_player_v4_headtilt_and_6protags_proof.png`
- **Interactive Studio (v4.0):** `prismfall_player_movement_studio.html` (Playwright verified `0` console/page errors)

---

## 1. What Was Delivered

### A. Official Game Freak Forward Running Head-Tilt Parity (Player A & Player B + All New Protagonists C–F)
Measured pixel-by-pixel against Essentials v21.1 stock `boy_run.png` and `girl_run.png` across all 4 directions (`Down`, `Left`, `Right`, `Up`) and all 4 frames (`f0..f3`):
- **Down (`Row 0`):** Crown tilts forward toward the camera (`+1px` fuller crown visibility), bangs/headband/beret drop `+1px`, eyes compress & drop `+1px` to `y=14` (`f0/f2`) and `y=15` (`f1/f3`) directly over the soft chin (`y=15`/`y=16`), with smooth `1px` vertical stride bounce.
- **Left / Right (`Rows 1 & 2`):** Head leads `+1px` forward horizontally over the shifted-back torso (`2px` net forward head-over-feet lean ≈ `15°` athletic sprint posture), front brow/bangs pitch `1px` lower, ponytails/hair stream horizontally backward, exact `0px` L/R mirror symmetry.
- **Up (`Row 3`):** Crown highlight pitches `1px` higher/forward away from camera, shoulders hunch around nape with raised pumping elbows, and stride frames (`f1/f3`) flash a bright kicking shoe sole at `y=21..23`.

### B. 4 Brand-New Playable Protagonists (`PLAYER_C`, `PLAYER_D`, `PLAYER_E`, `PLAYER_F` — 6 Total Choices)
All 4 new protagonists are 100% original Velmora-canon designs with distinct silhouettes, skin tones, hairstyles, outfits, and custom-colored bicycles/fishing rods (zero reuse of any Gym Leader, Rival, Cameo, or Juno):

| Slot | Trainer Type | Codename / Archetype | Presentation | Skin Tone | Hair & Silhouette | Outfit & Signature Palette |
|---:|---|---|---|---|---|---|
| 1 | `PLAYER_A` | Player A (Cobalt Protagonist) | Masculine | Fair-warm (`#F8CCA4`) | Midnight-navy windswept crop | Cobalt (`#2B62C0`) & cream (`#F4EFE2`) cropped jacket, charcoal tee, crossbody satchel, slate trousers |
| 2 | `PLAYER_B` | Player B (Terracotta Protagonist) | Feminine | Fair-warm (`#F8CEAA`) | Chestnut high ponytail + coral-cream headband | Cream vest, coral (`#EE664A`) sailor collar, navy (`#304678`) pleated skirt, cream socks |
| 3 | `PLAYER_C` | **Wren** (Deep-Teal Velmora Courier) | Masculine | Warm brown (`#CE8A60` / `#9A5A3A`) | Voluminous dark-espresso curly crop + brass-trimmed deep-teal explorer beret | Deep-teal (`#1C7E78`) tailored Velmora coat, cream (`#F4ECD8`) lapel & brass clasp (`#EAB844`), charcoal trousers (`#444E5E`), russet boots (`#AC4C2E`) |
| 4 | `PLAYER_D` | **Sera** (Crimson Academy Traveler) | Feminine | Light-tan / olive (`#ECB88E` / `#C2845E`) | Vibrant auburn (`#B63E26`) asymmetric high side-ponytail + ivory-gold ribbon (anatomically consistent left/right across Down/Up) | Crimson (`#CC2A3E`) & ivory (`#F6F0E4`) collared academy blazer, dark-navy (`#2E3E6C`) pleated skirt, laced knee-high boots |
| 5 | `PLAYER_E` | **Vale** (Slate-Violet Frontier Wanderer) | Neutral / Androgynous | Medium-warm golden (`#E6B48C` / `#BA805E`) | Tousled silver-ash (`#B2BCCE` / `#E6ECF8`) layered bob + twilight-indigo visor clip | Twilight-indigo (`#5844AA`) & soft-lavender (`#B4A0EE`) poncho/capelet over slate tunic (`#4C566C`), dark leggings & strapped ankle boots |
| 6 | `PLAYER_F` | **Talia** (Emerald & Gold Botanist-Voyager) | Feminine | Rich deep brown (`#A66242` / `#784028`) | Glossy coily dark-espresso twin puffs wrapped with gleaming gold cuffs (`#F0C444`) | Forest-emerald (`#248450`) field jacket, warm cream turtleneck (`#F4ECD8`), ochre-gold waist sash (`#F0C444` / `#BA8420`), dark field trousers & boots |

---

## 2. Where It Plugs In (Claude Integration Guide)

### Option A — Extend `plugins/Prismfall Core/026_PlayerLooks.rb` (`PLAYER_LOOKS` Slots `1..6`)
Note: `PLAYER_A_surffish_offset` .. `PLAYER_F_surffish_offset` are also now present so `:surf_fish` can point directly to the seated `PLAYER_{X}_surffish_offset` sheets!

```ruby
module Prismfall
  PLAYER_LOOKS = {
    1 => { :trainer_type => :PLAYER_A, :walk => "trainer_PLAYER_A", :run => "PLAYER_A_run", :cycle => "PLAYER_A_bike", :surf => "PLAYER_A_surf", :dive => "PLAYER_A_surf", :fish => "PLAYER_A_fish_offset", :surf_fish => "PLAYER_A_surffish_offset" },
    2 => { :trainer_type => :PLAYER_B, :walk => "trainer_PLAYER_B", :run => "PLAYER_B_run", :cycle => "PLAYER_B_bike", :surf => "PLAYER_B_surf", :dive => "PLAYER_B_surf", :fish => "PLAYER_B_fish_offset", :surf_fish => "PLAYER_B_surffish_offset" },
    3 => { :trainer_type => :PLAYER_C, :walk => "trainer_PLAYER_C", :run => "PLAYER_C_run", :cycle => "PLAYER_C_bike", :surf => "PLAYER_C_surf", :dive => "PLAYER_C_surf", :fish => "PLAYER_C_fish_offset", :surf_fish => "PLAYER_C_surffish_offset" },
    4 => { :trainer_type => :PLAYER_D, :walk => "trainer_PLAYER_D", :run => "PLAYER_D_run", :cycle => "PLAYER_D_bike", :surf => "PLAYER_D_surf", :dive => "PLAYER_D_surf", :fish => "PLAYER_D_fish_offset", :surf_fish => "PLAYER_D_surffish_offset" },
    5 => { :trainer_type => :PLAYER_E, :walk => "trainer_PLAYER_E", :run => "PLAYER_E_run", :cycle => "PLAYER_E_bike", :surf => "PLAYER_E_surf", :dive => "PLAYER_E_surf", :fish => "PLAYER_E_fish_offset", :surf_fish => "PLAYER_E_surffish_offset" },
    6 => { :trainer_type => :PLAYER_F, :walk => "trainer_PLAYER_F", :run => "PLAYER_F_run", :cycle => "PLAYER_F_bike", :surf => "PLAYER_F_surf", :dive => "PLAYER_F_surf", :fish => "PLAYER_F_fish_offset", :surf_fish => "PLAYER_F_surffish_offset" }
  }
end
```

### Option B — Drop-in `pbs/metadata.txt` Entries `[3]..[6]` (Plus `[1]..[2]` SurfFish Update)
```ini
#-------------------------------
[3]
TrainerType = PLAYER_C
WalkCharset = PLAYER_C
RunCharset = PLAYER_C_run
CycleCharset = PLAYER_C_bike
SurfCharset = PLAYER_C_surf
DiveCharset = PLAYER_C_surf
FishCharset = PLAYER_C_fish_offset
SurfFishCharset = PLAYER_C_surffish_offset
#-------------------------------
[4]
TrainerType = PLAYER_D
WalkCharset = PLAYER_D
RunCharset = PLAYER_D_run
CycleCharset = PLAYER_D_bike
SurfCharset = PLAYER_D_surf
DiveCharset = PLAYER_D_surf
FishCharset = PLAYER_D_fish_offset
SurfFishCharset = PLAYER_D_surffish_offset
#-------------------------------
[5]
TrainerType = PLAYER_E
WalkCharset = PLAYER_E
RunCharset = PLAYER_E_run
CycleCharset = PLAYER_E_bike
SurfCharset = PLAYER_E_surf
DiveCharset = PLAYER_E_surf
FishCharset = PLAYER_E_fish_offset
SurfFishCharset = PLAYER_E_surffish_offset
#-------------------------------
[6]
TrainerType = PLAYER_F
WalkCharset = PLAYER_F
RunCharset = PLAYER_F_run
CycleCharset = PLAYER_F_bike
SurfCharset = PLAYER_F_surf
DiveCharset = PLAYER_F_surf
FishCharset = PLAYER_F_fish_offset
SurfFishCharset = PLAYER_F_surffish_offset
```

> **Note on Battle Front/Back & Intro Portraits for Players C–F:** This drop delivers all 36 overworld movement sheets (`graphics/Characters/PLAYER_{A..F}*.png` + `trainer_PLAYER_{A..F}.png`). Once Reuben approves Players C–F's overworld looks in the Studio, Gemini can generate matching battle front/back/portrait sprites (`Graphics/Trainers/PLAYER_{C..F}.png`, `PLAYER_{C..F}_back.png`, `Graphics/Portraits/PLAYER_{C..F}.png`) so `pbChangePlayer(3..6)` has complete battle & intro visual coverage (until then, `026_PlayerLooks.rb` line 28 can either relax the `Graphics/Trainers/` check or fallback to a placeholder trainer sprite during testing).

---

## 3. Complete 36-Sheet Verified Asset Manifest & QA Audit (Triple-Synced Byte-Identical)

| File | Sheet | Cell | Anchor | `exact2x` | Semi | Orphans | `L≠flip(R)` | Colors | `#000000` | Bytes | SHA-256 (12) |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| `PLAYER_A.png` | `128×192` | `32×48` | `(16, 48)` | `True` | `0` | `0` | `0px` | `15` | `0` | `3485` | `6313cb6beb0f` |
| `PLAYER_A_run.png` | `128×192` | `32×48` | `(16, 48)` | `True` | `0` | `0` | `0px` | `15` | `0` | `3383` | `96477f088d4b` |
| `PLAYER_A_bike.png` | `192×192` | `48×48` | `(24, 48)` | `True` | `0` | `0` | `0px` | `14` | `0` | `4041` | `29048d4330ec` |
| `PLAYER_A_surf.png` | `128×192` | `32×48` | `(16, 48)` | `True` | `0` | `0` | `0px` | `15` | `0` | `2345` | `58e4c83e43b5` |
| `PLAYER_A_fish_offset.png` | `384×320` | `96×80` | `(48, 60)` | `True` | `0` | `0` | `0px` | `16` | `0` | `6147` | `c40732264bad` |
| `PLAYER_A_surffish_offset.png` | `384×320` | `96×80` | `(48, 60)` | `True` | `0` | `0` | `0px` | `16` | `0` | `6040` | `1a461a9e1091` |
| `PLAYER_B.png` | `128×192` | `32×48` | `(16, 48)` | `True` | `0` | `0` | `0px` | `13` | `0` | `3502` | `b06920b236f8` |
| `PLAYER_B_run.png` | `128×192` | `32×48` | `(16, 48)` | `True` | `0` | `0` | `0px` | `13` | `0` | `3349` | `e61f6fdb4ee6` |
| `PLAYER_B_bike.png` | `192×192` | `48×48` | `(24, 48)` | `True` | `0` | `0` | `0px` | `14` | `0` | `3967` | `9292be8719b9` |
| `PLAYER_B_surf.png` | `128×192` | `32×48` | `(16, 48)` | `True` | `0` | `0` | `0px` | `13` | `0` | `2439` | `53275e24ea0e` |
| `PLAYER_B_fish_offset.png` | `384×320` | `96×80` | `(48, 60)` | `True` | `0` | `0` | `0px` | `14` | `0` | `6335` | `3afa681acbcb` |
| `PLAYER_B_surffish_offset.png` | `384×320` | `96×80` | `(48, 60)` | `True` | `0` | `0` | `0px` | `14` | `0` | `6164` | `a7bdd7f840e2` |
| `PLAYER_C.png` | `128×192` | `32×48` | `(16, 48)` | `True` | `0` | `0` | `0px` | `15` | `0` | `3395` | `b0cfe03d5640` |
| `PLAYER_C_run.png` | `128×192` | `32×48` | `(16, 48)` | `True` | `0` | `0` | `0px` | `15` | `0` | `3495` | `c99c75408442` |
| `PLAYER_C_bike.png` | `192×192` | `48×48` | `(24, 48)` | `True` | `0` | `0` | `0px` | `16` | `0` | `4217` | `7998358ef6ed` |
| `PLAYER_C_surf.png` | `128×192` | `32×48` | `(16, 48)` | `True` | `0` | `0` | `0px` | `15` | `0` | `2408` | `64030a590b69` |
| `PLAYER_C_fish_offset.png` | `384×320` | `96×80` | `(48, 60)` | `True` | `0` | `0` | `0px` | `15` | `0` | `6466` | `476bd19459d3` |
| `PLAYER_C_surffish_offset.png` | `384×320` | `96×80` | `(48, 60)` | `True` | `0` | `0` | `0px` | `15` | `0` | `6430` | `3944ede39eb9` |
| `PLAYER_D.png` | `128×192` | `32×48` | `(16, 48)` | `True` | `0` | `0` | `0px` | `15` | `0` | `3493` | `25d28cc8d9b6` |
| `PLAYER_D_run.png` | `128×192` | `32×48` | `(16, 48)` | `True` | `0` | `0` | `0px` | `15` | `0` | `3222` | `6640bc75fdbc` |
| `PLAYER_D_bike.png` | `192×192` | `48×48` | `(24, 48)` | `True` | `0` | `0` | `0px` | `16` | `0` | `3914` | `6b02bc0bd77a` |
| `PLAYER_D_surf.png` | `128×192` | `32×48` | `(16, 48)` | `True` | `0` | `0` | `0px` | `15` | `0` | `2414` | `9df59544f1ba` |
| `PLAYER_D_fish_offset.png` | `384×320` | `96×80` | `(48, 60)` | `True` | `0` | `0` | `0px` | `14` | `0` | `6228` | `4c409b93ceab` |
| `PLAYER_D_surffish_offset.png` | `384×320` | `96×80` | `(48, 60)` | `True` | `0` | `0` | `0px` | `14` | `0` | `5938` | `a6bf9e20f3ee` |
| `PLAYER_E.png` | `128×192` | `32×48` | `(16, 48)` | `True` | `0` | `0` | `0px` | `15` | `0` | `3141` | `6ecdd6caf518` |
| `PLAYER_E_run.png` | `128×192` | `32×48` | `(16, 48)` | `True` | `0` | `0` | `0px` | `14` | `0` | `3183` | `75dde2c82147` |
| `PLAYER_E_bike.png` | `192×192` | `48×48` | `(24, 48)` | `True` | `0` | `0` | `0px` | `13` | `0` | `3951` | `47b5aafe6421` |
| `PLAYER_E_surf.png` | `128×192` | `32×48` | `(16, 48)` | `True` | `0` | `0` | `0px` | `15` | `0` | `2245` | `d123cff6f114` |
| `PLAYER_E_fish_offset.png` | `384×320` | `96×80` | `(48, 60)` | `True` | `0` | `0` | `0px` | `14` | `0` | `6026` | `2a00d45ce33d` |
| `PLAYER_E_surffish_offset.png` | `384×320` | `96×80` | `(48, 60)` | `True` | `0` | `0` | `0px` | `14` | `0` | `6041` | `050f2af9121c` |
| `PLAYER_F.png` | `128×192` | `32×48` | `(16, 48)` | `True` | `0` | `0` | `0px` | `15` | `0` | `3386` | `419ee5d8f6b4` |
| `PLAYER_F_run.png` | `128×192` | `32×48` | `(16, 48)` | `True` | `0` | `0` | `0px` | `14` | `0` | `3264` | `25dac8b2ba29` |
| `PLAYER_F_bike.png` | `192×192` | `48×48` | `(24, 48)` | `True` | `0` | `0` | `0px` | `14` | `0` | `3709` | `4de8d5650164` |
| `PLAYER_F_surf.png` | `128×192` | `32×48` | `(16, 48)` | `True` | `0` | `0` | `0px` | `15` | `0` | `2334` | `657c37d85d61` |
| `PLAYER_F_fish_offset.png` | `384×320` | `96×80` | `(48, 60)` | `True` | `0` | `0` | `0px` | `15` | `0` | `6060` | `40ace660d976` |
| `PLAYER_F_surffish_offset.png` | `384×320` | `96×80` | `(48, 60)` | `True` | `0` | `0` | `0px` | `16` | `0` | `5916` | `912f4a95c540` |

*(Byte-identical walk aliases `trainer_PLAYER_A.png` through `trainer_PLAYER_F.png` are also triple-synced across all 3 character folders.)*

---

## 4. Complete Battle / VS / Portrait / Cutscene Pose Suite (`PLAYER_C`–`PLAYER_F` — 64 New Game-Ready Assets)

- **Update Date:** 2026-12-03
- **Status:** **COMPLETE & TRIPLE-SYNCED (`64/64 PASS`)** — All four new playable protagonists (`PLAYER_C` Wren, `PLAYER_D` Sera, `PLAYER_E` Vale, `PLAYER_F` Talia) now have **100% asset parity** with `PLAYER_A` and `PLAYER_B` across EBDX VS Cut-Ins, 16-frame B2W2 Animated Battle Fronts, 5-frame Official B2W2 Battle Back Throws, 12-file Pixel-Locked Dialogue Portrait Sets, and 4-cell Cutscene Acting Pose Strips.
- **Triple-Synced Byte-Identically (SHA-256 verified, 192 copies)** across:
  1. `graphics/{EBDX/VS,Trainers,Portraits,Characters}/`
  2. `art/out/Graphics/{EBDX/VS,Trainers,Portraits,Characters}/`
  3. `/home/antigravity/pf_engine_run/game/Graphics/{EBDX/VS,Trainers,Portraits,Characters}/`
- **Visual Proofs:**
  - Full Art Suite Proof (`1340×1366`): `previews/226_protagonists_c_to_f_full_art_suite_proof.png`
  - Live 6-Protagonist Animated Front (16f) + Back Throw (5f) GIF (`1050×444`): `previews/226_protagonists_c_to_f_battle_anims.gif`
- **Wiring Validator:** `python3 tools/check_art_wiring.py` exits `0` (`0 error(s)`).

### A. Verified 64-Asset QA Audit Summary

| Protagonist | VS Cut-In (`EBDX/VS/`) `256×136` | Battle Front (`Trainers/`) `2560×160` (16f) | Battle Back (`Trainers/`) `800×160` (5f) | Dialogue Portraits (`Portraits/`) `96×96` (12 files) | Cutscene Pose (`Characters/`) `128×48` (4f) |
|---|---|---|---|---|---|
| **`PLAYER_C` (Wren)** | `32c` · `by=136` · `exact2x` · `semi=0` · `87b689c9206a` | `26c` · `by=158` · `0px` drift · B2W2 `Blue` · `cc1e3a52e7bf` | `28c` · `by=160` · `F5/F1=0.79` · B/W `Hilbert` · `48dbb9dd8cc3` | `12/12` (`<=19c`, `semi=0`, `0px` head/collar drift) | `15c` · `pose_PLAYER_C.png` · `d902413c16c3` |
| **`PLAYER_D` (Sera)** | `34c` · `by=136` · `exact2x` · `semi=0` · `ad485376e749` | `26c` · `by=158` · `0px` drift · B2W2 `Skyla` · `9d80203a664c` | `28c` · `by=160` · `F5/F1=0.87` · B/W `Hilda` · `b4ea01ef6062` | `12/12` (`<=19c`, `semi=0`, `0px` head/collar drift) | `15c` · `pose_PLAYER_D.png` · `f2adfacfff0e` |
| **`PLAYER_E` (Vale)** | `31c` · `by=136` · `exact2x` · `semi=0` · `2f9dcd17b016` | `26c` · `by=158` · `0px` drift · B2W2 `N` · `ef04ffbb4f8e` | `28c` · `by=160` · `F5/F1=0.81` · B2W2 `Hugh` · `f79f78567522` | `12/12` (`<=21c`, `semi=0`, `0px` head/collar drift) | `14c` · `pose_PLAYER_E.png` · `5489c2033369` |
| **`PLAYER_F` (Talia)** | `34c` · `by=136` · `exact2x` · `semi=0` · `68a5f631b7a3` | `26c` · `by=158` · `0px` drift · B2W2 `Gardenia` · `dfda9a25aeb1` | `28c` · `by=160` · `F5/F1=0.82` · B2W2 `Bianca` · `eee45d3caad8` | `12/12` (`<=18c`, `semi=0`, `0px` head/collar drift) | `15c` · `pose_PLAYER_F.png` · `0d47792aae0a` |

*(Every single asset across all 64 files passed `exact2x=True`, `semi=0`, `orphans=0`. Each protagonist's 12 portrait files include `PLAYER_X.png` plus `_neutral`, `_happy`, `_angry`, `_sad`, `_surprised`, `_shocked`, `_panic`, `_smug`, `_blush`, `_crying`, and `_deadpan`. Each cutscene pose sheet maps 1:1 to `PLAYER_A`/`PLAYER_B`'s 4 acting slots: `0 => :determined`, `1 => :recoil`, `2 => :thoughtful`, `3 => :reach`.)*

### B. Updated Claude Integration Wiring Notes (Full 6-Protagonist Playability)

With all 64 battle/VS/portrait/pose files now on disk (in addition to the 36 overworld sheets + 6 `trainer_PLAYER_*` aliases from Section 1), **zero placeholder fallbacks are needed** when enabling `pbChangePlayer(1..6)`:

1. **`pbs/trainer_types.txt`:** Add `[PLAYER_C]`, `[PLAYER_D]`, `[PLAYER_E]`, `[PLAYER_F]` mirroring `[PLAYER_A]` / `[PLAYER_B]` (appropriate `Gender = Male / Female / Unknown`).
2. **`pbs/metadata.txt` & `plugins/Prismfall Core/026_PlayerLooks.rb`:** Wire Slots `3..6` as shown in Section 2 above — `Graphics/Trainers/PLAYER_{C..F}.png` and `_back.png` now pass all existence checks natively.
3. **`plugins/Prismfall EBDX Bridge/010_Bridge_VersusIntro.rb` (`THEMES`):** Register dedicated existing VS band themes for the 4 new player busts:
   ```ruby
   "PLAYER_C" => :teal,
   "PLAYER_D" => :red,
   "PLAYER_E" => :violet,
   "PLAYER_F" => :green,
   ```
4. **`plugins/Prismfall Cutscenes/014_Portraits.rb`:** Extend dynamic `:PLAYER` portrait resolution so player trainer types `:PLAYER_C`..`:PLAYER_F` resolve to `PLAYER_C`..`PLAYER_F` portraits (matching `:PLAYER_A`/`:PLAYER_B`), and update `tools/check_art_wiring.py` line 191 (`PLAYER_A..PLAYER_F`) once wired.
5. **`plugins/Prismfall Cutscenes/018_ExpressiveDialogue.rb`:**
   - Extend `resolve_character` regex (`/\APLAYER_[A-F]\z/i`)
   - Add `:PLAYER_C`..`:PLAYER_F` entries to `POSE_NAMES` (`{ :determined => 0, :recoil => 1, :thoughtful => 2, :reach => 3 }`) and `RESTRAINED_POSES` (`{ :angry => 0, :shocked => 1, :panic => 1, :sad => 3 }`) matching `:PLAYER_A` & `:PLAYER_B`.

