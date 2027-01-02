#===============================================================================
# Prismfall - field help: the guilds' Pokémon do the HM work (Claude, 2026-12-22)
#
# Reuben, 2026-12-22: "we need to think about some sort of hm usage as well, something between a hybrid of the golden
# equipment, the 'support pokemon' concept from gen 6-7 pokemon games and tool/utility items from our games ... think
# about how characters in our universes would utilize pokemon to make their lives easier". design/FIELD_HELP.md.
#
# In Velmora each field skill is a trade with a guild, and the game already hands the skill over through it: the
# Briarwick cutters (HM01 Cut), the Brinecut miners (TM98 Rock Smash), Lumen's lamplighters (TM70 Flash), the Duneholt
# excavators (HM04 Strength), the Mirefen ferrymen (HM03 Surf), the Ironreach Conclave's couriers (HM02 Fly), the
# Rimeholt ice-climbers (TM100 Rock Climb), Skyreach's sky-river guides (HM05 Waterfall), the Cogsworth bathysphere
# works (HM06 Dive). Holding that guild's machine is holding its licence: with the badge the Accord asks for
# (Core 001 FIELD_MOVE_BADGES), the guild's working Pokémon comes when called and does the job. It never joins the
# party and needs no move slot (Rejuvenation's golden tools also ask for the HM and the badge; Alola's Ride Pokémon
# also come from outside the party). A party Pokémon that knows the move is still used first, as before.
#
# Hooks: every field-move routine asks $player.get_pokemon_with_move (cut trees, rocks, boulders, water, waterfalls,
# dive spots, cliffs, headbutt trees, Fly from the Town Map), so answering it with the guild's partner is the whole
# trick. On top:
#   - "Field help" option: Ask (the game's usual "Would you like to...?") or At once (a licensed job just happens)
#   - Flash lights a dark map by itself on arrival when Flash is licensed or a party Pokémon knows it
#   - services for Gemini's events before a licence: pf_field_hire_ride (a paid ferry, a courier's flight to a set
#     place), pf_field_hire_flight (a paid flight to any place you have been)
# The partners' species and guild names are placeholders for Gemini to cast and name (PARTNERS below).
#===============================================================================
module Prismfall
  module FieldHelp
    # move => the licence items, the guild, the working Pokémon (species, level) and what it is called in "{1} used Cut!"
    PARTNERS = {
      :CUT       => { :licence => [:HM01],  :guild => "Briarwick Cutters",     :species => :SCYTHER,    :level => 30, :calls => "The Cutters' Scyther" },
      :ROCKSMASH => { :licence => [:TM98],  :guild => "Brinecut Miners",       :species => :EXCADRILL,  :level => 30, :calls => "The Miners' Excadrill" },
      :FLASH     => { :licence => [:TM70],  :guild => "Lumen Lamplighters",    :species => :LAMPENT,    :level => 35, :calls => "The Lamplighters' Lampent" },
      :STRENGTH  => { :licence => [:HM04],  :guild => "Duneholt Excavators",   :species => :CONKELDURR, :level => 45, :calls => "The Excavators' Conkeldurr" },
      :SURF      => { :licence => [:HM03],  :guild => "Mirefen Ferrymen",      :species => :LAPRAS,     :level => 45, :calls => "The Ferrymen's Lapras" },
      :FLY       => { :licence => [:HM02],  :guild => "Ironreach Couriers",    :species => :CORVIKNIGHT, :level => 50, :calls => "The Couriers' Corviknight" },
      :ROCKCLIMB => { :licence => [:TM100], :guild => "Rimeholt Ice-Climbers", :species => :MUDSDALE,   :level => 55, :calls => "The Ice-Climbers' Mudsdale" },
      :WATERFALL => { :licence => [:HM05],  :guild => "Skyreach River Guides", :species => :GYARADOS,   :level => 60, :calls => "The River Guides' Gyarados" },
      :DIVE      => { :licence => [:HM06],  :guild => "Cogsworth Bathysphere", :species => :DHELMISE,   :level => 75, :calls => "The Bathysphere's Dhelmise" }
    }.freeze

    class << self
      attr_accessor :at_once_now   # set while a licensed job's own "Would you like to...?" is being asked

      def badge_for(move)
        return (Prismfall::FIELD_MOVE_BADGES[move] rescue nil) || -1
      end

      def badge_ok?(move)
        b = badge_for(move)
        return true if b < 0
        return (Settings::FIELD_MOVES_COUNT_BADGES) ? $player.badge_count >= b : $player.badges[b - 1]
      end

      def licence?(move)
        pt = PARTNERS[move]
        return false if !pt || !$bag
        return pt[:licence].any? { |it| GameData::Item.exists?(it) && $bag.has?(it) }
      end

      # the guild's partner can be called for this move
      def can_call?(move)
        return licence?(move) && badge_ok?(move)
      end

      # the guild's working Pokémon, made fresh for each job (never in the party, never saved)
      def partner(move)
        pt = PARTNERS[move]
        return nil if !pt || !GameData::Species.exists?(pt[:species])
        pk = Pokemon.new(pt[:species], pt[:level], $player)
        pk.name = _INTL(pt[:calls])
        pk.learn_move(move) if !pk.hasMove?(move)
        pk.instance_variable_set(:@pf_field_partner, move)
        return pk
      end

      def partner?(pkmn)
        return pkmn && pkmn.instance_variable_get(:@pf_field_partner)
      end

      def at_once?
        return $PokemonSystem && $PokemonSystem.respond_to?(:pf_field_help) && $PokemonSystem.pf_field_help == 1
      end

      # every move that can be done right now by someone (the party first, then a guild)
      def available
        return PARTNERS.keys.select { |m| $player.get_pokemon_with_move(m) && badge_ok?(m) }
      end
    end
  end
end

#--- the hook: a field move asks who can do it ----------------------------------------------------------------------
class Player < Trainer
  alias pf_fh_get_pokemon_with_move get_pokemon_with_move unless method_defined?(:pf_fh_get_pokemon_with_move)
  def get_pokemon_with_move(move)
    pk = pf_fh_get_pokemon_with_move(move)
    return pk if pk
    return Prismfall::FieldHelp.partner(move) if Prismfall::FieldHelp.can_call?(move)
    return nil
  end
end

#--- "Field help: Ask / At once" ------------------------------------------------------------------------------------
class PokemonSystem
  attr_writer :pf_field_help
  def pf_field_help; return @pf_field_help || 0; end
end

MenuHandlers.add(:options_menu, :pf_field_help, {
  "name"        => _INTL("Field help"),
  "order"       => 85,
  "type"        => EnumOption,
  "parameters"  => [_INTL("Ask"), _INTL("At once")],
  "description" => _INTL("Ask before the party or a guild's Pokémon cuts, smashes, pushes, surfs or climbs, or do it at once."),
  "get_proc"    => proc { next $PokemonSystem.pf_field_help },
  "set_proc"    => proc { |value, _scene| $PokemonSystem.pf_field_help = value }
})

# the field moves' own "Would you like to...?" is answered yes when the option says At once
[:pbCut, :pbRockSmash, :pbStrength, :pbSurf, :pbWaterfall, :pbDive, :pbSurfacing, :pbRockClimb, :pbHeadbutt].each do |fn|
  next if !Object.private_method_defined?(fn) && !Object.method_defined?(fn)
  orig = :"pf_fh_#{fn}"
  next if Object.private_method_defined?(orig) || Object.method_defined?(orig)
  Object.send(:alias_method, orig, fn)
  Object.send(:define_method, fn) do |*args, &blk|
    Prismfall::FieldHelp.at_once_now = Prismfall::FieldHelp.at_once?
    begin
      next send(orig, *args, &blk)
    ensure
      Prismfall::FieldHelp.at_once_now = false
    end
  end
  Object.send(:private, fn)
end

alias pf_fh_pbConfirmMessage pbConfirmMessage unless defined?(pf_fh_pbConfirmMessage)
def pbConfirmMessage(message, &block)
  return true if Prismfall::FieldHelp.at_once_now
  return pf_fh_pbConfirmMessage(message, &block)
end

#--- Flash by itself in the dark --------------------------------------------------------------------------------------
EventHandlers.add(:on_map_or_spriteset_change, :pf_field_help_flash, proc { |_scene, _map_changed|
  next if !$game_map&.metadata&.dark_map || $PokemonGlobal.flashUsed
  next if !Prismfall::FieldHelp.badge_ok?(:FLASH) || !$player.get_pokemon_with_move(:FLASH)
  darkness = $game_temp.darkness_sprite
  next if !darkness || darkness.disposed?
  $PokemonGlobal.flashUsed = true
  darkness.radius = darkness.radiusMax
})

#--- services before a licence (for the guilds' events) -------------------------------------------------------------
# A paid ride to a set place: a ferry across the mere, a courier's flight to the next town. True if taken.
#   pf_field_hire_ride(:SURF, 500, 160, 30, 40)    (move, price, map, x, y[, direction])
def pf_field_hire_ride(move, price, map, x, y, dir = 2)
  pt = Prismfall::FieldHelp::PARTNERS[move]
  return false if !pt
  if $player.money < price
    pbMessage(_INTL("It costs ${1}. You don't have enough money.", price.to_s_formatted))
    return false
  end
  return false if !pbConfirmMessage(_INTL("Hire the {1}? It costs ${2}.", pt[:guild], price.to_s_formatted))
  $player.money -= price
  pk = Prismfall::FieldHelp.partner(move)
  pbHiddenMoveAnimation(pk) if pk
  pbFadeOutIn do
    $game_temp.player_new_map_id    = map
    $game_temp.player_new_x         = x
    $game_temp.player_new_y         = y
    $game_temp.player_new_direction = dir
    pbDismountBike
    $scene.transfer_player
    $game_map.autoplay
    $game_map.refresh
  end
  return true
end

# A paid flight to any place the player has flown to or rested at (the Town Map's fly points), before the courier
# licence: a courier at a roost. True if flown.
def pf_field_hire_flight(price)
  if $player.money < price
    pbMessage(_INTL("A flight costs ${1}. You don't have enough money.", price.to_s_formatted))
    return false
  end
  ret = nil
  pbFadeOutIn do
    scene = PokemonRegionMap_Scene.new(-1, false)
    screen = PokemonRegionMapScreen.new(scene)
    ret = screen.pbStartFlyScreen
  end
  return false if !ret
  return false if !pbConfirmMessage(_INTL("Fly there for ${1}?", price.to_s_formatted))
  $player.money -= price
  $game_temp.fly_destination = ret
  pbFlyToNewLocation(Prismfall::FieldHelp.partner(:FLY) || $player.party.first, :FLY)
  return true
end

#-------------------------------------------------------------------------------
# With Field help set to At once, walking into surfable water starts surfing (design/QOL_RESEARCH.md): the bump is
# noted, and the next frame on the map calls pbSurf, which asks nothing at once and does nothing if no one (party or
# licensed guild) can surf there yet.
#-------------------------------------------------------------------------------
module Prismfall
  module FieldHelp
    class << self
      attr_accessor :bump_surf_pending

      # Is there room on the water in front of you? Essentials only asks whether you can leave the square you're on. With
      # a Pokémon, a boat or a post on the water there, it sets you surfing and then the hop on to the water fails, so
      # you sit on the Pokémon on dry land. This asks what the hop will ask.
      def water_open?(player = $game_player)
        dx = (player.direction == 6) ? 1 : (player.direction == 4) ? -1 : 0
        dy = (player.direction == 2) ? 1 : (player.direction == 8) ? -1 : 0
        was = $PokemonGlobal.surfing
        $PokemonGlobal.surfing = true
        return player.passable?(player.x + dx, player.y + dy, 0)
      ensure
        $PokemonGlobal.surfing = was
      end

      def bump_surf_check(player)
        return if !at_once? || player.move_route_forcing || $PokemonGlobal.surfing || $PokemonGlobal.diving
        return if $game_temp.in_menu || $game_temp.message_window_showing
        return if $game_map.metadata&.always_bicycle
        return if !player.pbFacingTerrainTag.can_surf_freely
        return if !$game_map.passable?(player.x, player.y, player.direction, player)
        return if !water_open?(player)
        self.bump_surf_pending = true
      end

      def bump_surf_run
        return if !bump_surf_pending
        self.bump_surf_pending = false
        return if !$scene.is_a?(Scene_Map) || $game_player.moving? || pbMapInterpreterRunning?
        return if !$game_player.pbFacingTerrainTag.can_surf_freely
        pbSurf
      end
    end
  end
end

class Game_Player
  alias pf_fh_bump_into_object bump_into_object unless method_defined?(:pf_fh_bump_into_object)
  def bump_into_object
    pf_fh_bump_into_object
    Prismfall::FieldHelp.bump_surf_check(self) rescue nil
  end
end

EventHandlers.add(:on_frame_update, :pf_bump_surf, proc { Prismfall::FieldHelp.bump_surf_run })

# The same look ahead when you press the button at the water's edge (this takes the place of Essentials' own)
EventHandlers.add(:on_player_interact, :start_surfing,
  proc {
    next if $PokemonGlobal.surfing
    next if $game_map.metadata&.always_bicycle
    next if !$game_player.pbFacingTerrainTag.can_surf_freely
    next if !$game_map.passable?($game_player.x, $game_player.y, $game_player.direction, $game_player)
    next if !Prismfall::FieldHelp.water_open?
    pbSurf
  }
)

#-------------------------------------------------------------------------------
# Wild Pokémon keep clear of a guild's working Pokémon: while one carries you over water (nobody in the party knows
# Surf), half as many attack (Sun and Moon does the same for its Ride Pokémon; design/QOL_RESEARCH.md).
#-------------------------------------------------------------------------------
module Prismfall
  module FieldHelp
    def self.guild_ride?
      return false if !$PokemonGlobal || !($PokemonGlobal.surfing || $PokemonGlobal.diving)
      return $player.pf_fh_get_pokemon_with_move($PokemonGlobal.diving ? :DIVE : :SURF).nil?
    end
  end
end

class PokemonEncounters
  alias pf_fh_encounter_triggered? encounter_triggered? unless method_defined?(:pf_fh_encounter_triggered?)
  def encounter_triggered?(enc_type, *args)
    return pf_fh_encounter_triggered?(enc_type, *args) if $PokemonMap.lower_encounter_rate || !Prismfall::FieldHelp.guild_ride?
    begin
      $PokemonMap.lower_encounter_rate = true      # the White Flute's own rule, for this step
      return pf_fh_encounter_triggered?(enc_type, *args)
    ensure
      $PokemonMap.lower_encounter_rate = false
    end
  end
end
