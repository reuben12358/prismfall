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
        pbMessage(_INTL("{1}", board(b, s[:s])))
        win(id) if s[:s].all? { |v| v == 1 }
      when "dials"
        pbMessage(text(b, :device, n + 1, p[:symbols][s[:s][n]]))
        return if !pbConfirmMessage(text(b, :ask))
        p[:links][n].each { |j| s[:s][j] = (s[:s][j] + 1) % p[:k] }
        pbSEPlay("Anim/Switch", 70, 100) rescue nil
        pbMessage(_INTL("{1}", board(b, s[:s])))
        win(id) if s[:s] == p[:target]
      when "sequence"
        pbMessage(_INTL(p[:looks][n]))
        return if !pbConfirmMessage(text(b, :ask))
        if p[:order][s[:s][0]] == n
          s[:s][0] += 1
          pbSEPlay("Anim/Bell1", 80, 90 + 8 * s[:s][0]) rescue nil
          pbMessage(text(b, :right, s[:s][0], p[:order].length))
          win(id) if s[:s][0] >= p[:order].length
        else
          s[:s][0] = 0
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
        pbMessage(_INTL("{1}", board(b, s[:s])))
        win(id) if s[:s][0, tn] == p[:target]
      when "swaps"
        a, c = p[:pairs][n]
        pbMessage(text(b, :device, n + 1, a + 1, c + 1))
        return if !pbConfirmMessage(text(b, :ask))
        s[:s][a], s[:s][c] = s[:s][c], s[:s][a]
        pbSEPlay("Strength push", 70, 105) rescue nil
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
      pbSEPlay("Mining reveal full", 90, 105) rescue nil
      pbMessage(text(b, :win))
      r = b[:reward] || {}
      Array(r[:items]).each { |item, qty| pbReceiveItem(item.to_sym, qty || 1) }
      pf_event_gift(r[:mon].to_sym) if r[:mon]
      $game_map.need_refresh = true if $game_map
    end
  end
end

def pf_box(id, n);     return PrismfallPuzzles::Box.use(id, n);   end
def pf_box_plaque(id); return PrismfallPuzzles::Box.plaque(id);   end
