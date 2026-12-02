#===============================================================================
# Prismfall Maps - 025 Lucent, Chapter 13 "Behind the Glass" (mapgen/ruby/025_Lucent.rb, copied by build.py)
#-------------------------------------------------------------------------------
# story/32_SCRIPT_CH13.md; the events are mapgen/layouts/story_ch13.py on Gemini's Lucent maps (340-355). Stage
# directions with no tile art, drawn in code (no art file). All of them soften under
# Prismfall::Cutscene.photosensitive? (no white frames, no bright pulses).
#   pfm_memory(kind, dur = 24)  the Mindscape, Lower Crownhaven AF 290 (the [NEW] map is not built): a plate over the
#                               whole screen that stays while the message boxes play over it, cross-fading:
#                               :town    the white wall, banners in eighteen colours, frosted townsfolk, the child of
#                                        five on the chapel steps with a Choir ribbon (the player's own sheet, small)
#                               :alone   the same, but the child sits back down with the ribbon; the bells go quiet
#                               :chapel  the choir in white on the loft (Ines in the front row), Valen under the Crown
#                                        (eighteen colours, one clear stone), brass machines with gold sunbursts
#   pfm_memory_note             the note goes higher; the machines hum louder (the dials flicker)
#   pfm_memory_crack            the clear stone splits; light, all at once; something small and sharp into the child's
#                               chest; pain (yours, theirs); the woman in a Ghost Warden's veil over the child
#   pfm_memory_curtain          darkness, and a Mismagius drawing something closed over all of it, like a curtain
#   pfm_memory_off(dur = 30)    "(White.)" and back to the map
#   pfm_scar(n = 1)             the colourless star-shaped scar under the PC's collar aches (n pulses)
#   pfm_glass_rain(secs = 3.0)  the Glass Court's dome cracks in one long line, then a hundred, and comes down
#   pfm_six_wings(n = 3)        at the edge of every reflection, six black wings fold, and unfold, and fold
#   pfm_erase(name, ...)        the stand-in sets (349 / 355): their own residents step out for this visit
#   pfm_ch13_kroll              Kroll ("Sabine"), single, :MINDSCAPE, can be lost (the court restarts at the evidence)
#   PF_ACT3_END                 the END OF ACT III title card (pfm_card)
# Tone rule: Lucent's streets and the Athenaeum at night while CH13_STEP is 6-7 (the evening before the court).
#===============================================================================
module PrismfallLucent
  module_function

  V_STEP = 134
  W = 256          # plates are drawn at half size and shown at zoom 2 (chunky pixels, like the tiles)
  H = 192
  TYPE_RGB = [[168, 168, 120], [192, 48, 40], [168, 144, 240], [160, 64, 160], [224, 192, 104], [184, 160, 56],
              [168, 184, 32], [112, 88, 152], [184, 184, 208], [240, 128, 48], [104, 144, 240], [120, 200, 80],
              [248, 208, 48], [248, 88, 136], [152, 216, 216], [112, 56, 248], [112, 88, 72], [238, 153, 172]]

  def safe?; return defined?(PrismfallStaging) && PrismfallStaging.safe?; end

  def tick(secs)
    t0 = System.uptime
    until System.uptime - t0 >= secs
      yield((System.uptime - t0) / secs) if block_given?
      Graphics.update
      Input.update
      pbUpdateSceneMap
    end
  end

  def c(r, g, b, a = 255); return Color.new(r, g, b, a); end

  def viewport
    if !@vp || @vp.disposed?
      @vp = Viewport.new(0, 0, Graphics.width, Graphics.height)
      @vp.z = 99980                                       # over the map and its pictures, under the message box
    end
    return @vp
  end

  def sprite(bmp, zoom = 2.0)
    s = Sprite.new(viewport)
    s.bitmap = bmp
    s.zoom_x = s.zoom_y = zoom
    s.opacity = 0
    return s
  end

  def ellipse(b, cx, cy, rx, ry, col)
    (-ry..ry).each do |dy|
      half = (rx * Math.sqrt([1.0 - ((dy.to_f / ry)**2), 0].max)).round
      b.fill_rect(cx - half, cy + dy, half * 2, 1, col)
    end
  end

  def figure(b, x, y, col, h = 14)                       # a small robed figure: head and body
    ellipse(b, x, y + 2, 2, 2, col)
    b.fill_rect(x - 3, y + 4, 6, h - 4, col)
    b.fill_rect(x - 4, y + h - 3, 8, 3, col)
  end

  def sunburst(b, x, y)
    b.fill_rect(x - 1, y - 1, 3, 3, c(255, 214, 90))
    [[-3, 0], [3, 0], [0, -3], [0, 3], [-2, -2], [2, 2], [-2, 2], [2, -2]].each { |dx, dy| b.set_pixel(x + dx, y + dy, c(246, 190, 60)) }
  end

  # the player's own sheet, first frame facing `dir_row` (0 down, 3 up), as a small Bitmap (the child has your face)
  def pc_frame(dir_row = 0)
    name = ($game_player && $game_player.character_name.to_s != "") ? $game_player.character_name : "PLAYER_A"
    src = char_bitmap(name)
    return nil if !src
    fw = src.width / 4
    fh = src.height / 4
    bmp = Bitmap.new(fw, fh)
    bmp.blt(0, 0, src, Rect.new(0, dir_row * fh, fw, fh))
    src.dispose
    return bmp
  end

  def char_bitmap(name)
    path = (pbResolveBitmap("Graphics/Characters/" + name) rescue nil)
    return nil if !path
    return (Bitmap.new(path) rescue nil)
  end

  #------------------------------------------------------------------------------------------------- the plates
  def town_plate(alone)
    b = Bitmap.new(W, H)
    H.times { |y| k = y / H.to_f; b.fill_rect(0, y, W, 1, c(250 - (k * 10).round, 246 - (k * 14).round, 232)) }
    b.fill_rect(0, 22, W, 70, c(244, 244, 250))                          # the great white wall, going up forever
    (0...W).step(12) { |x| b.fill_rect(x, 16, 7, 6, c(244, 244, 250)) }    # its crenels
    (24..90).step(8) { |y| b.fill_rect(0, y, W, 1, c(226, 226, 236)) }
    (0...W).step(16) { |x| (24..90).step(16) { |y| b.fill_rect(x + ((y / 8) % 2) * 8, y, 1, 8, c(226, 226, 236)) } }
    18.times do |i|                                                       # Festival banners in eighteen colours
      x = 7 + (i * 14)
      r, g, bl = TYPE_RGB[i]
      b.fill_rect(x, 26, 8, 26, c(r, g, bl))
      b.fill_rect(x + 2, 52, 4, 3, c(r, g, bl))
      b.fill_rect(x, 25, 8, 1, c(200, 170, 90))
    end
    roofs = [[0, 34], [34, 28], [62, 40], [168, 30], [198, 26], [224, 32]]
    roofs.each_with_index do |(x, w), i|                                  # narrow streets of tall houses
      face = (i.even?) ? c(236, 222, 196) : c(222, 206, 176)
      b.fill_rect(x, 92, w - 2, 44, face)
      b.fill_rect(x - 1, 86, w, 7, c(120, 92, 96))
      (x + 4).step(x + w - 8, 9) { |wx| b.fill_rect(wx, 100, 4, 7, c(110, 130, 160)); b.fill_rect(wx, 116, 4, 7, c(110, 130, 160)) }
    end
    b.fill_rect(102, 70, 64, 66, c(240, 236, 228))                        # the chapel
    b.fill_rect(98, 64, 72, 8, c(200, 196, 204))
    ellipse(b, 134, 86, 9, 9, c(210, 200, 230))                           # its rose window
    ellipse(b, 134, 86, 6, 6, c(240, 232, 200))
    b.fill_rect(124, 104, 20, 32, c(120, 96, 80))                         # the door
    3.times { |i| b.fill_rect(112 - (i * 6), 136 + (i * 5), 44 + (i * 12), 5, c(214 - (i * 8), 210 - (i * 8), 204 - (i * 8))) }
    b.fill_rect(0, 151, W, 41, c(214, 206, 192))                          # the street
    (0...W).step(6) { |x| (152...H).step(5) { |y| b.set_pixel(x + ((y / 5) % 2) * 3, y, c(196, 188, 176)) } }
    [[30, 148], [58, 156], [82, 146], [186, 150], [212, 158], [238, 147], [16, 166], [226, 172]].each do |x, y|
      ellipse(b, x, y, 6, 12, c(150, 140, 150, 90))                       # the townsfolk, behind frosted glass
      ellipse(b, x, y - 13, 4, 4, c(170, 160, 168, 80))
    end
    (0...W).step(2) { |x| (0...H).step(2) { |y| b.set_pixel(x, y, c(255, 255, 255, 46)) if (x + y) % 4 == 0 } }   # too bright
    return b
  end

  def chapel_plate
    b = Bitmap.new(W, H)
    b.fill_rect(0, 0, W, H, c(44, 40, 54))
    [16, 60, 196, 240].each { |x| b.fill_rect(x - 5, 0, 10, H, c(70, 64, 80)) }   # stone columns
    b.fill_rect(30, 50, 196, 8, c(150, 120, 90))                          # the high choir loft
    b.fill_rect(30, 58, 196, 3, c(96, 76, 60))
    18.times do |i|                                                       # the Choir in white, eighteen voices
      x = 40 + (i * 10)
      figure(b, x, 32 + ((i % 2) * 2), (i == 8) ? c(255, 244, 210) : c(236, 236, 244))
    end
    ellipse(b, 120, 36, 9, 12, c(255, 230, 170, 70))                      # Ines, singing with her whole body
    [[4, 66], [212, 66]].each do |x, y|                                   # behind the loft, in the shadow: brass machines
      b.fill_rect(x, y, 40, 54, c(150, 112, 52))
      b.fill_rect(x + 2, y + 2, 36, 50, c(176, 136, 66))
      3.times { |k| ellipse(b, x + 9 + (k * 11), y + 12, 4, 4, c(232, 222, 190)); b.set_pixel(x + 9 + (k * 11), y + 10, c(40, 30, 20)) }
      b.fill_rect(x + 6, y + 24, 28, 3, c(110, 80, 40))
      sunburst(b, x + 20, y + 38)
      b.fill_rect(x + 8, y + 54, 3, H - y - 54, c(60, 52, 48))            # cables into the floor
      b.fill_rect(x + 28, y + 54, 3, H - y - 54, c(60, 52, 48))
    end
    figure(b, 128, 84, c(246, 246, 252), 26)                              # a white-robed man, upright, the Crown on
    18.times do |i|                                                       # the Crown blazes in eighteen colours
      a = Math::PI * (1.0 + (i / 17.0))
      r, g, bl = TYPE_RGB[i]
      b.fill_rect(128 + (Math.cos(a) * 9).round, 82 + (Math.sin(a) * 5).round, 2, 2, c(r, g, bl))
    end
    b.fill_rect(127, 76, 3, 3, c(230, 250, 255))                          # and one clear stone in the middle
    b.fill_rect(0, 160, W, 32, c(58, 52, 66))                             # the nave floor
    return b
  end

  def show(kind, dur)
    old = @plate
    @kind = kind
    @plate = sprite((kind == :chapel) ? chapel_plate : town_plate(kind == :alone))
    @actors ||= []
    @actors.each { |s| s.bitmap.dispose if s.bitmap; s.dispose }
    @actors = []
    child = pc_frame(0)
    if child
      cs = sprite(child, 0.72)                                            # the child of five, in a coat too big
      if kind == :chapel
        cs.x = 214; cs.y = 292
      else
        cs.x = 258; cs.y = 250
        rib = Bitmap.new(16, 6)                                           # a Choir ribbon, in both hands
        rib.fill_rect(0, 2, 16, 2, Color.new(250, 250, 255))
        rib.fill_rect(6, 0, 4, 6, Color.new(230, 200, 90))
        rs = sprite(rib, 1.0)
        rs.x = 263; rs.y = 274
        @actors << rs
      end
      @actors << cs
    end
    if kind == :chapel && (me = pc_frame(3))
      ps = sprite(me, 1.0)                                                # and you, holding the child's hand
      ps.x = 236; ps.y = 282
      @actors << ps
    end
    all = [@plate] + @actors
    tick(dur / 20.0) do |k|
      all.each { |s| s.opacity = (255 * k).round }
      old.opacity = (255 * (1 - k)).round if old
    end
    all.each { |s| s.opacity = 255 }
    if old
      old.bitmap.dispose
      old.dispose
    end
  end

  def note
    (0..5).each do |i|                                                     # one long note, higher; the machines hum
      pbSEPlay("Anim/Sing", 50 + (i * 6), 70 + (i * 10)) rescue nil
      pbSEPlay("Prism Arena Swell", 30 + (i * 8), 50 + (i * 6)) rescue nil if i.even?
      @plate.tone = Tone.new(i * 6, i * 4, 0, 0) if @plate
      tick(0.45)
    end
  end

  def flash_white(peak, secs)
    w = Sprite.new(viewport)
    w.bitmap = Bitmap.new(8, 8)
    w.bitmap.fill_rect(0, 0, 8, 8, Color.new(255, 255, 255))
    w.zoom_x = Graphics.width / 8.0
    w.zoom_y = Graphics.height / 8.0
    w.z = 50
    peak = [peak, 120].min if safe?
    tick(secs) { |k| w.opacity = (peak * Math.sin(Math::PI * [k * 1.4, 1.0].min)).round }
    w.bitmap.dispose
    w.dispose
  end

  def crack
    return if !@plate
    b = @plate.bitmap
    pbSEPlay("Mirror Crack", 90, 70) rescue nil                           # a crack, like ice on a lake, inside your head
    [[128, 77, 125, 74], [129, 78, 132, 81], [128, 78, 126, 82]].each { |x0, y0, x1, y1| b.fill_rect([x0, x1].min, [y0, y1].min, 1, (y1 - y0).abs + 1, Color.new(20, 20, 30)) }
    tick(0.5)
    pbSEPlay("Glass Shatter Burst", 80, 90) rescue nil                    # light comes out of it, all at once
    flash_white(255, 0.9)
    streak = Sprite.new(viewport)                                         # something small, sharp and very fast
    streak.bitmap = Bitmap.new(10, 4)
    streak.bitmap.fill_rect(0, 1, 10, 2, Color.new(255, 255, 255))
    streak.bitmap.fill_rect(6, 0, 4, 4, Color.new(220, 250, 255))
    streak.z = 40
    x0, y0, x1, y1 = 256.0, 156.0, 226.0, 312.0
    tick(0.22) { |k| streak.x = (x0 + ((x1 - x0) * k)).round; streak.y = (y0 + ((y1 - y0) * k)).round }
    streak.bitmap.dispose
    streak.dispose
    pbSEPlay("Heartbeat Sub-Pulse", 100, 80) rescue nil                   # pain: yours, theirs, the same
    $game_screen.start_shake((safe?) ? 2 : 6, 20, 18) rescue nil
    red = Sprite.new(viewport)
    red.bitmap = Bitmap.new(8, 8)
    red.bitmap.fill_rect(0, 0, 8, 8, Color.new(200, 20, 40))
    red.zoom_x = Graphics.width / 8.0
    red.zoom_y = Graphics.height / 8.0
    red.z = 45
    tick(0.8) { |k| red.opacity = ((safe? ? 60 : 130) * Math.sin(Math::PI * k)).round }
    red.bitmap.dispose
    red.dispose
    veil = Bitmap.new(40, 56)                                             # a woman in black, a Ghost Warden's veil
    ellipse(veil, 20, 12, 9, 10, Color.new(24, 20, 30))
    veil.fill_rect(8, 18, 24, 34, Color.new(18, 16, 24))
    veil.fill_rect(4, 40, 32, 16, Color.new(18, 16, 24))
    (0...40).step(3) { |x| veil.fill_rect(x, 4, 1, 22, Color.new(60, 56, 80, 120)) }
    vs = sprite(veil, 1.6)
    vs.x = 196; vs.y = 246; vs.z = 30
    @actors << vs
    tick(0.5) { |k| vs.opacity = (255 * k).round }
    pbSEPlay("Anim/Water1", 80, 60) rescue nil                            # the light breaks on her back like water
    splash = Bitmap.new(80, 30)
    10.times { |i| splash.fill_rect(4 + (i * 7), 30 - ((i * 13) % 26), 3, 6, Color.new(255, 255, 255, 220)) }
    ss = sprite(splash, 1.6)
    ss.x = 166; ss.y = 214; ss.z = 31
    tick(0.7) { |k| ss.opacity = (255 * Math.sin(Math::PI * k)).round; ss.y = 214 - (k * 16).round }
    ss.bitmap.dispose
    ss.dispose
  end

  def curtain
    dark = Sprite.new(viewport)                                           # darkness
    dark.bitmap = Bitmap.new(8, 8)
    dark.bitmap.fill_rect(0, 0, 8, 8, Color.new(6, 4, 12))
    dark.zoom_x = Graphics.width / 8.0
    dark.zoom_y = Graphics.height / 8.0
    dark.z = 60
    tick(0.8) { |k| dark.opacity = (255 * k).round }
    mis = char_bitmap("Followers/MISMAGIUS")                             # and in it, the shape of a Mismagius
    ms = nil
    if mis
      fb = Bitmap.new(mis.width / 4, mis.height / 4)
      fb.blt(0, 0, mis, Rect.new(0, 0, fb.width, fb.height))
      mis.dispose
      ms = sprite(fb, 2.0)
      ms.tone = Tone.new(-60, -90, -20, 120)
      ms.x = 40; ms.y = 120; ms.z = 61
    end
    cur = Sprite.new(viewport)                                            # drawing something closed, like a curtain
    cur.bitmap = Bitmap.new(Graphics.width, Graphics.height)
    cur.z = 62
    pbSEPlay("Anim/Darkness6", 70, 60) rescue nil
    tick(2.4) do |k|
      ms.opacity = (230 * [k * 3, 1.0].min).round if ms
      ms.x = (40 + ((Graphics.width - 140) * k)).round if ms
      w = (Graphics.width * k).round
      cur.bitmap.clear
      cur.bitmap.fill_rect(0, 0, w, Graphics.height, Color.new(30, 16, 48))
      (0...w).step(16) { |x| cur.bitmap.fill_rect(x, 0, 2, Graphics.height, Color.new(46, 26, 70)) }
      cur.opacity = 255
    end
    tick(0.6)
    @curtain = [dark, cur] + (ms ? [ms] : [])
  end

  def off(dur)
    all = ([@plate] + (@actors || []) + (@curtain || [])).compact
    w = Sprite.new(viewport)                                              # (White.)
    w.bitmap = Bitmap.new(8, 8)
    w.bitmap.fill_rect(0, 0, 8, 8, Color.new(255, 255, 255))
    w.zoom_x = Graphics.width / 8.0
    w.zoom_y = Graphics.height / 8.0
    w.z = 200
    peak = (safe?) ? 160 : 255
    tick(dur / 40.0) { |k| w.opacity = (peak * k).round }
    all.each { |s| s.bitmap.dispose if s.bitmap && !s.bitmap.disposed?; s.dispose }
    @plate = nil; @actors = []; @curtain = nil
    tick(0.4)
    tick(dur / 40.0) { |k| w.opacity = (peak * (1 - k)).round }
    w.bitmap.dispose
    w.dispose
    @vp.dispose if @vp && !@vp.disposed?
    @vp = nil
  end

  #------------------------------------------------------------------------------------------------- the rest
  def scar(n)
    n.times do
      pbSEPlay("Heartbeat Sub-Pulse", 90, 70) rescue nil
      if safe?
        $game_screen.start_tone_change(Tone.new(30, 30, 40, 0), 6)
      else
        $game_screen.start_flash(Color.new(240, 240, 255, 120), 10)
      end
      tick(0.5)
      $game_screen.start_tone_change(PrismfallStaging.map_tone, 10) if safe? && defined?(PrismfallStaging)
      tick(0.25)
    end
  end

  def glass_rain(secs)
    line = Sprite.new(viewport)                                           # one long line, then a hundred
    line.bitmap = Bitmap.new(Graphics.width, 80)
    line.z = 10
    pbSEPlay("Mirror Crack", 100, 60) rescue nil
    x = 0
    y = 30
    tick(0.5) do |k|
      nx = (Graphics.width * k).round
      line.bitmap.fill_rect(x, y, [nx - x, 1].max, 2, Color.new(230, 250, 255))
      x = nx
      y = [[y + rand(5) - 2, 6].max, 70].min
    end
    12.times do |i|
      bx = rand(Graphics.width)
      by = rand(70)
      6.times { |k| line.bitmap.fill_rect(bx + (k * (i.even? ? 3 : -3)), by + (k * 3), 2, 2, Color.new(220, 245, 255)) }
    end
    pbSEPlay("Glass Shatter Burst", 90, 70) rescue nil
    bits = Array.new((safe?) ? 30 : 70) do
      s = Sprite.new(viewport)
      s.bitmap = Bitmap.new(4, 6)
      s.bitmap.fill_rect(0, 0, 3, 5, Color.new(220, 246, 255, 230))
      s.bitmap.fill_rect(1, 1, 1, 2, Color.new(255, 255, 255))
      s.x = rand(Graphics.width)
      s.y = -rand(Graphics.height)
      s.z = 20
      s.angle = rand(360)
      s
    end
    speeds = bits.map { 60 + rand(90) }
    t0 = System.uptime
    last = t0
    tick(secs) do |k|
      now = System.uptime
      dt = now - last
      last = now
      bits.each_with_index do |s, i|
        s.y += (speeds[i] * dt).round
        s.angle += 6
        s.opacity = ((rand(4) == 0) ? 255 : 180) * (1 - (k * 0.5))     # glittering
      end
      line.opacity = (255 * (1 - k)).round
    end
    bits.each { |s| s.bitmap.dispose; s.dispose }
    line.bitmap.dispose
    line.dispose
    @vp.dispose if @vp && !@vp.disposed?
    @vp = nil
  end

  def wings_bitmap
    b = Bitmap.new(64, 40)
    6.times do |i|                                                        # six black wings from one point
      a = Math::PI * (0.15 + (i * 0.14))
      a2 = (i < 3) ? Math::PI - a : a
      18.times do |r|
        x = 32 + (Math.cos(a2 + Math::PI) * r * 1.6).round
        y = 34 - (Math.sin(a2) * r * 1.5).round
        b.fill_rect(x - 1, y, 3 - (r / 8), 2, Color.new(14, 8, 18, 230))
      end
    end
    return b
  end

  def six_wings(n)
    s = Sprite.new(viewport)
    s.bitmap = wings_bitmap
    s.ox = 32; s.oy = 34
    s.x = Graphics.width - 46
    s.y = 120
    s.zoom_y = 1.4
    s.opacity = 0
    n.times do |i|
      pbSEPlay("Anim/Wind1", 25, 50) rescue nil if i == 0
      tick(0.55) { |k| s.zoom_x = 1.5 * (0.25 + (0.75 * Math.sin(Math::PI * k))); s.opacity = (safe? ? 120 : 200) }
    end
    tick(0.3) { |k| s.opacity = ((safe? ? 120 : 200) * (1 - k)).round }
    s.bitmap.dispose
    s.dispose
    @vp.dispose if @vp && !@vp.disposed?
    @vp = nil
  end
end

def pfm_memory(kind = :town, dur = 24); PrismfallLucent.show(kind, dur); return true; end
def pfm_memory_note;                     PrismfallLucent.note;           return true; end
def pfm_memory_crack;                    PrismfallLucent.crack;          return true; end
def pfm_memory_curtain;                  PrismfallLucent.curtain;        return true; end
def pfm_memory_off(dur = 30);            PrismfallLucent.off(dur);       return true; end
def pfm_scar(n = 1);                     PrismfallLucent.scar(n);        return true; end
def pfm_glass_rain(secs = 3.0);          PrismfallLucent.glass_rain(secs); return true; end
def pfm_six_wings(n = 3);                PrismfallLucent.six_wings(n);   return true; end

def pfm_erase(*names)
  names.flatten.each do |n|
    $game_map.events.values.each { |e| e.erase if e.name == n.to_s }
  end
  return true
end

def pfm_ch13_kroll
  setBattleRule("canLose")
  Prismfall.set_field_rule(:MINDSCAPE) if defined?(Prismfall) && Prismfall.respond_to?(:set_field_rule)
  return TrainerBattle.start(:MERIDIAN_KROLL, "Sabine") ? true : false
end

if defined?(PrismfallStaging) && PrismfallStaging.respond_to?(:tone_rule)
  PrismfallStaging.tone_rule do
    if $game_map && $game_variables && [340, 343, 344].include?($game_map.map_id)
      step = $game_variables[PrismfallLucent::V_STEP].to_i
      next Tone.new(-62, -52, -6, 50) if step == 6 || step == 7          # the evening before the court
      next Tone.new(-14, -34, -44, 24) if step == 8 && $game_map.map_id != 344   # the evening session
    end
    next nil
  end
end

if defined?(Prismfall::Cutscene) && Prismfall::Cutscene.respond_to?(:define)
  Prismfall::Cutscene.define(:PF_ACT3_END) do
    background :color, color: [0, 0, 0]
    title "END OF ACT III"
  end
end

# the stand-in sets' actors: { "event name" => ["sheet", x, y, dir] } (look, place, facing; through, opacity 255)
def pfm_cast(list)
  list.each do |name, spec|
    sheet, x, y, dir = spec
    e = PrismfallStaging.char(name)
    next if !e
    e.character_name = sheet.to_s
    e.moveto(x, y) if x && y
    e.instance_variable_set(:@direction, dir || 2)
    e.instance_variable_set(:@pattern, 0)
    e.opacity = (sheet.to_s == "") ? 0 : 255
    e.through = true
  end
  return true
end
