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

  def self.kestrel_gauntlet_shatter
    return if !defined?(Viewport) || !defined?(Sprite)
    pbSEPlay("PF_K5_Memory_Fracture", 100, 90) rescue (pbSEPlay("Battle damage super", 100, 85) rescue nil)
    if defined?(Prismfall::StoryCG) && pbResolveBitmap("Graphics/Pictures/pf_kestrel_gauntlet_shatter")
      Prismfall::StoryCG.play_raw("pf_kestrel_gauntlet_shatter", hold_frames: 75)
    end
    if defined?(pbMessage)
      pbMessage(_INTL("\\pf[KESTREL,angry]Kestrel: Every time I look at you, I still see the kid who shared half a kelp bun on the dock!"))
      pbMessage(_INTL("\\pf[KESTREL,angry]Kestrel: If Voss's gauntlet is the only thing keeping me upright... BREAK IT OFF ME!"))
      pbMessage(_INTL("All six of Kestrel's Poké Balls erupt at once in blinding Mega-Resonance light!"))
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
  end
end
