#===============================================================================
# Prismfall Z-Power - 001 Config (SPINE Revision 19: the Eevee Octave; Revision 23: one ring, 18 crystals)
#-------------------------------------------------------------------------------
# A small Z-move system for Essentials v21.1 + Elite Battle DX, scoped to what
# the Eevee Octave needs (design/EEVEE_OCTAVE.md section 5):
#   * type Z-crystals turn a damaging move of their type into that type's
#     Z-move (power from the base move, Gen 7 table; physical/special from the
#     base move; hits through Protect for 1/4 damage; never misses)
#   * Eevium Z turns Eevee's Last Resort into Extreme Evoboost (+2 Atk, Def,
#     Sp. Atk, Sp. Def and Speed)
#   * once per trainer per battle; the crystal is never used up and cannot be
#     knocked off, stolen, swapped or flung
#   * the player needs a ring: since SPINE Rev 23 that is the Warden's ring
#     (MEGARING, forged by Brann at 15 badges), the same one that opens Megas; the
#     old Z-Power Ring still counts for saves that hold it. NPC trainers only
#     need the crystal on their Pokemon. Wild Pokemon never use Z-Power.
#   * one Z-move per SIDE per battle (Prismfall Mega's Z_LIMIT); Megas are one per trainer (its LIMIT)
# Data: pbs/moves_zpower.txt (the Z-moves) and pbs/items_zpower.txt (crystals,
# ring). Add a crystal by adding its item and one line below; nothing else.
# Why not the Deluxe Battle Kit's Z-Power add-on: it is built on the Deluxe
# Battle Kit, a battle-UI framework of its own, and this game's battle UI is
# Elite Battle DX (see design/EEVEE_OCTAVE.md section 5.1).
#===============================================================================
module PrismfallZ
  RING = :MEGARING            # the one ring (SPINE Rev 23): Brann's, forged late in Act IV (AS_FORGE_REMEMBERS)
  LEGACY_RINGS = [:ZPOWERRING] # still accepted, so an old save that holds it loses nothing

  def self.player_ring?
    return false if !$bag
    return true if $bag.has?(RING)
    return LEGACY_RINGS.any? { |r| GameData::Item.exists?(r) && $bag.has?(r) }
  end

  # Type crystal => the type it powers. Its Z-move is TYPE_ZMOVES[type].
  CRYSTALS = {
    :NORMALIUMZ  => :NORMAL,
    :FIGHTINIUMZ => :FIGHTING,
    :FLYINIUMZ   => :FLYING,
    :POISONIUMZ  => :POISON,
    :GROUNDIUMZ  => :GROUND,
    :ROCKIUMZ    => :ROCK,
    :BUGINIUMZ   => :BUG,
    :GHOSTIUMZ   => :GHOST,
    :STEELIUMZ   => :STEEL,
    :FIRIUMZ     => :FIRE,
    :WATERIUMZ   => :WATER,
    :GRASSIUMZ   => :GRASS,
    :ELECTRIUMZ  => :ELECTRIC,
    :PSYCHIUMZ   => :PSYCHIC,
    :ICIUMZ      => :ICE,
    :DRAGONIUMZ  => :DRAGON,
    :DARKINIUMZ  => :DARK,
    :FAIRIUMZ    => :FAIRY
  }.freeze

  TYPE_ZMOVES = {
    :NORMAL   => :BREAKNECKBLITZ,
    :FIGHTING => :ALLOUTPUMMELING,
    :FLYING   => :SUPERSONICSKYSTRIKE,
    :POISON   => :ACIDDOWNPOUR,
    :GROUND   => :TECTONICRAGE,
    :ROCK     => :CONTINENTALCRUSH,
    :BUG      => :SAVAGESPINOUT,
    :GHOST    => :NEVERENDINGNIGHTMARE,
    :STEEL    => :CORKSCREWCRASH,
    :FIRE     => :INFERNOOVERDRIVE,
    :WATER    => :HYDROVORTEX,
    :GRASS    => :BLOOMDOOM,
    :ELECTRIC => :GIGAVOLTHAVOC,
    :PSYCHIC  => :SHATTEREDPSYCHE,
    :ICE      => :SUBZEROSLAMMER,
    :DRAGON   => :DEVASTATINGDRAKE,
    :DARK     => :BLACKHOLEECLIPSE,
    :FAIRY    => :TWINKLETACKLE
  }.freeze

  # Species-exclusive crystals: one species, one base move, one Z-move. A damaging one has its own power (its PBS
  # Power), as in Gen 7; Velmora has both species (Snorlax: Munchlax from the start; Mimikyu from 14 badges).
  EXCLUSIVE = {
    :EEVIUMZ   => { :species => :EEVEE,   :move => :LASTRESORT, :zmove => :EXTREMEEVOBOOST },
    :SNORLIUMZ => { :species => :SNORLAX, :move => :GIGAIMPACT, :zmove => :PULVERIZINGPANCAKE },
    :MIMIKIUMZ => { :species => :MIMIKYU, :move => :PLAYROUGH,  :zmove => :LETSSNUGGLEFOREVER }
  }.freeze

  # The animation each status Z-move shows (damaging Z-moves show their base move's).
  STATUS_ANIMS = { :EXTREMEEVOBOOST => :WORKUP }.freeze

  # Gen 7 Z-move power from the base move's power.
  POWER_TABLE = [[55, 100], [65, 120], [75, 140], [85, 160], [95, 175],
                 [100, 180], [110, 185], [125, 190], [130, 195]].freeze
  POWER_MAX = 200

  # Damage multiplier when a Z-move breaks through a protecting move.
  PROTECT_PIERCE = 0.25

  # AI: how much more it likes a move whose Z-move it could unleash this turn.
  AI_DAMAGING_MULT = 1.6
  AI_EVOBOOST_SCORE = 260   # Last Resort -> Extreme Evoboost while the user is fresh

  def self.all_crystals
    return CRYSTALS.keys + EXCLUSIVE.keys
  end

  # A Z-crystal: listed above, or any item with the ZCrystal flag in its PBS entry.
  def self.crystal?(item)
    return false if !item
    item = item.id if item.respond_to?(:id)
    item = item.to_sym
    return true if CRYSTALS.key?(item) || EXCLUSIVE.key?(item)
    return GameData::Item.exists?(item) && GameData::Item.get(item).has_flag?("ZCrystal")
  end

  def self.zmove_ids
    return TYPE_ZMOVES.values + EXCLUSIVE.values.map { |e| e[:zmove] }
  end

  def self.power_for(base_power)
    p = base_power.to_i
    POWER_TABLE.each { |limit, pw| return pw if p <= limit }
    return POWER_MAX
  end
end
