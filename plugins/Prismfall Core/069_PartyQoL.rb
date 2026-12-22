#===============================================================================
# Prismfall - the party menu does more (Claude, 2026-12-22; design/QOL_RESEARCH.md)
#
# Three things other games let you do from the party, without walking to an NPC:
#   Remember moves   the Move Reminder's list, free (Scarlet and Violet: from the summary, no Heart Scale). Only what
#                    the Pokémon could know by its level and its first moves, as the Reminder's own screen gives it
#   Nickname         rename one of your own Pokémon (not one traded in or received with an owner of its own)
#   Strengths        its IVs and EVs, plainly (Rejuvenation's IV/EV checker)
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
