#===============================================================================
# The Ruin route's fights against a team built for each one (PRISM_PLANNED=1, with PRISM_RUIN=1; Claude, 2026-12-22)
#-------------------------------------------------------------------------------
# The prepared teams of winrates_r4.rb bring good answers and no plan, and on the Ruin route they lose nearly always.
# The question there is another one: does planning win? One team a fight, six Pokemon the road has by then
# (design/pokemon_by_badge.csv), at the cap, IVs 31 and EVs trained, each with a held item, chosen against the rules of
# Bosses 134. The pilot is still the AI, which plans nothing: read the numbers as "at least".
#===============================================================================
module WRPlanned
  PF, SF, BP, BS = [4, 252, 0, 252, 0, 0], [4, 0, 0, 252, 252, 0], [252, 252, 0, 0, 4, 0], [252, 0, 0, 0, 252, 4]
  STAT = [:HP, :ATTACK, :DEFENSE, :SPEED, :SPECIAL_ATTACK, :SPECIAL_DEFENSE]   # PBS order
  BLAZIKEN  = [:BLAZIKEN, %i[FLAREBLITZ CLOSECOMBAT PROTECT STONEEDGE], :SPEEDBOOST, :LIFEORB, :ADAMANT, PF]
  EXCADRILL = [:EXCADRILL, %i[EARTHQUAKE IRONHEAD ROCKSLIDE PROTECT], :MOLDBREAKER, :FOCUSSASH, :JOLLY, PF]
  HARIYAMA  = [:HARIYAMA, %i[FAKEOUT CLOSECOMBAT KNOCKOFF BULLETPUNCH], :THICKFAT, :ASSAULTVEST, :ADAMANT, BP]
  GENGAR    = [:GENGAR, %i[SHADOWBALL SLUDGEBOMB FOCUSBLAST DAZZLINGGLEAM], :CURSEDBODY, :EXPERTBELT, :TIMID, SF]
  LUCARIO   = [:LUCARIO, %i[CLOSECOMBAT METEORMASH EXTREMESPEED PROTECT], :JUSTIFIED, :LIFEORB, :JOLLY, PF]
  ARCANINE  = [:ARCANINE, %i[FLAREBLITZ EXTREMESPEED CLOSECOMBAT WILLOWISP], :INTIMIDATE, :SITRUSBERRY, :ADAMANT, BP]
  SYLVEON   = [:SYLVEON, %i[HYPERVOICE PSYSHOCK SHADOWBALL MYSTICALFIRE], :PIXILATE, :CHOICESPECS, :MODEST, BS]
  VOLCARONA = [:VOLCARONA, %i[HEATWAVE BUGBUZZ GIGADRAIN QUIVERDANCE], :FLAMEBODY, :HEAVYDUTYBOOTS, :TIMID, SF]
  CONKELDURR = [:CONKELDURR, %i[DRAINPUNCH MACHPUNCH ICEPUNCH ROCKSLIDE], :IRONFIST, :ASSAULTVEST, :ADAMANT, BP]
  METAGROSS = [:METAGROSS, %i[METEORMASH EARTHQUAKE ICEPUNCH BULLETPUNCH], :CLEARBODY, :METAGROSSITE, :JOLLY, PF]
  TOGEKISS  = [:TOGEKISS, %i[AIRSLASH DAZZLINGGLEAM AURASPHERE FLAMETHROWER], :SERENEGRACE, :CHOICESCARF, :MODEST, SF]
  GHOLDENGO = [:GHOLDENGO, %i[MAKEITRAIN SHADOWBALL NASTYPLOT RECOVER], :GOODASGOLD, :LEFTOVERS, :TIMID, SF]
  CHANDELURE = [:CHANDELURE, %i[HEATWAVE SHADOWBALL ENERGYBALL PROTECT], :FLASHFIRE, :CHOICESCARF, :MODEST, SF]
  MAMOSWINE = [:MAMOSWINE, %i[ICICLECRASH EARTHQUAKE ICESHARD ROCKSLIDE], :THICKFAT, :LIFEORB, :JOLLY, PF]
  SKELEDIRGE = [:SKELEDIRGE, %i[TORCHSONG SHADOWBALL SLACKOFF WILLOWISP], :UNAWARE, :HEAVYDUTYBOOTS, :MODEST, BS]
  TALONFLAME = [:TALONFLAME, %i[BRAVEBIRD FLAREBLITZ ROOST SWORDSDANCE], :GALEWINGS, :HEAVYDUTYBOOTS, :JOLLY, PF]
  SCIZOR    = [:SCIZOR, %i[BULLETPUNCH CLOSECOMBAT UTURN SWORDSDANCE], :TECHNICIAN, :LIFEORB, :ADAMANT, BP]
  WEAVILE   = [:WEAVILE, %i[TRIPLEAXEL KNOCKOFF ICESHARD LOWKICK], :PRESSURE, :CHOICEBAND, :JOLLY, PF]
  INCINEROAR = [:INCINEROAR, %i[FAKEOUT FLAREBLITZ DARKESTLARIAT PARTINGSHOT], :INTIMIDATE, :SITRUSBERRY, :ADAMANT, BP]
  SWAMPERT  = [:SWAMPERT, %i[LIQUIDATION EARTHQUAKE BRICKBREAK ROCKSLIDE], :TORRENT, :ASSAULTVEST, :ADAMANT, BP]
  LANTURN   = [:LANTURN, %i[THUNDERBOLT SCALD DAZZLINGGLEAM ICEBEAM], :VOLTABSORB, :LEFTOVERS, :MODEST, BS]
  MILOTIC   = [:MILOTIC, %i[SCALD ICEBEAM RECOVER DRAGONPULSE], :COMPETITIVE, :LEFTOVERS, :MODEST, BS]
  JELLICENT = [:JELLICENT, %i[WATERSPOUT SHADOWBALL RECOVER WILLOWISP], :WATERABSORB, :SITRUSBERRY, :MODEST, BS]
  MAGNEZONE = [:MAGNEZONE, %i[THUNDERBOLT FLASHCANNON VOLTSWITCH BODYPRESS], :STURDY, :CHOICESPECS, :MODEST, BS]
  POLIWRATH = [:POLIWRATH, %i[CLOSECOMBAT LIQUIDATION ICEPUNCH PROTECT], :WATERABSORB, :SITRUSBERRY, :ADAMANT, BP]
  AZUMARILL = [:AZUMARILL, %i[PLAYROUGH LIQUIDATION AQUAJET SUPERPOWER], :HUGEPOWER, :SITRUSBERRY, :ADAMANT, BP]
  EELEKTROSS = [:EELEKTROSS, %i[DISCHARGE FLAMETHROWER BRICKBREAK GIGADRAIN], :LEVITATE, :ASSAULTVEST, :MODEST, BS]
  LANTURN2  = [:LANTURN, %i[DISCHARGE SCALD DAZZLINGGLEAM ICEBEAM], :VOLTABSORB, :LEFTOVERS, :MODEST, BS]
  TEAMS = {
    "R13ILA"      => [MAGNEZONE, LANTURN, GHOLDENGO, SKELEDIRGE, EXCADRILL, METAGROSS],          # something for each lead she can pick
    "R14JUN"      => [GHOLDENGO, TALONFLAME, SKELEDIRGE, METAGROSS, BLAZIKEN, ARCANINE],        # no Spore or Encore on a Gholdengo; priority for the 1 HP
    "R15HOLROM"   => [HARIYAMA, BLAZIKEN, INCINEROAR, EXCADRILL, LUCARIO, ARCANINE],             # Fighting into the one who stands in front
    "R16ROMTES"   => [AZUMARILL, POLIWRATH, HARIYAMA, BLAZIKEN, MAGNEZONE, EXCADRILL],           # Fighting and a Fairy for the Dark, their sand, your Fighting; two moves a turn, never the same twice
    "R16REIMIL"   => [ARCANINE, BLAZIKEN, CHANDELURE, SCIZOR, METAGROSS, SYLVEON],              # Fire at the snow, nothing that boosts
    "BZOR"        => [SCIZOR, CONKELDURR, AZUMARILL, HARIYAMA, SYLVEON, LUCARIO],               # it is always Dark: Bug, Fighting and Fairy, and priority for the paper it's made of
    "R17ILA_R"    => [GHOLDENGO, METAGROSS, SCIZOR, SKELEDIRGE, EXCADRILL, MAMOSWINE],
    "R19HOLAST_R" => [EELEKTROSS, LANTURN2, SWAMPERT, MILOTIC, EXCADRILL, CONKELDURR],             # Discharge past a partner it can't hurt, a Brick Break for the wall
    "R19JUN_R"    => [GHOLDENGO, TALONFLAME, SKELEDIRGE, METAGROSS, VOLCARONA, SCIZOR],
    "R19HAR_R"    => [TOGEKISS, SYLVEON, WEAVILE, MAMOSWINE, SKELEDIRGE, METAGROSS],            # Ice for the Complete Zygarde, nothing that needs a boost
    "R20TESMIL"   => [BLAZIKEN, VOLCARONA, METAGROSS, CHANDELURE, ARCANINE, SCIZOR],
    "R20REIROM"   => [MAMOSWINE, SYLVEON, INCINEROAR, MILOTIC, CONKELDURR, METAGROSS],          # Ice for the Gliscor in front, a Hyper Voice for both
    "R20ORIN_R"   => [MAMOSWINE, EXCADRILL, WEAVILE, GHOLDENGO, CONKELDURR, TOGEKISS]           # nothing that lives by its Ability or a Mega
  }.freeze

  def self.party(key, cap)
    return TEAMS[key].map do |sp, moves, ab, item, nature, ev|
      pk = Pokemon.new(sp, cap)
      GameData::Stat.each_main { |s| pk.iv[s.id] = 31 }
      STAT.each_with_index { |s, i| pk.ev[s] = ev[i] }
      pk.ability = ab
      pk.item = item
      pk.nature = nature
      pk.forget_all_moves
      moves.each { |m| pk.learn_move(m) }
      pk.calc_stats
      pk.heal
      pk
    end
  end
end

if ENV["PRISM_PLANNED"] == "1"
  module WR
    class << self
      alias wrpl_party party unless method_defined?(:wrpl_party)
      def party(fight, starter_lines, seed)
        ps = wrpl_party(fight, starter_lines, seed)
        return ps if !WRPlanned::TEAMS[fight]
        return WRPlanned.party(fight, ps.map(&:level).max)
      end
    end
  end
end

# PRISM_SMART=1: the challenger thinks as the story bosses do (Bosses 010: the best move every turn, one turn ahead),
# which is nearer to a person who planned the fight.
if ENV["PRISM_SMART"] == "1" && defined?(Prismfall::BossAI)
  module Prismfall
    module BossAI
      class << self
        alias wrpl_active? active? unless method_defined?(:wrpl_active?)
        def active?(ai)
          return true if ai.user && ai.trainer && !ai.battle.opposes?(ai.user.index)
          return wrpl_active?(ai)
        end
      end
    end
  end
end
