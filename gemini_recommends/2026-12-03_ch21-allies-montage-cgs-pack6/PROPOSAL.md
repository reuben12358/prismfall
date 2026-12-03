# Ch21 Allies' Montage Still CGs — Pack 6 Delivery (`033_Finale.rb` MONTAGE & `:MONTAGE_<ID>`)

- **Date:** 2026-12-03
- **Author:** Gemini (Ch21 Allies' Montage CG Illustrator — Pack 6)
- **For:** Claude — Drop-in wiring for `plugins/Prismfall Core/033_Finale.rb` (`MONTAGE` lines 178–212 & `play_montage` lines 271–292) and `plugins/Prismfall Cutscenes/019_Scenes_Finale.rb` (`:MONTAGE_<ID>` line 30 / `CUTSCENE_SCENES` line 188)
- **Status:** All **10 bespoke `512×384` (4:3) painterly anime-RPG montage still CGs** authored, visually audited at full raw resolution (`1200×896`) and 1:1 deployed `512×384`, QA-verified (**`10/10 PASS`**, exact `512×384 RGBA`, fully opaque alpha `255..255`, zero baked text/UI/watermarks/letterboxing/synthetic bands, 100% Essentials 96px `y=288..384` dialogue-box safe-zone clearance), and atomically triple-synced (**`30/30` byte-identical copies, `nlink == 1` across all 3 trees, `0` SHA-256 mismatches**) to:
  1. `/home/antigravity/reuben12358/prismfall/graphics/Pictures/`
  2. `/home/antigravity/reuben12358/prismfall/art/out/Graphics/Pictures/`
  3. `/home/antigravity/pf_engine_run/game/Graphics/Pictures/`
- **Scope Guardrail:** Strictly additive new assets + proposal only. Zero existing `Pictures/`, `Portraits/`, `EBDX/`, `Trainers/`, `plugins/`, `pbs/`, `story/`, `design/`, `tools/`, `audio/`, or `mapgen/` files were modified. No git commands were executed.
- **Visual Proof Sheet 252 (`1360×822`, `<= 1360×1150px`):** `previews/252_ch21_allies_montage_cgs_proof.png` (clean 5×2 full-bleed gallery + 10-panel `y=288..384` dashed-cyan dialogue-box safe-zone verification strip).

---

## 1. Visual, Character Canon & Technical Contract

- **Aesthetic & Pack 5 Parity:** Signature painterly anime-RPG event CG still style (Pokémon Rejuvenation V14 / Makoto Shinkai / prestige visual novel CG aesthetic), harmonized directly with Pack 5 (`pf_epilogue_*.png`), `pf_meridian_airship.png`, and `Titles/bg_act5.png`.
- **Canon Character & Asset Likeness Audit (Verified Read-Only Against `graphics/EBDX/VS/`, `graphics/Portraits/`, `graphics/Trainers/`, and `story/03_CAST.md`):**
  1. **Warden Rook Calder (`pf_montage_ROOK.png`):** Verified against `EBDX/VS/ROOK.png`, `Portraits/ROOK_smug.png`, `Trainers/LEADER_ROOK.png` — bleached platinum-blonde spiky undercut with loose front lock, tan skin, electric-cyan eyes, cyan-black headset mic, smug smirk, navy-black holo-jacket with neon electric-cyan & yellow trim, yellow lightning tee, fingerless tactical gloves with cyan cuffs slamming down a heavy copper breaker lever on Lumen's broadcast gantry as sparks arc behind him and the sapphire skyline blacks out into quiet starlight.
  2. **Warden Nyx Calloway (`pf_montage_NYX.png`):** Verified against `EBDX/VS/NYX.png`, `Trainers/LEADER_NYX.png` — glossy jet-black side-swept wavy hair with plum sheen, pale olive skin, sharp golden-amber eyes, composed smirk, high-collared plum velvet capelet with silver crescent-moon brooch, obsidian coat with plum cuffs, black leather glove delicately flipping a single brass toggle switch as banks of crimson signal lamps go dead inside Meridian's steel relay vault.
  3. **Warden Magnus Strade (`pf_montage_MAGNUS.png`):** Verified against `EBDX/VS/MAGNUS.png`, `Trainers/LEADER_MAGNUS.png` — neatly combed-back dark steel-grey hair streaked silver at the temples, stern blue-grey eyes, crisp rolled-sleeve white shirt, slate tie with gold tie-pin, tailored slate-grey double-breasted waistcoat with black lapels & gold pocket-watch chain, and his canonical articulated brushed-steel-and-brass **left prosthetic hand** gripping a massive forged-iron spanner firmly as plumes of white-gold steam vent from the halted brass governor flywheel.
  4. **Commander Helene Marchetti (`pf_montage_MARCHETTI.png`):** Verified against `EBDX/VS/MARCHETTI.png`, `Portraits/MARCHETTI_neutral.png`, `Trainers/MERIDIAN_MARCHETTI.png` — tightly combed silver-grey hair in a disciplined low bun, steely pale blue-grey eyes, vertical scar beneath her left eye, dignified solemn expression, charcoal double-breasted military Directorate greatcoat with silver-fringed epaulets, glowing ice-cyan diamond throat brooch, black leather gloves holding a vintage coiled-cord command radio handset beside glowing amber vacuum tubes & blank brass toggle switches.
  5. **Professor Imelda Larch (`pf_montage_LARCH.png`):** Verified against `EBDX/VS/LARCH.png`, `Portraits/LARCH_happy.png`, `Trainers/LARCH.png`, `cg_ch12_larch_broadcast_a.png` — silver-white parted hair with thick left-shoulder braid, chunky red-terracotta reading glasses pushed up on her forehead, joyful emerald-green eyes & radiant smile, weathered mustard-ochre oilskin coat over dark charcoal cable-knit turtleneck, leaning triumphantly over a glowing brass diagnostic console studded with warm golden indicator lamps and a luminous cyan-and-gold prism radar board.
  6. **Warden Sigrun Ashfall & Reshiram (`pf_montage_SIGRUN.png`):** Verified against `EBDX/VS/SIGRUN.png`, `pf_epilogue_borrowed_sigrun.png`, and `pf_meridian_airship.png` — braided crimson hair, obsidian-and-scarlet dragonscale armor, red-lined cloak astride a crimson war-dragon leading Ashkaar dragon-riders alongside radiant snow-white Reshiram blazing cerulean-white turbine flames through fiery twilight storm clouds to intercept riveted slate-and-brass Meridian dreadnought airships (sunburst insignia, brass ribs, top propellers, amber gondolas) above Crownhaven's caldera dome.
  7. **Warden Marisol Reyes (`pf_montage_MARISOL.png`):** Verified against `EBDX/VS/MARISOL.png`, `Trainers/LEADER_MARISOL.png` — bronze-tan skin, dark curls tied in a messy high bun wrapped with a teal-turquoise knotted bandana, broad-shouldered dockworker build in sea-teal rolled-sleeve shirt, cream utility dock vest with round brass guild pin, coiled hemp rope over her shoulder, standing resolute at the lantern-lit wooden prow of a rescue ferry leading a glowing evacuation flotilla across Crownhaven's reflective caldera lake beneath shimmering prism auroras.
  8. **Warden Tamsin's Giant Golden Silk Nets (`pf_montage_TAMSIN.png`):** Harmonized with Crownhaven's pale marble Prism Arena stonework (`pf_epilogue_unfinished_shatter.png`) — monumental soaring stone stadium arches under a Bleed-violet twilight sky spanned by luminous shimmering gossamer canopies of woven golden-white giant silk, catching glowing falling violet crystal shards and shattered masonry safely above the sheltered amphitheater stands.
  9. **Warden Kaito Ren (`pf_montage_KAITO.png`):** Verified against `EBDX/VS/KAITO.png`, `Trainers/LEADER_KAITO.png` — close-cropped slate-black hair, weathered bronze skin, jagged burn scar along his left jaw, sleeveless dark charcoal gi with slate-blue collar trim, muscular scarred arms, crisp white martial training bandages wrapping both fists & forearms, crimson-brown obi sash, planted in an immovable low martial stance bracing the monumental stone-and-iron Prism Arena Gate against violent crackling violet Bleed shockwaves.
  10. **The War United — Ashkaar Sky & Isenmar Shore (`pf_montage_WAR.png`):** Harmonized with `Titles/bg_act5.png` — sweeping twilight fire-and-ice unified vista with Ashkaar's crimson dragon-riders holding the golden-lit storm sky above while Isenmar's frost-armored northern ice-riders (fur-trimmed sapphire-and-silver armor, frost mammoths, ice-armored steeds, crystalline lances & blank silver-blue banners) hold the glittering crystalline caldera lake shoreline below.
- **Dialogue-Box Safe-Zone (`y=288..384`):** Organic dark environmental foregrounds (steel catwalk grating, dark relay console housing, shadowed cast-iron deck, dark lower console cabinetry, coiled observatory cables, twilight storm cloudbanks, dark timber ferry bow & lake reflections, shaded lower arena colonnade, cracked flagstones & dust clouds, dark foreground lake water) naturally occupy the bottom 25% of every frame (`y=288..384`), guaranteeing **zero obscured faces, hero hands, or key focal actions** under Essentials' 96px message box.
- **Resampling & Format:** Exact 4:3 center crop from `1200×896` → `PIL.Image.Resampling.LANCZOS` downscale to exact **`512×384` RGBA PNG** (`alpha extrema == (255, 255)`, zero letterboxing, zero aspect distortion).

---

## 2. Delivered Asset Manifest & Verified Triple-Sync SHA-256 Table (10/10 PNGs · 30/30 Copies)

All 10 PNGs below are **100% SHA-256 byte-identical** and independent (`nlink == 1`) across `graphics/Pictures/`, `art/out/Graphics/Pictures/`, and `/home/antigravity/pf_engine_run/game/Graphics/Pictures/`:

| # | `033_Finale.rb` Beat ID | Cutscene Key (`019_Scenes_Finale.rb`) | Condition (`033_Finale.rb` L179–211) | Relative Path (`Graphics/`) | Dimensions | Bytes | `botL` (`y=288..384`) | SHA-256 (3/3 Triple-Sync Match) |
|---:|---|---|---|---|---|---:|---:|---|
| 1 | `:ROOK` | `:MONTAGE_ROOK` | `flag(:ROOK_CUTS_GRID)` *(lamp 4)* | `Pictures/pf_montage_ROOK.png` | `512×384` RGBA | `391,691` | `46.4` | `77dd601f785de2c795d1ed322a4bb4816059103020bc2a2a92428baabd1793ce` |
| 2 | `:NYX` | `:MONTAGE_NYX` | `flag(:NYX_PRECISE)` *(lamp 5)* | `Pictures/pf_montage_NYX.png` | `512×384` RGBA | `332,274` | `23.8` | `2b0612818dc2d15453d949bc9f9274e8234e4e086b7cfbba773e542c3f97884c` |
| 3 | `:MAGNUS` | `:MONTAGE_MAGNUS` | `flag(:MAGNUS_KEPT_FAITH)` *(lamp 3)* | `Pictures/pf_montage_MAGNUS.png` | `512×384` RGBA | `394,962` | `61.0` | `6c04b04fbd064b04d7cf51925c3d658c80beb744bbbbc43d5f3422e1ad24ecd0` |
| 4 | `:MARCHETTI` | `:MONTAGE_MARCHETTI` | `flag(:MARCHETTI_TURNED)` *(lamp 8)* | `Pictures/pf_montage_MARCHETTI.png` | `512×384` RGBA | `335,720` | `32.4` | `2c1ce008f56b9b77b10c2b32bae031dba3d2126ebcc357e8004231ea0a942b08` |
| 5 | `:LARCH` | `:MONTAGE_LARCH` | `flag(:TELEMETRY_SABOTAGED)` *(lamps 0, 1)* | `Pictures/pf_montage_LARCH.png` | `512×384` RGBA | `383,796` | `28.7` | `3fe63c8201ba6bebcabd42870d5c4a715180da21727244697de15bf5698adb4d` |
| 6 | `:SIGRUN` | `:MONTAGE_SIGRUN` | Always (`nil`, extra `DOMINAR_SWAYED`) | `Pictures/pf_montage_SIGRUN.png` | `512×384` RGBA | `375,570` | `57.0` | `1cdfea941ba77873211ba29a3db19a3a95ef6645b0909fb6b12d9c31da108777` |
| 7 | `:MARISOL` | `:MONTAGE_MARISOL` | Always (`nil`) | `Pictures/pf_montage_MARISOL.png` | `512×384` RGBA | `352,828` | `45.0` | `d89ae0203f0268a1331f338e561fad7a7569d3be4798f8843e3627c659f7844b` |
| 8 | `:TAMSIN` | `:MONTAGE_TAMSIN` | Always (`nil`) | `Pictures/pf_montage_TAMSIN.png` | `512×384` RGBA | `419,933` | `61.8` | `14f2754d505b0bbae22b2e7525590935b7861f1029b78e2a4e92d04a1731340d` |
| 9 | `:KAITO` | `:MONTAGE_KAITO` | Always (`nil`) | `Pictures/pf_montage_KAITO.png` | `512×384` RGBA | `383,515` | `42.6` | `9bb73a19b49c38f3c3a47b0f9550c3bffbbc52a59032c51712da8a6b0f782083` |
| 10 | `:WAR` | `:MONTAGE_WAR` | `flag(:WAR_STOPPED)` | `Pictures/pf_montage_WAR.png` | `512×384` RGBA | `393,031` | `60.4` | `af1d57e45c24043c47103f8f22aa7b56d83a1631d482efb88c2ea0f6aaad0cf8` |

---

## 3. Drop-In `033_Finale.rb` & `019_Scenes_Finale.rb` Wiring (For Claude)

`033_Finale.rb` (`play_montage`, lines 275–289) already dispatches `shot = :"MONTAGE_#{b[:id]}"` through `Prismfall::Cutscene::CUTSCENE_SCENES[shot]` and keeps Larch's 11-lamp board alive at `LAMP_Z = 99_990` (top-right corner). Registering the 10 `:MONTAGE_<ID>` picture stills below in `019_Scenes_Finale.rb` (and clearing the active montage backdrop right after `b[:lines]` + lamp flash or on `board_off` / `clear_map_overlays`) wires all 10 stills cleanly beneath the lamp board and message box:

```ruby
module Prismfall
  module Cutscene
    MONTAGE_STILLS = {
      :MONTAGE_ROOK      => "pf_montage_ROOK",
      :MONTAGE_NYX       => "pf_montage_NYX",
      :MONTAGE_MAGNUS    => "pf_montage_MAGNUS",
      :MONTAGE_MARCHETTI => "pf_montage_MARCHETTI",
      :MONTAGE_LARCH     => "pf_montage_LARCH",
      :MONTAGE_SIGRUN    => "pf_montage_SIGRUN",
      :MONTAGE_MARISOL   => "pf_montage_MARISOL",
      :MONTAGE_TAMSIN    => "pf_montage_TAMSIN",
      :MONTAGE_KAITO     => "pf_montage_KAITO",
      :MONTAGE_WAR       => "pf_montage_WAR"
    }.freeze

    MONTAGE_PIC_Z = 99_850   # Below map letterbox (99_900), lamp board (99_990), and Essentials message window

    class << self
      def show_montage_still(name, fade_frames = 12)
        return false if !name || !pbResolveBitmap("Graphics/Pictures/#{name}")
        hide_montage_still(0)
        @montage_sprite = Sprite.new
        @montage_sprite.bitmap = AnimatedBitmap.new("Graphics/Pictures/#{name}").bitmap.clone
        @montage_sprite.z = MONTAGE_PIC_Z
        @montage_sprite.opacity = (fade_frames > 0) ? 0 : 255
        if fade_frames > 0 && defined?(Graphics) && !defined?(Harness)
          fade_frames.times do |i|
            @montage_sprite.opacity = (((i + 1) * 255.0) / fade_frames).round
            Graphics.update
          end
        end
        @montage_sprite.opacity = 255
        return true
      end

      def hide_montage_still(fade_frames = 10)
        return true if !@montage_sprite || @montage_sprite.disposed?
        if fade_frames > 0 && defined?(Graphics) && !defined?(Harness)
          fade_frames.times do |i|
            @montage_sprite.opacity = (((fade_frames - 1 - i) * 255.0) / fade_frames).round
            Graphics.update
          end
        end
        @montage_sprite.bitmap.dispose if @montage_sprite.bitmap && !@montage_sprite.bitmap.disposed?
        @montage_sprite.dispose
        @montage_sprite = nil
        return true
      end
    end

    # Register all 10 :MONTAGE_<ID> shots into CUTSCENE_SCENES
    MONTAGE_STILLS.each do |shot_sym, pic_name|
      CUTSCENE_SCENES[shot_sym] = proc { Cutscene.show_montage_still(pic_name) }
    end
  end
end
```

### Integration Notes for `033_Finale.rb` (`play_montage`)
1. Call `Prismfall::Cutscene.hide_montage_still` inside `clear_map_overlays` (`019_Scenes_Finale.rb:140`) and right before `board_off` at the end of `Prismfall::Finale.play_montage` (`033_Finale.rb:290`), and optionally between beats that do not yet have a dedicated CG (`:NYX_KNIVES`, `:CALLA`, `:CALLA_BACK`, `:HOLLOW`) so the previous ally's CG never lingers over an unrelated beat.
2. Note on `:CALLA` / `:CALLA_BACK`: `pf_montage_LARCH.png` (which features the glowing diagnostic lamps & prism radar board in the dim observatory) also serves as a natural optional fallback backdrop if Claude wants a visual still behind Larch touching Calla's schematic lamps!
3. Every CG was framed so `y=288..384` holds organic dark foreground detail (mean `botL` ranges from `23.8` to `61.8`), ensuring crisp readability under Essentials' 96px message box while Larch's 11-lamp overlay (`LAMP_Z = 99_990`, top-right `y=12..42`) sits cleanly in the upper-right sky/background margin without covering any character face.

---

## 4. QA & Visual Self-Audit Summary

- **Iterative Visual Review (`1200×896` Raw Audit):** All 10 raw illustrations were inspected at full clarity before downscaling:
  - `ROOK` and `MAGNUS` were regenerated (`v2`) to eliminate a synthetic translucent horizontal shading bar across the bottom quarter, replacing it with continuous natural dark catwalk grating / iron decking.
  - `MARCHETTI` was regenerated (`v2`) to eliminate a duplicated background bust and `"ZERO"` gauge lettering, then cleanly restored (`v3`) to erase tiny etched switch-plate lettering so the console slate is 100% blank and text-free.
  - `NYX`, `LARCH`, `SIGRUN`, `MARISOL`, `TAMSIN`, `KAITO`, and `WAR` passed full raw visual inspection on first generation with 100% canon character accuracy, clean hands/faces, zero baked text, and organic dialogue-safe lower foregrounds.
- **1:1 Final Resolution & Sync Audit:** All 10 deployed `512×384` RGBA PNGs and Proof Sheet 252 (`1360×822`) were visually inspected via `view_file` after LANCZOS downscaling and deployment — **`10/10 PASS`**, `512×384 RGBA`, `alpha == 255`, **`30/30` byte-identical independent copies (`nlink == 1`, `0` SHA-256 mismatches)**.
