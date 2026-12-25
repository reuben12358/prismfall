#===============================================================================
# Prismfall Core - notes in the old quest log that nothing ever closed
#-------------------------------------------------------------------------------
# pfm_quest opens a note in the old quest log and pfm_quest_done closes it. A note
# whose last scene never called the second one stays open on that save for good.
# Each one here is closed, without a message, the first time you stand where it
# was sending you (or on any map, once the scene that ends it has played).
#
# :ringing_wood  "Cut through the Deepwood to Cocoonfall Hollow." The old story's
#                loft scene in Briarwick opens it (Tamsin, Mother Loom's shuttle).
#                New-story saves never get it: there Tamsin hands the shuttle
#                over with no note (mapgen/gen_loomhouse.py). REVIEW 46.
#===============================================================================
module Prismfall
  module OldNotes
    # note => { :maps => where it was sending you, :after => a self switch [map, event, key] that means it is over }
    DONE = {
      :ringing_wood => { :maps => [548], :after => [548, 0, "OUTRO"] }
    }

    def self.tidy
      return if !$PokemonGlobal || !$PokemonGlobal.respond_to?(:pf_quests) || !$game_map
      notes = $PokemonGlobal.pf_quests
      DONE.each do |id, d|
        q = notes[id]
        next if !q || q[:done]
        here  = d[:maps].include?($game_map.map_id)
        after = d[:after] && $game_self_switches && $game_self_switches[d[:after]]
        q[:done] = true if here || after
      end
    rescue StandardError
      nil
    end
  end
end

EventHandlers.add(:on_enter_map, :prismfall_old_notes, proc { |_old_map_id| Prismfall::OldNotes.tidy })
