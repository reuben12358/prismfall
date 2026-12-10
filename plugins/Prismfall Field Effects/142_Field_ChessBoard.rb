#===============================================================================
# CHESS_BOARD - the floor of the Accord Palace: the Court of Wardens and the
# Sovereign's Throne Room, laid out in eighteen-by-eighteen squares of black and
# white stone. After Reborn's Chess Board (also in Desolation), with the
# castling and the newer gambit moves Rejuvenation gave it.
#
# Every Pokemon takes a PIECE when the battle starts, by where it stands in its
# Trainer's party and what it is best at, and keeps it for the whole battle:
#   Queen   the last Pokemon in the party. +1 Def, +1 Sp. Def on entry; its
#           attacks x1.5.
#   Pawn    the Pokemon sent out first. At full HP it survives any one hit
#           with 1 HP, once a battle.
#   King    a Supreme Overlord, else the holder of a King's Rock, else the one
#           with the least HP of those left. Its attacks have +1 priority.
#   Rook    best stat Defense or Sp. Def: +1 Def, +1 Sp. Def on entry.
#   Bishop  best stat Attack or Sp. Atk: +1 Atk, +1 Sp. Atk on entry.
#   Knight  best stat Speed: x3 against a Queen; x1.25 with a move that
#           strikes both foes at once.
# The pieces are told to the player when the board is set (:on_start) and again
# as each Pokemon takes its square. FieldEffects::Chess.piece(battle, battler)
# reads them (a HUD could).
#
# Stomp the board twice (Stomping Tantrum, Tectonic Rage) and the pieces
# scatter across the palace floor: GRAND_STAGE.
# Family: Synthetic.
#===============================================================================
module FieldEffects
  module Chess
    NAMES  = { :PAWN => "Pawn", :ROOK => "Rook", :BISHOP => "Bishop", :KNIGHT => "Knight",
               :QUEEN => "Queen", :KING => "King" }.freeze
    module_function

    def on?(battle)
      return false if !battle || !FieldEffects.active?(battle)
      return FieldEffects.current(battle) == :CHESS_BOARD ||
             Array(FieldEffects.borrowed_fields(battle)).include?(:CHESS_BOARD)
    end

    # { :pieces => { [side, party index] => piece }, :stood => pawns that have used their stand,
    #   :castled => sides that have castled }. Set once, the first time it is asked for.
    def board(battle)
      st = FieldEffects.state(battle)
      st[:chess] ||= { :pieces => assign(battle), :stood => {}, :castled => {} }
      return st[:chess]
    end

    def assign(battle)
      pieces = {}
      2.times do |side|
        party  = battle.pbParty(side)
        starts = battle.pbPartyStarts(side)
        starts.each_with_index do |from, i|
          to   = (starts[i + 1] || party.length) - 1
          idxs = (from..to).select { |n| party[n] && !party[n].egg? }
          next if idxs.empty?
          pieces[[side, idxs.last]] = :QUEEN
          # Pawns: the Pokemon this Trainer sends out first (two, alone on a side in a double battle)
          slots = [(battle.pbSideSize(side).to_f / starts.length).ceil, 1].max
          idxs.select { |n| party[n].hp > 0 }.first(slots).each { |n| pieces[[side, n]] ||= :PAWN }
          # King: a Supreme Overlord takes it from anything but the Queen; else a King's Rock, else the least HP
          king = idxs.find { |n| pieces[[side, n]] != :QUEEN && party[n].ability_id == :SUPREMEOVERLORD }
          king ||= idxs.reject { |n| pieces[[side, n]] }
                       .min_by { |n| [(party[n].item_id == :KINGSROCK) ? 0 : 1, party[n].totalhp, n] }
          pieces[[side, king]] = :KING if king
          # The rest by their best stat (a tie goes to the Rook, then the Bishop, as in Reborn)
          idxs.each do |n|
            next if pieces[[side, n]]
            pk   = party[n]
            best = [pk.speed, pk.attack, pk.spatk, pk.defense, pk.spdef].max
            pieces[[side, n]] = if best == [pk.defense, pk.spdef].max then :ROOK
                                elsif best == [pk.attack, pk.spatk].max then :BISHOP
                                else :KNIGHT
                                end
          end
        end
      end
      return pieces
    end

    def piece(battle, battler)
      return nil if !battler || !battler.respond_to?(:pokemonIndex) || !on?(battle)
      return board(battle)[:pieces][[battler.index % 2, battler.pokemonIndex]]
    end

    def is?(battle, battler, which)
      return piece(battle, battler) == which
    end

    # A Pawn that has not been touched: the hit about to land would knock it out from full HP.
    def pawn_stands?(battle, target)
      return false if !is?(battle, target, :PAWN)
      return false if board(battle)[:stood][[target.index % 2, target.pokemonIndex]]
      return target.hp == target.totalhp
    end

    def pawn_stood!(battle, target)
      board(battle)[:stood][[target.index % 2, target.pokemonIndex]] = true
    end

    # "Garchomp (Pawn), Togekiss (King), ..." for one side, in party order.
    def roster(battle, side)
      party = battle.pbParty(side)
      return board(battle)[:pieces].select { |k, _| k[0] == side }.sort_by { |k, _| k[1] }
                                   .map { |k, v| "#{party[k[1]].name} (#{NAMES[v]})" }.join(", ")
    end
  end
end

FieldEffects.register(:CHESS_BOARD, (lambda do
  chess   = [:ANCIENTPOWER, :PSYCHIC, :SECRETPOWER, :STRENGTH, :BARRAGE, :CONTINENTALCRUSH, :SHATTEREDPSYCHE]
  gambits = [:FAKEOUT, :FEINT, :FEINTATTACK, :FIRSTIMPRESSION, :SHADOWSNEAK, :SMARTSTRIKE, :SUCKERPUNCH,
             :KOWTOWCLEAVE, :THUNDERCLAP, :UPPERHAND]
  dull    = [:OBLIVIOUS, :KLUTZ, :UNAWARE, :SIMPLE]                    # never see the move coming
  sharp   = [:ADAPTABILITY, :ANTICIPATION, :SYNCHRONIZE, :TELEPATHY]   # read it before it is played
  ch      = FieldEffects::Chess
  is      = lambda { |which| { :condition => proc { |battle, battler| ch.is?(battle, battler, which) } } }
  took    = lambda do |which, line, stats = nil|
    rule = { :battlers => is.call(which), :message => line }
    stats ? rule.merge(:stats => stats) : rule.merge(:proc => proc { |_battle, _battler| true })
  end
  {
    :name          => "Chess Board",
    :backdrop      => "field_chess_board",
    :family        => :synthetic,
    :intro_message => "The court floor is a board, and every piece is on its square.",
    :description   => "The floor of the Accord Palace. Every Pokemon takes a piece by its place in the party and what it is best at, and plays as that piece for the whole battle.",
    :notes         => ["Pieces are set when the battle starts and kept: the last Pokemon in a party is its Queen, the first sent out its Pawn; of the rest, a Supreme Overlord, else the holder of a King's Rock, else the one with the least HP is the King; the others are Rooks (best stat Defense or Sp. Def), Bishops (Attack or Sp. Atk) or Knights (Speed).",
                       "Queen: +1 Defense and +1 Sp. Def on entry, and its attacks x1.5. Pawn: at full HP it survives any one hit with 1 HP, once a battle. King: its attacks have +1 priority.",
                       "Rook: +1 Defense and +1 Sp. Def on entry. Bishop: +1 Attack and +1 Sp. Atk on entry. Knight: x3 against a Queen, and x1.25 with a move that strikes both foes at once.",
                       "Chess moves (Ancient Power, Psychic, Secret Power, Strength, Barrage) x1.5 and also Rock type. They are x2 again into Oblivious, Klutz, Unaware, Simple or a confused target, and halved into Adaptability, Anticipation, Synchronize or Telepathy.",
                       "Gambits x1.5: Fake Out, Feint, Feint Attack, First Impression, Shadow Sneak, Smart Strike, Sucker Punch, Kowtow Cleave, Thunderclap, Upper Hand.",
                       "Queenly Majesty: attacks x1.5 (not on top of the Queen's). Calm Mind and Nasty Plot raise Sp. Atk one stage more (Calm Mind Sp. Def too). Trick Room lasts 3 turns longer.",
                       "King's Shield and Obstruct also block status moves, and a contact move into King's Shield loses a stage of Sp. Atk as well.",
                       "Castling: the first Ally Switch on each side gives the user +1 Defense and +1 Sp. Def and its partner +1 Attack and +1 Sp. Atk.",
                       "Stomping Tantrum or Tectonic Rage, twice: the board is upended -> Grand Stage.",
                       "Synthetic Seed: +1 Sp. Atk and a Magic Coat for the turn."],
    :nature_power  => :ANCIENTPOWER,
    :camouflage    => :PSYCHIC,
    :secret_power  => 14,
    :damage_mods   => [
      { :moves => chess, :mult => 1.5, :message => "{1} moved its {2} across the board like a piece!" },
      { :moves => chess, :mult => 2.0, :message => "The move was never seen coming!",
        :condition => proc { |battle, user, target, move, type|
          target && (target.hasActiveAbility?(dull) || target.effects[PBEffects::Confusion] > 0)
        } },
      { :moves => chess, :mult => 0.5, :message => "The move was read before it was played...",
        :target => { :abilities => sharp } },
      { :moves => gambits, :mult => 1.5, :message => "{1} played a gambit!" },
      { :category => :damaging, :mult => 1.5, :message => "The Queen commands the board!",
        :user => is.call(:QUEEN) },
      { :category => :damaging, :mult => 1.5,
        :condition => proc { |battle, user, target, move, type|
          user && user.hasActiveAbility?(:QUEENLYMAJESTY) && !ch.is?(battle, user, :QUEEN)
        } },
      { :category => :damaging, :mult => 3.0, :message => "{1} leapt the line and forked the Queen!",
        :user => is.call(:KNIGHT), :target => is.call(:QUEEN) },
      { :category => :damaging, :mult => 1.25, :message => "{1} forked both foes at once!",
        :user => is.call(:KNIGHT),
        :condition => proc { |battle, user, target, move, type; aim|
          aim = move.pbTarget(user)
          aim && aim.num_targets > 1 && aim.targets_foe && target && battle.pbSideSize(target.index) > 1
        } }
    ],
    :extra_types   => [{ :moves => chess, :add => :ROCK }],
    :priority_mods => [{ :category => :damaging, :add => 1, :user => is.call(:KING) }],
    :move_stat_boosts => [
      { :moves => [:CALMMIND], :user_stats => { :SPECIAL_ATTACK => 1, :SPECIAL_DEFENSE => 1 },
        :message => "{1} thought three moves ahead!" },
      { :moves => [:NASTYPLOT], :user_stats => { :SPECIAL_ATTACK => 1 }, :message => "{1} thought three moves ahead!" }
    ],
    :effect_durations => { :TRICKROOM => [3, "The board will hold the room for longer!"] },
    :on_entry      => [
      took.call(:PAWN,   "{1} took a Pawn's square at the front of the board!"),
      took.call(:KNIGHT, "{1} took the Knight's square, ready to leap!"),
      took.call(:KING,   "{1} took the King's square. Every piece moves for it!"),
      took.call(:BISHOP, "{1} took the Bishop's long diagonal!", { :ATTACK => 1, :SPECIAL_ATTACK => 1 }),
      took.call(:ROOK,   "{1} took the Rook's corner and dug in!", { :DEFENSE => 1, :SPECIAL_DEFENSE => 1 }),
      took.call(:QUEEN,  "{1} took the Queen's square at the heart of the board!", { :DEFENSE => 1, :SPECIAL_DEFENSE => 1 })
    ],
    :hooks         => {
      # The board is set: tell the player which piece each of their Pokemon is.
      :on_start => proc { |battle, old_id; mine|
        mine = ch.roster(battle, 0)
        battle.pbDisplay(FieldEffects.format("Your pieces: {1}.", mine)) if !mine.empty?
      },
      # Castling: the first Ally Switch on each side.
      :after_move => proc { |battle, user, targets, move, _num_hits; side, mate|
        next if !user || !move || move.id != :ALLYSWITCH || user.lastMoveFailed || user.fainted?
        side = user.index % 2
        next if ch.board(battle)[:castled][side]
        mate = user.allAllies.find { |b| !b.fainted? }
        next if !mate
        ch.board(battle)[:castled][side] = true
        battle.pbDisplay(FieldEffects.format("{1} castled!", user.pbThis))
        FieldEffects.apply_stat_changes(user, { :DEFENSE => 1, :SPECIAL_DEFENSE => 1 }, user)
        FieldEffects.apply_stat_changes(mate, { :ATTACK => 1, :SPECIAL_ATTACK => 1 }, user)
      }
    },
    :transitions   => [
      { :moves => [:STOMPINGTANTRUM, :TECTONICRAGE], :uses => 2, :to => :GRAND_STAGE,
        :progress_message => "The board jumped under the blow! The pieces rattle on their squares... ({1} more)",
        :message => "The board was upended! The pieces scatter across the palace floor." }
    ],
    :seed => { :item => :SYNTHETICSEED, :stats => { :SPECIAL_ATTACK => 1 },
               :proc => proc { |_battle, battler|
                 battler.effects[PBEffects::MagicCoat] = true
                 true
               },
               :message => "{1}'s {2} set a Magic Coat around it!" }
  }
end).call)

#===============================================================================
# Engine side of the board (skipped by the pure-data loaders, tools/gen_fields_md.rb)
#===============================================================================
if defined?(Battle::Move) && defined?(Battle::Battler)
  class Battle::Move
    # The Pawn's stand: from full HP it survives the hit that would have taken it, once a battle.
    # Read after the engine's own reductions, so a Substitute, Sturdy or a Focus Sash is used first.
    alias prismfall_chess_pbReduceDamage pbReduceDamage
    def pbReduceDamage(user, target)
      prismfall_chess_pbReduceDamage(user, target)
      st = target.damageState
      return if st.substitute || st.disguise || st.iceFace
      return if st.hpLost < target.hp || !FieldEffects::Chess.pawn_stands?(@battle, target)
      st.hpLost      -= 1
      st.totalHPLost -= 1
      FieldEffects::Chess.pawn_stood!(@battle, target)
      @fe_pawn_stood = target.index
    end

    alias prismfall_chess_pbEndureKOMessage pbEndureKOMessage
    def pbEndureKOMessage(target)
      prismfall_chess_pbEndureKOMessage(target)
      return if @fe_pawn_stood != target.index
      @fe_pawn_stood = nil
      @battle.pbDisplay(FieldEffects.format("{1} held its square! A Pawn does not fall to the first blow.", target.pbThis))
    end
  end

  class Battle::Battler
    # On the board King's Shield and Obstruct stop status moves as well, and a contact move into King's Shield
    # costs a stage of Sp. Atk on top of the Attack it always costs.
    alias prismfall_chess_pbSuccessCheckAgainstTarget pbSuccessCheckAgainstTarget
    def pbSuccessCheckAgainstTarget(move, user, target, targets)
      board  = FieldEffects::Chess.on?(@battle)
      shield = target.effects[PBEffects::KingsShield]
      if board && (shield || target.effects[PBEffects::Obstruct]) && move.statusMove? &&
         move.canProtectAgainst? && target.opposes?(user) && !user.effects[PBEffects::TwoTurnAttack]
        target.damageState.typeMod = move.pbCalcTypeMod(move.calcType, user, target)
        if move.pbShowFailMessages?(targets)
          @battle.pbCommonAnimation(shield ? "KingsShield" : "Obstruct", target)
          @battle.pbDisplay(_INTL("{1} protected itself!", target.pbThis))
        end
        target.damageState.protected = true
        @battle.successStates[user.index].protected = true
        return false
      end
      ret = prismfall_chess_pbSuccessCheckAgainstTarget(move, user, target, targets)
      if !ret && board && shield && target.damageState.protected && move.damagingMove? &&
         move.pbContactMove?(user) && user.affectedByContactEffect? &&
         user.pbCanLowerStatStage?(:SPECIAL_ATTACK, target)
        user.pbLowerStatStage(:SPECIAL_ATTACK, 1, target)
      end
      return ret
    end
  end
end
