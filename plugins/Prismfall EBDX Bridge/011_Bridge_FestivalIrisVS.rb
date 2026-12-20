#===============================================================================
# Prismfall EBDX Bridge - 011 B2W2 Champion Iris 1:1 Pre-Battle Cut-In (v5)
#-------------------------------------------------------------------------------
# True 1:1 Nintendo DS Pokemon Black 2 / White 2 Champion Iris VS cut-in rebuilt
# against Game Freak's decompiled `fld3d_ci.c` (`FIELD_3D_CUTIN_FADE_KEYS_06` /
# `SOUND_KEYS_06`) and 60fps real DS captures, applied to Champion Harlan first:
#
#   0.00 - 0.12s  Snappy 2-frame DS white encounter flash over overworld
#   0.12 - 0.50s  Crisp pixel 4-pointed concave star wipe -> #000000
#   0.50 - 0.96s  Opposing vertical slide-ins on strict 50/50 split (x = 256):
#                   * Left (0..255): top-heavy crimson spotlight curtain + native
#                     256x384 full-body Player VS illustration sliding DOWN
#                   * Right (256..511): bottom-heavy cobalt glow + balanced-lum
#                     native 256x384 full-body Harlan (+16px right clearance,
#                     cobalt-legible pre-reveal dim) sliding UP
#   0.96 - 1.94s  Kinetic curved-orbit B2W2 V & S choreography:
#                   * 0.96-1.20s: giant pure-white V plunges & S rockets inward
#                   * 1.20-1.56s: clash #1 + curved orbital arc bounce -> clash #2
#                   * 1.56-1.80s: horizontal cock-back with high-freq +/-2px tremble
#                     + slightly angled bright white seam slivers
#                   * 1.80-1.94s: hard horizontal SLAM into settled "VS."
#   1.94 - 2.44s  Exact 1-frame snap to #FFFFFF (held 3f, 5f decay) + camera impact
#                 shake + VS. overshoot (1.22x -> 1.0x) + ragged billowing pixel
#                 plasma shockwave (leaves both faces readable!) + 3 star-flares
#   2.04 - 3.88s  ALIVE 1.84s REAL-DS CHAMPION VS HOLD:
#                   * Continuously streaming diagonal Milky Way pixel starfield
#                     (Plane wrapping iris_space_tile.png behind trainers & banners)
#                   * Jagged, angular 6-frame crackling pixel-art lightning bolts
#                     (iris_bolt0..5.png at ~14fps, NO blurry vertical glow bar!)
#                   * Sliding flush translucent cyan corner banners (Player / Harlan)
#                   * 2.62-2.94s: mid-hold VS. scale pulse + expanding pixel energy
#                     ring burst behind VS. (iris_ring.png)
#                   * 3.24-3.52s: hot white center electric spark across front of VS.
#   3.88 - 4.22s  Center-expanding white energy sphere exit from VS. -> #FFFFFF
#   4.22 - 4.78s  Crisp 0.56s solid #000000 blackout into EBDX Champion battle!
#===============================================================================
module PrismfallFestivalVS
  ENABLED       = true
  ALWAYS_TYPES  = [:CHAMPION_HARLAN]
  TOTAL_SECONDS = 4.78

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
    FLARE_COORDS = [
      [112, 148],
      [96,  276],
      [404, 168],
      [414, 272]
    ]

    def initialize(viewport, trainer)
      @vp = viewport
      @trainer = trainer
      @s = {}
      @flares = []
      @bolts = []
      @owned_bmps = []
      @disposed = false
      @w = Graphics.width
      @h = Graphics.height
      @cx = @w / 2
      @cy = @h / 2
      base_z = @vp.z

      # --- 0. Overworld snap + encounter flash + pixel 4-point concave star wipe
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

      # --- 1. Solid black backdrop + pre-reveal crimson/cobalt vertical curtains
      @s["black_bg"] = Sprite.new(@vp)
      @s["black_bg"].bitmap = make_bmp(@w, @h)
      @s["black_bg"].bitmap.fill_rect(0, 0, @w, @h, Color.new(0, 0, 0))
      @s["black_bg"].visible = false; @s["black_bg"].z = 4

      @s["crimson_bg"] = Sprite.new(@vp)
      @s["crimson_bg"].bitmap = build_crimson_spotlight(@cx, @h)
      @s["crimson_bg"].x = 0; @s["crimson_bg"].y = 0
      @s["crimson_bg"].opacity = 0; @s["crimson_bg"].visible = false; @s["crimson_bg"].z = 5

      @s["cobalt_bg"] = Sprite.new(@vp)
      @s["cobalt_bg"].bitmap = build_cobalt_spotlight(@cx, @h)
      @s["cobalt_bg"].x = @cx; @s["cobalt_bg"].y = 0
      @s["cobalt_bg"].opacity = 0; @s["cobalt_bg"].visible = false; @s["cobalt_bg"].z = 5

      # --- 2. Continuously scrolling diagonal Milky Way pixel starfield Plane
      @space_plane = Plane.new(@vp)
      @space_plane.bitmap = load_ebdx_vs("iris_space_tile") || build_fallback_space(@w, @h)
      @space_plane.visible = false
      @space_plane.z = 6

      # --- 3. Strict 50/50 clipped viewports for native 256x384 full-body VS illustrations
      @left_vp  = Viewport.new(0, 0, @cx, @h);   @left_vp.z  = base_z + 10
      @right_vp = Viewport.new(@cx, 0, @cx, @h); @right_vp.z = base_z + 10
      @over     = Viewport.new(0, 0, @w, @h);    @over.z     = base_z + 20

      pl_bmp  = load_ebdx_vs("iris_player_full")
      foe_bmp = load_ebdx_vs("iris_harlan_full")

      @s["player"] = Sprite.new(@left_vp)
      @s["player"].bitmap = pl_bmp if pl_bmp
      if pl_bmp
        @s["player"].ox = pl_bmp.width / 2
        @s["player"].oy = pl_bmp.height
      end
      @s["player"].x = @cx / 2 - 4
      @s["player"].y = -@h
      @s["player"].visible = false
      @s["player"].z = 10

      @s["foe"] = Sprite.new(@right_vp)
      @s["foe"].bitmap = foe_bmp if foe_bmp
      if foe_bmp
        @s["foe"].ox = foe_bmp.width / 2
        @s["foe"].oy = foe_bmp.height
      end
      # +16px right clearance so Harlan's Pokeball hand never clips into the x=256 bolt!
      @s["foe"].x = @cx / 2 + 16
      @s["foe"].y = @h * 2
      # Cobalt-tinted legible dim before reveal (matching DS s102_#5, never pitch black)
      @s["foe"].tone = Tone.new(-125, -130, -96, 20)
      @s["foe"].visible = false
      @s["foe"].z = 10

      # --- 4. Jagged crackling 6-frame DS pixel lightning (NO blurry vertical bar!)
      6.times { |i| @bolts << load_ebdx_vs("iris_bolt#{i}") }
      @s["bolt"] = Sprite.new(@over)
      @s["bolt"].bitmap = @bolts[0] if @bolts[0]
      if @bolts[0]
        @s["bolt"].ox = @bolts[0].width / 2
        @s["bolt"].oy = @bolts[0].height / 2
      end
      @s["bolt"].x = @cx; @s["bolt"].y = @cy
      @s["bolt"].blend_type = 1
      @s["bolt"].visible = false; @s["bolt"].z = 14

      # --- 5. Slightly angled bright white seam slivers (1.64 - 1.94s)
      slv_bmp = build_angled_sliver(28, 220)
      @s["sliver_top"] = Sprite.new(@over)
      @s["sliver_top"].bitmap = slv_bmp
      @s["sliver_top"].ox = 14; @s["sliver_top"].oy = 0
      @s["sliver_top"].x = @cx + 4; @s["sliver_top"].y = -220
      @s["sliver_top"].blend_type = 1
      @s["sliver_top"].visible = false; @s["sliver_top"].z = 15

      @s["sliver_bot"] = Sprite.new(@over)
      @s["sliver_bot"].bitmap = slv_bmp
      @s["sliver_bot"].ox = 14; @s["sliver_bot"].oy = 220
      @s["sliver_bot"].x = @cx - 4; @s["sliver_bot"].y = @h + 220
      @s["sliver_bot"].blend_type = 1
      @s["sliver_bot"].visible = false; @s["sliver_bot"].z = 15

      # --- 6. Ragged billowing pixel shockwave + mid-hold expanding energy ring
      sw_bmp = load_ebdx_vs("iris_shockwave")
      @s["shockwave"] = Sprite.new(@over)
      @s["shockwave"].bitmap = sw_bmp if sw_bmp
      if sw_bmp
        @s["shockwave"].ox = sw_bmp.width / 2
        @s["shockwave"].oy = sw_bmp.height / 2
      end
      @s["shockwave"].x = @cx; @s["shockwave"].y = @cy
      @s["shockwave"].blend_type = 1
      @s["shockwave"].visible = false; @s["shockwave"].z = 18

      ring_bmp = load_ebdx_vs("iris_ring")
      @s["ring"] = Sprite.new(@over)
      @s["ring"].bitmap = ring_bmp if ring_bmp
      if ring_bmp
        @s["ring"].ox = ring_bmp.width / 2
        @s["ring"].oy = ring_bmp.height / 2
      end
      @s["ring"].x = @cx; @s["ring"].y = @cy + 6
      @s["ring"].blend_type = 1
      @s["ring"].visible = false; @s["ring"].z = 19

      # --- 7. Chunky glossy white-rimmed B2W2 "V", "S", "." + white silhouettes
      @v_col = load_ebdx_vs("iris_vs_v")
      @s_col = load_ebdx_vs("iris_vs_s")
      @v_wht = load_ebdx_vs("iris_vs_v_white")
      @s_wht = load_ebdx_vs("iris_vs_s_white")
      dot_bmp = load_ebdx_vs("iris_vs_dot")

      @s["vs_v"] = Sprite.new(@over)
      @s["vs_v"].bitmap = @v_wht || @v_col
      if @s["vs_v"].bitmap
        @s["vs_v"].ox = @s["vs_v"].bitmap.width / 2
        @s["vs_v"].oy = @s["vs_v"].bitmap.height / 2
      end
      @s["vs_v"].visible = false; @s["vs_v"].z = 22

      @s["vs_s"] = Sprite.new(@over)
      @s["vs_s"].bitmap = @s_wht || @s_col
      if @s["vs_s"].bitmap
        @s["vs_s"].ox = @s["vs_s"].bitmap.width / 2
        @s["vs_s"].oy = @s["vs_s"].bitmap.height / 2
      end
      @s["vs_s"].visible = false; @s["vs_s"].z = 22

      @s["vs_dot"] = Sprite.new(@over)
      @s["vs_dot"].bitmap = dot_bmp if dot_bmp
      if dot_bmp
        @s["vs_dot"].ox = dot_bmp.width / 2
        @s["vs_dot"].oy = dot_bmp.height / 2
      end
      @s["vs_dot"].x = @cx + 54; @s["vs_dot"].y = @cy + 36
      @s["vs_dot"].visible = false; @s["vs_dot"].z = 22

      # --- 8. Pixel star-flares (reveal sparkles + clash bursts + mid-hold front spark)
      flare_bmp = load_ebdx_vs("iris_flare")
      @s["clash_orb"] = Sprite.new(@over)
      @s["clash_orb"].bitmap = flare_bmp if flare_bmp
      if flare_bmp
        @s["clash_orb"].ox = flare_bmp.width / 2
        @s["clash_orb"].oy = flare_bmp.height / 2
      end
      @s["clash_orb"].x = @cx; @s["clash_orb"].y = @cy
      @s["clash_orb"].blend_type = 1
      @s["clash_orb"].visible = false; @s["clash_orb"].z = 26

      FLARE_COORDS.each do |fx, fy|
        fl = Sprite.new(@over)
        fl.bitmap = flare_bmp if flare_bmp
        if flare_bmp
          fl.ox = flare_bmp.width / 2
          fl.oy = flare_bmp.height / 2
        end
        fl.x = fx; fl.y = fy
        fl.blend_type = 1
        fl.visible = false; fl.z = 27
        @flares << fl
      end

      # --- 9. Sleek FLUSH translucent cyan corner banners (sliding in from edges on reveal!)
      pl_name  = ($player && $player.name && !$player.name.empty?) ? $player.name : "Player"
      foe_name = (@trainer && @trainer.name && !$trainer.name.empty?) ? @trainer.name : "Harlan"

      @s["ban_pl"] = Sprite.new(@over)
      @s["ban_pl"].bitmap = build_corner_banner(pl_name, true)
      @s["ban_pl"].x = -230; @s["ban_pl"].y = 0
      @s["ban_pl"].visible = false; @s["ban_pl"].z = 24

      @s["ban_foe"] = Sprite.new(@over)
      @s["ban_foe"].bitmap = build_corner_banner(foe_name, false)
      @s["ban_foe"].x = @w; @s["ban_foe"].y = @h - 42
      @s["ban_foe"].visible = false; @s["ban_foe"].z = 24

      # --- 10. Center-expanding white energy sphere exit (3.88-4.22s, DS 58_#4)
      @s["exit_sphere"] = Sprite.new(@over)
      @s["exit_sphere"].bitmap = build_white_sphere(200)
      @s["exit_sphere"].ox = 100; @s["exit_sphere"].oy = 100
      @s["exit_sphere"].x = @cx; @s["exit_sphere"].y = @cy
      @s["exit_sphere"].zoom_x = @s["exit_sphere"].zoom_y = 0.0
      @s["exit_sphere"].visible = false; @s["exit_sphere"].z = 30

      # --- 11. Pure #FFFFFF flash & #000000 blackout exit
      @s["flash"] = Sprite.new(@over)
      @s["flash"].bitmap = make_bmp(@w, @h)
      @s["flash"].bitmap.fill_rect(0, 0, @w, @h, Color.new(255, 255, 255))
      @s["flash"].opacity = 0; @s["flash"].z = 32

      @s["black_out"] = Sprite.new(@over)
      @s["black_out"].bitmap = make_bmp(@w, @h)
      @s["black_out"].bitmap.fill_rect(0, 0, @w, @h, Color.new(0, 0, 0))
      @s["black_out"].opacity = 0; @s["black_out"].z = 35
    end

    def make_bmp(w, h)
      b = Bitmap.new(w, h)
      @owned_bmps << b
      b
    end

    def load_ebdx_vs(name)
      path = "Graphics/EBDX/VS/#{name}"
      return nil unless pbResolveBitmap(path)
      b = Bitmap.new(path)
      @owned_bmps << b
      b
    rescue StandardError
      nil
    end

    def build_concave_star_wipe(sz)
      b = make_bmp(sz, sz)
      c = sz / 2.0
      r = sz * 0.48
      black = Color.new(0, 0, 0)
      (0...sz).step(2) do |y|
        dy = (y - c).abs / r
        next if dy >= 1.0
        xlim = ((1.0 - (dy ** 0.56)) ** (1.0 / 0.56)) * r
        x0 = (c - xlim).round.clamp(0, sz - 1)
        x1 = (c + xlim).round.clamp(0, sz - 1)
        b.fill_rect(x0, y, x1 - x0 + 1, 2, black) if x1 >= x0
      end
      b
    end

    def build_crimson_spotlight(w, h)
      # Real DS s102_#4: deep near-black behind Player's center, ruby-red vertical edge curtains!
      b = make_bmp(w, h)
      (0...h).step(2) do |y|
        vy = y.to_f / h
        ky = vy < 0.25 ? (1.0 - vy * 0.40) : ((1.0 - (vy - 0.25) / 0.75).clamp(0.0, 1.0) ** 1.35 * 0.90)
        (0...w).step(4) do |x|
          vx = x.to_f / w
          # Edge curtain glow: bright along left edge (0..0.22) and right seam edge (0.76..1.0), near-black center!
          edge = ((vx - 0.48).abs / 0.52).clamp(0.0, 1.0) ** 2.2
          k = ky * (0.04 + 0.96 * edge)
          r  = (224 * k).round.clamp(0, 255)
          g  = (24 * (k ** 1.7)).round.clamp(0, 255)
          bl = (32 * (k ** 1.7)).round.clamp(0, 255)
          b.fill_rect(x, y, 4, 2, Color.new(r, g, bl))
        end
      end
      b
    end

    def build_cobalt_spotlight(w, h)
      # Real DS s102_#5: near-black behind Harlan, subtle bottom-edge cobalt theater glow!
      b = make_bmp(w, h)
      (0...h).step(2) do |y|
        vy = y.to_f / h
        ky = (vy ** 1.75)
        (0...w).step(4) do |x|
          vx = x.to_f / w
          edge = ((vx - 0.50).abs / 0.50).clamp(0.0, 1.0) ** 1.9
          k = ky * (0.08 + 0.92 * edge)
          r  = (14 * k).round.clamp(0, 255)
          g  = (48 * k).round.clamp(0, 255)
          bl = (176 * k).round.clamp(0, 255)
          b.fill_rect(x, y, 4, 2, Color.new(r, g, bl))
        end
      end
      b
    end

    def build_fallback_space(w, h)
      b = make_bmp(w, h)
      b.fill_rect(0, 0, w, h, Color.new(2, 2, 8))
      rng = Random.new(202605)
      360.times do
        sx = rng.rand(w / 2) * 2
        sy = rng.rand(h / 2) * 2
        b.fill_rect(sx, sy, 2, 2, Color.new(210, 232, 255))
      end
      b
    end

    def build_angled_sliver(w, h)
      b = make_bmp(w, h)
      (0...h).step(2) do |y|
        u = y.to_f / h
        cx = w / 2.0 + (u - 0.5) * 14.0
        half = (4.0 * Math.sin(u * Math::PI)).clamp(1.0, 5.0)
        b.fill_rect((cx - half - 2).round, y, (half * 2 + 4).round, 2, Color.new(90, 214, 255, 195))
        b.fill_rect((cx - half).round, y, (half * 2).round, 2, Color.new(255, 255, 255, 255))
      end
      b
    end

    def build_white_sphere(sz)
      # Radiant 5-step Bayer-dithered white-cyan supernova sphere (DS 58_#4 — NOT a flat 2-color disc!)
      b = make_bmp(sz, sz)
      c = sz / 2.0
      max_r = sz * 0.49
      (0...sz).step(2) do |y|
        dy = y - c
        (0...sz).step(2) do |x|
          u = Math.hypot(x - c, dy) / max_r
          bayer = (((x / 2) & 1) * 2 + ((y / 2) & 1) * 3) % 4
          ud = u + (bayer - 1.5) * 0.045
          if ud < 0.42
            b.fill_rect(x, y, 2, 2, Color.new(255, 255, 255, 255))
          elsif ud < 0.62
            b.fill_rect(x, y, 2, 2, Color.new(236, 252, 255, 235))
          elsif ud < 0.78
            b.fill_rect(x, y, 2, 2, Color.new(152, 236, 255, 185))
          elsif ud < 0.92
            b.fill_rect(x, y, 2, 2, Color.new(64, 178, 255, 115))
          elsif ud < 1.02
            b.fill_rect(x, y, 2, 2, Color.new(28, 108, 240, 55))
          end
        end
      end
      b
    end

    def build_corner_banner(name, is_top_left)
      bw = 224
      bh = 42
      b = make_bmp(bw, bh)
      # Translucent slanted cyan-to-cobalt ribbon fading cleanly toward the inner slant!
      (0...bh).step(2) do |y|
        u = y.to_f / bh
        x_end   = is_top_left ? (bw - 6 - (u * 26).round) : bw
        x_start = is_top_left ? 0 : (30 - (u * 26).round)
        span = [1, x_end - x_start].max
        (x_start...x_end).step(4) do |x|
          hx = is_top_left ? ((x - x_start).to_f / span) : ((x_end - x).to_f / span)
          # Outer edge vivid sky-cyan -> inner slant deeper translucent cobalt
          r  = (42 * (1.0 - hx * 0.65)).round.clamp(0, 255)
          g  = (186 * (1.0 - hx * 0.48)).round.clamp(0, 255)
          bl = (255 - 18 * hx).round.clamp(0, 255)
          al = (228 - 44 * hx).round.clamp(120, 240)
          w_seg = [4, x_end - x].min
          b.fill_rect(x, y, w_seg, 2, Color.new(r, g, bl, al))
        end
        edge_x = is_top_left ? (x_end - 2) : x_start
        b.fill_rect(edge_x, y, 2, 2, Color.new(220, 248, 255, 225))
      end
      pbSetSystemFont(b) if respond_to?(:pbSetSystemFont)
      b.font.size = 28
      b.font.bold = true
      # Real DS alignment: Player inner-right near the / slant; Harlan inner-left near the / slant!
      tx = is_top_left ? 14 : 38
      ty = 5
      align = is_top_left ? 2 : 0
      b.font.color = Color.new(8, 24, 72, 230)
      b.draw_text(tx + 2, ty + 2, bw - 56, 34, name, align)
      b.font.color = Color.new(255, 255, 255, 255)
      b.draw_text(tx, ty, bw - 56, 34, name, align)
      b
    end

    def play
      t0 = System.uptime
      sfx_fired = {}
      begin
        loop do
          t = System.uptime - t0
          update(t, sfx_fired)
          Graphics.update
          break if t >= PrismfallFestivalVS::TOTAL_SECONDS
        end
        @s["black_out"].opacity = 255
        Graphics.update
        if defined?(PrismfallVS) && PrismfallVS.respond_to?(:hold_pose=)
          PrismfallVS.hold_pose = true
        end
      ensure
        dispose
      end
    end

    def update(t, sfx_fired)
      e = PrismfallVS
      revealed = (t >= 2.02)

      # --- Audio cues synced to pokebw2 SOUND_KEYS_06 beats
      if t >= 0.01 && !sfx_fired[:enc]
        sfx_fired[:enc] = true
        pbSEPlay("Battle ball shake", 70, 125) rescue nil
      end
      if t >= 0.50 && !sfx_fired[:slide]
        sfx_fired[:slide] = true
        pbSEPlay("Battle throw", 85, 110) rescue nil
      end
      if t >= 1.20 && !sfx_fired[:clash1]
        sfx_fired[:clash1] = true
        pbSEPlay("Battle damage super", 92, 125) rescue nil
      end
      if t >= 1.50 && !sfx_fired[:clash2]
        sfx_fired[:clash2] = true
        pbSEPlay("Battle damage normal", 88, 130) rescue nil
      end
      if t >= 1.94 && !sfx_fired[:slam]
        sfx_fired[:slam] = true
        pbSEPlay("Battle damage super", 100, 96) rescue nil
      end
      if t >= 3.88 && !sfx_fired[:exit]
        sfx_fired[:exit] = true
        pbSEPlay("Battle recall", 92, 120) rescue nil
      end

      # --- 0.00 - 0.12s: Snappy 2-frame white encounter flash (DS 56_#13)
      enc_flash = (t >= 0.02 && t <= 0.11) ? (255 * Math.sin(e.prog(t, 0.02, 0.11) * Math::PI)).round : 0

      # --- 0.12 - 0.50s: Concave 4-point star wipe -> #000000
      if t < 0.50
        u = e.prog(t, 0.12, 0.50)
        @s["dim"].opacity = (145 * u).round
        @s["iris_wipe"].zoom_x = @s["iris_wipe"].zoom_y = (u ** 1.45) * 4.4
        @s["flash"].opacity = enc_flash
        return
      end

      @s["world"].visible = false
      @s["dim"].visible = false
      @s["iris_wipe"].visible = false
      @s["black_bg"].visible = true

      # --- Impact camera shake right after final slam (1.94 - 2.18s)
      shake_x = 0
      shake_y = 0
      if t >= 1.94 && t < 2.18
        sh = (1.0 - e.prog(t, 1.94, 2.18)) * 6.0
        shake_x = ((Math.sin(t * 95.0) * sh).round / 2) * 2
        shake_y = ((Math.cos(t * 112.0) * sh * 0.7).round / 2) * 2
      end
      @left_vp.ox  = shake_x; @left_vp.oy  = shake_y
      @right_vp.ox = shake_x; @right_vp.oy = shake_y
      @over.ox     = shake_x; @over.oy     = shake_y

      # --- 0.50 - 2.02s: Opposing vertical slide-ins on crimson/cobalt spotlights
      if !revealed
        lu = e.ease_out(e.prog(t, 0.50, 0.86))
        ru = e.ease_out(e.prog(t, 0.58, 0.94))

        @s["crimson_bg"].visible = true
        @s["crimson_bg"].opacity = (255 * lu).round
        @s["cobalt_bg"].visible = ru > 0
        @s["cobalt_bg"].opacity = (255 * ru).round
        @space_plane.visible = false

        @s["player"].visible = true
        @s["player"].y = (-@h + (@h * 2) * lu).round  # slides DOWN from top (-384 -> 384 bottom anchor)

        @s["foe"].visible = ru > 0
        @s["foe"].y = (@h * 2 - @h * ru).round         # slides UP from bottom (768 -> 384 bottom anchor)
        @s["foe"].tone = Tone.new(-125, -130, -96, 20)
      else
        # --- 2.02 - 4.22s: Continuously streaming diagonal Milky Way pixel starfield!
        @s["crimson_bg"].visible = false
        @s["cobalt_bg"].visible = false
        @space_plane.visible = true
        dt_hold = t - 2.02
        # Diagonal down-left cosmic drift (native -12px/s X, +20px/s Y -> 2x = -24, +40)
        @space_plane.ox = ((dt_hold * 24.0).to_i / 2) * 2
        @space_plane.oy = ((-dt_hold * 40.0).to_i / 2) * 2

        @s["player"].visible = true
        @s["player"].y = @h
        @s["foe"].visible = true
        @s["foe"].y = @h
        @s["foe"].tone = Tone.new(0, 0, 0, 0)
      end

      # --- 1.64 - 1.96s: Slightly angled bright white seam slivers
      if t >= 1.64 && t < 1.98
        su = e.ease_in(e.prog(t, 1.64, 1.94))
        @s["sliver_top"].visible = true
        @s["sliver_bot"].visible = true
        @s["sliver_top"].y = (-220 + 218 * su).round
        @s["sliver_bot"].y = (@h + 220 - 218 * su).round
        @s["sliver_top"].opacity = @s["sliver_bot"].opacity = (240 * (0.4 + 0.6 * su)).round
      else
        @s["sliver_top"].visible = false
        @s["sliver_bot"].visible = false
      end

      # --- 0.96 - 4.22s: Kinetic curved-orbit B2W2 V & S choreography + ALIVE hold!
      if t >= 0.96 && t < 4.22
        vx = @cx - 24; vy = @cy + 6
        sx = @cx + 24; sy = @cy + 8
        sc = 1.0
        use_white = false

        if t < 1.20
          # Stage 1: Giant pure-white V plunges & S rockets inward
          u = e.ease_in(e.prog(t, 0.96, 1.20))
          sc = 2.25 - 1.25 * u
          vx = (182 + 54 * u).round; vy = (42 + 150 * u).round
          sx = (330 - 54 * u).round; sy = (342 - 150 * u).round
          use_white = true
        elsif t < 1.56
          # Stage 2: Elastic rebound into smooth CURVED ORBITAL ARC -> Clash #2!
          u = e.prog(t, 1.20, 1.56)
          ang = u * Math::PI
          rad_x = Math.sin(ang) * 72.0
          rad_y = Math.sin(ang) * 46.0
          vx = (@cx - 18 - rad_x).round
          vy = (@cy + rad_y * Math.cos(u * 0.85)).round
          sx = (@cx + 18 + rad_x).round
          sy = (@cy - rad_y * Math.cos(u * 0.85)).round
        elsif t < 1.80
          # Stage 3: Taut horizontal cock-back + high-frequency +/-2px DS tremble!
          u = e.ease_out(e.prog(t, 1.56, 1.68))
          vib = t >= 1.66 ? ((Math.sin(t * 140.0) >= 0 ? 2 : -2)) : 0
          vx = (@cx - 20 - 66 * u + vib).round; vy = @cy + 4
          sx = (@cx + 20 + 66 * u - vib).round; sy = @cy + 4
        elsif t < 1.94
          # Stage 4: Hard horizontal SLAM into dead center!
          u = e.ease_in(e.prog(t, 1.80, 1.94))
          sc = 1.0 + 0.22 * u
          vx = (@cx - 86 + 62 * u).round; vy = @cy + 4
          sx = (@cx + 86 - 62 * u).round; sy = @cy + 6
        else
          # Settled with slam overshoot recoil (1.94-2.16) + mid-hold energy pulse (2.62-2.94s)!
          recoil = t < 2.16 ? (0.22 * (1.0 - e.ease_out(e.prog(t, 1.94, 2.16)))) : 0.0
          mid_pulse = (t >= 2.62 && t <= 2.94) ? (0.16 * Math.sin(e.prog(t, 2.62, 2.94) * Math::PI)) : 0.0
          sc = 1.04 + recoil + mid_pulse
          vx = @cx - 24; vy = @cy + 6
          sx = @cx + 24; sy = @cy + 8
        end

        @s["vs_v"].bitmap = use_white ? (@v_wht || @v_col) : @v_col
        @s["vs_s"].bitmap = use_white ? (@s_wht || @s_col) : @s_col
        @s["vs_v"].visible = @s["vs_s"].visible = true
        @s["vs_v"].x = vx; @s["vs_v"].y = vy
        @s["vs_s"].x = sx; @s["vs_s"].y = sy
        @s["vs_v"].zoom_x = @s["vs_v"].zoom_y = sc
        @s["vs_s"].zoom_x = @s["vs_s"].zoom_y = sc
        @s["vs_dot"].visible = revealed
        @s["vs_dot"].zoom_x = @s["vs_dot"].zoom_y = sc if revealed
      else
        @s["vs_v"].visible = @s["vs_s"].visible = @s["vs_dot"].visible = false
      end

      # --- Clash orbs (1.18-1.32, 1.48-1.60) + mid-hold FRONT center spark (3.24-3.52s, DS s113_#7)!
      orb_a = 0.0
      orb_z = 1.0
      if t >= 1.18 && t <= 1.32
        orb_a = Math.sin(e.prog(t, 1.18, 1.32) * Math::PI)
        orb_z = 0.9 + 0.9 * orb_a
      elsif t >= 1.48 && t <= 1.60
        orb_a = Math.sin(e.prog(t, 1.48, 1.60) * Math::PI) * 0.85
        orb_z = 0.7 + 0.7 * orb_a
      elsif t >= 3.24 && t <= 3.52
        orb_a = Math.sin(e.prog(t, 3.24, 3.52) * Math::PI)
        orb_z = 0.8 + 1.1 * orb_a
      end
      @s["clash_orb"].visible = orb_a > 0.02
      if @s["clash_orb"].visible
        @s["clash_orb"].opacity = (255 * orb_a).round.clamp(0, 255)
        @s["clash_orb"].zoom_x = @s["clash_orb"].zoom_y = orb_z
      end

      # --- Post-reveal VFX (2.02 - 4.22s)
      if revealed && t < 4.22
        # Jagged crackling 6-frame DS pixel lightning (~14fps = 0.070s/frame)
        @s["bolt"].visible = true
        @s["bolt"].bitmap = @bolts[((t - 2.02) / 0.070).to_i % 6]
        @s["bolt"].opacity = 255

        # Ragged billowing pixel plasma shockwave (1.96 - 2.44s ONLY — leaves faces readable!)
        if t >= 1.96 && t <= 2.44
          su = e.prog(t, 1.96, 2.44)
          @s["shockwave"].visible = true
          z = su < 0.35 ? (0.85 + 0.65 * e.ease_out(su / 0.35)) : (1.50 - 0.55 * e.ease_in((su - 0.35) / 0.65))
          a = su < 0.30 ? 250 : (250 * ((1.0 - (su - 0.30) / 0.70) ** 1.4)).round.clamp(0, 255)
          @s["shockwave"].zoom_x = @s["shockwave"].zoom_y = z
          @s["shockwave"].opacity = a
        else
          @s["shockwave"].visible = false
        end

        # Mid-hold compact solid white-cyan plasma cloud pulse hugging behind VS. (2.62 - 2.96s, DS s113_#5)
        if t >= 2.62 && t <= 2.96
          ru = e.prog(t, 2.62, 2.96)
          s = Math.sin(ru * Math::PI)
          @s["ring"].visible = true
          @s["ring"].zoom_x = @s["ring"].zoom_y = 0.72 + 0.42 * s
          @s["ring"].opacity = (245 * s).round.clamp(0, 255)
        else
          @s["ring"].visible = false
        end

        # 4 crisp pixel star-flares sparkling on reveal (2.04 - 2.46s)
        if t >= 2.04 && t <= 2.46
          fu = e.prog(t, 2.04, 2.46)
          s = Math.sin(fu * Math::PI)
          @flares.each_with_index do |fl, idx|
            fl.visible = true
            fl.opacity = (245 * s).round.clamp(0, 255)
            fl.zoom_x = fl.zoom_y = (idx.even? ? 0.65 : 0.50) + 0.45 * s
          end
        else
          @flares.each { |fl| fl.visible = false }
        end

        # Sleek flush translucent corner banners sliding briskly in from outer edges!
        bu = e.ease_out(e.prog(t, 2.02, 2.24))
        @s["ban_pl"].visible = true
        @s["ban_pl"].x = (-224 + 224 * bu).round
        @s["ban_foe"].visible = true
        @s["ban_foe"].x = (@w - 224 * bu).round
      else
        @s["bolt"].visible = false
        @s["shockwave"].visible = false
        @s["ring"].visible = false
        @s["ban_pl"].visible = false
        @s["ban_foe"].visible = false
        @flares.each { |fl| fl.visible = false }
      end

      # --- Exact 1-frame snap to #FFFFFF on reveal (1.94..2.16s, FIELD_3D_CUTIN_FADE_KEYS_06!)
      wf = 0.0
      if t >= 1.94 && t < 2.02
        wf = 1.0
      elsif t >= 2.02 && t <= 2.16
        wf = 1.0 - e.prog(t, 2.02, 2.16)
      end

      # --- 3.88 - 4.22s: Radiant white-cyan supernova sphere exit from VS. + rising soft white veil (DS 58_#4!)
      if t >= 3.88 && t < 4.22
        eu = e.ease_in(e.prog(t, 3.88, 4.16))
        @s["exit_sphere"].visible = true
        @s["exit_sphere"].zoom_x = @s["exit_sphere"].zoom_y = eu * 4.4
        wf = [wf, eu * 0.48, e.prog(t, 4.06, 4.18)].max
      else
        @s["exit_sphere"].visible = false
      end
      @s["flash"].opacity = (255 * wf).round.clamp(0, 255)

      # --- 4.22 - 4.78s: Crisp 0.56s solid #000000 blackout into EBDX battle!
      if t >= 4.22
        @s["black_out"].opacity = (255 * e.prog(t, 4.22, 4.28)).round.clamp(0, 255)
      end
    end

    def dispose
      return if @disposed
      @disposed = true
      w = @s["world"]
      w.bitmap.dispose if w && !w.disposed? && w.bitmap && !w.bitmap.disposed?
      @space_plane.dispose if @space_plane && !@space_plane.disposed?
      @s.each_value { |sp| sp.dispose if sp && !sp.disposed? }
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
