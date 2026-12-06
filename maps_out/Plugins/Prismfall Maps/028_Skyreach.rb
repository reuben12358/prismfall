#===============================================================================
# Prismfall Maps - 028 Skyreach and the Glass Road, Chapters 12-13 (mapgen/ruby/028_Skyreach.rb, copied by build.py)
#-------------------------------------------------------------------------------
# Stage directions with no tile art, drawn in code (no art file); events: mapgen/layouts/story_ch12.py and
# story_ch13.py. Everything softens under Prismfall::Cutscene.photosensitive? (no white frames, dimmer lightning).
#   pfm_deck(:on)         Ch12 "The mail-ship" (story/31): the deck in the late afternoon, sacks lashed everywhere, a
#                         Pelipper asleep on every rail; ahead, out of the plain, a needle of masts and gantries a mile
#                         high going up into a wall of cloud that never moves. A plate over the whole screen that stays
#                         while the message boxes play over it.
#   pfm_deck(:lightning)  lightning walks along the inside of the cloud like veins
#   pfm_deck(:wyrm)       something moves in the storm wall: very big, very dark, along the lightning, and gone
#   pfm_deck(:shadow)     the ship drops into the shadow of the spire (ends on black; the map is left black too)
#   pfm_deck(:off)        the plate goes (call pfm_fade_in after it)
#   pfm_glitter(n)        Ch13 "The Scar" (story/32): halfway up the Crownwall a wide patch glitters, as if somebody
#                         threw a handful of glass at the stone and it stuck (n glints across the top of the screen)
#   pfm_mere_city(on)     Ch13 "Behind, Welcome": in the water the far shore has a city on it, white colonnades and an
#                         upside-down city hanging over them (a pale plate over the lower screen; :off fades it out)
#===============================================================================
module PrismfallSkyreach
  module_function

  W = 256          # drawn at half size and shown at zoom 2 (chunky pixels, like the tiles)
  H = 192

  def safe?; return defined?(PrismfallStaging) && PrismfallStaging.safe?; end
  def c(r, g, b, a = 255); return Color.new(r, g, b, a); end

  def tick(secs)
    t0 = System.uptime
    until System.uptime - t0 >= secs
      yield((System.uptime - t0) / secs) if block_given?
      Graphics.update
      Input.update
      pbUpdateSceneMap
    end
  end

  def viewport
    if !@vp || @vp.disposed?
      @vp = Viewport.new(0, 0, Graphics.width, Graphics.height)
      @vp.z = 99980                                       # over the map and its pictures, under the message box
    end
    return @vp
  end

  def sprite(bmp, z = 0)
    s = Sprite.new(viewport)
    s.bitmap = bmp
    s.zoom_x = s.zoom_y = 2.0
    s.z = z
    return s
  end

  def disc(b, cx, cy, r, col)
    (-r..r).each do |dy|
      w = Math.sqrt([r * r - dy * dy, 0].max).round
      b.fill_rect(cx - w, cy + dy, w * 2 + 1, 1, col)
    end
  end

  # ---------------------------------------------------------------------------- the mail-ship's deck
  def deck_plate
    b = Bitmap.new(W, H)
    # the late-afternoon sky under the storm: gold low down, grey-violet higher
    (0...132).each do |y|
      k = y / 132.0
      b.fill_rect(0, y, W, 1, c((96 + 140 * k).round, (90 + 100 * k).round, (110 + 30 * k).round))
    end
    # the plain south of the Crownwall, far below
    b.fill_rect(0, 126, W, 14, c(92, 104, 86))
    b.fill_rect(0, 126, W, 1, c(150, 150, 120))
    # the needle: masts and gantries a mile high, up into the cloud
    (34..132).each do |y|
      w = (3 + (y - 34) * 9 / 98.0).round
      b.fill_rect(150 - w / 2, y, w, 1, c(44, 46, 60))
    end
    (40..124).step(9) do |y|
      w = 8 + (y - 40) / 6
      b.fill_rect(150 - w, y, w * 2, 2, c(58, 60, 74))           # gantries
      b.fill_rect(150 - w - 1, y + 2, 2, 3, c(58, 60, 74))
    end
    srand(1290)
    40.times do
      y = 44 + rand(84)
      x = 150 + rand(9) - 4
      b.fill_rect(x, y, 1, 1, c(255, 212, 130))                  # everything is lit
    end
    [[136, 70], [164, 92], [140, 108]].each do |x, y|             # airships nosed into their cradles
      b.fill_rect(x - 6, y, 12, 4, c(150, 140, 120))
      b.fill_rect(x - 4, y - 1, 8, 1, c(170, 160, 140))
    end
    # the storm wall that never moves (the Stormfront, the Sky Plate's own weather)
    b.fill_rect(0, 0, W, 46, c(54, 56, 72))
    (0..W).step(14) do |x|
      r = 9 + (x * 7 % 6)
      disc(b, x, 46 + (x * 5 % 7), r, c(54, 56, 72))
      disc(b, x + 3, 50 + (x * 5 % 7), r - 4, c(70, 72, 90))
    end
    (0..W).step(22) { |x| disc(b, x + 8, 20 + (x % 9), 12, c(46, 48, 62)) }
    # the deck: the rail, planks, sacks lashed everywhere, a Pelipper asleep on every rail
    b.fill_rect(0, 148, W, 44, c(112, 76, 48))
    (150..190).step(6) { |y| b.fill_rect(0, y, W, 1, c(86, 56, 34)) }
    b.fill_rect(0, 138, W, 3, c(96, 62, 38))
    (4..W).step(18) { |x| b.fill_rect(x, 141, 3, 8, c(90, 58, 36)) }
    [[18, 166], [46, 174], [34, 158], [206, 168], [232, 176], [220, 157], [96, 182]].each do |x, y|
      disc(b, x, y, 7, c(198, 180, 140))
      disc(b, x - 2, y - 2, 3, c(214, 198, 160))
      b.fill_rect(x - 7, y, 15, 1, c(120, 96, 60))                # the lashing
      b.fill_rect(x, y - 7, 1, 15, c(120, 96, 60))
    end
    begin
      pel = Bitmap.new("Graphics/Characters/Followers/PELIPPER")
      fw = pel.width / 4
      fh = pel.height / 4
      [[24, 112], [92, 114], [196, 112]].each do |x, y|
        b.stretch_blt(Rect.new(x, y, fw / 2, fh / 2), pel, Rect.new(0, 0, fw, fh))
      end
      pel.dispose
    rescue StandardError
      [[34, 134], [102, 134], [206, 134]].each { |x, y| disc(b, x, y, 5, c(236, 236, 228)) }
    end
    return b
  end

  def veins(seed)
    b = Bitmap.new(W, 60)
    srand(seed)
    col = safe? ? c(170, 180, 220, 160) : c(220, 228, 255)
    3.times do
      x = rand(W)
      y = 4 + rand(10)
      14.times do
        nx = x + rand(17) - 4
        ny = y + rand(4) + 1
        n = [(nx - x).abs, (ny - y).abs, 1].max
        n.times { |i| b.fill_rect(x + (nx - x) * i / n, y + (ny - y) * i / n, 1, 1, col) }
        x = nx
        y = ny
        break if y > 54
      end
    end
    return b
  end

  def wyrm_bitmap
    b = Bitmap.new(220, 40)
    60.times do |i|
      x = 8 + i * 3.4
      y = 20 + Math.sin(i / 7.0) * 9
      r = (i < 8) ? 5 + i / 3 : (i > 48) ? [9 - (i - 48) / 2, 2].max : 8
      disc(b, x.round, y.round, r, c(18, 20, 28, 235))
    end
    return b
  end

  def deck(kind)
    case kind
    when :on
      deck(:off) if @deck
      @deck = sprite(deck_plate, 0)
      @black = sprite(Bitmap.new(W, H), 10)
      @black.bitmap.fill_rect(0, 0, W, H, c(0, 0, 0))
      tick(0.6) { |k| @black.opacity = (255 * (1 - k)).round }
      @black.opacity = 0
    when :lightning
      2.times do |i|
        v = sprite(veins(290 + i * 7 + rand(50)), 2)
        v.y = 4
        pbSEPlay("Anim/Thunder1", safe? ? 30 : 55, 70 + rand(20)) rescue nil
        tick(0.18)
        v.opacity = 120
        tick(0.12)
        v.bitmap.dispose
        v.dispose
        tick(0.25)
      end
    when :wyrm
      w = sprite(wyrm_bitmap, 3)
      w.x = -440
      w.y = 34
      w.opacity = 0
      v = sprite(veins(23), 2)
      v.y = 4
      v.opacity = 0
      pbSEPlay("Anim/Thunder9", safe? ? 25 : 45, 55) rescue nil
      tick(2.6) do |k|
        w.x = (-440 + 760 * k).round
        w.opacity = (210 * Math.sin(Math::PI * k)).round
        v.opacity = ((k * 10).floor.even?) ? (safe? ? 70 : 160) : 0
      end
      [w, v].each { |s| s.bitmap.dispose; s.dispose }
    when :shadow
      sh = sprite(Bitmap.new(W, H), 8)
      sh.bitmap.fill_rect(0, 0, W, H, c(8, 10, 18))
      sh.opacity = 0
      tick(1.6) { |k| sh.opacity = (170 * k).round }
      $game_screen.start_tone_change(Tone.new(-255, -255, -255, 0), 0)
      PrismfallStaging.black = true if defined?(PrismfallStaging)
      tick(0.8) { |k| sh.opacity = (170 + 85 * k).round }
      (@extra ||= []) << sh
    when :off
      ([@deck, @black] + (@extra || [])).compact.each do |s|
        next if s.disposed?
        s.bitmap.dispose
        s.dispose
      end
      @deck = @black = nil
      @extra = []
    end
    return true
  end

  # ---------------------------------------------------------------------------- the Glassfall Scar (Kingsmead)
  def glitter(n)
    bits = []
    n.times do |i|
      s = Sprite.new(viewport)
      s.bitmap = Bitmap.new(7, 7)
      col = c(235, 245, 255)
      s.bitmap.fill_rect(3, 0, 1, 7, col)
      s.bitmap.fill_rect(0, 3, 7, 1, col)
      s.bitmap.fill_rect(2, 2, 3, 3, c(255, 255, 255))
      s.x = Graphics.width / 4 + rand(Graphics.width / 2)
      s.y = 24 + rand(70)
      s.zoom_x = s.zoom_y = 2.0
      s.opacity = 0
      bits << [s, i * 0.11]
    end
    pbSEPlay("Ring Glass Harmonic", 40, 150) rescue nil
    tick(1.8) do |k|
      bits.each do |s, t0|
        u = (k * 1.8 - t0) / 0.6
        s.opacity = (u < 0 || u > 1) ? 0 : ((safe? ? 150 : 255) * Math.sin(Math::PI * u)).round
      end
    end
    bits.each { |s, _| s.bitmap.dispose; s.dispose }
  end

  # ---------------------------------------------------------------------------- the city in the Mere
  def mere_city(on)
    if on == :off || !on
      return if !@city || @city.disposed?
      s = @city
      tick(0.8) { |k| s.opacity = (190 * (1 - k)).round }
      s.bitmap.dispose
      s.dispose
      @city = nil
      return
    end
    b = Bitmap.new(W, 70)
    col = c(104, 128, 176)                                          # a reflection: darker than the ice it lies in
    far = c(84, 104, 150)
    b.fill_rect(30, 44, 196, 3, col)                                # the far shore, white colonnades
    (34..222).step(10) { |x| b.fill_rect(x, 30, 3, 14, col) }
    b.fill_rect(30, 28, 196, 2, col)
    [[60, 18], [96, 10], [128, 4], [160, 12], [196, 20]].each do |x, h|   # and the city upside down over them
      b.fill_rect(x - 6, 2, 12, h, far)
      b.fill_rect(x - 2, 2 + h, 4, 4, far)
      b.fill_rect(x - 4, 4, 2, 2, c(214, 228, 246))
      b.fill_rect(x + 2, 8, 2, 2, c(214, 228, 246)) if h > 8
    end
    b.fill_rect(20, 0, 216, 2, far)
    @city = sprite(b, 4)
    @city.y = Graphics.height / 2 - 40
    @city.opacity = 0
    pbSEPlay("Ring Glass Harmonic", 35, 120) rescue nil
    s = @city
    tick(1.2) { |k| s.opacity = (190 * k).round }
  end
end

def pfm_deck(kind = :on);      PrismfallSkyreach.deck(kind);      return true; end
def pfm_glitter(n = 12);       PrismfallSkyreach.glitter(n);      return true; end
def pfm_mere_city(on = true);  PrismfallSkyreach.mere_city(on);   return true; end
