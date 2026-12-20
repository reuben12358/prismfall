#===============================================================================
# Prismfall Bosses - 123 The rival's memory: past against present (Claude, 2026-12-19)
#-------------------------------------------------------------------------------
# Reuben, 2026-12-19: "i want the concept of the special past vs present kestrel fight we made for the old story to
# be repurposed for our new story, find a good avenue/usage for it and please link it in".
#
# The old fight (Bosses 117) cut between Kestrel as he is and the first time you fought him, with both sides' real
# teams from that first fight. Kestrel is not in the reboot. Its rivals meet you at the Festival (Chapter 19): Juno,
# Tessa and Mila in the rounds, Reid (or Roman when he kept his deal clean) in the semifinal. Each of those matches
# is fought this way:
#
#   1. NOW      the rival's first three, in the arena
#   2. THEN     the fight cuts to the first time you two fought: your party exactly as it was that day against his
#               party exactly as it was (for Reid: your starter on Ferrow's pier). Win or lose, it goes on.
#   3. NOW      his last three, his ace among them. Whoever won THEN has it in their step: that side's first
#               Pokemon of this stage comes in with its Speed raised.
#
# The first fight is recorded by itself the first time each rival is fought on a reboot save
# ($PokemonGlobal.pf_first_fights). A save with no record (made before this file) gets the plain fight.
#
#   Prismfall::RivalMemory.duel(:RIVAL_REID, "Reid", 95)    -> true on a win, like TrainerBattle.start
#
# The cut itself is plain here (a tone and a sound). The old fight's fracture and its lines are staging:
# gemini_recommends/REVIEW.md, 2026-12-19. Hooks for it: EventHandlers :prismfall_rival_memory (stage, trainer type),
# stage = :then_begins, :then_ends, :now_resumes.
#===============================================================================
class PokemonGlobalMetadata
  attr_accessor :pf_first_fights      # { :RIVAL_REID => { :player => [dumps], :rival => [dumps], :chapter => n }, ... }
end

module Prismfall
  module RivalMemory
    # Reuben, 2026-12-19: "i feel like all rivals need a proper past vs present fight". Every rival's Festival match
    # is fought this way. Mila is first fought at the Festival; her past is the first time she fought BESIDE you (the
    # Rimewood double, Chapter 3): THEN puts your team of that dawn against hers (remember_beside, :beside => true).
    RIVALS    = [:RIVAL_REID, :RIVAL_ROMAN, :RIVAL_JUNO, :RIVAL_TESSA, :RIVAL_MILA].freeze
    THEN_TONE = [48, 24, -48, 170]          # the past is the colour of an old photograph

    class << self
      attr_accessor :stage            # nil, :now_first, :then, :now_last
      attr_accessor :edge             # who won THEN: :player, :rival or nil
      attr_accessor :plain            # the plain fight is running for a save with no record: record nothing now
    end

    def self.record(type)
      return ($PokemonGlobal && $PokemonGlobal.pf_first_fights) ? $PokemonGlobal.pf_first_fights[type] : nil
    end

    def self.remember_first_fight(trainer)
      return if !$PokemonGlobal || !$player || !$game_switches || !$game_switches[195]
      type = trainer.trainer_type
      return if !RIVALS.include?(type) || stage || plain
      return if $game_variables[119].to_i != 0                      # a side story: the party is someone else's
      store = ($PokemonGlobal.pf_first_fights ||= {})
      return if store[type]
      mine = $player.party.reject { |p| !p || p.egg? }
      his  = trainer.party.reject { |p| !p || p.egg? }
      return if mine.empty? || his.empty?
      store[type] = { :player => mine.map { |p| Marshal.dump(p) }, :rival => his.map { |p| Marshal.dump(p) },
                      :chapter => $game_variables[102].to_i }
    end

    # A rival at your side (a partner battle) with no first fight yet: that battle is the past (Mila's Rimewood double).
    def self.remember_beside(partner)
      return if !$PokemonGlobal || !partner.is_a?(Array) || !RIVALS.include?(partner[0]) || record(partner[0])
      trainer = (pbLoadTrainer(*partner) rescue nil)
      return if !trainer
      remember_first_fight(trainer)
      rec = record(partner[0])
      rec[:beside] = true if rec
    end

    def self.staged(name, type, party, items = [], lose_text = "")
      tr = NPCTrainer.new(name, type)
      tr.party = party
      tr.items = items
      tr.lose_text = lose_text if tr.respond_to?(:lose_text=)
      return tr
    end

    def self.tone(to_past)
      return if !$game_screen
      t = (to_past) ? Tone.new(*THEN_TONE) : Tone.new(0, 0, 0, 0)
      pbSEPlay("Anim/PRSFX- Future Sight2", 80, (to_past) ? 70 : 110) rescue nil
      $game_screen.start_tone_change(t, 12)
      16.times { Graphics.update; Input.update; $game_screen.update }
    end

    def self.fight(trainer, *rules)
      rules.each { |r| setBattleRule(*Array(r)) }
      return TrainerBattle.start_core(trainer)
    end

    # The semifinal. Returns true on a win.
    def self.plain_fight(type, name, version)
      self.plain = true
      return TrainerBattle.start(type, name, version)
    ensure
      self.plain = false
    end

    def self.duel(type, name, version = 0)
      rec = record(type)
      return plain_fight(type, name, version) if !rec
      trainer = pbLoadTrainer(type, name, version)
      return plain_fight(type, name, version) if !trainer || trainer.party.length < 2
      EventHandlers.trigger(:on_trainer_load, trainer)               # boss rules, as any battle applies them
      party = trainer.party
      half = (party.length + 1) / 2
      field = $game_temp.battle_rules["field"]
      $game_temp.clear_battle_rules
      with_field = proc { setBattleRule("field", field) if field }
      present = nil
      in_past = false
      begin
        # 1. NOW: his first three
        self.stage = :now_first
        self.edge = nil
        with_field.call
        won = fight(staged(name, type, party[0...half]), "noMoney") == 1
        return false if !won
        present = $player.party.map { |p| Marshal.dump(p) }
        # 2. THEN: the first fight, both parties as they were
        self.stage = :then
        EventHandlers.trigger(:prismfall_rival_memory, :then_begins, type)
        tone(true)
        in_past = true
        $player.party = rec[:player].map { |b| Marshal.load(b) }.each(&:heal)
        then_won = fight(staged(name, type, rec[:rival].map { |b| Marshal.load(b) }.each(&:heal)),
                         "canLose", "noExp", "noMoney") == 1
        $player.party = present.map { |b| Marshal.load(b) }
        in_past = false
        tone(false)
        EventHandlers.trigger(:prismfall_rival_memory, :then_ends, type)
        # 3. NOW: his last three; whoever won THEN starts faster
        self.stage = :now_last
        self.edge = (then_won) ? :player : :rival
        EventHandlers.trigger(:prismfall_rival_memory, :now_resumes, type)
        with_field.call
        return fight(staged(name, type, party[half..], trainer.items, trainer.lose_text)) == 1
      ensure
        $player.party = present.map { |b| Marshal.load(b) } if in_past && present
        tone(false) if in_past
        self.stage = nil
        self.edge = nil
      end
    end
  end
end

EventHandlers.add(:on_trainer_load, :prismfall_rival_memory_first_fight,
  proc { |trainer| Prismfall::RivalMemory.remember_first_fight(trainer) if trainer && trainer.respond_to?(:party) }
)

# Stage 1 ends without "You defeated ...": the fight is not over. Stage 3 opens with the edge.
class Battle
  alias __pf_rival_memory_pbEndOfBattle pbEndOfBattle unless method_defined?(:__pf_rival_memory_pbEndOfBattle)
  def pbEndOfBattle
    @pf_rm_quiet = (Prismfall::RivalMemory.stage == :now_first && @decision == 1)
    return __pf_rival_memory_pbEndOfBattle
  ensure
    @pf_rm_quiet = false
  end

  alias __pf_rival_memory_pbDisplayPaused pbDisplayPaused unless method_defined?(:__pf_rival_memory_pbDisplayPaused)
  def pbDisplayPaused(msg, &block)
    return if @pf_rm_quiet
    return __pf_rival_memory_pbDisplayPaused(msg, &block)
  end

  alias __pf_rival_memory_pbStartBattleSendOut pbStartBattleSendOut unless method_defined?(:__pf_rival_memory_pbStartBattleSendOut)
  def pbStartBattleSendOut(sendOuts)
    __pf_rival_memory_pbStartBattleSendOut(sendOuts)
    rm = Prismfall::RivalMemory
    return if rm.stage != :now_last || !rm.edge
    b = @battlers.find { |x| x && !x.fainted? && ((rm.edge == :player) ? !x.opposes? : x.opposes?) }
    return if !b || !b.pbCanRaiseStatStage?(:SPEED, b)
    pbDisplay((rm.edge == :player) ? _INTL("{1} carries the spark of that first victory!", b.pbThis) : _INTL("{1} remembers taking that day!", b.pbThis))
    b.pbRaiseStatStage(:SPEED, 1, b)
  end
end
