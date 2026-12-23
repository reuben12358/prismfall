#===============================================================================
# Prismfall Core - 090 The seventeen Plates over the arena (Claude, 2026-12-23)
#-------------------------------------------------------------------------------
# The Altar Stage (491) has eighteen pylons round its ring. The last scenes are about what stands on them, and until now a box of text
# said so. This draws it: the Plates come up out of the pylons, each in its own colour with a beam to the middle, and the scenes
# move them about. Whatever the ending turns out to be, it has seventeen Plates in it, so nothing here knows which one it is.
#
#   pf_plates(:rise)       up out of the pylons, one after another, and their beams run to the middle
#   pf_plates(:there)      the same, at once (you came back to the scene after a loss)
#   pf_plates(:cut)        half the beams go out (Magnus's relays)
#   pf_plates(:let_go)     the beams stop; the Plates hang there
#   pf_plates(:choir, i)   six of them go and stand in front of you, and they're Arceus (0 the Tide, 1 the Eclipse, 2 the Dawn)
#   pf_plates(:quiet)      those six go white and are gone
#   pf_plates(:alone)      Arceus, and the seventeen going round the two of you, slowly
#   pf_plates(:up)         they go home: up and out, one after another, and Arceus after them
#   pf_plates(:back)       back onto their pylons, and Arceus goes
#   pf_plates(:seven)      they part, seven ways, and Arceus goes
#   pf_plates(:slam)       Ruin: all seventeen into the middle, at once
#   pf_plates(:stone)      Ruin: Arceus goes grey where it stands
#   pf_plates(:off)        nothing drawn any more
#
# Sprites in a viewport of their own, between the map and the message box, placed by map tile, so they stay put when the camera
# moves. They bob with the map's own update (messages and waits included). Leaving the map clears them. Nothing is saved.
# Test: tools/harness/run_seventeen_plates.rb.
#===============================================================================
module Prismfall
  module SeventeenPlates
    MAP    = 491
    MIDDLE = [12, 9]                      # where the beams meet: the Cradle, over the ring's middle
    # Round the ring from the altar's left, as the pylons are numbered: [item, Arceus's form, type]. The eighteenth has nothing on it.
    PLATES = [[:ZAPPLATE, 13, :ELECTRIC], [:SPLASHPLATE, 11, :WATER], [:ICICLEPLATE, 15, :ICE], [:EARTHPLATE, 4, :GROUND], [:INSECTPLATE, 6, :BUG], [:PIXIEPLATE, 18, :FAIRY],
              [:IRONPLATE, 8, :STEEL], [:TOXICPLATE, 3, :POISON], [:SKYPLATE, 2, :FLYING], [:SPOOKYPLATE, 7, :GHOST], [:DREADPLATE, 17, :DARK], [:DRACOPLATE, 16, :DRAGON],
              [:STONEPLATE, 5, :ROCK], [:FLAMEPLATE, 10, :FIRE], [:MEADOWPLATE, 12, :GRASS], [:FISTPLATE, 1, :FIGHTING], [:MINDPLATE, 14, :PSYCHIC]].freeze
    CHOIRS = [(0..5), (6..11), (12..16)].freeze                                   # the third has Arceus itself in it as well
    # Where a choir stands, in tiles: an arch round whoever is on (12, 12)
    PLACES = [[7, 11.5], [8.2, 8.8], [10.4, 7.2], [13.6, 7.2], [15.8, 8.8], [17, 11.5]].freeze
    COLORS = { :ELECTRIC => [255, 215, 60], :WATER => [90, 150, 255], :ICE => [150, 230, 240], :GROUND => [220, 180, 100], :BUG => [170, 200, 50], :FAIRY => [255, 160, 210], :STEEL => [190, 195, 215],
               :POISON => [180, 90, 200], :FLYING => [170, 180, 255], :GHOST => [130, 105, 180], :DARK => [120, 100, 95], :DRAGON => [110, 90, 255], :ROCK => [200, 175, 90], :FIRE => [255, 130, 60],
               :GRASS => [120, 210, 90], :FIGHTING => [225, 75, 60], :PSYCHIC => [255, 105, 160], :NORMAL => [255, 250, 225] }.freeze
    HOVER  = 26                           # pixels over the pylon's tile

    # One Plate: where it is (in tiles), how bright, whether its beam is on
    Plate = Struct.new(:sprite, :beam, :type, :form, :home, :x, :y, :lit, :beam_on, :phase)

    module_function

    def show(what, *args)
      return false if !$game_map || $game_map.map_id != MAP
      start if !@plates
      send("do_#{what}", *args)
      return true
    end

    def on?; return @plates ? true : false; end
    def plates; return @plates || []; end

    #--- drawing --------------------------------------------------------------------------------------------------------------
    def pylons
      evs = $game_map.events.values.select { |e| e.name =~ /\APylon (\d+)\z/ }.sort_by { |e| e.name[/\d+/].to_i }
      return evs.map { |e| [e.x, e.y] }
    end

    def start
      @viewport = Viewport.new(0, 0, Graphics.width, Graphics.height)
      @viewport.z = 200
      at = pylons
      @line = Bitmap.new(1, 6)
      [60, 150, 255, 255, 150, 60].each_with_index { |a, i| @line.set_pixel(0, i, Color.new(255, 255, 255, a)) }
      @plates = PLATES.each_with_index.map do |(item, form, type), i|
        x, y = at[i] || MIDDLE
        beam = Sprite.new(@viewport)
        beam.bitmap = @line
        beam.oy = 3
        beam.blend_type = 1
        beam.color = Color.new(*COLORS[type], 255)
        beam.visible = false
        s = IconSprite.new(0, 0, @viewport)
        s.setBitmap("Graphics/Items/#{item}")
        s.ox, s.oy = (s.bitmap) ? [s.bitmap.width / 2, s.bitmap.height / 2] : [0, 0]
        s.opacity = 0
        Plate.new(s, beam, type, form, [x, y], x.to_f, y.to_f, 255, false, i * 0.7)
      end
      @bodies = []
      @alone = nil
      @time = 0
      place
    end

    def do_off
      return if !@plates
      @plates.each { |p| p.sprite.dispose; p.beam.dispose }
      (@bodies + [@alone]).compact.each { |b| b[:sprite].dispose }
      @line.dispose
      @viewport.dispose
      @plates = @bodies = @alone = @line = @viewport = nil
    end

    # a tile's middle on the screen (tiles may be fractions)
    def screen(x, y)
      return [((x * Game_Map::REAL_RES_X - $game_map.display_x) / Game_Map::X_SUBPIXELS).round + (Game_Map::TILE_WIDTH / 2),
              ((y * Game_Map::REAL_RES_Y - $game_map.display_y) / Game_Map::Y_SUBPIXELS).round + (Game_Map::TILE_HEIGHT / 2)]
    end

    def place
      return if !@plates
      mx, my = screen(*MIDDLE)
      @plates.each do |p|
        sx, sy = screen(p.x, p.y)
        bob = 3 * Math.sin((@time / 14.0) + p.phase)
        p.sprite.x, p.sprite.y = sx, (sy - HOVER + bob).round
        p.sprite.z = 300 + sy
        p.beam.visible = p.beam_on && p.sprite.opacity > 60
        next if !p.beam.visible
        dx, dy = mx - p.sprite.x, my - 10 - p.sprite.y
        p.beam.x, p.beam.y = p.sprite.x, p.sprite.y
        p.beam.zoom_x = Math.hypot(dx, dy)
        p.beam.angle = -Math.atan2(dy, dx) * 180 / Math::PI
        p.beam.opacity = 120 + (40 * Math.sin((@time / 9.0) + p.phase)).round
        p.beam.z = 250
      end
      (@bodies + [@alone]).compact.each do |b|
        sx, sy = screen(b[:x], b[:y])
        b[:sprite].x, b[:sprite].y, b[:sprite].z = sx, sy + 16, 400 + sy
        w, h = b[:sprite].bitmap.width / 4, b[:sprite].bitmap.height / 4
        b[:sprite].src_rect.set(w * ((b[:still]) ? 0 : (@time / 10) % 4), h * ((b[:up]) ? 3 : 0), w, h)
      end
    end

    def update
      return if !@plates
      return do_off if !$game_map || $game_map.map_id != MAP
      @time += 1
      # a painting over the map is over the Plates too
      art = ($game_screen && defined?(Prismfall::StageTableau)) ? $game_screen.pictures[Prismfall::StageTableau::PIC_ID] : nil
      @viewport.visible = !(art && !art.name.to_s.empty?)
      place
    end

    # One of the eighteen, standing on the floor
    def body(form, x, y)
      path = "Graphics/Characters/Followers/ARCEUS" + ((form > 0) ? "_#{form}" : "")
      s = Sprite.new(@viewport)
      s.bitmap = Bitmap.new(path)
      s.ox, s.oy = s.bitmap.width / 8, s.bitmap.height / 4
      s.opacity = 0
      return { :sprite => s, :x => x.to_f, :y => y.to_f, :form => form }
    end

    # for `n` fortieths of a second, with how far along it is each time, 0 to 1 (by the clock, whatever the screen's speed)
    def over(n)
      t0 = System.uptime
      loop do
        k = [(System.uptime - t0) * 40 / n, 1.0].min
        yield(k)
        Graphics.update; Input.update; pbUpdateSceneMap
        break if k >= 1.0
      end
    end

    def ease(k); return 0.5 - (0.5 * Math.cos(Math::PI * k)); end
    def bell(i, volume = 70); pbSEPlay("Anim/HealBell", volume, 70 + (i * 4)); end

    # every one of `which` from where it is to where `to` says, over `n` frames
    def fly(which, n)
      from = which.map { |p| [p.x, p.y] }
      goal = which.each_with_index.map { |p, i| yield(p, i) }
      over(n) { |k| which.each_with_index { |p, i| p.x, p.y = from[i][0] + ((goal[i][0] - from[i][0]) * ease(k)), from[i][1] + ((goal[i][1] - from[i][1]) * ease(k)) } }
    end

    #--- what they do ----------------------------------------------------------------------------------------------------------
    def do_there
      @plates.each { |p| p.sprite.opacity = 255; p.x, p.y = p.home; p.beam_on = true }
      place
    end

    def do_rise
      @plates.each_with_index do |p, i|
        bell(i) if i.even?
        over(5) { |k| p.sprite.opacity = (255 * k).round; p.y = p.home[1] + 0.9 - (0.9 * k) }
      end
      pbSEPlay("Anim/PRSFX- Future Sight2", 70, 80)
      @plates.each_with_index { |p, i| p.beam_on = true; over(2) { |_k| } if i.even? }
    end

    def do_cut
      gone = @plates.select.with_index { |_p, i| i.odd? }
      gone.each_slice(2) do |ps|
        pbSEPlay("PC close", 80, 80)
        ps.each { |p| p.beam_on = false }
        over(3) { |k| ps.each { |p| p.sprite.opacity = 255 - (105 * k).round } }
      end
    end

    def do_let_go
      pbSEPlay("Anim/metal", 70, 70)
      @plates.reverse.each_slice(3) { |ps| ps.each { |p| p.beam_on = false }; over(4) { |_k| } }
      over(10) { |k| @plates.each { |p| p.sprite.opacity = [p.sprite.opacity, (255 * k).round].max } }
    end

    def do_choir(i)
      @plates.each { |p| p.beam_on = false }
      mine = @plates[CHOIRS[i]]
      rest = @plates.each_with_index.select { |_p, k| k > CHOIRS[i].last }.map(&:first)
      mine.each { |p| p.sprite.opacity = 255 }
      over(10) { |k| rest.each { |p| p.sprite.opacity = 255 - (130 * k).round } }
      bell(4 * i, 85)
      fly(mine, 30) { |_p, n| PLACES[n] }
      @bodies = mine.each_with_index.map { |p, n| body(p.form, *PLACES[n]) }
      if i == 2                                             # and the one in the middle that never had a Plate
        @bodies.last[:x], @bodies.last[:y] = PLACES[4]
        fly([mine[4]], 6) { |_p, _n| PLACES[4] }
        @bodies << body(0, MIDDLE[0], MIDDLE[1])
      end
      pbSEPlay("Cries/ARCEUS", 90, 90 + (i * 6))
      over(24) { |k| @bodies.each { |b| b[:sprite].opacity = (255 * k).round }; mine.each { |p| p.sprite.opacity = 255 - (255 * k).round } }
      over(14) { |_k| }
    end

    def do_quiet
      return if @bodies.empty?
      bell(12, 80)
      over(26) { |k| @bodies.each { |b| b[:sprite].tone.set(255 * k, 255 * k, 255 * k); b[:sprite].opacity = 255 - (255 * k).round } }
      @bodies.each { |b| b[:sprite].dispose }
      @bodies = []
    end

    def do_alone
      do_quiet
      @alone ||= body(0, MIDDLE[0], MIDDLE[1] - 2)
      over(30) { |k| @alone[:sprite].opacity = (255 * k).round }
      from = @alone[:y]
      over(40) { |k| @alone[:y] = from + ((MIDDLE[1] - from) * ease(k)) }
      @alone[:still] = true
      @plates.each { |p| p.beam_on = false }
      at = ring(0.0)
      over(20) { |k| @plates.each_with_index { |p, i| p.x, p.y = at[i]; p.sprite.opacity = (255 * k).round } }
      over(80) { |k| turn(k * 0.5) }
      @turned = 0.5
    end

    # the seventeen round the ring's middle, `t` of a turn on
    def ring(t); return @plates.each_index.map { |i| a = 2 * Math::PI * ((i / 17.0) + t); [12 + (6.2 * Math.cos(a)), 10.5 + (3.6 * Math.sin(a))] }; end
    def turn(t); ring(t).each_with_index { |(x, y), i| @plates[i].x, @plates[i].y = x, y }; end

    def leave
      return if !@alone
      @alone[:still] = false
      @alone[:up] = true
      from = @alone[:y]
      over(50) { |k| @alone[:y] = from - (3 * ease(k)); @alone[:sprite].opacity = 255 - (255 * k * k).round }
      @alone[:sprite].dispose
      @alone = nil
    end

    def do_up
      @plates.each_with_index do |p, i|
        bell(i) if i.even?
        y = p.y
        over(6) { |k| p.y = y - (4 * k * k); p.sprite.opacity = 255 - (255 * k).round }
      end
      leave
    end

    def do_back
      fly(@plates, 50) { |p, _i| p.home }
      pbSEPlay("Anim/metal", 60, 90)
      leave
    end

    # Seven ways: out over the walls, to wherever each belongs
    def do_seven
      ways = [[-3, 8], [2, -3], [9, -4], [15, -4], [22, -3], [27, 8], [12, 21]]
      7.times do |w|
        ps = @plates.select.with_index { |_p, i| i % 7 == w }
        bell(w * 2)
        from = ps.map { |p| [p.x, p.y] }
        over(16) { |k| ps.each_with_index { |p, i| p.x, p.y = from[i][0] + ((ways[w][0] - from[i][0]) * k * k), from[i][1] + ((ways[w][1] - from[i][1]) * k * k); p.sprite.opacity = 255 - (200 * k * k).round } }
        ps.each { |p| p.sprite.opacity = 0 }
      end
      leave
    end

    def do_slam
      do_there if @plates.all? { |p| p.sprite.opacity == 0 }
      from = @plates.map { |p| [p.x, p.y] }
      over(12) { |k| @plates.each_with_index { |p, i| p.x, p.y = from[i][0] + ((from[i][0] - MIDDLE[0]) * 0.12 * k), from[i][1] + ((from[i][1] - MIDDLE[1]) * 0.12 * k) } }
      from = @plates.map { |p| [p.x, p.y] }
      over(7) { |k| @plates.each_with_index { |p, i| p.x, p.y = from[i][0] + ((MIDDLE[0] - from[i][0]) * k * k), from[i][1] + ((MIDDLE[1] - from[i][1]) * k * k) } }
      @plates.each { |p| p.beam_on = false; p.sprite.opacity = 0 }
      pbSEPlay("Crash", 100, 70)
    end

    def do_stone
      do_quiet
      @alone ||= body(0, *MIDDLE)
      @alone[:sprite].opacity = 255
      over(60) { |k| @alone[:sprite].tone.set(-60 * k, -60 * k, -60 * k, 255 * k); @alone[:still] = true if k > 0.4 }
    end
  end
end

def pf_plates(what, *args); return Prismfall::SeventeenPlates.show(what, *args); end

class Spriteset_Map
  alias __pf_plates_update update unless method_defined?(:__pf_plates_update)
  def update
    __pf_plates_update
    Prismfall::SeventeenPlates.update if Prismfall::SeventeenPlates.on? && $game_map && @map == $game_map
  end
end
