#===============================================================================
# Prismfall - a waterfall that runs the wrong way (Claude, 2026-12-28; the beat is Gemini's, PF-77 section 3)
#
# Prism Falls in Chapter 9: the middle fall runs upward for two seconds. It is the map's own water with its frames
# played backwards, not a picture laid over it, so it still fits after the map is redrawn. Any autotile of the current
# map with "Waterfall" in its name, between two columns:
#     pf_falls_up(57, 66, 2.0)        # first column, last column, seconds
# Costs nothing when no fall is running: one test a frame.
#===============================================================================
module Prismfall
  module FallsUp
    class << self
      attr_reader :columns, :map_id

      def start(first, last, seconds)
        @columns, @map_id, @until = (first..last), $game_map.map_id, System.uptime + seconds
      end

      # still going? It ends by the clock, or when you leave the map
      def running?
        return @columns && System.uptime < @until && $game_map&.map_id == @map_id
      end

      def stop; @columns = nil; end
    end
  end
end

def pf_falls_up(first, last, seconds = 2.0)
  Prismfall::FallsUp.start(first, last, seconds)
end

class TilemapRenderer
  alias pf_falls_update update unless method_defined?(:pf_falls_update)
  def update
    pf_falls_update
    falls = Prismfall::FallsUp
    return if !falls.columns
    if !falls.running?
      falls.stop
      refresh                                           # everything back on its own frame
      return
    end
    left = ($game_map.display_x.to_f / Game_Map::X_SUBPIXELS).round
    @tiles.each do |col|
      col.each do |stack|
        stack.each do |tile|
          next if !tile.animated || !tile.visible || !tile.filename.include?("Waterfall")
          next if !falls.columns.include?((tile.x + left) / DISPLAY_TILE_WIDTH)
          frames = @autotiles.frame_count(tile.filename)
          tile.src_rect.x = (frames - 1 - @autotiles.current_frame(tile.filename)) * SOURCE_TILE_WIDTH
        end
      end
    end
  end
end
