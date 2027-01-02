#===============================================================================
# Prismfall Core - 105 Map edges: the screen doesn't look past the end of the world (Claude, 2026-12-31)
#-------------------------------------------------------------------------------
# Essentials keeps the player in the middle of the screen, so within eight squares of an edge with no map beyond it you
# see what's under everything: black, or the map's panorama. (Walked in the real engine: 149 of the first 154 hand-drawn
# maps had somewhere you could stand and see it.) `SnapEdges` stops it, but on all four sides at once, so a map with a
# neighbour can't have it.
#
# Here the camera leans in instead: it stays on the player until something that isn't there would come on to the screen,
# and then holds at the edge. Where a neighbour lies beyond it there's no edge. Where only part of a side has one, the
# camera leans as far as it has to, and it always gets there smoothly: walking over a seam never makes the picture jump.
#
# Scenes were written for a camera that sits on the player, and they still get one. The map keeps, beside the picture
# that's shown, the picture as it would be if it could look past the edges (`pf_cam`): that's the one a scene moves, with
# Scroll Map, pbScrollMapTo, pfm_pan_home or by setting display_x itself. What's shown is that picture brought back
# inside the ground. So "scroll 5 left" from beside an edge ends where its author framed it, the scroll back ends where
# it began, and a pan out over the edge of the world stops at the edge. When the scene is over the picture is the
# player's again, and comes home by itself if the scene left it somewhere else.
#
# What it leaves alone: maps with SnapEdges, and dark maps (their circle of light sits in the middle of the screen).
#===============================================================================
module Prismfall
  module MapEdges
    WIDE   = Settings::SCREEN_WIDTH * Game_Map::X_SUBPIXELS
    HIGH   = Settings::SCREEN_HEIGHT * Game_Map::Y_SUBPIXELS
    # How far it may lean: the square you're on is always in the picture, whole
    LEAN_X = (WIDE - Game_Map::REAL_RES_X) / 2
    LEAN_Y = (HIGH - Game_Map::REAL_RES_Y) / 2
    THIN   = 6              # a sliver narrower than this many quarter-pixels isn't a gap

    module_function

    def ours?(map)
      return false if !map || !$map_factory
      @ours ||= {}
      id = map.map_id
      if !@ours.key?(id)
        meta = GameData::MapMetadata.try_get(id)
        @ours[id] = !(meta && (meta.snap_edges || meta.dark_map))
      end
      return @ours[id]
    end

    # The map and its neighbours, as rectangles seen from the map: [left, top, right, bottom]
    def ground(map)
      @ground ||= {}
      return @ground[map.map_id] ||= begin
        all = [[0, 0, map.width, map.height]]
        MapFactoryHelper.eachConnectionForMap(map.map_id) do |c|
          c = [c[3], c[4], c[5], c[0], c[1], c[2]] if c[0] != map.map_id
          w, h = MapFactoryHelper.getMapDims(c[3])
          all << [c[1] - c[4], c[2] - c[5], c[1] - c[4] + w, c[2] - c[5] + h]
        end
        all.map { |r| [r[0] * Game_Map::REAL_RES_X, r[1] * Game_Map::REAL_RES_Y, r[2] * Game_Map::REAL_RES_X, r[3] * Game_Map::REAL_RES_Y] }
      end
    end

    # What of the picture at x, y has nothing in it: the biggest piece, or nil
    def gap(rects, x, y)
      left = [[x, y, x + WIDE, y + HIGH]]
      rects.each do |a, b, c, d|
        left = left.flat_map do |l, t, r, m|
          next [[l, t, r, m]] if a >= r || c <= l || b >= m || d <= t
          out = []
          out << [l, t, r, b] if b > t
          out << [l, d, r, m] if d < m
          t2, m2 = [t, b].max, [m, d].min
          out << [l, t2, a, m2] if a > l
          out << [c, t2, r, m2] if c < r
          out
        end
      end
      left.reject! { |l, t, r, m| r - l < THIN || m - t < THIN }
      return left.max_by { |l, t, r, m| (r - l) * (m - t) }
    end

    # The nearest picture to the one at x, y that has ground all over it. `near`: and never so far from it that the middle
    # of the first one is off the second (the player's own picture: the square they stand on stays on the screen)
    def keep_in(map, x, y, near = true)
      rects = ground(map)
      if rects.length == 1                                            # alone in the world: smaller than the screen, it sits in the middle
        w, h = rects[0][2], rects[0][3]
        return [(w <= WIDE) ? (w - WIDE) / 2 : x.clamp(0, w - WIDE), (h <= HIGH) ? (h - HIGH) / 2 : y.clamp(0, h - HIGH)]
      end
      nx, ny = x, y
      if !near                                                        # (a scene may be looking a long way out: first, back over the land)
        l, t, r, m = rects.map { |q| q[0] }.min, rects.map { |q| q[1] }.min, rects.map { |q| q[2] }.max, rects.map { |q| q[3] }.max
        nx = (r - l <= WIDE) ? l + ((r - l - WIDE) / 2) : nx.clamp(l, r - WIDE)
        ny = (m - t <= HIGH) ? t + ((m - t - HIGH) / 2) : ny.clamp(t, m - HIGH)
      end
      4.times do
        l, t, r, m = gap(rects, nx, ny)
        break if !l
        ways = [[r - nx, 0], [l - nx - WIDE, 0], [0, m - ny], [0, t - ny - HIGH]]
        ways.select! { |dx, dy| (nx + dx - x).abs <= LEAN_X && (ny + dy - y).abs <= LEAN_Y } if near
        break if ways.empty?
        dx, dy = ways.min_by { |i, j| i.abs + j.abs }
        nx += dx
        ny += dy
      end
      return [nx, ny]
    end

    def home(player)
      return [player.real_x - Game_Player::SCREEN_CENTER_X, player.real_y - Game_Player::SCREEN_CENTER_Y]
    end

    # From one lean to another: at once as far as the picture itself moved, and the rest at a glide (dt: this frame's time, or nil)
    def lean(from, to, moved, dt)
      far = to - from
      return to if far.abs <= moved + 4
      go = moved
      go = [go, far.abs * (1 - Math.exp(-dt * 6)), 8].max if dt
      return from + ((far > 0) ? [go, far].min : -[go, -far].min)
    end

    #--- the map keeps two pictures: the one a scene moves, and the one that's shown ---------------------------------------------
    module Picture
      HOLD = 0.3            # seconds after a scene before the picture is the player's again

      def setup(*args)
        @pf_cam_raw = true
        super
      ensure
        @pf_cam_raw = false
        @pf_cam = @pf_cam_off = nil
        @pf_cam_held = false
      end

      def pf_cam_mine?; return $game_map.equal?(self) && MapEdges.ours?(self); end

      # The picture as it would be without the edges: [x, y]
      def pf_cam; return @pf_cam || [@display_x, @display_y]; end
      def pf_cam_held?; return @pf_cam_held ? true : false; end

      # Anybody setting the picture is setting that one
      def display_x=(value)
        return super if @pf_cam_raw || !pf_cam_mine?
        pf_cam_to(value, pf_cam[1], true)
      end

      def display_y=(value)
        return super if @pf_cam_raw || !pf_cam_mine?
        pf_cam_to(pf_cam[0], value, true)
      end

      def scroll_up(distance);    return pf_cam_mine? ? pf_cam_by(0, -distance) : super; end
      def scroll_down(distance);  return pf_cam_mine? ? pf_cam_by(0, distance) : super; end
      def scroll_left(distance);  return pf_cam_mine? ? pf_cam_by(-distance, 0) : super; end
      def scroll_right(distance); return pf_cam_mine? ? pf_cam_by(distance, 0) : super; end

      def start_scroll(*args)
        was = pf_cam_scroll
        super
        pf_cam_scroll_begins if pf_cam_scroll != was
      end

      def start_scroll_custom(*args)
        was = pf_cam_scroll
        super
        pf_cam_scroll_begins if pf_cam_scroll != was
      end

      def pf_cam_scroll; return [@scroll_start_x, @scroll_start_y, @scroll_distance_x, @scroll_distance_y, @scroll_timer_start]; end

      # A scroll sets out from the scene's picture, and Game_Map#update carries it on from there through display_x=
      def pf_cam_scroll_begins
        return if !pf_cam_mine?
        @scroll_start_x, @scroll_start_y = pf_cam
        @pf_cam_held = true
      end

      def pf_cam_by(dx, dy); pf_cam_to(pf_cam[0] + dx, pf_cam[1] + dy, true); end

      # The scene's picture goes there, and what's shown goes with it as far as it can
      def pf_cam_to(x, y, scene = false)
        was = pf_cam
        @pf_cam_off ||= [0, 0]
        @pf_cam = [x, y]
        @pf_cam_held = true if scene
        pf_cam_step((x - was[0]).abs, (y - was[1]).abs)
        return if !scene || scrolling? || !$game_player || !$game_player.map.equal?(self)
        # A picture put back exactly as it was read, when it was the player's (a scene restoring what it found): it's the
        # player's again, so whatever the scene does next sets out from the player, as its author meant
        c = MapEdges.home($game_player)
        pf_cam_rebase(*c) if c != [x, y] && MapEdges.keep_in(self, *c) == [x, y]
      end

      # Put down somewhere: both pictures are there at once
      def pf_cam_put(x, y, scene = false)
        @pf_cam = [x, y]
        @pf_cam_held = true if scene
        tx, ty = MapEdges.keep_in(self, x, y, !@pf_cam_held)
        @pf_cam_off = [tx - x, ty - y]
        pf_cam_show(tx, ty)
      end

      # The scene's picture is somewhere else and what's shown stays where it is (it will glide over)
      def pf_cam_rebase(x, y)
        @pf_cam = [x, y]
        @pf_cam_off = [@display_x - x, @display_y - y]
      end

      # Over a seam: the same two pictures as the last map had, in this map's squares
      def pf_cam_takes(cam, shown, held, dx, dy)
        @pf_cam = [cam[0] + dx, cam[1] + dy]
        @pf_cam_off = [shown[0] - cam[0], shown[1] - cam[1]]
        @pf_cam_held = held
        @pf_cam_free = 0
        pf_cam_show(shown[0] + dx, shown[1] + dy)
      end

      def pf_cam_forget
        @pf_cam = @pf_cam_off = nil
        @pf_cam_held = false
      end

      def pf_cam_step(moved_x, moved_y, dt = nil)
        vx, vy = @pf_cam
        tx, ty = MapEdges.keep_in(self, vx, vy, !@pf_cam_held)
        ox = MapEdges.lean(@pf_cam_off[0], tx - vx, moved_x, dt)
        oy = MapEdges.lean(@pf_cam_off[1], ty - vy, moved_y, dt)
        @pf_cam_off = [ox, oy]
        pf_cam_show(vx + ox, vy + oy)
      end

      def pf_cam_show(x, y)
        @pf_cam_raw = true
        self.display_x = x.round
        self.display_y = y.round
      ensure
        @pf_cam_raw = false
      end

      # Once a frame, from the player. Nobody else has the picture: it's on the player. A scene has it: it stays the
      # scene's, and goes with the player only as the engine has it, when they walk out from the middle of it.
      def pf_cam_frame(player, last_real_x, last_real_y, walking, dt)
        dt = 1 / 60.0 if !dt || !dt.between?(0.001, 0.1)
        if @pf_cam_held
          if scrolling? || pbMapInterpreterRunning? || $game_temp.in_mini_update || $game_temp.message_window_showing
            @pf_cam_free = 0
          else
            @pf_cam_free = (@pf_cam_free || 0) + dt
            if @pf_cam_free >= HOLD
              @pf_cam_held = false
              pf_cam_rebase(*MapEdges.home(player))
            end
          end
        end
        @pf_cam_off ||= [0, 0]
        was = (@pf_cam ||= [@display_x, @display_y])
        if @pf_cam_held
          vx, vy = was
          if walking && !scrolling?
            x, y = player.real_x, player.real_y
            mid_x, mid_y = vx + Game_Player::SCREEN_CENTER_X, vy + Game_Player::SCREEN_CENTER_Y
            vx += x - last_real_x if (x < last_real_x && x < mid_x) || (x > last_real_x && x > mid_x)
            vy += y - last_real_y if (y < last_real_y && y < mid_y) || (y > last_real_y && y > mid_y)
          end
          @pf_cam = [vx, vy]
        else
          @pf_cam = MapEdges.home(player)
        end
        pf_cam_step((@pf_cam[0] - was[0]).abs, (@pf_cam[1] - was[1]).abs, dt)
      end
    end

    #--- the player carries the camera ------------------------------------------------------------------------------------------
    module Camera
      def moveto(*args)
        @pf_cam_moveto = true
        super
      ensure
        @pf_cam_moveto = false
      end

      # Where the camera belongs for somebody standing at x, y. (From a scene's own script it's a cut: the scene has the picture.)
      def center(x, y)
        here = self.map
        return super if !MapEdges.ours?(here)
        here.pf_cam_put((x * Game_Map::REAL_RES_X) - Game_Player::SCREEN_CENTER_X, (y * Game_Map::REAL_RES_Y) - Game_Player::SCREEN_CENTER_Y,
                        !@pf_cam_moveto && pbMapInterpreterRunning?)
      end

      def update_screen_position(last_real_x, last_real_y)
        here = self.map
        return super if !MapEdges.ours?(here)
        here.pf_cam_frame(self, last_real_x, last_real_y, @moved_last_frame || @moved_this_frame, @delta_t)
      end
    end

    module Seams
      def setCurrentMap
        before = $game_map
        x, y = $game_player.real_x, $game_player.real_y
        cam, shown, held = before.pf_cam, [before.display_x, before.display_y], before.pf_cam_held?
        super
        return if $game_map.equal?(before)
        if MapEdges.ours?(before) && MapEdges.ours?($game_map)
          $game_map.pf_cam_takes(cam, shown, held, $game_player.real_x - x, $game_player.real_y - y)
        end
        before.pf_cam_forget
      end
    end

    # Back to the player, wherever a scene has left the picture (pfm_pan_home): `time` seconds
    def pan_home(time)
      map = $game_map
      x0, y0 = map.pf_cam
      t0 = System.uptime
      loop do
        k = [(System.uptime - t0) / time, 1.0].min
        e = 0.5 - (0.5 * Math.cos(Math::PI * k))
        x1, y1 = home($game_player)
        map.pf_cam_to(x0 + ((x1 - x0) * e), y0 + ((y1 - y0) * e), true)
        break if k >= 1.0
        pbWait(0.02)
      end
      map.pf_cam_to(*home($game_player), true)
      return true
    end
  end
end

class Game_Map
  prepend Prismfall::MapEdges::Picture
end

class Game_Player
  prepend Prismfall::MapEdges::Camera
end

class PokemonMapFactory
  prepend Prismfall::MapEdges::Seams
end

#-------------------------------------------------------------------------------
# The engine's two pans to a square read where the picture is to work out how far to go: they read the scene's picture.
#-------------------------------------------------------------------------------
alias pf_edges_pbScrollMapTo pbScrollMapTo unless defined?(pf_edges_pbScrollMapTo)
def pbScrollMapTo(x, y, speed = 4)
  map = $game_map
  return pf_edges_pbScrollMapTo(x, y, speed) if !map.pf_cam_mine? || !map.valid?(x, y) || !(0..6).include?(speed)
  vx, vy = map.pf_cam
  offset_x = x - ((vx + Game_Player::SCREEN_CENTER_X).to_f / Game_Map::REAL_RES_X)
  offset_y = y - ((vy + Game_Player::SCREEN_CENTER_Y).to_f / Game_Map::REAL_RES_Y)
  return if offset_x == 0 && offset_y == 0
  if speed == 0
    map.pf_cam_by(offset_x * Game_Map::REAL_RES_X, offset_y * Game_Map::REAL_RES_Y)
  else
    map.start_scroll_custom(offset_x, offset_y, speed)
    loop do
      Graphics.update
      Input.update
      pbUpdateSceneMap
      break if !map.scrolling?
    end
  end
end

#-------------------------------------------------------------------------------
# A room smaller than the screen: the indoor sheet's dark isn't quite black, and with an evening tint on it you could see
# where the map stopped. The same dark goes on underneath, out to the edges of the screen, in the same light.
#-------------------------------------------------------------------------------
module Prismfall
  module MapEdges
    INDOOR_SHEET = "Prismfall Interior"

    module_function

    # The dark in the room's own top left corner: [tile number], or nil if the map isn't a small room with dark round it
    def small_room_dark(map)
      return nil if !map || (map.width * Game_Map::TILE_WIDTH >= Graphics.width && map.height * Game_Map::TILE_HEIGHT >= Graphics.height)
      return nil if map.tileset_name != INDOOR_SHEET
      tile = map.data[0, 0, 0].to_i
      return (tile >= 384) ? tile : nil
    end
  end
end

EventHandlers.add(:on_new_spriteset_map, :pf_small_room_dark,
  proc { |spriteset, viewport|
    tile = Prismfall::MapEdges.small_room_dark(spriteset.map)
    next if !tile
    picture = pbGetTileBitmap(spriteset.map.tileset_name, tile, 0) rescue next
    dark = Sprite.new(viewport)
    dark.bitmap = picture.respond_to?(:bitmap) ? picture.bitmap : picture
    dark.src_rect.set(0, 0, 1, 1)                     # one dot of it, as big as the screen
    dark.zoom_x = Graphics.width
    dark.zoom_y = Graphics.height
    dark.z = -100
    spriteset.addUserSprite(dark)
  }
)
