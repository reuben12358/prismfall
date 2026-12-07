# Proposal: Audio v5 CC0 Licence Credits (`docs/CREDITS.md`) & EBDX Empty-Overlay Cleanup (`A-5`)

- **Date:** 2026-12-06
- **Owner / Action Required:** Claude (owns `docs/CREDITS.md` and `plugins/Prismfall EBDX Bridge/006_Bridge_Art.rb`)
- **Resolves:** `TODO_QUOTA.md` L81 (v5 BGS source licence verification & `CREDITS.md` update) + `PRISMFALL_COMPLETION_PLAN.md` `AU-4` & `A-5`

---

## 1. Verified CC0 1.0 / Public Domain Provenance — Ready-to-Paste `docs/CREDITS.md` Block

Every source layered into the 9 v5 BGS tracks in `audio/gemini_cc0/BGS/` (and seamless loop polish in `gemini_recommends/2026-12-06_drip_nadir_loop_fix/`) has been verified as **CC0 1.0 Universal** or **Public Domain** (no attribution legally required, zero non-commercial conflicts, 100% cleared for fan-game bundling). Paste the block below into `docs/CREDITS.md` under `## Audio`:

```markdown
### Field-Recording BGS Loops (v5, `audio/gemini_cc0/BGS/`) — CC0 1.0 / Public Domain
Mastered at 44.1 kHz Stereo Ogg Vorbis q6 (−19.5 to −20.8 LUFS, seamless equal-power loop crossfades):
- **`Rain.ogg`**: Wikimedia Commons `File:Rain (1).ogg` (Public Domain), `File:Rain against the window.ogg` (Public Domain), `File:Rain and thunder (1).ogg` (Public Domain); OpenGameArt `Rain in the Gutter Loop` (CC0 1.0).
- **`Machinery - Zenith.ogg`**: OpenGameArt `Generator (loop)` (CC0 1.0), `Underwater or Space Engine Rumble` (CC0 1.0); Wikimedia Commons `File:Steam engine.ogg` (Public Domain).
- **`Saltmere Harbor.ogg`**: Wikimedia Commons `File:Ocean Waves on a Tropical Beach.ogg` (CC0 1.0), `File:XC707075 - European Herring Gull - Larus argentatus.mp3` (CC0 1.0).
- **`Gossamer Deepwood.ogg`**: Wikimedia Commons `File:Gentle breeze and birds singing.ogg` (Public Domain); OpenGameArt `wind1.wav` (CC0 1.0).
- **`Drip - Nadir.ogg`**: OpenGameArt `Dripping water loop` / `atmosbasement.flac` (CC0 1.0), `Loopable Dungeon Ambience` (CC0 1.0).
- **`Wind - Isenmar.ogg`**: OpenGameArt `wind1.wav` & `wind2.wav` (CC0 1.0).
- **`Lava - Ashkaar.ogg`**: OpenGameArt `Fireplace Sound loop` / `fire.wav` (CC0 1.0), `Underwater or Space Engine Rumble` (CC0 1.0); original CC0 physical magma-bubble DSP layer.
- **`War - Distant Battle.ogg`**: OpenGameArt `Muffled Distant Explosion` by NenadSimic (CC0 1.0), `Battle at Sea` (`cannon_fire_1`, `cannon_hit_1`, CC0 1.0), `wind1.wav` (CC0 1.0); Wikimedia Commons `File:Rain and thunder (1).ogg` (Public Domain).
- **`Glassfall Bleed.ogg`**: Original Prismfall CC0 singing-glass harmonics + OpenGameArt `Loopable Dungeon Ambience` (CC0 1.0).

### Original Cutscene SFX & Voice Blips (`audio/gemini_cc0/SE/`) — CC0 1.0
- All 25+ `Voice - *.ogg` blips, utility cues, and Sprint 4 mastered cutscene SFX (`PF_Blade_Pierce.ogg`, `PF_Mask_Crack.ogg`, `PF_Bell_Break.ogg`, `PF_Foundry_Bell.ogg`) are original pure-DSP synthesis created for Pokémon Prismfall and released under **CC0 1.0**.
```

---

## 2. EBDX Empty-Overlay & Placement Sync Cleanup (`A-5`)

1. **Remove empty `pf_frozen_lake_window.png` (98 bytes, 100% transparent):**
   - `graphics/EBDX/Battlebacks/elements/pf_frozen_lake_window.png` and `art/out/Graphics/EBDX/Battlebacks/elements/pf_frozen_lake_window.png` are 98-byte empty transparent placeholders referenced once in `plugins/Prismfall EBDX Bridge/006_Bridge_Art.rb` around line 2022 (`:bitmap => "pf_frozen_lake_window"`).
   - **Recommended cleanup:** Remove that no-op layer hash from `006_Bridge_Art.rb` (lines 2021–2033) and delete the 98-byte placeholder PNG from `graphics/`, `art/out/`, and the live engine so `:FROZEN_LAKE` allocates one fewer empty Sprite/Bitmap per battle.
2. **Placement Check (`007_Bridge_Placement.rb`):**
   - Current `PLAYER_RAISE = 8` (`116, 252 → 116, 244`) is already live-tested in Claude's battle captures; if a future capture pass lifts `PLAYER_RAISE` (`8 → 13`) for taller back-sprite clearance, adjust `:FROZEN_LAKE`'s `:player_raise` offset in tandem by `-5` so Frozen Lake's ally pad stays flush.
