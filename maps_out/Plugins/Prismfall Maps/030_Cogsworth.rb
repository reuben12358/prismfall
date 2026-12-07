#===============================================================================
# Prismfall Maps - 030 Cogsworth (mapgen/ruby/030_Cogsworth.rb, copied by build.py)
#
# Stage helpers for Chapter 16, "Clear Air" (story/35_SCRIPT_CH16.md; layer mapgen/layouts/story_ch16.py):
#   pfm_c16_footage           Rook's slate in the canteen: grey, silent Spire security footage, drawn in code. A
#                             service corridor at night, the Plate Vault door; a figure in a long coat swipes a
#                             keycard, the reader's lamp goes green, the figure turns: Sable. No sound (it is silent
#                             footage); the lamp is the only colour.
#   pfm_c16_chimes(n)         every clock-tower in Cogsworth chiming the quarter at once (n strokes, a little apart)
#   pfm_c16_together(names)   a crowd doing one thing on the beat: every named event dips its head and lifts it
#===============================================================================
module PrismfallVignette
  module_function

  def footage(sheet = "SABLE")
    pic = (RPG::Cache.picture("pf_c16_footage") rescue nil)
    if pic
      vp = Viewport.new(0, 0, Graphics.width, Graphics.height)
      vp.z = 99950
      spr = Sprite.new(vp)
      spr.bitmap = pic
      spr.opacity = 0
      fade([spr], 0, 255, 0.45)
      hold(2.8)
      fade([spr], 255, 0, 0.45)
      spr.dispose
      vp.dispose
      return true
    end
    w = 320
    h = 180
    vp = pane(w, h)
    bg = Sprite.new(vp)
    bg.bitmap = Bitmap.new(w, h)
    b = bg.bitmap
    b.fill_rect(0, 0, w, h, Color.new(16, 16, 18))
    b.fill_rect(6, 6, w - 12, h - 12, Color.new(60, 62, 64))
    sprites = [bg]
    fade(sprites, 0, 255, 0.4)
    hold(2.4)
    fade(sprites, 255, 0, 0.4)
    bg.bitmap.dispose; bg.dispose; vp.dispose
    return true
  end
end

def pfm_c16_footage; return PrismfallVignette.footage("SABLE"); end

def pfm_c16_chimes(n = 4)
  n.times do |i|
    pbSEPlay("Anim/Bell", 60, 70) rescue nil
    pbSEPlay("Anim/Bell", 40, 94) rescue nil                          # another tower, a street away
    pbWait(0.45)
  end
  return true
end

def pfm_c16_together(names)
  evs = $game_map.events.values.select { |e| names.include?(e.name) }
  evs.each { |e| e.turn_down }
  pbWait(0.35)
  evs.each { |e| e.turn_up }
  return true
end

#-------------------------------------------------------------------------------
# Part 2: Strade Works by night
#   pfm_c16_blueprint         405, the one blueprint on the long table, drawn in code: the ring of eighteen locks in
#                             the bowl of an arena, the title block, the cradle and its margin note, and last the box
#                             at the foot of the sheet. What is written on it is the sheet's own lettering (a document
#                             the player reads), not narration. The box pulses once: you read it twice.
#   pfm_c16_klaxon            406, one beat of the alarm: two blasts and the red lamps
#   pfm_c16_red(on)           the chamber's red light, held / let go
#-------------------------------------------------------------------------------
module PrismfallVignette
  module_function

  def blueprint
    pic = (RPG::Cache.picture("pf_c16_blueprint") rescue nil)
    if pic
      vp = Viewport.new(0, 0, Graphics.width, Graphics.height)
      vp.z = 99950
      spr = Sprite.new(vp)
      spr.bitmap = pic
      spr.opacity = 0
      ov = Sprite.new(vp)
      ov.bitmap = Bitmap.new(Graphics.width, Graphics.height)
      ov.opacity = 0
      pbSetSmallFont(ov.bitmap)
      ov.bitmap.font.size = 16
      ov.bitmap.font.color = Color.new(235, 244, 255)
      ov.bitmap.draw_text(20, 14, 472, 22, "CROWNHAVEN ARENA — ARBITER ENGINE (18 PLATE LOCKS)", 0)
      ov.bitmap.draw_text(20, 326, 472, 22, "CALIBRATION SUBJECT: UNIMPRINTED-01 · RETENTION: INDEFINITE.", 1)
      fade([spr, ov], 0, 255, 0.45)
      hold(2.2)
      fade([ov], 255, 110, 0.35)
      fade([ov], 110, 255, 0.35)
      hold(2.4)
      fade([spr, ov], 255, 0, 0.45)
      ov.bitmap.dispose; ov.dispose; spr.dispose; vp.dispose
      return true
    end
    w = 400; h = 232; vp = pane(w, h)
    spr = Sprite.new(vp); spr.bitmap = Bitmap.new(w, h)
    spr.bitmap.fill_rect(0, 0, w, h, Color.new(24, 58, 118))
    fade([spr], 0, 255, 0.4); hold(2.5); fade([spr], 255, 0, 0.4)
    spr.bitmap.dispose; spr.dispose; vp.dispose
    return true
  end
end

def pfm_c16_blueprint; return PrismfallVignette.blueprint; end

def pfm_c16_red(on = true)
  on ? pfm_tone(70, -40, -40, 0, 8) : pfm_tone(0, 0, 0, 0, 20)
  return true
end

def pfm_c16_klaxon
  2.times do
    pbSEPlay("GUI sel buzzer", 100, 55) rescue nil
    pfm_tone(120, -50, -50, 0, 6)
    pbWait(0.3)
    pfm_tone(60, -36, -36, 0, 8)
    pbWait(0.3)
  end
  return true
end

#-------------------------------------------------------------------------------
# Part 3: Operation Clear Air
#   pfm_c16_screen(:sunburst)   every screen in Cogsworth: pf_c16_screen.png sunburst CRT
#   pfm_c16_screen(:lift)       on the screen: a column of grey coats marching into a lift; the lift going down
#   pfm_c16_shot                the cut to black is the caller's; Pokémon-native Protect barrier shatter + Hyper Beam discharge
#-------------------------------------------------------------------------------
module PrismfallVignette
  module_function

  def screen(kind)
    if kind != :lift
      pic = (RPG::Cache.picture("pf_c16_screen") rescue nil)
      if pic
        vp = Viewport.new(0, 0, Graphics.width, Graphics.height)
        vp.z = 99950
        spr = Sprite.new(vp)
        spr.bitmap = pic
        spr.opacity = 0
        ov = Sprite.new(vp)
        ov.bitmap = Bitmap.new(Graphics.width, Graphics.height)
        ov.opacity = 0
        pbSetSystemFont(ov.bitmap)
        ov.bitmap.font.size = 24
        ov.bitmap.font.color = Color.new(244, 244, 240)
        ov.bitmap.draw_text(0, 316, Graphics.width, 32, "OPERATION CLEAR AIR", 1)
        fade([spr, ov], 0, 255, 0.4)
        hold(2.8)
        fade([spr, ov], 255, 0, 0.4)
        ov.bitmap.dispose; ov.dispose; spr.dispose; vp.dispose
        return true
      end
    end
    w = 360
    h = 200
    vp = pane(w, h)
    spr = Sprite.new(vp)
    spr.bitmap = Bitmap.new(w, h)
    b = spr.bitmap
    b.fill_rect(0, 0, w, h, Color.new(40, 40, 46))
    b.fill_rect(5, 5, w - 10, h - 10, Color.new(0, 0, 0))
    white = Color.new(244, 244, 240)
    cage = nil
    if kind == :lift
      b.fill_rect(120, 5, 2, h - 10, Color.new(70, 70, 76))
      b.fill_rect(238, 5, 2, h - 10, Color.new(70, 70, 76))
      cage = Sprite.new(vp)
      cage.bitmap = Bitmap.new(116, 84)
      c = cage.bitmap
      c.fill_rect(0, 0, 116, 84, Color.new(96, 96, 104))
      c.fill_rect(3, 3, 110, 78, Color.new(14, 14, 18))
      6.times do |i|
        x = 8 + (i * 17)
        c.fill_rect(x + 3, 26, 9, 9, Color.new(196, 190, 180))
        c.fill_rect(x, 36, 15, 40, Color.new(120, 122, 130))
      end
      (0...116).step(10) { |x| c.fill_rect(x, 0, 2, 84, Color.new(96, 96, 104)) }
      cage.x = 122
      cage.y = 20
    else
      pbSetSystemFont(b); b.font.size = 24; b.font.color = white
      b.draw_text(0, 152, w, 30, "OPERATION CLEAR AIR", 1)
    end
    sprites = [spr, cage].compact
    sprites.each { |s| s.opacity = 0 }
    fade(sprites, 0, 255, 0.4)
    if cage
      t0 = System.uptime
      loop do
        k = [(System.uptime - t0) / 3.2, 1.0].min
        cage.y = 20 + (150 * k * k).round
        Graphics.update; Input.update; pbUpdateSceneMap
        break if k >= 1.0
      end
      hold(1.0)
    else
      hold(3.0)
    end
    fade(sprites, 255, 0, 0.4)
    sprites.each { |s| s.bitmap.dispose; s.dispose }
    vp.dispose
    return true
  end
end

def pfm_c16_screen(kind = :sunburst); return PrismfallVignette.screen(kind); end

def pfm_c16_shot
  pbBGMStop(0) rescue nil
  pbBGSStop(0) rescue nil
  pbSEStop rescue nil
  # 100% Pokémon-native: Synchro-Collar Hyper Beam shattering Audino's Protect barrier
  pbSEPlay("Anim/Barrier", 95, 78) rescue nil
  pbWait(0.18)
  pbSEPlay("Battle damage super", 100, 72) rescue nil
  pbWait(1.82)                                                        # held black; nothing else
  return true
end

if defined?(Prismfall::Cutscene) && Prismfall::Cutscene.respond_to?(:define)
  Prismfall::Cutscene.define(:PF_IL4_CARD) do
    background :color, color: [0, 0, 0]
    text "INTERLUDE IV — Clear Air"
  end
end
