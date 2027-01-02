#===============================================================================
# Prismfall Core - 104 Map life: the Pokemon that live on the maps (Claude, 2026-12-28)
#-------------------------------------------------------------------------------
# Reuben: "large empty maps, u need to add more life to these maps, remember, we are in a pokemon world".
# The drawings say who lives where (h.life in mapgen/natural/drawn/), and mapgen/build.py puts each of them on its map as
# an event that is a picture and a name, with nothing to run:
#     Life:MACHOKE 1 walks way=D4.U4. face=2         goes that way for ever, resting at the dots
#     Life:LAPRAS 1 swims way=R22.D7.L22.U7. face=2  the same, on water, sitting low in it
#     Life:WINGULL 1 flies pts=40,26;52,23;58,34     round those squares, high up, in one long curve
#     ... turns=0                                    never looks round at you: spoken to, it cries, and that's all
#     ... kin=1                                      with the others of kin 1, a mother and her young, say: one pace, and they
#                                                    wait for each other at the rests
#     Life:KRABBY 1 grazes yard=077d40 face=2        potters about the squares round home that have a bit in `yard`
#     Life:PELIPPER 1 stands face=2                  on the spot; looks round at you now and then
#     Life:WOOLOO 3 sleeps face=2
#     Life:PERSIAN 1 sits on=1 face=2                on top of something: the sofa, a shelf, the rail. That may be solid, so nobody
#                                                    steps round it, and `on` is how far up what it sits on is drawn: it's drawn
#                                                    over that. `sleeps on=1` is the same with its eyes shut
#     Life:KRABBY 2 bolts shy=3 face=2               sees you at three squares, and it's off
#     Life:DELIBIRD 1 held face=8                    stopped in the middle of a step, half there (Stillwater): nothing moves it,
#                                                    it answers nothing, and you walk through it
# This file does the rest. Speak to one and it turns, its cry plays and a balloon comes up: no text, ever.
#
# They are never in anybody's way:
#   - To the engine none of them is there. They're through, and at_coordinate? answers no, so no scene's route, trainer,
#     follower, boulder, item, sign or surf spot can be stopped by one. Only the player walking by hand feels them.
#   - Walk into one and you bump once (a quarter of a second); it steps aside, or if there's nowhere to step you go
#     through it. It goes back when you've gone.
#   - Whoever walks, jumps or is put on its square (an actor in a scene, a trainer coming over) gets it: it moves.
#   - While a scene runs they finish their step and stand still. The flying ones carry on, over everything.
#   - They never step on an event's square, the player's, or a follower's, nor where somebody waiting to battle is looking
#     (build.py walks their ways round it; here it's for the trainers who turn, and for a step aside).
# Off the screen a walker only counts its steps; the rest do nothing at all.
#
# On the Ruin Route (Tallies.ruin?) nothing sleeps where you walk, and every one of them runs while you're six squares off.
#
# What each is up to is a hash of numbers and letters on its event (@pf_life), so a save keeps it and a battle doesn't
# lose it. Gone means erased, as any event: it's back when the map is next set up.
#===============================================================================
module Prismfall
  module MapLife
    V        = 1
    WAY      = { "D" => [0, 1, 2], "L" => [-1, 0, 4], "R" => [1, 0, 6], "U" => [0, -1, 8] }.freeze
    BY_DIR   = { 2 => [0, 1], 4 => [-1, 0], 6 => [1, 0], 8 => [0, -1] }.freeze
    SIDES    = { 2 => [4, 6], 4 => [2, 8], 6 => [2, 8], 8 => [4, 6] }.freeze
    RUIN_SHY = 6
    HEIGHT   = 34           # how high a flying one is, in pixels
    BOLT     = 4.3          # its speed when it runs (you run at 4)
    # Flying types that run: they've got the wings, they don't use them
    ON_FOOT  = %i[DODUO DODRIO GYARADOS DELIBIRD HAWLUCHA ARCHEN].freeze
    # What comes up when you speak to one: rows of Graphics/Animations/pf_emote_balloons.png
    ROWS     = { :exclaim => 0, :question => 2, :dots => 3, :heart => 6, :music => 8 }.freeze
    # The ones that hang in the air by themselves: where one of these sits, it bobs
    HANGS    = %i[MAGNEMITE MAGNETON MAGNEZONE BELDUM METANG KLINK KLANG KLINKLANG KLEFKI DRIFLOON DRIFBLIM COMFEY SIGILYPH HONEDGE
                  MALAMAR BEHEEYEM VANILLITE GASTLY HAUNTER FROSLASS].freeze
    SAYS     = { :stands => %i[music heart question], :sits => %i[music heart question], :walks => %i[question music exclaim], :grazes => %i[heart question music],
                 :sleeps => %i[dots], :bolts => %i[exclaim], :swims => %i[music heart] }.freeze

    module_function

    def read(name)
      m = /\ALife:(\S+) (\d+) (\w+)(.*)\z/.match(name.to_s)
      return false if !m
      l = { :v => V, :who => m[1], :n => m[2].to_i, :does => m[3].to_sym, :face => 2, :way => "", :i => 0, :wait => rand * 1.5, :off => [] }
      m[4].scan(/(\w+)=(\S+)/) do |k, v|
        case k
        when "face", "shy", "kin", "on" then l[k.to_sym] = v.to_i
        when "turns"       then l[:still] = (v == "0")
        when "way"         then l[:way] = v.gsub(/([DLRU])(\d+)/) { $1 * $2.to_i }
        when "yard"        then l[:yard] = v.to_i(16)
        when "pts"         then l[:pts] = v.split(";").map { |p| p.split(",").map(&:to_i) }
        end
      end
      l[:says] = SAYS[l[:does]][rand(SAYS[l[:does]].length)] if SAYS[l[:does]]
      return l
    end

    def ruin?
      return defined?(Prismfall::Tallies) && Prismfall::Tallies.ruin? ? true : false
    rescue StandardError
      return false
    end

    # "PONYTA_1" => [:PONYTA, 1]
    def species(who)
      form = who[/_(\d+)/, 1].to_i
      name = who.sub(/(_female)?(_\d+)?(_female)?\z/i, "").to_sym
      return name, form
    end

    def type?(who, type)
      sp, form = species(who)
      data = GameData::Species.get_species_form(sp, form) rescue nil
      return data ? data.types.include?(type) : false
    end

    def hangs?(who)
      sp, form = species(who)
      return false if %i[UNOWN BRONZOR BRONZONG].include?(sp)         # (a chart on a wall, a plate on a dresser, a church bell)
      data = GameData::Species.get_species_form(sp, form) rescue nil
      return HANGS.include?(sp) || (data ? data.abilities.include?(:LEVITATE) : false)
    end

    def wings?(who); return !ON_FOOT.include?(species(who)[0]) && type?(who, :FLYING); end

    def cry(who, volume)
      sp, form = species(who)
      GameData::Species.play_cry_from_species(sp, form, volume) if GameData::Species.exists?(sp)
    end

    # Everybody living on a map, and everybody waiting there to battle (looked up once for each setting-up of it)
    def book(map)
      evs = map.events
      @on ||= {}.compare_by_identity
      had = @on[evs]
      return had if had && had[:size] == evs.length
      @on.clear if @on.length > 12
      eyes = evs.values.map { |e| [e, e.name[/(?:sight|trainer)\((\d+)\)/i, 1].to_i] }.select { |_e, far| far > 0 }
      return @on[evs] = { :size => evs.length, :them => evs.values.select { |e| e.pf_life }, :eyes => eyes }
    end

    def on(map); return book(map)[:them]; end

    # Is somebody who's waiting to battle looking at this square?
    def watched?(map, x, y)
      return book(map)[:eyes].any? do |e, far|
        next false if e.trigger != 2 || !BY_DIR[e.direction]
        dx, dy = BY_DIR[e.direction]
        n = ((x - e.x) * dx) + ((y - e.y) * dy)
        n.between?(1, far) && x == e.x + (dx * n) && y == e.y + (dy * n)
      end
    end

    # The one standing on a square, if it's one you could bump into
    def at(map, x, y)
      return on(map).find { |e| e.x == x && e.y == y && e.pf_life_solid? }
    end

    def scene?
      return pbMapInterpreterRunning? || $game_temp.message_window_showing ? true : false
    end

    # Somebody has just been put on a square, or set out for it: whoever lives there gets off it
    def make_way(who)
      return if !who || !who.map || !who.map.events || (who.is_a?(Game_Event) && who.pf_life)
      it = at(who.map, who.x, who.y)
      it&.pf_life_aside(who.direction, true)
    end

    # One of them has taken fright: so do the others like it close by, one after another
    def startle(first, who)
      on(first.map).each do |e|
        l = e.pf_life
        next if e == first || !l || l[:does] != :bolts || l[:who] != who || l[:run] || l[:spook]
        next if (e.x - first.x).abs > 5 || (e.y - first.y).abs > 5
        l[:spook] = 0.15 + (rand * 0.45)
      end
    end

    #--- pictures ------------------------------------------------------------------------------------------------------------
    # Where a sheet's Pokemon begins and ends in its cell: [pixels above its head, pixels under its feet, the cell's height]
    def body(name)
      @body ||= {}
      return @body[name] if @body[name]
      top, foot, h = 14, 4, 64
      bmp = AnimatedBitmap.new("Graphics/Characters/" + name) rescue nil
      if bmp
        w, h = bmp.width / 4, bmp.height / 4
        rows = (0...h).step(2).select { |y| (0...w).step(2).any? { |x| (bmp.bitmap.get_pixel(x, y).alpha rescue 0) > 0 } }
        top, foot = rows.first, h - rows.last - 2 if !rows.empty?
        bmp.dispose
      end
      return @body[name] = [top, foot, h]
    end

    # How much of a swimmer is under water: its feet and a bit more, less for the small ones
    def sunk(name)
      top, foot, h = body(name)
      return foot + [((h - top - foot) / 5.0 / 2).round * 2, 10].min
    end

    # From its feet to just over its head
    def head(event)
      top, _foot, h = body(event.character_name)
      return h - top
    end

    def add(event, sprite)
      set = ($scene.is_a?(Scene_Map)) ? $scene.spriteset(event.map.map_id) : nil
      return sprite.dispose if !set
      set.addUserSprite(sprite)
    end

    def balloon(event, kind)
      return if !$scene.is_a?(Scene_Map)
      @sheet = !!pbResolveBitmap(Balloon::SHEET) if @sheet.nil?
      add(event, Balloon.new(Spriteset_Map.viewport, event, ROWS[kind] || 0)) if @sheet
    end

    def zee(event, big); add(event, Zee.new(Spriteset_Map.viewport, event, big)) if $scene.is_a?(Scene_Map); end

    # A round of points for the ones that fly: a closed curve through the squares, cut into short straight bits with the
    # distance so far at each. Two squares make a long loop, there on one side and back on the other.
    def curve(name, pts)
      @curves ||= {}
      return @curves[name] if @curves[name]
      p = pts.map { |x, y| [x.to_f, y.to_f] }
      p = p.each_with_index.reject { |q, i| i > 0 && q == p[i - 1] }.map(&:first)
      p.pop if p.length > 1 && p[-1] == p[0]
      if p.length == 1                                                # only the one square: it hangs about there
        x, y = p[0]
        p = [[x - 0.6, y], [x, y - 0.3], [x + 0.6, y], [x, y + 0.3]]
      elsif p.length == 2
        (ax, ay), (bx, by) = p
        len = Math.hypot(bx - ax, by - ay)
        k = (len == 0) ? 0 : [len * 0.2, 2.5].min / len
        mx, my, ox, oy = (ax + bx) / 2, (ay + by) / 2, (ay - by) * k, (bx - ax) * k
        p = [[ax, ay], [mx + ox, my + oy], [bx, by], [mx - ox, my - oy]]
      end
      n = p.length
      out = []
      n.times do |i|
        a, b, c, d = p[i - 1], p[i], p[(i + 1) % n], p[(i + 2) % n]
        12.times do |j|
          t = j / 12.0
          out << [0, 1].map do |z|
            0.5 * ((2 * b[z]) + ((c[z] - a[z]) * t) + (((2 * a[z]) - (5 * b[z]) + (4 * c[z]) - d[z]) * t * t) +
                   (((3 * b[z]) - a[z] - (3 * c[z]) + d[z]) * t * t * t))
          end
        end
      end
      out << out[0].dup
      so = 0.0
      out.each_with_index do |q, i|
        so += Math.hypot(q[0] - out[i - 1][0], q[1] - out[i - 1][1]) if i > 0
        q << so
      end
      return @curves[name] = out
    end

    #=============================================================================================================================
    # A balloon over its head, and the Zs. Both live in the map's own viewport, so a menu covers them and they go with the map.
    #=============================================================================================================================
    class Balloon < Sprite
      SHEET = "Graphics/Animations/pf_emote_balloons"
      TIME  = 0.95

      def initialize(viewport, event, row)
        super(viewport)
        @event, @row, @t0 = event, row, System.uptime
        @up = MapLife.head(event)
        self.bitmap = RPG::Cache.load_bitmap("Graphics/Animations/", "pf_emote_balloons")
        self.ox, self.oy, self.z = 16, 32, 1000
        update
      end

      def update
        t = System.uptime - @t0
        return dispose if t < 0 || t >= TIME
        f = (t < 0.09) ? 0 : (t < 0.27) ? 1 : (t < 0.55) ? 2 : 3
        src_rect.set(f * 32, @row * 32, 32, 32)
        self.x = @event.screen_x
        self.y = @event.screen_y - @up
        self.opacity = (t > 0.78) ? 255 * (TIME - t) / (TIME - 0.78) : 255
      end

      def dispose
        return if disposed?
        bitmap&.dispose
        super
      end
    end

    class Zee < Sprite
      TIME  = 1.7
      SMALL = ["ooooooo", "owwwwwo", "oooowwo", " oowwoo", "oowwooo", "owwwwwo", "ooooooo"].freeze
      BIG   = ["ooooooooo", "owwwwwwwo", "owwwwwwwo", "ooooowwwo", "  oowwwoo", " oowwwoo ", "oowwwoooo", "owwwwwwwo", "owwwwwwwo", "ooooooooo"].freeze

      def self.picture(big)
        rows = (big) ? BIG : SMALL
        bmp = Bitmap.new(rows[0].length * 2, rows.length * 2)
        ink = { "o" => Color.new(56, 72, 112), "w" => Color.new(248, 248, 248) }
        rows.each_with_index { |r, y| r.each_char.with_index { |c, x| bmp.fill_rect(x * 2, y * 2, 2, 2, ink[c]) if ink[c] } }
        return bmp
      end

      def initialize(viewport, event, big)
        super(viewport)
        @event, @t0 = event, System.uptime
        @up = MapLife.head(event)
        self.bitmap = Zee.picture(big)
        self.ox, self.oy, self.z = bitmap.width / 2, bitmap.height, 1000
        update
      end

      def update
        t = System.uptime - @t0
        return dispose if t < 0 || t >= TIME
        self.x = @event.screen_x + 10 + (((t * 7) + (Math.sin(t * 4) * 4)) / 2).round * 2
        self.y = @event.screen_y - @up + 6 - ((t * 17) / 2).round * 2
        self.opacity = (t < 0.2) ? 255 * t / 0.2 : (t > 1.1) ? 255 * (TIME - t) / (TIME - 1.1) : 255
      end

      def dispose
        return if disposed?
        bitmap&.dispose
        super
      end
    end

    #=============================================================================================================================
    # What one of them does. Prepended to Game_Event; every other event goes straight through.
    #=============================================================================================================================
    module Body
      # The hash, or false for an event that isn't one of them
      def pf_life
        l = @pf_life
        return l if l == false || (l && l[:v] == V)
        return false if !@event
        return @pf_life = false if !@event.name.start_with?("Life:")
        return pf_life_begin(MapLife.read(@event.name))
      end

      def pf_life_solid?
        l = @pf_life
        return false if !l || @erased || l[:pts] || l[:lift] || l[:run]
        return (l[:ghost] || 0) <= 0
      end

      # Set up the first time it's looked at. No two of a kind move together: each has its own pace and its own place on the way.
      def pf_life_begin(l)
        @pf_life = l
        return l if !l
        @through = true
        if l[:does] == :held                                          # as its page has it, and it stays so: nothing here is for it
          l[:still] = true
          l[:calm] = 0
          return l
        end
        @pattern = rand(4)
        l[:beat] = rand
        l[:seed] = (l[:kin]) ? ((map.events.object_id / 8) + (l[:kin] * 131)) % 9973 : rand(9973)       # a family's is the same
        l[:calm] = 0.8                                                # nothing bolts before the screen has come up
        case l[:does]
        when :flies
          # A family goes round one after another, not each at its own pace and now and then through each other
          l[:pace] = 2.9 + (pf_life_luck(l, 1) * 0.9)
          l[:s] = pf_life_luck(l, 2) * 60
          l[:s] += (l[:nth] = pf_life_kin(l).count { |e| e.id < @id }) * 3.4 if l[:kin]
          self.move_speed = 3.2 + (rand * 0.4)
        when :swims  then self.move_speed = 1.7 + (pf_life_luck(l, 1) * 0.4)
        when :walks  then self.move_speed = 2.1 + (pf_life_luck(l, 1) * 0.4)
        when :grazes then self.move_speed = 1.9 + (rand * 0.4)
        when :sleeps then @step_anime = false; @pattern = 0; l[:zee] = rand * 2
        when :sits   then l[:hangs] = MapLife.hangs?(l[:who])
        else              self.move_speed = 2.0 + (rand * 0.5)
        end
        l[:pace0] = @move_speed
        if MapLife.ruin?
          l[:shy] = RUIN_SHY
          if l[:does] == :sleeps
            erase
            return l
          end
        elsif l[:does] != :bolts
          l.delete(:shy)
        end
        pf_life_part_way(l) if l[:way] != ""
        return l
      end

      # It had set out long before you came
      def pf_life_part_way(l)
        x, y, i = @x, @y, (pf_life_luck(l, 2) * l[:way].length).floor
        l[:way][0, i].each_char do |c|
          next if !WAY[c]
          x += WAY[c][0]
          y += WAY[c][1]
        end
        return if !map.valid?(x, y) || !pf_life_clear?(x, y, false)
        l[:i] = i
        l[:rests] = l[:way][0, i].count(".")
        k = l[:way][i]
        moveto(x, y)
        @direction = WAY[k][2] if WAY[k]
      end

      # A number from 0 to 1 that's the same for all of a family
      def pf_life_luck(l, n); return ((l[:seed] * 0.618) + (n * n * 0.377)) % 1; end

      # The rest of its family
      def pf_life_kin(l)
        return [] if !l[:kin]
        mark = / kin=#{l[:kin]}\b/
        return map.events.values.select { |e| e != self && e.name.start_with?("Life:") && e.name =~ mark }
      end

      def pf_life_rest(l)
        l[:rests] = (l[:rests] || 0) + 1
        l[:late] = 6
        return l[:wait] = 0.7 + (pf_life_luck(l, l[:rests] + 3) * 1.7)
      end

      # Is one of them still on its way here? (It's not waited for for ever: somebody may be standing in its road.)
      def pf_life_late?(l)
        return false if !l[:kin] || (l[:late] || 0) <= 0
        l[:late] -= 0.25
        return pf_life_kin(l).any? { |e| (o = e.pf_life) && !e.instance_variable_get(:@erased) && !o[:run] && (o[:rests] || 0) < (l[:rests] || 0) }
      end

      # Drawn over what it sits on. (A tile drawn n up stands at the foot of its square and 32 times n and 1; a sprite at 31.)
      def screen_z(height = 0)
        up = (@pf_life) ? @pf_life[:on].to_i : 0
        return (up > 0) ? super + ((up - 1) * Game_Map::TILE_HEIGHT) + 3 : super
      end

      #--- the engine's questions ----------------------------------------------------------------------------------------------
      def at_coordinate?(x, y); return pf_life ? false : super; end
      def start; return super if !pf_life; end
      def should_update?(recalc = false); return pf_life ? (@pf_near || @erased) : super; end

      def bush_depth
        l = @pf_life
        return super if !l || !(l[:does] == :swims || l[:wet])
        return l[:deep] ||= MapLife.sunk(@character_name)
      end

      #--- every frame ---------------------------------------------------------------------------------------------------------
      def update
        l = pf_life
        return super if !l
        return if @erased || $game_temp.in_menu
        return pf_life_hold(l) if l[:does] == :held
        return pf_life_fly(l) if l[:pts]
        return pf_life_lift(l) if l[:lift]
        seen = pf_life_in_view?
        @pf_near = seen || l[:seen]
        l[:seen] = seen
        return pf_life_far(l) if !@pf_near
        super
        return if @erased || !@delta_t || @delta_t > 0.25
        l[:ghost] -= @delta_t if l[:ghost] && l[:ghost] > 0
        l[:met]   -= @delta_t if l[:met] && l[:met] > 0
        case l[:does]
        when :swims  then @bob_height = (((System.uptime / 1.6) + l[:beat]) % 1 < 0.5) ? 0 : 2
        when :sleeps then @bob_height = (!@step_anime && ((System.uptime / 2.6) + l[:beat]) % 1 < 0.45) ? 2 : 0      # it breathes
        when :sits   then @bob_height = (Math.sin((System.uptime * 1.7) + (l[:beat] * 6)) * 2.4).round if l[:hangs]
        end
        pf_life_fade(l) if l[:fade]
      end

      def update_command_new
        l = pf_life
        return super if !l
        pf_life_think(l, @delta_t)
      end

      # A held one: it's there to be seen, and that's all
      def pf_life_hold(l)
        @pf_near = pf_life_in_view?
        l[:ghost] -= pf_life_dt(l) if l[:ghost] && l[:ghost] > 0
      end

      def pf_life_in_view?
        x = (@real_x - map.display_x) / Game_Map::X_SUBPIXELS
        y = (@real_y - map.display_y) / Game_Map::Y_SUBPIXELS
        return x > -96 && x < Graphics.width + 64 && y > -64 && y < Graphics.height + 96
      end

      def pf_life_dt(l)
        now = System.uptime
        dt = now - (l[:t] || now)
        l[:t] = now
        return (dt < 0 || dt > 0.25) ? 0.0 : dt
      end

      #--- off the screen: only where a walker has got to, a square at a time ---------------------------------------------------
      def pf_life_far(l)
        return erase if l[:run]                                       # it got away
        if @move_timer || @jump_timer || !l[:off].empty?
          l[:off].pop.then { |d| @x -= BY_DIR[d][0]; @y -= BY_DIR[d][1] } until l[:off].empty?
          @move_timer = @jump_timer = nil
          @moved_this_frame = false
          self.move_speed = l[:pace0]
          @real_x = @x * Game_Map::REAL_RES_X
          @real_y = @y * Game_Map::REAL_RES_Y
        end
        return if l[:way] == ""
        l[:clock] = (l[:clock] || 0) + pf_life_dt(l)
        return if l[:clock] < @move_time || pbMapInterpreterRunning?
        l[:clock] = 0
        return l[:wait] -= @move_time if l[:wait] > 0
        k = l[:way][l[:i]]
        l[:i] = (l[:i] + 1) % l[:way].length
        l[:back] = nil
        return pf_life_rest(l) if !WAY[k]
        @x += WAY[k][0]
        @y += WAY[k][1]
        @direction = WAY[k][2]
        @real_x = @x * Game_Map::REAL_RES_X
        @real_y = @y * Game_Map::REAL_RES_Y
      end

      #--- deciding, between one step and the next ------------------------------------------------------------------------------
      def pf_life_think(l, dt)
        return pf_life_run(l) if l[:run]
        here = (map == $game_map)
        if l[:look]
          l[:look] = nil
          turn_toward_player if here
        end
        return if MapLife.scene?
        away = here ? [($game_player.x - @x).abs, ($game_player.y - @y).abs].max : 99
        return pf_life_aside($game_player.direction, true) if away == 0 && !$game_player.moving?       # you came down on top of it
        l[:calm] -= dt if l[:calm] > 0
        if l[:shy] && here && l[:calm] <= 0
          l[:spook] -= dt if l[:spook]
          return pf_life_notice(l) if away <= l[:shy] || (l[:spook] && l[:spook] <= 0)
        end
        if (l[:hold] || 0) > 0
          l[:hold] -= dt
          return if l[:hold] > 0
          pf_life_settle(l)
        end
        self.move_speed = l[:pace0] if @move_speed != l[:pace0]
        if !l[:off].empty?
          pf_life_back(l, away)
          return if moving? || l[:way] != ""
        end
        l[:wait] -= dt if l[:wait] > 0
        case l[:does]
        when :walks, :swims then (l[:wait] > 0) ? pf_life_glance(l, away, dt) : pf_life_walk(l)
        when :grazes        then (l[:wait] > 0) ? pf_life_glance(l, away, dt) : pf_life_graze(l)
        when :sleeps        then pf_life_snore(l, dt)
        else                     pf_life_glance(l, away, dt)
        end
      end

      # After you've spoken to it: back to what it was doing
      def pf_life_settle(l)
        l[:hold] = 0
        return if l[:way] != "" || l[:does] == :grazes
        @direction = l[:face]
        if l[:does] == :sleeps
          @step_anime = false
          @pattern = 0
          l[:zee] = 1.2
        end
      end

      # Now and then it looks round at you as you go by
      def pf_life_glance(l, away, dt)
        l[:glance] = (l[:glance] || (rand * 3)) - dt
        return if away > 2 || l[:glance] > 0 || l[:still]
        l[:glance] = 5 + (rand * 8)
        return if rand(5) < 2
        turn_toward_player
        l[:hold] = 1.1 + (rand * 1.2)
      end

      def pf_life_snore(l, dt)
        l[:zee] -= dt
        return if l[:zee] > 0
        n = l[:puff] = ((l[:puff] || 0) + 1) % 3
        MapLife.zee(self, n == 2)
        l[:zee] = (n == 0) ? 2.4 + (rand * 2.2) : 0.55                # three, and a long breath
      end

      # One step along its way, or a rest at the end of it. Somebody's there: it waits, then turns round and goes back.
      def pf_life_walk(l)
        way, i = l[:way], l[:i]
        n = way.length
        return if n == 0
        i = (i - 1) % n if l[:back]
        k = way[i]
        if WAY[k]
          if l[:late] && way[i - 1] == "." && !l[:back] && pf_life_late?(l)
            return l[:wait] = 0.25
          end
          l[:late] = nil
          d = (l[:back]) ? 10 - WAY[k][2] : WAY[k][2]
          # (another of them in the road, coming the other way: after a moment they squeeze past each other)
          if !pf_life_clear?(@x + BY_DIR[d][0], @y + BY_DIR[d][1], (l[:stuck] || 0) < 4)
            @direction = d
            l[:wait] = 0.2
            l[:stuck] = (l[:stuck] || 0) + 1
            return if l[:stuck] < 14
            ([self] + pf_life_kin(l)).each do |e|                    # all of the family
              next if !(o = e.pf_life) || !o[:way]
              o[:back] = !o[:back]
              o[:stuck] = 0
            end
            return
          end
          l[:stuck] = 0
          move_generic(d)
        else
          pf_life_rest(l)
        end
        l[:i] = (l[:back]) ? i : (i + 1) % n
      end

      def pf_life_graze(l)
        l[:wait] = 1.2 + (rand * 3.8)
        case rand(6)
        when 0 then @direction = [2, 4, 6, 8][rand(4)]
        when 1 then l[:wait] = 0.4; jump(0, 0) if rand(3) == 0
        else
          d = [2, 4, 6, 8].shuffle.find do |q|
            x, y = @x + BY_DIR[q][0], @y + BY_DIR[q][1]
            i, j = x - @original_x + 2, y - @original_y + 2
            mine = i.between?(0, 4) && j.between?(0, 4) && l[:yard].to_i[24 - (j * 5) - i] == 1
            mine ||= (i - 2).abs + (j - 2).abs < (@x - @original_x).abs + (@y - @original_y).abs      # pushed out of it, it comes back
            mine && pf_life_open?(q) && pf_life_clear?(x, y)
          end
          return if !d
          move_generic(d)
          l[:wait] = 0.1 if rand(3) == 0                              # and another
        end
      end

      #--- the ground round it --------------------------------------------------------------------------------------------------
      # Can it go that way? (Water for a swimmer, land for the rest: Game_Map#passable? keeps each to its own.)
      def pf_life_open?(d, wade = false)
        x, y = @x + BY_DIR[d][0], @y + BY_DIR[d][1]
        return false if !map.valid?(x, y)
        return true if wade && map.terrain_tag(x, y).can_surf_freely
        return map.passable?(@x, @y, d, self) && map.passable?(x, y, 10 - d, self)
      end

      # Nobody and nothing on that square: not the player, a follower, another of them, nor any event at all (a warp has no picture),
      # and nobody waiting to battle has an eye on it (unless it's in somebody's eye already, and getting out)
      def pf_life_clear?(x, y, living = true)
        if map == $game_map
          return false if $game_player.x == x && $game_player.y == y
          busy = false
          $game_temp.followers&.each_follower { |f, _data| busy = true if f.x == x && f.y == y && f.map == map }
          return false if busy
        end
        map.events.each_value do |e|
          next if e == self
          if e.pf_life
            return false if living && e.x == x && e.y == y && e.pf_life_solid?
          elsif e.at_coordinate?(x, y)
            return false
          end
        end
        return !MapLife.watched?(map, x, y) || MapLife.watched?(map, @x, @y)
      end

      #--- out of the way -------------------------------------------------------------------------------------------------------
      # `dir` is the way the one who wants the square is going. A step to one side; or if there's no room, they go through it.
      # With somebody already on its square (`under`) any way out will do: on ahead, or back.
      def pf_life_aside(dir, under = false)
        l = pf_life
        return l[:ghost] = 0.8 if l[:does] == :held                   # it can't: they go through it
        dir = 2 if !BY_DIR[dir]
        side = nil
        if !moving? && !jumping?
          ways = SIDES[dir].shuffle
          ways.push(dir, 10 - dir) if under
          side = ways.find { |d| pf_life_open?(d) && pf_life_clear?(@x + BY_DIR[d][0], @y + BY_DIR[d][1]) }
        end
        return l[:ghost] = 0.8 if !side
        l[:off].push(side) if l[:does] != :grazes                     # (that one finds its own way home)
        look = @direction
        self.move_speed = 3.6
        move_generic(side)
        return @direction = look if l[:does] == :sleeps || l[:still]  # it shuffles over without waking, or without looking round
        l[:hold] = 0.9                                                # the rest watch you go by
        l[:look] = true
      end

      # Back to its place, once you've left it room
      def pf_life_back(l, away)
        return if away < ((l[:way] == "") ? 3 : 2)
        d = 10 - l[:off].last
        x, y = @x + BY_DIR[d][0], @y + BY_DIR[d][1]
        return if !pf_life_clear?(x, y)
        l[:off].pop
        look = @direction
        move_generic(d)
        @direction = look if l[:does] == :sleeps || l[:still]
        l[:hold] = 0.05 if l[:off].empty? && l[:way] == ""            # and it turns the way it was
      end

      #--- spoken to ------------------------------------------------------------------------------------------------------------
      # False when it has nothing to say to you, so the button goes on to whatever else it would do there (surfing, say)
      def pf_life_greet
        l = pf_life
        return false if l[:does] == :held                             # not a sound
        return true if (l[:hold] || 0) > 0.4 && (l[:met] || 0) > 0
        return false if l[:does] == :swims && (l[:met] || 0) > 0
        if l[:still]                                                  # you hear it, and it doesn't look round
          MapLife.cry(l[:who], 80) if (l[:met] || 0) <= 0
          l[:met] = (l[:does] == :swims) ? 6 : 1.2 if (l[:met] || 0) <= 0
          return true
        end
        l[:hold] = 1.7
        l[:met] = 6
        if moving? || jumping?
          l[:look] = true
        else
          turn_toward_player
        end
        @step_anime = true if l[:does] == :sleeps
        MapLife.cry(l[:who], 80)
        MapLife.balloon(self, l[:says])
        return true
      end

      #--- bolting --------------------------------------------------------------------------------------------------------------
      def pf_life_notice(l)
        l[:run] = 0
        l[:spook] = nil
        l[:from] = [$game_player.x, $game_player.y]
        l[:hold] = 0
        l[:jolt] = System.uptime + 0.38 + (rand * 0.12)
        turn_toward_player if !l[:still]
        MapLife.balloon(self, :exclaim)
        MapLife.cry(l[:who], 45)
        MapLife.startle(self, l[:who])
      end

      def pf_life_run(l)
        if l[:jolt]
          return if l[:jolt] > System.uptime && l[:jolt] - System.uptime < 1
          l[:jolt] = nil
          return pf_life_take_off(l) if MapLife.wings?(l[:who])
          return l[:fade] = 0.5 if l[:does] == :swims                 # it goes under
          l[:wades] = MapLife.type?(l[:who], :WATER)
          self.move_speed = BOLT
          $scene.spriteset(map.map_id)&.addUserAnimation(Settings::DUST_ANIMATION_ID, @x, @y, true, 1) if $scene.is_a?(Scene_Map)
        end
        return if l[:wet]
        px, py = l[:from]
        px, py = $game_player.x, $game_player.y if map == $game_map
        best = nil
        BY_DIR.each do |d, (dx, dy)|
          next if !pf_life_open?(d, l[:wades]) || !pf_life_clear?(@x + dx, @y + dy)
          far = Math.hypot(@x + dx - px, @y + dy - py) + ((d == l[:last]) ? 0.45 : 0) + (rand * 0.5)
          far += 1.5 if l[:wades] && map.terrain_tag(@x + dx, @y + dy).can_surf_freely
          best = [far, d] if !best || far > best[0]
        end
        l[:run] += 1
        l[:fade] ||= 0.45 if l[:run] >= 5 || !best
        return jump(0, 0) if !best
        l[:last] = best[1]
        move_generic(best[1])
        return if !l[:wades] || !map.terrain_tag(@x, @y).can_surf_freely
        l[:wet] = true                                                # in it goes
        l[:fade] = 0.4
      end

      def pf_life_fade(l)
        l[:full] ||= l[:fade]
        l[:fade] -= @delta_t || 0
        @opacity = [255 * l[:fade] / l[:full], 0].max
        erase if l[:fade] <= 0
      end

      # Up and away from you, faster and faster
      def pf_life_take_off(l)
        dx, dy = @x - l[:from][0], @y - l[:from][1]
        dx = rand(2) * 2 - 1 if dx == 0 && dy == 0
        len = Math.hypot(dx, dy)
        turn = (rand - 0.5) * 0.9
        a = Math.atan2(dy / len, dx / len) + turn
        l[:lift] = [Math.cos(a), Math.sin(a) - 0.25, 0.0, y_offset.to_f]
        l.delete(:pts)
        @direction = (l[:lift][0].abs > 0.45) ? ((l[:lift][0] > 0) ? 6 : 4) : ((l[:lift][1] > 0) ? 2 : 8)
        @always_on_top = true
        @step_anime = true
        self.move_speed = 4.2
        l[:t] = nil
      end

      def pf_life_lift(l)
        dt = pf_life_dt(l)
        up = l[:lift]
        up[2] += dt
        go = (2.5 + (up[2] * 6)) * dt
        @real_x += up[0] * go * Game_Map::REAL_RES_X
        @real_y += up[1] * go * Game_Map::REAL_RES_Y
        up[3] -= (40 + (up[2] * 90)) * dt
        self.y_offset = up[3].round
        @opacity = [255 * (1.5 - up[2]) / 0.6, 255].min
        @pf_near = true
        pf_life_flap(dt)
        erase if up[2] >= 1.5
      end

      #--- flying round ---------------------------------------------------------------------------------------------------------
      def pf_life_flap(dt)
        @anime_count += dt
        beat = @move_time * 0.6
        return if @anime_count < beat
        @anime_count = 0
        @pattern = (@pattern + 1) % 4
      end

      def pf_life_fly(l)
        dt = pf_life_dt(l)
        c = MapLife.curve(@event.name, l[:pts])
        all = c[-1][2]
        return if all <= 0
        l[:s] = (l[:s] + ([l[:pace], all / 3.5].min * dt)) % all      # (one that only hangs about doesn't whizz)
        k = l[:k] || 1
        k = 1 if k >= c.length || c[k - 1][2] > l[:s]
        k += 1 while c[k][2] < l[:s] && k < c.length - 1
        l[:k] = k
        a, b = c[k - 1], c[k]
        t = (b[2] > a[2]) ? (l[:s] - a[2]) / (b[2] - a[2]) : 0
        x, y = a[0] + ((b[0] - a[0]) * t), a[1] + ((b[1] - a[1]) * t)
        @real_x, @real_y = x * Game_Map::REAL_RES_X, y * Game_Map::REAL_RES_Y
        @x, @y = x.round, y.round
        l[:calm] -= dt if l[:calm] > 0
        if l[:shy] && l[:calm] <= 0 && map == $game_map && !MapLife.scene? && [($game_player.x - @x).abs, ($game_player.y - @y).abs].max <= l[:shy]
          l[:from] = [$game_player.x, $game_player.y]                 # Ruin: not even the gulls stay
          l[:run] = 0
          return pf_life_take_off(l)
        end
        seen = pf_life_in_view?
        @pf_near = seen || l[:seen]
        l[:seen] = seen
        return if !@pf_near
        dx, dy = b[0] - a[0], b[1] - a[1]
        @direction = (dx.abs * 1.3 >= dy.abs) ? ((dx > 0) ? 6 : 4) : ((dy > 0) ? 2 : 8)
        self.y_offset = -HEIGHT - ((l[:nth] || 0) % 2 * 8) + (Math.sin((System.uptime * 1.4) + (l[:beat] * 6)) * 4).round
        l[:glide] = (l[:glide] || (rand * 5)) - dt                    # a while of beating its wings, and a while of holding them still
        l[:glide] = 3 + (rand * 4) if l[:glide] < -1.1
        pf_life_flap(dt) if l[:glide] > 0 || @pattern != 0
      end
    end

    #=============================================================================================================================
    # The player: walking into one, and the action button
    #=============================================================================================================================
    module Meet
      def move_generic(dir, turn_enabled = true)
        it = pf_life_ahead(dir)
        return super if !it
        turn_generic(dir, true) if turn_enabled
        if !$game_temp.encounter_triggered
          it.pf_life_aside(dir)
          bump_into_object
        end
        $game_temp.encounter_triggered = false
      end

      # Whoever is on the square you're walking onto, when it's you walking and you could go there
      def pf_life_ahead(dir)
        return nil if !BY_DIR[dir] || @move_route_forcing || @through || pbMapInterpreterRunning? || $PokemonGlobal.forced_movement?
        return nil if $DEBUG && Input.press?(Input::CTRL)
        it = MapLife.at($game_map, @x + BY_DIR[dir][0], @y + BY_DIR[dir][1])
        return (it && can_move_in_direction?(dir)) ? it : nil
      end

      def check_event_trigger_there(triggers)
        return true if super
        return false if !triggers.include?(0) || $game_system.map_interpreter.running? || !BY_DIR[@direction]
        it = MapLife.at($game_map, @x + BY_DIR[@direction][0], @y + BY_DIR[@direction][1])
        return it ? it.pf_life_greet : false
      end
    end
  end
end

class Game_Event
  prepend Prismfall::MapLife::Body
end

class Game_Player
  prepend Prismfall::MapLife::Meet
end

EventHandlers.add(:on_leave_tile, :prismfall_map_life,
  proc { |who, _map, _x, _y| Prismfall::MapLife.make_way(who) }
)
