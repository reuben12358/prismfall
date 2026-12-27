#===============================================================================
# A trainer's Arceus is the type of the Plate it holds (Claude, 2026-12-27)
#-------------------------------------------------------------------------------
# Pokemon#form works out a form that hangs on a held item (Arceus's Plate, Silvally's Memory, Genesect's Drive, Giratina's orb,
# Ogerpon's mask) only when somebody asks for it outside a battle: once $game_temp.in_battle is set it answers with whatever it was
# last. The player's are asked for all day long, on the map and in menus. A trainer's are made a moment before the battle and nobody
# asks, so they go in as form 0.
#
# What that did: all eighteen Arceus of the last fight were Normal type, from 2026-12-19 until today. Their Judgments were of eighteen
# types (the move reads the Plate), and six of a kind all fell to Fighting. The three teams' cover, chosen from 2,858,856 splits, was never
# on the field. Found by the Altar Floor's test, seen in the real engine too.
#
# Fix: settle it when the trainer's Pokemon is made, in or out of a battle. Test: tools/harness/run_altar_floor.rb.
#===============================================================================
module PrismfallHeldForms
  SPECIES = [:ARCEUS, :SILVALLY, :GENESECT, :GIRATINA, :OGERPON, :DIALGA, :PALKIA, :ZACIAN, :ZAMAZENTA].freeze

  def self.settle(pkmn)
    return if !pkmn || !SPECIES.include?(pkmn.species) || !pkmn.instance_variable_get(:@forced_form).nil?
    form = MultipleForms.call("getForm", pkmn)
    return if form.nil? || form == pkmn.form_simple
    pkmn.form_simple = form
    pkmn.calc_stats
  end
end

module GameData
  class Trainer
    alias pf_heldforms_to_trainer to_trainer unless method_defined?(:pf_heldforms_to_trainer)
    def to_trainer
      trainer = pf_heldforms_to_trainer
      trainer.party.each { |pkmn| PrismfallHeldForms.settle(pkmn) }
      return trainer
    end
  end
end
