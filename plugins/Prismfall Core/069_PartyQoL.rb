#===============================================================================
# Prismfall - the party menu does more (Claude, 2026-12-22; design/QOL_RESEARCH.md)
#
# Three things other games let you do from the party, without walking to an NPC:
#   Remember moves   the Move Reminder's list, free (Scarlet and Violet: from the summary, no Heart Scale). Only what
#                    the Pokémon could know by its level and its first moves, as the Reminder's own screen gives it
#   Nickname         rename one of your own Pokémon (not one traded in or received with an owner of its own)
#   Strengths        its IVs and EVs, plainly (Rejuvenation's IV/EV checker)
# And quick save (Rejuvenation): Q on the map saves at once, wherever the pause menu's Save would be offered. A new
# game over an old save goes through the usual save screen and its warning. Options > "Quick save (Q)" turns it off.
#===============================================================================
module Prismfall
  module PartyQoL
    STATS = [[:HP, "HP"], [:ATTACK, "Attack"], [:DEFENSE, "Defense"], [:SPECIAL_ATTACK, "Sp. Atk"],
             [:SPECIAL_DEFENSE, "Sp. Def"], [:SPEED, "Speed"]].freeze

    def self.relearnable(pkmn)
      return [] if !pkmn || pkmn.egg? || pkmn.shadowPokemon?
      return MoveRelearnerScreen.new(nil).pbGetRelearnableMoves(pkmn)
    end

    def self.own?(pkmn)
      return pkmn && !pkmn.egg? && pkmn.owner && pkmn.owner.id == $player.id
    end

    def self.iv_word(v)
      return _INTL("Best") if v >= 31
      return _INTL("Fantastic") if v >= 30
      return _INTL("Very good") if v >= 26
      return _INTL("Pretty good") if v >= 16
      return _INTL("Decent") if v >= 1
      return _INTL("No good")
    end

    def self.strengths_text(pkmn)
      ivs = STATS.map { |id, nm| _INTL("{1} {2} ({3})", nm, pkmn.iv[id], iv_word(pkmn.iv[id])) }
      evs = STATS.map { |id, nm| _INTL("{1} {2}", nm, pkmn.ev[id]) }
      total = STATS.sum { |id, _nm| pkmn.ev[id] }
      return [_INTL("{1}'s IVs: {2}.", pkmn.name, ivs.first(3).join(", ")), _INTL("{1}.", ivs.last(3).join(", ")),
              _INTL("EVs: {1}. Total {2} of {3}.", evs.join(", "), total, Pokemon::EV_LIMIT)]
    end
  end
end

MenuHandlers.add(:party_menu, :pf_remember_moves, {
  "name"      => _INTL("Remember moves"),
  "order"     => 12,
  "condition" => proc { |screen, party, party_idx| next !Prismfall::PartyQoL.relearnable(party[party_idx]).empty? },
  "effect"    => proc { |screen, party, party_idx|
    pbRelearnMoveScreen(party[party_idx])
    screen.scene.pbRefresh
  }
})

MenuHandlers.add(:party_menu, :pf_nickname, {
  "name"      => _INTL("Nickname"),
  "order"     => 13,
  "condition" => proc { |screen, party, party_idx| next Prismfall::PartyQoL.own?(party[party_idx]) },
  "effect"    => proc { |screen, party, party_idx|
    pkmn = party[party_idx]
    name = pbEnterPokemonName(_INTL("{1}'s nickname?", pkmn.speciesName), 0, Pokemon::MAX_NAME_SIZE, "", pkmn)
    pkmn.name = name
    screen.scene.pbRefresh
  }
})

MenuHandlers.add(:party_menu, :pf_strengths, {
  "name"      => _INTL("Strengths"),
  "order"     => 14,
  "condition" => proc { |screen, party, party_idx| next !party[party_idx].egg? },
  "effect"    => proc { |screen, party, party_idx|
    Prismfall::PartyQoL.strengths_text(party[party_idx]).each { |t| pbMessage(t) { screen.scene.pbUpdate } }
  }
})

#-------------------------------------------------------------------------------
# Quick save
#-------------------------------------------------------------------------------
module Prismfall
  module QuickSave
    module_function

    def on?
      return !$PokemonSystem.respond_to?(:pf_quick_save) || $PokemonSystem.pf_quick_save == 0
    end

    # Where the pause menu would offer Save, and the map is still (no event, message, menu or step under way).
    def allowed?
      return false if !$game_system || $game_system.save_disabled
      return false if (pbInSafari? rescue false) || (pbInBugContest? rescue false)
      return false if $game_temp.in_menu || $game_temp.message_window_showing || $game_temp.in_battle
      return false if pbMapInterpreterRunning? || ($game_player.respond_to?(:moving?) && $game_player.moving?)
      return true
    end

    def save!
      if SaveData.exists? && $game_temp.begun_new_game
        pbSaveScreen        # the other file's warning
        return
      end
      pbSEPlay("GUI save choice")
      if Game.save
        pbMessage("\\se[]" + _INTL("{1} saved the game.", $player.name) + "\\me[GUI save game]\\wtnp[20]")
      else
        pbMessage("\\se[]" + _INTL("Save failed.") + "\\wtnp[30]")
      end
    end

    def frame
      return if !on? || !Input.trigger?(Input::AUX1) || !$scene.is_a?(Scene_Map)
      return if !allowed?
      save!
    end
  end
end

EventHandlers.add(:on_frame_update, :pf_quick_save, proc { Prismfall::QuickSave.frame })

class PokemonSystem
  attr_writer :pf_quick_save
  def pf_quick_save
    return @pf_quick_save || 0
  end
end

MenuHandlers.add(:options_menu, :pf_quick_save, {
  "name"        => _INTL("Quick save (Q)"),
  "order"       => 88,
  "type"        => EnumOption,
  "parameters"  => [_INTL("On"), _INTL("Off")],
  "description" => _INTL("Press Q on the map to save at once."),
  "get_proc"    => proc { next $PokemonSystem.pf_quick_save },
  "set_proc"    => proc { |value, _scene| $PokemonSystem.pf_quick_save = value }
})

#-------------------------------------------------------------------------------
# Hyper Training (Sun and Moon; from Lv 50 as in Scarlet and Violet). Gemini drew the icons (graphics/Items). A Bottle
# Cap brings one IV to 31 for stats (Pokemon#ivMaxed, which the stat formula already reads); a Gold Bottle Cap all six.
# The real IVs stay what they were (breeding still passes those down), as in the official games.
#-------------------------------------------------------------------------------
module Prismfall
  module HyperTraining
    MIN_LEVEL = 50
    module_function

    def trainable(pkmn)
      return [] if !pkmn || pkmn.egg? || pkmn.shadowPokemon?
      return Prismfall::PartyQoL::STATS.reject { |id, _nm| pkmn.iv[id] >= Pokemon::IV_STAT_LIMIT || pkmn.ivMaxed[id] }
    end

    def check(pkmn, scene)
      if pkmn.level < MIN_LEVEL
        scene.pbDisplay(_INTL("{1} isn't strong enough yet. Hyper Training needs Lv. {2}.", pkmn.name, MIN_LEVEL))
        return false
      end
      if trainable(pkmn).empty?
        scene.pbDisplay(_INTL("It won't have any effect."))
        return false
      end
      return true
    end

    def train(pkmn, ids)
      ids.each { |id| pkmn.ivMaxed[id] = true }
      pkmn.calc_stats
    end
  end
end

ItemHandlers::UseOnPokemon.add(:BOTTLECAP, proc { |item, qty, pkmn, scene|
  ht = Prismfall::HyperTraining
  next false if !ht.check(pkmn, scene)
  list = ht.trainable(pkmn)
  cmd = scene.pbShowCommands(_INTL("Which stat should {1} train?", pkmn.name), list.map { |_id, nm| _INTL(nm) } + [_INTL("Cancel")])
  next false if cmd < 0 || cmd >= list.length
  ht.train(pkmn, [list[cmd][0]])
  scene.pbRefresh
  scene.pbDisplay(_INTL("{1}'s {2} was Hyper Trained to its best!", pkmn.name, _INTL(list[cmd][1])))
  next true
})

ItemHandlers::UseOnPokemon.add(:GOLDBOTTLECAP, proc { |item, qty, pkmn, scene|
  ht = Prismfall::HyperTraining
  next false if !ht.check(pkmn, scene)
  next false if !scene.pbConfirm(_INTL("Hyper Train all of {1}'s stats?", pkmn.name))
  ht.train(pkmn, ht.trainable(pkmn).map(&:first))
  scene.pbRefresh
  scene.pbDisplay(_INTL("{1} was Hyper Trained to its best in every stat!", pkmn.name))
  next true
})

#-------------------------------------------------------------------------------
# Party screen shortcuts (Reborn; design/QOL_RESEARCH.md): Q opens the summary and D the Item menu of the Pokémon
# under the cursor. The Action key already switches two of them, here and in the boxes. With a Pokémon Box Link, D
# opens the boxes, as the game has it.
#-------------------------------------------------------------------------------
class PokemonParty_Scene
  attr_accessor :pf_screen

  alias pf_keys_pbStartScene pbStartScene unless method_defined?(:pf_keys_pbStartScene)
  def pbStartScene(*args)
    ret = pf_keys_pbStartScene(*args)
    @pf_boxes = args[4] ? true : false
    return ret
  end

  alias pf_keys_pbChoosePokemon pbChoosePokemon unless method_defined?(:pf_keys_pbChoosePokemon)
  def pbChoosePokemon(switching = false, initialsel = -1, canswitch = 0)
    @pf_keys = (canswitch == 1 && !switching && pf_screen)
    return pf_keys_pbChoosePokemon(switching, initialsel, canswitch)
  ensure
    @pf_keys = false
  end

  alias pf_keys_update update unless method_defined?(:pf_keys_update)
  def update
    pf_keys_update
    pf_shortcuts if @pf_keys
  end

  def pf_shortcuts
    idx = @activecmd
    return if !idx || !@party[idx]
    which = nil
    which = :summary if Input.trigger?(Input::AUX1)
    which = :item if Input.trigger?(Input::SPECIAL) && !@pf_boxes
    return if !which
    @pf_keys = false
    opt = nil
    MenuHandlers.each_available(:party_menu, pf_screen, @party, idx) { |o, hash, _n| opt = hash if o == which }
    if opt
      pbPlayDecisionSE
      opt["effect"].call(pf_screen, @party, idx)
      pbSetHelpText((@party.length > 1) ? _INTL("Choose a Pokémon.") : _INTL("Choose Pokémon or cancel."))
    end
    @pf_keys = true
  end
end

class PokemonPartyScreen
  alias pf_keys_pbPokemonScreen pbPokemonScreen unless method_defined?(:pf_keys_pbPokemonScreen)
  def pbPokemonScreen
    @scene.pf_screen = self if @scene.respond_to?(:pf_screen=)
    return pf_keys_pbPokemonScreen
  ensure
    @scene.pf_screen = nil if @scene.respond_to?(:pf_screen=)
  end
end
