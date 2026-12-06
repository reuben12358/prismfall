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
