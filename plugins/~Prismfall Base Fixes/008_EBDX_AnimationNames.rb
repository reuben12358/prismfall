#===============================================================================
# Prismfall Base Fixes - two Elite Battle DX move animations registered under the wrong name
#===============================================================================
# Found 2026-12-10 by comparing each animation file's name with what it registers (both base projects have both):
#
#   * Move Animations/GRASSYTERRAIN.rb registers its animation as :MISTYTERRAIN (the file was copied from
#     MISTYTERRAIN.rb and the name on line 4 never changed). MISTYTERRAIN.rb loads later and wins, so Misty Terrain
#     was right, the green animation was never played by anything, and Grassy Terrain fell through to a generic
#     one (the bridge's wiring had it borrow Ingrain).
#   * Move Animations/FRENZYPLANT.rb is a full animation of its own, but VINEWHIP.rb, which loads after it, also
#     registers :FRENZYPLANT (as a recoloured Vine Whip, from before the dedicated one existed) and replaced it.
#     Frenzy Plant, and Bloom Doom which borrows it, played three vines.
#
# Both are fixed in the source as PluginManager evaluates it (the mechanism of 001_EBDX_BootFix.rb): the first file
# registers :GRASSYTERRAIN, and the stale Vine Whip variant gets a name nothing asks for. A base project that has
# fixed either itself no longer matches the line and is left alone.
#===============================================================================
module PluginManager
  PRISMFALL_SOURCE_PATCHES = {} if !const_defined?(:PRISMFALL_SOURCE_PATCHES)
  PRISMFALL_SOURCE_PATCHES[:ebdx_grassy_terrain_anim] = {
    :file => "GRASSYTERRAIN.rb", :line => /^EliteBattle\.defineMoveAnimation\(:MISTYTERRAIN\)/,
    :with => "EliteBattle.defineMoveAnimation(:GRASSYTERRAIN)",
    :note => "registered the Grassy Terrain animation under its own name (it said :MISTYTERRAIN)"
  }
  PRISMFALL_SOURCE_PATCHES[:ebdx_frenzy_plant_anim] = {
    :file => "VINEWHIP.rb", :line => /^EliteBattle\.defineMoveAnimation\(:FRENZYPLANT\)/,
    :with => "EliteBattle.defineMoveAnimation(:PF_FRENZYPLANT_VINES)",
    :note => "kept Frenzy Plant's own animation (the Vine Whip variant no longer replaces it)"
  }
end
