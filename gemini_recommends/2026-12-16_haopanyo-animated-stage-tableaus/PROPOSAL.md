# Rev 2.1 Animated Stage Tableaus (`@haopanyo` Standard) — First 2 Prototypes & Player Spec (2026-12-16)

Reuben locked `@haopanyo`’s looping animated pixel-art Legendary boss tableaus as our target visual benchmark for major **Story Reboot Rev 2.1** stages (`gemini_brain/SKILL.md` Law 29). This package delivers our first **2 complete Rev 2.1 animated stage prototypes** + a lightweight, zero-video `mkxp-z` Ruby player hook for `022_RebootAnimations_And_StoryCG.rb`.

---

## 1. Delivered Assets (Double-Synced in `graphics/Pictures/` & `art/out/Graphics/Pictures/`)

| Rev 2.1 Stage | Base Key Plate (`512×384`) | 8-Frame Seamless Loop (`4096×384`) | 24/7 GitHub Preview GIF |
|---|---|---|---|
| **Act III Ch 10 — Whalebone Keep Ice Vault (`Map 308`), Kyogre Awakening** | `Pictures/pf_stage_ch10_kyogre.png` | `Pictures/pf_stage_ch10_kyogre_anim.png` | [`art/previews/stage_ch10_kyogre_loop.gif`](../../art/previews/stage_ch10_kyogre_loop.gif) |
| **Act IV Ch 13 — Darkglass Mine (`Map 784/785`), Groudon Awakening** | `Pictures/pf_stage_ch13_groudon.png` | `Pictures/pf_stage_ch13_groudon_anim.png` | [`art/previews/stage_ch13_groudon_loop.gif`](../../art/previews/stage_ch13_groudon_loop.gif) |

All 4 PNGs are `exact2x` (`256×192` native pixel art doubled `2×` nearest-neighbor), `semi=0`, `nlink == 1`, SHA-256 identical across `graphics/` and `art/out/Graphics/`, with 0% static background boil and seamless frame 7 → frame 0 periodic environmental loops.

---

## 2. Lightweight `mkxp-z` Animated Stage Tableau Player (Drop-In for `022_RebootAnimations_And_StoryCG.rb`)

Plays any `Pictures/pf_stage_<id>_anim.png` (`4096×384`, 8 frames of `512×384`) smoothly at ~`7.5 FPS` (`135ms`/frame) behind dialogue boxes (`z = 99950`, cleanly beneath `Window_AdvancedTextPokemon` message boxes) with automatic fade-in/out and graceful fallback to static `pf_stage_<id>.png`:

```ruby
module Prismfall
  module StageTableau
    FRAME_W   = 512
    FRAME_H   = 384
    FRAME_MS  = 135.0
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
- **Ch 10 Whalebone Keep Ice Vault (`Map 308`):** `Prismfall::StageTableau.show("pf_stage_ch10_kyogre")` → `hold(2.4)` → Dr. Solis & Kyogre awakening dialogue → `hide` → wild/boss battle!
- **Ch 13 Darkglass Mine (`Map 784/785`):** `Prismfall::StageTableau.show("pf_stage_ch13_groudon")` → `hold(2.4)` → Ilana & Groudon awakening dialogue → `hide` → boss battle!
- Hooking `Prismfall::StageTableau.update` inside `Scene_Map#update` (or `pbUpdateSceneMap`) keeps the stage smoothly looping even while dialogue boxes advance on top of it!

---

## 3. Planned Rev 2.1 Stage Tableau Roadmap (Future Waves)
1. **Act I Ch 1 — Saltmere Tidal Sea-Cave (`149`/`155`):** Quieted Tide Stone coastal god-rays & tide pool.
2. **Act I Ch 4 — Lumen Plate Vault (`952`):** Zap Plate extraction blackout & **Gala Hall (`186`)** Harlan + Zygarde 10%.
3. **Act III Ch 12 — Palace of Glass (`347–349`):** Director Orin Vey vs. Champion Harlan amid shattering mirrors.
4. **Act IV Ch 14 — Gravenmoor Reverse Depths (`804–806`):** Giratina guarding the fractured Spooky Plate.
5. **Act IV Ch 15 — Strade Works Crucible (`403–405`):** Zekrom waking over the Iron Plate Crucible.
6. **Act V Ch 18 — Wyrmscar Depths (`865`) / Glass Dunes:** Reshiram waking alongside Sigrun.
7. **Act V Ch 20 — Crownhaven Prism Arena:** Director Orin Vey, the Bound Jewel Crucible, Zygarde Complete & Arceus.
