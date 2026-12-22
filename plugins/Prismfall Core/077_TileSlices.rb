#===============================================================================
# Prismfall - maps load only the tiles they use (Claude, 2026-12-22)
#
# Our biggest tileset is 114,240 pixels tall, 117 MB once decoded. The engine decoded the whole sheet on every map change
# and once more for every different tile an event wears: walking into a gym's puzzle room took 3 to 4 seconds. A map
# uses about a hundred of its 25,000 tiles, so the build cuts each big sheet into slices of 64 tiles
# (tools/tileset_slices.py: Graphics/Tilesets/slices/<sheet>/NNN.png) and this file puts the ones a map needs on one
# small picture for the renderer.
#   - a tile a script sets later (a door, a puzzle piece) brings its slice in when it is first drawn
#   - an event's tile picture is copied from that same picture, not from the file again
#   - no slices, or a sheet changed since they were cut (its size differs): the whole sheet, as before
# Measure with tools/harness/visual/perf/010_MapPerf.rb (PERF_LOAD=1).
#===============================================================================
module Prismfall
  module TileSlices
    DIR     = "Graphics/Tilesets/slices"
    SIDE    = 256                          # a slice: 8 x 8 tiles
    TILES   = 64
    ACROSS  = 4                            # slices side by side on the picture
    SPARE   = 5                            # room for slices that scripts ask for later
    FIRST   = 384                          # tile ids below are autotiles

    @index = {}
    @map = nil

    class << self
      attr_accessor :map                   # the map whose spriteset is being made
    end

    module_function

    # The slice numbers that exist for this sheet, or nil if it has none (or they were cut from another version of it).
    def index(sheet)
      return @index[sheet] if @index.key?(sheet)
      @index[sheet] = read_index(sheet)
    end

    def read_index(sheet)
      file = "#{DIR}/#{sheet}/index.txt"
      whole = "Graphics/Tilesets/#{sheet}.png"
      return nil if !FileTest.exist?(file) || !FileTest.exist?(whole)
      head, list = File.read(file).split("\n", 2)
      return nil if head[/\Asize (\d+)/, 1].to_i != File.size(whole)
      return list.split.map(&:to_i).to_h { |n| [n, true] }
    rescue StandardError
      return nil
    end

    # Every slice the map's own tiles and its events' tile pictures are on.
    def needed(map)
      used = {}
      data = map.data
      data.zsize.times do |z|
        data.ysize.times do |y|
          data.xsize.times do |x|
            id = data[x, y, z]
            used[(id - FIRST) / TILES] = true if id >= FIRST
          end
        end
      end
      map.events.each_value do |ev|
        pages = (ev.instance_variable_get(:@event).pages rescue nil) || []
        pages.each { |pg| used[(pg.graphic.tile_id - FIRST) / TILES] = true if pg.graphic.tile_id >= FIRST }
      end
      return used.keys
    end

    # One sheet's slices on one picture.
    class Picture
      attr_reader :bitmap

      def initialize(sheet, slices)
        @sheet = sheet
        @have  = TileSlices.index(sheet)
        @slot  = {}
        make_room(slices.count { |n| @have[n] } + SPARE)
        slices.each { |n| add(n) }
      end

      def dispose
        @bitmap&.dispose
        @bitmap = nil
      end

      # Returns true if the picture had to grow (it is another Bitmap then).
      def add(n)
        return false if @slot[n]
        return (@slot[n] = -1) && false if !@have[n]          # an empty slice: nothing to draw
        used = @slot.count { |_n, s| s >= 0 }
        grown = false
        if used >= @room
          make_room(used + 1 + SPARE)
          grown = true
        end
        piece = Bitmap.new(format("%s/%s/%03d", DIR, @sheet, n))
        @bitmap.blt((used % ACROSS) * SIDE, (used / ACROSS) * SIDE, piece, piece.rect)
        piece.dispose
        @slot[n] = used
        return grown
      end

      # [x, y] of a tile on the picture; nil for a tile on an empty slice.
      def at(tile_id)
        n = (tile_id - FIRST) / TILES
        add(n) if !@slot[n]
        s = @slot[n]
        return nil if s < 0
        k = (tile_id - FIRST) % TILES
        return [((s % ACROSS) * SIDE) + ((k % 8) * 32), ((s / ACROSS) * SIDE) + ((k / 8) * 32)]
      end

      def make_room(n)
        rows = [(n.to_f / ACROSS).ceil, 1].max
        old = @bitmap
        @bitmap = Bitmap.new(ACROSS * SIDE, rows * SIDE)
        @bitmap.blt(0, 0, old, old.rect) if old
        old&.dispose
        @room = rows * ACROSS
      end
      private :make_room
    end
  end
end

class TilemapRenderer
  class TilesetBitmaps
    def pf_pictures; return @pf_pictures ||= {}; end

    alias pf_slices_add add unless method_defined?(:pf_slices_add)
    def add(filename)
      ts = Prismfall::TileSlices
      map = ts.map
      if !map || nil_or_empty?(filename) || (@bitmaps[filename] && !pf_pictures[filename]) || !ts.index(filename)
        return pf_slices_add(filename)
      end
      slices = ts.needed(map)
      if (pic = pf_pictures[filename])                        # a connected map on the same sheet
        slices.each { |n| pic.add(n) }
        pf_picture_changed(filename)
        @load_counts[filename] += 1
        return
      end
      pic = pf_pictures[filename] = ts::Picture.new(filename, slices)
      self[filename] = pic.bitmap
      @load_counts[filename] = 1
    end

    # The picture grew: every tile on screen that used the old one takes the new one (the slices stay where they were).
    def pf_picture_changed(filename)
      fresh = pf_pictures[filename].bitmap
      return if @bitmaps[filename].equal?(fresh)
      @bitmaps[filename] = fresh
      renderer = ($scene.is_a?(Scene_Map)) ? $scene.map_renderer : nil
      return if !renderer || !renderer.tilesets.equal?(self)
      renderer.instance_variable_get(:@tiles).each do |col|
        col.each do |coord|
          coord.each do |tile|
            next if tile.filename != filename || tile.is_autotile
            r = tile.src_rect
            x, y, w, h = r.x, r.y, r.width, r.height
            tile.bitmap = fresh
            tile.src_rect.set(x, y, w, h)
          end
        end
      end
    end

    alias pf_slices_remove remove unless method_defined?(:pf_slices_remove)
    def remove(filename)
      pf_slices_remove(filename)
      pf_pictures.delete(filename) if !@bitmaps[filename]
    end

    alias pf_slices_set_src_rect set_src_rect unless method_defined?(:pf_slices_set_src_rect)
    def set_src_rect(tile, tile_id)
      pic = pf_pictures[tile.filename]
      return pf_slices_set_src_rect(tile, tile_id) if !pic
      x, y = pic.at(tile_id)
      pf_picture_changed(tile.filename)
      tile.bitmap = pic.bitmap if !tile.bitmap.equal?(pic.bitmap)
      if x
        tile.src_rect.set(x, y, 32, 32)
      else
        tile.src_rect.set(0, 0, 0, 0)
      end
    end
  end
end

class Spriteset_Map
  alias pf_slices_initialize initialize unless private_method_defined?(:pf_slices_initialize)
  def initialize(map = nil)
    Prismfall::TileSlices.map = map || $game_map
    pf_slices_initialize(map)
  ensure
    Prismfall::TileSlices.map = nil
  end
end

module RPG
  module Cache
    class << self
      # An event's tile: from the sheet the renderer has on screen, when it has it (the base decodes the file each time).
      alias pf_slices_tileEx tileEx unless method_defined?(:pf_slices_tileEx)
      def tileEx(filename, tile_id, hue, width = 1, height = 1, &blk)
        key = [filename, tile_id, hue, width, height]
        sheets = ($scene.is_a?(Scene_Map) && $scene.map_renderer && !$scene.map_renderer.disposed?) ? $scene.map_renderer.tilesets : nil
        if fromCache(key) || tile_id < Prismfall::TileSlices::FIRST || !sheets || !sheets[filename]
          return pf_slices_tileEx(filename, tile_id, hue, width, height, &blk)
        end
        ret = BitmapWrapper.new(32 * width, 32 * height)
        probe = Prismfall::TileSlices::Probe.new(filename, Rect.new(0, 0, 32, 32), sheets[filename])
        height.times do |row|
          width.times do |col|
            id = tile_id - ((height - 1 - row) * 8) + col
            next if id < Prismfall::TileSlices::FIRST
            sheets.set_src_rect(probe, id)
            ret.blt(col * 32, row * 32, probe.bitmap, probe.src_rect) if probe.src_rect.width > 0
          end
        end
        ret.hue_change(hue) if hue != 0
        @cache[key] = ret
        return ret
      end
    end
  end
end

module Prismfall
  module TileSlices
    # Stands in for a tile sprite when only the place of a tile is wanted.
    Probe = Struct.new(:filename, :src_rect, :bitmap)
  end
end
