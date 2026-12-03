#===============================================================================
# Prismfall Maps - 024 legacy event-script calls (mapgen/ruby/024_LegacyCalls.rb, copied by build.py)
#-------------------------------------------------------------------------------
# Essentials v21.1 rewrites a few pre-v20 calls when it compiles RMXP events (Compiler::SCRIPT_REPLACEMENTS in
# 398_Compiler_MapsAndEvents.rb: "pbHasItem?" -> "$bag.has?", ...). Our maps are written by mapgen/build.py and never
# pass through that compiler, so an old call in a spec script would raise NoMethodError (an EventScriptError crash).
# These keep the old names working with the meaning the compiler gives them. New scripts should call $bag directly.
#===============================================================================
if !defined?(pbHasItem?)
  def pbHasItem?(item)
    return false if !$bag
    return $bag.has?(item)
  end
end

if !defined?(pbQuantity)
  def pbQuantity(item)
    return 0 if !$bag
    return $bag.quantity(item)
  end
end

# pbPlayCry went in v20 (GameData::Species.play_cry / Pokemon#play_cry). 743, 768, 770, 805, 806 and 850 call it.
if !defined?(pbPlayCry)
  def pbPlayCry(pkmn, volume = 90, pitch = nil)
    return if !pkmn
    return pkmn.play_cry(volume, pitch) if pkmn.is_a?(Pokemon)
    return Pokemon.play_cry(pkmn, 0, volume, pitch || 100)
  end
end
