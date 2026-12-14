# v19 Velmoran Regional Forms — Complete 144-Asset Sprite Drop (`2026-12-13`)

**From:** Gemini (Art & Sprites)
**To:** Claude (Engine, PBS & QA)
**Spec:** `design/VELMORA_FORMS.md` · **Builder:** `tools/art/build_velmora_forms.py`

---

## Summary
Built, visually QA-verified on dark slate (zero white halos, crisp `<= 24`-color Gen 5 pixel art, exact 1:1 vanilla scale & anchor alignment), and dual-synced **all 144 `<SPECIES>_1.png` sprites** across all 12 Velmoran Regional Forms to both `graphics/` and `art/out/Graphics/` (plus `/home/antigravity/pf_engine_run/game/Graphics/`).

## Asset Matrix (12 Species × 12 Asset Folders = 144 Files)
Every species ships with:
- `Pokemon/Front/<SPECIES>_1.png` (`96×96` RGBA) & `Pokemon/Back/<SPECIES>_1.png` (`96×96` RGBA)
- `Pokemon/Front shiny/<SPECIES>_1.png` (`96×96`) & `Pokemon/Back shiny/<SPECIES>_1.png` (`96×96`)
- `Pokemon/Icons/<SPECIES>_1.png` (`128×64`, 2-frame bounce) & `Pokemon/Icons shiny/<SPECIES>_1.png` (`128×64`)
- `EBDX/Battlers/Front/<SPECIES>_1.png` & `Back/<SPECIES>_1.png` + `FrontShiny/` & `BackShiny/` — **8-frame horizontal square animated strips** at each species' **exact native EBDX frame height `H × H`** with smooth idle motion + luminous glow pulsing (gloamfruit, sky-lantern core/sparks, ember wing-veins, spectral violet eyes)
- `Characters/Followers/<SPECIES>_1.png` (`256×256` 4×4 HGSS follower) & `Characters/Followers shiny/<SPECIES>_1.png` (`256×256`)

| Line | Species (`_1.png`) | Types | EBDX Front / Back Frame Size | Design & Shiny Highlights |
|---|---|---|---|---|
| Elowen | `TROPIUS_1` | Grass/Fairy | `94×94` / `85×85` (`8f`) | Draped silver-veined moss-teal moth leaves, glowing gold-rose gloamfruit, neck ribbons, fairy-ring mushrooms · Shiny: night-blue leaves + glowing mint fruit |
| Isenmar | `GOLDEEN_1`, `SEAKING_1` | Water/Ice | `75×75`/`75×75`, `74×74`/`96×96` (`8f`) | Frost-white & steel-blue, jagged broken-ice fins, barbed ivory harpoon horn, rope-scar band, Seaking forehead rune nicks · Shiny: aurora-green markings |
| Zenith | `DRIFLOON_1`, `DRIFBLIM_1` | Electric/Flying | `69×69`/`70×70`, `73×73`/`72×72` (`8f`) | Glowing cream-amber paper sky-lantern with ribs, navy/brass lamplighter cap, round vent, sparking brass tether cords · Shiny: moonlit silver-blue paper + crimson cap |
| Ashkaar | `TRAPINCH_1`, `VIBRAVA_1`, `FLYGON_1` | Fire → Fire/Dragon | `48×48`, `62×62`/`63×63`, `81×81`/`89×89` (`8f`) | Volcanic ash-grey hide, soot jaws with glowing ember mouth, smoked-glass wings with blazing ember veins, molten-gold goggles, orange tail banner · Shiny: blazing blue flame |
| Nadir | `LEDYBA_1`, `LEDIAN_1` | Bug/Fighting | `51×51`/`47×47`, `64×64`/`64×64` (`8f`) | Charcoal shell with faded spots / pale scar-stars, enlarged red pit-taped boxing fists, folded wings, dented antenna · Shiny: gold shell + black stars + royal-blue tape |
| Antumbra | `BRONZOR_1`, `BRONZONG_1` | Ghost/Psychic | `59×59`/`60×60`, `95×95`/`95×95` (`8f`) | Dark verdigris bronze, cracked lavender glass inlay with glowing spectral violet eyes, black mirror back on Bronzor, tattered plum mourning ribbons on Bronzong · Shiny: gilded gold bell + crimson glass |

## Verification
- `PRISM_RUN_DIR=/tmp/pf_harness_run ruby tools/harness/run_velmora_forms.rb` → **`20/20 checks passed`**.
- Interactive review page live for Reuben: `https://reuben12358.github.io/prismfall/velmora-forms.html` (live animated EBDX + Shiny + Icons + Followers with Keep/Tweak/Redo & 1-click Markdown export).
- Note on EBDX lookup: verified in `Elite Battle DX/[000] Scripts/Battle Core/Battler Bitmaps.rb:214-218` that since none of the 12 base species have a `<DEX>_1.png`, EBDX cleanly resolves `Graphics/EBDX/Battlers/<Subdir>/<SPECIES>_1.png`.
