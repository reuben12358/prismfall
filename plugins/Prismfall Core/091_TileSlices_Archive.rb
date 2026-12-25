#===============================================================================
# Prismfall Core - 091 TileSlices Archive / PhysFS Support (Gemini, 2026-12-24)
#-------------------------------------------------------------------------------
# Core 077 (077_TileSlices.rb) reads Graphics/Tilesets/slices/<sheet>/index.txt
# and checks Graphics/Tilesets/<sheet>.png via FileTest.exist? / File.read /
# File.size. That works on loose desktop builds, but inside archived builds like
# prismfall-play (Game.rgss3a / prismfall.mkxpz mounted in mkxp-z PhysFS),
# Ruby's FileTest.exist? returns false, silently disabling tile slices where
# they help most (WASM browser map transitions).
#
# Numbered 091 so it is guaranteed to load after 077_TileSlices.rb under every
# sort order. Preserves Core 077's exact loose-file fast path first, and falls
# back to mkxp-z's native PhysFS raw reader load_data(path, true) when running
# from an encrypted RGSS3A / MKXPZ archive.
#===============================================================================
if defined?(Prismfall::TileSlices)
  module Prismfall
    module TileSlices
      class << self
        alias pf_ts_loose_read_index read_index unless method_defined?(:pf_ts_loose_read_index)

        def read_index(sheet)
          res = pf_ts_loose_read_index(sheet)
          return res if res
          return nil if !respond_to?(:load_data, true) && !Kernel.respond_to?(:load_data)
          file = "#{DIR}/#{sheet}/index.txt"
          whole = "Graphics/Tilesets/#{sheet}.png"
          raw_idx = load_data(file, true)
          return nil if !raw_idx.is_a?(String) || raw_idx.empty?
          head, list = raw_idx.split("\n", 2)
          return nil if !head || !list
          expected = head[/\Asize (\d+)/, 1].to_i
          return nil if expected <= 0
          raw_whole = load_data(whole, true)
          return nil if !raw_whole.is_a?(String) || raw_whole.bytesize != expected
          return list.split.map(&:to_i).to_h { |n| [n, true] }
        rescue StandardError
          return nil
        end
      end
    end
  end
end
