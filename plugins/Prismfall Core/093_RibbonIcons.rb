#===============================================================================
# Prismfall Core - a ribbon with a picture of its own
#-------------------------------------------------------------------------------
# Essentials draws every ribbon from one sheet (Graphics/UI/Summary/ribbons, by
# IconPosition). Prismfall's two ribbons have pictures of their own (Gemini,
# 2026-12-25, Plan #2), and the base sheet is not ours to repaint, so a ribbon
# listed here is drawn from its own 64x64 file over its place on the page. A file
# that is missing leaves the sheet's picture (pbs/ribbons_prismfall.txt's
# IconPosition) showing.
#===============================================================================
module Prismfall
  module RibbonIcons
    DIR   = "Graphics/UI/Summary/"
    FILES = {
      :PRISM          => "icon_ribbon_prism",
      :PRISMSOVEREIGN => "icon_ribbon_prism_sovereign"
    }

    def self.file(ribbon)
      name = FILES[ribbon.to_sym] rescue nil
      return nil if !name
      return pbResolveBitmap(DIR + name) ? DIR + name : nil
    end
  end
end

class PokemonSummary_Scene
  alias pf_ribbonicons_drawPageFive drawPageFive unless method_defined?(:pf_ribbonicons_drawPageFive)
  def drawPageFive
    pf_ribbonicons_drawPageFive
    overlay = @sprites["overlay"].bitmap
    own = []
    coord = 0
    (@ribbonOffset * 4...(@ribbonOffset * 4) + 12).each do |i|
      break if !@pokemon.ribbons[i]
      file = Prismfall::RibbonIcons.file(@pokemon.ribbons[i])
      if file
        x = 230 + (68 * (coord % 4))
        y = 78 + (68 * (coord / 4).floor)
        overlay.clear_rect(x, y, 64, 64)   # the sheet's picture, drawn just now
        own.push([file, x, y])
      end
      coord += 1
    end
    pbDrawImagePositions(overlay, own) if !own.empty?
  end
end
