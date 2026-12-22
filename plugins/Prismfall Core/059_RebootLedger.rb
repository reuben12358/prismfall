#===============================================================================
# Prismfall Core - 059 The Ledger keeps the story you are playing (Claude, 2026-12-19)
#-------------------------------------------------------------------------------
# The Ledger listed every registered game over and ending: on a reboot save that was the old story's 29 game overs
# and 8 endings, none of which the reboot can reach, and none of the reboot's own endings, which were only shown as
# cards and never written down (so 'secondferry', which needs an ending in the Ledger, could never be earned).
#
#   * reboot saves list the reboot's game overs: its choices (Core 053), its fights (Core 058) and the old world's
#     that are still out there (Core 057, WORLD_GAME_OVERS); and the reboot's five endings (ENDINGS below).
#   * old-story saves list what they always did. The reboot's entries are ruin_exempt, so the old Ruin Route's
#     count does not move.
#   * the post-game opens on a reboot ending, as it did on an old one (Reuben left the call to Claude, 2026-12-19:
#     the old post-game's legendaries and its Spire were behind S160, which only the retired old finale turned on).
#     S160 and the narrative's post-game mark are set and the finale cap lifted; what the post-game would show of the
#     old plot is retired by Core 057 (tools/audit/reboot_retire.py, POSTGAME). The Ruin route's two (The Hollow Jewel,
#     Put It Back) end the game with no post-game, as the old bad ending did.
#   * a reboot ending is written to the Ledger when its card is shown. pfm_card belongs to the Maps plugin, which
#     loads after Core, so it is wrapped the first time a map is set up (wrap_ending_cards!).
#===============================================================================
module Prismfall
  module Reboot
    # ending => the card that shows it (mapgen/layouts/story_reboot_ch20.py)
    ENDINGS = {
      :END_RB_OPEN_SKY      => { :name => "The Open Sky",      :kind => :good, :card => :PF_RB_ENDING_OPEN_SKY },
      :END_RB_QUIET_VIGIL   => { :name => "The Quiet Vigil",   :kind => :good, :card => :PF_RB_ENDING_QUIET_VIGIL },
      :END_RB_SEVEN_HEARTHS => { :name => "The Seven Hearths", :kind => :good, :card => :PF_RB_ENDING_SEVEN_HEARTHS },
      :END_RB_HOLLOW_JEWEL  => { :name => "The Hollow Jewel",  :kind => :bad,  :card => :PF_RB_ENDING_RUIN },
      :END_RB_PUT_IT_BACK   => { :name => "Put It Back",       :kind => :grey, :card => :PF_RB_ENDING_PUT_BACK }
    }

    def self.own_game_overs
      ids = GAME_OVERS.keys
      ids += Prismfall::FatalFights::GAME_OVERS.keys if defined?(Prismfall::FatalFights)
      return ids
    end

    def self.ledger_game_overs
      world = defined?(WORLD_GAME_OVERS) ? WORLD_GAME_OVERS : []
      return (own_game_overs + world).select { |id| Prismfall::Narrative::GAME_OVERS.key?(id) }
    end

    def self.ending_for_card(scene)
      hit = ENDINGS.find { |_id, d| d[:card] == scene }
      return hit ? hit[0] : nil
    end

    # pfm_card(scene, *lines), wrapped once: an ending's card writes the ending down, then shows as before.
    def self.wrap_ending_cards!
      return true if @cards_wrapped
      return false if !Object.private_method_defined?(:pfm_card) && !Object.method_defined?(:pfm_card)
      Object.class_eval do
        alias_method :__pf_rb_endings_pfm_card, :pfm_card
        define_method(:pfm_card) do |scene, *lines|
          id = Prismfall::Reboot.ending_for_card(scene)
          Prismfall::Reboot.record_ending(id) if id
          __pf_rb_endings_pfm_card(scene, *lines)
        end
        private :pfm_card, :__pf_rb_endings_pfm_card
      end
      @cards_wrapped = true
      return true
    end

    # Called when an ending's card is shown. Returns true the first time this ending is seen on this machine.
    def self.record_ending(id)
      return false if !ENDINGS[id]
      first = Prismfall::Ledger.record_ending(id)
      n = Prismfall.state.narrative
      n[:endings] ||= []
      n[:endings].push(id) if !n[:endings].include?(id)
      n[:ending] = id
      open_postgame(id)
      EventHandlers.trigger(:prismfall_ending, id, first)
      return first
    end

    def self.open_postgame(id)
      return if ENDINGS[id] && ENDINGS[id][:kind] != :good   # neither of Ruin's
      Prismfall.state.narrative[:postgame] = id
      $game_switches[160] = true if $game_switches
      Prismfall::LevelCap.unlock_finale!(false) if defined?(Prismfall::LevelCap) && Prismfall::LevelCap.respond_to?(:unlock_finale!)
      $game_map.need_refresh = true if $game_map
    end
  end

  module Ledger
    def self.game_over_ids
      return Prismfall::Reboot.ledger_game_overs if Prismfall::Reboot.act1?
      own = Prismfall::Reboot.own_game_overs
      return Prismfall::Narrative::GAME_OVERS.keys - own
    end

    def self.ending_ids
      return Prismfall::Reboot::ENDINGS.keys if Prismfall::Reboot.act1?
      return Prismfall::Narrative::ENDINGS.keys - Prismfall::Reboot::ENDINGS.keys
    end

    # [found, total] for the story being played: the Game Over screen's count.
    def self.game_over_progress
      return ruin_progress if !Prismfall::Reboot.act1?
      ids = game_over_ids
      return [ids.count { |id| game_over_found?(id) }, ids.length]
    end
  end
end

Prismfall::Reboot.own_game_overs.each do |id|
  d = Prismfall::Narrative::GAME_OVERS[id]
  d[:ruin_exempt] = true if d
end
Prismfall::Narrative::ENDINGS.merge!(Prismfall::Reboot::ENDINGS) if defined?(Prismfall::Narrative::ENDINGS)
EventHandlers.add(:on_game_map_setup, :prismfall_reboot_ending_cards,
  proc { |*_args| Prismfall::Reboot.wrap_ending_cards! }
)
