#===============================================================================
# Prismfall Core - 016 Ledger (cross-save record of game overs and endings)
#-------------------------------------------------------------------------------
# Stored next to the save file (System.data_directory) as a small text file,
# NOT inside Game.rxdata, so it survives new games and save deletion:
#   Prismfall_Ledger.txt
#     # Prismfall Ledger 1
#     gameover GO_LAST_FERRY 1731700000 2
#     ending END_RETURN 1731800000 1
# (type, ID, first-found Unix time, times reached). Parsing accepts only
# [A-Za-z0-9_] IDs and integers; anything else is ignored.
#===============================================================================
module Prismfall
  module Ledger
    FILENAME = "Prismfall_Ledger.txt"
    HEADER   = "# Prismfall Ledger 1"
    # gameover/ending: game overs found, endings seen. cameo: sidequest cameo
    # trainer types beaten. met: Festival opponents met (Hall of Reflections).
    KINDS    = { "gameover" => :game_overs, "ending" => :endings, "cameo" => :cameos, "met" => :met }

    def self.path
      return File.join(File.dirname(SaveData::FILE_PATH), FILENAME)
    end

    def self.blank
      return { :game_overs => {}, :endings => {}, :cameos => {}, :met => {} }
    end

    def self.data
      @data = read if !@data
      return @data
    end

    def self.reload!
      @data = nil
      return data
    end

    def self.read
      d = blank
      return d if !File.file?(path)
      File.open(path, "rb") do |f|
        f.each_line do |line|
          parts = line.strip.split(/\s+/)
          next if parts.length < 2 || parts[0].start_with?("#")
          bucket = KINDS[parts[0]]
          next if !bucket || parts[1] !~ /\A[A-Za-z0-9_]+\z/
          d[bucket][parts[1].to_sym] = [parts[2].to_i, [parts[3].to_i, 1].max]
        end
      end
      return d
    rescue StandardError
      return blank
    end

    def self.write
      lines = [HEADER]
      KINDS.each do |word, bucket|
        data[bucket].each { |id, v| lines.push("#{word} #{id} #{v[0]} #{v[1]}") }
      end
      tmp = path + ".tmp"
      File.open(tmp, "wb") { |f| f.write(lines.join("\n") + "\n") }
      File.delete(path) if File.file?(path)
      File.rename(tmp, path)
      return true
    rescue StandardError => e
      Prismfall::Narrative.warn("Ledger write failed: #{e.message}")
      return false
    end

    # Returns true if this is the first time the entry was recorded.
    def self.record(bucket, id)
      id = id.to_sym
      entry = data[bucket][id]
      if entry
        entry[1] += 1
      else
        data[bucket][id] = [Time.now.to_i, 1]
      end
      write
      return entry.nil?
    end

    def self.canonical_game_over(id)
      id = id.to_sym
      return Prismfall::Narrative::GAME_OVER_ALIASES[id] || id
    end

    def self.record_game_over(id); return record(:game_overs, canonical_game_over(id)); end
    def self.record_ending(id);    return record(:endings, id);    end
    def self.record_cameo(type);   return record(:cameos, type);   end
    def self.record_met(id);       return record(:met, id);        end

    def self.game_over_found?(id); return data[:game_overs].has_key?(canonical_game_over(id)); end
    def self.cameo_beaten?(type);  return data[:cameos].has_key?(type.to_sym); end
    def self.met?(id);             return data[:met].has_key?(id.to_sym);     end
    def self.cameos_beaten;        return data[:cameos].keys;                 end
    def self.met_list;             return data[:met].keys;                    end

    # Hints for unfound game overs: LEDGER_SHOW_HINTS, the 'ledgerhints'
    # password, or any ending seen (NARRATIVE_KEYS section 14).
    def self.show_hints?
      return true if Prismfall::Narrative::LEDGER_SHOW_HINTS
      return true if !data[:endings].empty?
      return defined?(Prismfall::Passwords) && (Prismfall::Passwords.active?(:LEDGER_HINTS) || Prismfall::Passwords.active?(:SECOND_FERRY))
    end
    def self.ending_seen?(id);     return data[:endings].has_key?(id.to_sym);    end
    def self.game_overs_found;     return data[:game_overs].keys;                 end
    def self.endings_seen;         return data[:endings].keys;                    end

    ACT1_TO_3_GAME_OVERS = [
      :GO_HOMEWARD, :GO_ORCHARD, :GO_CURTAIN_CALL, :GO_LIVE_WIRE,
      :GO_SINKFIELD, :GO_SWEET_TOOTH, :GO_LET_THEM_LISTEN, :GO_PULL_THE_NAIL,
      :GO_LOYAL, :GO_WEATHER, :GO_THIN_ICE, :GO_FINE_PRINT, :GO_LOOKING_BACK
    ]
    ACT4_GAME_OVERS = [
      :GO_WILLING, :GO_ECHO, :GO_OVERTIME, :GO_INTO_THE_LINE, :GO_THE_THRONE
    ]
    ACT4_RUIN_GO_MIN   = 8   # canonical Game Overs (including GO_LOOKING_BACK) to arm Altered Act IV
    ACT4_RUIN_SEED_MIN = 5   # silent Act I-III Ruin seeds (of 8) to arm Altered Act IV
    ACT5_RUIN_GO_MIN   = 13  # canonical Game Overs (including GO_LOOKING_BACK + >= 2 Act IV GOs) to lock Act V Ruin

    # Registered game overs that count toward the Ruin Route.
    def self.ruin_requirements
      reg = Prismfall::Narrative::GAME_OVERS
      return reg.keys.reject { |id| reg[id][:ruin_exempt] }
    end

    def self.ruin_progress
      req = ruin_requirements
      return [req.count { |id| game_over_found?(id) }, req.length]
    end

    def self.ruin_unlocked?
      found, total = ruin_progress
      return total > 0 && found >= total
    end

    # Tier 1 (End of Ch13 Lucent Fault): unlocks Altered Act IV ("The Hollow Mask").
    def self.act4_ruin_unlocked?
      return true if ruin_unlocked?
      found, _total = ruin_progress
      return found >= ACT4_RUIN_GO_MIN && game_over_found?(:GO_LOOKING_BACK)
    end

    # Tier 2 (End of Ch17 Drowned Aurelia): unlocks Full Act V Ruin Route ("Seven Crowns, Zero Light").
    def self.act5_ruin_unlocked?
      return true if ruin_unlocked?
      found, _total = ruin_progress
      act4_found = ACT4_GAME_OVERS.count { |id| game_over_found?(id) }
      return found >= ACT5_RUIN_GO_MIN && game_over_found?(:GO_LOOKING_BACK) && act4_found >= 2
    end

    # Returns canonical unfound Game Over IDs filtered by :act1_3, :act4, or :all.
    def self.missing_game_overs(scope = :all)
      pool = case scope.to_sym
             when :act1_3 then ACT1_TO_3_GAME_OVERS
             when :act4   then ACT4_GAME_OVERS
             else ruin_requirements
             end
      return pool.reject { |id| game_over_found?(id) }
    end

    # Returns structured clue hash for the next missing canonical grave (prioritizing GO_LOOKING_BACK / Act IV).
    def self.next_hint(scope = :all)
      found, total = ruin_progress
      act4_found = ACT4_GAME_OVERS.count { |id| game_over_found?(id) }
      miss = missing_game_overs(scope)
      # Prioritize GO_LOOKING_BACK when hinting Act I-III if still missing
      pick = if (scope.to_sym == :act1_3 || scope.to_sym == :all) && miss.include?(:GO_LOOKING_BACK)
               :GO_LOOKING_BACK
             else
               miss.first
             end
      meta = pick ? (Prismfall::Narrative::GAME_OVERS[pick] || {}) : nil
      return {
        :id           => pick,
        :title        => meta ? meta[:title] : nil,
        :hint         => meta ? meta[:hint] : nil,
        :found        => found,
        :total        => total,
        :act4_found   => act4_found,
        :looking_back => game_over_found?(:GO_LOOKING_BACK),
        :seeds        => Prismfall.ruin_seed_count
      }
    end

    # Atmospheric in-world dialogue for Grave-Reader / Archive Whisperer NPCs (zero meta spoilers).
    def self.grave_reader_dialogue(scope = :all)
      info = next_hint(scope)
      lines = []
      lines << _INTL("Your reflection carries {1} of {2} closed roads in its glass. Silent fractures armed: {3}/{4}.",
                     info[:found], info[:total], info[:seeds], ACT4_RUIN_SEED_MIN)
      if scope.to_sym == :act4
        lines << _INTL("Act IV graves remembered: {1}/2 needed before the Sun Court. Looking Back: {2}.",
                       info[:act4_found], info[:looking_back] ? "etched" : "still unbroken")
      else
        lines << _INTL("Tier 1 (The Hollow Mask) asks 8+ graves including Looking Back ({1}) and 5+ fractured choices.",
                       info[:looking_back] ? "etched" : "not yet etched")
      end
      if info[:id]
        lines << _INTL("Listen closely — an unwalked grave still whispers: \"{1}\"", info[:hint])
      else
        lines << _INTL("Every grave on this shelf already bears your handwriting. The Fault is listening.")
      end
      return lines
    end

    def self.clear!   # debug
      @data = blank
      write
    end
  end

  def self.ruin_seed_count
    return Prismfall::Narrative.tally(:RUIN_SEEDS) rescue 0
  end

  def self.ruin_act4?
    return Prismfall.state.narrative[:ruin_act4] ? true : false
  end

  def self.ruin_gauntlet_done?(id)
    return Prismfall.state.narrative[:ruin_gauntlets][id.to_sym] ? true : false
  end

  def self.mark_ruin_gauntlet_done!(id)
    Prismfall.state.narrative[:ruin_gauntlets][id.to_sym] = true
    Prismfall::Narrative.refresh_mirrors rescue nil
    return true
  end

  # Tier 1 entry (Ch13 Lucent Fault -> Altered Act IV "The Hollow Mask").
  def self.start_ruin_act4(force = false)
    if !force
      return false if !Ledger.act4_ruin_unlocked?
      return false if !Ledger.ruin_unlocked? && ruin_seed_count < Ledger::ACT4_RUIN_SEED_MIN
    end
    Prismfall.state.narrative[:ruin_act4] = true
    Prismfall::Narrative.refresh_mirrors rescue nil   # S194 RUIN_ACT4_ACTIVE
    EventHandlers.trigger(:prismfall_ruin_act4_started)
    return true
  end

  # Ruin Route in THIS save (Full Act V Ruin Route: "Seven Crowns, Zero Light").
  def self.ruin_route?
    return Prismfall.state.narrative[:ruin_route] ? true : false
  end

  # Event usage: Conditional Branch > Script: Prismfall.start_ruin_route
  # Accepts either full 23-GO Ledger unlock OR Altered Act IV + Tier 2 Game Over unlock (13+ GOs incl. Act IV GOs).
  def self.start_ruin_route(force = false)
    if !force
      ok = Ledger.ruin_unlocked? || (ruin_act4? && Ledger.act5_ruin_unlocked?)
      return false if !ok
    end
    Prismfall.state.narrative[:ruin_act4]  = true
    Prismfall.state.narrative[:ruin_route] = true
    Prismfall::Narrative.refresh_mirrors rescue nil   # S193 RUIN_ROUTE_ACTIVE & S194
    EventHandlers.trigger(:prismfall_ruin_route_started)
    return true
  end
end

def pf_grave_reader(scope = :all)
  lines = Prismfall::Ledger.grave_reader_dialogue(scope)
  lines.each { |ln| pbMessage(ln) }
  return true
end
