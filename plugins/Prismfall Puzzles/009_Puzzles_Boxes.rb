#===============================================================================
# Prismfall Puzzles - 009 Puzzle boxes (Claude, 2026-12-20)
#-------------------------------------------------------------------------------
# Small optional puzzles set into the world (mapgen/puzzles/boxes.py; the data, PrismfallPuzzles::BOXES, is generated
# into Prismfall Maps 007 from mapgen/puzzles/boxes_plan.json, the plan the proofs check). Events (story_zzz_boxes.py):
#   "Box <id> plaque"   Script: pf_box_plaque(:id)    the rule, and the clue
#   "Box <id> <n>"      Script: pf_box(:id, n)        device n (0-based): a lamp, dial, bell, lever, statue, shrine
# Families: toggle, dials, sequence, levers, swaps (state machines), logic and riddle (one right answer; a wrong one
# hurts the team, as Serra's glass does in Reborn). Solving pays the box's reward once: items, and a Pokemon for the
# boxes that hold one (Trials 144). Reset Puzzle in the pause menu puts the box back (each is a room, map-wide).
#===============================================================================
module PrismfallPuzzles
  BOXES = {} if !const_defined?(:BOXES)

  module Box
    MARKS = { 0 => "○", 1 => "●" }

    module_function

    def store
      return {} if !$PokemonGlobal
      $PokemonGlobal.instance_variable_set(:@pf_puzzle, {}) if !$PokemonGlobal.instance_variable_get(:@pf_puzzle)
      return $PokemonGlobal.instance_variable_get(:@pf_puzzle)
    end

    def get(id)
      b = BOXES[id.to_sym]
      raise ArgumentError, "Unknown puzzle box #{id.inspect}" if !b
      return b
    end

    def st(id)
      b = get(id)
      return (store[:"box_#{id}"] ||= { :s => start_state(b), :solved => false })
    end

    def start_state(b)
      p = b[:params]
      return [0] if b[:family] == "sequence"
      return (p[:start] || [0]).dup if %w[toggle dials swaps].include?(b[:family])
      return (p[:start] || []).dup if b[:family] == "levers"
      return [0]
    end

    def solved?(id); return st(id)[:solved]; end

    def reset(id)
      s = st(id)
      s[:s] = start_state(get(id))
      dress(id)
      return true
    end

    def text(b, key, *args)
      t = b[:texts][key.to_sym] || ""
      return _INTL(t, *args)
    end

    # what the devices show now, one line
    def board(b, s)
      p = b[:params]
      case b[:family]
      when "toggle" then return s.map { |v| MARKS[v] }.join(" ")
      when "dials"  then return s.map { |v| p[:symbols][v] }.join(" · ")
      when "swaps"  then return s.map { |v| p[:tokens][v] }.join(" · ")
      when "levers"
        n = p[:target].length
        return (0...n).map { |j| "#{p[:bars][j]} #{s[j]}/#{p[:top]}" }.join("  ")
      end
      return ""
    end

    # What a device looks like now: [row, column] of its sheet (mapgen/data/real_chars.json), nil if it never changes.  Lamps
    # are grey or lit, dials have a gem for each thing they can show, levers are up or down, and a bell you've rung in its turn
    # stays swinging.
    LEVER = [0, 2]
    def look(b, s, n)
      v = s[:s]
      case b[:family]
      when "toggle"   then return [v[n].to_i, 0]
      when "dials"    then return [v[n].to_i % 4, 0]
      when "levers"   then return [LEVER[v[b[:params][:target].length + n].to_i], 0]
      when "sequence" then return [s[:solved] || b[:params][:order][0, v[0].to_i].include?(n) ? 1 : 0, 0]
      end
      return nil
    end

    DIRS = [2, 4, 6, 8]                                  # the rows of a character sheet, top to bottom

    # an event of a box ("Box <id> plaque", "Box <id> <n>") made to look like what the box says
    def dress_event(e)
      return if e.name.to_s !~ /\ABox (\S+) (plaque|\d+)\z/
      id, what = $1.to_sym, $2
      b = BOXES[id] or return
      s = st(id)
      row, col = (what == "plaque") ? [s[:solved] ? 1 : 0, 0] : look(b, s, what.to_i)
      return if !row
      e.instance_variable_set(:@direction, DIRS[row])
      e.instance_variable_set(:@original_direction, DIRS[row])
      e.instance_variable_set(:@prelock_direction, 0)
      e.instance_variable_set(:@direction_fix, true)      # it's a thing: it doesn't turn to look at whoever touches it
      e.instance_variable_set(:@pattern, col)
      e.instance_variable_set(:@original_pattern, col)
    end

    def dress(id)
      return if !$game_map || !$game_map.respond_to?(:events) || !$game_map.events
      $game_map.events.each_value { |e| dress_event(e) if e.name.to_s.start_with?("Box #{id} ") }
    end

    def plaque(id)
      b = get(id)
      return pbMessage(text(b, :solved_plaque)) if solved?(id)
      Array(b[:texts][:plaque]).each { |line| pbMessage(_INTL(line)) }
      line = board(b, st(id)[:s])
      pbMessage(_INTL("Now: {1}", line)) if !line.empty?
      return true
    end

    def hurt_team
      return if !$player
      $player.able_party.each { |pk| pk.hp = [pk.hp - [pk.totalhp / 4, 1].max, 1].max }
      pbSEPlay("Anim/Rock2", 80, 90) rescue nil
    end

    def use(id, n)
      b = get(id)
      s = st(id)
      return pbMessage(text(b, :solved_device)) if s[:solved]
      p = b[:params]
      case b[:family]
      when "toggle"
        pbMessage(text(b, :device, n + 1, MARKS[s[:s][n]]))
        return if !pbConfirmMessage(text(b, :ask))
        p[:links][n].each { |j| s[:s][j] ^= 1 }
        pbSEPlay("Anim/Switch", 70, 110) rescue nil
        dress(id)
        pbMessage(_INTL("{1}", board(b, s[:s])))
        win(id) if s[:s].all? { |v| v == 1 }
      when "dials"
        pbMessage(text(b, :device, n + 1, p[:symbols][s[:s][n]]))
        return if !pbConfirmMessage(text(b, :ask))
        p[:links][n].each { |j| s[:s][j] = (s[:s][j] + 1) % p[:k] }
        pbSEPlay("Anim/Switch", 70, 100) rescue nil
        dress(id)
        pbMessage(_INTL("{1}", board(b, s[:s])))
        win(id) if s[:s] == p[:target]
      when "sequence"
        pbMessage(_INTL(p[:looks][n]))
        return if !pbConfirmMessage(text(b, :ask))
        if p[:order][s[:s][0]] == n
          s[:s][0] += 1
          pbSEPlay("Anim/Bell1", 80, 90 + 8 * s[:s][0]) rescue nil
          dress(id)
          pbMessage(text(b, :right, s[:s][0], p[:order].length))
          win(id) if s[:s][0] >= p[:order].length
        else
          s[:s][0] = 0
          dress(id)
          pbSEPlay("Anim/Buzzer", 60, 80) rescue nil
          pbMessage(text(b, :wrong))
        end
      when "levers"
        tn = p[:target].length
        down = s[:s][tn + n] == 1
        pbMessage(text(b, :device, n + 1, down ? text(b, :down) : text(b, :up)))
        return if !pbConfirmMessage(text(b, :ask))
        delta = down ? -1 : 1
        if p[:links][n].any? { |j| s[:s][j] + delta < 0 || s[:s][j] + delta > p[:top] }
          pbSEPlay("Player bump", 80, 80) rescue nil
          return pbMessage(text(b, :jam))
        end
        p[:links][n].each { |j| s[:s][j] += delta }
        s[:s][tn + n] = down ? 0 : 1
        pbSEPlay("Anim/Switch", 70, down ? 90 : 115) rescue nil
        dress(id)
        pbMessage(_INTL("{1}", board(b, s[:s])))
        win(id) if s[:s][0, tn] == p[:target]
      when "swaps"
        a, c = p[:pairs][n]
        pbMessage(text(b, :device, n + 1, a + 1, c + 1))
        return if !pbConfirmMessage(text(b, :ask))
        s[:s][a], s[:s][c] = s[:s][c], s[:s][a]
        pbSEPlay("Strength push", 70, 105) rescue nil
        dress(id)
        pbMessage(_INTL("{1}", board(b, s[:s])))
        win(id) if s[:s] == s[:s].sort
      when "logic"
        pbMessage(_INTL(p[:says][n]))
        return if !pbConfirmMessage(text(b, :ask))
        if n == p[:answer]
          win(id)
        else
          hurt_team
          pbMessage(text(b, :wrong))
        end
      when "riddle"
        Array(b[:texts][:riddle]).each { |line| pbMessage(_INTL(line)) }
        choices = p[:choices].map { |c| _INTL(c) } + [_INTL("Leave it")]
        c = pbMessage(text(b, :ask), choices, choices.length)
        return if c < 0 || c >= p[:choices].length
        if c == p[:answer]
          win(id)
        else
          hurt_team
          pbMessage(text(b, :wrong))
        end
      end
      return true
    end

    def win(id)
      b = get(id)
      s = st(id)
      return if s[:solved]
      s[:solved] = true
      dress(id)
      pbSEPlay("Mining reveal full", 90, 105) rescue nil
      pbMessage(text(b, :win))
      r = b[:reward] || {}
      Array(r[:items]).each { |item, qty| pbReceiveItem(item.to_sym, qty || 1) }
      pf_event_gift(r[:mon].to_sym) if r[:mon]
      $game_map.need_refresh = true if $game_map
    end
  end
end

def pf_box(id, n)
  ret = PrismfallPuzzles::Box.use(id, n)
  PrismfallPuzzles::Box.dress(id)
  return ret
end
def pf_box_plaque(id); return PrismfallPuzzles::Box.plaque(id);   end

# A box looks like what it says from the moment you walk in, and after anything makes its event think again.  (An alias and not a
# prepend: Trials 010 aliases refresh after this, and an alias of a prepended method calls itself for ever.)
class Game_Event
  alias __pf_box_looks_refresh refresh unless method_defined?(:__pf_box_looks_refresh)
  def refresh(*args)
    ret = __pf_box_looks_refresh(*args)
    PrismfallPuzzles::Box.dress_event(self) if self.name.to_s.start_with?("Box ")
    return ret
  end
end if defined?(Game_Event) && Game_Event.method_defined?(:refresh)
