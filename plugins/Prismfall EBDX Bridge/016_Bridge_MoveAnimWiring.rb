#===============================================================================
# Prismfall EBDX Bridge - 016 Move animation wiring
#-------------------------------------------------------------------------------
# No art here: this file only decides WHICH existing Elite Battle DX animation a move plays.
#
# EBDX picks a move's animation in three steps (Animation Core Legacy.rb, Battle::Scene#pbAnimation): the move's own
# animation; else a generic one for its type and category (PBS/EBDX/animationmap.txt); else Tackle. 650 of the 854
# moves have their own. The other 204 fell through, and 2026-12-10's audit (tools/audit_move_anims.py) found:
#   * 27 moves played TACKLE. animationmap.txt has no [FAIRY] section and no statusMove for NORMAL, so every Fairy
#     move without its own animation (Spirit Break, Strange Steam, Light of Ruin, Geomancy...) and every such Normal
#     status move (Pain Split, Shed Tail, Tidy Up, Court Change...) had the user tackle the target.
#   * 30 status moves played their type's generic status animation, which is another move's: King's Shield played
#     Autotomize, Obstruct played Nasty Plot, Baneful Bunker threw Toxic at the foe, Burning Bulwark threw
#     Will-O-Wisp, Teleport and Instruct meditated, Octolock bulked up.
#   * damaging moves on a generic animation that an existing one fits far better (Behemoth Blade head-butted,
#     Bitter Blade was a Flare Blitz, Make It Rain a Magnet Bomb, Vise Grip a Tackle: its animation is filed under
#     the old spelling VICEGRIP).
# MOVE_ANIM_WIRING gives each of those the animation of the nearest existing move (EliteBattle.copyMoveAnimation, the
# engine's own alias mechanism). A move that has its own animation is never touched. TYPE_ANIM_DEFAULTS fills the
# holes in the type table for moves added later.
#
# Left on their type's generic animation on purpose (it already suits them): see docs/MOVE_ANIMATIONS.md, which
# tools/audit_move_anims.py regenerates and which lists what every move plays.
# Grassy Terrain has an animation of its own in the base, registered under the wrong name; ~Prismfall Base Fixes
# 008 gives it its name back, and the Ingrain entry below only applies on a base where that file is missing.
#===============================================================================
module PrismfallEBDX
  # source animation => the moves that borrow it
  MOVE_ANIM_WIRING = {
    # ----- protection
    :PROTECT         => %i[OBSTRUCT KINGSSHIELD BURNINGBULWARK],
    :SPIKYSHIELD     => %i[BANEFULBUNKER],
    :WIDEGUARD       => %i[MATBLOCK CRAFTYSHIELD],
    # ----- the user's own stats, HP and form
    :COSMICPOWER     => %i[GEOMANCY EXTREMEEVOBOOST],
    :CALMMIND        => %i[AMNESIA TAKEHEART],
    :DRAGONDANCE     => %i[CLANGOROUSSOUL],
    :BELLYDRUM       => %i[FILLETAWAY],
    :WORKUP          => %i[TIDYUP],
    :STOCKPILE       => %i[STUFFCHEEKS],
    :POWERTRICK      => %i[POWERSHIFT],
    :SUBSTITUTE      => %i[SHEDTAIL],
    :BATONPASS       => %i[TELEPORT],
    :LUCKYCHANT      => %i[CELEBRATE HAPPYHOUR],
    # ----- healing and the user's side
    :SYNTHESIS       => %i[JUNGLEHEALING],
    :MOONLIGHT       => %i[LUNARBLESSING],
    :AQUARING        => %i[LIFEDEW],
    :HEALBELL        => %i[REVIVALBLESSING],
    :HEALPULSE       => %i[PURIFY],
    :AROMATHERAPY    => %i[AROMATICMIST TEATIME],
    :HELPINGHAND     => %i[HOLDHANDS],
    :COACHING        => %i[DRAGONCHEER],
    :FLORALHEALING   => %i[DECORATE],
    # ----- the field
    :SNOWSCAPE       => %i[CHILLYRECEPTION],
    :WONDERROOM      => %i[COURTCHANGE],
    :IMPRISON        => %i[FAIRYLOCK],
    :INGRAIN         => %i[GRASSYTERRAIN],
    # ----- status moves aimed at another Pokemon
    :POWERSPLIT      => %i[PAINSPLIT],
    :POWERSWAP       => %i[SPEEDSWAP],
    :CONVERSION2     => %i[REFLECTTYPE],
    :ENTRAINMENT     => %i[SIMPLEBEAM],
    :SKETCH          => %i[DOODLE],
    :MIMIC           => %i[ROLEPLAY],
    :ENCORE          => %i[INSTRUCT],
    :TORMENT         => %i[TOPSYTURVY],
    :SWAGGER         => %i[SPICYEXTRACT],
    :EERIEIMPULSE    => %i[ELECTRIFY],
    :CONSTRICT       => %i[OCTOLOCK],
    :HEX             => %i[NIGHTMARE],
    :CONFUSERAY      => %i[TRICKORTREAT],
    :WORRYSEED       => %i[FORESTSCURSE],
    :POWDER          => %i[MAGICPOWDER],
    :STRINGSHOT      => %i[TOXICTHREAD],
    :POISONGAS       => %i[VENOMDRENCH],
    :OCTAZOOKA       => %i[TARSHOT],
    # ----- Fairy (the type had no generic animation at all)
    :PLAYROUGH       => %i[SPIRITBREAK MAGICALTORQUE TWINKLETACKLE LETSSNUGGLEFOREVER],
    :FLEURCANNON     => %i[LIGHTOFRUIN],
    :FAIRYWIND       => %i[STRANGESTEAM],
    # ----- Normal
    :VICEGRIP        => %i[VISEGRIP],
    :DOUBLEEDGE      => %i[HEADCHARGE],
    :TAKEDOWN        => %i[RAGINGBULL],
    :SLASH           => %i[MULTIATTACK],
    :FALSESWIPE      => %i[HOLDBACK],
    :GIGAIMPACT      => %i[BREAKNECKBLITZ],
    :BODYSLAM        => %i[PULVERIZINGPANCAKE],
    :ROUND           => %i[RELICSONG],
    :MOONBLAST       => %i[BLOODMOON],
    :JUDGMENT        => %i[TERASTARSTORM],
    # ----- Fire
    :FIRELASH        => %i[BITTERBLADE],
    :FLAMECHARGE     => %i[BLAZINGTORQUE],
    :FLAMEBURST      => %i[PYROBALL],
    :SACREDFIRE      => %i[BLUEFLARE],
    :FIREBLAST       => %i[FUSIONFLARE INFERNOOVERDRIVE],
    :OVERHEAT        => %i[MINDBLOWN ARMORCANNON],
    :LAVAPLUME       => %i[SEARINGSHOT],
    :HEATWAVE        => %i[BURNINGJEALOUSY],
    :FIERYDANCE      => %i[TORCHSONG REVELATIONDANCE],
    # ----- Water
    :HYDROPUMP       => %i[HYDROCANNON],
    :SCALD           => %i[STEAMERUPTION HYDROSTEAM],
    :RAZORSHELL      => %i[AQUACUTTER],
    :LIQUIDATION     => %i[AQUASTEP],
    :AQUAJET         => %i[SURGINGSTRIKES TRIPLEDIVE],
    :WATERGUN        => %i[WATERSHURIKEN],
    :BUBBLEBEAM      => %i[SPARKLINGARIA],
    :WHIRLPOOL       => %i[HYDROVORTEX],
    # ----- Grass
    :ENERGYBALL      => %i[SEEDFLARE CHLOROBLAST],
    :ACIDSPRAY       => %i[APPLEACID],
    :GIGADRAIN       => %i[MATCHAGOTCHA],
    :SEEDBOMB        => %i[GRAVAPPLE],
    :TRAILBLAZE      => %i[GRASSYGLIDE],
    :RAZORLEAF       => %i[LEAFAGE],
    :PETALBLIZZARD   => %i[FLOWERTRICK],   # a thrown bouquet: petals at range (Petal Dance has the user charge in)
    :WOODHAMMER      => %i[IVYCUDGEL],
    :FRENZYPLANT     => %i[BLOOMDOOM],
    # ----- Electric
    :THUNDERBOLT     => %i[THUNDER],
    :THUNDERSHOCK    => %i[THUNDERCLAP],
    :THUNDERPUNCH    => %i[PLASMAFISTS],
    :BOLTSTRIKE      => %i[FUSIONBOLT],
    :WILDCHARGE      => %i[DOUBLESHOCK ELECTRODRIFT],
    :ELECTROWEB      => %i[THUNDERCAGE],
    :ZAPCANNON       => %i[GIGAVOLTHAVOC],
    # ----- Ice
    :ICYWIND         => %i[GLACIATE],
    :ICEPUNCH        => %i[ICEHAMMER],
    :TRIPLEKICK      => %i[TRIPLEAXEL],
    :BLIZZARD        => %i[SUBZEROSLAMMER],
    # ----- Fighting
    :BODYPRESS       => %i[FLYINGPRESS],
    :SPIRITSHACKLE   => %i[TRIPLEARROWS],
    :MACHPUNCH       => %i[UPPERHAND],
    # ----- Poison
    :CROSSPOISON     => %i[DIRECLAW],
    :SLUDGEWAVE      => %i[ACIDDOWNPOUR],
    # ----- Ground, Rock
    :PRECIPICEBLADES => %i[TECTONICRAGE],
    :STONEEDGE       => %i[STONEAXE MIGHTYCLEAVE],
    :POWERGEM        => %i[METEORBEAM],
    :ROLLOUT         => %i[ACCELEROCK],
    :ROCKWRECKER     => %i[CONTINENTALCRUSH],
    # ----- Flying
    :AEROBLAST       => %i[OBLIVIONWING],
    :DRILLPECK       => %i[BEAKBLAST],
    :BRAVEBIRD       => %i[SUPERSONICSKYSTRIKE],
    # ----- Psychic
    :SIGNALBEAM      => %i[PRISMATICLASER],
    :LUSTERPURGE     => %i[PHOTONGEYSER],
    :PSYBEAM         => %i[FREEZINGGLARE TWINBEAM],
    :PSYCHICNOISE    => %i[EERIESPELL],
    :PSYCHOCUT       => %i[ESPERWING],
    :ZENHEADBUTT     => %i[PSYSHIELDBASH],
    :PSYSTRIKE       => %i[SHATTEREDPSYCHE],
    # ----- Ghost, Dark
    :INFERNALPARADE  => %i[ASTRALBARRAGE],
    :NIGHTSHADE      => %i[MOONGEISTBEAM],
    :OMINOUSWIND     => %i[BITTERMALICE],
    :SHADOWSNEAK     => %i[SPECTRALTHIEF],
    :BONECLUB        => %i[SHADOWBONE],
    :BRUTALSWING     => %i[DARKESTLARIAT],
    :ASSURANCE       => %i[PAYBACK COMEUPPANCE],
    :DARKVOID        => %i[BLACKHOLEECLIPSE],
    # ----- Dragon
    :DRAGONPULSE     => %i[ETERNABEAM DRAGONENERGY COREENFORCER DYNAMAXCANNON FICKLEBEAM NIHILLIGHT],
    :DRAGONTAIL      => %i[BREAKINGSWIPE],
    :DRAGONRUSH      => %i[GLAIVERUSH DEVASTATINGDRAKE],
    :HYPERVOICE      => %i[CLANGINGSCALES],
    # ----- Steel
    :SACREDSWORD     => %i[BEHEMOTHBLADE],
    :METEORMASH      => %i[SUNSTEELSTRIKE],
    :STEAMROLLER     => %i[STEELROLLER],
    :GYROBALL        => %i[SPINOUT],
    :HAMMERARM       => %i[GIGATONHAMMER],
    :DOUBLEHIT       => %i[DOUBLEIRONBASH],
    :MIRRORCOAT      => %i[METALBURST],
    :HYPERDRILL      => %i[CORKSCREWCRASH],
    :PAYDAY          => %i[MAKEITRAIN],
    # ----- the three Z-moves that were on their type's generic (Bug Bite, Shadow Claw, and Close Combat by luck).
    # A Z-move plays the animation filed under its OWN name since 2026-12-10 (Z-Power 002), after the surge of
    # 017_Bridge_ZPowerSurge.rb; before that it replayed the move it was made from. Every Z-move has a row in this
    # table, each on the biggest animation of its type that the engine ships.
    :MEGAHORN        => %i[SAVAGESPINOUT],
    :SHADOWFORCE     => %i[NEVERENDINGNIGHTMARE],
    :CLOSECOMBAT     => %i[ALLOUTPUMMELING]
  }.freeze

  # Holes in animationmap.txt: what a move of this type plays when it has no animation and no wiring.
  TYPE_ANIM_DEFAULTS = {
    :FAIRY  => { :physical => :PLAYROUGH, :special => :MOONBLAST, :status => :SWEETKISS, :allOpp => :DAZZLINGGLEAM },
    :NORMAL => { :status => :FOCUSENERGY }
  }.freeze

  @move_anims_wired = false
  @move_anim_report = nil

  module_function

  # Applies both tables once. Returns [aliases made, [[move, source, why it was skipped], ...]].
  def wire_move_animations(force = false)
    return @move_anim_report if @move_anims_wired && !force
    return nil if !defined?(EliteBattle) || !EliteBattle.class_variable_defined?(:@@moveAnimations)
    anims = EliteBattle.class_variable_get(:@@moveAnimations)
    return nil if anims.count { |_id, a| a.is_a?(Proc) } < 100     # EBDX has not defined its animations yet
    made = 0
    skipped = []
    MOVE_ANIM_WIRING.each do |source, moves|
      if !anims[source].is_a?(Proc)
        moves.each { |m| skipped << [m, source, "no animation named #{source}"] }
        next
      end
      moves.each do |m|
        if anims[m].is_a?(Proc)
          skipped << [m, source, "has its own animation"]
          next
        end
        anims[m] = source
        made += 1
      end
    end
    tables = { :physical => :@@physical, :special => :@@special, :status => :@@status, :multihit => :@@multihit,
               :allOpp => :@@allOpp, :nonUsr => :@@nonUsr }
    TYPE_ANIM_DEFAULTS.each do |type, kinds|
      kinds.each do |kind, source|
        next if !anims[source].is_a?(Proc) || !EliteBattle.class_variable_defined?(tables[kind])
        table = EliteBattle.class_variable_get(tables[kind])
        table[type] ||= source
      end
    end
    skipped.each { |m, s, why| echoln "Prismfall move animations: #{m} -> #{s} skipped (#{why})" }
    @move_anims_wired = true
    @move_anim_report = [made, skipped]
    return @move_anim_report
  end

  # What a move plays, for tools and logs: [:own / :alias / :generic / :tackle, animation id].
  def move_animation_for(move_id)
    wire_move_animations
    anims = EliteBattle.class_variable_get(:@@moveAnimations)
    return [:own, move_id] if anims[move_id].is_a?(Proc)
    return [:alias, anims[move_id]] if anims[move_id].is_a?(Symbol)
    data = GameData::Move.try_get(move_id)
    return [:tackle, :TACKLE] if !data
    kind = [:@@physical, :@@special, :@@status][data.category]
    id = nil
    id = EliteBattle.class_variable_get(:@@allOpp)[data.type] if [:AllFoes, :FoeSide].include?(data.target)
    id ||= EliteBattle.class_variable_get(:@@nonUsr)[data.type] if data.target == :AllNearFoes
    id ||= EliteBattle.class_variable_get(kind)[data.type]
    return id ? [:generic, id] : [:tackle, :TACKLE]
  end
end

# The tables are applied when this file loads (EBDX's animations are defined by then: the bridge requires EBDX) and
# checked again the first time a battle asks for an animation, in case another plugin defined animations later.
PrismfallEBDX.wire_move_animations

if defined?(EliteBattle)
  module EliteBattle
    class << self
      alias pf_wiring_mapMoveGlobal mapMoveGlobal unless method_defined?(:pf_wiring_mapMoveGlobal)
      def mapMoveGlobal(*args)
        PrismfallEBDX.wire_move_animations
        return pf_wiring_mapMoveGlobal(*args)
      end

      alias pf_wiring_playMoveAnimation playMoveAnimation unless method_defined?(:pf_wiring_playMoveAnimation)
      def playMoveAnimation(*args)
        PrismfallEBDX.wire_move_animations
        return pf_wiring_playMoveAnimation(*args)
      end
    end
  end
end

#===============================================================================
# Sounds the animation code asks for by a name the base project does not ship
# (wrong folder, an underscore for a space, or a file that was never included). The engine skips a missing sound without a word, so those moments
# played silent: Blizzard's wind, Heavy Slam's landing, Explosion's blast...
# Each name is pointed at the sound the project does ship. A file that exists
# under the asked name always wins, so dropping the real sound into Audio/SE
# replaces the stand-in with no change here.
#===============================================================================
module PrismfallEBDX
  ANIM_SE_STANDINS = {
    "Anim/Flash"       => "Anim/Flash2",          # Charge Beam, Electro Ball, Zap Cannon
    "Anim/Flash3"      => "Anim/Flash2",          # Charge
    "Anim/Grass2"      => "EBDX/Anim/grass2",     # Trop Kick, Force Palm, Vacuum Wave
    "Anim/grass2"      => "EBDX/Anim/grass2",
    "Anim/eb_grass2"   => "EBDX/Anim/grass2",
    "Anim/Heal4"       => "Anim/Recovery",        # Energy Ball, Mist Ball, Pollen Puff, Electro Ball, Zap Cannon
    "Heal4"            => "Anim/Recovery",
    "Anim/Ice7"        => "Anim/Ice8",            # Blizzard, Icy Wind
    "Anim/electric1"   => "EBDX/Anim/electric1",  # Electroweb
    "Anim/psychic1"    => "EBDX/Anim/psychic1",   # Expanding Force
    "Anim/psychic3"    => "EBDX/Anim/psychic3",   # Explosion, Giga Impact, Last Resort, Misty Explosion
    "Drop_Heavy"       => "Anim/Slam",            # Heavy Slam, Vine Whip
    "EBDX/Anim/water3" => "Anim/Water3",          # Wave Crash
    "Explosion1"       => "Anim/Explosion1",      # Misty Explosion
    "clap"             => "Anim/Applause"         # Helping Hand, Hold Hands
  }.freeze

  module_function

  # The name to play for an asked sound name (the same name unless it is missing and has a stand-in).
  def anim_se_name(name)
    return name if !name.is_a?(String)
    @anim_se_cache ||= {}
    return @anim_se_cache[name] if @anim_se_cache.key?(name)
    to = ANIM_SE_STANDINS[name]
    to = nil if to && (pbResolveAudioSE(name) rescue nil)          # the asked file exists: play it
    to = nil if to && !(pbResolveAudioSE(to) rescue nil)           # the stand-in is missing too: nothing to gain
    return @anim_se_cache[name] = (to || name)
  end
end

if defined?(pbSEPlay) && !defined?(pf_standin_pbSEPlay)
  alias pf_standin_pbSEPlay pbSEPlay
  def pbSEPlay(param, volume = nil, pitch = nil)
    param = PrismfallEBDX.anim_se_name(param) if param.is_a?(String)
    return pf_standin_pbSEPlay(param, volume, pitch)
  end
end
