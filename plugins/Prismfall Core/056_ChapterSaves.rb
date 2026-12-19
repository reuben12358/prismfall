#===============================================================================
# Prismfall Core - 056 Chapter saves (Claude, 2026-12-19)
#-------------------------------------------------------------------------------
# Reuben, 2026-12-19: more game overs, and no warning before one ("its more fun that way"). Some game overs are
# earned chapters before they fire: eight Plates in Orin's hands end the game after Gym 16, and the last of them can
# be lost in Chapter 8. With no warning, "Load last save" then loads a save that can no longer avoid it.
#
# So the game keeps one save per chapter, written by itself the first quiet moment after the chapter number goes up
# (nothing running, no message, not in battle), next to the player's own save:
#     <save folder>/Chapter07.rxdata        (the reboot: ChapterRB07.rxdata, so the two stories never mix)
# and the Game Over screen offers "Go back to a chapter" beside "Load last save". Loading one does not touch the
# player's own save until they save again.
#
# The 'nomercy' password, which already switches checkpoints off, switches these off too.
#===============================================================================
class PokemonGlobalMetadata
  attr_accessor :pf_chapter_saved      # the highest chapter a chapter save has been written for, on this save
end

module Prismfall
  module ChapterSaves
    def self.dir
      return File.dirname(SaveData::FILE_PATH)
    end

    def self.prefix
      return ($game_switches && $game_switches[195]) ? "ChapterRB" : "Chapter"
    end

    def self.path(chapter)
      return File.join(dir, format("%s%02d.rxdata", prefix, chapter))
    end

    # [[chapter, path], ...] newest chapter first, for the story this save is in, up to the chapter it has reached
    def self.list
      now = ($game_variables) ? $game_variables[102].to_i : 0
      out = []
      Dir.glob(File.join(dir, "#{prefix}[0-9][0-9].rxdata")).each do |f|
        ch = File.basename(f)[/(\d\d)\.rxdata\z/, 1].to_i
        out.push([ch, f]) if ch > 0 && ch <= now
      end
      return out.sort_by { |c, _| -c }
    rescue StandardError
      return []
    end

    def self.off?
      return defined?(Prismfall::Passwords) && Prismfall::Passwords.active?(:NO_MERCY)
    end

    def self.quiet?
      return false if !$scene.is_a?(Scene_Map) || !$game_player || !$game_temp
      return false if $game_temp.in_battle || $game_temp.in_menu || $game_temp.message_window_showing
      return false if pbMapInterpreterRunning? || $game_player.moving? || $game_temp.player_transferring
      return false if $game_temp.title_screen_calling
      return false if $game_variables[119].to_i != 0        # a side story: the party is someone else's
      return true
    end

    def self.update
      return if !$game_variables || !$PokemonGlobal
      ch = $game_variables[102].to_i
      return if ch <= 0 || $PokemonGlobal.pf_chapter_saved.to_i >= ch
      return if off? || !quiet?
      $PokemonGlobal.pf_chapter_saved = ch       # first, so the chapter save holds it and does not write itself again
      begin
        Game.save(path(ch), safe: true)
      rescue StandardError => e
        Prismfall::Narrative.warn("chapter save #{ch} failed: #{e.message}") if defined?(Prismfall::Narrative)
      end
    end
  end
end

EventHandlers.add(:on_frame_update, :prismfall_chapter_saves, proc { Prismfall::ChapterSaves.update })
