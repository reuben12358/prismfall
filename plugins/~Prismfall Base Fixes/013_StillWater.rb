#===============================================================================
# Prismfall - still water shows over the ground it is drawn on (Claude, 2026-12-28)
#
# The engine draws still water (terrain tag 6) at height -100, under everything, so that reflections (-50) can lie
# between it and the map (0). That only works where there is nothing under the water on the map. Ours has the floor
# of the cave or the snow under it, for its banks: the floor was drawn over the water, and 164 maps had pools and
# lakes nobody could see (tools/audit/still_water.py counts them).
# Here the layers under still water go below it: ground -110, water -100, reflection -50, everything else as it was.
#===============================================================================
class TilemapRenderer
  class TileSprite
    attr_accessor :pf_stack                  # the three sprites of its square: they are moved about together, always
  end

  PF_UNDER_WATER = -110

  alias pf_still_refresh_tile_z refresh_tile_z unless method_defined?(:pf_still_refresh_tile_z)
  def refresh_tile_z(tile, map, y, layer, tile_id)
    pf_still_refresh_tile_z(tile, map, y, layer, tile_id)
    stack = tile.pf_stack
    return if !stack
    top = stack.rindex { |t| t.shows_reflection && t.visible }
    stack.each_with_index do |t, i|
      if top && i < top && !t.shows_reflection
        t.z = PF_UNDER_WATER + i
      elsif t.z < -100                                    # the water that was over it is gone
        pf_still_refresh_tile_z(t, map, y, i, t.tile_id || 0)
      end
    end
  end

  alias pf_still_refresh_tile refresh_tile unless method_defined?(:pf_still_refresh_tile)
  def refresh_tile(tile, x, y, map, layer, tile_id)
    tile.pf_stack ||= @tiles[x][y]
    pf_still_refresh_tile(tile, x, y, map, layer, tile_id)
  end
end
