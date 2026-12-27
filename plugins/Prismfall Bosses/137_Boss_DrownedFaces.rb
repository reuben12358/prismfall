#===============================================================================
# Prismfall Bosses - 137 What the Cathedral keeps (Claude, 2026-12-23)
#-------------------------------------------------------------------------------
# The Ruin Route, Chapter 16. Behind the Lantern Steps, in the dark, the Dread Plate is still under the water of the
# Drowned Cathedral, and until now you only picked it up. A Zoroark has been living on it.
#
# It wears the faces of the four you have just put on the floor: at each bar it is somebody else's partner, with one of
# that partner's own moves, and it finds another a round after you knock one off. It is Dark under every one
# of them. What you know about the Pokemon in front of you is wrong every time, and that is the whole fight (Reuben,
# 2026-12-22: "give it ur best attempt at pure bullshit while being lore 'accurate'"; design/RUIN_ROUTE.md: "a mechanic
# that turns your habits against you, never who is on your team"). Illusion is the engine's own: a damaging hit ends it.
# Once you've worked that out: the type that broke a bar does half to the next one. The same answer never works twice running.
#
#   Prismfall::Bosses.wild_battle(:ZOROARK_CATHEDRAL)
# Losing is a game over (Core 058), with "Stand again" off Hard. Scene: mapgen/layouts/story_reboot_ch16.py (ruin).
#===============================================================================
module Prismfall
  module DrownedFaces
    BOSS = :ZOROARK_CATHEDRAL
    # Whose, and which of their teams: the four on the Lantern Steps, in the order they fell
    WHOSE = [[:RIVAL_ROMAN, "Roman", 5], [:RIVAL_TESSA, "Tessa", 3], [:RIVAL_REID, "Reid", 4], [:RIVAL_MILA, "Mila", 2]].freeze
    BACK_ON = 2          # the round it lost its face, and one more; then it finds another

    module_function

    # [whose, the Pokemon], from the trainers themselves, so a new ace is worn too
    def faces
      @faces ||= WHOSE.map do |type, name, version|
        t = (pbLoadTrainer(type, name, version) rescue nil)
        ace = t&.party&.max_by(&:level)          # the first of the highest
        ace ? [name, ace] : nil
      end.compact
    end

    def forget; @faces = nil; @bare = {}; end

    def mine?(battler); return battler&.pokemon && battler.pokemon.prismfall_boss_id == BOSS; end

    # The one of that partner's moves it can do something with: their own type's hardest hit, unless it would hurt itself. If all they
    # have is one that would (Tessa's Corviknight on Hard: Brave Bird, and Taunt where Iron Head was), the thing they do to you instead.
    def borrowed(pkmn)
      moves = pkmn.moves.map { |m| GameData::Move.get(m.id) }
      hits = moves.select { |m| m.power.to_i > 1 }
      safe = hits.reject { |m| m.function_code.to_s =~ /Recoil|UserFaints|UserLoses/ }
      hardest = proc { |list| list.max_by { |m| (pkmn.types.include?(m.type) ? 1.5 : 1.0) * m.power.to_i } }
      aimed = moves.find { |m| m.power.to_i == 0 && (GameData::Target.get(m.target).targets_foe rescue false) }
      return (hardest.call(safe) || aimed || hardest.call(hits))&.id
    end

    # Put a face on (the `i`th of the four), and one of its moves in the last slot.
    def wear(battle, battler, i, quiet = false)
      return if faces.empty? || battler.fainted?
      whose, pkmn = faces[i % faces.length]
      battler.effects[PBEffects::Illusion] = pkmn
      @bare ||= {}
      @bare[battler.index] = nil
      id = borrowed(pkmn)
      battler.moves[3] = Battle::Move.from_pokemon_move(battle, Pokemon::Move.new(id)) if id
      return if quiet
      battle.scene.pbChangePokemon(battler, pkmn)
      battle.scene.pbRefreshOne(battler.index) rescue nil
      battle.pbDisplay(Prismfall::Bosses.text("The black water parts. {1}'s {2} rises where the ripples stop, staring right through you.", whose, pkmn.speciesName))
    end

    # Its own face, for good (the last bar)
    def bare(battle, battler)
      battler.effects[PBEffects::Illusion] = nil
      battle.scene.pbChangePokemon(battler, battler.pokemon)
      battle.scene.pbRefreshOne(battler.index) rescue nil
      @bare = {}
      @done = true
    end

    def start!; @done = false; @bare = {}; @faces = nil; @last = nil; @learned = nil; end

    LEARNED = 0.5        # what the type that broke the last bar does to this one

    # the damage of a hit on it; remembers the type
    def hit(damage, type)
      out = (type && type == @learned) ? [(damage * LEARNED).floor, 1].max : damage
      @last = type
      return out
    end

    def learn(battle)
      return if !@last || Prismfall::Difficulty.casual?
      @learned = @last
      battle.pbDisplay(Prismfall::Bosses.text("It won't fall for {1} twice.", GameData::Type.get(@learned).name))
    end

    # End of round: how long it has been without one
    def round_end(battle)
      return if @done
      battle.allBattlers.each do |b|
        next if !mine?(b) || b.fainted? || b.effects[PBEffects::Illusion]
        @bare ||= {}
        @bare[b.index] = @bare[b.index].to_i + 1
        next if @bare[b.index] < BACK_ON
        battle.pbDisplay(_INTL("It slips back beneath the black water without a splash."))
        st = Prismfall::Bosses.state_for(b)
        wear(battle, b, (st ? st.bars.to_i - st.bars_left.to_i : 0) + battle.turnCount)
      end
    end
  end
end

Prismfall::Bosses.register(:ZOROARK_CATHEDRAL, {
  :species    => :ZOROARK,
  :nickname   => "???",
  :level      => 88,
  :ability    => :ILLUSION,
  :nature     => :TIMID,
  :ivs        => 31,
  :evs        => { :HP => 4, :SPECIAL_ATTACK => 252, :SPEED => 252 },
  :moves      => { :CASUAL => [:NIGHTDAZE, :FLAMETHROWER, :SLUDGEBOMB, :SCARYFACE], :default => [:NIGHTDAZE, :FLAMETHROWER, :SLUDGEBOMB, :NASTYPLOT] },
  :bars       => { :CASUAL => 3, :STANDARD => 5, :HARD => 5 },
  # It is made of paper, and there has to be time to put a face back on: more HP a bar than a Zoroark has.
  :stat_mults => { :CASUAL => { :HP => 1.6, :ATTACK => 0.7, :SPECIAL_ATTACK => 0.7 }, :STANDARD => { :HP => 1.7 }, :HARD => { :HP => 1.9 } },
  :field      => :NEW_MOON,
  :catch      => false,
  :intro      => proc {
    whose, pkmn = Prismfall::DrownedFaces.faces.first
    next ["Something stirs under the flooded nave!"] if !pkmn
    [Prismfall::Bosses.text("{1}'s {2} stands dry-footed on the flooded nave. {1} is still outside, on the steps.", whose, pkmn.speciesName)]
  },
  :break_message => "The reflection cracks, and it sinks beneath the dark water!",
  :on_break   => { :cure_status => true, :reset_stats => :negative },
  :breaks     => {
    1 => { :proc => proc { |battle, b, _st| Prismfall::DrownedFaces.wear(battle, b, 1); Prismfall::DrownedFaces.learn(battle) } },
    2 => { :proc => proc { |battle, b, _st| Prismfall::DrownedFaces.wear(battle, b, 2); Prismfall::DrownedFaces.learn(battle) }, :stats => { :SPEED => 1 } },
    3 => { :proc => proc { |battle, b, _st| Prismfall::DrownedFaces.wear(battle, b, 3); Prismfall::DrownedFaces.learn(battle) }, :stats => { :SPECIAL_ATTACK => 1 } },
    4 => { :messages => ["It has run out of faces. Only red claws and wet fur break the surface now."], :moves => [:NIGHTDAZE, :FOCUSBLAST, :FLAMETHROWER, :HYPERVOICE],
           :proc => proc { |battle, b, _st| Prismfall::DrownedFaces.bare(battle, b); Prismfall::DrownedFaces.learn(battle) } }
  },
  :on_defeat  => [{ :messages => ["The dark water closes over it. Nothing comes up after it but the Plate."], :result => :defeated }],
  :description => "Ruin, Ch16: the Zoroark under the Drowned Cathedral (Illusion, the four rivals' aces), before the Dread Plate"
})

# It has somebody's face on before anyone sees it.
class Battle::Battler
  alias __pf_drowned_init pbInitEffects unless method_defined?(:__pf_drowned_init)
  def pbInitEffects(batonPass)
    __pf_drowned_init(batonPass)
    return if !Prismfall::DrownedFaces.mine?(self)
    Prismfall::DrownedFaces.start!
    Prismfall::DrownedFaces.wear(@battle, self, 0, true)
  end
end

class Battle::Move
  alias __pf_drowned_reduce pbReduceDamage unless method_defined?(:__pf_drowned_reduce)
  def pbReduceDamage(user, target)
    ds = target.damageState
    ds.calcDamage = Prismfall::DrownedFaces.hit(ds.calcDamage, @calcType) if ds.calcDamage > 0 && Prismfall::DrownedFaces.mine?(target)
    __pf_drowned_reduce(user, target)
  end
end

class Battle::Scene
  if method_defined?(:loadWildBitmaps)            # Elite Battle DX draws a wild Pokemon from the party, not from what it looks like
    alias __pf_drowned_wild loadWildBitmaps unless method_defined?(:__pf_drowned_wild)
    def loadWildBitmaps
      ret = __pf_drowned_wild
      @battle.battlers.each do |b|
        next if !b || !Prismfall::DrownedFaces.mine?(b) || !b.effects[PBEffects::Illusion]
        spr = @sprites["pokemon_#{b.index}"]
        next if !spr
        spr.setPokemonBitmap(b.displayPokemon, false)
        spr.tone = Tone.new(-255, -255, -255, -255)
        spr.visible = true
      end
      return ret
    end
  elsif method_defined?(:pbInitSprites)
    alias __pf_drowned_sprites pbInitSprites unless method_defined?(:__pf_drowned_sprites)
    def pbInitSprites(*args)
      ret = __pf_drowned_sprites(*args)
      @battle.battlers.each { |b| pbChangePokemon(b, b.displayPokemon) if b && Prismfall::DrownedFaces.mine?(b) && b.effects[PBEffects::Illusion] }
      return ret
    end
  end
end

class Battle
  alias __pf_drowned_eor pbEndOfRoundPhase unless method_defined?(:__pf_drowned_eor)
  def pbEndOfRoundPhase
    __pf_drowned_eor
    Prismfall::DrownedFaces.round_end(self) if !@decision || @decision == 0
  end
end
