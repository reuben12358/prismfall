# Rev 2.1 Animated Stage Tableaus (`@haopanyo` Standard) — Complete 10-Stage Pack & Player Spec (2026-12-16)

Reuben locked `@haopanyo`’s looping animated pixel-art Legendary boss tableaus as our target visual benchmark for major **Story Reboot Rev 2.1** stages (`gemini_brain/SKILL.md` Law 29). This package delivers **ALL 10/10 flagship Rev 2.1 animated stage tableaus** across ALL FIVE ACTS (Acts I–V) + a lightweight, zero-video `mkxp-z` Ruby player hook for `022_RebootAnimations_And_StoryCG.rb`.

---

## 1. Complete Delivered Manifest (10 Stages · 20 Double-Synced PNGs + 10 Looping GIFs)

Every PNG is double-synced in `graphics/Pictures/` and `art/out/Graphics/Pictures/` (`nlink == 1`, SHA-256 identical, `\x89PNG`), crafted natively at `256×192` and doubled `2×` nearest-neighbor to `512×384` / `4096×384` (`exact2x=True`, `semi=0`, `0.00%` foreground/character/architecture static boil, seamless modulo-8 frame 7 → frame 0 loops).

| Act / Chapter | Rev 2.1 Milestone Stage | Base Key Plate (`512×384`) | 8-Frame Seamless Loop (`4096×384`) | 24/7 GitHub Preview GIF |
|---|---|---|---|---|
| **Act I · Ch 1** | **Saltmere Tidal Sea-Cave (`Map 149/155`)** — The Quieted Tide Stone | `Pictures/pf_stage_ch01_tide_stone.png` | `Pictures/pf_stage_ch01_tide_stone_anim.png` | [`art/previews/stage_ch01_tide_stone_loop.gif`](../../art/previews/stage_ch01_tide_stone_loop.gif) |
| **Act I · Ch 4** | **Lumen City Plate Vault (`Map 952`)** — Zap Plate Extraction Blackout | `Pictures/pf_stage_ch04_zap_vault.png` | `Pictures/pf_stage_ch04_zap_vault_anim.png` | [`art/previews/stage_ch04_zap_vault_loop.gif`](../../art/previews/stage_ch04_zap_vault_loop.gif) |
| **Act II · Ch 8** | **The Ironway Ore-Bridge (`Map 635`)** — Reid's Twilight Crossroads | `Pictures/pf_stage_ch08_ore_bridge.png` | `Pictures/pf_stage_ch08_ore_bridge_anim.png` | [`art/previews/stage_ch08_ore_bridge_loop.gif`](../../art/previews/stage_ch08_ore_bridge_loop.gif) |
| **Act III · Ch 10** | **Whalebone Keep Ice Vault (`Map 308`)** — Kyogre Awakening | `Pictures/pf_stage_ch10_kyogre.png` | `Pictures/pf_stage_ch10_kyogre_anim.png` | [`art/previews/stage_ch10_kyogre_loop.gif`](../../art/previews/stage_ch10_kyogre_loop.gif) |
| **Act III · Ch 12** | **Palace of Glass (`Map 347–349`)** — Champion Harlan & Zygarde vs. Orin Vey | `Pictures/pf_stage_ch12_glass_palace.png` | `Pictures/pf_stage_ch12_glass_palace_anim.png` | [`art/previews/stage_ch12_glass_palace_loop.gif`](../../art/previews/stage_ch12_glass_palace_loop.gif) |
| **Act IV · Ch 13** | **Darkglass Mine (`Map 784/785`)** — Groudon Awakening | `Pictures/pf_stage_ch13_groudon.png` | `Pictures/pf_stage_ch13_groudon_anim.png` | [`art/previews/stage_ch13_groudon_loop.gif`](../../art/previews/stage_ch13_groudon_loop.gif) |
| **Act IV · Ch 14** | **Gravenmoor Reverse Depths (`Map 804–806`)** — Giratina & Fractured Spooky Plate | `Pictures/pf_stage_ch14_giratina.png` | `Pictures/pf_stage_ch14_giratina_anim.png` | [`art/previews/stage_ch14_giratina_loop.gif`](../../art/previews/stage_ch14_giratina_loop.gif) |
| **Act IV · Ch 15** | **Strade Works Crucible (`Map 403–405`)** — Zekrom & Iron Plate Foundry | `Pictures/pf_stage_ch15_zekrom.png` | `Pictures/pf_stage_ch15_zekrom_anim.png` | [`art/previews/stage_ch15_zekrom_loop.gif`](../../art/previews/stage_ch15_zekrom_loop.gif) |
| **Act V · Ch 18** | **Wyrmscar Depths (`Map 865`) / Glass Dunes** — Reshiram & Draco Plate | `Pictures/pf_stage_ch18_reshiram.png` | `Pictures/pf_stage_ch18_reshiram_anim.png` | [`art/previews/stage_ch18_reshiram_loop.gif`](../../art/previews/stage_ch18_reshiram_loop.gif) |
| **Act V · Ch 20** | **Crownhaven Prism Arena** — Bound Jewel Crucible & Arceus Awakening | `Pictures/pf_stage_ch20_prism_finale.png` | `Pictures/pf_stage_ch20_prism_finale_anim.png` | [`art/previews/stage_ch20_prism_finale_loop.gif`](../../art/previews/stage_ch20_prism_finale_loop.gif) |

---

## 2. Lightweight `mkxp-z` Animated Stage Tableau Player (Drop-In for `022_RebootAnimations_And_StoryCG.rb`)

Plays any `Pictures/pf_stage_<id>_anim.png` (`4096×384`, 8 frames of `512×384`) smoothly at ~`7.5 FPS` (`130ms`/frame) behind dialogue boxes (`z = 99950`, cleanly beneath `Window_AdvancedTextPokemon` message boxes) with automatic fade-in/out and graceful fallback to static `pf_stage_<id>.png`:

```ruby
module Prismfall
  module StageTableau
    FRAME_W   = 512
    FRAME_H   = 384
    FRAME_MS  = 130.0
    @viewport = nil
    @sprite   = nil
    @frames   = 1
    @t0       = nil

    def self.show(name, fade_frames: 16)
      hide(fade_frames: 0)
      anim_path = "Graphics/Pictures/#{name}_anim"
      base_path = "Graphics/Pictures/#{name}"
      path = pbResolveBitmap(anim_path) ? anim_path : base_path
      return false unless pbResolveBitmap(path)

      @viewport = Viewport.new(0, 0, Graphics.width, Graphics.height)
      @viewport.z = 99_950
      @sprite = Sprite.new(@viewport)
      @sprite.bitmap = RPG::Cache.picture(File.basename(path))
      @frames = [@sprite.bitmap.width / FRAME_W, 1].max
      @sprite.src_rect.set(0, 0, FRAME_W, FRAME_H)
      @sprite.opacity = (fade_frames > 0) ? 0 : 255
      @t0 = System.uptime

      fade_frames.times do |i|
        @sprite.opacity = ((i + 1) * 255.0 / fade_frames).round
        update
        Graphics.update
      end
      return true
    end

    def self.update
      return unless @sprite && !@sprite.disposed? && @frames > 1 && @t0
      idx = (((System.uptime - @t0) * 1000.0) / FRAME_MS).floor % @frames
      @sprite.src_rect.x = idx * FRAME_W
    end

    def self.hold(seconds = 2.0)
      until_t = System.uptime + seconds
      while System.uptime < until_t
        update
        Graphics.update
        Input.update
      end
    end

    def self.hide(fade_frames: 16)
      if @sprite && !@sprite.disposed? && fade_frames > 0
        fade_frames.times do |i|
          @sprite.opacity = (255 - ((i + 1) * 255.0 / fade_frames)).round
          update
          Graphics.update
        end
      end
      @sprite.dispose   if @sprite && !@sprite.disposed?
      @viewport.dispose if @viewport && !@viewport.disposed?
      @sprite = @viewport = @t0 = nil
      @frames = 1
    end
  end
end
```

### Usage in Rev 2.1 Story Layers
- **Act I Ch 1 (`149`/`155`):** `Prismfall::StageTableau.show("pf_stage_ch01_tide_stone")` → `hold(2.0)` → Tide Stone quieted-resonance beat → `hide`.
- **Act I Ch 4 (`952`):** `Prismfall::StageTableau.show("pf_stage_ch04_zap_vault")` → `hold(2.2)` → Ilana & Vex Zap Plate blackout confrontation → `hide` → Rook tag battle.
- **Act III Ch 10 (`308`):** `Prismfall::StageTableau.show("pf_stage_ch10_kyogre")` → `hold(2.4)` → Dr. Solis & Kyogre awakening → `hide` → boss battle.
- **Act III Ch 12 (`347–349`):** `Prismfall::StageTableau.show("pf_stage_ch12_glass_palace")` → `hold(2.4)` → Harlan & Zygarde vs. Orin Vey showdown → `hide`.
- **Act IV Ch 13 (`784/785`):** `Prismfall::StageTableau.show("pf_stage_ch13_groudon")` → `hold(2.4)` → Ilana & Groudon awakening → `hide` → boss battle.
- **Act IV Ch 14 (`804–806`):** `Prismfall::StageTableau.show("pf_stage_ch14_giratina")` → `hold(2.4)` → Giratina & Spooky Plate Rift → `hide` → boss battle.
- **Act IV Ch 15 (`403–405`):** `Prismfall::StageTableau.show("pf_stage_ch15_zekrom")` → `hold(2.4)` → Zekrom & Iron Plate Crucible → `hide` → boss battle.
- **Act V Ch 18 (`865`):** `Prismfall::StageTableau.show("pf_stage_ch18_reshiram")` → `hold(2.4)` → Reshiram & Draco Plate awakening → `hide` → boss battle.
- **Act V Ch 20 (Crownhaven Prism Arena):** `Prismfall::StageTableau.show("pf_stage_ch20_prism_finale")` → `hold(2.6)` → Bound Jewel Crucible & Arceus climax → `hide`.
- Hooking `Prismfall::StageTableau.update` inside `Scene_Map#update` (or `pbUpdateSceneMap`) keeps the stage smoothly looping even while dialogue boxes advance on top of it!
