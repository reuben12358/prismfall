#===============================================================================
# Prismfall Core - 020 New-game passwords (Rejuvenation-style)
#-------------------------------------------------------------------------------
# The prompt follows the difficulty choice of a new game by itself (the hook at the end of this file): until
# 2026-12-19 no event called it, so no password could be entered outside the debug menu.
# The player types passwords one at a time (blank = done). Entry closes after
# the prompt, so passwords are new-game only.
#
# TABLE: "word" => {
#   :id          Symbol stored in the save (Prismfall.state.narrative[:passwords])
#   :name, :description
#   :aliases     other accepted words
#   :conflicts   ids that can't be combined with this one
#   :overrides   difficulty tunables to override (see DIFFICULTIES in 001)
#   :param       :type = ask for a type when entered (monotype)
#   :apply       proc { |param| ... } run once when accepted
# }
# Hooks below implement :FULL_IVS, :EXP_ALL_OFF and :MONOTYPE. Overrides cover
# :LITEMODE. :NO_LEVEL_CAPS and :HARD_LOCK use :apply plus Difficulty checks.
#===============================================================================
module Prismfall
  module Passwords
    TABLE = {
      "nocap"    => { :id => :NO_LEVEL_CAPS, :name => "No Level Caps", :aliases => ["nolevelcaps"],
                      :description => "Level caps are switched off for this save.",
                      :apply => proc { Prismfall::LevelCap.disable! } },
      "fullivs"  => { :id => :FULL_IVS, :name => "Perfect IVs", :aliases => ["perfectivs"], :conflicts => [:EMPTY_IVS],
                      :description => "Your Pokémon use 31 for every IV." },
      "emptyivs" => { :id => :EMPTY_IVS, :name => "Empty IVs", :aliases => ["0ivs", "zeroivs"], :conflicts => [:FULL_IVS],
                      :description => "Your Pokémon use 0 for every IV." },
      "stopgains" => { :id => :NO_EV_GAINS, :name => "Stop Gains", :aliases => ["noevs"],
                       :description => "Your Pokémon gain no EVs from battles." },
      "noexpall" => { :id => :EXP_ALL_OFF, :name => "No Exp. All",
                      :description => "Only Pokémon that battle (or hold an Exp. Share) gain Exp." },
      "monotype" => { :id => :MONOTYPE, :name => "Monotype", :param => :type,
                      :description => "Only Pokémon of one chosen type can battle." },
      "hardonly" => { :id => :HARD_LOCK, :name => "Hard Lock", :conflicts => [:LITEMODE],
                      :description => "Hard difficulty, and it can't be lowered.",
                      :apply => proc { Prismfall::Difficulty.set(:HARD) } },
      "litemode" => { :id => :LITEMODE, :name => "Lite Mode", :conflicts => [:HARD_LOCK],
                      :description => "Double Exp, no disobedience, gentler AI.",
                      :overrides => { :exp_multiplier => 2.0, :obedience => false, :ai_skill_max => 32 } },
      "noitems"  => { :id => :NO_BAG_ITEMS, :name => "No Bag Items", :aliases => ["nobag", "stopitems"],
                      :description => "Bag items are disabled in all trainer battles (matches Hard mode).",
                      :overrides => { :trainer_bag_items => false } },
      "setmode"  => { :id => :FORCE_SET_STYLE, :name => "Set Style Lock", :aliases => ["setstyle"],
                      :description => "Forces Set battle style on every difficulty.",
                      :overrides => { :force_set_style => true } },
      # Starting kits (Reborn's and Rejuvenation's): handed over when the password is accepted. (No 'freeexpall':
      # every save is given the Exp. All in Chapter 1.)
      "mintyfresh" => { :id => :MINT_PACK, :name => "Mint Pack", :aliases => ["mintpack"],
                        :description => "You start with one of every Mint.",
                        :apply => proc { Prismfall::Passwords.mints.each { |m| $bag.add(m) } if $bag } },
      "moneybags"  => { :id => :MONEYBAGS, :name => "Moneybags", :aliases => ["richboy"],
                        :description => "You start with $50,000 more.",
                        :apply => proc { $player.money += 50_000 if $player } },
      "shinycharm" => { :id => :EARLY_SHINY_CHARM, :name => "Early Shiny Charm", :aliases => ["earlyshiny"],
                        :description => "You start with the Shiny Charm.",
                        :apply => proc { $bag.add(:SHINYCHARM) if $bag && !$bag.has?(:SHINYCHARM) } },
      # NARRATIVE_KEYS section 14
      "ledgerhints" => { :id => :LEDGER_HINTS, :name => "Ledger Hints",
                         :description => "The Ledger shows a hint for every game over you haven't found." },
      "nomercy"     => { :id => :NO_MERCY, :name => "No Mercy",
                         :description => "No checkpoints: a story game over sends you back to your last manual save." },
      # Ties and Resonance are the old story's. The reboot keeps neither (it counts Tallies), so on a reboot save these
      # two are refused instead of accepted and doing nothing. OPEN_BOOK never had its Ties page: it is refused always.
      "openbook"    => { :id => :OPEN_BOOK, :name => "Open Book",
                         :description => "The Ties page shows numbers next to each tier.",
                         :requires => proc { false }, :refusal => "That book hasn't been written yet." },
      "colorless"   => { :id => :COLORLESS, :name => "Colorless",
                         :description => "Every Resonance swing is halved. Harmony and Ruin are both harder to reach.",
                         :requires => proc { !Prismfall::Passwords.reboot? }, :refusal => "That password belongs to an older road." },
      # Removed (Reuben, 2026-12-20: "remove puzzleskip, we want people to experience our puzzles, no matter how
      # bullshit they are"). The word is still known so it gets an answer, but nothing can turn it on; a save that had
      # it loses it (Puzzles 002, no_skip), and every skip choice in a puzzle room is hidden.
      "puzzleskip"  => { :id => :PUZZLE_SKIP, :name => "Puzzle Skip", :aliases => ["skippuzzles"],
                         :description => "Every puzzle in Velmora is meant to be solved.",
                         :requires => proc { false }, :refusal => "No puzzle here can be skipped." },
      # What crosses over is what the Ledger file already keeps for every save (game overs, endings, cameos, faces).
      # This opens its hints from the start. Carrying anything else over (a Pokemon, items) is undecided:
      # design/PASSWORDS.md.
      "secondferry" => { :id => :SECOND_FERRY, :name => "The Second Ferry",
                         :description => "New Game+: the Ledger shows a hint for every game over you haven't found.",
                         :requires => proc { !Prismfall::Ledger.endings_seen.empty? },
                         :refusal => "The ferry only sails for those who've reached an ending." }
    }

    def self.store
      return Prismfall.state.narrative[:passwords]
    end

    def self.reboot?
      return ($game_switches && $game_switches[195]) ? true : false
    end

    def self.mints
      ret = []
      GameData::Item.each { |i| ret.push(i.id) if i.id.to_s.end_with?("MINT") }
      return ret
    end

    # A new game: nothing entered yet, no badge, the first chapter. (The difficulty can be chosen again later; the
    # passwords cannot.)
    def self.new_game?
      return false if closed? || !$player
      return $player.badge_count == 0 && $game_variables[102].to_i <= 1
    end

    def self.closed?
      return Prismfall.state.narrative[:passwords_closed] ? true : false
    end

    def self.close!
      Prismfall.state.narrative[:passwords_closed] = true
    end

    def self.find(word)
      w = word.to_s.strip.downcase.delete(" ")
      return nil if w.empty?
      TABLE.each do |key, d|
        return d if key == w || (d[:aliases] || []).include?(w)
      end
      return nil
    end

    def self.definition(id)
      return TABLE.values.find { |d| d[:id] == id }
    end

    def self.active?(id)
      return store.has_key?(id.to_sym)
    end

    def self.param(id)
      v = store[id.to_sym]
      return (v == true) ? nil : v
    end

    def self.active_ids
      return store.keys
    end

    # First active password that overrides difficulty tunable `key`, or nil.
    def self.override(key)
      store.each_key do |id|
        d = definition(id)
        next if !d || !d[:overrides] || !d[:overrides].has_key?(key)
        return d[:overrides][key]
      end
      return nil
    end

    def self.choose_type
      types = []
      GameData::Type.each { |t| types.push(t) if !t.pseudo_type }
      cmds = types.map { |t| t.name }
      idx = pbMessage(_INTL("Choose your type."), cmds, -1)
      return (idx >= 0) ? types[idx].id : nil
    end

    # Activates a password definition. Returns true on success.
    def self.enable(d, show = true)
      if active?(d[:id])
        pbMessage(_INTL("That password is already active.")) if show
        return false
      end
      clash = (d[:conflicts] || []).find { |c| active?(c) }
      if clash
        other = definition(clash)
        pbMessage(_INTL("That can't be combined with {1}.", _INTL(other[:name]))) if show
        return false
      end
      if d[:requires] && !d[:requires].call
        pbMessage(_INTL(d[:refusal] || "That password can't be used yet.")) if show
        return false
      end
      value = true
      if d[:param] == :type
        value = choose_type
        return false if !value
      end
      store[d[:id]] = value
      d[:apply].call(value) if d[:apply]
      EventHandlers.trigger(:prismfall_password_enabled, d[:id], value)
      pbMessage(_INTL("Password accepted: {1}.\n{2}", _INTL(d[:name]), _INTL(d[:description]))) if show
      return true
    end

    def self.disable(id)   # debug only; :apply effects aren't undone
      store.delete(id.to_sym)
    end

    # The new-game prompt. Returns the list of active ids.
    def self.prompt(force = false)
      if closed? && !force
        pbMessage(_INTL("Passwords can only be entered when starting a new game."))
        return active_ids
      end
      if pbConfirmMessage(_INTL("Would you like to enter a password?"))
        loop do
          word = pbMessageFreeText(_INTL("Enter a password (leave blank to finish)."), "", false, 16)
          break if word.nil? || word.strip.empty?
          d = find(word)
          if d
            enable(d)
          else
            pbMessage(_INTL("That password isn't recognised."))
          end
          break if !pbConfirmMessage(_INTL("Enter another password?"))
        end
      end
      close!
      return active_ids
    end

    def self.owned_by_player?(pkmn)
      return false if !$player || !pkmn.owner
      return pkmn.owner.id == $player.id
    end

    def self.monotype_blocks?(pkmn)
      return false if !active?(:MONOTYPE) || !$game_temp || !$game_temp.in_battle
      type = param(:MONOTYPE)
      return false if !type || pkmn.egg? || !owned_by_player?(pkmn)
      return !pkmn.hasType?(type)
    end
  end
end

#===============================================================================
# Effects
#===============================================================================
module Prismfall
  module Difficulty
    module_function

    # Modes the player may pick (Hard Lock password restricts to :HARD).
    def allowed_modes(modes = nil)
      modes ||= DIFFICULTY_ORDER
      return [:HARD] & modes if Prismfall::Passwords.active?(:HARD_LOCK)
      return modes
    end
  end
end

class Pokemon
  alias __prismfall_core_calcIV calcIV unless method_defined?(:__prismfall_core_calcIV)

  def calcIV
    ret = __prismfall_core_calcIV
    if Prismfall::Passwords.active?(:FULL_IVS) && Prismfall::Passwords.owned_by_player?(self)
      ret.each_key { |s| ret[s] = Pokemon::IV_STAT_LIMIT }
    elsif Prismfall::Passwords.active?(:EMPTY_IVS) && Prismfall::Passwords.owned_by_player?(self)
      ret.each_key { |s| ret[s] = 0 }
    end
    return ret
  end

  alias __prismfall_core_able? able? unless method_defined?(:__prismfall_core_able?)

  def able?
    return false if Prismfall::Passwords.monotype_blocks?(self)
    return __prismfall_core_able?
  end
end

class Player
  alias __prismfall_core_has_exp_all has_exp_all unless method_defined?(:__prismfall_core_has_exp_all)

  def has_exp_all
    return false if Prismfall::Passwords.active?(:EXP_ALL_OFF)
    return __prismfall_core_has_exp_all
  end
end

class PokemonBag
  alias __prismfall_core_has? has? unless method_defined?(:__prismfall_core_has?)

  def has?(item, qty = 1)
    return false if item == :EXPALL && Prismfall::Passwords.active?(:EXP_ALL_OFF)
    return __prismfall_core_has?(item, qty)
  end
end

class Battle
  alias __prismfall_core_pbGainEVsOne pbGainEVsOne unless method_defined?(:__prismfall_core_pbGainEVsOne)

  def pbGainEVsOne(idxParty, defeatedBattler)
    return if Prismfall::Passwords.active?(:NO_EV_GAINS)       # 'stopgains'
    return __prismfall_core_pbGainEVsOne(idxParty, defeatedBattler)
  end
end

# 'ledgerhints' and 'secondferry' both open the Ledger's hints.
module Prismfall
  module Passwords
    def self.ledger_hints?
      return active?(:LEDGER_HINTS) || active?(:SECOND_FERRY)
    end
  end

  # The new game's prompt: right after the difficulty is chosen for the first time.
  class << self
    alias __prismfall_pw_choose_difficulty choose_difficulty unless method_defined?(:__prismfall_pw_choose_difficulty)

    def choose_difficulty(**kwargs)
      ret = __prismfall_pw_choose_difficulty(**kwargs)
      Prismfall::Passwords.prompt if Prismfall::Passwords.new_game?
      return ret
    end
  end
end
