#===============================================================================
# Prismfall EBDX Bridge - 011 Festival of Champions Cut-In (B2W2 Champion Iris Style)
#-------------------------------------------------------------------------------
# Requested by Reuben (2026-12-19): a bespoke B2W2 Champion Iris-style pre-battle
# cosmic prism cut-in animation that plays right before "You are challenged by ...!"
# for Festival of Champions fights (Map 491 Altar Stage, Festival bracket bouts,
# Champion Harlan, and Director Orin Vey).
#
# Distinct from 010_Bridge_VersusIntro.rb (Shauntal-style two-band split VS):
#   0.00 - 0.50s  Overworld snap + twin gold-white pulses -> midnight prism cosmos
#   0.35 - 4.20s  44 outward-rushing 3D twinkling diamond stars & 18-Plate motes
#   0.60 - 1.45s  Twin luminous diagonal starlight ribbons sweep across the sky
#   1.05 - 3.65s  THE CHAMPION CUT-IN BAND: wide gilded cosmic sash snaps open,
#                 scrolling holographic prism sheen + rotating emblem behind,
#                 enlarged ghost echo + full-color bust glide across the spotlight,
#                 Festival title & champion plate slide in, 2.25s eye-glint flare
#   3.65 - 4.45s  18-ray golden starburst blooms across the cosmos into luminous
#                 white -> snaps straight into EBDX silhouette zoom & 16-frame pose
#                 during "You are challenged by ...!"
#
# Zero external art blockers: reuses existing Graphics/EBDX/VS/<ID>.png busts
# (or Graphics/Portraits/<ID>.png fallback) and draws all cosmic/prism layers
# procedurally into owned Bitmaps disposed in ensure.
#===============================================================================
module PrismfallFestivalVS
  ENABLED       = true
  FESTIVAL_MAPS = [491, 495]        # Temple-Arena Altar Stage & Processional Plaza
  ALWAYS_TYPES  = [:CHAMPION_HARLAN, :DIRECTOR_ORIN, :CHAMPION_VALEN]
  TOTAL_SECONDS = 4.45
  BAND_Y        = 104
  BAND_H        = 168

  # Palette per theme: [band_top, band_bot, accent_glow, ribbon_a, ribbon_b]
  PALETTES = {
    :gold   => [Color.new(34, 24, 72), Color.new(92, 54, 18), Color.new(255, 224, 112),
                Color.new(255, 212, 92), Color.new(136, 226, 255)],
    :violet => [Color.new(28, 16, 68), Color.new(76, 26, 108), Color.new(236, 164, 255),
                Color.new(212, 132, 255), Color.new(255, 214, 120)],
    :red    => [Color.new(44, 14, 48), Color.new(112, 24, 44), Color.new(255, 142, 132),
                Color.new(255, 118, 108), Color.new(255, 220, 128)],
    :blue   => [Color.new(14, 24, 74), Color.new(22, 68, 122), Color.new(132, 224, 255),
                Color.new(104, 210, 255), Color.new(255, 224, 140)],
    :teal   => [Color.new(12, 34, 62), Color.new(18, 86, 98), Color.new(128, 255, 232),
                Color.new(100, 244, 220), Color.new(255, 220, 138)],
    :rose   => [Color.new(48, 16, 56), Color.new(122, 36, 86), Color.new(255, 168, 218),
                Color.new(255, 146, 208), Color.new(255, 226, 144)],
    :green  => [Color.new(14, 38, 48), Color.new(26, 92, 62), Color.new(152, 255, 178),
                Color.new(124, 246, 164), Color.new(255, 226, 136)],
    :grey   => [Color.new(24, 26, 46), Color.new(64, 68, 92), Color.new(220, 232, 255),
                Color.new(196, 214, 255), Color.new(255, 218, 132)]
  }

  # 18-Plate spectrum for cosmic prismatic star-motes
  PRISM_COLORS = [
    Color.new(255, 226, 128), Color.new(255, 132, 124), Color.new(122, 212, 255),
    Color.new(152, 250, 164), Color.new(255, 242, 124), Color.new(172, 242, 255),
    Color.new(242, 152, 255), Color.new(255, 186, 118), Color.new(184, 176, 255)
  ]

  @force_next = false
  class << self; attr_accessor :force_next; end

  def self.festival_stage_label(trainer)
    return "DIRECTORATE FINALE" if trainer.trainer_type == :DIRECTOR_ORIN
    return "CHAMPIONSHIP FINAL" if [:CHAMPION_HARLAN, :CHAMPION_VALEN].include?(trainer.trainer_type)
    return "FESTIVAL SEMIFINAL" if [:RIVAL_REID, :RIVAL_ROMAN, :RIVAL_MILA, :RIVAL_TESSA, :RIVAL_JUNO].include?(trainer.trainer_type)
    return "FESTIVAL OF CHAMPIONS"
  end

  def self.applies?(battle_type, foe)
    return false if !ENABLED || !defined?(PrismfallVS) || !PrismfallVS::ENABLED
    return false if !foe || foe.length != 1 || battle_type.even?
    return false if PrismfallVS::OFF_SWITCH && $game_switches && $game_switches[PrismfallVS::OFF_SWITCH]
    tr = foe[0]
    return false if PrismfallVS.bust(PrismfallVS.cast_id(tr)).nil?
    if @force_next
      @force_next = false
      return true
    end
    return true if ALWAYS_TYPES.include?(tr.trainer_type)
    mid = ($game_map ? $game_map.map_id : 0)
    return FESTIVAL_MAPS.include?(mid)
  end

  #=============================================================================
  class Sequence
    def initialize(viewport, trainer)
      @vp = viewport
      @trainer = trainer
      @s = {}
      @stars = []
      @sparkles = []
      @owned_bmps = []
      @disposed = false
      @foe_id = PrismfallVS.cast_id(trainer)
      @theme  = PrismfallVS::THEMES[@foe_id] || :gold
      @pal    = PALETTES[@theme] || PALETTES[:gold]
      @w = Graphics.width
      @h = Graphics.height
      @cx = @w / 2
      @cy = @h / 2
      base_z = @vp.z

      # --- 0. Overworld snap (fades cleanly into cosmic backdrop)
      @s["world"] = Sprite.new(@vp)
      @s["world"].snap_screen
      @s["world"].z = 1

      # --- 1. Deep cosmic starfield backdrop (radial midnight-indigo nebula)
      @s["cosmos"] = Sprite.new(@vp)
      @s["cosmos"].bitmap = build_cosmos_bitmap(@w, @h, @pal)
      @s["cosmos"].opacity = 0
      @s["cosmos"].z = 2

      # --- 2. Swirling prism nebula rings behind the cosmos
      @s["nebula"] = Sprite.new(@vp)
      @s["nebula"].bitmap = build_nebula_bitmap(380, @pal)
      @s["nebula"].ox = 190; @s["nebula"].oy = 190
      @s["nebula"].x = @cx; @s["nebula"].y = @cy
      @s["nebula"].blend_type = 1
      @s["nebula"].opacity = 0
      @s["nebula"].z = 3

      # --- 3. 44 outward-rushing 3D twinkling diamond stars & 18-Plate motes
      star_bmps = PRISM_COLORS.map { |c| build_star_bitmap(18, c) }
      44.times do |i|
        sp = Sprite.new(@vp)
        sp.bitmap = star_bmps[i % star_bmps.length]
        sp.ox = 9; sp.oy = 9
        sp.blend_type = 1
        sp.z = 4
        sp.visible = false
        ang = (i * 137.508) * Math::PI / 180.0
        phase = (i * 0.073) % 1.0
        spd = 0.45 + (i % 5) * 0.14
        sz = 0.45 + (i % 4) * 0.28
        @stars.push([sp, Math.cos(ang), Math.sin(ang), phase, spd, sz])
      end

      # --- 4. Twin diagonal sweeping starlight ribbons (Iris's cosmic trails)
      @s["ribA"] = Sprite.new(@vp)
      @s["ribA"].bitmap = build_ribbon_bitmap(640, 26, @pal[3])
      @s["ribA"].ox = 320; @s["ribA"].oy = 13
      @s["ribA"].angle = -16; @s["ribA"].blend_type = 1; @s["ribA"].z = 6; @s["ribA"].visible = false

      @s["ribB"] = Sprite.new(@vp)
      @s["ribB"].bitmap = build_ribbon_bitmap(640, 22, @pal[4])
      @s["ribB"].ox = 320; @s["ribB"].oy = 11
      @s["ribB"].angle = 14; @s["ribB"].blend_type = 1; @s["ribB"].z = 6; @s["ribB"].visible = false

      # --- 5. Dedicated Band Viewport for the Signature Champion Cut-In Sash
      @band_vp = Viewport.new(0, BAND_Y, @w, BAND_H)
      @band_vp.z = base_z + 1

      @s["band_bg"] = Sprite.new(@band_vp)
      @s["band_bg"].bitmap = build_band_bitmap(@w, BAND_H, @pal)
      @s["band_bg"].y = BAND_H / 2; @s["band_bg"].oy = BAND_H / 2
      @s["band_bg"].zoom_y = 0.0; @s["band_bg"].visible = false; @s["band_bg"].z = 0

      @s["sheen"] = Sprite.new(@band_vp)
      @s["sheen"].bitmap = build_sheen_bitmap(@w * 2, BAND_H)
      @s["sheen"].src_rect = Rect.new(0, 0, @w, BAND_H)
      @s["sheen"].blend_type = 1; @s["sheen"].opacity = 68; @s["sheen"].visible = false; @s["sheen"].z = 1

      # Translucent rotating crest emblem inside the sash
      if pbResolveBitmap("#{PrismfallVS.dir}/emblem")
        emb = RPG::Cache.load_bitmap("", "#{PrismfallVS.dir}/emblem")
        @s["emblem"] = Sprite.new(@band_vp)
        @s["emblem"].bitmap = emb
        @s["emblem"].ox = emb.width / 2; @s["emblem"].oy = emb.height / 2
        @s["emblem"].x = 342; @s["emblem"].y = BAND_H / 2
        @s["emblem"].zoom_x = @s["emblem"].zoom_y = 0.85
        @s["emblem"].blend_type = 1; @s["emblem"].opacity = 0; @s["emblem"].visible = false; @s["emblem"].z = 2
      end

      # Bust + enlarged translucent ghost echo (B2W2 spotlight depth)
      bfile, bzoom = PrismfallVS.bust(@foe_id)
      bbmp = RPG::Cache.load_bitmap("", bfile)
      @bust_base_zoom = (bzoom == 1.0) ? 1.18 : (bzoom * 1.15)
      @bust_home_x = 356
      @bust_home_y = BAND_H / 2 + 4

      @s["ghost"] = Sprite.new(@band_vp)
      @s["ghost"].bitmap = bbmp
      @s["ghost"].ox = bbmp.width / 2; @s["ghost"].oy = bbmp.height / 2
      @s["ghost"].x = @bust_home_x - 36; @s["ghost"].y = @bust_home_y
      @s["ghost"].zoom_x = @s["ghost"].zoom_y = @bust_base_zoom * 1.48
      @s["ghost"].blend_type = 1; @s["ghost"].opacity = 0; @s["ghost"].visible = false; @s["ghost"].z = 3

      @s["bust"] = Sprite.new(@band_vp)
      @s["bust"].bitmap = bbmp
      @s["bust"].ox = bbmp.width / 2; @s["bust"].oy = bbmp.height / 2
      @s["bust"].x = @w + 140; @s["bust"].y = @bust_home_y
      @s["bust"].zoom_x = @s["bust"].zoom_y = @bust_base_zoom
      @s["bust"].tone = Tone.new(-255, -255, -255, 255)
      @s["bust"].visible = false; @s["bust"].z = 5

      # Left-side gilded typography plate (Festival subtitle + Title + Bold Name)
      @s["plate"] = Sprite.new(@band_vp)
      @s["plate"].bitmap = build_title_plate(@trainer, @pal)
      @s["plate"].x = -260; @s["plate"].y = 26
      @s["plate"].visible = false; @s["plate"].z = 6

      # --- 6. Overlay Viewport: twinkling star sparkles, eye-glint, starburst, flash
      @over = Viewport.new(0, 0, @w, @h)
      @over.z = base_z + 2

      glint_bmp = build_glint_bitmap(84, @pal[2])
      @s["glint"] = Sprite.new(@over)
      @s["glint"].bitmap = glint_bmp
      @s["glint"].ox = 42; @s["glint"].oy = 42
      @s["glint"].x = 352; @s["glint"].y = BAND_Y + 58
      @s["glint"].blend_type = 1; @s["glint"].visible = false; @s["glint"].z = 22

      spark_bmp = build_star_bitmap(22, Color.new(255, 246, 200))
      20.times do |i|
        sp = Sprite.new(@over)
        sp.bitmap = (i % 3 == 0) ? spark_bmp : star_bmps[i % star_bmps.length]
        sp.ox = sp.bitmap.width / 2; sp.oy = sp.bitmap.height / 2
        sp.blend_type = 1; sp.visible = false; sp.z = 20
        sx = 34 + ((i * 73) % (@w - 68))
        sy = BAND_Y - 14 + ((i * 41) % (BAND_H + 28))
        @sparkles.push([sp, sx, sy, 1.35 + (i % 7) * 0.24, 0.5 + (i % 4) * 0.25])
      end

      @s["burst"] = Sprite.new(@over)
      @s["burst"].bitmap = build_starburst_bitmap(360, @pal[2])
      @s["burst"].ox = 180; @s["burst"].oy = 180
      @s["burst"].x = @cx; @s["burst"].y = @cy
      @s["burst"].blend_type = 1; @s["burst"].zoom_x = @s["burst"].zoom_y = 0.0
      @s["burst"].visible = false; @s["burst"].z = 35

      @s["white"] = Sprite.new(@over)
      @s["white"].bitmap = make_bmp(@w, @h)
      @s["white"].bitmap.fill_rect(0, 0, @w, @h, Color.new(255, 252, 242))
      @s["white"].opacity = 0; @s["white"].z = 50
    end

    def make_bmp(w, h)
      b = Bitmap.new(w, h)
      @owned_bmps.push(b)
      return b
    end

    def build_cosmos_bitmap(w, h, pal)
      b = make_bmp(w, h)
      # Deep midnight indigo vertical gradient with subtle royal glow across center
      (0...h).step(2) do |y|
        v = (y - h * 0.5).abs / (h * 0.5)
        r = (26 * (1 - v) + 6 * v).round
        g = (18 * (1 - v) + 7 * v).round
        bl = (68 * (1 - v) + 24 * v).round
        b.fill_rect(0, y, w, 2, Color.new(r, g, bl, 255))
      end
      # Subtle static distant pinprick stars
      90.times do |i|
        sx = (i * 97 + 19) % w
        sy = (i * 53 + 11) % h
        a = 70 + (i * 37) % 140
        b.fill_rect(sx, sy, 2, 2, Color.new(235, 240, 255, a))
      end
      return b
    end

    def build_nebula_bitmap(d, pal)
      b = make_bmp(d, d)
      c = d / 2.0
      acc = pal[2]
      (0...12).each do |i|
        ang = i * Math::PI / 6.0
        (24...(d / 2 - 12)).step(6) do |rad|
          px = (c + Math.cos(ang + rad * 0.008) * rad).round
          py = (c + Math.sin(ang + rad * 0.008) * rad).round
          a = ((1.0 - rad / (d * 0.5)) * 46).round.clamp(4, 52)
          b.fill_rect(px - 4, py - 4, 8, 8, Color.new(acc.red, acc.green, acc.blue, a))
        end
      end
      return b
    end

    def build_star_bitmap(d, col)
      b = make_bmp(d, d)
      c = d / 2
      (0...c).each do |i|
        a = (255 * (1.0 - i.to_f / c)).round
        w = (i < 2) ? 2 : 1
        c_step = Color.new(col.red, col.green, col.blue, a)
        b.fill_rect(c - i, c - w / 2, i * 2 + 1, w, c_step)
        b.fill_rect(c - w / 2, c - i, w, i * 2 + 1, c_step)
      end
      b.fill_rect(c - 1, c - 1, 3, 3, Color.new(255, 255, 255, 255))
      return b
    end

    def build_ribbon_bitmap(w, h, col)
      b = make_bmp(w, h)
      mid = h / 2.0
      (0...h).each do |y|
        f = 1.0 - ((y - mid).abs / mid)
        a = (210 * (f ** 1.6)).round.clamp(0, 220)
        b.fill_rect(0, y, w, 1, Color.new(col.red, col.green, col.blue, a))
      end
      b.fill_rect(0, h / 2 - 1, w, 3, Color.new(255, 255, 255, 235))
      return b
    end

    def build_band_bitmap(w, h, pal)
      b = make_bmp(w, h)
      c1, c2, acc = pal[0], pal[1], pal[2]
      (0...h).step(2) do |y|
        f = y.to_f / h
        r = (c1.red * (1 - f) + c2.red * f).round
        g = (c1.green * (1 - f) + c2.green * f).round
        bl = (c1.blue * (1 - f) + c2.blue * f).round
        b.fill_rect(0, y, w, 2, Color.new(r, g, bl, 242))
      end
      # Gilded double trim top & bottom (B2W2 Champion ribbon frame)
      gold = Color.new(255, 224, 118, 255)
      white = Color.new(255, 255, 255, 240)
      b.fill_rect(0, 0, w, 4, gold)
      b.fill_rect(0, 4, w, 2, white)
      b.fill_rect(0, 8, w, 1, Color.new(acc.red, acc.green, acc.blue, 140))
      b.fill_rect(0, h - 4, w, 4, gold)
      b.fill_rect(0, h - 6, w, 2, white)
      b.fill_rect(0, h - 9, w, 1, Color.new(acc.red, acc.green, acc.blue, 140))
      return b
    end

    def build_sheen_bitmap(w, h)
      b = make_bmp(w, h)
      (0...w).step(48) do |sx|
        (0...h).step(2) do |y|
          x = (sx + y * 0.65).round % w
          b.fill_rect(x, y, 14, 2, Color.new(255, 255, 255, 90))
          b.fill_rect((x + 18) % w, y, 4, 2, Color.new(255, 232, 168, 120))
        end
      end
      return b
    end

    def build_title_plate(trainer, pal)
      b = make_bmp(280, 124)
      pbSetSystemFont(b) if defined?(pbSetSystemFont)
      sub = PrismfallFestivalVS.festival_stage_label(trainer)
      cls = (trainer.trainer_type_name rescue "").to_s.upcase
      name = trainer.name.to_s.upcase
      cls = "CHALLENGER" if cls.empty? || cls == name

      # Small Festival header pill line
      b.fill_rect(0, 8, 210, 2, pal[2])
      b.font.size = 15; b.font.bold = true
      b.font.color = Color.new(12, 10, 24, 220)
      b.draw_text(2, 15, 270, 20, sub, 0)
      b.font.color = pal[2]
      b.draw_text(0, 13, 270, 20, sub, 0)

      # Trainer class line
      b.font.size = 20; b.font.bold = true
      b.font.color = Color.new(10, 8, 22, 230)
      b.draw_text(2, 42, 270, 24, cls, 0)
      b.font.color = Color.new(235, 242, 255, 255)
      b.draw_text(0, 40, 270, 24, cls, 0)

      # Bold Champion / Rival name
      b.font.size = 38; b.font.bold = true
      [[-2, 0], [2, 0], [0, -2], [0, 2], [3, 3]].each do |dx, dy|
        b.font.color = Color.new(16, 10, 32, 240)
        b.draw_text(dx, 64 + dy, 274, 46, name, 0)
      end
      b.font.color = Color.new(255, 252, 236, 255)
      b.draw_text(0, 64, 274, 46, name, 0)
      b.fill_rect(0, 114, 180, 3, Color.new(255, 224, 118, 240))
      return b
    end

    def build_glint_bitmap(d, col)
      b = make_bmp(d, d)
      c = d / 2
      (0...c).each do |i|
        f = 1.0 - i.to_f / c
        a = (255 * (f ** 1.4)).round
        t = (i < 4) ? 4 : (i < 12 ? 2 : 1)
        b.fill_rect(c - i, c - t / 2, i * 2 + 1, t, Color.new(255, 252, 224, a))
        b.fill_rect(c - t / 2, c - i, t, i * 2 + 1, Color.new(255, 252, 224, a))
        if i < c * 0.55
          da = (180 * f).round
          b.fill_rect(c - i, c - i, 2, 2, Color.new(col.red, col.green, col.blue, da))
          b.fill_rect(c + i, c - i, 2, 2, Color.new(col.red, col.green, col.blue, da))
          b.fill_rect(c - i, c + i, 2, 2, Color.new(col.red, col.green, col.blue, da))
          b.fill_rect(c + i, c + i, 2, 2, Color.new(col.red, col.green, col.blue, da))
        end
      end
      return b
    end

    def build_starburst_bitmap(d, col)
      b = make_bmp(d, d)
      c = d / 2.0
      18.times do |i|
        ang = i * (2 * Math::PI / 18.0)
        (8...(d / 2 - 4)).step(3) do |rad|
          px = (c + Math.cos(ang) * rad).round
          py = (c + Math.sin(ang) * rad).round
          w = (rad * 0.08 + 2).round
          a = ((1.0 - rad / (d * 0.52)) * 220).round.clamp(12, 220)
          rc = (i.even?) ? Color.new(255, 252, 232, a) : Color.new(col.red, col.green, col.blue, a)
          b.fill_rect(px - w / 2, py - w / 2, w, w, rc)
        end
      end
      return b
    end

    def play
      t0 = System.uptime
      glint_se_played = false
      burst_se_played = false
      loop do
        t = System.uptime - t0
        break if t >= TOTAL_SECONDS
        if !glint_se_played && t >= 2.22
          glint_se_played = true
          pbSEPlay("GUI sel decision", 80, 125) rescue nil
        end
        if !burst_se_played && t >= 3.65
          burst_se_played = true
          pbSEPlay("Anim/Flash", 80, 110) rescue nil
        end
        step(t)
        Graphics.update
      end
      step(TOTAL_SECONDS)
      # Keep EBDX's silhouette-sweep + 16-frame pose synced with "You are challenged by ...!"
      PrismfallVS.hold_pose = true if defined?(PrismfallVS)
    ensure
      dispose
    end

    def step(t)
      e = PrismfallVS

      # 0.00 - 0.50: double flash over overworld -> cosmic backdrop fades in
      w_alpha = e.pulse(t, 0.00, 0.10, 0.22, 230) + e.pulse(t, 0.24, 0.36, 0.54, 255)
      # Band-open flash & final starburst white-out
      w_alpha += e.pulse(t, 1.05, 1.18, 1.42, 210)
      w_alpha += (255 * e.ease_in(e.prog(t, 3.85, 4.35))).round if t >= 3.85
      @s["white"].opacity = w_alpha.round.clamp(0, 255)

      cos_u = e.ease_out(e.prog(t, 0.25, 0.65))
      @s["cosmos"].opacity = (255 * cos_u).round
      @s["nebula"].opacity = (145 * cos_u).round
      @s["nebula"].angle = t * 22.0
      @s["nebula"].zoom_x = @s["nebula"].zoom_y = 0.85 + 0.35 * Math.sin(t * 1.4)

      # 0.35+: 3D outward-rushing prism starfield
      if t >= 0.30
        accel = 1.0 + 1.4 * e.prog(t, 3.4, 4.3)
        @stars.each do |sp, dx, dy, ph, spd, sz|
          p = ((t * spd * accel + ph) % 1.0)
          dist = 18.0 + 310.0 * (p ** 1.7)
          sp.visible = true
          sp.x = @cx + (dx * dist).round
          sp.y = @cy + (dy * dist * 0.78).round
          sp.zoom_x = sp.zoom_y = sz * (0.25 + 1.15 * p)
          sp.angle = t * 90.0 * (spd > 0.6 ? 1 : -1)
          sp.opacity = (255 * Math.sin(p * Math::PI) * cos_u).round.clamp(0, 255)
        end
      end

      # 0.60 - 1.45: Twin sweeping diagonal starlight ribbons
      ra = e.prog(t, 0.58, 1.38)
      @s["ribA"].visible = ra > 0 && ra < 1
      if @s["ribA"].visible
        @s["ribA"].x = (-220 + 960 * e.ease_out(ra)).round
        @s["ribA"].y = (250 - 140 * ra).round
        @s["ribA"].opacity = (230 * Math.sin(ra * Math::PI)).round
      end
      rb = e.prog(t, 0.72, 1.50)
      @s["ribB"].visible = rb > 0 && rb < 1
      if @s["ribB"].visible
        @s["ribB"].x = (740 - 960 * e.ease_out(rb)).round
        @s["ribB"].y = (135 + 145 * rb).round
        @s["ribB"].opacity = (220 * Math.sin(rb * Math::PI)).round
      end

      # 1.05 - 3.70: Signature Champion Cut-In Sash
      if t >= 1.05
        open_u = e.ease_out(e.prog(t, 1.05, 1.34))
        @s["band_bg"].visible = true
        @s["band_bg"].zoom_y = open_u
        @s["sheen"].visible = open_u > 0.6
        @s["sheen"].src_rect.x = ((t * 170).round) % @w

        if @s["emblem"]
          @s["emblem"].visible = open_u > 0.5
          @s["emblem"].opacity = (110 * open_u).round
          @s["emblem"].angle = -t * 18.0
        end

        # Bust slides in from right & lights up from silhouette -> full color
        bu = e.ease_out(e.prog(t, 1.16, 1.62))
        @s["bust"].visible = true
        drift = Math.sin((t - 1.62) * 2.2) * 3.0 if t > 1.62
        @s["bust"].x = ((@w + 130) + (@bust_home_x - (@w + 130)) * bu).round
        @s["bust"].y = @bust_home_y + (drift || 0.0).round
        lit = e.ease_out(e.prog(t, 1.48, 1.85))
        gv = (-255 * (1 - lit)).round
        @s["bust"].tone = Tone.new(gv, gv, gv, (255 * (1 - lit)).round)

        # Enlarged translucent ghost echo glides smoothly behind bust
        gu = e.ease_out(e.prog(t, 1.38, 2.05))
        @s["ghost"].visible = gu > 0
        @s["ghost"].x = (@bust_home_x + 40 - 96 * gu).round
        @s["ghost"].opacity = (88 * Math.sin(e.prog(t, 1.38, 3.65) * Math::PI)).round.clamp(0, 96)

        # Left-side Festival title plate slides in crisply
        pu = e.ease_out(e.prog(t, 1.32, 1.72))
        @s["plate"].visible = true
        @s["plate"].x = (-260 + 286 * pu).round
      end

      # 2.22 - 2.85: Signature Champion Iris eye-glint star flare
      gl = e.prog(t, 2.22, 2.85)
      @s["glint"].visible = gl > 0 && gl < 1
      if @s["glint"].visible
        @s["glint"].zoom_x = @s["glint"].zoom_y = 0.35 + 1.35 * Math.sin(gl * Math::PI)
        @s["glint"].angle = gl * 65.0
        @s["glint"].opacity = (255 * Math.sin(gl * Math::PI)).round
      end

      # 1.35 - 3.70: Twinkling diamond sparkles around the banner
      @sparkles.each do |sp, sx, sy, t_start, sz|
        u = e.prog(t, t_start, t_start + 0.95)
        sp.visible = u > 0 && u < 1
        next if !sp.visible
        sp.x = sx
        sp.y = (sy - 14 * u).round
        sp.zoom_x = sp.zoom_y = sz * (0.4 + 0.9 * Math.sin(u * Math::PI))
        sp.angle = u * 90.0
        sp.opacity = (240 * Math.sin(u * Math::PI)).round
      end

      # 3.65 - 4.45: 18-ray golden starburst engulfs screen into luminous white
      if t >= 3.65
        sb = e.ease_in(e.prog(t, 3.65, 4.30))
        @s["burst"].visible = true
        @s["burst"].zoom_x = @s["burst"].zoom_y = 0.25 + 4.2 * sb
        @s["burst"].angle = t * 55.0
        @s["burst"].opacity = (255 * e.prog(t, 3.65, 3.95)).round.clamp(0, 255)
      end
    end

    def dispose
      return if @disposed
      @disposed = true
      w = @s["world"]
      w.bitmap.dispose if w && !w.disposed? && w.bitmap && !w.bitmap.disposed?
      @s.each_value { |sp| sp.dispose if sp && !sp.disposed? }
      @stars.each { |sp, *_| sp.dispose if sp && !sp.disposed? }
      @sparkles.each { |sp, *_| sp.dispose if sp && !sp.disposed? }
      @owned_bmps.each { |b| b.dispose if b && !b.disposed? }
      [@band_vp, @over].each { |v| v.dispose if v && !v.disposed? }
    end
  end
end

# Priority 95 > standard PrismfallVS (90), so Festival of Champions & Champion/Orin
# battles automatically upgrade to the B2W2 Champion Iris cosmic prism cut-in!
SpecialBattleIntroAnimations.register("prismfall_festival_iris_vs", 95,
  proc { |battle_type, foe, location| next PrismfallFestivalVS.applies?(battle_type, foe) },
  proc { |viewport, battle_type, foe, location|
    begin
      PrismfallFestivalVS::Sequence.new(viewport, foe[0]).play
    rescue StandardError => e
      echoln("[Prismfall Festival VS] #{e.class}: #{e.message}")
      viewport.color = Color.new(255, 255, 255, 255)
    end
  }
)
