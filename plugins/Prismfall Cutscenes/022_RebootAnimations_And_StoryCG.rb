#===============================================================================
# Prismfall Cutscenes - 022 Reboot Advanced Animations & Unified Story CG Player
#-------------------------------------------------------------------------------
# 1. PrismfallCutscenes.kaito_veteran_swap
#    Gym 1 (Map 111 Accord Proving Ring): Kaito recognizes 0 badges, recalls his
#    5 veteran Poké Balls in red-white beams while veteran Ace Sawk stays out
#    unaffected, and swaps in his 5 blue-trimmed rookie training balls!
# 2. PrismfallCutscenes.kestrel_gauntlet_shatter
#    Secret Ch12 K5 Mid-Gauntlet sakuga cutscene: Voss's Resonance Gauntlet
#    shatters in prism-gold light with Morwen's floating letter before Phase 2!
# 3. Prismfall::StoryCG.play(key, caption: nil, se: nil, hold_frames: 90)
#    Unified two-beat (a -> b) Story CG player for all 49 Graphics/Pictures/cg_*.png
#    plates with smooth fade-in, skip key (USE / BACK / ACTION), and clean cleanup.
#===============================================================================
module PrismfallCutscenes
  def self.kaito_veteran_swap(event_id = nil)
    return if !defined?(Viewport) || !defined?(Sprite)
    vp = Viewport.new(0, 0, Graphics.width, Graphics.height)
    vp.z = 99_950
    dim = Sprite.new(vp)
    dim.bitmap = Bitmap.new(Graphics.width, Graphics.height)
    dim.bitmap.fill_rect(0, 0, Graphics.width, Graphics.height, Color.new(10, 14, 24, 140))
    dim.opacity = 0

    rack = Sprite.new(vp)
    if pbResolveBitmap("Graphics/Characters/pf_kaito_ball_rack")
      sheet = RPG::Cache.character("pf_kaito_ball_rack", 0)
      fw = sheet.width / 4
      fh = sheet.height / 4
      rack.bitmap = Bitmap.new(fw * 3, fh * 3)
      rack.bitmap.stretch_blt(Rect.new(0, 0, fw * 3, fh * 3), sheet, Rect.new(0, 0, fw, fh))
      rack.ox = rack.bitmap.width / 2
      rack.oy = rack.bitmap.height / 2
      rack.x = Graphics.width / 2
      rack.y = Graphics.height / 2 - 12
      rack.opacity = 0
    end

    flash = Sprite.new(vp)
    flash.bitmap = Bitmap.new(Graphics.width, Graphics.height)
    flash.opacity = 0

    begin
      # Fade in Dojo focus + ball rack
      15.times do |i|
        dim.opacity = (i + 1) * 12
        rack.opacity = (i + 1) * 17
        Graphics.update
      end

      # 5 red-white veteran recall beams (Machamp, Conkeldurr, Hawlucha, Mienshao, Breloom)
      5.times do |slot|
        pbSEPlay("Battle recall", 85, 95 + slot * 4) rescue nil
        flash.bitmap.clear
        bx = (Graphics.width / 2) - 110 + (slot * 55)
        flash.bitmap.fill_rect(bx - 4, 40, 8, 180, Color.new(255, 96, 96, 220))
        flash.bitmap.fill_rect(bx - 2, 40, 4, 180, Color.new(255, 245, 245, 255))
        flash.opacity = 255
        8.times do
          flash.opacity = [flash.opacity - 32, 0].max
          Graphics.update
        end
      end

      # Veteran Ace Sawk belt-snap beat (stays out unaffected!)
      pbSEPlay("Battle damage normal", 95, 115) rescue nil
      flash.bitmap.clear
      flash.bitmap.fill_rect(0, 0, Graphics.width, Graphics.height, Color.new(80, 170, 255, 110))
      flash.opacity = 180
      14.times do
        flash.opacity = [flash.opacity - 14, 0].max
        Graphics.update
      end

      # 5 crisp blue-trimmed rookie training balls deployed (Tyrogue, Mankey, Riolu, Pawmo, Combusken)
      5.times do |slot|
        pbSEPlay("Battle throw", 85, 105 + slot * 4) rescue nil
        flash.bitmap.clear
        bx = (Graphics.width / 2) - 110 + (slot * 55)
        flash.bitmap.fill_rect(bx - 4, 40, 8, 180, Color.new(96, 186, 255, 220))
        flash.bitmap.fill_rect(bx - 2, 40, 4, 180, Color.new(240, 252, 255, 255))
        flash.opacity = 255
        7.times do
          flash.opacity = [flash.opacity - 36, 0].max
          Graphics.update
        end
      end

      12.times do |i|
        dim.opacity = [dim.opacity - 16, 0].max
        rack.opacity = [rack.opacity - 22, 0].max
        Graphics.update
      end
    ensure
      [dim, rack, flash].each { |s| s.bitmap.dispose if s.bitmap && !s.bitmap.disposed?; s.dispose }
      vp.dispose
    end
  end

  #-----------------------------------------------------------------------------
  # Helper: crisp pixel-segment line drawing (used for lightning, hexagram seals,
  # diagonal blade slashes — pure pixel art, zero blurry vector circles).
  #-----------------------------------------------------------------------------
  def self.pf_draw_pixel_line(bmp, x0, y0, x1, y1, col, thickness = 2)
    dx = (x1 - x0).to_f
    dy = (y1 - y0).to_f
    steps = [dx.abs, dy.abs].max.to_i
    steps = 1 if steps < 1
    half = thickness / 2
    (0..steps).each do |i|
      t = i.to_f / steps
      px = (x0 + dx * t).round
      py = (y0 + dy * t).round
      bmp.fill_rect(px - half, py - half, thickness, thickness, col)
    end
  end

  def self.pf_draw_jagged_bolt(bmp, x0, y0, x1, y1, outer_col, core_col, seed = 0, amp = 12, segs = 7)
    pts = [[x0.to_f, y0.to_f]]
    (1...segs).each do |s|
      t = s.to_f / segs
      bx = x0 + (x1 - x0) * t
      by = y0 + (y1 - y0) * t
      jitter = Math.sin(seed * 2.13 + s * 3.71) * amp
      jx = bx + jitter * 0.7
      jy = by + Math.cos(seed * 1.79 + s * 2.93) * (amp * 0.55)
      pts.push([jx, jy])
    end
    pts.push([x1.to_f, y1.to_f])
    (0...(pts.length - 1)).each do |i|
      pf_draw_pixel_line(bmp, pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], outer_col, 4)
      pf_draw_pixel_line(bmp, pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], core_col, 2)
    end
  end

  def self.pf_load_eclipse_backdrop
    ["Graphics/EBDX/Battlebacks/battlebg/field_eclipse_finalis_hd",
     "Graphics/EBDX/Battlebacks/battlebg/field_eclipse_finalis",
     "Graphics/EBDX/Battlebacks/battlebg/field_prism_arena_hd"].each do |path|
      if pbResolveBitmap(path)
        return RPG::Cache.load_bitmap("", path) rescue nil
      end
    end
    return nil
  end

  # Helper: safely load a 512x384 picture bitmap
  def self.pf_load_picture_safe(name)
    return nil if !pbResolveBitmap("Graphics/Pictures/#{name}")
    RPG::Cache.picture(name) rescue nil
  end

  # Helper: safely load an animation VFX sprite sheet (Graphics/Animations/<name>.png)
  def self.pf_load_vfx_sheet(name)
    return nil if !pbResolveBitmap("Graphics/Animations/#{name}")
    RPG::Cache.animation(name, 0) rescue (RPG::Cache.load_bitmap("Graphics/Animations/", name) rescue nil)
  end

  # Helper: set src_rect on a grid VFX sprite (cols x rows)
  def self.pf_set_vfx_cell(sp, bmp, cols, rows, cell_idx)
    return if !sp || !bmp || bmp.disposed?
    total = cols * rows
    idx = cell_idx % total
    cw = bmp.width / cols
    ch = bmp.height / rows
    sp.src_rect.set((idx % cols) * cw, (idx / cols) * ch, cw, ch)
    sp.ox = cw / 2
    sp.oy = ch / 2
  end

  # Helper: render sleek widescreen cinematic letterbox bars with warm gold hairline
  def self.pf_draw_letterbox(bmp, w, h, bar_h)
    bmp.clear
    return if bar_h <= 0
    bmp.fill_rect(0, 0, w, bar_h, Color.new(6, 5, 12, 242))
    bmp.fill_rect(0, bar_h - 1, w, 1, Color.new(255, 178, 86, 195))
    bmp.fill_rect(0, h - bar_h, w, bar_h, Color.new(6, 5, 12, 242))
    bmp.fill_rect(0, h - bar_h, w, 1, Color.new(255, 178, 86, 195))
  end

  #-----------------------------------------------------------------------------
  # ADVANCED ANIMATION #1 (Pre-CG Resonance Gauntlet Overload — Sakuga 2-Plate):
  #   Beat A (f = 0..63):  Live Map 485/482 crossfade -> pf_kestrel_anim1_overload
  #                        (subterranean sanctuary close-up, iron gauntlet cracking
  #                         with golden-violet lightning + Ken Burns push-in +
  #                         real additive pf_vfx_prism_lightning sprite arcs!)
  #   Beat B (f = 64..131): Impact hitstop -> pf_kestrel_anim1_sixorbs (all 6 open
  #                         Poké Balls levitating in a rainbow Mega arc blasting
  #                         into his fracturing gauntlet + 6 ascending glass chimes +
  #                         real additive pf_vfx_beam_clash_core & shockwave_ring!)
  #   Handoff: Rising warm-gold flash straight into pf_kestrel_gauntlet_shatter CG!
  #-----------------------------------------------------------------------------
  def self.kestrel_overdrive_anim_1(route: :normal, from_snap: nil)
    if defined?(Prismfall::AdvancedAnimations) && Prismfall::AdvancedAnimations.respond_to?(:play_k5_overdrive_anim_1)
      return Prismfall::AdvancedAnimations.play_k5_overdrive_anim_1(route: route, from_snap: from_snap)
    end
    return if !defined?(Viewport) || !defined?(Sprite) || !defined?(Bitmap)
    w = Graphics.width
    h = Graphics.height
    vp = Viewport.new(0, 0, w, h)
    vp.z = 100_040

    plate   = Sprite.new(vp)
    snap_sp = Sprite.new(vp)
    vfx_1   = Sprite.new(vp)
    vfx_2   = Sprite.new(vp)
    bars    = Sprite.new(vp)
    flash   = Sprite.new(vp)
    owned   = []

    begin
      bmp_a = pf_load_picture_safe("pf_kestrel_anim1_overload") || pf_load_eclipse_backdrop
      bmp_b = pf_load_picture_safe("pf_kestrel_anim1_sixorbs")  || bmp_a

      if bmp_a
        plate.bitmap = bmp_a
        plate.ox = bmp_a.width / 2
        plate.oy = bmp_a.height / 2
        plate.x  = w / 2
        plate.y  = h / 2
        base_za  = [w.to_f / bmp_a.width, h.to_f / bmp_a.height].max
        plate.zoom_x = base_za
        plate.zoom_y = base_za
      else
        fb = Bitmap.new(w, h)
        fb.fill_rect(0, 0, w, h, Color.new(16, 10, 26, 255))
        owned << fb
        plate.bitmap = fb
        base_za = 1.0
      end
      base_zb = bmp_b ? [w.to_f / bmp_b.width, h.to_f / bmp_b.height].max : 1.0
      plate.z = 1

      if from_snap && !from_snap.disposed?
        sb = Bitmap.new(from_snap.width, from_snap.height)
        sb.blt(0, 0, from_snap, from_snap.rect)
        owned << sb
        snap_sp.bitmap = sb
        snap_sp.z = 3
        snap_sp.opacity = 255
      else
        snap_sp.visible = false
      end

      # Real additive pixel VFX sheets (ZERO programmer-art rectangles/lines!)
      lit_bmp  = pf_load_vfx_sheet("pf_vfx_prism_lightning")
      core_bmp = pf_load_vfx_sheet("pf_vfx_beam_clash_core")
      ring_bmp = pf_load_vfx_sheet("pf_vfx_shockwave_ring")

      vfx_1.blend_type = 1
      vfx_1.z = 10
      vfx_1.visible = false

      vfx_2.blend_type = 1
      vfx_2.z = 12
      vfx_2.visible = false

      bar_bmp = Bitmap.new(w, h)
      owned << bar_bmp
      bars.bitmap = bar_bmp
      bars.z = 22

      fl_bmp = Bitmap.new(w, h)
      fl_bmp.fill_rect(0, 0, w, h, Color.new(255, 242, 212, 255))
      owned << fl_bmp
      flash.bitmap = fl_bmp
      flash.opacity = 0
      flash.z = 30

      if defined?(Prismfall::KestrelMemoryGauntlet) && Prismfall::KestrelMemoryGauntlet.respond_to?(:lower_curtain!)
        Prismfall::KestrelMemoryGauntlet.lower_curtain!
      end

      pbSEPlay("Heartbeat Sub-Pulse", 95, 95) rescue nil
      pbSEPlay("Mirror Crack", 92, 96) rescue nil

      total = 132
      total.times do |f|
        # Key cinematic SFX beats
        pbSEPlay("Glitch Tear Static", 86, 105) rescue nil if f == 20
        pbSEPlay("Beam charge", 95, 96) rescue nil if f == 46
        pbSEPlay("Impact Hitstop Boom", 96, 104) rescue nil if f == 64
        if f >= 68 && f <= 103 && ((f - 68) % 7 == 0)
          oi = (f - 68) / 7
          pbSEPlay("Ring Glass Harmonic", 88, 86 + oi * 10) rescue nil
        end
        pbSEPlay("Prism Arena Swell", 96, 106) rescue nil if f == 104
        pbSEPlay("Beam fire", 100, 96) rescue nil if f == 116

        # Sleek cinematic letterbox bars sliding in cleanly
        bar_h = [(f * 3), 26].min
        pf_draw_letterbox(bar_bmp, w, h, bar_h)

        if f < 64
          # BEAT A: Subterranean Sanctuary Overload Close-Up (pf_kestrel_anim1_overload)
          if f < 14
            k = f / 13.0
            snap_sp.opacity = ((1.0 - k) * 255).to_i if snap_sp.visible
          else
            snap_sp.opacity = 0 if snap_sp.visible
          end

          t = f / 63.0
          ease = 1.0 - ((1.0 - t) ** 2)
          zz = base_za * (1.02 + 0.12 * ease)
          plate.zoom_x = zz
          plate.zoom_y = zz
          # Gentle camera push toward Kestrel's cracking iron gauntlet on left-center
          plate.x = (w / 2) + (18 * ease).round
          plate.y = (h / 2) - (8 * ease).round

          # Subtle electric pulse tint on surge ticks
          if f >= 20 && (f % 10 < 2)
            plate.tone = Tone.new(32, 20, 42, 0)
          else
            plate.tone = Tone.new(0, 0, 0, 0)
          end

          # Real additive pixel lightning crackling across the fracturing iron gauntlet
          if lit_bmp && f >= 14
            vfx_1.bitmap = lit_bmp
            pf_set_vfx_cell(vfx_1, lit_bmp, 4, 2, (f / 4))
            vfx_1.x = 136 + (16 * ease).round
            vfx_1.y = 228 - (6 * ease).round
            vfx_1.zoom_x = 1.25 + 0.20 * ease
            vfx_1.zoom_y = 1.25 + 0.20 * ease
            vfx_1.opacity = (f < 22) ? ((f - 14) * 24) : (165 + (f % 4) * 18)
            vfx_1.visible = true
          else
            vfx_1.visible = false
          end

          if core_bmp && f >= 44
            ct = (f - 44) / 20.0
            vfx_2.bitmap = core_bmp
            pf_set_vfx_cell(vfx_2, core_bmp, 4, 2, ((f - 44) / 3))
            vfx_2.x = 138 + (16 * ease).round
            vfx_2.y = 232 - (6 * ease).round
            vfx_2.zoom_x = 0.85 + ct * 0.75
            vfx_2.zoom_y = 0.85 + ct * 0.75
            vfx_2.opacity = [(ct * 225).to_i, 230].min
            vfx_2.visible = true
          else
            vfx_2.visible = false
          end

          shake_amp = (f >= 48) ? 4 : ((f >= 20 && f < 32) ? 2 : 0)
        else
          # BEAT B: Six-Orb Resonance Surge (pf_kestrel_anim1_sixorbs)
          if f == 64 && bmp_b
            plate.bitmap = bmp_b
            plate.ox = bmp_b.width / 2
            plate.oy = bmp_b.height / 2
          end
          snap_sp.opacity = 0 if snap_sp.visible

          bf = f - 64
          bt = bf / 67.0
          bease = 1.0 - ((1.0 - bt) ** 3)
          # Punch-in on impact -> dramatic sweeping zoom-out revealing all 6 levitating Poké Balls!
          zz = base_zb * (1.15 - 0.13 * bease)
          plate.zoom_x = zz
          plate.zoom_y = zz
          plate.x = w / 2
          plate.y = h / 2
          plate.tone = (bf >= 42) ? Tone.new([(bf - 42) * 3, 95].min, [(bf - 42) * 2, 70].min, [(bf - 42) * 3, 95].min, 0) : Tone.new(0, 0, 0, 0)

          # Additive core flare blazing right over Kestrel's clenched fracturing gauntlet
          if core_bmp
            vfx_1.bitmap = core_bmp
            pf_set_vfx_cell(vfx_1, core_bmp, 4, 2, (bf / 3))
            vfx_1.x = 222
            vfx_1.y = 224
            sc = 1.15 + 0.55 * bt + (bf % 4) * 0.05
            vfx_1.zoom_x = sc
            vfx_1.zoom_y = sc
            vfx_1.opacity = [175 + (bf * 2), 245].min
            vfx_1.visible = true
          else
            vfx_1.visible = false
          end

          # Expanding pixel shockwave ring on peak convergence (f = 100..131)
          if ring_bmp && f >= 100
            rf = f - 100
            vfx_2.bitmap = ring_bmp
            pf_set_vfx_cell(vfx_2, ring_bmp, 4, 2, (rf / 4))
            vfx_2.x = 222
            vfx_2.y = 224
            vfx_2.zoom_x = 1.10 + rf * 0.065
            vfx_2.zoom_y = 1.10 + rf * 0.065
            vfx_2.opacity = [240 - rf * 6, 0].max
            vfx_2.visible = true
          else
            vfx_2.visible = false
          end

          shake_amp = if f >= 112 then 6
                      elsif bf < 8 then 5
                      elsif f >= 96 then 3
                      else 0
                      end
        end

        vp.ox = (shake_amp > 0) ? (((f % 2 == 0) ? 1 : -1) * shake_amp) : 0
        vp.oy = (shake_amp > 0) ? (((f % 3 == 0) ? 1 : -1) * (shake_amp / 2)) : 0

        # Impact flash cuts + seamless peak warm-white handoff into Shatter CG
        if f < 6
          flash.opacity = [175 - f * 32, 0].max
        elsif f >= 64 && f < 74
          flash.opacity = [220 - (f - 64) * 24, 0].max
        elsif f >= 114
          flash.opacity = [((f - 113) * 15), 255].min
        else
          flash.opacity = 0
        end
        Graphics.update
      end

      if defined?(Prismfall::KestrelMemoryGauntlet) && Prismfall::KestrelMemoryGauntlet.respond_to?(:set_curtain_color!)
        Prismfall::KestrelMemoryGauntlet.set_curtain_color!(Color.new(255, 242, 212, 255))
      end
      2.times { Graphics.update }
    ensure
      vp.ox = 0; vp.oy = 0
      [plate, snap_sp, vfx_1, vfx_2, bars, flash].each { |sp| sp.dispose if sp && !sp.disposed? }
      owned.each { |b| b.dispose if b && !b.disposed? }
      vp.dispose if vp && !vp.disposed?
    end
  end

  #-----------------------------------------------------------------------------
  # PIC TEXT: Full-Screen Gauntlet Shatter CG (dialogue directly on screen over
  # harmonized art — ZERO portrait, ZERO black cut, ZERO narration!) + Real
  # Additive Pixel-VFX 6-Orb Surge!
  #-----------------------------------------------------------------------------
  def self.kestrel_gauntlet_shatter(route: :normal, from_white: false)
    return if !defined?(Viewport) || !defined?(Sprite)
    pbSEPlay("PF_K5_Memory_Fracture", 100, 92) rescue (pbSEPlay("Battle damage super", 100, 85) rescue nil)
    # Rejuvenation full-screen CG rule: strictly NO portrait window over full-screen art!
    Prismfall::Portrait.new_conversation if defined?(Prismfall::Portrait) && Prismfall::Portrait.respond_to?(:new_conversation)
    lines = if route == :ruin
              [
                "Kestrel: Even through all the ash you left behind... I still see the kid who split a kelp bun with me on Ferrow's dock!",
                "Kestrel: If Voss's gauntlet is the only shield left for this city... THEN BREAK IT OFF ME!"
              ]
            else
              [
                "Kestrel: Every time we cross paths, I still see the kid who split a cold kelp bun with me on Ferrow's dock!",
                "Kestrel: If Voss's iron is the last thing standing between us... THEN HELP ME SHATTER IT!"
              ]
            end

    has_cg = pbResolveBitmap("Graphics/Pictures/pf_kestrel_gauntlet_shatter")
    if !has_cg
      if defined?(pbMessage)
        lines.each { |ln| pbMessage(_INTL("{1}", ln)) }
      end
      return
    end

    w = Graphics.width
    h = Graphics.height
    vp = Viewport.new(0, 0, w, h)
    vp.z = 99_960
    bg    = Sprite.new(vp)
    pic   = Sprite.new(vp)
    orb_sp = []
    ring_sp = Sprite.new(vp)
    lit_sp  = Sprite.new(vp)
    flash = Sprite.new(vp)
    owned = []
    begin
      bg_b = Bitmap.new(w, h)
      bg_b.fill_rect(0, 0, w, h, Color.new(0, 0, 0, 255))
      owned << bg_b
      bg.bitmap = bg_b
      bg.opacity = 255

      bmp = RPG::Cache.picture("pf_kestrel_gauntlet_shatter")
      pic.bitmap = bmp
      pic.ox = bmp.width / 2
      pic.oy = bmp.height / 2
      pic.x  = w / 2
      pic.y  = h / 2
      base_z = [w.to_f / bmp.width, h.to_f / bmp.height].max
      pic.zoom_x = base_z
      pic.zoom_y = base_z
      pic.opacity = from_white ? 255 : 0

      core_bmp = pf_load_vfx_sheet("pf_vfx_beam_clash_core")
      ring_bmp = pf_load_vfx_sheet("pf_vfx_shockwave_ring")
      lit_bmp  = pf_load_vfx_sheet("pf_vfx_prism_lightning")

      ring_sp.blend_type = 1
      ring_sp.z = 12
      ring_sp.visible = false

      lit_sp.blend_type = 1
      lit_sp.z = 13
      lit_sp.visible = false

      fl_b = Bitmap.new(w, h)
      fl_b.fill_rect(0, 0, w, h, Color.new(255, 242, 212, 255))
      owned << fl_b
      flash.bitmap = fl_b
      flash.z = 20
      flash.opacity = from_white ? 255 : 0

      # Drop curtain right as CG is mounted behind the white flash (zero black cut!)
      if from_white && defined?(Prismfall::KestrelMemoryGauntlet) && Prismfall::KestrelMemoryGauntlet.respond_to?(:lower_curtain!)
        Prismfall::KestrelMemoryGauntlet.lower_curtain!
      end

      # Beat 1: Seamless flash-reveal (from Adv Anim #1) OR crisp fade-in onto full-screen art
      18.times do |i|
        if from_white
          flash.opacity = [255 - (i + 1) * 15, 0].max
        else
          pic.opacity = [(i + 1) * 15, 255].min
        end
        pic.x = (w / 2) + ((i < 10) ? ((i % 2 == 0) ? 3 : -3) : 0)
        Graphics.update
      end
      flash.opacity = 0
      pic.opacity = 255
      pic.x = w / 2
      18.times { Graphics.update }

      # Beat 2: Dialogue directly ON TOP of full-screen CG — ZERO portrait, ZERO black cut!
      if defined?(pbMessage)
        lines.each do |ln|
          Prismfall::Portrait.new_conversation if defined?(Prismfall::Portrait) && Prismfall::Portrait.respond_to?(:new_conversation)
          pbMessage(_INTL("{1}", ln))
        end
      end

      # Beat 3: SHOW, DON'T TELL (Zero narration, ZERO clunky fill_rect squares!)
      # Real additive pixel flare sprites ignite sequentially over the 6 painted Mega
      # orbs on the CG, converge onto the exploding gauntlet, and blow out to warm white!
      gauntlet_x = 304
      gauntlet_y = 194
      orb_pts = [
        [332, 134], [360,  98], [396,  84],
        [442, 102], [468, 142], [472, 192]
      ]
      orb_pts.each do |ox, oy|
        sp = Sprite.new(vp)
        sp.bitmap = core_bmp if core_bmp
        sp.blend_type = 1
        sp.x = ox
        sp.y = oy
        sp.z = 11
        sp.visible = false
        orb_sp << sp
      end

      chime_se  = (FileTest.respond_to?(:audio_exist?) && FileTest.audio_exist?("Audio/SE/Ring Glass Harmonic")) ? "Ring Glass Harmonic" : "Flash"
      charge_se = (FileTest.respond_to?(:audio_exist?) && FileTest.audio_exist?("Audio/SE/Beam charge")) ? "Beam charge" : "Flash"
      burst_se  = (FileTest.respond_to?(:audio_exist?) && FileTest.audio_exist?("Audio/SE/Glass Shatter Burst")) ? "Glass Shatter Burst" : "Battle damage super"

      fl_b.fill_rect(0, 0, w, h, Color.new(255, 236, 200, 255))
      64.times do |f|
        if f <= 30 && (f % 6 == 0)
          idx = f / 6
          pbSEPlay(chime_se, 88, 86 + idx * 11) rescue nil
        end
        pbSEPlay(charge_se, 95, 106) rescue nil if f == 34
        pbSEPlay(burst_se, 100, 92) rescue nil if f == 48

        # Gentle zoom-punch + intensifying shake toward the shattering gauntlet
        zt = f / 63.0
        pic.zoom_x = base_z * (1.0 + 0.08 * zt)
        pic.zoom_y = base_z * (1.0 + 0.08 * zt)
        if f >= 30
          amp = (f >= 46) ? 6 : ((f >= 38) ? 4 : 2)
          pic.x = (w / 2) + ((f % 2 == 0) ? amp : -amp)
          pic.y = (h / 2) + ((f % 3 == 0) ? (amp / 2) : -(amp / 2))
        end

        orb_sp.each_with_index do |sp, idx|
          start_f = idx * 6
          next if !core_bmp || f < start_f
          age = f - start_f
          sp.visible = true
          pf_set_vfx_cell(sp, core_bmp, 4, 2, (age / 3))
          if f < 34
            sp.x = orb_pts[idx][0]
            sp.y = orb_pts[idx][1]
            sc = 0.42 + (age % 6) * 0.04
            sp.zoom_x = sc
            sp.zoom_y = sc
            sp.opacity = [140 + age * 12, 235].min
          else
            # Converge cleanly into the shattering gauntlet!
            ct = [(f - 34) / 14.0, 1.0].min
            ce = ct * ct
            sp.x = (orb_pts[idx][0] + (gauntlet_x - orb_pts[idx][0]) * ce).round
            sp.y = (orb_pts[idx][1] + (gauntlet_y - orb_pts[idx][1]) * ce).round
            sc = 0.55 + ct * 0.40
            sp.zoom_x = sc
            sp.zoom_y = sc
            sp.opacity = (f < 52) ? 245 : [245 - (f - 52) * 20, 0].max
          end
        end

        if lit_bmp && f >= 36
          lit_sp.bitmap = lit_bmp
          pf_set_vfx_cell(lit_sp, lit_bmp, 4, 2, ((f - 36) / 3))
          lit_sp.x = gauntlet_x
          lit_sp.y = gauntlet_y
          lit_sp.zoom_x = 1.40 + (f - 36) * 0.03
          lit_sp.zoom_y = 1.40 + (f - 36) * 0.03
          lit_sp.opacity = 225
          lit_sp.visible = true
        end

        if ring_bmp && f >= 42
          rf = f - 42
          ring_sp.bitmap = ring_bmp
          pf_set_vfx_cell(ring_sp, ring_bmp, 4, 2, (rf / 3))
          ring_sp.x = gauntlet_x
          ring_sp.y = gauntlet_y
          ring_sp.zoom_x = 0.85 + rf * 0.09
          ring_sp.zoom_y = 0.85 + rf * 0.09
          ring_sp.opacity = [245 - rf * 8, 0].max
          ring_sp.visible = true
        end

        if f >= 46
          flash.opacity = [((f - 45) * 15), 255].min
        end
        Graphics.update
      end
      if defined?(Prismfall::KestrelMemoryGauntlet) && Prismfall::KestrelMemoryGauntlet.respond_to?(:set_curtain_color!)
        Prismfall::KestrelMemoryGauntlet.set_curtain_color!(Color.new(255, 236, 200, 255))
      end
      2.times { Graphics.update }
    ensure
      orb_sp.each { |sp| sp.dispose if sp && !sp.disposed? }
      [bg, pic, ring_sp, lit_sp, flash].each { |sp| sp.dispose if sp && !sp.disposed? }
      owned.each { |b| b.dispose if b && !b.disposed? }
      vp.dispose if vp && !vp.disposed?
    end
  end

  #-----------------------------------------------------------------------------
  # ADVANCED ANIMATION #2 (Post-CG Unbound Blade Awakening -> Real VS Cut-In):
  # Picks up seamlessly from Shatter CG's blinding flash (ZERO black cut, ZERO
  # odd zoomed chibi, ZERO flat solid-orange rectangle!):
  #   Beat A (f = 0..53):  pf_kestrel_anim2_shatter — explosive impact frame as
  #                        Voss's iron gauntlet violently shatters off Kestrel's
  #                        right arm in flying gears/plates against the Total
  #                        Solar Eclipse + real additive pf_vfx_glass_shards &
  #                        pf_vfx_beam_clash_core bursts!
  #   Beat B (f = 54..117): Blinding crimson-gold cut -> pf_kestrel_anim2_unbound
  #                        — heroic commanding zoom-out revealing bare-wristed
  #                        Unbound Blade Kestrel beneath the colossal burning
  #                        Total Solar Eclipse & 6 orbiting Mega orbs + real
  #                        additive pf_vfx_ruin_gold_aura & shockwave_ring!
  #   Handoff: Captures live blazing Unbound Awakening frame onto the curtain so
  #            the retriggered REAL B2W2 PrismfallVS Cut-In (:RIVAL_KESTREL_OVERDRIVE
  #            "UNBOUND BLADE") slashes STRAIGHT across it!
  #-----------------------------------------------------------------------------
  def self.kestrel_overdrive_anim_2(route: :normal)
    if defined?(Prismfall::AdvancedAnimations) && Prismfall::AdvancedAnimations.respond_to?(:play_k5_overdrive_anim_2)
      return Prismfall::AdvancedAnimations.play_k5_overdrive_anim_2(route: route)
    end
    return if !defined?(Viewport) || !defined?(Sprite) || !defined?(Bitmap)
    w = Graphics.width
    h = Graphics.height
    vp = Viewport.new(0, 0, w, h)
    vp.z = 100_040

    plate  = Sprite.new(vp)
    vfx_1  = Sprite.new(vp)
    vfx_2  = Sprite.new(vp)
    bars   = Sprite.new(vp)
    flash  = Sprite.new(vp)
    owned  = []

    begin
      bmp_a = pf_load_picture_safe("pf_kestrel_anim2_shatter") || pf_load_eclipse_backdrop
      bmp_b = pf_load_picture_safe("pf_kestrel_anim2_unbound") || bmp_a

      if bmp_a
        plate.bitmap = bmp_a
        plate.ox = bmp_a.width / 2
        plate.oy = bmp_a.height / 2
        plate.x  = w / 2
        plate.y  = h / 2
        base_za  = [w.to_f / bmp_a.width, h.to_f / bmp_a.height].max
        plate.zoom_x = base_za * 1.15
        plate.zoom_y = base_za * 1.15
      else
        fb = Bitmap.new(w, h)
        fb.fill_rect(0, 0, w, h, Color.new(20, 8, 30, 255))
        owned << fb
        plate.bitmap = fb
        base_za = 1.0
      end
      base_zb = bmp_b ? [w.to_f / bmp_b.width, h.to_f / bmp_b.height].max : 1.0
      plate.z = 1

      shard_bmp = pf_load_vfx_sheet("pf_vfx_glass_shards")
      core_bmp  = pf_load_vfx_sheet("pf_vfx_beam_clash_core")
      aura_bmp  = pf_load_vfx_sheet("pf_vfx_ruin_gold_aura")
      ring_bmp  = pf_load_vfx_sheet("pf_vfx_shockwave_ring")

      vfx_1.blend_type = 1
      vfx_1.z = 10
      vfx_1.visible = false

      vfx_2.blend_type = 1
      vfx_2.z = 12
      vfx_2.visible = false

      bar_bmp = Bitmap.new(w, h)
      pf_draw_letterbox(bar_bmp, w, h, 26)
      owned << bar_bmp
      bars.bitmap = bar_bmp
      bars.z = 24

      fl_bmp = Bitmap.new(w, h)
      fl_bmp.fill_rect(0, 0, w, h, Color.new(255, 236, 200, 255))
      owned << fl_bmp
      flash.bitmap = fl_bmp
      flash.opacity = 255
      flash.z = 30

      if defined?(Prismfall::KestrelMemoryGauntlet) && Prismfall::KestrelMemoryGauntlet.respond_to?(:lower_curtain!)
        Prismfall::KestrelMemoryGauntlet.lower_curtain!
      end

      pbSEPlay("PF_Mask_Crack", 100, 92) rescue (pbSEPlay("Glass Shatter Burst", 100, 92) rescue nil)

      total = 118
      total.times do |f|
        pbSEPlay("Void Eat Bass Implosion", 96, 98) rescue nil if f == 34
        pbSEPlay("Impact Hitstop Boom", 100, 98) rescue nil if f == 54
        pbSEPlay("PF_Badge_Chord_18", 94, 104) rescue nil if f == 56
        pbSEPlay("Field Shatter", 96, 94) rescue nil if f == 60

        if f < 54
          # BEAT A: Explosive Iron Gauntlet Shatter Frame (pf_kestrel_anim2_shatter)
          t = f / 53.0
          ease = 1.0 - ((1.0 - t) ** 3)
          zz = base_za * (1.16 - 0.12 * ease)
          plate.zoom_x = zz
          plate.zoom_y = zz
          plate.x = (w / 2) + (10 * (1.0 - ease)).round
          plate.y = h / 2
          plate.tone = (f < 8) ? Tone.new(90 - f * 10, 65 - f * 7, 35 - f * 4, 0) : Tone.new(0, 0, 0, 0)

          # Flying metallic/prismatic shard burst radiating off his shattering right wrist
          if shard_bmp && f < 46
            vfx_1.bitmap = shard_bmp
            pf_set_vfx_cell(vfx_1, shard_bmp, 4, 2, (f / 5))
            vfx_1.x = 124
            vfx_1.y = 214
            vfx_1.zoom_x = 1.65 + t * 1.45
            vfx_1.zoom_y = 1.65 + t * 1.45
            vfx_1.opacity = [240 - f * 4, 0].max
            vfx_1.visible = true
          else
            vfx_1.visible = false
          end

          if core_bmp && f < 32
            vfx_2.bitmap = core_bmp
            pf_set_vfx_cell(vfx_2, core_bmp, 4, 2, (f / 3))
            vfx_2.x = 122
            vfx_2.y = 216
            vfx_2.zoom_x = 1.15 + t * 0.85
            vfx_2.zoom_y = 1.15 + t * 0.85
            vfx_2.opacity = [225 - f * 7, 0].max
            vfx_2.visible = true
          else
            vfx_2.visible = false
          end

          shake_amp = (f < 14) ? 7 : ((f >= 42) ? 3 : 0)
        else
          # BEAT B: Unbound Blade Eclipse Awakening (pf_kestrel_anim2_unbound)
          if f == 54 && bmp_b
            plate.bitmap = bmp_b
            plate.ox = bmp_b.width / 2
            plate.oy = bmp_b.height / 2
          end
          bf = f - 54
          bt = bf / 63.0
          bease = 1.0 - ((1.0 - bt) ** 3)
          # Sweeping commanding zoom-out unveiling the colossal Total Solar Eclipse behind Kestrel!
          zz = base_zb * (1.18 - 0.18 * bease)
          plate.zoom_x = zz
          plate.zoom_y = zz
          plate.x = w / 2
          plate.y = (h / 2) + (8 * (1.0 - bease)).round
          plate.tone = (bf < 8) ? Tone.new(110 - bf * 14, 70 - bf * 9, 45 - bf * 5, 0) : Tone.new(0, 0, 0, 0)

          # Subtle golden-crimson eclipse aura & shockwave ripple (never washes out Kestrel!)
          if aura_bmp
            vfx_1.bitmap = aura_bmp
            pf_set_vfx_cell(vfx_1, aura_bmp, 4, 2, (bf / 5))
            vfx_1.x = w / 2
            vfx_1.y = (h * 0.44).to_i
            vfx_1.zoom_x = 2.05 - 0.15 * bease
            vfx_1.zoom_y = 2.05 - 0.15 * bease
            vfx_1.opacity = (bf < 14) ? (bf * 9) : 118
            vfx_1.visible = true
          else
            vfx_1.visible = false
          end

          if ring_bmp && bf < 36
            vfx_2.bitmap = ring_bmp
            pf_set_vfx_cell(vfx_2, ring_bmp, 4, 2, (bf / 4))
            vfx_2.x = w / 2
            vfx_2.y = (h * 0.34).to_i
            vfx_2.zoom_x = 1.05 + bf * 0.08
            vfx_2.zoom_y = 1.05 + bf * 0.08
            vfx_2.opacity = [235 - bf * 7, 0].max
            vfx_2.visible = true
          else
            vfx_2.visible = false
          end

          shake_amp = (bf < 12) ? 8 : 0
        end

        vp.ox = (shake_amp > 0) ? (((f % 2 == 0) ? 1 : -1) * shake_amp) : 0
        vp.oy = (shake_amp > 0) ? (((f % 3 == 0) ? 1 : -1) * (shake_amp / 2)) : 0

        if f < 14
          flash.opacity = [255 - (f + 1) * 19, 0].max
        elsif f >= 54 && f < 66
          fl_bmp.fill_rect(0, 0, w, h, Color.new(255, 208, 136, 255)) if f == 54
          flash.opacity = [235 - (f - 54) * 20, 0].max
        else
          flash.opacity = 0
        end
        Graphics.update
      end

      # Capture the LIVE blazing Unbound Blade Eclipse Awakening frame onto the curtain so
      # the retriggered B2W2 PrismfallVS lightning strikes directly across Kestrel's eclipse silhouette!
      if defined?(Prismfall::KestrelMemoryGauntlet) && Prismfall::KestrelMemoryGauntlet.respond_to?(:capture_live_curtain!)
        Prismfall::KestrelMemoryGauntlet.capture_live_curtain!
      end
      2.times { Graphics.update }
    ensure
      vp.ox = 0; vp.oy = 0
      [plate, vfx_1, vfx_2, bars, flash].each { |sp| sp.dispose if sp && !sp.disposed? }
      owned.each { |b| b.dispose if b && !b.disposed? }
      vp.dispose if vp && !vp.disposed?
    end
  end

  #-----------------------------------------------------------------------------
  # SEAMLESS PHASE 2 -> PHASE 3 CONTINUATION ("MORWEN RETURNS TO KESTREL"):
  # Rejuvenation Tiempa-style battle continuation (the battle refuses to end even
  # after all 6 Phase 2 Pokémon are knocked out — ZERO literal clockwork rewind!):
  #   Beat 1: Live full-color Eclipse Finalis arena stays up as Phase 2 Mega
  #           Gallade falls; Kestrel refuses to yield ("Not like this...").
  #   Beat 2: A golden spectral ribbon sweeps across the live arena — STANDARD
  #           Aegislash ("Morwen") flies back to Kestrel's side on its own with
  #           a resonant chime, glowing protective rings, and cry!
  #   Beat 3: Crisp 2-line exchange ("Morwen? You came back on your own..." ->
  #           "Then stand with me one last time, partner!") -> warm golden handoff
  #           directly into Stage 7 (2-Shield Bar Boss; Mega Evolves live into
  #           Eclipse Sovereign Aegislash the instant Shield Bar #1 breaks!).
  #-----------------------------------------------------------------------------
  def self.kestrel_aegislash_return_anim(route: :normal, from_snap: nil)
    return if !defined?(Viewport) || !defined?(Sprite) || !defined?(Bitmap)
    w = Graphics.width
    h = Graphics.height
    vp = Viewport.new(0, 0, w, h)
    vp.z = 100_040

    bg    = Sprite.new(vp)
    vfx   = Sprite.new(vp)
    mon   = Sprite.new(vp)
    flash = Sprite.new(vp)
    owned = []

    begin
      if from_snap && !from_snap.disposed?
        sb = Bitmap.new(from_snap.width, from_snap.height)
        sb.blt(0, 0, from_snap, from_snap.rect)
        owned << sb
        bg.bitmap = sb
      else
        bg_bmp = pf_load_eclipse_backdrop
        if bg_bmp
          bg.bitmap = bg_bmp
          bg.zoom_x = w.to_f / bg_bmp.width
          bg.zoom_y = h.to_f / bg_bmp.height
        else
          fb = Bitmap.new(w, h)
          fb.fill_rect(0, 0, w, h, Color.new(18, 12, 26, 255))
          owned << fb
          bg.bitmap = fb
        end
      end
      bg.z = 1

      vfx_bmp = Bitmap.new(w, h)
      owned << vfx_bmp
      vfx.bitmap = vfx_bmp
      vfx.z = 10

      # Standard Aegislash returns first using native animated 4x4 HGSS Follower sprite!
      # (Mega Evolves LIVE into Eclipse Sovereign on Shield Break #1!)
      aegi_is_follower = false
      aegi_bmp = if pbResolveBitmap("Graphics/Characters/Followers/AEGISLASH")
                   aegi_is_follower = true
                   (RPG::Cache.load_bitmap("Graphics/Characters/Followers/", "AEGISLASH") rescue nil)
                 elsif pbResolveBitmap("Graphics/Pokemon/Front/AEGISLASH")
                   (RPG::Cache.load_bitmap("Graphics/Pokemon/Front/", "AEGISLASH") rescue nil)
                 end
      aegi_cw = aegi_bmp ? (aegi_is_follower ? aegi_bmp.width / 4 : aegi_bmp.width) : 64
      aegi_ch = aegi_bmp ? (aegi_is_follower ? aegi_bmp.height / 4 : aegi_bmp.height) : 64
      if aegi_bmp
        mon.bitmap = aegi_bmp
        mon.src_rect.set(0, aegi_is_follower ? aegi_ch : 0, aegi_cw, aegi_ch)
        mon.ox = aegi_cw / 2
        mon.oy = aegi_ch / 2
        mon.x  = w + 64
        mon.y  = 48
        mon.zoom_x = aegi_is_follower ? 1.85 : ((aegi_cw <= 104) ? 1.50 : 1.0)
        mon.zoom_y = aegi_is_follower ? 1.85 : ((aegi_ch <= 104) ? 1.50 : 1.0)
        mon.z  = 14
        mon.opacity = 0
      else
        mon.visible = false
      end

      fl_bmp = Bitmap.new(w, h)
      fl_bmp.fill_rect(0, 0, w, h, Color.new(255, 236, 172, 255))
      owned << fl_bmp
      flash.bitmap = fl_bmp
      flash.opacity = 0
      flash.z = 25

      if defined?(Prismfall::KestrelMemoryGauntlet) && Prismfall::KestrelMemoryGauntlet.respond_to?(:lower_curtain!)
        Prismfall::KestrelMemoryGauntlet.lower_curtain!
      end

      #-------------------------------------------------------------------------
      # BEAT 1 (Battle Refuses to End! Full-color live arena stays up!)
      #-------------------------------------------------------------------------
      pbSEPlay("Heartbeat Sub-Pulse", 92, 96) rescue nil
      18.times do |f|
        vfx_bmp.clear
        # Soft amber-violet embers drifting upward across the live battlefield
        14.times do |m|
          mt = ((f * 2 + m * 9) % 36) / 36.0
          mx = ((m * 41 + f * 2) % w)
          my = h - (mt * h * 0.65).round
          ma = ((1.0 - mt) * 185).to_i
          col = m.even? ? Color.new(255, 206, 108, ma) : Color.new(206, 118, 255, ma)
          vfx_bmp.fill_rect(mx - 1, my - 3, 3, 6, col)
        end
        Graphics.update
      end

      if defined?(pbMessage)
        Prismfall::Portrait.new_conversation if defined?(Prismfall::Portrait) && Prismfall::Portrait.respond_to?(:new_conversation)
        vp.z = 99_960
        refusal = if route == :ruin
                    [
                      "Kestrel: ...No. My knees aren't hitting the stone yet.",
                      "Kestrel: I'm not letting you cross this gate while there's still breath in my lungs!"
                    ]
                  else
                    [
                      "Kestrel: ...No. My knees aren't hitting the stone yet.",
                      "Kestrel: Not while there's still breath in my lungs!"
                    ]
                  end
        refusal.each do |ln|
          Prismfall::Portrait.new_conversation if defined?(Prismfall::Portrait) && Prismfall::Portrait.respond_to?(:new_conversation)
          pbMessage(_INTL("{1}", ln))
        end
        vp.z = 100_040
      end

      #-------------------------------------------------------------------------
      # BEAT 2 (Standard Aegislash "Morwen" Flies Back to Kestrel's Side!)
      #-------------------------------------------------------------------------
      pbSEPlay("PF_Bell_Break", 95, 106) rescue (pbSEPlay("Ring Glass Harmonic", 95, 110) rescue nil)

      target_x = (w * 0.66).to_i
      target_y = 152
      trail = []

      74.times do |f|
        if f == 34
          Pokemon.play_cry(:AEGISLASH) if defined?(Pokemon) && Pokemon.respond_to?(:play_cry)
          pbSEPlay("Ace Eye-Flash Zing", 92, 108) rescue nil
        end

        vfx_bmp.clear

        # Sweeping golden arc from upper-right sky gliding down beside Kestrel
        t_fly = [f / 34.0, 1.0].min
        ease  = 1.0 - ((1.0 - t_fly) ** 3)
        cur_x = ((w + 56) + (target_x - (w + 56)) * ease).round
        arc_y = -Math.sin(t_fly * Math::PI) * 42.0
        cur_y = (52 + (target_y - 52) * ease + arc_y).round
        cur_y += (Math.sin((f - 34) * 0.22) * 3.0).round if f >= 34

        if f <= 42
          trail << [cur_x, cur_y, f]
          trail.shift if trail.length > 16
        end

        # Glowing golden-violet ribbon comet trail behind Morwen as it swoops back
        trail.each_with_index do |(tx, ty, _tf), idx|
          ratio = (idx + 1).to_f / [trail.length, 1].max
          fade  = (f <= 36) ? 1.0 : [1.0 - (f - 36) / 24.0, 0.0].max
          ta = (ratio * 210 * fade).to_i
          next if ta <= 0
          rad = (4 + ratio * 10).round
          vfx_bmp.fill_rect(tx - rad, ty - rad / 2, rad * 2, rad, Color.new(255, 206, 92, ta))
          vfx_bmp.fill_rect(tx - rad / 2, ty - 2, rad, 4, Color.new(255, 248, 224, ta))
        end

        # Protective golden aura rings pulsing cleanly when Morwen halts beside Kestrel
        if f >= 34
          [34, 46].each_with_index do |t0, idx|
            rf = f - t0
            next if rf < 0 || rf > 28
            rad = 18 + rf * 8
            ra  = [230 - rf * 8, 0].max
            col = idx.even? ? Color.new(255, 218, 104, ra) : Color.new(198, 132, 255, ra)
            32.times do |k|
              ang = k * Math::PI * 2.0 / 32.0
              rx = target_x + (Math.cos(ang) * rad).round
              ry = target_y + (Math.sin(ang) * rad * 0.52).round
              vfx_bmp.fill_rect(rx - 2, ry - 2, 5, 5, col)
            end
          end
        end

        # Soft rising golden motes around Morwen & Kestrel
        12.times do |m|
          mt = ((f * 2 + m * 11) % 38) / 38.0
          mx = target_x + ((m - 5.5) * 14).round
          my = target_y + 38 - (mt * 88).round
          ma = ((1.0 - mt) * 200).to_i
          vfx_bmp.fill_rect(mx - 1, my - 3, 3, 6, Color.new(255, 224, 128, ma))
        end

        if mon.visible
          if aegi_is_follower
            # Row 1 (:left) while swooping in from upper right; snaps to Row 0 (:down) upon halting beside Kestrel!
            a_row = (f < 34) ? 1 : 0
            a_col = (f / 5) % 4
            mon.src_rect.set(a_col * aegi_cw, a_row * aegi_ch, aegi_cw, aegi_ch)
          end
          mon.x = cur_x
          mon.y = cur_y
          mon.opacity = [(f * 16), 255].min
          mon.tone = (f >= 32 && f < 40) ? Tone.new(220, 190, 110, 0) : Tone.new(0, 0, 0, 0)
        end

        flash.opacity = (f >= 34 && f < 42) ? [175 - (f - 34) * 22, 0].max : 0
        Graphics.update
      end

      #-------------------------------------------------------------------------
      # BEAT 3: Crisp 2-line beat -> seamless handoff into Stage 7 (3 Shields)!
      #-------------------------------------------------------------------------
      if defined?(pbMessage)
        Prismfall::Portrait.new_conversation if defined?(Prismfall::Portrait) && Prismfall::Portrait.respond_to?(:new_conversation)
        vp.z = 99_960
        spoken = if route == :ruin
                   [
                     "Kestrel: ...Morwen? You broke out of your ball on your own to hold these gates...",
                     "Kestrel: Then stand beside me—one last stand!"
                   ]
                 else
                   [
                     "Kestrel: ...Morwen? You broke out of your ball on your own...",
                     "Kestrel: ...Heh. Alright then, partner. One last stand—together!"
                   ]
                 end
        spoken.each do |ln|
          Prismfall::Portrait.new_conversation if defined?(Prismfall::Portrait) && Prismfall::Portrait.respond_to?(:new_conversation)
          pbMessage(_INTL("{1}", ln))
        end
        vp.z = 100_040
      end

      12.times do |f|
        flash.opacity = [(f + 1) * 22, 255].min
        Graphics.update
      end
      Prismfall::KestrelMemoryGauntlet.set_curtain_color!(Color.new(255, 236, 172, 255)) if defined?(Prismfall::KestrelMemoryGauntlet) && Prismfall::KestrelMemoryGauntlet.respond_to?(:set_curtain_color!)
      2.times { Graphics.update }
    ensure
      vp.ox = 0; vp.oy = 0
      [bg, vfx, mon, flash].each { |sp| sp.dispose if sp && !sp.disposed? }
      owned.each { |b| b.dispose if b && !b.disposed? }
      vp.dispose if vp && !vp.disposed?
    end
  end

  # Backwards-compatible aliases for harness/caller scripts
  def self.kestrel_tiempa_rewind_anim(route: :normal, from_snap: nil)
    kestrel_aegislash_return_anim(route: route, from_snap: from_snap)
  end

  def self.aegislash_stage_entry_anim(route: :normal, from_snap: nil)
    kestrel_aegislash_return_anim(route: route, from_snap: from_snap)
  end

  #-----------------------------------------------------------------------------
  # PHASE 3 CLOSING ANIMATION (Eclipse Sovereign Aura Dissipation -> Map 485):
  # When Morwen's final bar breaks, its golden-violet storm shatters into gentle
  # rising embers across Eclipse Finalis before fading softly back to the Crypts!
  #-----------------------------------------------------------------------------
  def self.kestrel_final_victory_anim(route: :normal, from_snap: nil)
    return if !defined?(Viewport) || !defined?(Sprite) || !defined?(Bitmap)
    w = Graphics.width
    h = Graphics.height
    vp = Viewport.new(0, 0, w, h)
    vp.z = 100_040

    bg    = Sprite.new(vp)
    vfx   = Sprite.new(vp)
    fade  = Sprite.new(vp)
    owned = []

    begin
      if from_snap && !from_snap.disposed?
        sb = Bitmap.new(from_snap.width, from_snap.height)
        sb.blt(0, 0, from_snap, from_snap.rect)
        owned << sb
        bg.bitmap = sb
      else
        fb = Bitmap.new(w, h)
        fb.fill_rect(0, 0, w, h, Color.new(16, 10, 24, 255))
        owned << fb
        bg.bitmap = fb
      end
      bg.z = 1

      vb = Bitmap.new(w, h)
      owned << vb
      vfx.bitmap = vb
      vfx.z = 10

      fdb = Bitmap.new(w, h)
      fdb.fill_rect(0, 0, w, h, Color.new(8, 6, 14, 255))
      owned << fdb
      fade.bitmap = fdb
      fade.opacity = 0
      fade.z = 20

      if defined?(Prismfall::KestrelMemoryGauntlet) && Prismfall::KestrelMemoryGauntlet.respond_to?(:lower_curtain!)
        Prismfall::KestrelMemoryGauntlet.lower_curtain!
      end

      pbBGMFade(1.2) rescue nil
      pbSEPlay("Ring Glass Harmonic", 92, 108) rescue nil

      cx = (w * 0.66).to_i
      cy = 152
      embers = 32.times.map do |k|
        {
          x: cx + ((k % 9) - 4) * 18 + (k % 3) * 5,
          y: cy + ((k % 5) - 2) * 14,
          vx: ((k % 7) - 3) * 0.45,
          vy: -(1.2 + (k % 4) * 0.55),
          col: (k % 2 == 0) ? Color.new(255, 224, 118, 255) : Color.new(212, 146, 255, 255)
        }
      end

      58.times do |f|
        vb.clear
        if f < 26
          rad = 16 + f * 10
          ra  = [230 - f * 9, 0].max
          32.times do |k|
            ang = k * Math::PI * 2.0 / 32.0
            rx = cx + (Math.cos(ang) * rad).round
            ry = cy + (Math.sin(ang) * rad * 0.55).round
            vb.fill_rect(rx - 2, ry - 2, 4, 4, Color.new(255, 226, 134, ra))
          end
        end
        embers.each do |em|
          em[:x] += em[:vx]
          em[:y] += em[:vy]
          ea = [(255 * (1.0 - f / 58.0)).round, 0].max
          vb.fill_rect(em[:x].round - 2, em[:y].round - 2, 4, 4,
                       Color.new(em[:col].red, em[:col].green, em[:col].blue, ea))
        end
        if f >= 34
          fade.opacity = [((f - 33) * 11), 255].min
        end
        Graphics.update
      end
      Prismfall::KestrelMemoryGauntlet.set_curtain_color!(Color.new(8, 6, 14, 255)) if defined?(Prismfall::KestrelMemoryGauntlet) && Prismfall::KestrelMemoryGauntlet.respond_to?(:set_curtain_color!)
      2.times { Graphics.update }
    ensure
      [bg, vfx, fade].each { |sp| sp.dispose if sp && !sp.disposed? }
      owned.each { |b| b.dispose if b && !b.disposed? }
      vp.dispose if vp && !vp.disposed?
    end
  end
end

module Prismfall
  module StoryCG
    # Plays a two-beat Story CG (`cg_<key>_a` -> `cg_<key>_b`, or single `cg_<key>`).
    # Press USE / BACK / ACTION after the initial fade to advance or skip cleanly.
    def self.play(key, caption: nil, se: nil, hold_frames: 95)
      base = key.to_s.start_with?("cg_") ? key.to_s : "cg_#{key}"
      a = pbResolveBitmap("Graphics/Pictures/#{base}_a") ? "#{base}_a" : nil
      b = pbResolveBitmap("Graphics/Pictures/#{base}_b") ? "#{base}_b" : nil
      frames = [a, b].compact
      frames = [base] if frames.empty? && pbResolveBitmap("Graphics/Pictures/#{base}")
      return false if frames.empty?

      pbSEPlay(se, 90, 100) rescue nil if se
      play_sequence(frames, hold_frames: hold_frames)
      pbMessage(_INTL(caption)) if caption && !caption.empty? && defined?(pbMessage)
      return true
    end

    def self.play_raw(picture_name, hold_frames: 80)
      return false if !pbResolveBitmap("Graphics/Pictures/#{picture_name}")
      play_sequence([picture_name], hold_frames: hold_frames)
      return true
    end

    def self.play_sequence(names, hold_frames: 90)
      return if !defined?(Viewport) || !defined?(Sprite)
      vp = Viewport.new(0, 0, Graphics.width, Graphics.height)
      vp.z = 99_960
      bg = Sprite.new(vp)
      bg.bitmap = Bitmap.new(Graphics.width, Graphics.height)
      bg.bitmap.fill_rect(0, 0, Graphics.width, Graphics.height, Color.new(0, 0, 0, 255))
      bg.opacity = 0
      pic = Sprite.new(vp)
      pic.opacity = 0
      begin
        16.times do |i|
          bg.opacity = [(i + 1) * 16, 255].min
          Graphics.update
        end
        names.each_with_index do |nm, idx|
          bmp = RPG::Cache.picture(nm)
          pic.bitmap = bmp
          pic.zoom_x = Graphics.width.to_f / bmp.width if bmp.width > 0
          pic.zoom_y = Graphics.height.to_f / bmp.height if bmp.height > 0
          if idx == 0
            16.times do |i|
              pic.opacity = [(i + 1) * 16, 255].min
              Graphics.update
            end
          else
            pic.opacity = 255
          end
          skipped = false
          hold_frames.times do
            Graphics.update
            Input.update if defined?(Input)
            if defined?(Input) && (Input.trigger?(Input::USE) || Input.trigger?(Input::BACK) || Input.trigger?(Input::ACTION))
              skipped = true
              break
            end
          end
          break if skipped && idx == names.length - 1
        end
        16.times do |i|
          val = [255 - (i + 1) * 16, 0].max
          pic.opacity = val
          bg.opacity = val
          Graphics.update
        end
      ensure
        bg.bitmap.dispose if bg.bitmap && !bg.bitmap.disposed?
        bg.dispose
        pic.dispose
        vp.dispose
      end
    end

    CHAPTER_CGS = {
      0  => "cg_ch00_dovetail_letter",
      1  => "cg_ch01_glassed_orchard",
      2  => "cg_ch02_saltmere_breakwater",
      3  => "cg_ch03_loomhouse_confession",
      4  => "cg_ch04_ebb_stopped",
      5  => "cg_ch05_valen_glove_off",
      6  => "cg_ch06_ossuary_skull_door",
      7  => "cg_ch07_quiet_ward_cots",
      8  => "cg_ch08_hearthguild_chestnuts",
      9  => "cg_ch09_rowan_unmasked",
      10 => "cg_ch10_bride_tree_plate",
      11 => "cg_ch11_kyogre_harbour",
      12 => "cg_ch12_larch_broadcast",
      13 => "cg_ch13_five_year_old_self",
      14 => "cg_ch14_badge_case_lining",
      15 => "cg_ch15_morwen_nursery_echo",
      16 => "cg_ch16_wenlow_doorway",
      17 => "cg_ch17_aurelia_sun_court",
      18 => "cg_ch18_hymn_of_return",
      19 => "cg_ch19_draco_brazier_oath",
      20 => "cg_ch20_valen_audience",
      21 => "cg_ch21_arceus_eighteen_plates",
      22 => "cg_pg_zygarde_memorial"
    }.freeze

    def self.play_for_chapter(ch, hold_frames: 85)
      key = CHAPTER_CGS[ch.to_i]
      return false if !key
      return play(key, hold_frames: hold_frames)
    end
  end
end

def pf_story_cg(key, caption: nil, se: nil, hold_frames: 90)
  return Prismfall::StoryCG.play(key, caption: caption, se: se, hold_frames: hold_frames)
end

# Hook pf_chapter_card to show the matching Story CG plate seamlessly once per chapter
if defined?(pf_chapter_card)
  alias pf_orig_chapter_card_for_cg pf_chapter_card unless defined?(pf_orig_chapter_card_for_cg)
  # (2026-12-15, Claude) keywords pass through as keywords: the card's own signature is (id = nil, force: false,
  # **opts), and in Ruby 3 a `force: true` collected into *args arrived as a second positional Hash
  # (ArgumentError). A Symbol card (:RUIN, :PROLOGUE) has no chapter plate: it used to raise on ch.to_i.
  def pf_chapter_card(ch = nil, *args, **kw)
    res = pf_orig_chapter_card_for_cg(ch, *args, **kw)
    n = (ch.nil? || ch.is_a?(Integer)) ? ch.to_i : nil
    if n && Prismfall::StoryCG::CHAPTER_CGS.key?(n)
      Prismfall::StoryCG.play_for_chapter(n, hold_frames: 85) rescue nil
    end
    return res
  end
end

# GO_LIVE_WIRE In-Battle Warning Hook (Ch5 Rook Live-Wire Substation Hazard)
# When fighting Rook during Ch5/Ch6 substation outage, warns the player before an overcharged busbar discharge.
if defined?(EventHandlers)
  EventHandlers.add(:on_start_battle, :prismfall_go_live_wire_warning,
    proc {
      next if !$game_map || !defined?(Prismfall)
      # Triggers only inside the Lumen Substation live-wire maps when Rook's live-wire switch/flag is active
      if defined?(pfm?) && (pfm?(:ch5_live_wire_armed) rescue false) && !(pfm?(:ch5_live_wire_warned) rescue false)
        pfm_set(:ch5_live_wire_warned) if defined?(pfm_set)
        pbMessage(_INTL("\\pf[ROOK,panic]Rook: HANDS OFF THE BUSBAR! The capacitor bank's live — let your Pokémon ground it, NOT your bare hand!")) if defined?(pbMessage)
      end
    }
  )
end

