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
# What it leaves alone: maps with SnapEdges, dark maps (their circle of light sits in the middle of the screen), and any
# camera a scene moves for itself (a scroll, a pan): until that scene is over the picture is the scene's.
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

    # Where the picture should be for a player it would like to be at x, y for
    def keep_in(map, x, y)
      rects = ground(map)
      if rects.length == 1                                            # alone in the world: smaller than the screen, it sits in the middle
        w, h = rects[0][2], rects[0][3]
        return [(w <= WIDE) ? (w - WIDE) / 2 : x.clamp(0, w - WIDE), (h <= HIGH) ? (h - HIGH) / 2 : y.clamp(0, h - HIGH)]
      end
      nx, ny = x, y
      4.times do
        l, t, r, m = gap(rects, nx, ny)
        break if !l
        ways = [[r - nx, 0], [l - nx - WIDE, 0], [0, m - ny], [0, t - ny - HIGH]]
        ways.select! { |dx, dy| (nx + dx - x).abs <= LEAN_X && (ny + dy - y).abs <= LEAN_Y }
        break if ways.empty?
        dx, dy = ways.min_by { |i, j| i.abs + j.abs }
        nx += dx
        ny += dy
      end
      return [nx, ny]
    end

    #--- the player carries the camera ------------------------------------------------------------------------------------------
    module Camera
      def moveto(*args)
        @pf_cam_now = true                                            # put down somewhere: no leaning over to it, it's there
        @pf_cam_held = false
        super
      end

      # Where the camera belongs for somebody standing at x, y
      def center(x, y)
        super
        here = self.map
        return if !MapEdges.ours?(here)
        here.display_x, here.display_y = MapEdges.keep_in(here, (x * Game_Map::REAL_RES_X) - Game_Player::SCREEN_CENTER_X,
                                                          (y * Game_Map::REAL_RES_Y) - Game_Player::SCREEN_CENTER_Y)
      end

      # Over a seam: the picture is where it was, and leans from there
      def pf_cam_from(x, y)
        @pf_cam_now = false
        @pf_cam_off = [x, y]
        @pf_cam_set = nil
      end

      def update_screen_position(last_real_x, last_real_y)
        here = self.map
        if !MapEdges.ours?(here)
          @pf_cam_set = nil
          return super
        end
        scene = pbMapInterpreterRunning?
        theirs = @pf_cam_set && @pf_cam_set[0] == here.map_id && (@pf_cam_set[1] != here.display_x || @pf_cam_set[2] != here.display_y)
        @pf_cam_held = true if here.scrolling? || (scene && theirs && !@pf_cam_now)
        @pf_cam_held = false if !scene && !here.scrolling?
        if @pf_cam_held                                               # a scene has the camera
          @pf_cam_set = nil
          @pf_cam_off = nil
          return super
        end
        x, y = @real_x - Game_Player::SCREEN_CENTER_X, @real_y - Game_Player::SCREEN_CENTER_Y
        to_x, to_y = MapEdges.keep_in(here, x, y)
        if @pf_cam_now
          @pf_cam_now = false
        else
          off = @pf_cam_off || [here.display_x - x, here.display_y - y]
          to_x = x + pf_cam_lean(off[0], to_x - x, (@real_x - last_real_x).abs)
          to_y = y + pf_cam_lean(off[1], to_y - y, (@real_y - last_real_y).abs)
        end
        @pf_cam_off = [to_x - x, to_y - y]
        here.display_x = to_x.round
        here.display_y = to_y.round
        @pf_cam_set = [here.map_id, here.display_x, here.display_y]
      end

      # From one lean to another: as fast as you're walking when that's all it takes, a glide when it's further
      def pf_cam_lean(from, to, walked)
        far = to - from
        return to if far.abs <= walked + 4
        dt = (@delta_t && @delta_t.between?(0.001, 0.1)) ? @delta_t : 1 / 60.0
        go = [far.abs * (1 - Math.exp(-dt * 6)), 8].max
        return from + ((far > 0) ? [go, far].min : -[go, -far].min)
      end
    end

    module Seams
      def setCurrentMap
        before = $game_map
        x, y = $game_player.real_x - before.display_x, $game_player.real_y - before.display_y
        super
        return if $game_map.equal?(before) || !MapEdges.ours?($game_map)
        $game_map.display_x = $game_player.real_x - x
        $game_map.display_y = $game_player.real_y - y
        $game_player.pf_cam_from(Game_Player::SCREEN_CENTER_X - x, Game_Player::SCREEN_CENTER_Y - y)
      end
    end
  end
end

class Game_Player
  prepend Prismfall::MapEdges::Camera
end

class PokemonMapFactory
  prepend Prismfall::MapEdges::Seams
end
