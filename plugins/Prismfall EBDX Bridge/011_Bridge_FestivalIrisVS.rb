#===============================================================================
# Prismfall EBDX Bridge - 011 B2W2 Champion Iris 1:1 Pre-Battle Cut-In (Harlan)
#-------------------------------------------------------------------------------
# Exact 1:1 recreation of Pokemon Black 2 / White 2 Champion Iris's pre-battle
# VS intro animation (measured frame-by-frame off original DS top-screen footage),
# applied to Champion Harlan first (per Reuben, 2026-12-20):
#
#   0.00 - 0.30s  Overworld dims/darkens
#   0.30 - 0.45s  Center-outward dark iris blackout wipe -> solid black
#   0.50 - 0.58s  Left half fades in: Player (thighs-up, facing right) backed by
#                 a vertical crimson-red light column along the center-left seam
#   0.60 - 0.78s  Right half fades in: deep cobalt-blue vertical glow on the right
#                 edge + Champion Harlan as a deep dark shadowed silhouette
#   1.25 - 2.04s  Blue-gradient block "V" (left) and "S" (right) with white/black
#                 outlines fly inward to collide dead-center; thin white vertical
#                 light slivers flash top & bottom along the center seam
#   2.04 - 2.25s  Full-screen pure white flash on collision
#   2.25 - 5.05s  FULL CHAMPION VS SCREEN:
#                   * Pure black outer-space starfield with white pinpoint stars
#                     and twinkling 4-point sparkles across both halves
#                   * Jagged white-and-cyan vertical lightning bolt crackling
#                     continuously down the exact center (x = 256)
#                   * Bright white starburst behind the dead-center "VS." emblem
#                     (blue gradient, white outline, black border, with period)
#                   * Left half: Player (full color, facing right) + top-left
#                     slanted cyan-to-blue banner with player's name in white
#                   * Right half: Champion Harlan (full color, facing left) +
#                     bottom-right slanted cyan-to-blue banner ("Harlan")
#   5.05 - 5.32s  Sudden full-screen white flash
#   5.32 - 6.15s  Solid black -> EBDX battle field fades in with silhouette-to-
#                 color reveal & 16-frame pose during "You are challenged by
#                 Champion Harlan!"
#===============================================================================
module PrismfallFestivalVS
  ENABLED       = true
  ALWAYS_TYPES  = [:CHAMPION_HARLAN]   # 1:1 Champion Iris test on Harlan first
  TOTAL_SECONDS = 6.10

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
    def initialize(viewport, trainer)
      @vp = viewport
      @trainer = trainer
      @s = {}
      @stars = []
      @bolts = []
      @owned_bmps = []
      @disposed = false
      @w = Graphics.width
      @h = Graphics.height
      @cx = @w / 2
      @cy = @h / 2
      base_z = @vp.z

      # --- 0. Overworld snap + center-outward dark iris blackout wipe
      @s["world"] = Sprite.new(@vp)
      @s["world"].snap_screen
      @s["world"].z = 1

      @s["dim"] = Sprite.new(@vp)
      @s["dim"].bitmap = make_bmp(@w, @h)
      @s["dim"].bitmap.fill_rect(0, 0, @w, @h, Color.new(0, 0, 0))
      @s["dim"].opacity = 0; @s["dim"].z = 2

      @s["iris_wipe"] = Sprite.new(@vp)
      @s["iris_wipe"].bitmap = build_iris_disc(220)
      @s["iris_wipe"].ox = 110; @s["iris_wipe"].oy = 110
      @s["iris_wipe"].x = @cx; @s["iris_wipe"].y = @cy
      @s["iris_wipe"].zoom_x = @s["iris_wipe"].zoom_y = 0.0
      @s["iris_wipe"].z = 3

      # --- 1. Pure black space backdrop (0.45s+)
      @s["black_bg"] = Sprite.new(@vp)
      @s["black_bg"].bitmap = make_bmp(@w, @h)
      @s["black_bg"].bitmap.fill_rect(0, 0, @w, @h, Color.new(0, 0, 0))
      @s["black_bg"].visible = false; @s["black_bg"].z = 4

      # Pre-reveal vertical red glow (left half, center-left seam) & deep blue glow (right edge)
      @s["red_glow"] = Sprite.new(@vp)
      @s["red_glow"].bitmap = build_vertical_glow(@cx, @h, Color.new(210, 28, 42), :right)
      @s["red_glow"].x = 0; @s["red_glow"].y = 0
      @s["red_glow"].opacity = 0; @s["red_glow"].visible = false; @s["red_glow"].z = 5

      @s["blue_glow"] = Sprite.new(@vp)
      @s["blue_glow"].bitmap = build_vertical_glow(@cx, @h, Color.new(24, 72, 224), :right)
      @s["blue_glow"].x = @cx; @s["blue_glow"].y = 0
      @s["blue_glow"].opacity = 0; @s["blue_glow"].visible = false; @s["blue_glow"].z = 5

      # --- 2. Post-flash pure black space starfield + twinkling 4-point sparkles
      @s["starfield"] = Sprite.new(@vp)
      @s["starfield"].bitmap = build_starfield(@w, @h)
      @s["starfield"].visible = false; @s["starfield"].z = 6

      spark_bmp = build_four_point_sparkle(14)
      26.times do |i|
        sp = Sprite.new(@vp)
        sp.bitmap = spark_bmp; sp.ox = 7; sp.oy = 7
        sp.x = (i * 89 + 23) % @w
        sp.y = (i * 61 + 17) % @h
        sp.blend_type = 1; sp.visible = false; sp.z = 7
        @stars.push([sp, (i * 0.19) % 1.0, 0.75 + (i % 4) * 0.25])
      end

      # --- 3. Left & Right clipped half-screen viewports (EXACT 50/50 vertical split)
      @left_vp  = Viewport.new(0, 0, @cx, @h);   @left_vp.z  = base_z + 1
      @right_vp = Viewport.new(@cx, 0, @cx, @h); @right_vp.z = base_z + 1

      # Left: Player thighs-up facing right
      pl_bmp, pl_rect = load_trainer_frame(PrismfallVS.player_id, 0)
      @s["player"] = Sprite.new(@left_vp)
      @s["player"].bitmap = pl_bmp
      @s["player"].src_rect = pl_rect
      @s["player"].ox = pl_rect.width / 2; @s["player"].oy = pl_rect.height / 2
      @s["player"].x = 128; @s["player"].y = 224
      @s["player"].zoom_x = @s["player"].zoom_y = (pl_rect.height <= 160) ? 2.55 : 1.5
      @s["player"].mirror = true     # face RIGHT toward opponent
      @s["player"].opacity = 0; @s["player"].visible = false; @s["player"].z = 10

      # Right: Champion Harlan knees-up facing left (starts as dark shadowed silhouette!)
      foe_bmp, foe_rect = load_trainer_frame(@trainer.trainer_type.to_s, 8)
      @s["foe"] = Sprite.new(@right_vp)
      @s["foe"].bitmap = foe_bmp
      @s["foe"].src_rect = foe_rect
      @s["foe"].ox = foe_rect.width / 2; @s["foe"].oy = foe_rect.height / 2
      @s["foe"].x = 128; @s["foe"].y = 216
      @s["foe"].zoom_x = @s["foe"].zoom_y = (foe_rect.height <= 160) ? 2.60 : 1.5
      @s["foe"].tone = Tone.new(-225, -225, -220, 220)   # dark silhouette before 2.25s flash!
      @s["foe"].opacity = 0; @s["foe"].visible = false; @s["foe"].z = 10

      # --- 4. Overlay viewport: center slivers, crackling vertical lightning, starburst, V/S/VS., banners, flash
      @over = Viewport.new(0, 0, @w, @h)
      @over.z = base_z + 2

      # Thin vertical light slivers flashing top & bottom of center seam (1.50s - 2.04s)
      @s["sliver"] = Sprite.new(@over)
      @s["sliver"].bitmap = build_center_sliver(@h)
      @s["sliver"].x = @cx - 4; @s["sliver"].y = 0
      @s["sliver"].blend_type = 1; @s["sliver"].visible = false; @s["sliver"].z = 12

      # 3 frames of jagged white-and-cyan vertical center lightning bolt
      3.times do |i|
        @bolts.push(build_vertical_lightning(44, @h, i))
      end
      @s["bolt"] = Sprite.new(@over)
      @s["bolt"].bitmap = @bolts[0]
      @s["bolt"].ox = 22; @s["bolt"].x = @cx; @s["bolt"].y = 0
      @s["bolt"].blend_type = 1; @s["bolt"].visible = false; @s["bolt"].z = 15

      # Bright white starburst behind center "VS."
      @s["starburst"] = Sprite.new(@over)
      @s["starburst"].bitmap = build_center_starburst(164)
      @s["starburst"].ox = 82; @s["starburst"].oy = 82
      @s["starburst"].x = @cx; @s["starburst"].y = @cy
      @s["starburst"].blend_type = 1; @s["starburst"].visible = false; @s["starburst"].z = 16

      # Blue-gradient "V" and "S." letters (white inner outline + black outer border)
      @s["V"] = Sprite.new(@over)
      @s["V"].bitmap = build_vs_letter("V")
      @s["V"].ox = 36; @s["V"].oy = 40
      @s["V"].x = -60; @s["V"].y = @cy; @s["V"].visible = false; @s["V"].z = 22

      @s["S"] = Sprite.new(@over)
      @s["S"].bitmap = build_vs_letter("S.")
      @s["S"].ox = 36; @s["S"].oy = 40
      @s["S"].x = @w + 60; @s["S"].y = @cy; @s["S"].visible = false; @s["S"].z = 22

      # Slanted cyan-to-blue corner name banners (Top-left = Player, Bottom-right = Harlan)
      pl_name = ($player && $player.name && !$player.name.empty?) ? $player.name : "Player"
      @s["ban_pl"] = Sprite.new(@over)
      @s["ban_pl"].bitmap = build_corner_banner(pl_name, :top_left)
      @s["ban_pl"].x = 0; @s["ban_pl"].y = 14; @s["ban_pl"].visible = false; @s["ban_pl"].z = 20

      @s["ban_foe"] = Sprite.new(@over)
      @s["ban_foe"].bitmap = build_corner_banner(@trainer.name.to_s, :bottom_right)
      @s["ban_foe"].x = @w - 196; @s["ban_foe"].y = @h - 62; @s["ban_foe"].visible = false; @s["ban_foe"].z = 20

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
      # Fallback to VS bust or portrait
      binfo = PrismfallVS.bust(key)
      bmp = RPG::Cache.load_bitmap("", binfo ? binfo[0] : "Graphics/EBDX/VS/HARLAN")
      return [bmp, bmp.rect.clone]
    end

    def build_iris_disc(d)
      b = make_bmp(d, d); r = d / 2.0
      (0...d).each do |y|
        dy = y - r + 0.5
        next if dy.abs >= r
        hw = Math.sqrt(r * r - dy * dy)
        b.fill_rect((r - hw).floor, y, (hw * 2).ceil, 1, Color.new(0, 0, 0, 255))
      end
      return b
    end

    def build_vertical_glow(w, h, col, side)
      b = make_bmp(w, h)
      (0...w).step(2) do |x|
        f = (side == :right) ? (x.to_f / w) : (1.0 - x.to_f / w)
        a = (205 * (f ** 2.4)).round.clamp(0, 215)
        b.fill_rect(x, 0, 2, h, Color.new(col.red, col.green, col.blue, a))
      end
      return b
    end

    def build_starfield(w, h)
      b = make_bmp(w, h)
      b.fill_rect(0, 0, w, h, Color.new(0, 0, 0, 255))
      110.times do |i|
        sx = (i * 101 + 13) % w
        sy = (i * 67 + 29) % h
        sz = (i % 5 == 0) ? 2 : 1
        a = 120 + (i * 43) % 135
        b.fill_rect(sx, sy, sz, sz, Color.new(255, 255, 255, a))
      end
      return b
    end

    def build_four_point_sparkle(d)
      b = make_bmp(d, d); c = d / 2
      (0...c).each do |i|
        a = (255 * (1.0 - i.to_f / c)).round
        b.fill_rect(c - i, c, i * 2 + 1, 1, Color.new(255, 255, 255, a))
        b.fill_rect(c, c - i, 1, i * 2 + 1, Color.new(255, 255, 255, a))
      end
      b.fill_rect(c - 1, c - 1, 3, 3, Color.new(255, 255, 255, 255))
      return b
    end

    def build_center_sliver(h)
      b = make_bmp(8, h)
      (0...96).each do |y|
        a = (220 * (1.0 - y / 96.0)).round
        b.fill_rect(3, y, 2, 1, Color.new(220, 248, 255, a))
        b.fill_rect(3, h - 1 - y, 2, 1, Color.new(220, 248, 255, a))
      end
      return b
    end

    def build_vertical_lightning(w, h, seed)
      b = make_bmp(w, h)
      cx = w / 2.0
      x = cx
      (0...h).step(4) do |y|
        jitter = Math.sin(y * 0.14 + seed * 2.1) * 9.0 + Math.cos(y * 0.37 + seed * 4.3) * 5.0
        nx = (cx + jitter).clamp(6, w - 7)
        x0 = [x, nx].min.round; bw = [(nx - x).abs.round, 2].max
        b.fill_rect(x0 - 4, y, bw + 8, 4, Color.new(60, 200, 255, 110))
        b.fill_rect(x0 - 2, y, bw + 4, 4, Color.new(170, 245, 255, 210))
        b.fill_rect(x0, y, bw, 4, Color.new(255, 255, 255, 255))
        x = nx
      end
      return b
    end

    def build_center_starburst(d)
      b = make_bmp(d, d); c = d / 2.0
      16.times do |i|
        ang = i * (2 * Math::PI / 16.0)
        len = (i.even?) ? (d * 0.48) : (d * 0.30)
        (2...len.round).step(2) do |rad|
          px = (c + Math.cos(ang) * rad).round
          py = (c + Math.sin(ang) * rad).round
          a = ((1.0 - rad / len) * 235).round.clamp(10, 235)
          b.fill_rect(px - 2, py - 2, 5, 5, Color.new(180, 245, 255, (a * 0.6).round))
          b.fill_rect(px - 1, py - 1, 3, 3, Color.new(255, 255, 255, a))
        end
      end
      b.fill_rect(c.round - 14, c.round - 14, 28, 28, Color.new(255, 255, 255, 240))
      return b
    end

    def build_vs_letter(ch)
      b = make_bmp(72, 80)
      pbSetSystemFont(b) if defined?(pbSetSystemFont)
      b.font.size = 54; b.font.bold = true
      # Thick black outer outline
      [-4, -2, 0, 2, 4].each do |dx|
        [-4, -2, 0, 2, 4].each do |dy|
          next if dx == 0 && dy == 0
          b.font.color = Color.new(0, 0, 0, 255)
          b.draw_text(dx, 10 + dy, 72, 62, ch, 1)
        end
      end
      # Crisp white inner outline
      [[-2, 0], [2, 0], [0, -2], [0, 2]].each do |dx, dy|
        b.font.color = Color.new(255, 255, 255, 255)
        b.draw_text(dx, 10 + dy, 72, 62, ch, 1)
      end
      # B2W2 cobalt-cyan blue block fill
      b.font.color = Color.new(58, 168, 255, 255)
      b.draw_text(0, 10, 72, 62, ch, 1)
      return b
    end

    def build_corner_banner(name, corner)
      w = 196; h = 44
      b = make_bmp(w, h)
      pbSetSystemFont(b) if defined?(pbSetSystemFont)
      # Slanted cyan-to-blue trapezoid banner matching B2W2 Champion Iris corners
      (0...h).each do |y|
        f = y.to_f / h
        r = (28 * (1 - f) + 12 * f).round
        g = (196 * (1 - f) + 92 * f).round
        bl = (242 * (1 - f) + 210 * f).round
        if corner == :top_left
          bw = (w - y * 0.85).round
          b.fill_rect(0, y, bw, 1, Color.new(r, g, bl, 235))
          b.fill_rect(bw - 3, y, 3, 1, Color.new(255, 255, 255, 230))
        else
          sx = ((h - y) * 0.85).round
          b.fill_rect(sx, y, w - sx, 1, Color.new(r, g, bl, 235))
          b.fill_rect(sx, y, 3, 1, Color.new(255, 255, 255, 230))
        end
      end
      b.fill_rect(0, 0, w, 2, Color.new(255, 255, 255, 220))
      b.fill_rect(0, h - 2, w, 2, Color.new(10, 40, 110, 230))
      b.font.size = 24; b.font.bold = true
      align = (corner == :top_left) ? 0 : 2
      tx = (corner == :top_left) ? 16 : -16
      b.font.color = Color.new(8, 22, 56, 230)
      b.draw_text(tx + 2, 10, w, 28, name, align)
      b.font.color = Color.new(255, 255, 255, 255)
      b.draw_text(tx, 8, w, 28, name, align)
      return b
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

      # 0.00 - 0.45: Overworld dim -> center-outward dark iris wipe to solid black
      if t < 0.45
        @s["dim"].opacity = (120 * e.prog(t, 0.15, 0.34)).round
        wu = e.ease_in(e.prog(t, 0.28, 0.42))
        @s["iris_wipe"].zoom_x = @s["iris_wipe"].zoom_y = 3.2 * wu
      else
        @s["black_bg"].visible = true
      end

      # 0.50 - 2.15: Pre-reveal split (Left = lit Player + red seam glow; Right = dark silhouette Harlan + blue glow)
      if t >= 0.48 && t < 2.18
        lu = e.ease_out(e.prog(t, 0.48, 0.62))
        @s["red_glow"].visible = true; @s["red_glow"].opacity = (230 * lu).round
        @s["player"].visible = true;   @s["player"].opacity   = (255 * lu).round

        ru = e.ease_out(e.prog(t, 0.60, 0.80))
        @s["blue_glow"].visible = ru > 0; @s["blue_glow"].opacity = (225 * ru).round
        @s["foe"].visible = ru > 0;       @s["foe"].opacity       = (255 * ru).round
        @s["foe"].tone = Tone.new(-225, -225, -220, 220)   # shadowed silhouette!
      end

      # 1.25 - 2.04: "V" (left) and "S." (right) fly horizontally inward & collide at center
      if t >= 1.22 && t < 5.20
        vu = e.ease_out(e.prog(t, 1.22, 2.02))
        @s["V"].visible = true; @s["S"].visible = true
        @s["V"].x = (-54 + (@cx - 24 + 54) * vu).round
        @s["S"].x = (@w + 54 + (@cx + 28 - (@w + 54)) * vu).round
        @s["sliver"].visible = (t >= 1.48 && t < 2.08)
        @s["sliver"].opacity = (180 + 75 * Math.sin(t * 48.0)).round if @s["sliver"].visible
      end

      # 2.04 - 2.30: Full-screen white flash on V+S collision
      # 5.05 - 5.38: Sudden full-screen white flash exiting the VS screen
      w_alpha = 0
      w_alpha += e.pulse(t, 2.02, 2.14, 2.36, 255)
      w_alpha += e.pulse(t, 5.05, 5.18, 5.42, 255)
      @s["white"].opacity = w_alpha.round.clamp(0, 255)

      # 2.18 - 5.20: FULL 1:1 CHAMPION IRIS VS SCREEN
      if t >= 2.18 && t < 5.25
        @s["red_glow"].visible = false; @s["blue_glow"].visible = false
        @s["starfield"].visible = true
        @s["player"].visible = true; @s["player"].opacity = 255
        @s["foe"].visible = true; @s["foe"].opacity = 255
        @s["foe"].tone = Tone.new(0, 0, 0, 0)    # Revealed in full color!

        # Crackling vertical white-cyan lightning bolt down x = 256
        @s["bolt"].visible = true
        @s["bolt"].bitmap = @bolts[(t * 24).to_i % 3]
        @s["bolt"].opacity = (220 + 35 * Math.sin(t * 60)).round

        # Bright white starburst directly behind "VS."
        @s["starburst"].visible = true
        @s["starburst"].angle = t * 40.0
        @s["starburst"].zoom_x = @s["starburst"].zoom_y = 0.92 + 0.14 * Math.sin(t * 14.0)

        # Slanted cyan-blue corner name banners
        @s["ban_pl"].visible = true
        @s["ban_foe"].visible = true

        # Twinkling 4-point space sparkles
        @stars.each do |sp, ph, sz|
          tw = 0.5 + 0.5 * Math.sin((t * 4.5 + ph * 6.28))
          sp.visible = true
          sp.zoom_x = sp.zoom_y = sz * (0.4 + 0.8 * tw)
          sp.opacity = (255 * tw).round
        end
      end

      # 5.25 - 6.10: Solid black before battle arena fades in
      if t >= 5.22
        @s["black_out"].opacity = (255 * e.prog(t, 5.22, 5.38)).round
      end
    end

    def dispose
      return if @disposed
      @disposed = true
      w = @s["world"]
      w.bitmap.dispose if w && !w.disposed? && w.bitmap && !w.bitmap.disposed?
      @s.each_value { |sp| sp.dispose if sp && !sp.disposed? }
      @stars.each { |sp, *_| sp.dispose if sp && !sp.disposed? }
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
