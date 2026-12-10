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

  #-----------------------------------------------------------------------------
  # ADVANCED ANIMATION #1 (Rejuv V14 Damien/Nim-inspired pre-CG spectacle):
  # Plays directly off Stage 1E's live battleground snapshot (ZERO black cut!):
  #   - Widescreen letterbox slams in as camera punches tight onto Eclipse Finalis
  #   - Animated Kestrel (`act_ch19_kestrel_shield`) braces/kneels under Voss's
  #     overloading Meridian Resonance Gauntlet while floor lightning cracks out
  #   - Six colored Mega-Resonance Poké Balls burst free & whip into a 3D depth-
  #     sorted accelerating orbital vortex around Kestrel with comet trails
  #   - Converging prismatic pillar surges to peak whiteout -> hands off seamlessly
  #     to the Full-Screen Shatter CG (ZERO black frame!).
  #-----------------------------------------------------------------------------
  def self.kestrel_overdrive_anim_1(route: :normal, from_snap: nil)
    return if !defined?(Viewport) || !defined?(Sprite) || !defined?(Bitmap)
    w = Graphics.width
    h = Graphics.height
    vp = Viewport.new(0, 0, w, h)
    vp.z = 100_040

    bg      = Sprite.new(vp)
    snap_sp = Sprite.new(vp)
    vfx_bk  = Sprite.new(vp)
    actor   = Sprite.new(vp)
    vfx_ft  = Sprite.new(vp)
    bars    = Sprite.new(vp)
    flash   = Sprite.new(vp)
    owned   = []

    begin
      # 1. Backdrop (Eclipse Finalis HD with dynamic camera zoom!)
      bg_bmp = pf_load_eclipse_backdrop
      if bg_bmp
        bg.bitmap = bg_bmp
        bg.ox = bg_bmp.width / 2
        bg.oy = bg_bmp.height / 2
        bg.x  = w / 2
        bg.y  = h / 2
        base_z = [w.to_f / bg_bmp.width, h.to_f / bg_bmp.height].max
        bg.zoom_x = base_z * 1.05
        bg.zoom_y = base_z * 1.05
        bg.tone   = Tone.new(-36, -42, -18, 25)
      else
        fb = Bitmap.new(w, h)
        fb.fill_rect(0, 0, w, h, Color.new(16, 10, 26, 255))
        owned << fb
        bg.bitmap = fb
        base_z = 1.0
      end
      bg.z = 1

      # 2. Frozen live Stage 1E battlefield snapshot (cloned safely so curtain can update freely)
      if from_snap && !from_snap.disposed?
        sb = Bitmap.new(from_snap.width, from_snap.height)
        sb.blt(0, 0, from_snap, from_snap.rect)
        owned << sb
        snap_sp.bitmap = sb
        snap_sp.z = 2
        snap_sp.opacity = 255
      else
        snap_sp.visible = false
      end

      # 3. Back VFX plane (behind Kestrel for 3D orbital depth!)
      bk_bmp = Bitmap.new(w, h)
      owned << bk_bmp
      vfx_bk.bitmap = bk_bmp
      vfx_bk.z = 5

      # 4. Animated Kestrel acting sprite (`act_ch19_kestrel_shield.png`: 4x4 of 64x64)
      act_bmp = pbResolveBitmap("Graphics/Characters/act_ch19_kestrel_shield") ?
                  (RPG::Cache.load_bitmap("Graphics/Characters/", "act_ch19_kestrel_shield") rescue nil) : nil
      if act_bmp
        cw = act_bmp.width / 4
        ch = act_bmp.height / 4
        actor.bitmap = act_bmp
        actor.src_rect.set(0, 0, cw, ch)
        actor.ox = cw / 2
        actor.oy = ch - 4
        actor.x  = w / 2
        actor.y  = (h * 0.72).to_i
        actor.zoom_x = 2.0
        actor.zoom_y = 2.0
        actor.opacity = 0
        actor.z = 10
      else
        actor.visible = false
      end

      # 5. Front VFX plane (in front of Kestrel!)
      ft_bmp = Bitmap.new(w, h)
      owned << ft_bmp
      vfx_ft.bitmap = ft_bmp
      vfx_ft.z = 15

      # 6. Widescreen cinematic letterbox bars
      bar_bmp = Bitmap.new(w, h)
      owned << bar_bmp
      bars.bitmap = bar_bmp
      bars.z = 22

      # 7. Flash plane
      fl_bmp = Bitmap.new(w, h)
      fl_bmp.fill_rect(0, 0, w, h, Color.new(255, 240, 210, 255))
      owned << fl_bmp
      flash.bitmap = fl_bmp
      flash.opacity = 0
      flash.z = 30

      if defined?(Prismfall::KestrelMemoryGauntlet) && Prismfall::KestrelMemoryGauntlet.respond_to?(:lower_curtain!)
        Prismfall::KestrelMemoryGauntlet.lower_curtain!
      end

      orbs = [
        { col: Color.new(178, 108, 255, 255), phase: 0.0 },
        { col: Color.new(255,  78,  86, 255), phase: Math::PI / 3.0 },
        { col: Color.new( 86, 206, 255, 255), phase: 2.0 * Math::PI / 3.0 },
        { col: Color.new(255, 224,  88, 255), phase: Math::PI },
        { col: Color.new(255, 118, 212, 255), phase: 4.0 * Math::PI / 3.0 },
        { col: Color.new( 92, 255, 194, 255), phase: 5.0 * Math::PI / 3.0 }
      ]

      pbSEPlay("Heartbeat Sub-Pulse", 95, 95) rescue nil
      pbSEPlay("Mirror Crack", 90, 96) rescue nil

      total = 148
      total.times do |f|
        # Key audio beats
        pbSEPlay("Glitch Tear Static", 85, 105) rescue nil if f == 22
        pbSEPlay("Beam charge", 95, 92) rescue nil if f == 44
        if f >= 58 && f <= 93 && ((f - 58) % 7 == 0)
          oi = (f - 58) / 7
          pbSEPlay("Ring Glass Harmonic", 88, 86 + oi * 10) rescue nil
        end
        pbSEPlay("Prism Arena Swell", 96, 104) rescue nil if f == 104
        pbSEPlay("Beam fire", 100, 95) rescue nil if f == 124

        # Crossfade from Stage 1E snapshot into Eclipse camera punch-in
        if f < 18
          k = f / 17.0
          snap_sp.opacity = ((1.0 - k) * 255).to_i if snap_sp.visible
          actor.opacity   = (k * 255).to_i if actor.visible
        else
          snap_sp.opacity = 0 if snap_sp.visible
          actor.opacity   = 255 if actor.visible
        end

        # Dynamic camera zoom in toward Kestrel (1.05x -> 1.44x) + shake
        cam_t = [f / 130.0, 1.0].min
        cam_ease = 1.0 - ((1.0 - cam_t) ** 2)
        if bg_bmp
          zz = base_z * (1.05 + 0.39 * cam_ease)
          bg.zoom_x = zz
          bg.zoom_y = zz
          bg.y = (h / 2) + (18 * cam_ease).round
        end

        shake_amp = if f >= 122 then 7
                    elsif f >= 94 then 4
                    elsif f >= 36 && f < 56 then 3
                    elsif f < 10 then 2
                    else 0
                    end
        sx = (shake_amp > 0) ? (((f % 2 == 0) ? 1 : -1) * shake_amp) : 0
        sy = (shake_amp > 0) ? (((f % 3 == 0) ? 1 : -1) * (shake_amp / 2)) : 0
        vp.ox = sx
        vp.oy = sy

        # Animate Kestrel acting frames across the overload arc
        if actor.visible && act_bmp
          cell = if f < 20 then 3          # Gauntlet raised forward
                 elsif f < 36 then 4       # Bracing / recoiling
                 elsif f < 56 then 5       # Straining as gauntlet sparks
                 elsif f < 78 then 6       # Kneeling crouched front
                 elsif f < 104 then 7      # Wide stance, gauntlet flaring
                 else 10                   # Full prismatic aura blazing!
                 end
          cw = act_bmp.width / 4
          ch = act_bmp.height / 4
          actor.src_rect.set((cell % 4) * cw, (cell / 4) * ch, cw, ch)
          az = 2.0 + 0.55 * cam_ease
          actor.zoom_x = az
          actor.zoom_y = az
          actor.x = (w / 2) + ((f >= 24 && f < 95 && f % 4 < 2) ? 2 : 0)
          actor.y = (h * 0.72).to_i + (14 * cam_ease).round
          if f >= 104
            pulse = 40 + ((f - 104) * 3)
            actor.tone = Tone.new([pulse, 165].min, [pulse * 0.7, 130].min, [pulse, 185].min, 0)
          elsif f >= 36 && (f % 8 < 2)
            actor.tone = Tone.new(120, 75, 145, 0)
          else
            actor.tone = Tone.new(0, 0, 0, 0)
          end
        end

        # Widescreen cinematic bars sliding in (0..16f)
        bar_h = [(f * 3), 40].min
        bar_bmp.clear
        if bar_h > 0
          bar_bmp.fill_rect(0, 0, w, bar_h, Color.new(6, 5, 12, 245))
          bar_bmp.fill_rect(0, bar_h - 2, w, 2, Color.new(255, 168, 76, 210))
          bar_bmp.fill_rect(0, h - bar_h, w, bar_h, Color.new(6, 5, 12, 245))
          bar_bmp.fill_rect(0, h - bar_h, w, 2, Color.new(255, 168, 76, 210))
        end

        bk_bmp.clear
        ft_bmp.clear
        kx = w / 2
        ky = (h * 0.58).to_i

        # Floor fracture lightning arcs crawling outward during overload (f = 20..136)
        if f >= 20
          bolt_n = (f >= 94) ? 5 : 3
          bolt_n.times do |bi|
            ang = ((bi * 67 + f * 7) % 360) * Math::PI / 180.0
            dist = 70 + ((f * 5 + bi * 43) % 135)
            tx = kx + (Math.cos(ang) * dist).round
            ty = ky + 28 + (Math.sin(ang) * dist * 0.42).round
            ocol = (bi.even?) ? Color.new(255, 164, 64, 210) : Color.new(206, 98, 255, 210)
            ccol = Color.new(255, 248, 224, 245)
            pf_draw_jagged_bolt(ft_bmp, kx, ky + 4, tx, ty, ocol, ccol, f + bi * 13, 10, 6)
          end
        end

        # Six Poké Balls bursting free into 3D depth-sorted orbital vortex (f = 58..138)
        if f >= 58
          vt = (f - 58) / 80.0
          ang_speed = 0.10 + vt * 0.28
          rad_x = (138.0 * (1.0 - vt * 0.68)).clamp(24.0, 148.0)
          rad_y = (34.0 + vt * 22.0)
          orbs.each_with_index do |orb, idx|
            next if f < 58 + idx * 7
            age = f - (58 + idx * 7)
            base_ang = orb[:phase] + age * ang_speed + (vt * vt * 7.5)
            # Draw 5-step fading pixel comet trail + orb core on back/front layer by sin(angle)
            5.downto(0) do |tr|
              a = base_ang - tr * 0.18
              ox = (kx + Math.cos(a) * rad_x).round
              oy = (ky - 6 + Math.sin(a) * rad_y - vt * 16).round
              front = Math.sin(a) >= 0
              target_bmp = front ? ft_bmp : bk_bmp
              c = orb[:col]
              if tr == 0
                sz = front ? 12 : 9
                target_bmp.fill_rect(ox - sz, oy - sz, sz * 2, sz * 2, Color.new(c.red, c.green, c.blue, 115))
                target_bmp.fill_rect(ox - (sz / 2), oy - (sz / 2), sz, sz, c)
                target_bmp.fill_rect(ox - 2, oy - 2, 5, 5, Color.new(255, 255, 255, 255))
              else
                ta = ((1.0 - tr / 6.0) * 165).to_i
                ts = [7 - tr, 2].max
                target_bmp.fill_rect(ox - ts / 2, oy - ts / 2, ts, ts, Color.new(c.red, c.green, c.blue, ta))
              end
            end
          end
        end

        # Expanding prismatic diamond shockwaves + rising eclipse pillar (f = 104..147)
        if f >= 104
          pt = (f - 104) / 43.0
          pw = (14 + pt * 130).round
          bk_bmp.fill_rect(kx - pw, 0, pw * 2, h, Color.new(255, 165, 72, (70 + pt * 120).to_i))
          bk_bmp.fill_rect(kx - (pw / 2), 0, pw, h, Color.new(255, 240, 210, (90 + pt * 145).to_i))
          [104, 114, 124].each_with_index do |t0, ridx|
            rf = f - t0
            next if rf < 0
            rr = 18 + rf * 13
            ra = [245 - rf * 10, 0].max
            next if ra <= 0
            rc = (ridx == 1) ? Color.new(212, 102, 255, ra) : Color.new(255, 198, 92, ra)
            36.times do |k|
              ang = k * Math::PI * 2.0 / 36.0
              rx = kx + (Math.cos(ang) * rr).round
              ry = ky + (Math.sin(ang) * rr * 0.52).round
              ft_bmp.fill_rect(rx - 2, ry - 2, 5, 5, rc)
            end
          end
        end

        # Peak converging whiteout (f = 128..147) -> holds white for seamless handoff to Shatter CG!
        if f >= 128
          flash.opacity = [((f - 127) * 14), 255].min
        elsif f < 6
          flash.opacity = [160 - f * 30, 0].max
        else
          flash.opacity = 0
        end
        Graphics.update
      end
      # Hand off directly at peak white (zero black blink!)
      Prismfall::KestrelMemoryGauntlet.set_curtain_color!(Color.new(255, 240, 210, 255)) if defined?(Prismfall::KestrelMemoryGauntlet) && Prismfall::KestrelMemoryGauntlet.respond_to?(:set_curtain_color!)
      2.times { Graphics.update }
    ensure
      vp.ox = 0; vp.oy = 0
      [bg, snap_sp, vfx_bk, actor, vfx_ft, bars, flash].each { |sp| sp.dispose if sp && !sp.disposed? }
      owned.each { |b| b.dispose if b && !b.disposed? }
      vp.dispose if vp && !vp.disposed?
    end
  end

  #-----------------------------------------------------------------------------
  # PIC TEXT: Full-Screen Gauntlet Shatter CG (dialogue directly on screen over
  # art — ZERO portrait, ZERO black cut, ZERO narration!) + 6-Orb Surge!
  #-----------------------------------------------------------------------------
  def self.kestrel_gauntlet_shatter(route: :normal, from_white: false)
    return if !defined?(Viewport) || !defined?(Sprite)
    pbSEPlay("PF_K5_Memory_Fracture", 100, 92) rescue (pbSEPlay("Battle damage super", 100, 85) rescue nil)
    # Rejuvenation full-screen CG rule: strictly NO portrait window over full-screen art!
    Prismfall::Portrait.new_conversation if defined?(Prismfall::Portrait) && Prismfall::Portrait.respond_to?(:new_conversation)
    lines = if route == :ruin
              [
                "Kestrel: Even after everything you burned... I still see the kid who shared half a kelp bun on the dock!",
                "Kestrel: If Voss's gauntlet is the only thing left that can stop you... THEN BREAK IT OFF ME!"
              ]
            else
              [
                "Kestrel: Every time I look at you, I still see the kid who shared half a kelp bun on the dock!",
                "Kestrel: If Voss's gauntlet is the only thing keeping me upright... BREAK IT OFF ME!"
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
    vfx   = Sprite.new(vp)
    flash = Sprite.new(vp)
    begin
      bg.bitmap = Bitmap.new(w, h)
      bg.bitmap.fill_rect(0, 0, w, h, Color.new(0, 0, 0, 255))
      bg.opacity = 255

      bmp = RPG::Cache.picture("pf_kestrel_gauntlet_shatter")
      pic.bitmap = bmp
      pic.zoom_x = w.to_f / bmp.width if bmp.width > 0
      pic.zoom_y = h.to_f / bmp.height if bmp.height > 0
      pic.opacity = from_white ? 255 : 0

      vfx.bitmap = Bitmap.new(w, h)
      vfx.z = 10
      flash.bitmap = Bitmap.new(w, h)
      flash.bitmap.fill_rect(0, 0, w, h, Color.new(255, 240, 210, 255))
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
        pic.x = (i < 10) ? ((i % 2 == 0) ? 3 : -3) : 0
        Graphics.update
      end
      flash.opacity = 0
      pic.opacity = 255
      pic.x = 0
      18.times { Graphics.update }

      # Beat 2: Dialogue directly ON TOP of full-screen CG — ZERO portrait, ZERO black cut!
      if defined?(pbMessage)
        lines.each do |ln|
          Prismfall::Portrait.new_conversation if defined?(Prismfall::Portrait) && Prismfall::Portrait.respond_to?(:new_conversation)
          pbMessage(_INTL("{1}", ln))
        end
      end

      # Beat 3: SHOW, DON'T TELL (Zero narration!) — All 6 Poké Balls / Mega Orbs ignite
      # sequentially in an arc above Kestrel, fire beams into his shattering gauntlet,
      # and detonate into blinding prismatic Mega-Resonance light!
      gauntlet_x = (w * 0.44).to_i
      gauntlet_y = (h * 0.50).to_i
      orbs = [
        { x: (w * 0.56).to_i, y: (h * 0.34).to_i, col: Color.new(175, 110, 255, 255) }, # Absol (Dark/Violet)
        { x: (w * 0.68).to_i, y: (h * 0.22).to_i, col: Color.new(255, 86, 86, 255)   }, # Scizor (Crimson)
        { x: (w * 0.77).to_i, y: (h * 0.21).to_i, col: Color.new(90, 210, 255, 255)  }, # Salamence (Sky/Dragon)
        { x: (w * 0.85).to_i, y: (h * 0.28).to_i, col: Color.new(255, 228, 92, 255)  }, # Alakazam (Psychic Gold)
        { x: (w * 0.90).to_i, y: (h * 0.40).to_i, col: Color.new(255, 126, 210, 255) }, # Mawile (Fairy Pink)
        { x: (w * 0.91).to_i, y: (h * 0.53).to_i, col: Color.new(96, 255, 198, 255)  }  # Gallade (Emerald Blade)
      ]
      chime_se  = (FileTest.respond_to?(:audio_exist?) && FileTest.audio_exist?("Audio/SE/Ring Glass Harmonic")) ? "Ring Glass Harmonic" : "Flash"
      charge_se = (FileTest.respond_to?(:audio_exist?) && FileTest.audio_exist?("Audio/SE/Beam charge")) ? "Beam charge" : "Flash"
      burst_se  = (FileTest.respond_to?(:audio_exist?) && FileTest.audio_exist?("Audio/SE/Glass Shatter Burst")) ? "Glass Shatter Burst" : "Battle damage super"

      flash.bitmap.fill_rect(0, 0, w, h, Color.new(255, 230, 255, 255))
      72.times do |f|
        if f <= 35 && (f % 7 == 0)
          idx = f / 7
          pbSEPlay(chime_se, 88, 86 + idx * 11) rescue nil
        end
        pbSEPlay(charge_se, 95, 105) rescue nil if f == 38
        pbSEPlay(burst_se, 100, 90) rescue nil if f == 56

        if f >= 34
          amp = (f >= 54) ? 7 : ((f >= 44) ? 4 : 2)
          pic.x = (f % 2 == 0) ? amp : -amp
          pic.y = (f % 3 == 0) ? (amp / 2) : -(amp / 2)
        end

        vfx.bitmap.clear
        orbs.each_with_index do |orb, idx|
          start_f = idx * 7
          next if f < start_f
          age = f - start_f
          pulse = 10 + ((age % 8) < 4 ? (age % 4) * 2 : (8 - (age % 8)) * 2)
          ox = orb[:x]
          oy = orb[:y]
          c  = orb[:col]
          vfx.bitmap.fill_rect(ox - pulse, oy - pulse, pulse * 2, pulse * 2, Color.new(c.red, c.green, c.blue, 95))
          vfx.bitmap.fill_rect(ox - 7, oy - 7, 14, 14, Color.new(c.red, c.green, c.blue, 215))
          vfx.bitmap.fill_rect(ox - 4, oy - 4, 8, 8, Color.new(255, 255, 255, 255))
          vfx.bitmap.fill_rect(ox - pulse - 6, oy - 1, (pulse + 6) * 2, 2, Color.new(255, 255, 255, 200))
          vfx.bitmap.fill_rect(ox - 1, oy - pulse - 6, 2, (pulse + 6) * 2, Color.new(255, 255, 255, 200))

          if f >= 36
            t_max = [(f - 36) / 14.0, 1.0].min
            22.times do |s|
              t = (s / 21.0) * t_max
              bx = (ox + (gauntlet_x - ox) * t).to_i
              by = (oy + (gauntlet_y - oy) * t).to_i
              vfx.bitmap.fill_rect(bx - 3, by - 3, 6, 6, Color.new(c.red, c.green, c.blue, 175))
              vfx.bitmap.fill_rect(bx - 1, by - 1, 3, 3, Color.new(255, 255, 255, 235))
            end
          end
        end

        if f >= 40
          [40, 48, 56].each_with_index do |t0, ridx|
            rf = f - t0
            next if rf < 0
            rad = 12 + rf * 14
            ra  = [255 - rf * 9, 0].max
            next if ra <= 0
            rc = ridx == 0 ? Color.new(255, 210, 96, ra) : Color.new(255, 96, 224, ra)
            40.times do |s|
              a = s * Math::PI * 2.0 / 40.0
              rx = (gauntlet_x + Math.cos(a) * rad).to_i
              ry = (gauntlet_y + Math.sin(a) * rad).to_i
              vfx.bitmap.fill_rect(rx - 3, ry - 3, 6, 6, rc)
            end
          end
        end

        if f >= 54
          flash.opacity = [((f - 53) * 15), 255].min
        end
        Graphics.update
      end
      Prismfall::KestrelMemoryGauntlet.set_curtain_color!(Color.new(255, 230, 255, 255)) if defined?(Prismfall::KestrelMemoryGauntlet) && Prismfall::KestrelMemoryGauntlet.respond_to?(:set_curtain_color!)
      2.times { Graphics.update }
    ensure
      [bg, vfx, flash].each do |sp|
        if sp && !sp.disposed?
          sp.bitmap.dispose if sp.bitmap && !sp.bitmap.disposed?
          sp.dispose
        end
      end
      pic.dispose if pic && !pic.disposed?
      vp.dispose if vp && !vp.disposed?
    end
  end

  #-----------------------------------------------------------------------------
  # ADVANCED ANIMATION #2 (Post-CG Resonance Overdrive Awakening -> Real VS Cut-In):
  # Picks up seamlessly from Shatter CG's blinding white flash (ZERO black cut!):
  #   - Voss's iron Resonance Gauntlet shards scatter in slow-motion physics arcs
  #   - Bare-wristed Kestrel rises in blazing Eclipse Finalis stormlight
  #   - A rotating 6-point Mega-Resonance Hexagram locks around the burning solar
  #     eclipse and slams a colossal prism pillar straight into the arena floor
  #   - Surges to blinding crimson-white curtain -> hands STRAIGHT into the REAL
  #     retriggered full-screen B2W2 PrismfallVS Battle Cut-In (:RIVAL_KESTREL_OVERDRIVE
  #     "UNBOUND BLADE" / Kestrel with intense battle-damaged Overdrive VS art!).
  #-----------------------------------------------------------------------------
  def self.kestrel_overdrive_anim_2(route: :normal)
    return if !defined?(Viewport) || !defined?(Sprite) || !defined?(Bitmap)
    w = Graphics.width
    h = Graphics.height
    vp = Viewport.new(0, 0, w, h)
    vp.z = 100_040

    bg      = Sprite.new(vp)
    vfx_bk  = Sprite.new(vp)
    actor   = Sprite.new(vp)
    vfx_ft  = Sprite.new(vp)
    bars    = Sprite.new(vp)
    flash   = Sprite.new(vp)
    owned   = []

    begin
      bg_bmp = pf_load_eclipse_backdrop
      if bg_bmp
        bg.bitmap = bg_bmp
        bg.ox = bg_bmp.width / 2
        bg.oy = bg_bmp.height / 2
        bg.x  = w / 2
        bg.y  = h / 2
        base_z = [w.to_f / bg_bmp.width, h.to_f / bg_bmp.height].max
        bg.zoom_x = base_z * 1.45
        bg.zoom_y = base_z * 1.45
      else
        fb = Bitmap.new(w, h)
        fb.fill_rect(0, 0, w, h, Color.new(20, 8, 30, 255))
        owned << fb
        bg.bitmap = fb
        base_z = 1.0
      end
      bg.z = 1

      bk_bmp = Bitmap.new(w, h)
      owned << bk_bmp
      vfx_bk.bitmap = bk_bmp
      vfx_bk.z = 5

      act_bmp = pbResolveBitmap("Graphics/Characters/act_ch19_kestrel_shield") ?
                  (RPG::Cache.load_bitmap("Graphics/Characters/", "act_ch19_kestrel_shield") rescue nil) : nil
      if act_bmp
        cw = act_bmp.width / 4
        ch = act_bmp.height / 4
        actor.bitmap = act_bmp
        actor.src_rect.set(2 * cw, 2 * ch, cw, ch)
        actor.ox = cw / 2
        actor.oy = ch - 4
        actor.x  = w / 2
        actor.y  = (h * 0.74).to_i
        actor.zoom_x = 2.45
        actor.zoom_y = 2.45
        actor.z = 10
      else
        actor.visible = false
      end

      ft_bmp = Bitmap.new(w, h)
      owned << ft_bmp
      vfx_ft.bitmap = ft_bmp
      vfx_ft.z = 15

      bar_bmp = Bitmap.new(w, h)
      bar_bmp.fill_rect(0, 0, w, 36, Color.new(6, 5, 12, 245))
      bar_bmp.fill_rect(0, 34, w, 2, Color.new(255, 172, 78, 220))
      bar_bmp.fill_rect(0, h - 36, w, 36, Color.new(6, 5, 12, 245))
      bar_bmp.fill_rect(0, h - 36, w, 2, Color.new(255, 172, 78, 220))
      owned << bar_bmp
      bars.bitmap = bar_bmp
      bars.z = 24

      fl_bmp = Bitmap.new(w, h)
      fl_bmp.fill_rect(0, 0, w, h, Color.new(255, 230, 255, 255))
      owned << fl_bmp
      flash.bitmap = fl_bmp
      flash.opacity = 255
      flash.z = 30

      if defined?(Prismfall::KestrelMemoryGauntlet) && Prismfall::KestrelMemoryGauntlet.respond_to?(:lower_curtain!)
        Prismfall::KestrelMemoryGauntlet.lower_curtain!
      end

      shards = 14.times.map do |k|
        ang = -Math::PI * 0.92 + (k / 13.0) * (Math::PI * 0.84)
        spd = 2.6 + (k % 5) * 1.15
        {
          x: (w / 2).to_f + ((k % 3) - 1) * 8,
          y: (h * 0.56).to_f,
          vx: Math.cos(ang) * spd * 1.45,
          vy: Math.sin(ang) * spd - 2.2,
          sz: (k % 3 == 0) ? 8 : 5,
          col: (k % 3 == 0) ? Color.new(255, 198, 92, 255) : ((k % 2 == 0) ? Color.new(96, 108, 134, 255) : Color.new(210, 128, 255, 255))
        }
      end

      node_cols = [
        Color.new(178, 108, 255, 255), Color.new(255,  82,  86, 255),
        Color.new( 86, 206, 255, 255), Color.new(255, 224,  88, 255),
        Color.new(255, 118, 212, 255), Color.new( 92, 255, 194, 255)
      ]

      pbSEPlay("PF_Mask_Crack", 100, 92) rescue (pbSEPlay("Glass Shatter Burst", 100, 92) rescue nil)

      total = 112
      total.times do |f|
        pbSEPlay("Void Eat Bass Implosion", 98, 96) rescue nil if f == 44
        pbSEPlay("PF_Badge_Chord_18", 92, 104) rescue nil if f == 66
        pbSEPlay("Impact Hitstop Boom", 100, 98) rescue nil if f == 82
        pbSEPlay("Field Shatter", 96, 94) rescue nil if f == 84

        zm_t = [f / 80.0, 1.0].min
        zm_ease = 1.0 - ((1.0 - zm_t) ** 3)
        if bg_bmp
          zz = base_z * (1.45 - 0.38 * zm_ease)
          bg.zoom_x = zz
          bg.zoom_y = zz
        end
        if actor.visible && act_bmp
          cw = act_bmp.width / 4
          ch = act_bmp.height / 4
          cell = (f < 48) ? 10 : ((f < 82) ? 9 : 15)
          actor.src_rect.set((cell % 4) * cw, (cell / 4) * ch, cw, ch)
          az = 2.45 - 0.40 * zm_ease
          actor.zoom_x = az
          actor.zoom_y = az
          actor.tone = (f >= 82 && f < 98) ? Tone.new(225, 180, 120, 0) : Tone.new(0, 0, 0, 0)
        end

        shake_amp = if (f >= 82 && f < 98) then 8
                    elsif (f < 10) then 4
                    else 0
                    end
        vp.ox = (shake_amp > 0) ? (((f % 2 == 0) ? 1 : -1) * shake_amp) : 0
        vp.oy = (shake_amp > 0) ? (((f % 3 == 0) ? 1 : -1) * (shake_amp / 2)) : 0

        bk_bmp.clear
        ft_bmp.clear
        cx = w / 2
        cy = 132

        # Phase A (f = 0..64): Iron gauntlet shards scattering outward
        if f < 64
          fade_a = (f < 42) ? 255 : [((64 - f) * 11), 0].max
          shards.each do |sh|
            sh[:x] += sh[:vx]
            sh[:y] += sh[:vy]
            sh[:vy] += 0.14
            c = Color.new(sh[:col].red, sh[:col].green, sh[:col].blue, fade_a)
            ft_bmp.fill_rect(sh[:x].to_i - sh[:sz] / 2, sh[:y].to_i - sh[:sz] / 2, sh[:sz], sh[:sz], c)
            ft_bmp.fill_rect(sh[:x].to_i - 1, sh[:y].to_i - 1, 2, 2, Color.new(255, 255, 255, fade_a))
          end
        end

        # Rising golden-crimson embers around bare-wristed Kestrel
        16.times do |m|
          mt = ((f * 3 + m * 13) % 60) / 60.0
          mx = (w / 2) + (Math.sin(m * 1.7 + f * 0.08) * (42 + (m % 4) * 18)).round
          my = (h * 0.78).to_i - (mt * 195).round
          ma = ((1.0 - mt) * 235).to_i
          ec = (m % 3 == 0) ? Color.new(255, 206, 92, ma) : ((m % 3 == 1) ? Color.new(255, 86, 128, ma) : Color.new(194, 118, 255, ma))
          ft_bmp.fill_rect(mx - 2, my - 4, 4, 8, ec)
        end

        # Phase B (f = 34..111): Rotating 6-Point Mega-Resonance Hexagram + Colossal Eclipse Pillar Slam!
        if f >= 34
          ht = [(f - 34) / 36.0, 1.0].min
          rad = (f < 82) ? (116.0 - 18.0 * ht) : [98.0 + (f - 82) * 14.0, 260.0].min
          rot = (f - 34) * 0.045
          hex_a = (f < 82) ? (220 * ht).to_i : [220 - (f - 82) * 10, 0].max
          if hex_a > 0
            pts = 6.times.map do |k|
              ang = rot + k * Math::PI / 3.0
              [cx + (Math.cos(ang) * rad).round, cy + (Math.sin(ang) * rad * 0.72).round]
            end
            gold_c = Color.new(255, 202, 86, hex_a)
            viol_c = Color.new(208, 102, 255, hex_a)
            6.times do |k|
              p1 = pts[k]; p2 = pts[(k + 1) % 6]; p3 = pts[(k + 2) % 6]
              pf_draw_pixel_line(bk_bmp, p1[0], p1[1], p2[0], p2[1], viol_c, 2)
              pf_draw_pixel_line(bk_bmp, p1[0], p1[1], p3[0], p3[1], gold_c, 2)
              nc = node_cols[k]
              bk_bmp.fill_rect(p1[0] - 6, p1[1] - 6, 12, 12, Color.new(nc.red, nc.green, nc.blue, hex_a))
              bk_bmp.fill_rect(p1[0] - 3, p1[1] - 3, 6, 6, Color.new(255, 255, 255, hex_a))
            end
          end

          if f >= 82
            bt = (f - 82) / 28.0
            bw = [(96 * (1.0 - bt * 0.45)).round, 24].max
            ba = [((1.0 - bt * 0.5) * 245).to_i, 0].max
            bk_bmp.fill_rect(cx - bw, 0, bw * 2, h, Color.new(255, 118, 68, (ba * 0.78).to_i))
            bk_bmp.fill_rect(cx - (bw / 2), 0, bw, h, Color.new(255, 246, 224, ba))
          end
        end

        if f < 14
          flash.opacity = [255 - (f + 1) * 19, 0].max
        elsif f >= 82 && f < 94
          fl_bmp.fill_rect(0, 0, w, h, Color.new(255, 215, 145, 255)) if f == 82
          flash.opacity = [220 - (f - 82) * 18, 0].max
        else
          flash.opacity = 0
        end
        Graphics.update
      end
      # Capture the LIVE blazing Eclipse Finalis + Hexagram Beam frame onto the curtain so
      # the retriggered B2W2 PrismfallVS lightning strikes directly across Eclipse Finalis!
      if defined?(Prismfall::KestrelMemoryGauntlet) && Prismfall::KestrelMemoryGauntlet.respond_to?(:capture_live_curtain!)
        Prismfall::KestrelMemoryGauntlet.capture_live_curtain!
      end
      2.times { Graphics.update }
    ensure
      vp.ox = 0; vp.oy = 0
      [bg, vfx_bk, actor, vfx_ft, bars, flash].each { |sp| sp.dispose if sp && !sp.disposed? }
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

      # Standard Aegislash returns first (Mega Evolves LIVE into Eclipse Sovereign on Shield Break #1!)
      aegi_bmp = pbResolveBitmap("Graphics/Pokemon/Front/AEGISLASH") ?
                   (RPG::Cache.load_bitmap("Graphics/Pokemon/Front/", "AEGISLASH") rescue nil) : nil
      if aegi_bmp
        mon.bitmap = aegi_bmp
        mon.ox = aegi_bmp.width / 2
        mon.oy = aegi_bmp.height / 2
        mon.x  = w + 64
        mon.y  = 48
        mon.zoom_x = (aegi_bmp.width <= 104) ? 1.50 : 1.0
        mon.zoom_y = (aegi_bmp.height <= 104) ? 1.50 : 1.0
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
                      "Kestrel: ...No. My legs aren't giving out yet.",
                      "Kestrel: I'm not letting you cross this gate while I can still stand!"
                    ]
                  else
                    [
                      "Kestrel: ...No. Not like this.",
                      "Kestrel: I'm not letting this end while I can still stand!"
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
          mon.x = cur_x
          mon.y = cur_y
          mon.opacity = [(f * 16), 255].min
          mon.tone = (f >= 32 && f < 40) ? Tone.new(220, 190, 110, 0) : Tone.new(0, 0, 0, 0)
        end

        flash.opacity = (f >= 34 && f < 42) ? [175 - (f - 34) * 22, 0].max : 0
        Graphics.update
      end

      #-------------------------------------------------------------------------
      # BEAT 3: Crisp 2-line beat -> seamless handoff into Stage 7!
      #-------------------------------------------------------------------------
      if defined?(pbMessage)
        Prismfall::Portrait.new_conversation if defined?(Prismfall::Portrait) && Prismfall::Portrait.respond_to?(:new_conversation)
        vp.z = 99_960
        spoken = if route == :ruin
                   [
                     "Kestrel: ...Morwen? You won't let me fall alone at the Eighteen Gates...",
                     "Kestrel: Then stand beside me—one last blade!"
                   ]
                 else
                   [
                     "Kestrel: ...Morwen? You came back out on your own...",
                     "Kestrel: ...Heh. Then stand with me one last time, partner!"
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
  def pf_chapter_card(ch, *args)
    res = pf_orig_chapter_card_for_cg(ch, *args)
    if Prismfall::StoryCG::CHAPTER_CGS.key?(ch.to_i)
      Prismfall::StoryCG.play_for_chapter(ch.to_i, hold_frames: 85) rescue nil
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

