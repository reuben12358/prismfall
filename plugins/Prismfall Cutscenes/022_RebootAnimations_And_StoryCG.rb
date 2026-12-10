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

  def self.kestrel_gauntlet_shatter(route: :normal)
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
      pic.opacity = 0

      vfx.bitmap = Bitmap.new(w, h)
      vfx.z = 10
      flash.bitmap = Bitmap.new(w, h)
      flash.bitmap.fill_rect(0, 0, w, h, Color.new(255, 224, 255, 255))
      flash.z = 20
      flash.opacity = 0

      # Beat 1: Crisp fade-in onto full-screen Gauntlet Shatter art with micro-shake
      18.times do |i|
        pic.opacity = [(i + 1) * 15, 255].min
        pic.x = (i < 10) ? ((i % 2 == 0) ? 3 : -3) : 0
        Graphics.update
      end
      pic.x = 0
      24.times { Graphics.update }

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
      chime_se = (FileTest.respond_to?(:audio_exist?) && FileTest.audio_exist?("Audio/SE/Ring Glass Harmonic")) ? "Ring Glass Harmonic" : "Flash"
      charge_se = (FileTest.respond_to?(:audio_exist?) && FileTest.audio_exist?("Audio/SE/Beam charge")) ? "Beam charge" : "Flash"
      burst_se  = (FileTest.respond_to?(:audio_exist?) && FileTest.audio_exist?("Audio/SE/Glass Shatter Burst")) ? "Glass Shatter Burst" : "Battle damage super"

      76.times do |f|
        # Sequentially ignite orbs 0..5 at frames 0, 7, 14, 21, 28, 35
        if f <= 35 && (f % 7 == 0)
          idx = f / 7
          pbSEPlay(chime_se, 88, 86 + idx * 11) rescue nil
        end
        pbSEPlay(charge_se, 95, 105) rescue nil if f == 40
        pbSEPlay(burst_se, 100, 90) rescue nil if f == 60

        # Escalating screen shake as the gauntlet overloads
        if f >= 36
          amp = (f >= 58) ? 7 : ((f >= 46) ? 4 : 2)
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
          # Glowing prismatic halo + crisp white Poké Ball core
          vfx.bitmap.fill_rect(ox - pulse, oy - pulse, pulse * 2, pulse * 2, Color.new(c.red, c.green, c.blue, 95))
          vfx.bitmap.fill_rect(ox - 7, oy - 7, 14, 14, Color.new(c.red, c.green, c.blue, 215))
          vfx.bitmap.fill_rect(ox - 4, oy - 4, 8, 8, Color.new(255, 255, 255, 255))
          # Cross flare rays
          vfx.bitmap.fill_rect(ox - pulse - 6, oy - 1, (pulse + 6) * 2, 2, Color.new(255, 255, 255, 200))
          vfx.bitmap.fill_rect(ox - 1, oy - pulse - 6, 2, (pulse + 6) * 2, Color.new(255, 255, 255, 200))

          # Starting frame 38: energy beams snap from all 6 orbs straight into Kestrel's gauntlet!
          if f >= 38
            t_max = [(f - 38) / 14.0, 1.0].min
            22.times do |s|
              t = (s / 21.0) * t_max
              bx = (ox + (gauntlet_x - ox) * t).to_i
              by = (oy + (gauntlet_y - oy) * t).to_i
              vfx.bitmap.fill_rect(bx - 3, by - 3, 6, 6, Color.new(c.red, c.green, c.blue, 175))
              vfx.bitmap.fill_rect(bx - 1, by - 1, 3, 3, Color.new(255, 255, 255, 235))
            end
          end
        end

        # Expanding resonance shockwaves radiating from the shattering gauntlet (frames 42..75)
        if f >= 42
          [42, 50, 58].each_with_index do |t0, ridx|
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

        # Final 18 frames: blinding prismatic whiteout (blends directly into Overdrive Fracture!)
        if f >= 58
          flash.opacity = [((f - 57) * 15), 255].min
        end
        Graphics.update
      end
      # Hold peak whiteout 4 frames so handoff to fracture_transition(mode: :overdrive) has ZERO black blink!
      4.times { Graphics.update }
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

