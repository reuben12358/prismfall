#===============================================================================
# Prismfall EBDX Bridge - 011 B2W2 Champion Iris 1:1 Pre-Battle Cut-In (Harlan)
#-------------------------------------------------------------------------------
# Exact 1:1 recreation of Pokemon Black 2 / White 2 Champion Iris's pre-battle
# VS intro animation (measured & QA-verified pixel-by-pixel off native 256x192
# DS top-screen HD footage, doubled exact2x to 512x384), applied to Champion
# Harlan first:
#
#   0.00 - 0.45s  Overworld dims -> dark 4-pointed concave star iris wipe -> #000000
#   0.48 - 2.04s  Pre-reveal strict 90-degree vertical split at x = 256:
#                   * Left half (0..255): top-heavy two-column crimson red glow
#                     (#DB3D56 peak at top fading vertically down to #230104) +
#                     stationary full-color Player grounded flush to y = 384 (facing right)
#                   * Right half (256..511): bottom-heavy two-column cobalt-blue glows
#                     (pure #000003 at top, ramping down to #2E1694 at y=260..320) +
#                     stationary Champion Harlan in dimmed ~18% dark shadow tone
#   1.00 - 2.04s  Exact B2W2 "V" and "S" pixel-art glyphs (curved S, round ".",
#                 vertical #073FF8->#5ECEF1 gradient, white inner + dark navy outer rim):
#                   * 1.00 - 1.55s: diagonal entry arc -> outward cock-back
#                   * 1.55 - 1.86s: brief wind-up hold + thin white vertical seam slivers
#                   * 1.86 - 2.04s: horizontal SLAM into center
#   2.04 - 2.58s  Full-screen pure #FFFFFF collision flash -> blazing solid-white
#                 expanding starburst (2.35x -> 1.05x) + 3 chunky glowing diamond
#                 star-flares at measured DS coords
#   2.18 - 5.15s  FULL 1:1 CHAMPION VS SCREEN:
#                   * Dense pure-space starfield (~320 stars + subtle indigo nebula)
#                     + stationary twinkling 4-point cyan-white sparkles
#                   * Thick organic white-core vertical plasma lightning with cyan halo
#                     (iris_bolt0..2.png) cycling ~120ms down x = 256
#                   * Center "VS." (V at 228,202, S at 284,206, "." at 312,230) +
#                     blazing iris_starburst.png behind VS.
#                   * Borderless slanted "/" cyan-to-blue horizontal-fade corner banners:
#                     Top-Left "Player" (inset y=16..66), Bottom-Right "Harlan" (y=336..384)
#   5.15 - 6.20s  Sudden full-screen #FFFFFF flash -> solid #000000 -> EBDX battle field
#                 fades in with Harlan black silhouette -> full color + 16-frame pose!
#===============================================================================
module PrismfallFestivalVS
  ENABLED       = true
  ALWAYS_TYPES  = [:CHAMPION_HARLAN]   # 1:1 Champion Iris baseline on Harlan first
  TOTAL_SECONDS = 6.20

  @force_next = false
  class << self; attr_accessor :force_next; end

  def self.applies?(battle_type, foe)
    return false if !ENABLED || !defined?(PrismfallVS) || !PrismfallVS::ENABLED
    return false if !foe || foe.length != 1 || battle_type.even?
    return false if PrismfallVS::OFF_SWITCH && $game_switches && $game_switches[PrismfallVS::OFF_SWITCH]
    if @force_next
      @force_next = false
      return true
    end
    return ALWAYS_TYPES.include?(foe[0].trainer_type)
  end

  #=============================================================================
  class Sequence
    # Exact 3 post-flash glowing diamond star-flare positions measured on DS (2x for 512x384)
    FLARE_COORDS = [
      [128, 157],  # (25%, 41%)
      [113, 273],  # (22%, 71%)
      [379, 177]   # (74%, 46%)
    ]

    def initialize(viewport, trainer)
      @vp = viewport
      @trainer = trainer
      @s = {}
      @stars = []
      @flares = []
      @bolts = []
      @owned_bmps = []
      @disposed = false
      @w = Graphics.width
      @h = Graphics.height
      @cx = @w / 2
      @cy = @h / 2
      base_z = @vp.z

      # --- 0. Overworld snap + dim + 4-pointed concave star iris wipe
      @s["world"] = Sprite.new(@vp)
      @s["world"].snap_screen
      @s["world"].z = 1

      @s["dim"] = Sprite.new(@vp)
      @s["dim"].bitmap = make_bmp(@w, @h)
      @s["dim"].bitmap.fill_rect(0, 0, @w, @h, Color.new(0, 0, 0))
      @s["dim"].opacity = 0; @s["dim"].z = 2

      @s["iris_wipe"] = Sprite.new(@vp)
      @s["iris_wipe"].bitmap = build_concave_star_wipe(260)
      @s["iris_wipe"].ox = 130; @s["iris_wipe"].oy = 130
      @s["iris_wipe"].x = @cx; @s["iris_wipe"].y = @cy
      @s["iris_wipe"].zoom_x = @s["iris_wipe"].zoom_y = 0.0
      @s["iris_wipe"].z = 3

      # --- 1. Pure black space backdrop (0.44s+)
      @s["black_bg"] = Sprite.new(@vp)
      @s["black_bg"].bitmap = make_bmp(@w, @h)
      @s["black_bg"].bitmap.fill_rect(0, 0, @w, @h, Color.new(0, 0, 0))
      @s["black_bg"].visible = false; @s["black_bg"].z = 4

      # Exact B2W2 pre-reveal top-heavy crimson left & bottom-heavy cobalt-blue right
      @s["red_glow"] = Sprite.new(@vp)
      @s["red_glow"].bitmap = build_crimson_left_bg(@cx, @h)
      @s["red_glow"].x = 0; @s["red_glow"].y = 0
      @s["red_glow"].opacity = 0; @s["red_glow"].visible = false; @s["red_glow"].z = 5

      @s["blue_glow"] = Sprite.new(@vp)
      @s["blue_glow"].bitmap = build_cobalt_right_bg(@cx, @h)
      @s["blue_glow"].x = @cx; @s["blue_glow"].y = 0
      @s["blue_glow"].opacity = 0; @s["blue_glow"].visible = false; @s["blue_glow"].z = 5

      # --- 2. Post-flash dense space starfield + subtle nebula + stationary twinkling sparkles
      @s["starfield"] = Sprite.new(@vp)
      @s["starfield"].bitmap = build_starfield(@w, @h)
      @s["starfield"].visible = false; @s["starfield"].z = 6

      spark_bmp = build_four_point_sparkle(12, Color.new(168, 216, 255))
      30.times do |i|
        sp = Sprite.new(@vp)
        sp.bitmap = spark_bmp; sp.ox = 6; sp.oy = 6
        sp.x = ((i * 97 + 19) % (@w - 16)) + 8
        sp.y = ((i * 67 + 23) % (@h - 16)) + 8
        sp.blend_type = 1; sp.visible = false; sp.z = 7
        @stars.push([sp, (i * 0.23) % 1.0, 0.75 + (i % 3) * 0.22])
      end

      # --- 3. Left & Right clipped half-screen viewports (EXACT 50/50 vertical split at x = 256)
      @left_vp  = Viewport.new(0, 0, @cx, @h);   @left_vp.z  = base_z + 1
      @right_vp = Viewport.new(@cx, 0, @cx, @h); @right_vp.z = base_z + 1

      # Left: Player stationary thighs-up facing right, y=58 clears top-left banner & grounds flush to y=384
      pl_bmp, pl_rect = load_trainer_frame(PrismfallVS.player_id, 0)
      @s["player"] = Sprite.new(@left_vp)
      @s["player"].bitmap = pl_bmp
      @s["player"].src_rect = pl_rect
      @s["player"].ox = pl_rect.width / 2; @s["player"].oy = 8
      @s["player"].x = 122; @s["player"].y = 58
      @s["player"].zoom_x = @s["player"].zoom_y = (pl_rect.height <= 160) ? 2.68 : 1.5
      @s["player"].mirror = true     # face RIGHT toward opponent
      @s["player"].opacity = 0; @s["player"].visible = false; @s["player"].z = 10

      # Right: Champion Harlan stationary facing left, grounded flush to y = 384 (head y=12)
      # Pre-reveal: dimmed ~18% brightness full-detail shadow (NOT pure flat black!)
      foe_bmp, foe_rect = load_trainer_frame(@trainer.trainer_type.to_s, 8)
      @s["foe"] = Sprite.new(@right_vp)
      @s["foe"].bitmap = foe_bmp
      @s["foe"].src_rect = foe_rect
      @s["foe"].ox = (foe_rect.width * 0.55).round; @s["foe"].oy = 8
      @s["foe"].x = 128; @s["foe"].y = 12
      @s["foe"].zoom_x = @s["foe"].zoom_y = (foe_rect.height <= 160) ? 2.70 : 1.5
      @s["foe"].tone = Tone.new(-195, -205, -195, 110)
      @s["foe"].opacity = 0; @s["foe"].visible = false; @s["foe"].z = 10

      # --- 4. Overlay viewport: slivers, plasma lightning, starburst, 3 diamond flares, V/S/., banners, flash
      @over = Viewport.new(0, 0, @w, @h)
      @over.z = base_z + 2

      # Thin tapering white vertical slivers at top (y=0..48) & bottom (y=336..384) of center seam
      @s["sliver"] = Sprite.new(@over)
      @s["sliver"].bitmap = build_center_sliver(@h)
      @s["sliver"].x = @cx - 3; @s["sliver"].y = 0
      @s["sliver"].blend_type = 1; @s["sliver"].visible = false; @s["sliver"].z = 12

      # 3 pixel-art frames of thick organic plasma lightning (iris_bolt0..2.png)
      3.times do |i|
        @bolts.push(load_vs_asset("iris_bolt#{i}") || build_fallback_bolt(112, @h, i))
      end
      @s["bolt"] = Sprite.new(@over)
      @s["bolt"].bitmap = @bolts[0]
      @s["bolt"].ox = @bolts[0].width / 2; @s["bolt"].x = @cx; @s["bolt"].y = 0
      @s["bolt"].blend_type = 1; @s["bolt"].visible = false; @s["bolt"].z = 15

      # Blazing solid-white radial starburst behind center "VS." (iris_starburst.png)
      sb_bmp = load_vs_asset("iris_starburst") || build_fallback_starburst(192)
      @s["starburst"] = Sprite.new(@over)
      @s["starburst"].bitmap = sb_bmp
      @s["starburst"].ox = sb_bmp.width / 2; @s["starburst"].oy = sb_bmp.height / 2
      @s["starburst"].x = @cx; @s["starburst"].y = 204
      @s["starburst"].blend_type = 1; @s["starburst"].visible = false; @s["starburst"].z = 16

      # 3 chunky glowing white diamond star-flares flashing right after the 2.20s white collision flash
      flare_bmp = build_diamond_flare(72)
      FLARE_COORDS.each do |fx, fy|
        fl = Sprite.new(@over)
        fl.bitmap = flare_bmp; fl.ox = 36; fl.oy = 36
        fl.x = fx; fl.y = fy
        fl.blend_type = 1; fl.visible = false; fl.z = 26
        @flares.push(fl)
      end

      # Exact 2x native DS block glyphs: V, curved S, and round "." (white inner + dark navy outer rim)
      v_bmp = load_vs_asset("iris_vs_v") || build_fallback_vs("V", 64, 80)
      s_bmp = load_vs_asset("iris_vs_s") || build_fallback_vs("S", 64, 80)
      d_bmp = load_vs_asset("iris_vs_dot") || build_fallback_vs(".", 32, 32)

      @s["V"] = Sprite.new(@over)
      @s["V"].bitmap = v_bmp
      @s["V"].ox = v_bmp.width / 2; @s["V"].oy = v_bmp.height / 2
      @s["V"].x = 174; @s["V"].y = 238; @s["V"].visible = false; @s["V"].z = 22

      @s["S"] = Sprite.new(@over)
      @s["S"].bitmap = s_bmp
      @s["S"].ox = s_bmp.width / 2; @s["S"].oy = s_bmp.height / 2
      @s["S"].x = 320; @s["S"].y = 148; @s["S"].visible = false; @s["S"].z = 22

      @s["dot"] = Sprite.new(@over)
      @s["dot"].bitmap = d_bmp
      @s["dot"].ox = d_bmp.width / 2; @s["dot"].oy = d_bmp.height / 2
      @s["dot"].x = 312; @s["dot"].y = 230; @s["dot"].visible = false; @s["dot"].z = 22

      # Borderless slanted "/" cyan-to-blue horizontal-fade corner banners (NO white border, NO title)
      pl_name = ($player && $player.name && !$player.name.empty?) ? $player.name : "Player"
      @s["ban_pl"] = Sprite.new(@over)
      @s["ban_pl"].bitmap = build_corner_banner(pl_name, :top_left, 210, 50)
      @s["ban_pl"].x = 0; @s["ban_pl"].y = 16; @s["ban_pl"].visible = false; @s["ban_pl"].z = 20

      @s["ban_foe"] = Sprite.new(@over)
      @s["ban_foe"].bitmap = build_corner_banner(@trainer.name.to_s, :bottom_right, 200, 48)
      @s["ban_foe"].x = @w - 200; @s["ban_foe"].y = @h - 48; @s["ban_foe"].visible = false; @s["ban_foe"].z = 20

      # Full-screen pure white flash & final solid black screen
      @s["white"] = Sprite.new(@over)
      @s["white"].bitmap = make_bmp(@w, @h)
      @s["white"].bitmap.fill_rect(0, 0, @w, @h, Color.new(255, 255, 255))
      @s["white"].opacity = 0; @s["white"].z = 50

      @s["black_out"] = Sprite.new(@over)
      @s["black_out"].bitmap = make_bmp(@w, @h)
      @s["black_out"].bitmap.fill_rect(0, 0, @w, @h, Color.new(0, 0, 0))
      @s["black_out"].opacity = 0; @s["black_out"].z = 55
    end

    def make_bmp(w, h)
      b = Bitmap.new(w, h)
      @owned_bmps.push(b)
      return b
    end

    def load_vs_asset(name)
      f = "#{PrismfallVS.dir}/#{name}"
      return nil if !pbResolveBitmap(f)
      return RPG::Cache.load_bitmap("", f)
    end

    def load_trainer_frame(key, preferred_frame)
      f = "Graphics/Trainers/#{key}"
      if pbResolveBitmap(f)
        bmp = RPG::Cache.load_bitmap("", f)
        if bmp.width >= bmp.height * 2
          fw = bmp.height
          n = [bmp.width / fw, 1].max
          fi = [preferred_frame, n - 1].min
          return [bmp, Rect.new(fi * fw, 0, fw, bmp.height)]
        end
        return [bmp, bmp.rect.clone]
      end
      binfo = PrismfallVS.bust(key)
      bmp = RPG::Cache.load_bitmap("", binfo ? binfo[0] : "Graphics/EBDX/VS/HARLAN")
      return [bmp, bmp.rect.clone]
    end

    # Dark 4-pointed concave star / pinched diamond iris wipe (points up/down/left/right)
    def build_concave_star_wipe(d)
      b = make_bmp(d, d)
      r = d / 2.0
      pow = 0.62
      r_pow = r ** pow
      (0...d).step(2) do |y|
        dy = (y - r + 1.0).abs
        next if dy >= r
        rem = r_pow - (dy ** pow)
        next if rem <= 0
        hw = rem ** (1.0 / pow)
        x0 = (r - hw).floor.clamp(0, d - 1)
        bw = (hw * 2).ceil.clamp(1, d - x0)
        b.fill_rect(x0, y, bw, 2, Color.new(0, 0, 0, 255))
      end
      return b
    end

    # Exact B2W2 left pre-reveal: TOP-HEAVY crimson columns peaking (215,52,78) at y=0,
    # tapering vertically down to (35,1,4) at bottom y=340..384
    def build_crimson_left_bg(w, h)
      b = make_bmp(w, h)
      b.fill_rect(0, 0, w, h, Color.new(12, 0, 2, 255))
      (0...h).step(4) do |y|
        vt = (1.0 - 0.85 * (y.to_f / h)).clamp(0.12, 1.0)
        # Far-left crimson glow (x = 0..38)
        (0...38).step(2) do |x|
          u = (1.0 - x / 38.0) ** 1.7 * vt
          r = (12 + 126 * u).round
          g = (0  + 30  * u).round
          bl = (2 + 46  * u).round
          b.fill_rect(x, y, 2, 4, Color.new(r, g, bl, 255))
        end
        # Center-left crimson column right against x = 256 (x = 196..255)
        (196...w).step(2) do |x|
          u = ((x - 196) / (w - 196.0)) ** 1.85 * vt
          r = (12 + 204 * u).round
          g = (0  + 52  * u).round
          bl = (2 + 76  * u).round
          b.fill_rect(x, y, 2, 4, Color.new(r, g, bl, 255))
        end
      end
      return b
    end

    # Exact B2W2 right pre-reveal: BOTTOM-HEAVY cobalt columns (pure dark #000003 at top y=0..40,
    # ramping down to (46,22,148) at y=260..320 — vertical inverse of crimson left!)
    def build_cobalt_right_bg(w, h)
      b = make_bmp(w, h)
      b.fill_rect(0, 0, w, h, Color.new(2, 0, 3, 255))
      (0...h).step(4) do |y|
        vb = ((y - 40.0) / 240.0).clamp(0.0, 1.0)
        next if vb <= 0.01
        # Center-right seam cobalt glow (x = 0..42)
        (0...42).step(2) do |x|
          u = ((1.0 - x / 42.0) ** 1.8) * vb
          r = (2  + 44  * u).round
          g = (0  + 22  * u).round
          bl = (3 + 145 * u).round
          b.fill_rect(x, y, 2, 4, Color.new(r, g, bl, 255))
        end
        # Far-right edge cobalt glow (x = 212..255)
        (212...w).step(2) do |x|
          u = (((x - 212) / (w - 212.0)) ** 1.8) * vb
          r = (2  + 44  * u).round
          g = (0  + 22  * u).round
          bl = (3 + 145 * u).round
          b.fill_rect(x, y, 2, 4, Color.new(r, g, bl, 255))
        end
      end
      return b
    end

    # Dense outer-space starfield (~320 varied-brightness stars + subtle indigo/violet nebula)
    def build_starfield(w, h)
      b = make_bmp(w, h)
      b.fill_rect(0, 0, w, h, Color.new(0, 0, 2, 255))
      # Subtle cosmic violet/indigo space-dust patches
      [
        [96, 260, 110, Color.new(28, 20, 64, 42)],
        [410, 120, 120, Color.new(18, 30, 72, 38)],
        [256, 192, 140, Color.new(22, 22, 68, 32)]
      ].each do |nx, ny, nr, col|
        (0...nr).step(8) do |r|
          a = (col.alpha * (1.0 - r.to_f / nr)).round
          next if a <= 0
          c = Color.new(col.red, col.green, col.blue, a)
          b.fill_rect(nx - r, ny - r / 2, r * 2, r, c)
        end
      end
      # 320 stationary pinpoint DS stars with varied tint/luminance
      palette = [
        Color.new(255, 255, 255, 245),
        Color.new(200, 220, 255, 225),
        Color.new(120, 140, 200, 195),
        Color.new(74, 88, 144, 165)
      ]
      320.times do |i|
        sx = ((i * 107 + 17) % (w / 2)) * 2
        sy = ((i * 73 + 29 + (i / 17) * 11) % (h / 2)) * 2
        b.fill_rect(sx, sy, 2, 2, palette[i % 4])
      end
      return b
    end

    # Small twinkling 4-point space sparkle
    def build_four_point_sparkle(d, tint)
      b = make_bmp(d, d); c = d / 2
      (0...c).step(2) do |i|
        u = 1.0 - i.to_f / c
        a = (255 * (u ** 1.3)).round.clamp(0, 255)
        col = (u > 0.45) ? Color.new(255, 255, 255, a) : Color.new(tint.red, tint.green, tint.blue, a)
        b.fill_rect(c - i, c - 1, i * 2 + 2, 2, col)
        b.fill_rect(c - 1, c - i, 2, i * 2 + 2, col)
      end
      b.fill_rect(c - 2, c - 2, 4, 4, Color.new(255, 255, 255, 255))
      return b
    end

    # Chunky glowing pixelated white diamond + cyan-blue aura flare (matches DS t=2.38 flares!)
    def build_diamond_flare(d)
      b = make_bmp(d, d); c = d / 2
      (0...d).step(2) do |y|
        dy = (y - c + 1).abs
        (0...d).step(2) do |x|
          dx = (x - c + 1).abs
          man = dx + dy
          # Pinched 4-point star metric for glowing diamond + spikes
          if man <= 14
            b.fill_rect(x, y, 2, 2, Color.new(255, 255, 255, 255))
          elsif man <= 24 || ((dx <= 2 && dy <= 34) || (dy <= 2 && dx <= 34))
            b.fill_rect(x, y, 2, 2, Color.new(104, 224, 255, 225))
          elsif man <= 32
            b.fill_rect(x, y, 2, 2, Color.new(28, 128, 244, 130))
          end
        end
      end
      return b
    end

    # Thin tapering white vertical slivers at top (y=0..48) & bottom (y=336..384) of center seam
    def build_center_sliver(h)
      b = make_bmp(6, h)
      48.times do |y|
        u = 1.0 - y / 48.0
        a = (245 * u).round
        bw = (y < 18) ? 4 : 2
        ox = (6 - bw) / 2
        b.fill_rect(ox, y, bw, 1, Color.new(240, 252, 255, a))
        b.fill_rect(ox, h - 1 - y, bw, 1, Color.new(240, 252, 255, a))
      end
      return b
    end

    def build_fallback_bolt(w, h, seed)
      b = make_bmp(w, h); cx = w / 2.0
      (0...h).step(4) do |y|
        nx = (cx + Math.sin(y * 0.14 + seed * 2.1) * 10).round
        b.fill_rect(nx - 6, y, 12, 4, Color.new(64, 216, 255, 200))
        b.fill_rect(nx - 3, y, 6, 4, Color.new(255, 255, 255, 255))
      end
      return b
    end

    def build_fallback_starburst(d)
      b = make_bmp(d, d); c = d / 2
      b.fill_rect(c - 32, c - 32, 64, 64, Color.new(255, 255, 255, 240))
      return b
    end

    def build_fallback_vs(ch, w, h)
      b = make_bmp(w, h)
      pbSetSystemFont(b) if defined?(pbSetSystemFont)
      b.font.size = 48; b.font.bold = true
      b.font.color = Color.new(5, 126, 250, 255)
      b.draw_text(0, 6, w, h - 8, ch, 1)
      return b
    end

    # Exact B2W2 borderless slanted "/" cyan-to-blue horizontal-fade corner banner (NO white border!)
    def build_corner_banner(name, corner, w, h)
      b = make_bmp(w, h)
      pbSetSystemFont(b) if defined?(pbSetSystemFont)
      stops = [
        [0.00,  35, 196, 252, 245],
        [0.20,  28, 184, 252, 240],
        [0.44,   8, 152, 253, 222],
        [0.68,  11, 117, 248, 180],
        [0.86,  13,  69, 192,  95],
        [1.00,  18,  43, 148,   0]
      ]
      slant = 36.0
      (0...h).step(2) do |y|
        if corner == :top_left
          max_x = (w - (y.to_f / h) * slant).round
          (0...max_x).step(2) do |x|
            u = x.to_f / [max_x, 1].max
            col = lerp_stops(stops, u)
            b.fill_rect(x, y, 2, 2, col) if col.alpha > 0
          end
        else
          min_x = (((h - y).to_f / h) * slant).round
          span = [w - min_x, 1].max
          (min_x...w).step(2) do |x|
            u = (w - 1 - x).to_f / span
            col = lerp_stops(stops, u)
            b.fill_rect(x, y, 2, 2, col) if col.alpha > 0
          end
        end
      end
      b.font.size = 24; b.font.bold = true
      if corner == :top_left
        b.font.color = Color.new(10, 26, 72, 235)
        b.draw_text(2, 13, w - 34, 28, name, 2)
        b.font.color = Color.new(255, 255, 255, 255)
        b.draw_text(0, 11, w - 34, 28, name, 2)
      else
        b.font.color = Color.new(10, 26, 72, 235)
        b.draw_text(30, 13, w - 34, 28, name, 0)
        b.font.color = Color.new(255, 255, 255, 255)
        b.draw_text(28, 11, w - 34, 28, name, 0)
      end
      return b
    end

    def lerp_stops(stops, u)
      u = u.clamp(0.0, 1.0)
      (0...(stops.length - 1)).each do |i|
        a = stops[i]; b = stops[i + 1]
        if u <= b[0]
          t = (u - a[0]) / [b[0] - a[0], 0.0001].max
          return Color.new(
            (a[1] + (b[1] - a[1]) * t).round,
            (a[2] + (b[2] - a[2]) * t).round,
            (a[3] + (b[3] - a[3]) * t).round,
            (a[4] + (b[4] - a[4]) * t).round
          )
        end
      end
      last = stops[-1]
      return Color.new(last[1], last[2], last[3], last[4])
    end

    def play
      t0 = System.uptime
      flash_se = false
      loop do
        t = System.uptime - t0
        break if t >= TOTAL_SECONDS
        if !flash_se && t >= 2.04
          flash_se = true
          pbSEPlay("Anim/Thunder2", 80, 115) rescue nil
        end
        step(t)
        Graphics.update
      end
      step(TOTAL_SECONDS)
      # Keep EBDX battle intro starting on Champion Harlan's black silhouette -> lit 16-frame pose!
      PrismfallVS.hold_pose = true if defined?(PrismfallVS)
    ensure
      dispose
    end

    def step(t)
      e = PrismfallVS

      # 0.00 - 0.45: Overworld dim -> dark 4-pointed concave star iris wipe -> solid #000000
      if t < 0.45
        @s["dim"].opacity = (130 * e.prog(t, 0.15, 0.32)).round
        wu = e.ease_in(e.prog(t, 0.28, 0.42))
        @s["iris_wipe"].zoom_x = @s["iris_wipe"].zoom_y = 4.2 * wu
      else
        @s["black_bg"].visible = true
      end

      # 0.48 - 2.18: Pre-reveal vertical split (Player left + top-heavy crimson;
      #              Harlan dimmed ~18% dark shadow right + bottom-heavy cobalt)
      if t >= 0.48 && t < 2.18
        lu = e.ease_out(e.prog(t, 0.48, 0.62))
        @s["red_glow"].visible = true; @s["red_glow"].opacity = (255 * lu).round
        @s["player"].visible = true;   @s["player"].opacity   = (255 * lu).round

        ru = e.ease_out(e.prog(t, 0.60, 0.80))
        @s["blue_glow"].visible = ru > 0; @s["blue_glow"].opacity = (255 * ru).round
        @s["foe"].visible = ru > 0;       @s["foe"].opacity       = (255 * ru).round
        @s["foe"].tone = Tone.new(-195, -205, -195, 110)
      end

      # 1.00 - 2.04: Exact B2W2 diagonal arc -> outward cock-back -> horizontal SLAM for V & S
      if t >= 1.00 && t < 5.30
        @s["V"].visible = true; @s["S"].visible = true
        alpha = (255 * e.prog(t, 1.00, 1.12)).round
        @s["V"].opacity = alpha; @s["S"].opacity = alpha

        if t < 1.28
          # Phase A1: Diagonal entry (matches DS t=1.25 V=(179,235), S=(316,151))
          u = e.ease_out(e.prog(t, 1.00, 1.28))
          @s["V"].x = (174 + (180 - 174) * u).round
          @s["V"].y = (238 + (234 - 238) * u).round
          @s["S"].x = (320 + (316 - 320) * u).round
          @s["S"].y = (148 + (152 - 148) * u).round
        elsif t < 1.55
          # Phase A2: Outward cock-back swing to DS hold (170,202) & (341,202)
          u = e.ease_out(e.prog(t, 1.28, 1.55))
          @s["V"].x = (180 + (170 - 180) * u).round
          @s["V"].y = (234 + (202 - 234) * u).round
          @s["S"].x = (316 + (341 - 316) * u).round
          @s["S"].y = (152 + (202 - 152) * u).round
        elsif t < 1.86
          # Phase B: Brief wind-up hold
          @s["V"].x = 170; @s["V"].y = 202
          @s["S"].x = 341; @s["S"].y = 202
        elsif t < 2.04
          # Phase C: Horizontal SLAM into settled DS positions V=(228,202), S=(284,206)
          u = e.ease_in(e.prog(t, 1.86, 2.04))
          @s["V"].x = (170 + (228 - 170) * u).round
          @s["V"].y = 202
          @s["S"].x = (341 + (284 - 341) * u).round
          @s["S"].y = (202 + (206 - 202) * u).round
        else
          # Locked dead-center as "VS."
          @s["V"].x = 228; @s["V"].y = 202
          @s["S"].x = 284; @s["S"].y = 206
        end

        @s["sliver"].visible = (t >= 1.70 && t < 2.08)
        @s["sliver"].opacity = (185 + 70 * Math.sin(t * 52.0)).round if @s["sliver"].visible
      end

      # 2.04 - 2.36: Pure #FFFFFF collision flash
      # 5.15 - 5.44: Sudden pure #FFFFFF exit flash
      w_alpha = 0
      w_alpha += e.pulse(t, 2.04, 2.16, 2.36, 255)
      w_alpha += e.pulse(t, 5.15, 5.26, 5.44, 255)
      @s["white"].opacity = w_alpha.round.clamp(0, 255)

      # 2.18 - 5.32: FULL 1:1 CHAMPION VS SCREEN
      if t >= 2.18 && t < 5.32
        @s["red_glow"].visible = false; @s["blue_glow"].visible = false
        @s["starfield"].visible = true
        @s["player"].visible = true; @s["player"].opacity = 255
        @s["foe"].visible = true; @s["foe"].opacity = 255
        @s["foe"].tone = Tone.new(0, 0, 0, 0)    # Revealed in full color!
        @s["dot"].visible = true

        # Thick organic white-core vertical plasma lightning cycling every ~120ms down x = 256
        @s["bolt"].visible = true
        @s["bolt"].bitmap = @bolts[(t / 0.12).to_i % 3]
        @s["bolt"].opacity = 250

        # Blazing white starburst behind "VS." (bursts huge 2.35x -> 1.05x on reveal 2.20..2.54s)
        @s["starburst"].visible = true
        if t < 2.54
          bu = e.ease_out(e.prog(t, 2.20, 2.54))
          sb_z = 2.35 - 1.30 * bu
        else
          sb_z = 1.02 + 0.08 * Math.sin((t - 2.54) * 14.0)
        end
        @s["starburst"].zoom_x = @s["starburst"].zoom_y = sb_z

        # 3 chunky glowing diamond star-flares flashing right after the white reveal (2.22..2.58s)
        if t >= 2.22 && t <= 2.58
          fu = e.prog(t, 2.22, 2.58)
          fa = (255 * Math.sin(fu * Math::PI)).round.clamp(0, 255)
          fz = 0.65 + 0.65 * Math.sin(fu * Math::PI)
          @flares.each do |fl|
            fl.visible = true
            fl.opacity = fa
            fl.zoom_x = fl.zoom_y = fz
          end
        else
          @flares.each { |fl| fl.visible = false }
        end

        # Borderless slanted cyan-to-blue corner name banners
        @s["ban_pl"].visible = true
        @s["ban_foe"].visible = true

        # Stationary twinkling 4-point cyan-white space sparkles
        @stars.each do |sp, ph, sz|
          tw = 0.5 + 0.5 * Math.sin(t * 4.2 + ph * 6.28)
          sp.visible = true
          sp.zoom_x = sp.zoom_y = sz * (0.45 + 0.65 * tw)
          sp.opacity = (240 * tw).round
        end
      end

      # 5.34 - 6.20: Solid black before battle arena fades in
      if t >= 5.34
        @s["black_out"].opacity = (255 * e.prog(t, 5.34, 5.44)).round
      end
    end

    def dispose
      return if @disposed
      @disposed = true
      w = @s["world"]
      w.bitmap.dispose if w && !w.disposed? && w.bitmap && !w.bitmap.disposed?
      @s.each_value { |sp| sp.dispose if sp && !sp.disposed? }
      @stars.each { |sp, *_| sp.dispose if sp && !sp.disposed? }
      @flares.each { |fl| fl.dispose if fl && !fl.disposed? }
      @owned_bmps.each { |b| b.dispose if b && !b.disposed? }
      [@left_vp, @right_vp, @over].each { |v| v.dispose if v && !v.disposed? }
    end
  end
end

# Priority 95 > standard PrismfallVS (90) -> Champion Harlan uses the exact 1:1 B2W2 Champion Iris intro
SpecialBattleIntroAnimations.register("prismfall_festival_iris_vs", 95,
  proc { |battle_type, foe, location| next PrismfallFestivalVS.applies?(battle_type, foe) },
  proc { |viewport, battle_type, foe, location|
    begin
      PrismfallFestivalVS::Sequence.new(viewport, foe[0]).play
    rescue StandardError => e
      echoln("[Prismfall Festival VS] #{e.class}: #{e.message}")
      viewport.color = Color.new(0, 0, 0, 255)
    end
  }
)
