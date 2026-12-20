#===============================================================================
# Prismfall EBDX Bridge - 011 B2W2 Champion Iris 1:1 Pre-Battle Cut-In (Harlan)
#-------------------------------------------------------------------------------
# Ground-up 1:1 recreation of Pokemon Black 2 / White 2 Champion Iris's pre-battle
# VS intro animation (measured frame-by-frame across 64 real DS frames), applied
# to Champion Harlan first:
#
#   0.00 - 0.46s  Overworld dims -> clean 4-pointed concave star iris wipe -> #000000
#   0.48 - 0.90s  Opposing vertical slide-ins on strict 50/50 split (x = 256):
#                   * Left (0..255): top-heavy crimson spotlight curtain + crisp native
#                     256x384 full-body Player VS illustration sliding DOWN from top
#                   * Right (256..511): bottom-heavy cobalt glow + crisp native 256x384
#                     full-body Champion Harlan VS illustration (dimmed shadowy maroon-
#                     brown) sliding UP from bottom
#   1.00 - 2.06s  Exact 4-stage B2W2 V & S choreography:
#                   * 1.00-1.24s: giant pure-white V plunges from top & S rockets from
#                     bottom (2.85x -> 1.0x)
#                   * 1.24-1.34s: first dead-center collision + bright energy orb flash,
#                     flipping V/S to blue-cyan gradient with white inner & dark outer rim
#                   * 1.34-1.62s: diagonal rebound -> inward orbit -> secondary spark
#                   * 1.62-2.06s: horizontal cock-back hold + slightly angled white seam
#                     slivers -> horizontal SLAM into settled "VS."
#   2.04 - 2.58s  Pure #FFFFFF collision flash -> transient soft-bloomed plasma shockwave
#                 cloud (dissipates completely by 2.58s; NO permanent starburst sticker!)
#                 + 3 soft optical lens-flare blooms
#   2.16 - 5.15s  FULL 1:1 CHAMPION VS HOLD:
#                   * Dense Milky Way cosmic nebula starfield (~650 pinpoint stars +
#                     subtle indigo/violet nebula clouds + shimmering glints)
#                   * Smooth luminous 6-frame white-core / cyan-halo vertical plasma
#                     lightning undulating down x = 256 (iris_bolt0..5.png, 65ms/frame)
#                   * Crisp unobstructed "VS." emblem + sleek FLUSH borderless slanted
#                     cyan-to-blue corner banners (y=0..42 top-left, y=342..384 bottom-right)
#   5.15 - 6.15s  Snappy #FFFFFF flash -> solid #000000 -> EBDX battle field fades in
#                 with Harlan black silhouette -> full color + 16-frame pose!
#===============================================================================
module PrismfallFestivalVS
  ENABLED       = true
  ALWAYS_TYPES  = [:CHAMPION_HARLAN]   # 1:1 Champion Iris baseline on Harlan first
  TOTAL_SECONDS = 6.15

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
    # Exact 3 post-flash soft optical lens-flare coords measured on DS (2x for 512x384)
    FLARE_COORDS = [
      [128, 157],  # (25%, 41%)
      [113, 273],  # (22%, 71%)
      [379, 177]   # (74%, 46%)
    ]

    def initialize(viewport, trainer)
      @vp = viewport
      @trainer = trainer
      @s = {}
      @glints = []
      @flares = []
      @bolts = []
      @owned_bmps = []
      @disposed = false
      @w = Graphics.width
      @h = Graphics.height
      @cx = @w / 2
      @cy = @h / 2
      base_z = @vp.z

      # --- 0. Overworld snap + dim + clean 4-pointed concave star iris wipe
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

      # --- 1. Pure black backdrop & pre-reveal crimson/cobalt vertical curtains
      @s["black_bg"] = Sprite.new(@vp)
      @s["black_bg"].bitmap = make_bmp(@w, @h)
      @s["black_bg"].bitmap.fill_rect(0, 0, @w, @h, Color.new(0, 0, 0))
      @s["black_bg"].visible = false; @s["black_bg"].z = 4

      @s["red_glow"] = Sprite.new(@vp)
      @s["red_glow"].bitmap = build_crimson_left_bg(@cx, @h)
      @s["red_glow"].x = 0; @s["red_glow"].y = 0
      @s["red_glow"].opacity = 0; @s["red_glow"].visible = false; @s["red_glow"].z = 5

      @s["blue_glow"] = Sprite.new(@vp)
      @s["blue_glow"].bitmap = build_cobalt_right_bg(@cx, @h)
      @s["blue_glow"].x = @cx; @s["blue_glow"].y = 0
      @s["blue_glow"].opacity = 0; @s["blue_glow"].visible = false; @s["blue_glow"].z = 5

      # --- 2. Dense Milky Way cosmic nebula starfield + shimmering soft glints
      @s["starfield"] = Sprite.new(@vp)
      @s["starfield"].bitmap = build_milky_way_bg(@w, @h)
      @s["starfield"].visible = false; @s["starfield"].z = 6

      flare_bmp = load_vs_asset("iris_flare") || build_fallback_flare(64)
      28.times do |i|
        sp = Sprite.new(@vp)
        sp.bitmap = flare_bmp
        sp.ox = flare_bmp.width / 2; sp.oy = flare_bmp.height / 2
        sp.x = ((i * 103 + 23) % (@w - 24)) + 12
        sp.y = ((i * 67 + 19) % (@h - 24)) + 12
        sp.blend_type = 1; sp.visible = false; sp.z = 7
        @glints.push([sp, (i * 0.37) % 6.28, 0.08 + (i % 4) * 0.035])
      end

      # --- 3. Left & Right clipped half-screen viewports (EXACT 50/50 vertical split at x = 256)
      @left_vp  = Viewport.new(0, 0, @cx, @h);   @left_vp.z  = base_z + 1
      @right_vp = Viewport.new(@cx, 0, @cx, @h); @right_vp.z = base_z + 1

      # Left: Crisp native 256x384 full-body Player VS illustration (slides DOWN from top!)
      pl_full = load_vs_asset("iris_player_full")
      @s["player"] = Sprite.new(@left_vp)
      if pl_full
        @s["player"].bitmap = pl_full
        @s["player"].x = 0; @s["player"].y = -@h
      else
        pl_bmp, pl_rect = load_trainer_frame(PrismfallVS.player_id, 0)
        @s["player"].bitmap = pl_bmp; @s["player"].src_rect = pl_rect
        @s["player"].ox = pl_rect.width / 2; @s["player"].oy = 8
        @s["player"].x = 122; @s["player"].y = -@h
        @s["player"].zoom_x = @s["player"].zoom_y = (pl_rect.height <= 160) ? 2.5 : 1.5
        @s["player"].mirror = true
      end
      @pl_full_mode = !pl_full.nil?
      @s["player"].visible = false; @s["player"].z = 10

      # Right: Crisp native 256x384 full-body Champion Harlan VS illustration (slides UP from bottom!)
      foe_full = load_vs_asset("iris_harlan_full")
      @s["foe"] = Sprite.new(@right_vp)
      if foe_full
        @s["foe"].bitmap = foe_full
        @s["foe"].x = 0; @s["foe"].y = @h
      else
        foe_bmp, foe_rect = load_trainer_frame(@trainer.trainer_type.to_s, 8)
        @s["foe"].bitmap = foe_bmp; @s["foe"].src_rect = foe_rect
        @s["foe"].ox = (foe_rect.width * 0.55).round; @s["foe"].oy = 8
        @s["foe"].x = 128; @s["foe"].y = @h
        @s["foe"].zoom_x = @s["foe"].zoom_y = (foe_rect.height <= 160) ? 2.5 : 1.5
      end
      @foe_full_mode = !foe_full.nil?
      @s["foe"].tone = Tone.new(-195, -210, -200, 100)   # Shadowy dark maroon-brown pre-reveal
      @s["foe"].visible = false; @s["foe"].z = 10

      # --- 4. Overlay viewport: angled slivers, 6-frame plasma lightning, clash orbs, shockwave, V/S/., banners, flash
      @over = Viewport.new(0, 0, @w, @h)
      @over.z = base_z + 2

      # Slightly angled bright white seam slivers cracking from top & bottom edges (1.74-2.06s)
      @s["sliver"] = Sprite.new(@over)
      @s["sliver"].bitmap = build_angled_slivers(@h)
      @s["sliver"].x = @cx - 12; @s["sliver"].y = 0
      @s["sliver"].blend_type = 1; @s["sliver"].visible = false; @s["sliver"].z = 12

      # 6 smooth frames of luminous soft-bloomed vertical plasma lightning (iris_bolt0..5.png)
      6.times do |i|
        @bolts.push(load_vs_asset("iris_bolt#{i}") || build_fallback_bolt(128, @h, i))
      end
      @s["bolt"] = Sprite.new(@over)
      @s["bolt"].bitmap = @bolts[0]
      @s["bolt"].ox = @bolts[0].width / 2; @s["bolt"].x = @cx; @s["bolt"].y = 0
      @s["bolt"].blend_type = 1; @s["bolt"].visible = false; @s["bolt"].z = 15

      # Center clash energy orb flash (used for first clash 1.22-1.38s & secondary orbit spark 1.56-1.70s)
      @s["clash_orb"] = Sprite.new(@over)
      @s["clash_orb"].bitmap = flare_bmp
      @s["clash_orb"].ox = flare_bmp.width / 2; @s["clash_orb"].oy = flare_bmp.height / 2
      @s["clash_orb"].x = @cx; @s["clash_orb"].y = @cy
      @s["clash_orb"].blend_type = 1; @s["clash_orb"].visible = false; @s["clash_orb"].z = 18

      # Transient soft-bloomed plasma shockwave (2.14-2.58s ONLY — dissipates completely during VS hold!)
      sw_bmp = load_vs_asset("iris_shockwave") || build_fallback_flare(240)
      @s["shockwave"] = Sprite.new(@over)
      @s["shockwave"].bitmap = sw_bmp
      @s["shockwave"].ox = sw_bmp.width / 2; @s["shockwave"].oy = sw_bmp.height / 2
      @s["shockwave"].x = @cx; @s["shockwave"].y = 202
      @s["shockwave"].blend_type = 1; @s["shockwave"].visible = false; @s["shockwave"].z = 19

      # 3 soft optical lens-flare blooms flashing right after reveal (2.18-2.56s)
      FLARE_COORDS.each do |fx, fy|
        fl = Sprite.new(@over)
        fl.bitmap = flare_bmp
        fl.ox = flare_bmp.width / 2; fl.oy = flare_bmp.height / 2
        fl.x = fx; fl.y = fy
        fl.blend_type = 1; fl.visible = false; fl.z = 26
        @flares.push(fl)
      end

      # Sleek B2W2 V, S, "." + pure-white zoom silhouettes
      @v_col = load_vs_asset("iris_vs_v")       || build_fallback_vs("V", 60, 76)
      @s_col = load_vs_asset("iris_vs_s")       || build_fallback_vs("S", 60, 76)
      @v_wht = load_vs_asset("iris_vs_v_white") || @v_col
      @s_wht = load_vs_asset("iris_vs_s_white") || @s_col
      d_bmp  = load_vs_asset("iris_vs_dot")     || build_fallback_vs(".", 24, 24)

      @s["V"] = Sprite.new(@over)
      @s["V"].bitmap = @v_wht
      @s["V"].ox = @v_wht.width / 2; @s["V"].oy = @v_wht.height / 2
      @s["V"].visible = false; @s["V"].z = 22

      @s["S"] = Sprite.new(@over)
      @s["S"].bitmap = @s_wht
      @s["S"].ox = @s_wht.width / 2; @s["S"].oy = @s_wht.height / 2
      @s["S"].visible = false; @s["S"].z = 22

      @s["dot"] = Sprite.new(@over)
      @s["dot"].bitmap = d_bmp
      @s["dot"].ox = d_bmp.width / 2; @s["dot"].oy = d_bmp.height / 2
      @s["dot"].x = 312; @s["dot"].y = 228; @s["dot"].visible = false; @s["dot"].z = 22

      # Sleek FLUSH borderless slanted "/" cyan-to-blue corner banners (y=0..42 top-left, y=342..384 bottom-right)
      pl_name = ($player && $player.name && !$player.name.empty?) ? $player.name : "Player"
      @s["ban_pl"] = Sprite.new(@over)
      @s["ban_pl"].bitmap = build_corner_banner(pl_name, :top_left, 204, 42)
      @s["ban_pl"].x = 0; @s["ban_pl"].y = 0; @s["ban_pl"].visible = false; @s["ban_pl"].z = 20

      @s["ban_foe"] = Sprite.new(@over)
      @s["ban_foe"].bitmap = build_corner_banner(@trainer.name.to_s, :bottom_right, 196, 42)
      @s["ban_foe"].x = @w - 196; @s["ban_foe"].y = @h - 42; @s["ban_foe"].visible = false; @s["ban_foe"].z = 20

      # Pure #FFFFFF flash & solid #000000 exit blackout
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

    # Clean solid-black 4-pointed concave star iris wipe (NO scanlines)
    def build_concave_star_wipe(d)
      b = make_bmp(d, d)
      r = d / 2.0
      pow = 0.60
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

    # Top-heavy velvety crimson spotlight curtain (left half)
    def build_crimson_left_bg(w, h)
      b = make_bmp(w, h)
      b.fill_rect(0, 0, w, h, Color.new(10, 0, 2, 255))
      (0...h).step(4) do |y|
        vt = (1.0 - 0.82 * (y.to_f / h)).clamp(0.14, 1.0)
        (0...44).step(2) do |x|
          u = ((1.0 - x / 44.0) ** 1.65) * vt
          b.fill_rect(x, y, 2, 4, Color.new((10 + 132 * u).round, (32 * u).round, (2 + 48 * u).round, 255))
        end
        (186...w).step(2) do |x|
          u = (((x - 186) / (w - 186.0)) ** 1.8) * vt
          b.fill_rect(x, y, 2, 4, Color.new((10 + 214 * u).round, (54 * u).round, (2 + 78 * u).round, 255))
        end
      end
      return b
    end

    # Bottom-heavy deep cobalt glow (right half — vertical inverse of left crimson)
    def build_cobalt_right_bg(w, h)
      b = make_bmp(w, h)
      b.fill_rect(0, 0, w, h, Color.new(2, 0, 4, 255))
      (0...h).step(4) do |y|
        vb = ((y - 42.0) / 235.0).clamp(0.0, 1.0)
        next if vb <= 0.01
        (0...48).step(2) do |x|
          u = ((1.0 - x / 48.0) ** 1.75) * vb
          b.fill_rect(x, y, 2, 4, Color.new((2 + 46 * u).round, (24 * u).round, (4 + 150 * u).round, 255))
        end
        (208...w).step(2) do |x|
          u = (((x - 208) / (w - 208.0)) ** 1.75) * vb
          b.fill_rect(x, y, 2, 4, Color.new((2 + 46 * u).round, (24 * u).round, (4 + 150 * u).round, 255))
        end
      end
      return b
    end

    # Dense Milky Way cosmic nebula dust field
    def build_milky_way_bg(w, h)
      b = make_bmp(w, h)
      b.fill_rect(0, 0, w, h, Color.new(1, 1, 5, 255))
      [
        [95, 290, 150, Color.new(38, 24, 88, 42)],
        [185, 190, 140, Color.new(22, 42, 102, 36)],
        [340, 145, 160, Color.new(44, 26, 94, 40)],
        [430, 260, 145, Color.new(20, 44, 110, 34)],
        [256, 192, 130, Color.new(28, 66, 138, 30)]
      ].each do |nx, ny, nr, col|
        (0...nr).step(10) do |r|
          a = (col.alpha * (1.0 - r.to_f / nr)).round
          next if a <= 0
          c = Color.new(col.red, col.green, col.blue, a)
          b.fill_rect(nx - r, ny - (r * 0.65).round, r * 2, (r * 1.3).round, c)
        end
      end
      pal = [
        Color.new(255, 255, 255, 240),
        Color.new(198, 224, 255, 215),
        Color.new(140, 172, 240, 185),
        Color.new(215, 190, 255, 175),
        Color.new(112, 136, 205, 145)
      ]
      rng = Random.new(20120623)
      680.times do |i|
        sx = rng.rand(w)
        sy = if i < 310
               (h * 0.78 - (sx.to_f / w) * h * 0.56 + (rng.rand - 0.5) * 145).round.clamp(0, h - 2)
             else
               rng.rand(h)
             end
        sz = (rng.rand > 0.92) ? 2 : 1
        b.fill_rect(sx, sy, sz, sz, pal[i % 5])
      end
      return b
    end

    # Slightly angled bright white seam slivers cracking from top & bottom edges (1.74-2.06s)
    def build_angled_slivers(h)
      b = make_bmp(24, h)
      84.times do |y|
        u = 1.0 - y / 84.0
        # Top sliver leans right->left; bottom leans left->right
        tx = (16 - y * 0.08).round
        bx = (8  + y * 0.08).round
        b.fill_rect(tx - 2, y, 6, 1, Color.new(96, 220, 255, (145 * u).round))
        b.fill_rect(tx,     y, 2, 1, Color.new(255, 255, 255, (250 * u).round))
        b.fill_rect(bx - 2, h - 1 - y, 6, 1, Color.new(96, 220, 255, (145 * u).round))
        b.fill_rect(bx,     h - 1 - y, 2, 1, Color.new(255, 255, 255, (250 * u).round))
      end
      return b
    end

    def build_fallback_flare(d)
      b = make_bmp(d, d); c = d / 2.0
      (0...d).step(2) do |y|
        (0...d).step(2) do |x|
          r = Math.hypot(x - c, y - c) / (d * 0.48)
          next if r >= 1.0
          a = (255 * ((1.0 - r) ** 1.8)).round.clamp(0, 255)
          b.fill_rect(x, y, 2, 2, Color.new(180 + (75 * (1 - r)).round, 235, 255, a))
        end
      end
      return b
    end

    def build_fallback_bolt(w, h, seed)
      b = make_bmp(w, h); cx = w / 2.0
      (0...h).step(4) do |y|
        nx = (cx + Math.sin(y * 0.08 + seed * 1.1) * 9).round
        b.fill_rect(nx - 6, y, 12, 4, Color.new(64, 216, 255, 160))
        b.fill_rect(nx - 2, y, 4, 4, Color.new(255, 255, 255, 255))
      end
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

    # Sleek FLUSH borderless slanted "/" cyan-to-blue horizontal-fade corner banner
    def build_corner_banner(name, corner, w, h)
      b = make_bmp(w, h)
      pbSetSystemFont(b) if defined?(pbSetSystemFont)
      stops = [
        [0.00,  35, 196, 252, 245],
        [0.24,  24, 178, 252, 237],
        [0.50,   8, 146, 253, 217],
        [0.74,  11, 108, 242, 158],
        [0.90,  13,  62, 186,  64],
        [1.00,  18,  43, 148,   0]
      ]
      slant = 34.0
      (0...h).step(2) do |y|
        if corner == :top_left
          max_x = (w - (y.to_f / h) * slant).round
          (0...max_x).step(2) do |x|
            col = lerp_stops(stops, x.to_f / [max_x, 1].max)
            b.fill_rect(x, y, 2, 2, col) if col.alpha > 0
          end
        else
          min_x = (((h - y).to_f / h) * slant).round
          span = [w - min_x, 1].max
          (min_x...w).step(2) do |x|
            col = lerp_stops(stops, (w - 1 - x).to_f / span)
            b.fill_rect(x, y, 2, 2, col) if col.alpha > 0
          end
        end
      end
      b.font.size = 23; b.font.bold = true
      if corner == :top_left
        b.font.color = Color.new(8, 20, 62, 235)
        b.draw_text(2, 10, w - 34, 26, name, 2)
        b.font.color = Color.new(255, 255, 255, 255)
        b.draw_text(0, 8, w - 34, 26, name, 2)
      else
        b.font.color = Color.new(8, 20, 62, 235)
        b.draw_text(34, 10, w - 36, 26, name, 0)
        b.font.color = Color.new(255, 255, 255, 255)
        b.draw_text(32, 8, w - 36, 26, name, 0)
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

    def ease_in_out(u)
      u < 0.5 ? (4 * u * u * u) : (1.0 - ((-2 * u + 2) ** 3) / 2.0)
    end

    def play
      t0 = System.uptime
      clash_se = false
      flash_se = false
      loop do
        t = System.uptime - t0
        break if t >= TOTAL_SECONDS
        if !clash_se && t >= 1.24
          clash_se = true
          pbSEPlay("Anim/Hit2", 70, 125) rescue nil
        end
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

      # 0.00 - 0.46s: Overworld dim -> clean 4-pointed concave star iris wipe -> solid #000000
      if t < 0.46
        @s["dim"].opacity = (124 * e.prog(t, 0.10, 0.28)).round
        wu = e.ease_in(e.prog(t, 0.22, 0.42))
        @s["iris_wipe"].zoom_x = @s["iris_wipe"].zoom_y = 4.2 * wu
      else
        @s["black_bg"].visible = true
      end

      revealed = t >= 2.16

      # 0.48 - 2.16s: Opposing vertical slide-ins over top-heavy crimson left & bottom-heavy cobalt right
      if t >= 0.48 && !revealed
        lu = e.ease_out(e.prog(t, 0.48, 0.64))
        @s["red_glow"].visible = true; @s["red_glow"].opacity = (255 * lu).round
        psu = e.ease_out(e.prog(t, 0.48, 0.74))
        @s["player"].visible = true; @s["player"].opacity = 255
        @s["player"].y = (-@h + (@pl_full_mode ? @h : @h + 58) * psu).round

        if t >= 0.60
          ru = e.ease_out(e.prog(t, 0.60, 0.80))
          @s["blue_glow"].visible = true; @s["blue_glow"].opacity = (255 * ru).round
        end
        if t >= 0.62
          hsu = e.ease_out(e.prog(t, 0.62, 0.90))
          @s["foe"].visible = true; @s["foe"].opacity = 255
          @s["foe"].y = (@h - (@foe_full_mode ? @h : @h - 12) * hsu).round
          @s["foe"].tone = Tone.new(-195, -210, -200, 100)
        end
      end

      # 1.00 - 5.32s: Exact real DS 4-stage V & S choreography!
      if t >= 1.00 && t < 5.32
        @s["V"].visible = true; @s["S"].visible = true
        sc = 1.0
        use_white = false
        if t < 1.24
          # Stage 3a: GIANT pure-white V & S plunge cleanly inside viewport!
          u = e.ease_in(e.prog(t, 1.00, 1.24))
          sc = 2.25 + (1.0 - 2.25) * u
          vx = 186 + (236 - 186) * u; vy = 44 + (192 - 44) * u
          sx = 326 + (276 - 326) * u; sy = 340 + (192 - 340) * u
          use_white = true
        elsif t < 1.34
          # Stage 3b: First dead-center collision & color lock
          vx = 236; vy = 192; sx = 276; sy = 192
        elsif t < 1.46
          # Stage 3c-1: Diagonal rebound outward
          u = e.ease_out(e.prog(t, 1.34, 1.46))
          vx = 236 + (176 - 236) * u; vy = 192 + (238 - 192) * u
          sx = 276 + (318 - 276) * u; sy = 192 + (148 - 192) * u
        elsif t < 1.62
          # Stage 3c-2: Orbit back inward toward secondary center spark
          u = ease_in_out(e.prog(t, 1.46, 1.62))
          vx = 176 + (214 - 176) * u; vy = 238 + (198 - 238) * u
          sx = 318 + (298 - 318) * u; sy = 148 + (198 - 148) * u
        elsif t < 1.74
          # Stage 3d-1: Pull apart horizontally into cock-back hold
          u = e.ease_out(e.prog(t, 1.62, 1.74))
          vx = 214 + (170 - 214) * u; vy = 198 + (202 - 198) * u
          sx = 298 + (341 - 298) * u; sy = 198 + (202 - 198) * u
        elsif t < 1.90
          # Stage 3d-2: Wind-up hold
          vx = 170; vy = 202; sx = 341; sy = 202
        elsif t < 2.06
          # Stage 3d-3: Horizontal SLAM into settled tighter hero center!
          u = e.ease_in(e.prog(t, 1.90, 2.06))
          sc = 1.0 + 0.10 * u
          vx = 170 + (233 - 170) * u; vy = 202
          sx = 341 + (280 - 341) * u; sy = 202 + (205 - 202) * u
        else
          sc = 1.10
          vx = 233; vy = 202; sx = 280; sy = 205
        end

        @s["V"].bitmap = use_white ? @v_wht : @v_col
        @s["S"].bitmap = use_white ? @s_wht : @s_col
        @s["V"].zoom_x = @s["V"].zoom_y = sc
        @s["S"].zoom_x = @s["S"].zoom_y = sc
        @s["V"].x = vx.round; @s["V"].y = vy.round
        @s["S"].x = sx.round; @s["S"].y = sy.round
        @s["dot"].x = 307; @s["dot"].y = 228

        # First center clash orb (1.22-1.38s) & secondary orbit spark (1.56-1.70s)
        c1 = e.pulse(t, 1.22, 1.26, 1.38, 255)
        c2 = e.pulse(t, 1.56, 1.61, 1.70, 200)
        if c1 > 0
          @s["clash_orb"].visible = true
          @s["clash_orb"].y = @cy
          @s["clash_orb"].opacity = c1.round
          @s["clash_orb"].zoom_x = @s["clash_orb"].zoom_y = 1.0 + (c1 / 255.0) * 1.1
        elsif c2 > 0
          @s["clash_orb"].visible = true
          @s["clash_orb"].y = 198
          @s["clash_orb"].opacity = c2.round
          @s["clash_orb"].zoom_x = @s["clash_orb"].zoom_y = 0.7 + (c2 / 255.0) * 0.7
        else
          @s["clash_orb"].visible = false
        end

        @s["sliver"].visible = (t >= 1.74 && t < 2.08)
        @s["sliver"].opacity = (195 + 60 * Math.sin(t * 68.0)).round if @s["sliver"].visible
      end

      # Pure #FFFFFF flashes (2.04-2.28 collision reveal & 5.15-5.42 exit)
      w_alpha = 0
      w_alpha += e.pulse(t, 2.04, 2.13, 2.28, 255)
      w_alpha += e.pulse(t, 5.15, 5.24, 5.42, 255)
      @s["white"].opacity = w_alpha.round.clamp(0, 255)

      # 2.16 - 5.32s: FULL 1:1 CHAMPION VS HOLD (NO permanent starburst sticker!)
      if revealed && t < 5.32
        @s["red_glow"].visible = false; @s["blue_glow"].visible = false
        @s["starfield"].visible = true
        @s["player"].visible = true; @s["player"].y = @pl_full_mode ? 0 : 58; @s["player"].opacity = 255
        @s["foe"].visible = true; @s["foe"].y = @foe_full_mode ? 0 : 12; @s["foe"].opacity = 255
        @s["foe"].tone = Tone.new(0, 0, 0, 0)    # Full color reveal!
        @s["dot"].visible = true

        # Smooth luminous 6-frame vertical plasma lightning cycling ~65ms down x = 256
        @s["bolt"].visible = true
        @s["bolt"].bitmap = @bolts[(t / 0.065).to_i % 6]
        @s["bolt"].opacity = 252

        # Massive transient soft-bloomed plasma shockwave (2.14-2.58s ONLY — vanishes cleanly!)
        if t >= 2.14 && t <= 2.58
          su = e.prog(t, 2.14, 2.58)
          @s["shockwave"].visible = true
          z = su < 0.45 ? (1.35 + 1.05 * e.ease_out(su / 0.45)) : (2.40 - 1.15 * e.ease_in((su - 0.45) / 0.55))
          a = su < 0.42 ? 255 : (255 * ((1.0 - (su - 0.42) / 0.58) ** 1.35)).round.clamp(0, 255)
          @s["shockwave"].zoom_x = @s["shockwave"].zoom_y = z
          @s["shockwave"].opacity = a
        else
          @s["shockwave"].visible = false
        end

        # 3 soft optical lens-flare blooms (2.18-2.56s ONLY)
        if t >= 2.18 && t <= 2.56
          fu = e.prog(t, 2.18, 2.56)
          s = Math.sin(fu * Math::PI)
          @flares.each do |fl|
            fl.visible = true
            fl.opacity = (235 * s).round.clamp(0, 255)
            fl.zoom_x = fl.zoom_y = 0.55 + 0.50 * s
          end
        else
          @flares.each { |fl| fl.visible = false }
        end

        # Sleek flush corner name banners
        @s["ban_pl"].visible = true
        @s["ban_foe"].visible = true

        # Gentle shimmering Milky Way star glints
        @glints.each do |sp, ph, sz|
          tw = 0.5 + 0.5 * Math.sin(t * 3.6 + ph)
          sp.visible = tw > 0.25
          if sp.visible
            sp.zoom_x = sp.zoom_y = sz * tw
            sp.opacity = (140 * tw).round
          end
        end
      end

      # 5.34 - 6.15s: Solid black blackout pause before battle arena fades in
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
      @glints.each { |sp, *_| sp.dispose if sp && !sp.disposed? }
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
