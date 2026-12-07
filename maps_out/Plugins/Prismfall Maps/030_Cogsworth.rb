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
    w = 320
    h = 180
    vp = pane(w, h)
    bg = Sprite.new(vp)
    bg.bitmap = Bitmap.new(w, h)
    b = bg.bitmap
    b.fill_rect(0, 0, w, h, Color.new(16, 16, 18))                    # the slate's bezel
    b.fill_rect(6, 6, w - 12, h - 12, Color.new(60, 62, 64))          # the corridor wall
    b.fill_rect(6, 124, w - 12, h - 130, Color.new(40, 42, 44))       # the floor
    6.times { |i| b.fill_rect(6 + (i * 56), 124, 2, h - 130, Color.new(30, 32, 34)) }
    b.fill_rect(6, 20, w - 12, 3, Color.new(46, 48, 50))              # a pipe run under the ceiling
    b.fill_rect(204, 38, 76, 86, Color.new(28, 29, 31))               # the Plate Vault door: frame,
    b.fill_rect(210, 44, 64, 80, Color.new(78, 80, 84))               # leaf,
    b.fill_rect(241, 44, 2, 80, Color.new(40, 41, 44))                # seam,
    6.times { |i| b.fill_rect(216 + ((i % 2) * 44), 52 + ((i / 2) * 26), 6, 6, Color.new(52, 54, 58)) }   # bolts
    b.fill_rect(184, 74, 12, 18, Color.new(22, 22, 24))               # the card reader
    lamp = Sprite.new(vp)
    lamp.bitmap = Bitmap.new(6, 6)
    lamp.bitmap.fill_rect(0, 0, 6, 6, Color.new(96, 96, 96))
    lamp.x = 187
    lamp.y = 77
    fig = Sprite.new(vp)
    cb = (RPG::Cache.character(sheet, 0) rescue nil)
    fw = fh = 0
    if cb
      fw = cb.width / 4
      fh = cb.height / 4
      fig.bitmap = cb
      fig.src_rect = Rect.new(0, fh * 2, fw, fh)                      # row 2: facing right
      fig.zoom_x = fig.zoom_y = 2.0
      fig.tone = Tone.new(-20, -20, -20, 255)                         # the footage is grey
      fig.ox = fw / 2
      fig.oy = fh
      fig.x = 24
      fig.y = 158
    end
    lines = Sprite.new(vp)                                            # scan lines
    lines.bitmap = Bitmap.new(w, h)
    (6...(h - 6)).step(3) { |y| lines.bitmap.fill_rect(6, y, w - 12, 1, Color.new(0, 0, 0, 46)) }
    sprites = [bg, lamp, fig, lines]
    sprites.each { |s| s.opacity = 0 }
    fade(sprites, 0, 255, 0.5)
    tick = lambda do |secs, &blk|
      t0 = System.uptime
      loop do
        k = [(System.uptime - t0) / secs, 1.0].min
        blk&.call(k)
        Graphics.update
        Input.update
        pbUpdateSceneMap
        break if k >= 1.0
      end
    end
    tick.call(0.8)                                                    # the empty corridor
    if cb
      tick.call(2.4) do |k|                                           # the figure walks to the reader
        fig.x = 24 + (146 * k).round
        fig.src_rect = Rect.new(((k * 12).floor % 4) * fw, fh * 2, fw, fh)
      end
      fig.src_rect = Rect.new(0, fh * 3, fw, fh)                      # faces the reader: its back to the camera
    end
    tick.call(0.9)
    lamp.bitmap.fill_rect(0, 0, 6, 6, Color.new(70, 230, 110))        # the light goes green
    tick.call(1.0)
    fig.src_rect = Rect.new(0, 0, fw, fh) if cb                       # the figure turns
    tick.call(0.5)
    if cb
      tick.call(0.6) { |k| fig.zoom_x = fig.zoom_y = 2.0 + (1.0 * k); fig.y = 158 + (26 * k).round }   # the slate zooms on the face
    end
    hold(2.6)
    fade(sprites, 255, 0, 0.5)
    [bg, lamp, lines].each { |s| s.bitmap.dispose; s.dispose }
    fig.dispose
    vp.dispose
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
    w = 400
    h = 232
    vp = pane(w, h)
    vp.rect.y = 20
    spr = Sprite.new(vp)
    spr.bitmap = Bitmap.new(w, h)
    b = spr.bitmap
    ink  = Color.new(214, 230, 255)
    faint = Color.new(120, 160, 220)
    b.fill_rect(0, 0, w, h, Color.new(232, 226, 208))                 # the table's paper edge
    b.fill_rect(5, 5, w - 10, h - 10, Color.new(24, 58, 118))         # blueprint blue
    (20...(w - 10)).step(20) { |x| b.fill_rect(x, 5, 1, h - 10, Color.new(34, 72, 136)) }
    (20...(h - 10)).step(20) { |y| b.fill_rect(5, y, w - 10, 1, Color.new(34, 72, 136)) }
    pbSetSmallFont(b)
    b.font.size = 15
    text = lambda do |str, x, y, col = ink, ww = 380|
      b.font.color = col
      b.draw_text(x, y, ww, 18, str, 0)
    end
    show = lambda do |secs|
      t0 = System.uptime
      until System.uptime - t0 >= secs
        Graphics.update
        Input.update
        pbUpdateSceneMap
      end
    end
    cx = 150
    cy = 118
    spr.opacity = 0
    fade([spr], 0, 255, 0.4)
    # the ring: a stadium-sized ring of eighteen locks, built into the bowl of an arena
    2.times { |k| 180.times { |i| a = i * Math::PI / 90; b.fill_rect(cx + ((96 - (k * 22)) * Math.cos(a)).round, cy + ((62 - (k * 14)) * Math.sin(a)).round, 2, 2, faint) } }
    18.times do |i|
      a = (i * Math::PI / 9) - (Math::PI / 2)
      x = cx + (85 * Math.cos(a)).round
      y = cy + (55 * Math.sin(a)).round
      b.fill_rect(x - 4, y - 4, 9, 9, ink)
      b.fill_rect(x - 2, y - 2, 5, 5, Color.new(24, 58, 118))
      pbSEPlay("GUI sel cursor", 30, 80 + (i * 4)) rescue nil if i % 3 == 0
      show.call(0.05)
    end
    show.call(0.5)
    text.call("CROWNHAVEN FESTIVAL ARENA (RENOVATION)", 14, 10)
    text.call("ARBITER ENGINE - INSTALLED SYSTEM", 14, 26)
    show.call(1.6)
    # in the middle of the ring: a cradle, and a margin note in a neat engineer's hand
    b.fill_rect(cx - 7, cy - 7, 15, 15, ink)
    b.fill_rect(cx - 4, cy - 4, 9, 9, Color.new(24, 58, 118))
    40.times { |i| b.fill_rect(cx + 8 + (i * 2), cy - 8 - i, 2, 1, faint) }
    text.call("Keystone.", 250, 58)
    text.call("To be recovered", 250, 74)
    text.call("from site AURELIA.", 250, 90)
    show.call(2.2)
    # at the bottom of the sheet, a box, the kind every blueprint has, for the load it's built to carry
    box = Sprite.new(vp)
    box.bitmap = Bitmap.new(w, 44)
    box.y = h - 54
    bb = box.bitmap
    bb.fill_rect(12, 0, w - 24, 44, ink)
    bb.fill_rect(14, 2, w - 28, 40, Color.new(18, 46, 98))
    pbSetSmallFont(bb)
    bb.font.size = 15
    bb.font.color = Color.new(255, 255, 255)
    bb.draw_text(22, 4, w - 44, 18, "CALIBRATION SUBJECT: UNIMPRINTED-01.", 0)
    bb.draw_text(22, 22, w - 44, 18, "RETENTION: INDEFINITE.", 0)
    box.opacity = 0
    fade([box], 0, 255, 0.6)
    show.call(2.4)
    fade([box], 255, 110, 0.35)                                       # you read it twice
    fade([box], 110, 255, 0.35)
    hold(3.4)                                                         # it doesn't change
    fade([spr, box], 255, 0, 0.5)
    [spr, box].each { |s| s.bitmap.dispose; s.dispose }
    vp.dispose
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
#   pfm_c16_screen(:sunburst)   every screen in Cogsworth: a white sunburst on black and two words (the screen's own)
#   pfm_c16_screen(:lift)       on the screen: a column of grey coats marching into a lift; the lift going down
#   pfm_c16_shot                the cut to black is the caller's; this is the one sound, and the held black after it
#-------------------------------------------------------------------------------
module PrismfallVignette
  module_function

  def screen(kind)
    w = 360
    h = 200
    vp = pane(w, h)
    spr = Sprite.new(vp)
    spr.bitmap = Bitmap.new(w, h)
    b = spr.bitmap
    b.fill_rect(0, 0, w, h, Color.new(40, 40, 46))                    # the screen's housing
    b.fill_rect(5, 5, w - 10, h - 10, Color.new(0, 0, 0))
    white = Color.new(244, 244, 240)
    cage = nil
    if kind == :lift
      b.fill_rect(120, 5, 2, h - 10, Color.new(70, 70, 76))           # the shaft's guide rails
      b.fill_rect(238, 5, 2, h - 10, Color.new(70, 70, 76))
      cage = Sprite.new(vp)
      cage.bitmap = Bitmap.new(116, 84)
      c = cage.bitmap
      c.fill_rect(0, 0, 116, 84, Color.new(96, 96, 104))
      c.fill_rect(3, 3, 110, 78, Color.new(14, 14, 18))
      6.times do |i|                                                  # grey coats, shoulder to shoulder
        x = 8 + (i * 17)
        c.fill_rect(x + 3, 26, 9, 9, Color.new(196, 190, 180))
        c.fill_rect(x, 36, 15, 40, Color.new(120, 122, 130))
      end
      (0...116).step(10) { |x| c.fill_rect(x, 0, 2, 84, Color.new(96, 96, 104)) }   # the cage's bars
      cage.x = 122
      cage.y = 20
    else
      cx = w / 2
      cy = 84
      16.times do |i|
        a = i * Math::PI / 8
        34.times { |r| b.fill_rect(cx + ((28 + r) * Math.cos(a)).round - 1, cy + ((28 + r) * Math.sin(a)).round - 1, 3, 3, white) }
      end
      ellipse(b, cx, cy, 22, 22, white)
      pbSetSystemFont(b)
      b.font.size = 24
      b.font.color = white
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
        Graphics.update
        Input.update
        pbUpdateSceneMap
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
  pbSEPlay("Directorate Rifle Crack", 100, 100) rescue nil
  pbWait(2.0)                                                         # 120 frames of black; nothing else
  return true
end

if defined?(Prismfall::Cutscene) && Prismfall::Cutscene.respond_to?(:define)
  Prismfall::Cutscene.define(:PF_IL4_CARD) do
    background :color, color: [0, 0, 0]
    text "INTERLUDE IV — Clear Air"
  end
end
