# Prismfall Research Log & External Reference Index

> **MANDATORY RESEARCH CAPTURE RULE (Reuben, 2026-12-05):**
> Whenever Reuben asks us to research ANY topic (game design, fangame benchmarks, pixel art techniques, engine mechanics, music/audio sources, sprite references, licensing, etc.):
> 1. Distill the actionable findings, benchmarks, URLs, and gotchas into this file (or the relevant domain reference in `prismfall_brain/references/`).
> 2. Re-save the `prismfall-brain` skill (`save_skill(overwrite=True, skill_dir=...)`).
> 3. Sync the updated `prismfall_brain/` folder to `gemini_brain/` in the repo on the next push so Claude and future sessions share it immediately.

---

## 1. CC0 1.0 / Public Domain BGS v5 Field-Audio Source Provenance (For `docs/CREDITS.md`)
*Extracted from `cc0_bgs_v5_upgrade/BEFORE_VS_AFTER_REPORT.md` (2026-11-24). All 9 loops are `20.000 s` (`882,000` samples @ `44.1 kHz` Stereo Ogg Vorbis `-q:a 6`, `-19.5 LUFS`, `TP <= -2.0 dBTP`, equal-power 4.0s crossfade, `LOOPSTART=0` / `LOOPLENGTH=882000`). 100% CC0 1.0 Universal / Public Domain.*

| BGS File | Verified CC0 1.0 / Public Domain Sources |
| :--- | :--- |
| `Rain.ogg` | Wikimedia Commons `File:Rain (1).ogg` (PD), `File:Rain against the window.ogg` (PD), `File:Rain and thunder (1).ogg` (PD); OpenGameArt `Rain in the Gutter Loop` (CC0 1.0). *(Initial veranda track dropped after ear-audit caught a 1s voice artifact.)* |
| `Machinery - Zenith.ogg` | OpenGameArt `Generator (loop)` (CC0 1.0), `Underwater or Space Engine Rumble` (CC0 1.0); Wikimedia Commons `File:Steam engine.ogg` (PD, pitched 0.62×). |
| `Saltmere Harbor.ogg` | Wikimedia Commons `File:Ocean Waves on a Tropical Beach.ogg` (CC0 1.0), `File:XC707075 - European Herring Gull - Larus argentatus.mp3` (CC0 1.0). |
| `Gossamer Deepwood.ogg` | Wikimedia Commons `File:Gentle breeze and birds singing.ogg` (PD); OpenGameArt `wind1.wav` (CC0 1.0). |
| `Drip - Nadir.ogg` | OpenGameArt `Dripping water loop / atmosbasement.flac` (CC0 1.0), `Loopable Dungeon Ambience` (CC0 1.0). *(Seam fixed 2026-11-26 to 0.1 dB.)* |
| `Wind - Isenmar.ogg` | OpenGameArt `wind1.wav` & `wind2.wav` (CC0 1.0, dual stereo-paired). |
| `Lava - Ashkaar.ogg` | OpenGameArt `Fireplace Sound loop / fire.wav` (CC0 1.0), `Underwater or Space Engine Rumble` (CC0 1.0) + original CC0 physical Minnaert magma-bubble acoustics layer. |
| `War - Distant Battle.ogg` | OpenGameArt `Muffled Distant Explosion / NenadSimic` (CC0 1.0), `Battle at Sea / cannon_fire_1 & cannon_hit_1` (CC0 1.0), `wind1.wav` (CC0 1.0); Wikimedia Commons `File:Rain and thunder (1).ogg` (PD). |
| `Glassfall Bleed.ogg` | Original Prismfall CC0 singing-glass harmonics + OpenGameArt `Loopable Dungeon Ambience` (CC0 1.0). |

---

## 2. Fangame & Official Game Benchmarks Distilled

### A. BigJRA Walkthrough Density Benchmark (Reborn / Rejuvenation / Desolation)
*Source: BigJRA walkthrough corpus (now codified in repo `design/DENSITY_STANDARD.md`).*
- **Key finding:** Top fangames sustain **25–34 route/gym/dungeon trainers**, **`>= 3` EventMons / static encounters**, recurring **hangouts**, and **collectible chains** per chapter (Glassfall Slivers / 6-step Trading Chain / Mystery Egg / badge-tier encounter tables).
- **Applied to Prismfall:** `900/900` non-legendary species + `54/54` regional forms placed across generic trainers (`tools/trainer_gen/coverage.py`); Wave 1 density systems queued.

### B. Fangame Map Scale & Verticality Study (Rejuvenation V14 / B2W2 / Unbound)
*Full report in `M/FANGAME_MAP_SCALE_AND_VERTICALITY_STUDY.md`; rules codified in skill `prismfall-map-v2`.*
- **Key findings:** Flatness stems from zero cast shadows (`depthkit.py`), `<1`-screen `15×11` PCs (upgraded to `25×18` / `21×16` via `pckit.py`), collapsed building heights (fixed via `1:2:3` staggered skylines up to 22 tiles), ruler-straight 2-row cliffs (upgraded to 4–6 row sculpted cliffs + value-separated lower tiers), starry wallpaper voids (upgraded via `Graphics/Panoramas/`), and giant rectangular interiors (fixed by sculpting the black void).

### C. Game Freak B2W2 Trainer Movement Economy Forensic Study
*Full report in `M/previews/TRAINER_MOVEMENT_ECONOMY_TRIAGE.md`.*
- **Key findings:** Official B2W2 animations (Lance, Steven, Cheren) use **1–2 postures max**, **40–81% pixel-locked lower body**, **0–2px head/foot drift**, and a **Hold → Move → Settle → Hold** cadence where only cloth/cape/hair ripples after the gesture lands.

### D. Pokémon Anime Cutscene Pacing Study (XYZ / Horizons / Masters EX)
*Full bible in `M/ANIME_CUTSCENE_PACING_BIBLE.md` (adapted to in-engine `017_AdvancedAnimations.rb` after `.ogv` retirement).*
- **Key findings:** Disaster/scale payoffs need `2.0–3.2s` to register; use `240ms` digital-zero silence vacuums (`RMS == 0.0`) before impact; deploy Pokémon in cutscenes using the **6-Beat Grammar** (Spatial Threat → Trainer Command → Release Beam/Stance → Move Charge → Clash → Aftermath).

### E. Desolation Dialogue Portrait Forensic Study
*Codified in skill `prismfall-portrait-standard`.*
- **Key findings:** Untouched `SHIV`/`NOVA`/`GARRET` portraits (`96×96`, `48×48` native) fill **79–100%** of the canvas in extreme close-up 3/4 view with hair cropped at the top edge, coloured dark line art, 22–32 colours, and crisp `>= 2px` native irises with sclera on both sides.

---

## 3. External Asset & Art Reference URLs
- **Rejuvenation Official Character / CG CDN References (Squarespace):**
  - Melia (Ch1 Redux / Terajuma / GDC / Kugearen / CG Blacksteeple / CG Picnic V14): `https://images.squarespace-cdn.com/content/v1/6a02f3921797c678bb5367d6/5b71c75e-0adf-4faf-a9e7-d7381a1ded3c/CG_Melia_picnic_v14.png`
  - Alexandra official portraits:
    - `https://images.squarespace-cdn.com/content/v1/6a02f3921797c678bb5367d6/5fa156d1-95d0-49dd-937a-49f37139a822/Alexandra.png`
    - `https://images.squarespace-cdn.com/content/v1/6a02f3921797c678bb5367d6/711f54c6-d086-4f77-b649-4844ef85f372/Alexandra.png`
    - `https://images.squarespace-cdn.com/content/v1/6a02f3921797c678bb5367d6/ef9f0db0-522d-4c08-bd8f-0dc1a844d844/Alexandra.png`
- **Note on Rejuvenation Wiki:** Main wiki is gated by anti-bot challenge — never try to bypass; use official CDN/mirrors or in-repo assets.
- **Game-Dev Agent Skills Reference:** `awesome-gamedev-agent-skills` (adapted into `prismfall-map-v2` §3: sightline guidance, pacing loops, ordered reachability, `3×3` tileable wrap QA, `--require-alpha` checks).

---

## 4. Future Research Entries (Append Chronologically Below)

### 2026-12-05 — Pokémon Rejuvenation Melia Forms & Alexandra Cut-In Lore/Asset Audit
*Triggered by Reuben's cameo review: "melia is a weird case coz she has so many 'forms' that we need to find a good one which thematically/lore wise fits our need" + Alexandra's animated cut-in art.*
- **Melia's 5 Official Rejuvenation V13.5/V14 Forms (verified in `scratch/official_rejuv_v14_cameos/`):**
  1. `CharPosterMelia` / `trainer009` / `vsTrainer9` — Early Act 1 Gearen (short bob, white off-shoulder sunflower sweater). *Too early in her arc.*
  2. `CharPosterMelia_1` / `trainer165` / `vsTrainer165` — Terajuma / Mid-Story (blonde ponytail, white blouse, dark suspender skirt).
  3. `CharPosterMelia_2` — Late GDC mature (loose side-swept blonde hair, white shirt, tie, suspender skirt).
  4. `CharPosterMelia_3` / `trainer231` / `vsTrainer231` (`MELIA_AWAKEN`) — Awakened Archetype celestial form (white-and-gold robe, floating sigils). *Violates `design/CAMEOS.md` Rule of the Glass ("anything bound to their home world's gods stays behind").*
  5. **`CharPosterMelia_4` — Post-Ch15 / `.Karma Files` / V14 Melia** (long flowing golden hair, charcoal sunflower-buckle overalls over dark grey tee, brown leather wristband).
- **Locked Lore Choice ("your call", 2026-12-05):** **`CharPosterMelia_4` (Karma Files / V14 Melia)** — exact match for Prismfall's timeline (Ch7 Venam already recalls being petrified & restored by the Spring of Rejuvenation in Ch14/15; Ch10 Melia looks for *that* Venam and asks *"Everyone keeps telling you what you're for. Have you decided yet?"*, reflecting her post-Archetype identity reclamation while obeying Rule of the Glass).
- **Alexandra (`FESTIVAL_ALEXANDRA`):** Rejuvenation V14 has `CharPosterAlexandra.png` (high-res anime bust art — finger at chin, dark skin, long black hair, plum coat with scalloped purple claw-cuffs & twin lavender V-stripes), `vsPlayer198.png` (side profile), and `trback198.png`, with no native front `trainer*.png`. Built V5 front animation + crisp exact-2× cropped VS cut-in directly from `CharPosterAlexandra.png` (showing both Option A poster-portrait and Option B vs198-portrait in Review Studio).
- **Garret (`FESTIVAL_GARRET`) & Shiv (`FESTIVAL_SHIV`) Directives:** Garret starts from his exact Desolation pose (keeping his short waist-length brown jacket, NEVER a long trench coat) and slowly performs official B2W2 Clay's hat-tip sequence. Shiv never uses N's pose — starts from his exact Desolation open-arms pose and seamlessly transposes into his Desolation VS cut-in cheeky beckoning hand (`come-hither` fingers curled, thumb out).

### 2026-12-05 — Froslass Yuki-onna Folklore/Anime & Lore-Accurate Pokédex Quests Research
*Triggered by Reuben's request: Froslass quest loosely based on its Japanese yokai myth / anime arc + lore-accurate quests for powerful Pokémon based on their Pokédex entries.*
- **Froslass Anime & Folklore Sources:**
  1. **Pokémon Horizons Ep. 160 (*"Yumeko and Roy's Song"*, aired Dec 4, 2026):** Lost in a blizzard, Roy is guided by Misdreavus/ghost-lanterns to a warm hidden mountain cabin kept by *"Yumeko"* (Froslass disguised via telepathy & illusion) who tries to force an eternal "bond" to keep him forever (even Mega-evolving into Mega Froslass). Shattered when told *"a true bond isn't forcing someone to stay, it's genuine care and trust"*; cabin vanishes into driven snow leaving only a **stone cairn and a white flower**.
  2. **Pokémon DP Ep. 116 (*"The Drifting Snorunt"*):** Froslass lures lost travelers in a blizzard with illusions and freezes hostages in ice.
  3. **Pokémon Legends: Arceus Request 82 (*"Traces of a Lost Village"*):** Classic Japanese *Yuki-onna* mountain-hut shelter & broken-vow legend.
  4. **Canonical Pokédex Entries (DPPt / HGSS / SM / SwSh / PLA):** Born from lingering regrets of a woman lost on a snowy mountain; −60 °F breath; knocks on doors in blizzards (*"do not open it"*); freezes beloved humans/Pokémon as neat ice sculptures in her den.
- **Prismfall Engine / Canon Constraints Audited (`gemini_recommends/2026-12-05_froslass-yokai-and-dex-lore-quests/PROPOSAL.md`):**
  - `design/MEGA_EVOLUTION.md` §3.4–3.5: Wild bosses cannot Mega Evolve in Essentials, and Gen 9 Pack 3.2.5 harness doesn't place Legends Z-A Megas yet (`FROSLASSITE` / `CHANDELURITE` reserved as Phase 2 post-Badge 12 hooks once harness upgrades to 3.3.8).
  - `design/EVENT_POKEMON.md` (52 entries) & `design/TRIALS_QUESTS.md` (111 entries): Zero overlap — Gimmighoul (`AN_GIMMIGHOUL_COINS`), Charcadet, Deino, and G-Yamask already have quests, while `POKEMON_AVAILABILITY.md` L48's bare `Spiritomb` and `Larvesta` statics can be cleanly elevated into full Pokédex-lore quests.
  - `design/warden_gates.json` (SPINE Rev 16): Curated 11-quest *"Myths of Velmora"* roster (`Froslass`, `Spiritomb`, `Mimikyu`, `Basculegion`, `Absol`, `Volcarona`, `Hisuian Zoroark`, `Chandelure`, `Annihilape`, `Aegislash`, `Kingambit`) audited against Warden `b+1`/`b+2` type-answer horizons across all 8 kingdoms.

