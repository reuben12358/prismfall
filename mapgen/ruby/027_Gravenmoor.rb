#===============================================================================
# Prismfall Maps - 027 Gravenmoor, Chapter 15 "The Hollow Cathedral" (mapgen/ruby/027_Gravenmoor.rb, copied by build.py)
#-------------------------------------------------------------------------------
# story/34_SCRIPT_CH15.md; the events are mapgen/layouts/story_ch15.py on Gemini's Gravenmoor (380-394), Vigil (770 /
# 771), the Barrow, the Depths and the Hush (804-808), Duneholt's bazaar (200) and the war maps (920-930). Stage
# directions with no tile art, drawn in code (no art file). All of them soften under
# Prismfall::Cutscene.photosensitive? (no white frames, no bright pulses).
#   pfm_letterbox(on, dur = 16)   two black bars slide in / out (CE-1; they stay across message boxes)
#   pfm_echo(kind, dur = 24)      CE-1 "AF 290, Through Her Eyes": a grey-sepia plate over the screen, cross-fading:
#                                 :arena   Crownhaven's arena from high in the stands: the Choir in white (Ines in the
#                                          front row, a child of five in a ribbon beside her), Valen and the Crown on
#                                          the dais, brass machines with dials behind the loft, men in white coats
#                                 :vestry  a small stone room: a woman in a Warden's coat kneeling by the sleeping
#                                          child, who still glows; Ines at the door
#   pfm_echo_voss                 one of the white coats leans in to read a dial and pushes his hair back
#   pfm_echo_rise                 the Crown glows, the Choir's note rises, the dials climb
#   pfm_echo_break                the bell-crack: white, then the splinter across the arena into the child's chest
#   pfm_echo_glassfall            the white wave down the lower stands, left to right; forty people turn to glass
#   pfm_echo_run                  the eyes run down the stairs; the coat goes over the child and the light goes over
#   pfm_echo_valen                through the light, Valen on his knees, the Crown cracked
#   pfm_echo_door                 Ines takes the child; the door closes
#   pfm_echo_curtain              a Mismagius lays a hand over the child's eyes, the way you'd close a curtain
#   pfm_echo_off(dur = 30)        the plate lets go of the screen (the letterbox stays until pfm_letterbox(false))
#   pfm_behind(name, sheet = nil) the named event steps in behind the player (Kestrel following through Vane Hall)
#   pfm_in?(x1, y1, x2, y2)       the player stands inside that rectangle (strictly true / false)
#   pfm_translucent(opacity)      the player's own sprite thins (GO_ECHO's hand on the loft rail); 255 puts it back
#   pfm_ch15_patrol               the Steamline patrol: Rider Torvald + Rider Esk, double, :BLEED; true on a win
#   pfm_ch15_cage                 Cage-Warden Hesk, single, :BLEED; true on a win
#   pfm_ch15_k6                   K6 on :HOLLOW_CATHEDRAL (the rival rule: a loss goes on); true on a win
#   pfm_ruin_unlocked?            the Ledger is full (strictly true / false)
# Tone rule: Gravenmoor's fog-grey holds on 928 at night while pfm :ch15_night is set (the cage, :free).
#===============================================================================
module PrismfallGravenmoor
  module_function

  V_STEP = 136
  W = 256          # plates are drawn at half size and shown at zoom 2 (chunky pixels, like the tiles)
  H = 192
  TYPE_RGB = [[168, 168, 120], [192, 48, 40], [168, 144, 240], [160, 64, 160], [224, 192, 104], [184, 160, 56],
              [168, 184, 32], [112, 88, 152], [184, 184, 208], [240, 128, 48], [104, 144, 240], [120, 200, 80],
              [248, 208, 48], [248, 88, 136], [152, 216, 216], [112, 56, 248], [112, 88, 72], [238, 153, 172]]
  CROWD = [[14, 150], [30, 158], [46, 149], [62, 160], [78, 151], [94, 159], [110, 150], [126, 161], [142, 150],
           [158, 158], [174, 149], [190, 160], [206, 151], [222, 159], [238, 150], [22, 172], [54, 176], [86, 171],
           [118, 177], [150, 172], [182, 176], [214, 171], [246, 177]]
  CHILD = [136, 104]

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

  def full(col, z)
    s = Sprite.new(viewport)
    s.bitmap = Bitmap.new(8, 8)
    s.bitmap.fill_rect(0, 0, 8, 8, col)
    s.zoom_x = Graphics.width / 8.0
    s.zoom_y = Graphics.height / 8.0
    s.z = z
    s.opacity = 0
    return s
  end

  def drop(*sprites)
    sprites.flatten.compact.each do |s|
      next if s.disposed?
      s.bitmap.dispose if s.bitmap && !s.bitmap.disposed?
      s.dispose
    end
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

  def dial(b, x, y, k)                                   # a brass dial, its needle at k (0..1)
    ellipse(b, x, y, 5, 5, c(232, 222, 190))
    a = Math::PI * (1.0 - k)
    3.times { |i| b.set_pixel(x + (Math.cos(a) * i).round, y - (Math.sin(a) * i).round, c(140, 30, 20)) }
  end

  #------------------------------------------------------------------------------------------------- the letterbox
  def letterbox(on, dur)
    h = 48
    if on
      return if @bars
      @bars = [0, 1].map do |i|
        s = Sprite.new(viewport)
        s.bitmap = Bitmap.new(Graphics.width, h)
        s.bitmap.fill_rect(0, 0, Graphics.width, h, c(0, 0, 0))
        s.z = 300
        s.y = (i == 0) ? -h : Graphics.height
        s
      end
      tick(dur / 20.0) { |k| @bars[0].y = (-h + (h * k)).round; @bars[1].y = (Graphics.height - (h * k)).round }
      @bars[0].y = 0; @bars[1].y = Graphics.height - h
    else
      return if !@bars
      tick(dur / 20.0) { |k| @bars[0].y = (-h * k).round; @bars[1].y = (Graphics.height - h + (h * k)).round }
      drop(@bars)
      @bars = nil
      close if !@plate
    end
  end

  def close
    @vp.dispose if @vp && !@vp.disposed?
    @vp = nil
  end

  #------------------------------------------------------------------------------------------------- the plates
  def arena_plate
    b = Bitmap.new(W, H)
    H.times { |y| k = y / H.to_f; b.fill_rect(0, y, W, 1, c(196 - (k * 60).round, 186 - (k * 60).round, 168 - (k * 56).round)) }
    b.fill_rect(0, 0, W, 30, c(120, 112, 104))                            # the far wall of the bowl, in shadow
    (0...W).step(10) { |x| b.fill_rect(x, 24, 6, 6, c(150, 140, 128)) }    # the far stands, tiny
    b.fill_rect(20, 44, 216, 8, c(140, 116, 88))                          # the Choir loft
    b.fill_rect(20, 52, 216, 3, c(96, 80, 62))
    [[26, 20], [196, 20]].each do |x, y|                                  # behind it, half-hidden: brass machines
      b.fill_rect(x, y, 34, 24, c(150, 116, 60))
      b.fill_rect(x + 2, y + 2, 30, 20, c(176, 140, 74))
      3.times { |k| dial(b, x + 7 + (k * 10), y + 9, 0.2) }
      b.fill_rect(x + 14, y + 17, 3, 3, c(255, 214, 90))                  # little gold sunburst plates
      [[-2, 0], [2, 0], [0, -2], [0, 2]].each { |dx, dy| b.set_pixel(x + 15 + dx, y + 18 + dy, c(246, 190, 60)) }
    end
    [[66, 26], [186, 26], [176, 28]].each { |x, y| figure(b, x, y, c(238, 238, 232), 16) }   # men in white coats
    ellipse(b, 128, 84, 44, 14, c(214, 204, 186))                         # the dais
    ellipse(b, 128, 82, 40, 12, c(228, 220, 204))
    figure(b, 128, 58, c(246, 246, 240), 24)                              # Valen, the Crown on his head
    18.times do |i|                                                       # eighteen Plates around it
      a = Math::PI * 2 * i / 18.0
      r, g, bl = TYPE_RGB[i]
      b.fill_rect(128 + (Math.cos(a) * 30).round, 82 + (Math.sin(a) * 9).round, 3, 2, c(r, g, bl))
    end
    18.times do |i|                                                       # the Choir in white, eighteen of them
      x = 52 + (i * 9) + ((i >= 9) ? 6 : 0)
      figure(b, x, 96 + ((i % 2) * 3), c(240, 240, 236), 13)
    end
    figure(b, 127, 99, c(255, 248, 226), 14)                              # the front row: Ines, her hair pinned up
    ellipse(b, 127, 99, 3, 2, c(120, 84, 60))
    figure(b, CHILD[0], CHILD[1], c(250, 250, 244), 9)                    # and a little thing in a Choir ribbon
    b.fill_rect(CHILD[0] - 2, CHILD[1] + 5, 5, 1, c(230, 200, 90))
    b.fill_rect(0, 124, W, 4, c(120, 110, 100))                           # the rail of the lower stands
    [136, 164].each { |y| b.fill_rect(0, y, W, 2, c(150, 138, 124)) }      # their tiers, falling away below you
    CROWD.each { |x, y| crowd_head(b, x, y, false) }
    b.fill_rect(112, 128, 32, H - 128, c(170, 158, 142))                  # the stair down
    (132...H).step(6) { |y| b.fill_rect(112, y, 32, 1, c(140, 128, 114)) }
    return b
  end

  def crowd_head(b, x, y, glass)
    col = glass ? c(226, 242, 248) : c(96 + ((x * 7) % 50), 80 + ((x * 5) % 40), 78 + ((y * 3) % 40))
    ellipse(b, x, y - 8, 4, 4, glass ? c(240, 250, 255) : c(206, 176, 150))
    ellipse(b, x, y, 6, 6, col)
    b.fill_rect(x - 6, y, 12, 8, col)
    b.set_pixel(x - 2, y - 9, c(255, 255, 255)) if glass
  end

  def vestry_plate
    b = Bitmap.new(W, H)
    b.fill_rect(0, 0, W, H, c(40, 38, 46))
    (0...W).step(24) { |x| (0...120).step(12) { |y| b.fill_rect(x + ((y / 12) % 2) * 12, y, 23, 11, c(58, 55, 64)) } }   # stone
    b.fill_rect(0, 120, W, 72, c(70, 64, 60))                             # the floor
    (124...H).step(10) { |y| b.fill_rect(0, y, W, 1, c(58, 54, 52)) }
    b.fill_rect(196, 40, 34, 82, c(84, 62, 44))                           # the door
    b.fill_rect(199, 43, 28, 79, c(104, 78, 54))
    b.fill_rect(222, 84, 3, 3, c(200, 170, 90))
    figure(b, 184, 86, c(236, 236, 232), 36)                              # Ines at the door, in Choir white
    ellipse(b, 184, 86, 4, 3, c(120, 84, 60))
    b.fill_rect(30, 20, 14, 26, c(30, 34, 54))                            # a slit window, night in it
    b.fill_rect(84, 132, 60, 10, c(96, 86, 80))                           # a bench of folded vestments
    ellipse(b, 114, 128, 20, 6, c(246, 246, 236))                         # the child, asleep
    ellipse(b, 96, 126, 5, 5, c(232, 206, 180))
    ellipse(b, 114, 126, 28, 12, c(255, 255, 240, 60))                    # and still faintly glowing
    b.fill_rect(140, 98, 20, 42, c(40, 48, 78))                           # a woman in a Warden's coat, kneeling
    b.fill_rect(134, 124, 34, 18, c(40, 48, 78))
    ellipse(b, 150, 92, 7, 7, c(52, 46, 60))                              # no face you can see
    b.fill_rect(138, 104, 4, 16, c(200, 170, 90))                         # the coat's braid
    return b
  end

  def show(kind, dur)
    old = @plate
    @kind = kind
    @plate = sprite((kind == :vestry) ? vestry_plate : arena_plate)
    @plate.tone = (kind == :vestry) ? Tone.new(-30, -34, -20, 150) : Tone.new(10, -4, -30, 190)   # grey-sepia
    @plate.z = 10
    tick(dur / 20.0) do |k|
      @plate.opacity = (255 * k).round
      old.opacity = (255 * (1 - k)).round if old && !old.disposed?
    end
    @plate.opacity = 255
    drop(old, @extras)
    @extras = []
  end

  def voss
    return if !@plate || @kind != :arena
    b = @plate.bitmap
    pbSEPlay("Voltorb Flip mark", 60, 90) rescue nil
    tick(0.5)
    b.fill_rect(60, 24, 14, 24, c(176, 140, 74))                          # he leans in to the dial
    figure(b, 62, 28, c(244, 244, 238), 16)
    tick(0.7)
    b.fill_rect(60, 27, 4, 2, c(206, 176, 150))                           # and pushes his hair out of his eyes
    b.fill_rect(59, 25, 6, 2, c(214, 180, 96))
    tick(0.9)
  end

  def rise
    return if !@plate || @kind != :arena
    b = @plate.bitmap
    glow = sprite(Bitmap.new(40, 24), 2.0)
    ellipse(glow.bitmap, 20, 12, 18, 10, c(255, 250, 220, 150))
    glow.x = 216; glow.y = 104; glow.z = 12; glow.blend_type = 1
    (@extras ||= []) << glow
    6.times do |i|
      pbSEPlay("Anim/Sing", 50 + (i * 6), 70 + (i * 10)) rescue nil       # the Choir's note rises
      [[26, 20], [196, 20]].each { |x, y| 3.times { |k| dial(b, x + 7 + (k * 10), y + 9, 0.2 + (i * 0.15)) } }   # the dials climb
      tick(0.4) { |k| glow.opacity = ((safe? ? 90 : 200) * (i + k) / 6.0).round }
    end
  end

  def flash_white(peak, secs)
    w = full(c(255, 255, 255), 50)
    peak = [peak, 120].min if safe?
    tick(secs) { |k| w.opacity = (peak * Math.sin(Math::PI * [k * 1.4, 1.0].min)).round }
    drop(w)
  end

  def break_bell
    return if !@plate
    pbSEPlay("Mirror Crack", 100, 60) rescue nil                          # a sound like a bell breaking
    pbSEPlay("Anim/HealBell", 100, 40) rescue nil
    flash_white(255, 0.8)
    b = @plate.bitmap
    b.fill_rect(127, 56, 1, 6, c(20, 20, 30))                             # the Crown, cracked
    streak = Sprite.new(viewport)                                         # a splinter of colourless light, very fast
    streak.bitmap = Bitmap.new(12, 4)
    streak.bitmap.fill_rect(0, 1, 12, 2, c(255, 255, 255))
    streak.bitmap.fill_rect(8, 0, 4, 4, c(226, 250, 255))
    streak.z = 40
    x0, y0, x1, y1 = 256.0, 116.0, CHILD[0] * 2.0, (CHILD[1] * 2.0) + 12
    tick(0.25) { |k| streak.x = (x0 + ((x1 - x0) * k)).round; streak.y = (y0 + ((y1 - y0) * k)).round }
    drop(streak)
    pbSEPlay("Anim/Saint7", 70, 120) rescue nil
    halo = sprite(Bitmap.new(24, 24), 2.0)                                # the child doesn't fall down; just stands, glowing
    ellipse(halo.bitmap, 12, 12, 10, 10, c(255, 255, 250, 170))
    halo.x = (CHILD[0] * 2) - 24; halo.y = (CHILD[1] * 2) - 14; halo.z = 12; halo.blend_type = 1
    (@extras ||= []) << halo
    tick(1.2) { |k| halo.opacity = ((safe? ? 110 : 230) * k).round }
  end

  def glassfall
    return if !@plate || @kind != :arena
    b = @plate.bitmap
    wave = Sprite.new(viewport)                                           # a white wave down the lower stands
    wave.bitmap = Bitmap.new(60, 140)
    60.times { |x| wave.bitmap.fill_rect(x, 0, 1, 140, c(255, 255, 255, (200 * Math.sin(Math::PI * x / 60.0)).round)) }
    wave.z = 30; wave.y = 250
    wave.opacity = safe? ? 110 : 230
    order = CROWD.sort_by { |x, _y| x }
    done = 0
    pbSEPlay("Anim/Ice8", 80, 70) rescue nil
    tick(3.2) do |k|
      wave.x = (-60 + ((Graphics.width + 60) * k)).round
      while done < order.length && (order[done][0] * 2) < wave.x + 20
        crowd_head(b, order[done][0], order[done][1], true)               # people stop, mid-movement, and turn to glass
        pbSEPlay("Mining ping", 40, 150 - (done * 2)) rescue nil if done.even?
        done += 1
      end
    end
    drop(wave)
    tick(0.6)
  end

  def run_down
    return if !@plate
    pbSEPlay("Anim/Wind1", 70, 120) rescue nil                            # the eyes run: down the stairs, against the crowd
    y0 = @plate.y
    tick(1.4) do |k|
      @plate.y = (y0 - (150 * k)).round
      @plate.x = ((k * 40).round.even? ? 2 : -2)
      (@extras || []).each { |s| s.oy = ((150 * k) / s.zoom_y).round if !s.disposed? }
    end
    @plate.x = 0
    dark = full(c(18, 22, 40), 35)                                        # a Warden's coat over both of them
    tick(0.5) { |k| dark.opacity = (255 * k).round }
    pbSEPlay("Anim/Water5", 80, 60) rescue nil                            # and the light goes over
    w = full(c(255, 255, 255), 36)
    tick(1.0) { |k| w.opacity = ((safe? ? 90 : 210) * Math.sin(Math::PI * k)).round }
    drop(w)
    (@extras ||= []) << dark
  end

  def valen
    b = Bitmap.new(64, 64)                                                # through the light, on the dais
    ellipse(b, 32, 56, 30, 7, c(228, 220, 204, 200))
    b.fill_rect(24, 30, 16, 20, c(246, 246, 240))                         # Valen on his knees
    b.fill_rect(20, 46, 26, 8, c(246, 246, 240))
    ellipse(b, 32, 24, 6, 6, c(232, 206, 180))
    b.fill_rect(26, 16, 12, 3, c(230, 200, 90))                           # the Crown, cracked
    b.fill_rect(31, 14, 1, 6, c(30, 20, 20))
    s = sprite(b, 3.0)
    s.x = (Graphics.width - 192) / 2; s.y = 96; s.z = 37
    s.tone = Tone.new(10, -4, -30, 150)
    (@extras ||= []) << s
    tick(0.8) { |k| s.opacity = (255 * k).round }
  end

  def door
    return if !@plate || @kind != :vestry
    b = @plate.bitmap
    tick(0.6)
    b.fill_rect(84, 114, 62, 22, c(70, 64, 60))                           # Ines takes the child
    b.fill_rect(84, 132, 60, 10, c(96, 86, 80))
    ellipse(b, 178, 100, 7, 5, c(246, 246, 236))
    tick(0.9)
    b.fill_rect(176, 80, 20, 44, c(58, 55, 64))                           # and she is through it
    pbSEPlay("Door exit", 80, 80) rescue nil                              # the door closes
    b.fill_rect(196, 40, 34, 82, c(64, 48, 36))
    tick(1.0)
  end

  def curtain
    return if !@plate
    mis = (pbResolveBitmap("Graphics/Characters/Followers/MISMAGIUS") rescue nil)
    ms = nil
    if mis
      src = Bitmap.new(mis)
      fb = Bitmap.new(src.width / 4, src.height / 4)
      fb.blt(0, 0, src, Rect.new(0, 0, fb.width, fb.height))
      src.dispose
      ms = sprite(fb, 2.0)                                                # a Mismagius rises out of the dark, gently
      ms.tone = Tone.new(-40, -60, -10, 140)
      ms.x = 130; ms.y = 300; ms.z = 20
    end
    pbSEPlay("Anim/Darkness6", 60, 70) rescue nil
    tick(1.6) do |k|
      next if !ms
      ms.opacity = (220 * k).round
      ms.y = (300 - (110 * k)).round
    end
    b = @plate.bitmap                                                     # and lays a hand over the child's eyes
    tick(1.0) { |k| b.fill_rect(88, 122, (16 * k).round + 1, 5, c(60, 40, 90)) }
    b.fill_rect(84, 110, 62, 20, c(70, 64, 60))                           # the glow goes out, like a curtain closing
    ellipse(b, 114, 128, 20, 6, c(214, 214, 206))
    ellipse(b, 96, 126, 5, 5, c(212, 190, 168))
    b.fill_rect(88, 122, 17, 5, c(60, 40, 90))
    tick(0.8) { |k| ms.opacity = (220 * (1 - k)).round if ms }
    drop(ms)
  end

  def off(dur)
    all = ([@plate] + (@extras || [])).compact
    tick(dur / 20.0) { |k| all.each { |s| s.opacity = [s.opacity, (255 * (1 - k)).round].min if !s.disposed? } }
    drop(all)
    @plate = nil; @extras = []
    close if !@bars
  end

  #------------------------------------------------------------------------------------------------- Hindmoor's deep pool
  # (A ferry, small and far off, going out over black water. Somebody at the rail is holding a child.) The PC can't
  # look away for a second. Then it's just a pool.
  def ferry_plate
    b = Bitmap.new(W, H)
    b.fill_rect(0, 0, W, H, c(6, 8, 14))                                  # night
    b.fill_rect(0, 96, W, H - 96, c(10, 14, 24))                          # black water
    (100...H).step(9) { |y| (((y * 7) % 23)...W).step(46) { |x| b.fill_rect(x, y, 12, 1, c(34, 44, 66)) } }
    b.fill_rect(118, 86, 30, 6, c(44, 40, 40))                            # the ferry, small and far off
    b.fill_rect(122, 92, 22, 3, c(30, 28, 30))
    b.fill_rect(131, 70, 2, 16, c(44, 40, 40))                            # its mast
    ellipse(b, 132, 69, 2, 2, c(250, 226, 150))                           # and one lamp
    ellipse(b, 132, 69, 6, 5, c(250, 226, 150, 40))
    figure(b, 141, 77, c(70, 74, 92), 9)                                  # somebody at the rail
    ellipse(b, 144, 82, 2, 2, c(232, 232, 224))                           # holding a child
    (0...5).each { |i| b.fill_rect(120 + (i * 5), 98 + (i * 3), 14 - (i * 2), 1, c(250, 226, 150, 90 - (i * 16))) }   # the lamp on the water
    return b
  end

  def pool_vision
    return true if !safe?
    s = sprite(ferry_plate)
    s.z = 10
    s.tone = Tone.new(-10, -6, 12, 60)
    pbSEPlay("Anim/Water1", 50, 60) rescue nil
    tick(0.9) { |k| s.opacity = (235 * k).round }
    tick(1.6) { |k| s.opacity = 235 }                                       # you can't look away
    tick(0.5) { |k| s.opacity = (235 * (1 - k)).round }
    drop(s)
    close if !@bars && !@plate
    return true
  end

  #------------------------------------------------------------------------------------------------- Gym 14
  PEW_HOMES = { "Pew1L" => [13, 19], "Pew1R" => [14, 19], "Pew2L" => [13, 14], "Pew2R" => [14, 14],
                "Pew3L" => [16, 12], "Pew3R" => [17, 12] }                 # gravenmoor_gym.py, the Sexton's reset

  # The pews stay in the nave: between the pillar rows, and never on a square next to a bell or the Sexton (a bell can
  # always be rung from every side, and the Sexton can always be asked). mapgen/puzzles/cathedral.py READS these two
  # tables and PEW_HOMES from this file, so the proof and the engine share one source.
  NAVE_ZONE = [9, 10, 19, 21]                                              # x1, y1, x2, y2
  NAVE_KEEP_CLEAR = [[10, 10], [17, 14], [19, 14], [18, 13], [18, 15], [10, 21], [12, 21], [11, 20], [17, 21], [19, 21], [18, 20]]

  def pew_cell_ok?(x, y)
    return false if x < NAVE_ZONE[0] || x > NAVE_ZONE[2] || y < NAVE_ZONE[1] || y > NAVE_ZONE[3]
    return !NAVE_KEEP_CLEAR.include?([x, y])
  end

  # a Living Nave pew pushed one square the way the player faces (391's pew events): PrismfallPuzzles.push_pair inside
  # the zone, then the twin rule's store (the Dead Nave reads :g14_pews)
  def pew_push(a, b)
    return false if !defined?(PrismfallPuzzles) || !$game_player
    ea, eb = pfp_ev(a), pfp_ev(b)
    return false if !ea || !eb
    dx, dy = { 2 => [0, 1], 4 => [-1, 0], 6 => [1, 0], 8 => [0, -1] }[$game_player.direction] || [0, 0]
    if [ea, eb].any? { |e| !pew_cell_ok?(e.x + dx, e.y + dy) }
      pbSEPlay("Player bump", 70, 80) rescue nil
      return false
    end
    return false if !PrismfallPuzzles.push_pair(a, b)
    pbSEPlay("Strength push", 75, 100) rescue nil
    h = {}
    PEW_HOMES.each_key { |nm| ev = pfp_ev(nm); h[nm] = [ev.x, ev.y] if ev }
    PrismfallPuzzles.store[:g14_pews] = h
    pfp_save(:g14_pews_391, PEW_HOMES.keys)
    return true
  end

  # the Living Nave as it stood, before CE-1's actors take their marks (the pews pushed for the Dead Nave go home)
  def pews_home
    return false if !$game_map || $game_map.map_id != 391
    PEW_HOMES.each do |name, (x, y)|
      ev = $game_map.events.values.find { |e| e.name == name }
      ev.moveto(x, y) if ev && (ev.x != x || ev.y != y)
    end
    PrismfallPuzzles.store[:g14_pews] = PEW_HOMES.transform_values(&:dup) if defined?(PrismfallPuzzles)
    return true
  end

  # 393, the first time the echo walks: (The grey figure that follows your steps is a woman in a Warden's coat. She
  # has no face you can see. She stops on the plate and stays, patiently, as if she's done this before.)
  def echo_stays
    ev = $game_map.events.values.find { |e| e.name == "Morwen's echo" }
    return false if !ev
    3.times do |i|                                                         # she settles on the plate
      ev.opacity = 120 + (i * 28)
      tick(0.2)
    end
    ev.instance_variable_set(:@direction, 2)                               # and turns to where you are; no face
    pbSEPlay("Anim/HealBell", 55, 60) rescue nil
    tick(1.0)                                                              # patiently
    return true
  end

  #------------------------------------------------------------------------------------------------- the rest
  def behind(name, sheet)
    ev = PrismfallStaging.char(name)
    return false if !ev || !$game_player
    dx, dy = { 2 => [0, -1], 4 => [1, 0], 6 => [-1, 0], 8 => [0, 1] }[$game_player.direction] || [0, 1]
    spots = [[dx, dy], [dy, dx], [-dy, -dx], [-dx, -dy]].map { |ox, oy| [$game_player.x + ox, $game_player.y + oy] }
    spot = spots.find { |x, y| $game_map.passable?(x, y, 0) && $game_map.events.values.none? { |e| e.x == x && e.y == y && !e.through && e != ev } }
    return false if !spot
    ev.character_name = sheet.to_s if sheet
    ev.moveto(spot[0], spot[1])
    ev.through = true
    ev.instance_variable_set(:@direction, $game_player.direction)
    PrismfallStaging.fade(ev, 0, 255, 10)
    return true
  end

  def battle(*trainer, double: false, field: :BLEED, can_lose: false)
    setBattleRule(double ? "double" : "single")
    setBattleRule("canLose") if can_lose
    Prismfall.set_field_rule(field) if field && defined?(Prismfall) && Prismfall.respond_to?(:set_field_rule)
    return TrainerBattle.start(*trainer) ? true : false
  end
end

def pfm_letterbox(on = true, dur = 16); PrismfallGravenmoor.letterbox(on, dur); return true; end
def pfm_echo(kind = :arena, dur = 24);  PrismfallGravenmoor.show(kind, dur);    return true; end
def pfm_echo_voss;                      PrismfallGravenmoor.voss;               return true; end
def pfm_echo_rise;                      PrismfallGravenmoor.rise;               return true; end
def pfm_echo_break;                     PrismfallGravenmoor.break_bell;         return true; end
def pfm_echo_glassfall;                 PrismfallGravenmoor.glassfall;          return true; end
def pfm_echo_run;                       PrismfallGravenmoor.run_down;           return true; end
def pfm_echo_valen;                     PrismfallGravenmoor.valen;              return true; end
def pfm_echo_door;                      PrismfallGravenmoor.door;               return true; end
def pfm_echo_curtain;                   PrismfallGravenmoor.curtain;            return true; end
def pfm_echo_off(dur = 30);             PrismfallGravenmoor.off(dur);           return true; end
def pfm_behind(name, sheet = nil);      return PrismfallGravenmoor.behind(name, sheet); end
def pfm_pool_vision;                    return PrismfallGravenmoor.pool_vision;         end
def pfm_g14_pews_home;                  return PrismfallGravenmoor.pews_home;           end
def pfm_g14_pew_push(a, b);             return PrismfallGravenmoor.pew_push(a, b);      end
def pfm_g14_echo_stays;                 return PrismfallGravenmoor.echo_stays;          end

def pfm_in?(x1, y1, x2, y2)
  return false if !$game_player
  return $game_player.x.between?(x1, x2) && $game_player.y.between?(y1, y2)
end

def pfm_translucent(opacity = 255)
  return false if !$game_player
  $game_player.opacity = opacity
  return true
end

def pfm_ch15_patrol
  return PrismfallGravenmoor.battle(:ASHKAAR_OFFICER, "Rider Torvald", 0, :ASHKAAR_SOLDIER, "Rider Esk", 0, double: true)
end

def pfm_ch15_cage
  return PrismfallGravenmoor.battle(:ASHKAAR_OFFICER, "Cage-Warden Hesk", 0)
end

def pfm_ch15_k6
  return Prismfall.rival_battle(:RIVAL_KESTREL, "Kestrel", 6, field: :HOLLOW_CATHEDRAL, can_lose: true) ? true : false
end

def pfm_ruin_unlocked?
  return false if !defined?(Prismfall::Ledger)
  return (Prismfall::Ledger.ruin_unlocked? ? true : false) if Prismfall::Ledger.respond_to?(:ruin_unlocked?)
  return (Prismfall::Ledger.respond_to?(:full?) && Prismfall::Ledger.full?) ? true : false
end

if defined?(PrismfallStaging) && PrismfallStaging.respond_to?(:tone_rule)
  PrismfallStaging.tone_rule do
    next Tone.new(-80, -72, -30, 60) if $game_map && $game_map.map_id == 928 && defined?(pfm?) && pfm?(:ch15_night)
    next nil
  end
end
