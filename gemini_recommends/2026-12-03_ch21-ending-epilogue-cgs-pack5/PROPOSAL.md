# Ch21 Ending Epilogue Still CGs — Pack 5 Delivery (`033_Finale.rb` VIGNETTES)

- **Date:** 2026-12-03
- **Author:** Gemini (Ch21 Ending Epilogue CG Stills Illustrator)
- **For:** Claude — Drop-in wiring for `plugins/Prismfall Core/033_Finale.rb` (`VIGNETTES` lines 474–496, `TODO_QUOTA.md` §3 L36 *"the epilogue slides"*)
- **Status:** All **8 bespoke `512×384` (4:3) painterly anime-RPG epilogue still CGs** authored, visually audited at full resolution and 1:1 deployed `512×384`, QA-verified (**`8/8 PASS`**, exact `512×384 RGBA`, fully opaque alpha `255..255`, zero baked text/UI/watermarks/letterboxing, 100% Essentials 96px `y=288..384` dialogue-box safe-zone clearance), and atomically triple-synced (**`24/24` byte-identical copies, `nlink == 1` across all 3 trees, `0` SHA-256 mismatches**) to:
  1. `/home/antigravity/reuben12358/prismfall/graphics/Pictures/`
  2. `/home/antigravity/reuben12358/prismfall/art/out/Graphics/Pictures/`
  3. `/home/antigravity/pf_engine_run/game/Graphics/Pictures/`
- **Scope Guardrail:** Strictly additive new assets only. Zero existing `Pictures/`, `Portraits/`, `plugins/`, `pbs/`, `story/`, `design/`, `tools/`, `audio/`, or `mapgen/` files were modified.
- **Visual Proof Sheet 250 (`1360×920`, `<= 1360×1200px`):** `previews/250_ch21_ending_epilogue_cgs_proof.png` (clean 4×2 full-bleed gallery + 8-panel `y=288` dashed cyan dialogue-box safe-zone verification strip).

---

## 1. Visual, Framing & Technical Contract

- **Aesthetic & Canon Parity:** High-craft painterly anime-RPG event CG illustrations (Rejuvenation V14 / Makoto Shinkai / prestige JRPG still aesthetic, harmonized directly with Prismfall's `Titles/bg_act5.png` Crownhaven architecture & `Titles/bg_act6.png` post-game coastal sunlight).
  - **Aurelian Voss (`pf_epilogue_voss_sunrise.png`):** Verified against `graphics/Portraits/VOSS_neutral.png`, `graphics/EBDX/VS/VOSS.png`, and `story/03_CAST.md` — swept-back dark charcoal hair streaked silver at the temples, angular clean-shaven profile, warm amber-gold eyes, humbled weathered slate-charcoal wool overcoat (no tie or Meridian sunburst pin), grey wool lap blanket, classic antique brass-and-wood spoked wheelchair facing east on Crownhaven's Basilica rooftop terrace.
  - **Warden Sigrun Ashfall (`pf_epilogue_borrowed_sigrun.png`):** Verified against `graphics/EBDX/VS/SIGRUN.png`, `graphics/Portraits/SIGRUN_neutral.png`, and `graphics/Pictures/cg_ch19_draco_brazier_oath_a.png` — deep crimson braided crown + trailing windswept braid, swept bangs, golden-amber eyes, subtle diagonal cheek scar, dark obsidian dragonhide armor with layered scarlet dragonscale pauldrons, gleaming golden dragon-head clasp brooch, and billowing dark-charcoal/scarlet Ashkaar cloak over dusk Crownhaven & dragon-wing cloud silhouettes.
  - **Protagonist-Neutral Sovereign (`pf_epilogue_long_vigil.png`):** Slim, completely gender-neutral dark-gloved hand & tailored slate/gold-trimmed sovereign sleeve cuff so the scene matches **all 6 playable protagonists (`A`–`F`)** equally.
  - **Hollow Ceramic Mask (`pf_epilogue_hollow_seed.png`):** Matte off-white unornamented porcelain mask half matching `cg_ch09_rowan_unmasked_a.png`, resting in dewy dark soil beside shattered violet crystal shards and a sunlit emerald-green seedling.
  - **Linesman's Mug (`pf_epilogue_gilded_chain.png`):** Humble chipped cream-ceramic stoneware mug (`story/03_CAST.md` L72, `story/08_ACT_V.md` L432), zero baked logos/text, steaming gently on the open stone window sill beneath the blazing chained second sun above Crownhaven's gilded towers.
- **Dialogue-Box Safe-Zone (`y=288..384`):** Organic scene geometry (shaded terrace flagstones, shadowed cobblestones, dark rain-slicked plaza slate, dark marble parapet front wall, dark Basilica parapet, dark midnight-sapphire floor reflections, shaded fertile earth, shadowed interior masonry wall beneath the elevated window sill) naturally occupies the bottom 25% of every frame (`y=288..384`), ensuring **zero faces, hands, crystals, mugs, masks, seedlings, or key focal subjects are obscured** by Essentials' 96px message box.
- **Resampling & Format:** Exact 4:3 center crop from `1200×896` → `PIL.Image.Resampling.LANCZOS` downscale to exact **`512×384` RGBA PNG** (zero letterboxing, zero aspect distortion, `alpha extrema == (255, 255)`).

---

## 2. Delivered Asset Manifest & Verified Triple-Sync SHA-256 Table (8/8 PNGs · 24/24 Copies)

All 8 PNGs below are **100% SHA-256 byte-identical** and independent (`nlink == 1`) across `graphics/Pictures/`, `art/out/Graphics/Pictures/`, and `/home/antigravity/pf_engine_run/game/Graphics/Pictures/`:

| # | `033_Finale.rb` Ending / Constant | Vignette Key | Condition (`033_Finale.rb`) | Relative Path (`Graphics/`) | Dimensions | Bytes | `botL` (`y=288..384`) | SHA-256 (3/3 Triple-Sync Match) |
|---:|---|---|---|---|---|---:|---:|---|
| 1 | `VOSS_SUNRISE` *(Homecoming & Unfinished)* | `:voss_sunrise` | `flag(:PC_SPARED_VOSS)` | `Pictures/pf_epilogue_voss_sunrise.png` | `512×384` RGBA | `349,022` | `66.8` | `603575938ebf349500e1e3b42c908b5da44e023ae7b52ec1d3b18672c7cd463a` |
| 2 | `:END_HOMECOMING` | `:one_year_later` | Always in Homecoming | `Pictures/pf_epilogue_homecoming.png` | `512×384` RGBA | `374,986` | `93.9` | `faa6c9869671ee1833a7ffa93aced9476c851c70054c631edd418ca07795c0e1` |
| 3 | `:END_UNFINISHED` | `:last_shatter` | `refusers` (`shatter_slides`) | `Pictures/pf_epilogue_unfinished_shatter.png` | `512×384` RGBA | `315,675` | `56.0` | `8ba9a13518b14319c80dd799450b10b7eadb478c859e3458c462086da7380506` |
| 4 | `:END_LONG_VIGIL` | `:ten_years` | Always in Long Vigil | `Pictures/pf_epilogue_long_vigil.png` | `512×384` RGBA | `309,450` | `63.9` | `b0a1395c8ffc5a35bc267c27bf9923f83ccc1b55363d6a898a63868fe4b870af` |
| 5 | `:END_BORROWED_CROWN` | `:sigrun_roof` | `flag(:SIGRUN_BEARS)` | `Pictures/pf_epilogue_borrowed_sigrun.png` | `512×384` RGBA | `352,432` | `32.1` | `1e5bd578c93593cdc7f9dbb258d592ea73ca8c7a4d97727711a05f22c96307d6` |
| 6 | `:END_CONCORD_DAWN` | `:council` | Always in Concord Dawn | `Pictures/pf_epilogue_concord_council.png` | `512×384` RGBA | `377,030` | `43.5` | `2b430e9bb337c3da49c5480b67d85fd057283aac236941ae31f009070dba4bf1` |
| 7 | `:END_HOLLOW_SPRING` | `:first_seed` | Always in Hollow Spring | `Pictures/pf_epilogue_hollow_seed.png` | `512×384` RGBA | `341,774` | `42.1` | `c54decc20edbb3e824d10648c65c8affbd7a9e93369b08256df845453c9d499e` |
| 8 | `:END_GILDED_CHAIN` *(Bad / Ruin)* | `:second_sun`, `:sleeper` | Always in Gilded Chain | `Pictures/pf_epilogue_gilded_chain.png` | `512×384` RGBA | `288,834` | `15.5` | `006ccb8a2d94fe7b263acae1524ba2a513a17e3ec1b19237bf153dbb2d9d9664` |

---

## 3. Drop-In `033_Finale.rb` Vignette Wiring Map (For Claude)

All 8 stills map 1:1 onto the `:map => nil` still-CG vignette keys (plus `:second_sun` / `:sleeper` for the Gilded Chain epilogue backdrop) in `plugins/Prismfall Core/033_Finale.rb` (lines 474–496):

```ruby
module Prismfall
  module Finale
    # Picture basenames under Graphics/Pictures/ (512x384 RGBA, y=288..384 dialogue-safe)
    EPILOGUE_STILLS = {
      :voss_sunrise   => "pf_epilogue_voss_sunrise",
      :one_year_later => "pf_epilogue_homecoming",
      :last_shatter   => "pf_epilogue_unfinished_shatter",
      :ten_years      => "pf_epilogue_long_vigil",
      :sigrun_roof    => "pf_epilogue_borrowed_sigrun",
      :council        => "pf_epilogue_concord_council",
      :first_seed     => "pf_epilogue_hollow_seed",
      :second_sun     => "pf_epilogue_gilded_chain",
      :sleeper        => "pf_epilogue_gilded_chain"
    }.freeze

    def self.epilogue_still(key)
      name = EPILOGUE_STILLS[key.to_sym]
      return (name && pbResolveBitmap("Graphics/Pictures/#{name}")) ? name : nil
    end
  end
end
```

### Recommended Scene Beat Usage (`story/08_ACT_V.md` & `story/40_SCRIPT_CH21.md`)

1. **`:voss_sunrise` (`pf_epilogue_voss_sunrise.png`):** Display via `Show Picture` (fade `0 -> 255` over 24 frames) when `flag(:PC_SPARED_VOSS)` holds in `END_HOMECOMING` or `END_UNFINISHED` (*"If shielded, he's alive, crippled, and asks to see the sunrise — Voss in a wheeled chair on the Basilica roof, facing east."*).
2. **`:one_year_later` (`pf_epilogue_homecoming.png`):** Backdrop across the `"One Year Later — Fallmorn, AF 301"` Festival of Seasons narration slides in `END_HOMECOMING` (quarantine lifted, open Hallow Strait, Edda's ferry running again) before transitioning to `FERRY_RAIL` (`Map 100`).
3. **`:last_shatter` (`pf_epilogue_unfinished_shatter.png`):** Backdrop while iterating `Prismfall::Finale.shatter_slides` (`story/11_FINALE_LINES.md` §3, one slide per refusing Warden's city in gym order) in `END_UNFINISHED`.
4. **`:ten_years` (`pf_epilogue_long_vigil.png`):** Closing epilogue slide for `END_LONG_VIGIL` (*"Ten years later, at the next Tuning, with the first crystal on their hand. Juno and Kestrel are beside them, swearing to find another door."*).
5. **`:sigrun_roof` (`pf_epilogue_borrowed_sigrun.png`):** Closing epilogue slide for `END_BORROWED_CROWN` when `flag(:SIGRUN_BEARS)` holds (*"Ten years. Maybe twelve. I was relieved once. Never again."*).
6. **`:council` (`pf_epilogue_concord_council.png`):** Closing epilogue slide for `END_CONCORD_DAWN` with Celestine's disembodied voice-over (*"Once upon a time a god was kept in a box. It was quiet. For a while."*).
7. **`:first_seed` (`pf_epilogue_hollow_seed.png`):** Closing epilogue slide for `END_HOLLOW_SPRING` (*"Rowan plants the first seed in plain soil, or Thistle does if Rowan drowned."*).
8. **`:second_sun` / `:sleeper` (`pf_epilogue_gilded_chain.png`):** Closing vista & final still for `END_GILDED_CHAIN` (*"Arceus is bound in gold above Crownhaven, a second sun... The final image is the chipped linesman's mug on a desk above the world, steaming."*).

---

## 4. QA & Visual Self-Audit Summary

- **Iterative Visual Review:** All 8 raw `1200×896` illustrations were inspected at full clarity before downscaling. Three plates (`homecoming`, `unfinished_shatter`, and `gilded_chain`) were regenerated during visual audit — two to eliminate synthetic horizontal shading transitions and one to elevate the stone window sill so the chipped linesman's mug sits cleanly above `y=288`.
- **1:1 Final Resolution Audit:** All 8 deployed `512×384` RGBA PNGs and Proof Sheet 250 (`1360×920`) were visually inspected via `view_file` after downscaling and deployment — zero artifacts, zero baked text/UI/watermarks, zero clipping, `24/24` byte-identical independent copies (`nlink == 1`).
